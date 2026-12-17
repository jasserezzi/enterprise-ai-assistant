from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Enterprise AI Assistant"
    app_version: str = "0.1.0"
    environment: str = "development"
    jwt_secret_key: str
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    database_url: str

    model_config = SettingsConfigDict(
        env_file="../.env",
        extra="ignore",
        
    )


settings = Settings()