from dishka import Provider
from src.config.ioc.providers import (
    SettingsProvider,
    DatabaseProvider,
    MapperProvider,
    UnitOfWorkProvider,
    RepositoryProvider,
    UseCaseProvider,
)


def get_providers() -> list[Provider]:
    """
    Returns a list of Dishka providers for dependency injection.

    Returns:
        list[Provider]: A list of configured providers.
    """
    return [
        SettingsProvider(),
        DatabaseProvider(),
        MapperProvider(),
        UnitOfWorkProvider(),
        RepositoryProvider(),
        UseCaseProvider(),
    ]
