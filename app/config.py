from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Telemetry Ingest Service"
    max_batch_items: int = Field(default=50_000, gt=0)

    model_config = SettingsConfigDict(env_prefix="TELEMETRY_")


settings = Settings()
