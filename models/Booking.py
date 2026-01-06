from sqlalchemy import Column, Integer, String, ForeignKey, Date, Time
from sqlalchemy.orm import relationship
from .db import Base

class Booking(Base):
    __tablename__ = "Booking"

    id = Column(Integer, primary_key=True)
    name_client = Column(String, nullable=False)
    phone = Column(Integer, nullable=False)
    mail = Column(String, nullable=False)
    date = Column(Date, nullable=False)
    time = Column(Time, nullable=False)

    car_id = Column(Integer, ForeignKey("Car.id", ondelete="CASCADE"), nullable=False)
    car = relationship("Car", back_populates="bookings")
