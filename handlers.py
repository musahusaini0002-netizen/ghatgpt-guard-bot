from telegram import Update
from telegram.ext import ContextTypes
from filters import contains_ad

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    text = update.message.text

    if contains_ad(text):
        await update.message.reply_text(
            "📢 An gano talla.\n"
            "Bot zai duba ko ka kai iyakar tallarka ta yau."
        )
