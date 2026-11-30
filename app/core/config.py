from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    database_url: str
    # jwt_secret: str = Field(min_length=32)
    # jwt_expire_minutes: int = 15
    jwt_expire_seconds: int = 900
    jwt_issuer: str = "userauthservice"
    jwt_audience: str = "shopnest-api"
    sql_echo : bool = False
    google_client_id: str
    google_client_secret: str
    session_secret: str = Field(min_length=32)


settings = Settings()