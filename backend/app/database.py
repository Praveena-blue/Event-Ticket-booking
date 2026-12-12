from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# SQLite database file stored in the backend folder (not in-memory).
DATABASE_URL = "sqlite:///./event_booking.db"


def get_engine(database_url: str = DATABASE_URL):
    """Create a SQLAlchemy engine for the given database URL."""
    return create_engine(database_url, connect_args={"check_same_thread": False})


engine = get_engine()
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()


def get_db():
    """Give each request its own database session, then close it."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()