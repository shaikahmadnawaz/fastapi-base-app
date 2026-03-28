from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "fastapi-base-app"
    app_env: str = "dev"
    app_version: str = "0.1.0"
    git_sha: str = "local"
    database_url: str | None = None
    database_required: bool = False

    model_config = SettingsConfigDict(
        env_file="../.env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )


settings = Settings()
