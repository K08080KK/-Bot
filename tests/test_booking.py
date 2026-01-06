import pytest
import re
from unittest.mock import AsyncMock, patch
from aiogram.types import Message
from handlers.booking.booking_car import booking_flow

@pytest.mark.asyncio
async def test_phone_validation_error():
    # Створюємо повідомлення та явно робимо answer асинхронним
    message = AsyncMock(spec=Message)
    message.text = "12345"
    message.answer = AsyncMock() 

    # Налаштовуємо стан
    state = AsyncMock()
    state.get_data.return_value = {"step": "phone"}

    await booking_flow(message, state)

    # Тепер await message.answer спрацює коректно
    message.answer.assert_called_with("Невірний формат. Приклад: +380991234567")

@pytest.mark.asyncio
async def test_email_validation_success():
    message = AsyncMock(spec=Message)
    message.text = "test@gmail.com"
    message.answer = AsyncMock()

    # Дані, які нібито вже були в боті до кроку з email
    mock_data = {
        "step": "email",
        "name": "Ivan",
        "phone": "+380991234567",
        "date": "2023-10-10",
        "time": "14:00",
        "car_id": 1
    }
    
    state = AsyncMock()
    # Щоб уникнути KeyError, додаємо 'email' у повертаємі дані
    # Оскільки хендлер робить get_data() ПІСЛЯ того як записав email
    full_data = mock_data.copy()
    full_data["email"] = "test@gmail.com"
    
    state.get_data.return_value = full_data

    # Патчимо сесію БД (використовуємо контекстний менеджер)
    with patch('handlers.booking.booking_car.async_session') as mock_session:
        # Налаштовуємо мок для сесії БД
        session_instance = AsyncMock()
        mock_session.return_value.__aenter__.return_value = session_instance
        
        await booking_flow(message, state)
        
        # Перевірки
        state.clear.assert_called_once()
        # Перевіряємо, що в answer прийшов текст про успіх
        args, _ = message.answer.call_args
        assert "успішно створено" in args[0]