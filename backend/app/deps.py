from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
import jwt, os
from sqlmodel import Session, select
from app.db import get_session
from app.models import User

oauth2 = OAuth2PasswordBearer(tokenUrl="/auth/login")
JWT_SECRET = os.getenv("JWT_SECRET", "change_me")
JWT_ALGO = os.getenv("JWT_ALGO", "HS256")

def get_current_user(token: str = Depends(oauth2), session: Session = Depends(get_session)) -> User:
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGO])
        user_id = int(payload.get("sub"))
    except Exception:
        raise HTTPException(401, "Invalid token")
    user = session.exec(select(User).where(User.id == user_id)).first()
    if not user:
        raise HTTPException(401, "User not found")
    return user
