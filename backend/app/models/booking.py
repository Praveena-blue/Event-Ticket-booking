from datetime import datetime

from sqlalchemy import Column, DateTime, Float, ForeignKey, Integer, String

from app.database import Base


class Booking(Base):
    """A user's ticket booking for one event."""

    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    event_id = Column(Integer, ForeignKey("events.id"), nullable=False)
    tickets = Column(Integer, nullable=False)
    total_price = Column(Float, nullable=False)  # price at booking time x tickets
    booked_at = Column(DateTime, nullable=False, default=datetime.now)
    status = Column(String, nullable=False, default="CONFIRMED")  # CONFIRMED or CANCELLED