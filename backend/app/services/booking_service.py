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
def list_user_bookings(db: Session, user_id: int) -> list[Booking]:
    """Return the bookings made by one user, newest first."""
    return (
        db.query(Booking)
        .filter(Booking.user_id == user_id)
        .order_by(Booking.booked_at.desc())
        .all()
    )


def cancel_booking(db: Session, user_id: int, booking_id: int) -> Booking:
    """Cancel a booking: only the owner, only once, only before the event starts."""
    booking = db.get(Booking, booking_id)
    if booking is None:
        raise HTTPException(status_code=404, detail="Booking not found")

    if booking.user_id != user_id:
        raise HTTPException(status_code=403, detail="You can only cancel your own bookings")

    if booking.status == "CANCELLED":
        raise HTTPException(status_code=400, detail="Booking is already cancelled")

    event = db.get(Event, booking.event_id)
    if event is None or event.date_time <= datetime.now():
        raise HTTPException(status_code=400, detail="Event has already started")

    booking.status = "CANCELLED"
    event.seats_available += booking.tickets  # return the tickets to the event
    db.commit()
    db.refresh(booking)
    return booking