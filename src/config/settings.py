from pydantic import Field
from pydantic_settings import BaseSettings
from src.config.app import AppSettings
from src.config.database import DatabaseSettings


class Settings(BaseSettings):
    app: AppSettings = Field(default_factory=AppSettings)
    database: DatabaseSettings = Field(default_factory=DatabaseSettings)

    @property
    def database_url(self) -> str:
        return str(self.database.database_url)

    @property
    def debug(self) -> bool:
        return self.app.debug


settings = Settings()
