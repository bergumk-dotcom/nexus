import os
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    APP_ENV: str = "development"
    PORT: int = 8000
    MONGODB_URI: str
    DATABASE_NAME: str = "welcome_db"
    JWT_SECRET: str
    JWT_EXPIRES_IN: int = 86400
    CORS_ORIGINS: str = "http://localhost:5173,http://localhost:5137,http://localhost:3000"

    # Try to load from backend/.env if running from root, or .env if running from backend/
    model_config = SettingsConfigDict(env_file=("backend/.env", ".env"), extra="ignore")

settings = Settings()