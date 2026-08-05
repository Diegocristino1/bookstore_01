import os
from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "Bookstore API"
    debug: bool = False
    secret_key: str = "change-me-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    database_url: str = "postgresql://bookstore:bookstore@db:5432/bookstore"
    database_ssl_require: bool = False
    auto_create_tables: bool = False

    @property
    def sync_database_url(self) -> str:
        url = self.database_url
        if url.startswith("postgres://"):
            url = url.replace("postgres://", "postgresql://", 1)

        # Cloud Postgres providers typically require SSL in managed runtimes.
        if (
            self.database_ssl_require
            or os.getenv("DYNO")
            or os.getenv("VERCEL")
        ) and "sslmode=" not in url:
            separator = "&" if "?" in url else "?"
            url = f"{url}{separator}sslmode=require"

        return url


@lru_cache
def get_settings() -> Settings:
    return Settings()
