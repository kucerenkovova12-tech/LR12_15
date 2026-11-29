import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    database_url: str = os.getenv("DATABASE_URL", "sqlite:///./marketplace.db")
    api_key: str = os.getenv("API_KEY", "dev-key")


settings = Settings()
