from sqlalchemy import Column, DateTime, Float, Integer, String

from app.database import Base


class Event(Base):
    """An event people can book tickets for."""

    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)
    event_code = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=False)
    venue = Column(String, nullable=False)
    category = Column(String, nullable=False)
    date_time = Column(DateTime, nullable=False)
    ticket_price = Column(Float, nullable=False)
    seats_available = Column(Integer, nullable=False)