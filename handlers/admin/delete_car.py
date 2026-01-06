from aiogram import Router, F
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.fsm.context import FSMContext
from models.Car import Car
from models.db import async_session
from sqlalchemy import select
from states.admin import AdminState

router = Router()

@router.message(AdminState.panel, F.text == "Видалити автомобіль")
async def delete_car_start(message: Message, state: FSMContext):
    await state.set_state(AdminState.delete_car)
    await message.answer("Оберіть авто, яке потрібно видалити:")

    async with async_session() as session:
        result = await session.execute(select(Car))
        cars = result.scalars().all()

    if not cars:
        await message.answer("Немає жодного авто для видалення.")
        await state.set_state(AdminState.panel)
        return

    for car in cars:
        kb = InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(text="Видалити", callback_data=f"del_{car.id}")]
            ]
        )

        await message.answer_photo(
            photo=car.image,
            caption=f"🚗 {car.name}",
            reply_markup=kb
        )
