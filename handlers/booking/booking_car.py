import re
from datetime import date, time
from aiogram import Router, F
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from aiogram.fsm.context import FSMContext
from sqlalchemy.future import select

from models.Car import Car
from models.Booking import Booking
from models.db import async_session
from utils.calendar import build_calendar
from states.booking import BookingState

router = Router()

# Шаг 1. Показать список авто
@router.message(F.text == "🚗 Обрати авто")
async def show_cars(message: Message):
    async with async_session() as session:
        result = await session.execute(select(Car))
        cars = result.scalars().all()

    if not cars:
        await message.answer("Наразі авто недоступні 😔")
        return

    for car in cars:
        kb = InlineKeyboardMarkup(
            inline_keyboard=[[InlineKeyboardButton(text="Обрати", callback_data=f"choose_{car.id}")]]
        )
        await message.answer_photo(photo=car.image, caption=car.name, reply_markup=kb)

# Шаг 2. Выбор автомобиля
@router.callback_query(F.data.startswith("choose_"))
async def choose_car(callback: CallbackQuery, state: FSMContext):
    car_id = int(callback.data.split("_")[1])

    await state.set_state(BookingState.booking)
    await state.update_data(step="date", car_id=car_id)

    await callback.message.answer(
        "Оберіть дату:",
        reply_markup=build_calendar(set())
    )
    await callback.answer()

# Шаг 3. Выбор даты
@router.callback_query(BookingState.booking, F.data.startswith("date_"))
async def choose_date(callback: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    if data.get("step") != "date":
        return

    selected_date = date.fromisoformat(callback.data.split("date_")[1])
    await state.update_data(step="time", date=selected_date)

    car_id = data["car_id"]

    async with async_session() as session:
        result = await session.execute(
            select(Booking.time).where(
                Booking.car_id == car_id,
                Booking.date == selected_date
            )
        )
        booked_times = {row[0] for row in result.all()}  # set[time]

    start, end = (9, 16) if selected_date.weekday() == 5 else (9, 18)

    kb = []
    for h in range(start, end):
        slot_time = time(hour=h)

        if slot_time in booked_times:
            # ❌ занято — кнопка-заглушка
            kb.append([
                InlineKeyboardButton(
                    text=f"⛔ {h}:00 – {h+1}:00",
                    callback_data="busy"
                )
            ])
        else:
            # ✅ свободно
            kb.append([
                InlineKeyboardButton(
                    text=f"З {h}:00 до {h+1}:00",
                    callback_data=f"time_{h}"
                )
            ])

    await callback.message.answer(
        "Оберіть час:",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=kb)
    )
    await callback.answer()

# Шаг 4-7. Ввод времени, имени, телефона и email с валидацией
@router.callback_query(BookingState.booking, F.data.startswith("time_"))
async def choose_time(callback: CallbackQuery, state: FSMContext):
    time_slot = callback.data.split("time_")[1]
    await state.update_data(step="name", time=time_slot)
    await callback.message.answer("Введіть ваше імʼя:")
    await callback.answer()

@router.message(BookingState.booking)
async def booking_flow(message: Message, state: FSMContext):
    data = await state.get_data()
    step = data.get("step")

    if step == "name":
        name = message.text.strip()
        if len(name) < 2:
            await message.answer("Імʼя занадто коротке, спробуйте ще раз.")
            return
        await state.update_data(step="phone", name=name)
        await message.answer("Введіть номер телефону у форматі +380XXXXXXXXX")

    elif step == "phone":
        if not re.fullmatch(r"\+380\d{9}", message.text):
            await message.answer("Невірний формат. Приклад: +380991234567")
            return
        await state.update_data(step="email", phone=message.text)
        await message.answer("Введіть email:")

    elif step == "email":
        if not re.fullmatch(r"[^@]+@[^@]+\.[^@]+", message.text):
            await message.answer("Невірний email, спробуйте ще раз.")
            return
        
        await state.update_data(step="done", email=message.text)
        data = await state.get_data()

        # Витягуємо годину та створюємо об'єкт часу
        hour = int(data["time"].split(":")[0])
        time_obj = time(hour=hour)
        car_id = data["car_id"]

        async with async_session() as session:
            # 1. Дістаємо назву авто з бази для резюме
            car_result = await session.execute(select(Car).where(Car.id == car_id))
            car = car_result.scalar_one_or_none()
            car_name = car.name if car else "Невідоме авто"

            # 2. Зберігаємо бронювання
            booking = Booking(
                name_client=data["name"],
                phone=data["phone"],
                mail=data["email"],
                date=data["date"],
                time=time_obj,
                car_id=car_id
            )
            session.add(booking)
            await session.commit()

        # 3. Формуємо структуроване резюме
        summary = (
            "✅ **Бронювання успішно створено!**\n\n"
            "📋 **Ваше резюме запису:**\n"
            f"🚗 **Автомобіль:** {car_name}\n"
            f"📅 **Дата:** {data['date'].strftime('%d.%m.%Y')}\n"
            f"🕒 **Час:** {hour}:00 – {hour+1}:00\n"
            "--------------------------\n"
            f"👤 **Ім'я:** {data['name']}\n"
            f"📞 **Телефон:** {data['phone']}\n"
            f"📧 **Email:** {data['email']}\n\n"
            "🚀 Ми зв'яжемось з вами найближчим часом для підтвердження!"
        )

        await state.clear()
        await message.answer(summary, parse_mode="Markdown")