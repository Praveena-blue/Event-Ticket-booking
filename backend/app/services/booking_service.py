from datetime import datetime

from fastapi import HTTPException
from sqlalchemy import update
from sqlalchemy.orm import Session

from app.models.booking import Booking
from app.models.event import Event


def book_tickets(db: Session, user_id: int, event_id: int, tickets: int) -> Booking:
    """Book tickets: check the rules, reduce seats, and store the booking."""
    event = db.get(Event, event_id)
    if event is None:
        raise HTTPException(status_code=404, detail="Event not found")

    if event.date_time <= datetime.now():
        raise HTTPException(status_code=400, detail="This event has already started")

    # Atomic update: seats only drop if enough are left, so two people
    # booking the last seats at the same time cannot oversell.
    result = db.execute(
        update(Event)
        .where(Event.id == event_id, Event.seats_available >= tickets)
        .values(seats_available=Event.seats_available - tickets)
    )
    if result.rowcount == 0:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail=f"Only {event.seats_available} seats available",
        )

    booking = Booking(
        user_id=user_id,
        event_id=event_id,
        tickets=tickets,
        total_price=event.ticket_price * tickets,
        booked_at=datetime.now(),
        status="CONFIRMED",
    )
    db.add(booking)
    db.commit()
    db.refresh(booking)
    return booking