import os
import logging
from datetime import date

from telegram import Update
from telegram.ext import (
    Application, CommandHandler, MessageHandler,
    ContextTypes, filters,
)

logging.basicConfig(level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")

TOKEN = os.environ.get("BOT_TOKEN", "9220726940:AAEPAH-fFrAc9dAgsx8mHa4uYhFrcr58Zzk")
EXAM_DATE = date(2027, 1, 20)  # дата начала сессии

SCHEDULE = {
    "понедельник": "Математика, Информатика, Физика",
    "вторник":     "Русский язык, История, Английский",
    "среда":       "Информатика, Химия, Физкультура",
    "четверг":     "География, Биология, ОБЗР",
    "пятница":     "Литература, Информатика, Проект",
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"Привет, {update.effective_user.first_name}! 🤖\n"
        "Я бот-помощник. Команды:\n"
        "/schedule — расписание\n/exam — сколько до сессии\n/help — помощь"
    )

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "/schedule — расписание на день недели\n"
        "/exam — обратный отсчёт до сессии\n"
        "Любое другое сообщение я повторю"
    )

async def schedule(update: Update, context: ContextTypes.DEFAULT_TYPE):
    day = date.today().strftime("%A").lower().encode().decode("ascii")
    ru = {"monday": "понедельник", "tuesday": "вторник", "wednesday": "среда",
          "thursday": "четверг", "friday": "пятница",
          "saturday": "суббота", "sunday": "воскресенье"}[day]
    lessons = SCHEDULE.get(ru, "Сегодня выходной 🎉")
    await update.message.reply_text(f"📅 {ru.capitalize()}: {lessons}")

async def exam(update: Update, context: ContextTypes.DEFAULT_TYPE):
    days = (EXAM_DATE - date.today()).days
    await update.message.reply_text(
        f"⏳ До сессии осталось {days} дн. (начало {EXAM_DATE:%d.%m.%Y})"
    )

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"Вы написали: {update.message.text}")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CommandHandler("schedule", schedule))
    app.add_handler(CommandHandler("exam", exam))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))
    print("Бот запущен...")
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()