from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import requests

BOT_TOKEN = 'YOUR_BOT_TOKEN'  # Replace with your Telegram bot token
GROUP_CHAT_ID = -1234567890   # Replace with your group chat ID

GUEST_UID = "4094194659"
GUEST_PASSWORD = "BD393F88A35D2C574A6B9A2EF10EA5BE363C7256B8E442C979072E12B1CB90DE"

async def likes(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.chat_id != GROUP_CHAT_ID:
        await update.message.reply_text("❌ This bot only works in the official group.")
        return

    try:
        target_uid = context.args[0]
        # Simulate sending like (replace with actual API call if available)
        response = f"Sent like from guest {GUEST_UID} to UID {target_uid}"
        await update.message.reply_text(f"✅ {response}")
    except IndexError:
        await update.message.reply_text("⚠️ Use the command like this:\n/likes 1234567890")

app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("likes", likes))
app.run_polling()

