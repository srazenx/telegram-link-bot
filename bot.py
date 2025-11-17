import os
import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

BOT_TOKEN = os.environ["BOT_TOKEN"]

async def handle_file(update: Update, context: ContextTypes.DEFAULT_TYPE):
    file = update.message.document or update.message.video
    if not file:
        return

    file_id = file.file_id

    # Ask Telegram for file info
    r = requests.get(f"https://api.telegram.org/bot{BOT_TOKEN}/getFile",
                     params={"file_id": file_id}).json()

    if not r["ok"]:
        await update.message.reply_text("Error getting file path.")
        return

    file_path = r["result"]["file_path"]

    # Temporary CDN link
    direct_link = f"https://api.telegram.org/file/bot{BOT_TOKEN}/{file_path}"

    await update.message.reply_text(f"Temporary download link:\n{direct_link}")

app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(MessageHandler(filters.ALL, handle_file))
app.run_polling()
