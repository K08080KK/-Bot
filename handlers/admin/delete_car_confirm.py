from aiogram.types import CallbackQuery
from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from states.admin import AdminState
from models.db import async_session
from models.Car import Car

router = Router()

@router.callback_query(F.data.startswith("del_"))
async def delete_car_confirm(callback: CallbackQuery, state: FSMContext):
    if await state.get_state() != AdminState.delete_car:
        await callback.answer("Ця дія недоступна зараз.", show_alert=True)
        return

    car_id = int(callback.data.split("_")[1])

    async with async_session() as session:
        car = await session.get(Car, car_id)

        if not car:
            await callback.answer("Авто вже видалене.", show_alert=True)
            return

        await session.delete(car)
        await session.commit()

    await callback.message.answer(f"✔ Автомобіль '{car.name}' успішно видалено!")
    await callback.answer()

    await state.set_state(AdminState.panel)

