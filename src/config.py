import datetime
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

CURRENT_DIR = Path(__file__).resolve().parent
ENV_PATH = CURRENT_DIR / ".env"

class Settings(BaseSettings):
    DATABASE_URL: str
    JWT_SECRET : str
    JWT_ALGO : str
    EXPIRY : int

    model_config = SettingsConfigDict(
        env_file=ENV_PATH,
        extra="ignore"
    )

Config = Settings()#type:ignore