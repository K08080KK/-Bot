from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

admin_main_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Додати автомобіль")],
        [KeyboardButton(text="Видалити автомобіль")],
        [KeyboardButton(text="📝Заявки на тест драйв")],
        [KeyboardButton(text="Зворотній звʼязок")]
    ],
    resize_keyboard=True
)