from sqlalchemy.ext.asyncio import AsyncSession
from models.Car import Car
from models.db import async_session

async def save_car(name: str, photo_path: str):
    async with async_session() as session:
        car = Car(name=name, image=photo_path)
        session.add(car)
        await session.commit()
