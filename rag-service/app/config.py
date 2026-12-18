from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    service_token: str = "dev-service-token"
    database_url: str = "postgresql://fcps:fcps_dev@localhost:5432/fcps"
    anthropic_api_key: str = ""


@lru_cache
def get_settings() -> Settings:
    return Settings()
