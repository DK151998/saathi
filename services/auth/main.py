"""Saathi Auth Service — handles signup, login, and token issuance."""
from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.security import OAuth2PasswordBearer

from models import SignupRequest, LoginRequest, TokenResponse, UserResponse
from auth_utils import (
    hash_password,
    verify_password,
    create_access_token,
    decode_access_token,
)

app = FastAPI(title="Saathi Auth Service", version="0.1.0")

# In-memory "database" for Day 3 — we'll replace with PostgreSQL on Day 6
fake_users_db: dict[str, dict] = {}

# Tells FastAPI how clients send their JWT (Bearer header)
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


@app.get("/health")
def health_check():
    """Liveness probe — used by Kubernetes later."""
    return {"status": "ok"}


@app.post("/signup", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
def signup(req: SignupRequest):
    if req.email in fake_users_db:
        raise HTTPException(status_code=400, detail="Email already registered")
    fake_users_db[req.email] = {
        "email": req.email,
        "hashed_password": hash_password(req.password),
    }
    token = create_access_token(req.email)
    return TokenResponse(access_token=token)


@app.post("/login", response_model=TokenResponse)
def login(req: LoginRequest):
    user = fake_users_db.get(req.email)
    if not user or not verify_password(req.password, user["hashed_password"]):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    token = create_access_token(req.email)
    return TokenResponse(access_token=token)


def get_current_user_email(token: str = Depends(oauth2_scheme)) -> str:
    """Dependency that extracts and validates the JWT from the Authorization header."""
    email = decode_access_token(token)
    if not email or email not in fake_users_db:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return email


@app.get("/me", response_model=UserResponse)
def get_me(email: str = Depends(get_current_user_email)):
    """Returns the email of the currently logged-in user. Requires a valid JWT."""
    return UserResponse(email=email)
