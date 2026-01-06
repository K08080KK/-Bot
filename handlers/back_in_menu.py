from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from .menu import main_menu

router = Router()

@router.message(F.text == "⬅️ Назад")
async def go_back_to_main_menu(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(
        "⬅️ Ви повернулись до головного меню.",
        reply_markup=main_menu()
    )
