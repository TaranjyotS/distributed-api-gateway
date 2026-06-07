from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "distributed-api-gateway"
    environment: str = "local"
    database_url: str = "sqlite:///./gateway.db"
    redis_url: str = "redis://localhost:6379/0"
    jwt_secret_key: str = "change-me-in-production"
    jwt_algorithm: str = "HS256"
    admin_api_key: str = "dev-admin-key"
    default_timeout_seconds: float = 3.0
    rate_limit_default_per_minute: int = 60
    cache_default_ttl_seconds: int = 30

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


@lru_cache
def get_settings() -> Settings:
    return Settings()
