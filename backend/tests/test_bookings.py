from datetime import datetime, timedelta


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
    )


def seats_left(client, headers, event_id):
    events = client.get("/api/events", headers=headers).json()
    return next(e["seats_available"] for e in events if e["id"] == event_id)


def test_booking_reduces_seats_and_stores_total_price(client, admin_headers, user_headers):
    event = make_event(client, admin_headers)
    response = book(client, user_headers, event["id"], 3)
    assert response.status_code == 201
    body = response.json()
    assert body["tickets"] == 3
    assert body["total_price"] == 1500.0
    assert body["status"] == "CONFIRMED"
    assert seats_left(client, user_headers, event["id"]) == 7


def test_booking_more_than_available_is_rejected(client, admin_headers, user_headers):
    event = make_event(client, admin_headers, seats_available=2)
    response = book(client, user_headers, event["id"], 5)
    assert response.status_code == 400
    assert seats_left(client, user_headers, event["id"]) == 2


def test_invalid_ticket_counts_are_rejected(client, admin_headers, user_headers):
    event = make_event(client, admin_headers)
    for bad in (0, -1, 1.5, "two", None):
        response = client.post(
            f"/api/events/{event['id']}/book", json={"tickets": bad}, headers=user_headers
        )
        assert response.status_code == 422
    missing = client.post(f"/api/events/{event['id']}/book", json={}, headers=user_headers)
    assert missing.status_code == 422
    assert seats_left(client, user_headers, event["id"]) == 10


def test_booking_past_event_is_rejected(client, admin_headers, user_headers):
    event = make_event(client, admin_headers, date_time=future_date(days=-2))
    response = book(client, user_headers, event["id"], 1)
    assert response.status_code == 400


def test_booking_without_token_is_rejected(client, admin_headers):
    event = make_event(client, admin_headers)
    response = client.post(f"/api/events/{event['id']}/book", json={"tickets": 1})
    assert response.status_code == 401


def test_booking_missing_event_returns_404(client, user_headers):
    response = book(client, user_headers, 9999, 1)
    assert response.status_code == 404