"""
Application configuration using environment variables.

This file centralizes all configurable values so they can be
changed without modifying the source code.
"""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "Second Brain API"
    APP_VERSION: str = "1.0.0"

    DATABASE_URL: str = "sqlite:///second_brain.db"

    LOG_LEVEL: str = "INFO"

    class Config:
        env_file = ".env"


settings = Settings()