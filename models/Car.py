from sqlalchemy import Column, Integer, String, ForeignKey, Date, Time
from sqlalchemy.orm import relationship
from .db import Base

class Car(Base):
    __tablename__ = "Car"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    image = Column(String, nullable=False)

    bookings = relationship("Booking", back_populates="car", cascade="all, delete-orphan")