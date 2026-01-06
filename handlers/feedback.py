import re
from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from states.feedback import FeedbackState
from models.Feedback import Feedback
from models.db import async_session

router = Router()

@router.message(F.text == "📞 Звʼязатись зі мною")
async def start_feedback(message: Message, state: FSMContext):
    await state.set_state(FeedbackState.feedback)
    await state.update_data(step="name")
    await message.answer("Введіть ваше імʼя:")

@router.message(FeedbackState.feedback)
async def feedback_flow(message: Message, state: FSMContext):
    data = await state.get_data()
    step = data.get("step")

    if step == "name":
        name = message.text.strip()
        if len(name) < 2:
            await message.answer("Імʼя занадто коротке, спробуйте ще раз.")
            return

        await state.update_data(step="phone", name=name)
        await message.answer("Введіть номер телефону у форматі +380XXXXXXXXX")
        return

    if step == "phone":
        if not re.fullmatch(r"\+380\d{9}", message.text):
            await message.answer("Невірний формат. Приклад: +380991234567")
            return

        data = await state.get_data()

        async with async_session() as session:
            feedback = Feedback(
                name_client=data["name"],
                phone=message.text
            )
            session.add(feedback)
            await session.commit()

        await state.clear()
        await message.answer("✅ Дякуємо! Ми з вами звʼяжемось найближчим часом.")
