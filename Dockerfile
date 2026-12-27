FROM python:3.12-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends git ffmpeg ca-certificates \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir "discord.py>=2.3.0" "yt-dlp>=2024.1.1" "aiohttp>=3.9.0" "spotipy>=2.23.0"

WORKDIR /app
COPY start.py /app/start.py

ENV PYTHONUNBUFFERED=1
CMD ["python", "start.py"]
