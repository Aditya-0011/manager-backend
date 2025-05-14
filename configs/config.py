from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Manager Backend"
    mongo_url: str
    mongo_db: str
    pg_url: str
    jwt_secret: str
    environment: str | None = "prod"

    model_config = SettingsConfigDict(env_file=".env")
