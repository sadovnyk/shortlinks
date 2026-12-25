from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str = "postgresql+psycopg://app:app@localhost:5432/shortlinks"
    app_env: str = "local"
    # Сюди під час збірки Docker-образу потрапляє SHA коміту (див. Dockerfile)
    app_version: str = "dev"


settings = Settings()
