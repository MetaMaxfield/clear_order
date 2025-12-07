from collections.abc import AsyncIterator

from dishka import Provider, Scope, provide
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
)


from src.application.interfaces.mappers import OrderDtoEntityMapperProtocol
from src.application.interfaces.repositories import OrderRepositoryProtocol
from src.application.interfaces.uow import UnitOfWorkProtocol
from src.application.mappers import OrderDtoEntityMapper
from src.application.use_cases.get_artifact_from_repo import GetOrderFromRepoUseCase
from src.infrastructure.db.mappers.order_db_mapper import OrderDBMapper
from src.infrastructure.db.repositories.order import OrderRepositorySQLAlchemy
from src.infrastructure.db.session import create_engine, get_session_factory
from src.config.settings import Settings
from src.infrastructure.db.uow import UnitOfWorkSQLAlchemy
from src.presentation.api.rest.v1.mappers.order_mapper import OrderPresentationMapper


class SettingsProvider(Provider):
    """
    Provides application settings.
    """

    @provide(scope=Scope.APP)
    def get_settings(self) -> Settings:
        """
        Provides the Settings instance.
        """
        return Settings()


class DatabaseProvider(Provider):
    """
    Provides database-related dependencies, such as session factory and sessions.
    """

    @provide(scope=Scope.APP)
    async def get_session_factory(
        self, settings: Settings
    ) -> AsyncIterator[async_sessionmaker[AsyncSession]]:
        """
        Provides an asynchronous session factory for SQLAlchemy.
        """
        engine = create_engine(str(settings.database_url), is_echo=settings.debug)
        session_factory = get_session_factory(engine)
        try:
            yield session_factory
        finally:
            await engine.dispose()

    @provide(scope=Scope.REQUEST)
    async def get_session(
        self, factory: async_sessionmaker[AsyncSession]
    ) -> AsyncIterator[AsyncSession]:
        """
        Provides an asynchronous SQLAlchemy session.
        """
        async with factory() as session:
            yield session


class MapperProvider(Provider):
    """
    Provides various mapper implementations for different layers.
    """

    @provide(scope=Scope.APP)
    def get_order_db_mapper(self) -> OrderDBMapper:
        return OrderDBMapper()

    @provide(scope=Scope.REQUEST)
    def get_presentation_order_mapper(self) -> OrderPresentationMapper:
        return OrderPresentationMapper()

    @provide(scope=Scope.APP)
    def get_order_dto_entity_mapper(self) -> OrderDtoEntityMapperProtocol:
        return OrderDtoEntityMapper()


class UnitOfWorkProvider(Provider):
    """
    Provides Unit of Work implementations.
    """

    @provide(scope=Scope.REQUEST)
    def get_unit_of_work(
        self, session: AsyncSession, repository: OrderRepositoryProtocol
    ) -> UnitOfWorkProtocol:
        return UnitOfWorkSQLAlchemy(session=session, repository=repository)


class RepositoryProvider(Provider):
    """
    Provides repository implementations.
    """

    @provide(scope=Scope.REQUEST)
    def get_order_repository(
        self, session: AsyncSession, mapper: OrderDBMapper
    ) -> OrderRepositoryProtocol:
        return OrderRepositorySQLAlchemy(session=session, mapper=mapper)


class UseCaseProvider(Provider):
    """
    Provides application use cases.
    """

    @provide(scope=Scope.REQUEST)
    def get_get_order_from_repo_use_case(
        self, uow: UnitOfWorkProtocol, order_mapper: OrderDtoEntityMapperProtocol
    ) -> GetOrderFromRepoUseCase:
        return GetOrderFromRepoUseCase(uow=uow, order_mapper=order_mapper)
