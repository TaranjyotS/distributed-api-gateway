import hashlib
import secrets
from datetime import datetime, timedelta, timezone
from jose import jwt
from fastapi import Header, HTTPException, status
from sqlalchemy.orm import Session
from app.core.config import get_settings
from app.models.entities import ApiKey, Client

settings = get_settings()


def hash_api_key(raw_key: str) -> str:
    return hashlib.sha256(raw_key.encode("utf-8")).hexdigest()


def generate_api_key() -> str:
    return f"dag_{secrets.token_urlsafe(32)}"


def create_access_token(subject: str, role: str, expires_minutes: int = 60) -> str:
    payload = {
        "sub": subject,
        "role": role,
        "exp": datetime.now(timezone.utc) + timedelta(minutes=expires_minutes),
    }
    return jwt.encode(payload, settings.jwt_secret_key, algorithm=settings.jwt_algorithm)


def verify_jwt(token: str) -> dict:
    try:
        return jwt.decode(token, settings.jwt_secret_key, algorithms=[settings.jwt_algorithm])
    except Exception as exc:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid JWT") from exc


def require_admin(x_admin_key: str | None = Header(default=None)) -> None:
    if x_admin_key != settings.admin_api_key:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Admin API key required")


def authenticate_api_key(db: Session, api_key: str | None) -> Client | None:
    if not api_key:
        return None
    prefix = api_key[:12]
    hashed = hash_api_key(api_key)
    record = db.query(ApiKey).filter(ApiKey.key_prefix == prefix, ApiKey.hashed_key == hashed, ApiKey.active.is_(True)).first()
    if not record or not record.client.active:
        return None
    return record.client
