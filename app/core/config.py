from pathlib import Path

from pydantic_settings import BaseSettings

BASE_DIR = Path(__file__).resolve().parent.parent.parent


class Settings(BaseSettings):
    DB_URL: str = "sqlite:///dev.db"
    DB_URL_ASYNC: str = "sqlite+aiosqlite:///dev.db"

    model_config = {
        "env_file": BASE_DIR / ".env",
    }


settings = Settings()
