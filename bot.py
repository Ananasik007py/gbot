import os
import json
from aiogram import Bot, Dispatcher, executor, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from datetime import date, timedelta
import gspread
from oauth2client.service_account import ServiceAccountCredentials

# ======================
# НАСТРОЙКИ
# ======================

BOT_TOKEN = os.getenv("BOT_TOKEN")   # ВАЖНО — токена здесь нет!
SPREADSHEET_NAME = "bot"
ADMIN_IDS = [5010534845]

# ======================
# GOOGLE SHEETS (ДЛЯ RENDER)
# ======================

scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]

google_creds = json.loads(os.getenv("GOOGLE_CREDENTIALS"))

creds = ServiceAccountCredentials.from_json_keyfile_dict(
    google_creds, scope
)

client = gspread.authorize(creds)

sheet = client.open(SPREADSHEET_NAME).worksheet("Students")
groups_sheet = client.open(SPREADSHEET_NAME).worksheet("Groups")

# ======================
# BOT
# ======================

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)

# ======================
# CONSTANTS
# ======================

GOTFRIED_ITEMS = {
    3: "📖 Книга заклинаний",
    5: "🧪 Пояс с зельями",
    6: "🎩 Магическая шляпа",
    8: "🪄 Волшебная палочка",
    10: "💎 Древние камни"
}

selected_students = {}

# ======================
# KEYBOARDS
# ======================

def student_kb():
    kb = ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add("📊 Профиль", "🏅 Достижения")
    return kb

def admin_kb():
    kb = ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add("👤 Выбрать ученика", "➕ ДЗ (+20 XP)")
    return kb

# ======================
# START
# ======================

@dp.message_handler(commands=["start"])
async def start(message: types.Message):
    await message.answer(
        "Привет! Я бот Готфрида 🧙‍♂️\n"
        "Система готовится к запуску!",
        reply_markup=student_kb()
    )

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
