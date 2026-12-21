import os
from dataclasses import dataclass

@dataclass(frozen=True)
class Settings:
    token: str
    admin_id: int | None = None

def load_settings() -> Settings:
    token = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
    if not token:
        raise RuntimeError("TELEGRAM_BOT_TOKEN is not set. Copy .env.example to .env and add your BotFather token.")
    admin = os.getenv("ADMIN_TELEGRAM_ID", "").strip()
    return Settings(token=token, admin_id=int(admin) if admin.isdigit() else None)
