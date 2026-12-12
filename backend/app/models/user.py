from sqlalchemy import Column, Integer, String

from app.database import Base


class User(Base):
    """A person who can log in and book tickets."""

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    role = Column(String, nullable=False, default="USER")  # USER or ADMIN