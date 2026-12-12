from app.core.security import hash_password
from app.models.user import User
import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import sessionmaker

from app.database import Base, get_db, get_engine
from app.main import app

# A separate SQLite file used only by tests.
TEST_DATABASE_URL = "sqlite:///./test_event_booking.db"


@pytest.fixture()
def client():
    """Give each test a fresh, empty database and a test client."""
    engine = get_engine(TEST_DATABASE_URL)
    TestingSession = sessionmaker(bind=engine, autoflush=False, autocommit=False)
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    def override_get_db():
        db = TestingSession()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=engine)
    engine.dispose()
    from app.core.security import hash_password
from app.models.user import User


def _make_headers(client, email, role):
    """Create a user directly in the test database and return login headers."""
    override = list(app.dependency_overrides.values())[0]
    db = next(override())
    db.add(User(name=email, email=email, password_hash=hash_password("Secret123"), role=role))
    db.commit()
    db.close()
    token = client.post(
        "/api/auth/login", json={"email": email, "password": "Secret123"}
    ).json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture()
def admin_headers(client):
    return _make_headers(client, "admin@example.com", "ADMIN")


@pytest.fixture()
def user_headers(client):
    return _make_headers(client, "user@example.com", "USER")