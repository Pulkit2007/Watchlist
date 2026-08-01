# utils.py

from datetime import datetime, timedelta, timezone
from src.config import Config
import jwt
from passlib.context import CryptContext

SECRET_KEY = Config.JWT_SECRET
ALGORITHM = Config.JWT_ALGO
ACCESS_TOKEN_EXPIRE_MINUTES = Config.EXPIRY

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# ---------------- Password ---------------- #

def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(password: str, hashed_password: str) -> bool:
    return pwd_context.verify(password, hashed_password)


# ---------------- JWT ---------------- #

def create_access_token(data: dict) -> str:
    payload = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    payload["exp"] = expire

    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

    return token


def decode_access_token(token: str) -> dict:
    payload = jwt.decode(
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM],
    )

    return payload

