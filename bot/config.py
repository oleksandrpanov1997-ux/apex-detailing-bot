from functools import lru_cache

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    bot_token: str = ""
    admin_chat_id: int = 0
    ai_api_key: str = ""
    database_url: str = "sqlite+aiosqlite:///./data/leads.db"
    ai_provider: str = "openai"
    ai_model: str = ""

    @field_validator("ai_api_key", mode="before")
    @classmethod
    def empty_key_as_blank(cls, value: object) -> object:
        if value is None:
            return ""
        return value

    @field_validator("ai_provider", mode="before")
    @classmethod
    def normalize_provider(cls, value: object) -> object:
        if value is None or str(value).strip() == "":
            return "openai"
        return str(value).strip().lower()

    @property
    def has_ai_key(self) -> bool:
        return bool(self.ai_api_key.strip())

    @property
    def resolved_ai_model(self) -> str:
        if self.ai_model.strip():
            return self.ai_model.strip()
        if self.ai_provider == "gemini":
            return "gemini-2.0-flash"
        return "gpt-4o-mini"


@lru_cache
def get_settings() -> Settings:
    return Settings()
