from typing import Optional
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str
    SECRET_KEY: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int
    OLLAMA_MODEL: str
    TOKEN_LIMIT: int
    TEMPERATURE: float
    TOP_P: float
    Title: str
    ALGORITHM: str
    LIMIT: int

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()