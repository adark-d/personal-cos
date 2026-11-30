from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    database_url: str = "postgresql+asyncpg://cos:cos@localhost:5434/cos"
    temporal_address: str = "localhost:7233"
    mode: Literal["demo", "live"] = "demo"
    model_id: str = "gpt-4.1-mini"
    openai_api_key: str = Field(
        default="",
        validation_alias="COS_OPENAI_API_KEY",
    )
    owner_timezone: str = "Europe/London"
    workplace_mode: Literal["demo", "mcp"] = "demo"
    openai_base_url: str = Field(
        default="https://api.openai.com/v1",
        validation_alias="COS_OPENAI_BASE_URL",
    )


settings = Settings()
QUEUE = "personal-cos"
