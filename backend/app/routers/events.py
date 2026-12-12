from datetime import date, datetime, time
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user, require_admin
from app.database import get_db
from app.models.event import Event
from app.schemas.event import AddSeatsRequest, EventCreate, EventOut

router = APIRouter(prefix="/api/events", tags=["events"])


def _get_event_or_404(db: Session, event_id: int) -> Event:
    event = db.get(Event, event_id)
    if event is None:
        raise HTTPException(status_code=404, detail="Event not found")
    return event


@router.post("", response_model=EventOut, status_code=status.HTTP_201_CREATED)
def create_event(
    payload: EventCreate,
    db: Session = Depends(get_db),
    _admin=Depends(require_admin),
):
    """Add a new event (admin only). Event codes must be unique."""
    if db.query(Event).filter(Event.event_code == payload.event_code).first():
        raise HTTPException(status_code=409, detail="Event code already exists")

    event = Event(**payload.model_dump())
    db.add(event)
    db.commit()
    db.refresh(event)
    return event


@router.get("", response_model=list[EventOut])
def list_upcoming_events(
    db: Session = Depends(get_db),
    _user=Depends(get_current_user),
):
    """List events that have not started yet, soonest first."""
    return (
        db.query(Event)
        .filter(Event.date_time > datetime.now())
        .order_by(Event.date_time)
        .all()
    )


@router.put("/{event_id}", response_model=EventOut)
def update_event(
    event_id: int,
    payload: EventCreate,
    db: Session = Depends(get_db),
    _admin=Depends(require_admin),
):
    """Update an event (admin only). The new event code must not belong to another event."""
    event = _get_event_or_404(db, event_id)

    clash = (
        db.query(Event)
        .filter(Event.event_code == payload.event_code, Event.id != event_id)
        .first()
    )
    if clash:
        raise HTTPException(status_code=409, detail="Event code already exists")

    for field, value in payload.model_dump().items():
        setattr(event, field, value)
    db.commit()
    db.refresh(event)
    return event


@router.delete("/{event_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_event(
    event_id: int,
    db: Session = Depends(get_db),
    _admin=Depends(require_admin),
):
    """Delete an event (admin only)."""
    event = _get_event_or_404(db, event_id)
    db.delete(event)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.post("/{event_id}/add-seats", response_model=EventOut)
def add_seats(
    event_id: int,
    payload: AddSeatsRequest,
    db: Session = Depends(get_db),
    _admin=Depends(require_admin),
):
    """Add seats to an event (admin only)."""
    event = _get_event_or_404(db, event_id)
    event.seats_available += payload.seats
    db.commit()
    db.refresh(event)
    return event
@router.get("/search", response_model=list[EventOut])
def search_events(
    name: Optional[str] = None,
    venue: Optional[str] = None,
    category: Optional[str] = None,
    date_from: Optional[date] = None,
    date_to: Optional[date] = None,
    min_price: Optional[float] = Query(default=None, ge=0),
    max_price: Optional[float] = Query(default=None, ge=0),
    db: Session = Depends(get_db),
    _user=Depends(get_current_user),
):
    """Search upcoming events. Every filter is optional and filters combine."""
    query = db.query(Event).filter(Event.date_time > datetime.now())

    if name:
        query = query.filter(Event.name.ilike(f"%{name}%"))
    if venue:
        query = query.filter(Event.venue.ilike(f"%{venue}%"))
    if category:
        query = query.filter(Event.category.ilike(category))
    if date_from:
        query = query.filter(Event.date_time >= datetime.combine(date_from, time.min))
    if date_to:
        query = query.filter(Event.date_time <= datetime.combine(date_to, time.max))
    if min_price is not None:
        query = query.filter(Event.ticket_price >= min_price)
    if max_price is not None:
        query = query.filter(Event.ticket_price <= max_price)

    return query.order_by(Event.date_time).all()