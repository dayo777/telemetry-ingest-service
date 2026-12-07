from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "Telemetry Ingest Service"
    max_batch_items: int = 50000

    class Config:
        env_prefix = "TELEMETRY_"


settings = Settings()
