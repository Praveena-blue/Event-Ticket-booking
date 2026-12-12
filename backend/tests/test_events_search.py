from datetime import datetime, timedelta


def days_from_now(days):
    return (datetime.now() + timedelta(days=days)).isoformat()


def make_event(client, headers, **overrides):
    data = {
        "event_code": "EVT001",
        "name": "Rock Night",
        "venue": "City Arena",
        "category": "concert",
        "date_time": days_from_now(5),
        "ticket_price": 500.0,
        "seats_available": 10,
    }
    data.update(overrides)
    return client.post("/api/events", json=data, headers=headers).json()


def search(client, headers, **params):
    response = client.get("/api/events/search", params=params, headers=headers)
    assert response.status_code == 200
    return [e["event_code"] for e in response.json()]


def seed(client, admin_headers):
    make_event(client, admin_headers, event_code="A", name="Rock Night",
               venue="City Arena", category="concert",
               date_time=days_from_now(5), ticket_price=500)
    make_event(client, admin_headers, event_code="B", name="Tech Summit",
               venue="Expo Hall", category="conference",
               date_time=days_from_now(10), ticket_price=2000)
    make_event(client, admin_headers, event_code="C", name="Derby Match",
               venue="National Stadium", category="sports",
               date_time=days_from_now(20), ticket_price=800)


def test_search_by_name_is_partial_and_case_insensitive(client, admin_headers, user_headers):
    seed(client, admin_headers)
    assert search(client, user_headers, name="rock") == ["A"]


def test_search_by_venue(client, admin_headers, user_headers):
    seed(client, admin_headers)
    assert search(client, user_headers, venue="expo") == ["B"]


def test_search_by_category(client, admin_headers, user_headers):
    seed(client, admin_headers)
    assert search(client, user_headers, category="sports") == ["C"]


def test_search_by_price_range(client, admin_headers, user_headers):
    seed(client, admin_headers)
    codes = search(client, user_headers, min_price=600, max_price=2500)
    assert sorted(codes) == ["B", "C"]


def test_search_by_date_range(client, admin_headers, user_headers):
    seed(client, admin_headers)
    date_from = (datetime.now() + timedelta(days=8)).date().isoformat()
    date_to = (datetime.now() + timedelta(days=15)).date().isoformat()
    assert search(client, user_headers, date_from=date_from, date_to=date_to) == ["B"]


def test_search_combined_filters(client, admin_headers, user_headers):
    seed(client, admin_headers)
    assert search(client, user_headers, category="concert", max_price=600) == ["A"]
    assert search(client, user_headers, category="concert", min_price=600) == []


def test_search_with_no_match_returns_empty_list(client, admin_headers, user_headers):
    seed(client, admin_headers)
    assert search(client, user_headers, name="nothing-like-this") == []


def test_search_requires_token(client):
    assert client.get("/api/events/search").status_code == 401