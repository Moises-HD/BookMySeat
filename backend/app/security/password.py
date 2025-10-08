from passlib.context import CryptContext
from app.config import settings


schemes = ["argon2"] if settings.password_scheme == "argon2" else ["bcrypt"]
pwd_ctx = CryptContext(schemes=schemes, deprecated="auto")


def hash_password(p: str) -> str: return pwd_ctx.hash(p)


def verify(p: str, h: str) -> bool: return pwd_ctx.verify(p, h)