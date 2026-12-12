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


def create_event(client, headers, **overrides):
    return client.post("/api/events", json=event_payload(**overrides), headers=headers).json()


def test_admin_can_update_event(client, admin_headers):
    event = create_event(client, admin_headers)
    response = client.put(
        f"/api/events/{event['id']}",
        json=event_payload(name="Rock Night 2"),
        headers=admin_headers,
    )
    assert response.status_code == 200
    assert response.json()["name"] == "Rock Night 2"


def test_update_with_existing_code_is_rejected(client, admin_headers):
    create_event(client, admin_headers, event_code="A1")
    second = create_event(client, admin_headers, event_code="B2")
    response = client.put(
        f"/api/events/{second['id']}",
        json=event_payload(event_code="A1"),
        headers=admin_headers,
    )
    assert response.status_code == 409


def test_normal_user_cannot_update_event(client, admin_headers, user_headers):
    event = create_event(client, admin_headers)
    response = client.put(
        f"/api/events/{event['id']}", json=event_payload(), headers=user_headers
    )
    assert response.status_code == 403


def test_update_missing_event_returns_404(client, admin_headers):
    response = client.put("/api/events/9999", json=event_payload(), headers=admin_headers)
    assert response.status_code == 404


def test_admin_can_delete_event(client, admin_headers):
    event = create_event(client, admin_headers)
    response = client.delete(f"/api/events/{event['id']}", headers=admin_headers)
    assert response.status_code == 204
    again = client.delete(f"/api/events/{event['id']}", headers=admin_headers)
    assert again.status_code == 404


def test_normal_user_cannot_delete_event(client, admin_headers, user_headers):
    event = create_event(client, admin_headers)
    response = client.delete(f"/api/events/{event['id']}", headers=user_headers)
    assert response.status_code == 403


def test_admin_can_add_seats(client, admin_headers):
    event = create_event(client, admin_headers, seats_available=100)
    response = client.post(
        f"/api/events/{event['id']}/add-seats", json={"seats": 50}, headers=admin_headers
    )
    assert response.status_code == 200
    assert response.json()["seats_available"] == 150


def test_add_seats_must_be_positive_whole_number(client, admin_headers):
    event = create_event(client, admin_headers)
    for bad in (0, -5, 2.5, "ten"):
        response = client.post(
            f"/api/events/{event['id']}/add-seats", json={"seats": bad}, headers=admin_headers
        )
        assert response.status_code == 422


def test_normal_user_cannot_add_seats(client, admin_headers, user_headers):
    event = create_event(client, admin_headers)
    response = client.post(
        f"/api/events/{event['id']}/add-seats", json={"seats": 5}, headers=user_headers
    )
    assert response.status_code == 403