"""Password hashing and JWT helpers."""
from datetime import datetime, timedelta, timezone
from passlib.context import CryptContext
from jose import jwt, JWTError

# Bcrypt password hasher
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# JWT config (HARDCODED for Day 3 — we'll move to Vault later in Week 4!)
SECRET_KEY = "day3-dev-only-change-me-in-production"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60


def hash_password(password: str) -> str:
    """Hash a plaintext password using bcrypt."""
    return pwd_context.hash(password)


def verify_password(plain: str, hashed: str) -> bool:
    """Check if a plaintext password matches a stored hash."""
    return pwd_context.verify(plain, hashed)


def create_access_token(email: str) -> str:
    """Generate a JWT for a given user email, valid for 60 min."""
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    payload = {"sub": email, "exp": expire}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def decode_access_token(token: str) -> str | None:
    """Validate a JWT and return the email it represents, or None if invalid."""
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload.get("sub")
    except JWTError:
        return None
