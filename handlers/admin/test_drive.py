from datetime import date
from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from sqlalchemy.future import select

from models.Booking import Booking
from models.db import async_session
from states.admin import AdminState

router = Router()

@router.message(AdminState.panel, F.text == "📝Заявки на тест драйв")
async def show_test_drive_requests(message: Message, state: FSMContext):
    today = date.today()

    async with async_session() as session:
        result = await session.execute(
            select(Booking)
            .where(Booking.date >= today)
            .order_by(Booking.date, Booking.time)
        )
        bookings = result.scalars().all()

    if not bookings:
        await message.answer("📭 Немає заявок на тест-драйв з сьогоднішнього дня.")
        return

    for booking in bookings:
        text = (
            f"📝 Запис №{booking.id}\n"
            f"Імʼя: {booking.name_client}\n"
            f"Номер тел.: {booking.phone}\n"
            f"Email: {booking.mail}\n"
            f"Дата: {booking.date.strftime('%d.%m.%Y')}\n"
            f"Час: {booking.time.strftime('%H:00')}"
        )
        await message.answer(text)
