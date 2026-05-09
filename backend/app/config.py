import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "AI 对比分析平台"
    DEBUG: bool = True
    DATABASE_URL: str = "sqlite:///./ai_duibi.db"

    class Config:
        env_file = ".env"


settings = Settings()
