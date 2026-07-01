import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID", "0"))

logging.basicConfig(level=logging.INFO)

def get_main_menu():
    keyboard = [
        [InlineKeyboardButton("🔮 اعرف برجك", callback_data='horoscope')],
        [InlineKeyboardButton("💌 رسالة اليوم", callback_data='daily_msg')],
        [InlineKeyboardButton("💬 كلم الأدمن", callback_data='contact_admin')]
    ]
    return InlineKeyboardMarkup(keyboard)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "أهلا بيك في بوت الأبراج ✨\nاختار من تحت:",
        reply_markup=get_main_menu()
    )

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    if query.data == 'horoscope':
        await query.edit_message_text("ابعتلي تاريخ ميلادك YYYY-MM-DD")
    elif query.data == 'daily_msg':
        await query.edit_message_text("اليوم هيكون حلو ليك ❤️")
    elif query.data == 'contact_admin':
        await query.edit_message_text("ابعت رسالتك وهتوصل للأدمن")

async def message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if "-" in text and len(text) == 10:
        await update.message.reply_text("برجك هو الحمل ♈")
    else:
        if ADMIN_ID != 0:
            await context.bot.send_message(chat_id=ADMIN_ID, text=f"رسالة من {update.effective_user.id}: {text}")
        await update.message.reply_text("وصلت للأدمن ✅")

app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(buttons))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, message))

if __name__ == "__main__":
    app.run_polling()import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID", "0"))

logging.basicConfig(level=logging.INFO)

def get_main_menu():
    keyboard = [
        [InlineKeyboardButton("🔮 اعرف برجك", callback_data='horoscope')],
        [InlineKeyboardButton("💌 رسالة اليوم", callback_data='daily_msg')],
        [InlineKeyboardButton("💬 كلم الأدمن", callback_data='contact_admin')]
    ]
    return InlineKeyboardMarkup(keyboard)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "أهلا بيك في بوت الأبراج ✨\nاختار من تحت:",
        reply_markup=get_main_menu()
    )

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    if query.data == 'horoscope':
        await query.edit_message_text("ابعتلي تاريخ ميلادك YYYY-MM-DD")
    elif query.data == 'daily_msg':
        await query.edit_message_text("اليوم هيكون حلو ليك ❤️")
    elif query.data == 'contact_admin':
        await query.edit_message_text("ابعت رسالتك وهتوصل للأدمن")

async def message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if "-" in text and len(text) == 10:
        await update.message.reply_text("برجك هو الحمل ♈")
    else:
        if ADMIN_ID != 0:
            await context.bot.send_message(chat_id=ADMIN_ID, text=f"رسالة من {update.effective_user.id}: {text}")
        await update.message.reply_text("وصلت للأدمن ✅")

app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(buttons))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, message))

if __name__ == "__main__":
    app.run_polling()
