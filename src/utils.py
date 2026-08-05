# utils.py
import uuid
import logging
from datetime import datetime, timedelta, timezone
from src.config import Config
import jwt
from passlib.context import CryptContext

SECRET_KEY = Config.JWT_SECRET
ALGORITHM = Config.JWT_ALGO
ACCESS_TOKEN_EXPIRY = Config.EXPIRY

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# ---------------- Password ---------------- #

def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(password: str, hashed_password: str) -> bool:
    return pwd_context.verify(password, hashed_password)


# ---------------- JWT ---------------- #


def create_access_token(
    user_data: dict, expiry: timedelta = None, refresh: bool = False
):
    payload = {}

    payload["user"] = user_data
    payload["exp"] = datetime.now() + (
        expiry if expiry is not None else timedelta(seconds=ACCESS_TOKEN_EXPIRY)
    )
    payload["jti"] = str(uuid.uuid4())

    payload["refresh"] = refresh

    token = jwt.encode(
        payload=payload, key=Config.JWT_SECRET, algorithm=ALGORITHM
    )

    return token


def decode_token(token: str) -> dict:
    try:
        token_data = jwt.decode(
            jwt=token, key=Config.JWT_SECRET, algorithms=[ALGORITHM]
        )

        return token_data

    except jwt.PyJWTError as e:
        logging.exception(e)
        return None


