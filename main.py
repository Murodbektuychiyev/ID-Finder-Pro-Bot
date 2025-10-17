# main.py
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# Logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

BOT_TOKEN = "SIZNING_BOT_TOKENINGIZ"

# /start buyrug‘i
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Salom! Men ID Finder botman.\n"
        "O‘z IDingizni ko‘rish uchun /getmyid yozing."
    )

# /getmyid buyrug‘i
async def getmyid(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat = update.effective_chat
    user = update.effective_user

    msg = (
        f"👤 Your User ID: {user.id}\n"
        f"📌 Chat ID: {chat.id}\n"
        f"Type: {chat.type}"
    )
    await update.message.reply_text(msg)

# Bot ishga tushirish
def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("getmyid", getmyid))

    print("Bot ishga tushdi...")
    app.run_polling()

if __name__ == "__main__":
    main()
