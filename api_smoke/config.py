from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    base_url: str = "https://jsonplaceholder.typicode.com"
    timeout: int = 5
    report_path: str = "reports/latest.json"

    model_config = SettingsConfigDict(
        env_prefix="API_SMOKE_",
        env_file=".env",
        extra="ignore",
    )
