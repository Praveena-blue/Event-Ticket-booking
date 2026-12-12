"""Create an admin user in the real database. Run once: python create_admin.py"""
from app.database import Base, SessionLocal, engine
from app.models import booking, event, user  # noqa: F401  (registers the tables)
from app.core.security import hash_password
from app.models.user import User

EMAIL = "admin@example.com"
PASSWORD = "Admin12345"

Base.metadata.create_all(bind=engine)
db = SessionLocal()
if db.query(User).filter(User.email == EMAIL).first():
    print("Admin already exists")
else:
    db.add(User(name="Admin", email=EMAIL, password_hash=hash_password(PASSWORD), role="ADMIN"))
    db.commit()
    print(f"Admin created: {EMAIL} / {PASSWORD}")
db.close()