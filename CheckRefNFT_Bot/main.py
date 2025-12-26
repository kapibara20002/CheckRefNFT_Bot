from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, MessageHandler, filters

TOKEN = "8558623728:AAErtcehKTXBAMHPIXkI9lZS52nLX1kEraM"

# Тексты
instructions_ru = """Инструкция:
1. Установите Nicegram.
2. Войдите в аккаунт.
3. Зайдите в настройки → «Nicegram».
4. Нажмите «Экспортировать в файл».
5. Нажмите «Проверка на рефаунд».
6. Отправьте файл .txt или .zip.
7. Оставайтесь в сети через клиент Nicegram до конца проверки."""

instructions_en = """Instruction:
1. Install Nicegram.
2. Log into your account.
3. Go to Settings → “Nicegram”.
4. Tap “Export to file”.
5. Tap “Refund check”.
6. Send the .txt or .zip file.
7. Stay online via the Nicegram client until the check is finished."""

# /start
def start(update: Update, context):
    keyboard = [
        [InlineKeyboardButton("Русский 🇷🇺", callback_data='lang_ru')],
        [InlineKeyboardButton("English 🇬🇧", callback_data='lang_en')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    update.message.reply_text('🌍 Выберите язык / Choose language:', reply_markup=reply_markup)

# Обработка кнопок
def button(update: Update, context):
    query = update.callback_query
    query.answer()
    
    if query.data == 'lang_ru':
        keyboard = [
            [InlineKeyboardButton("Инструкция 📝", callback_data='instr_ru')],
            [InlineKeyboardButton("Проверка на рефаунд 🧾", callback_data='check_ru')]
        ]
        query.edit_message_text("Выберите действие:", reply_markup=InlineKeyboardMarkup(keyboard))
        
    elif query.data == 'lang_en':
        keyboard = [
            [InlineKeyboardButton("Instruction 📝", callback_data='instr_en')],
            [InlineKeyboardButton("Refund check 🧾", callback_data='check_en')]
        ]
        query.edit_message_text("Choose action:", reply_markup=InlineKeyboardMarkup(keyboard))
        
    elif query.data == 'instr_ru':
        query.edit_message_text(instructions_ru)
    elif query.data == 'instr_en':
        query.edit_message_text(instructions_en)
    elif query.data in ['check_ru', 'check_en']:
        query.edit_message_text("🗂 Отправьте файл .txt или .zip:")

# Обработка файлов
def file_handler(update: Update, context):
    file = update.message.document
    if file:
        if file.file_name.endswith(('.txt', '.zip')):
            update.message.reply_text("Ожидайте проверки подарка. Это может занять до минуты⌚")
        else:
            update.message.reply_text("Я принимаю только файлы формата .txt или .zip. Пожалуйста, пришлите файл в одном из этих форматов.")

# Запуск бота
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))
app.add_handler(MessageHandler(filters.Document.ALL, file_handler))

app.run_polling()
