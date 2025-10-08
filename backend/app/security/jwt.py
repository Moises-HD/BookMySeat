from datetime import datetime, timedelta, timezone
from jose import jwt
from app.config import settings


ROTATION_CLAIM = "rot"


def _encode(payload: dict, minutes=None, days=None):
    now = datetime.now(timezone.utc)
    exp = now + (timedelta(minutes=minutes) if minutes else timedelta(days=days))
    payload = payload | {"iat": int(now.timestamp()), "exp": int(exp.timestamp())}
    return jwt.encode(payload, settings.jwt_secret, algorithm=settings.jwt_algo)


def issue_access(user_id: int, scopes: list[str]):
    return _encode({"sub": str(user_id), "scopes": scopes}, minutes=settings.access_token_min)


def issue_refresh(user_id: int, rotation_id: str):
    return _encode({"sub": str(user_id), ROTATION_CLAIM: rotation_id}, days=settings.refresh_token_days)