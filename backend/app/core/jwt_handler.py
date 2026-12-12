from datetime import datetime, timedelta, timezone

import jwt

# TODO: move the secret into a .env file later. Never commit a real secret.
SECRET_KEY = "change-this-secret-in-env-file-use-32-plus-bytes"
ALGORITHM = "HS256"
TOKEN_EXPIRE_MINUTES = 60


def create_access_token(user_id: int, role: str) -> str:
    """Create a signed JWT that identifies the user and their role."""
    expires = datetime.now(timezone.utc) + timedelta(minutes=TOKEN_EXPIRE_MINUTES)
    payload = {"sub": str(user_id), "role": role, "exp": expires}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def decode_access_token(token: str) -> dict:
    """Return the token payload, or raise jwt.PyJWTError if it is invalid or expired."""
    return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])