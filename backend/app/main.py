from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.models import booking, event, user  # noqa: F401  (registers the tables)
from app.routers import auth, bookings, events

app = FastAPI(title="Event Ticket Booking System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(events.router)
app.include_router(bookings.router)


@app.get("/health")
def health_check():
    return {"status": "ok"}