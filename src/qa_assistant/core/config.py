from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = Field(default="qa-assistant", alias="APP_NAME")
    app_env: str = Field(default="dev", alias="APP_ENV")
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")
    llm_provider: str = Field(default="mock", alias="LLM_PROVIDER")
    openai_api_key: str = Field(default="", alias="OPENAI_API_KEY")
    openai_base_url: str = Field(default="https://api.openai.com/v1", alias="OPENAI_BASE_URL")
    openai_model: str = Field(default="gpt-4.1-mini", alias="OPENAI_MODEL")
    top_k: int = Field(default=3, alias="TOP_K", ge=1, le=10)
    max_history_turns: int = Field(default=6, alias="MAX_HISTORY_TURNS", ge=1, le=20)
    request_timeout_seconds: int = Field(default=30, alias="REQUEST_TIMEOUT_SECONDS", ge=5, le=120)


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()

