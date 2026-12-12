from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user
from app.database import get_db
from app.models.user import User
from app.schemas.booking import BookingOut, BookingRequest
from app.services import booking_service

router = APIRouter(tags=["bookings"])


@router.post(
    "/api/events/{event_id}/book",
    response_model=BookingOut,
    status_code=status.HTTP_201_CREATED,
)
def book_event(
    event_id: int,
    payload: BookingRequest,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    """Book tickets for an event."""
    return booking_service.book_tickets(db, user.id, event_id, payload.tickets)


@router.get("/api/bookings/me", response_model=list[BookingOut])
def my_bookings(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    """List the logged-in user's bookings."""
    return booking_service.list_user_bookings(db, user.id)


@router.post("/api/bookings/{booking_id}/cancel", response_model=BookingOut)
def cancel_booking(
    booking_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    """Cancel one of your own bookings (before the event starts)."""
    return booking_service.cancel_booking(db, user.id, booking_id)