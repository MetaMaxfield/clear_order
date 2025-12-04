from pydantic import Field
from pydantic_settings import BaseSettings
from src.config.database import DatabaseSettings


class Settings(BaseSettings):
    """
    Main application settings that combines all configuration objects.

    This class serves as a facade that provides access to all configuration
    sections of the application. Each configuration section is responsible
    for a specific domain (database, redis, cors, etc.).
    """

    database: DatabaseSettings = Field(default_factory=DatabaseSettings)

    @property
    def database_url(self) -> str:
        """Get database URL."""
        return str(self.database.database_url)


settings = Settings()
