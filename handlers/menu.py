from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def main_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🚗 Обрати авто")],
            [KeyboardButton(text="📞 Звʼязатись зі мною")],
            [KeyboardButton(text="⬅️ Назад")]
        ],
        resize_keyboard=True
    )
