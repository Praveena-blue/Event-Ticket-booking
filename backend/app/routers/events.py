from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user, require_admin
from app.database import get_db
from app.models.event import Event
from app.schemas.event import EventCreate, EventOut

router = APIRouter(prefix="/api/events", tags=["events"])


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