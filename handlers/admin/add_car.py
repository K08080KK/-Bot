from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from states.admin import AdminState
from utils.db import save_car
import os

router = Router()

@router.message(AdminState.panel, F.text == "Додати автомобіль")
async def add_car_start(message: Message, state: FSMContext):
    await message.answer("Введіть назву автомобіля:")
    await state.set_state(AdminState.add_car)
    await state.update_data(step="name")


@router.message(AdminState.add_car)
async def add_car_process(message: Message, state: FSMContext):
    data = await state.get_data()

    if data.get("step") == "name":
        await state.update_data(name=message.text)
        await state.update_data(step="photo")
        await message.answer("Надішліть фото автомобіля:")
        return

    if data.get("step") == "photo":
        if not message.photo:
            await message.answer("Будь ласка, надішліть фото автомобіля! Спробуйте ще раз.")
            return

        photo = message.photo[-1]
        file_id = photo.file_id

        car_data = await state.get_data()
        name = car_data["name"]

        await save_car(name=name, photo_path=file_id)

        await message.answer("✔ Автомобіль успішно додано!")
        await state.set_state(AdminState.panel)