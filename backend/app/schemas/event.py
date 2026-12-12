from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class EventCreate(BaseModel):
    event_code: str = Field(min_length=1)
    name: str = Field(min_length=1)
    venue: str = Field(min_length=1)
    category: str = Field(min_length=1)
    date_time: datetime
    ticket_price: float = Field(ge=0)
    seats_available: int = Field(ge=0)


class EventOut(EventCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
class AddSeatsRequest(BaseModel):
    # strict=True rejects decimals like 2.5 and text like "ten".
    seats: int = Field(gt=0, strict=True)