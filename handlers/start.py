from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart

from .menu import main_menu

router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        "Привіт! На чому покатаємось? 🚗",
        reply_markup=main_menu()
    )
