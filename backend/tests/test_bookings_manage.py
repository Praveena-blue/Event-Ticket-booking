from datetime import datetime, timedelta

from app.database import get_db
from app.main import app
from app.models.event import Event


def future_date(days=7):
    return (datetime.now() + timedelta(days=days)).isoformat()


def make_event(client, headers, **overrides):
    data = {
        "event_code": "EVT001",
        "name": "Rock Night",
        "venue": "City Arena",
        "category": "concert",
        "date_time": future_date(),
        "ticket_price": 500.0,
        "seats_available": 10,
    }
    data.update(overrides)
    return client.post("/api/events", json=data, headers=headers).json()


def book(client, headers, event_id, tickets):
    return client.post(
        f"/api/events/{event_id}/book", json={"tickets": tickets}, headers=headers
    ).json()


def seats_left(client, headers, event_id):
    events = client.get("/api/events", headers=headers).json()
    return next(e["seats_available"] for e in events if e["id"] == event_id)


def other_user_headers(client):
    client.post(
        "/api/auth/register",
        json={"name": "Ravi", "email": "ravi@example.com", "password": "Secret123"},
    )
    token = client.post(
        "/api/auth/login", json={"email": "ravi@example.com", "password": "Secret123"}
    ).json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_my_bookings_returns_only_my_bookings(client, admin_headers, user_headers):
    event = make_event(client, admin_headers)
    book(client, user_headers, event["id"], 2)
    ravi = other_user_headers(client)
    book(client, ravi, event["id"], 1)

    response = client.get("/api/bookings/me", headers=user_headers)
    assert response.status_code == 200
    assert [b["tickets"] for b in response.json()] == [2]


def test_my_bookings_requires_token(client):
    assert client.get("/api/bookings/me").status_code == 401


def test_owner_can_cancel_and_seats_return(client, admin_headers, user_headers):
    event = make_event(client, admin_headers)
    booking = book(client, user_headers, event["id"], 4)
    assert seats_left(client, user_headers, event["id"]) == 6

    response = client.post(f"/api/bookings/{booking['id']}/cancel", headers=user_headers)
    assert response.status_code == 200
    assert response.json()["status"] == "CANCELLED"
    assert seats_left(client, user_headers, event["id"]) == 10


def test_cannot_cancel_twice(client, admin_headers, user_headers):
    event = make_event(client, admin_headers)
    booking = book(client, user_headers, event["id"], 1)
    client.post(f"/api/bookings/{booking['id']}/cancel", headers=user_headers)
    response = client.post(f"/api/bookings/{booking['id']}/cancel", headers=user_headers)
    assert response.status_code == 400
    assert seats_left(client, user_headers, event["id"]) == 10


def test_other_user_cannot_cancel(client, admin_headers, user_headers):
    event = make_event(client, admin_headers)
    booking = book(client, user_headers, event["id"], 1)
    ravi = other_user_headers(client)
    response = client.post(f"/api/bookings/{booking['id']}/cancel", headers=ravi)
    assert response.status_code == 403
    assert seats_left(client, user_headers, event["id"]) == 9


def test_cannot_cancel_after_event_started(client, admin_headers, user_headers):
    event = make_event(client, admin_headers)
    booking = book(client, user_headers, event["id"], 1)

    # Move the event into the past directly in the test database.
    db = next(app.dependency_overrides[get_db]())
    db.get(Event, event["id"]).date_time = datetime.now() - timedelta(hours=1)
    db.commit()
    db.close()

    response = client.post(f"/api/bookings/{booking['id']}/cancel", headers=user_headers)
    assert response.status_code == 400


def test_cancel_missing_booking_returns_404(client, user_headers):
    response = client.post("/api/bookings/9999/cancel", headers=user_headers)
    assert response.status_code == 404


def test_cancel_requires_token(client):
    assert client.post("/api/bookings/1/cancel").status_code == 401