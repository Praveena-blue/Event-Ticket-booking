from fastapi import FastAPI

from app.models import event, user  # noqa: F401  (makes sure tables are registered)
from app.routers import auth, events

app = FastAPI(title="Event Ticket Booking System")
app.include_router(auth.router)
app.include_router(events.router)


@app.get("/health")
def health_check():
    return {"status": "ok"}