import bcrypt


def hash_password(password: str) -> str:
    """Turn a plain password into a safe hash."""
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()


def verify_password(password: str, password_hash: str) -> bool:
    """Check a plain password against a stored hash."""
    return bcrypt.checkpw(password.encode(), password_hash.encode())