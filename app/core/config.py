from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "Address Book API"
    API_V1_STR: str = "/api/v1"

    DATABASE_URL: str = "sqlite:///./addresses.db"

    LOG_LEVEL: str = "INFO"

    class Config:
        env_file = ".env"


settings = Settings()