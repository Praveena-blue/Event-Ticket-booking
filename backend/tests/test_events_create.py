from datetime import datetime, timedelta


def future_date(days=7):
    return (datetime.now() + timedelta(days=days)).isoformat()


def event_payload(**overrides):
    data = {
        "event_code": "EVT001",
        "name": "Rock Night",
        "venue": "City Arena",
        "category": "concert",
        "date_time": future_date(),
        "ticket_price": 500.0,
        "seats_available": 100,
    }
    data.update(overrides)
    return data


def test_admin_can_create_event(client, admin_headers):
    response = client.post("/api/events", json=event_payload(), headers=admin_headers)
    assert response.status_code == 201
    assert response.json()["event_code"] == "EVT001"


def test_normal_user_cannot_create_event(client, user_headers):
    response = client.post("/api/events", json=event_payload(), headers=user_headers)
    assert response.status_code == 403


def test_create_event_without_token_is_rejected(client):
    response = client.post("/api/events", json=event_payload())
    assert response.status_code == 401


def test_duplicate_event_code_is_rejected(client, admin_headers):
    client.post("/api/events", json=event_payload(), headers=admin_headers)
    response = client.post("/api/events", json=event_payload(name="Other"), headers=admin_headers)
    assert response.status_code == 409


def test_list_events_shows_only_upcoming(client, admin_headers, user_headers):
    client.post("/api/events", json=event_payload(event_code="FUT1"), headers=admin_headers)
    client.post(
        "/api/events",
        json=event_payload(event_code="OLD1", date_time=future_date(days=-3)),
        headers=admin_headers,
    )
    response = client.get("/api/events", headers=user_headers)
    assert response.status_code == 200
    codes = [e["event_code"] for e in response.json()]
    assert codes == ["FUT1"]