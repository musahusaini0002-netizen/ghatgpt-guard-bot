from telegram.ext import (
    Application,
    MessageHandler,
    CommandHandler,
    ContextTypes,
    filters,
)

from telegram import Update

from config import BOT_TOKEN
from database import setup_database
from handlers import handle_message


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "✅ GhatGPT Guard Bot is now running."
    )


def main():
    setup_database()

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("Bot Started Successfully...")
    app.run_polling()


if __name__ == "__main__":
    main()
