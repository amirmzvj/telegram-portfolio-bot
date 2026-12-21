import logging

from telegram.ext import (Application, CallbackQueryHandler, CommandHandler,
                          MessageHandler, filters)

from . import handlers
from .config import load_settings

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")

def build_application(token: str) -> Application:
    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", handlers.start))
    app.add_handler(CommandHandler("about", handlers.about))
    app.add_handler(CommandHandler("skills", handlers.skills))
    app.add_handler(CommandHandler("projects", handlers.projects))
    app.add_handler(CommandHandler("contact", handlers.contact))
    app.add_handler(CommandHandler("help", handlers.help_cmd))
    app.add_handler(CallbackQueryHandler(handlers.on_button))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handlers.fallback))
    return app

def main() -> None:
    settings = load_settings()
    build_application(settings.token).run_polling()

if __name__ == "__main__":
    main()
