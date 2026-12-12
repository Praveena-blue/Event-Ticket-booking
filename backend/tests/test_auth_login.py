def register_user(client):
    client.post(
        "/api/auth/register",
        json={"name": "Asha", "email": "asha@example.com", "password": "Secret123"},
    )


def test_login_returns_token(client):
    register_user(client)
    response = client.post(
        "/api/auth/login",
        json={"email": "asha@example.com", "password": "Secret123"},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["token_type"] == "bearer"
    assert body["access_token"]


def test_login_wrong_password_is_rejected(client):
    register_user(client)
    response = client.post(
        "/api/auth/login",
        json={"email": "asha@example.com", "password": "WrongPass1"},
    )
    assert response.status_code == 401


def test_login_unknown_email_is_rejected(client):
    response = client.post(
        "/api/auth/login",
        json={"email": "nobody@example.com", "password": "Secret123"},
    )
    assert response.status_code == 401