import asyncio
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from handlers.start import router as start
from handlers.back_in_menu import router as back
from handlers.feedback import router as feedback

from handlers.booking.booking_car import router as booking

from handlers.admin.admin import router as admin
from handlers.admin.add_car import router as add_car
from handlers.admin.exit import router as exit
from handlers.admin.delete_car import router as delete_car
from handlers.admin.delete_car_confirm import router as delete_car_confirm
from handlers.admin.test_drive import router as test
from handlers.admin.feedback import router as feedback_admin

from config import BOT_TOKEN
from models.db import init_db

async def main():
    bot = Bot(token=BOT_TOKEN)

    storage = MemoryStorage()
    dp = Dispatcher(storage=storage)

    dp.include_router(start)
    dp.include_router(back)
    dp.include_router(feedback)

    dp.include_router(booking)

    dp.include_router(admin)
    dp.include_router(add_car)
    dp.include_router(exit)
    dp.include_router(delete_car)
    dp.include_router(delete_car_confirm)
    dp.include_router(test)
    dp.include_router(feedback_admin)
    
    await init_db()
    print("Bot is working...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
