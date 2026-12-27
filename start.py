import json
import os
import shutil
import signal
import subprocess
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = int(os.environ.get("PORT", "10000"))
BOTS_DIR = "/bots"
STARTED_AT = time.time()

BOTS = [
    {
        "name": "rollem",
        "repo": "https://github.com/Vinicius-gcr/rollem-bot.git",
        "env": {"DISCORD_TOKEN": os.environ.get("ROLLEM_TOKEN", "")},
    },
    {
        "name": "music",
        "repo": "https://github.com/Vinicius-gcr/discord-music-bot.git",
        "env": {
            "DISCORD_TOKEN": os.environ.get("MUSIC_TOKEN", ""),
            "SPOTIFY_CLIENT_ID": os.environ.get("SPOTIFY_CLIENT_ID", ""),
            "SPOTIFY_CLIENT_SECRET": os.environ.get("SPOTIFY_CLIENT_SECRET", ""),
        },
    },
]

if os.environ.get("ENABLE_MUSIC", "0") != "1":
    BOTS = [bot for bot in BOTS if bot["name"] != "music"]

stop_event = threading.Event()
children = []
children_lock = threading.Lock()
bot_state = {bot["name"]: "starting" for bot in BOTS}
urobot = {"count": 0, "last": None}


class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        ua = (self.headers.get("User-Agent") or "").lower()
        if "uptimerobot" in ua:
            with children_lock:
                urobot["count"] += 1
                urobot["last"] = time.time()
        if self.path.startswith("/status"):
            body = json.dumps(
                {
                    "uptime_seconds": int(time.time() - STARTED_AT),
                    "bots": bot_state,
                    "urobot_pings": urobot["count"],
                    "urobot_last_ping_seconds_ago": (
                        int(time.time() - urobot["last"]) if urobot["last"] else None
                    ),
                }
            ).encode()
            content_type = "application/json"
        else:
            body = b"ok"
            content_type = "text/plain"
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    do_HEAD = do_GET

    def log_message(self, *args):
        pass


def clone(name, repo):
    dest = os.path.join(BOTS_DIR, name)
    for attempt in range(5):
        shutil.rmtree(dest, ignore_errors=True)
        result = subprocess.run(
            ["git", "clone", "--depth", "1", repo, dest],
            capture_output=True,
            text=True,
        )
        if result.returncode == 0:
            print(f"[deploy] {name}: codigo baixado de {repo}", flush=True)
            return dest
        print(
            f"[deploy] {name}: falha no clone ({attempt + 1}/5): {result.stderr.strip()[:300]}",
            flush=True,
        )
        time.sleep(2 * (attempt + 1))
    raise RuntimeError(f"nao foi possivel clonar {repo}")


def install_requirements(name, dest):
    req = os.path.join(dest, "requirements.txt")
    if not os.path.exists(req):
        return
    result = subprocess.run(
        [sys.executable, "-m", "pip", "install", "--quiet", "--disable-pip-version-check", "-r", req],
        capture_output=True,
        text=True,
    )
    if result.returncode == 0:
        print(f"[deploy] {name}: dependencias atualizadas", flush=True)
    else:
        print(
            f"[deploy] {name}: pip falhou, seguindo com a imagem: {result.stderr.strip()[:300]}",
            flush=True,
        )


def supervise(bot, dest):
    env = os.environ.copy()
    env.update(bot["env"])
    env["PYTHONUNBUFFERED"] = "1"
    while not stop_event.is_set():
        proc = subprocess.Popen([sys.executable, "main.py"], cwd=dest, env=env)
        bot_state[bot["name"]] = "running"
        with children_lock:
            children.append(proc)
        code = proc.wait()
        with children_lock:
            if proc in children:
                children.remove(proc)
        if stop_event.is_set():
            break
        bot_state[bot["name"]] = "restarting"
        print(f"[deploy] {bot['name']} saiu com codigo {code}; reiniciando em 5s", flush=True)
        stop_event.wait(5)


def main():
    server = HTTPServer(("0.0.0.0", PORT), HealthHandler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    print(f"[deploy] health server ouvindo na porta {PORT}", flush=True)

    dirs = {}
    for bot in BOTS:
        dest = clone(bot["name"], bot["repo"])
        install_requirements(bot["name"], dest)
        dirs[bot["name"]] = dest

    def shutdown(signum, frame):
        stop_event.set()
        with children_lock:
            for proc in children:
                try:
                    proc.terminate()
                except OSError:
                    pass
        raise SystemExit(0)

    signal.signal(signal.SIGTERM, shutdown)
    signal.signal(signal.SIGINT, shutdown)

    for bot in BOTS:
        threading.Thread(target=supervise, args=(bot, dirs[bot["name"]]), daemon=True).start()

    while True:
        time.sleep(3600)


if __name__ == "__main__":
    main()
