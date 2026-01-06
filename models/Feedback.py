from sqlalchemy import Column, Integer, String
from .db import Base

class Feedback(Base):
    __tablename__ = "Feedback"

    id = Column(Integer, primary_key=True)
    name_client = Column(String, nullable=False)
    phone = Column(Integer, nullable=False)