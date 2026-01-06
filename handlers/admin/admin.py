import os
from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from dotenv import load_dotenv

from .admin_menu import admin_main_kb
from states.admin import AdminState

load_dotenv()
ADMIN_ID = int(os.getenv("ADMIN_ID"))

router = Router()

@router.message(Command("admin"))
async def admin_entry(message: Message, state: FSMContext):
    if message.from_user.id != ADMIN_ID:
        return await message.answer("❌ У вас немає доступу.")

    await state.set_state(AdminState.panel)

    await message.answer("✔ Адмін панель активована.", reply_markup=admin_main_kb)