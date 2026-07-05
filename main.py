from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "8666295596:AAFWLHXzUgJDyUWRSIbYNw2HTpEnH9lymzI"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Assalomu alaykum! Mobi Planet botiga xush kelibsiz!")

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))

print("Bot ishga tushdi...")
app.run_polling()