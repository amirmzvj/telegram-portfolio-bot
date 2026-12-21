from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ContextTypes

from . import content

def main_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("👤 درباره من", callback_data="about"),
         InlineKeyboardButton("🛠 مهارت‌ها", callback_data="skills")],
        [InlineKeyboardButton("📂 نمونه‌کارها", callback_data="projects"),
         InlineKeyboardButton("✉️ ارتباط", callback_data="contact")],
    ])

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "سلام! 👋 من دستیار نمونه‌کارهای امیر مهدی زینالی هستم. از منوی زیر انتخاب کنید:",
        reply_markup=main_keyboard())

async def about(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(content.about_text())

async def skills(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(content.skills_text())

async def projects(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(content.projects_text(), disable_web_page_preview=True)

async def contact(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(content.contact_text())

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(content.help_text())

async def on_button(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()
    texts = {"about": content.about_text, "skills": content.skills_text,
             "projects": content.projects_text, "contact": content.contact_text}
    fn = texts.get(query.data)
    if fn:
        await query.message.reply_text(fn(), disable_web_page_preview=True)

async def fallback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("متوجه نشدم 🙂 از منو استفاده کنید یا /help را بزنید.",
                                    reply_markup=main_keyboard())
