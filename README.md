# Telegram Portfolio Bot — ربات تلگرامی نمونه‌کار

[![CI](https://github.com/amirmzvj/telegram-portfolio-bot/actions/workflows/ci.yml/badge.svg)](https://github.com/amirmzvj/telegram-portfolio-bot/actions)
![Python](https://img.shields.io/badge/Python-3.12-blue)
![python-telegram-bot](https://img.shields.io/badge/python--telegram--bot-21%2B-2CA5E0)
![License](https://img.shields.io/badge/License-MIT-green)

A Persian Telegram bot that acts as an interactive résumé for **Amir Mahdi Zeynali** — AI & Computer Vision Developer and web developer from Tabriz. Employers can browse the profile, skills and live portfolio projects from inside Telegram, with inline-keyboard navigation.

## Demo

Telegram-style mobile chat previews (Persian RTL, dark theme):

| Start menu | Skills |
|---|---|
| <img src="docs/demo-start.svg" alt="Start menu demo" width="340"> | <img src="docs/demo-skills.svg" alt="Skills demo" width="340"> |
| **Projects** | **Contact** |
| <img src="docs/demo-projects.svg" alt="Projects demo" width="340"> | <img src="docs/demo-contact.svg" alt="Contact demo" width="340"> |

## Features
- `/start` with inline keyboard menu (About / Skills / Projects / Contact)
- `/about`, `/skills`, `/projects`, `/contact`, `/help` commands
- 9 live portfolio links (ML portfolio, Vision Lab, Dash & Power BI dashboards, three Django websites, clinical psychology website)
- Fallback handler for unknown messages, structured logging
- Token only from environment variable — never in code

## Tech stack
Python 3.12 · python-telegram-bot (async) · pytest · Docker · GitHub Actions CI

## Run locally
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # put your BotFather token in .env
export $(cat .env | xargs)
python -m bot.main
```

## Run with Docker
```bash
docker build -t telegram-portfolio-bot .
docker run --env-file .env telegram-portfolio-bot
```

## Tests
```bash
pip install -r requirements-dev.txt
pytest -q
```

## Structure
```
bot/config.py    environment settings (token, admin id)
bot/content.py   Persian profile/skills/projects content (pure, tested)
bot/handlers.py  command + inline-button handlers
bot/main.py      application wiring, polling entry point
tests/           content and config tests
```

## Author
Amir Mahdi Zeynali — [GitHub](https://github.com/amirmzvj) · [LinkedIn](https://www.linkedin.com/in/amir-mahdi-zeynali)

MIT License.
