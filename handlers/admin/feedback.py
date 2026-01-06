from aiogram import Router, F
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from aiogram.fsm.context import FSMContext
from sqlalchemy import select

from states.admin import AdminState
from models.Feedback import Feedback
from models.db import async_session

router = Router()

@router.message(AdminState.panel, F.text == "Зворотній звʼязок")
async def show_feedback_requests(message: Message, state: FSMContext):
    async with async_session() as session:
        result = await session.execute(select(Feedback))
        feedbacks = result.scalars().all()

    if not feedbacks:
        await message.answer("📭 Немає запитів на зворотній звʼязок.")
        return

    for fb in feedbacks:
        kb = InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(
                    text="✅ Виконано",
                    callback_data=f"feedback_done_{fb.id}"
                )]
            ]
        )

        text = (
            "📨 Запит на зворотній звʼязок\n\n"
            f"Імʼя: {fb.name_client}\n"
            f"Номер тел.: {fb.phone}"
        )

        await message.answer(text, reply_markup=kb)

@router.callback_query(F.data.startswith("feedback_done_"))
async def feedback_done(callback: CallbackQuery):
    feedback_id = int(callback.data.split("_")[-1])

    async with async_session() as session:
        feedback = await session.get(Feedback, feedback_id)
        if not feedback:
            await callback.answer("Запит вже видалений.", show_alert=True)
            return

        await session.delete(feedback)
        await session.commit()

    await callback.message.edit_text("✅ Запит виконано та видалено.")
    await callback.answer()
