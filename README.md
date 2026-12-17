# Rollem in Python

Independent rewrite of the Rollem dice bot for Discord. The rolling behaviour of the original bot was reproduced from how it works in chat, then extended with repeated rolls, labels and forced results.

## Features

- Any dice type: `d4`, `d6`, `d8`, `d10`, `d12`, `d20`, `d100` and others.
- Several dice in one roll (`3d8`) and modifiers (`1d20+5`, `2d6-1`).
- Repeat one roll (`3#1d20`).
- Optional label after the expression (`2d6+2 damage`).
- Multiple rolls in a single message.
- Natural 1s and max values are printed in bold.
- `/rollem` slash command with usage notes.
- `.set` command to force the next roll for yourself, another member, a role or the next friend.

## Syntax

```
[count]#[qty]d[sides][+/-mod] [label]
```

| Input | Result |
|---|---|
| `1d20` | One 20 sided die |
| `3d8` | Three 8 sided dice |
| `1d20+5` | One d20 plus 5 |
| `2d6-1` | Two d6 minus 1 |
| `3#1d20` | Rolls 1d20 three times |
| `2d6+2 damage` | Rolls and prints the label `damage` |

Limits: 100 dice per roll, 20 repeats, minimum 2 sides. Expressions outside these bounds are ignored.

## The `.set` command

`.set` stores a forced result for the next matching roll. The command message is deleted when the bot has permission to do it.

| Command | Effect |
|---|---|
| `.set 20` | Your next roll totals 20, any dice type |
| `.set d20 20` | Your next d20 comes up 20 |
| `.set amigo 1` | Next roll by anybody else |
| `.set @User 20` | Next roll by the mentioned user |
| `.set @Role 20` | Next roll by a member with the mentioned role |
| `.set off` | Clears every stored result |

When the dice count is given you can set one value per die, so `.set d6 4 5 6` turns the next `3d6` into 4, 5 and 6. A stored result applies to the first roll that matches and is then removed.

## Requirements

- Python 3.10 or newer
- A bot in the [Discord Developer Portal](https://discord.com/developers/applications) with the Message Content Intent enabled

## Running it

```bash
git clone https://github.com/Vinicius-gcr/rollem-bot.git
cd rollem-bot
pip install -r requirements.txt
```

Linux and macOS:

```bash
export DISCORD_TOKEN="your_token"
python main.py
```

Windows PowerShell:

```powershell
$env:DISCORD_TOKEN="your_token"
python main.py
```

## Files

```
main.py            # expression parsing, rolling and the Discord reply
requirements.txt   # dependencies
```

## Note

Study project for Python, game logic and the Discord API. It is not official and has no connection to the people who made the original Rollem.
