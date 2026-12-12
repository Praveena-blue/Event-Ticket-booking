from sqlalchemy import text

from app.database import get_engine


def test_database_connection_works():
    engine = get_engine()
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        assert result.scalar() == 1