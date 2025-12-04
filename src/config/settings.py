from pydantic import Field
from pydantic_settings import BaseSettings
from src.config.database import DatabaseSettings


class Settings(BaseSettings):
    database: DatabaseSettings = Field(default_factory=DatabaseSettings)

    @property
    def database_url(self) -> str:
        return str(self.database.database_url)


settings = Settings()
