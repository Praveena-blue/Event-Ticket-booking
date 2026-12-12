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