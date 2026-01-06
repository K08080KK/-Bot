from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from handlers.menu import main_menu

router = Router()

@router.message(Command("exit"))
async def exit_state(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(
        "🚪 Ви вийшли з режиму.",
        reply_markup=main_menu()
    )
