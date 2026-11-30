from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    database_url: str = "postgresql+asyncpg://cos:cos@localhost:5432/cos"
    temporal_address: str = "localhost:7233"
    mode: Literal["demo", "live"] = "demo"
    model_id: str = "gpt-4.1-mini"
    openai_api_key: str = ""
    owner_timezone: str = "Europe/London"


settings = Settings()
QUEUE = "personal-cos"
