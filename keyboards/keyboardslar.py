from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

asosiy_menu = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text="📚 Kursga Yozilish")]],
    resize_keyboard=True
)

kurslar_menu = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="🐍 Python", callback_data="python")],
    [InlineKeyboardButton(text="☕ Java", callback_data="java")],
    [InlineKeyboardButton(text="⚛ React", callback_data="react")],
    [InlineKeyboardButton(text="🇬🇧 IELTS", callback_data="ielts")]
])

branches_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Yunusobod"), KeyboardButton(text="Chilonzor")],
        [KeyboardButton(text="Sergeli"), KeyboardButton(text="Olmazor")]
    ], 
    resize_keyboard=True
)