from dataclasses import dataclass
from typing import final
from uuid import UUID

from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload

from src.application.interfaces.repositories import OrderRepositoryProtocol
from src.domain.entities.order import OrderEntity
from src.infrastructure.db.exceptions import (
    RepositoryConflictError,
    RepositorySaveError,
)
from src.infrastructure.db.mappers.order_db_mapper import OrderDBMapper
from src.infrastructure.db.models.order import Order


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class OrderRepositorySQLAlchemy(OrderRepositoryProtocol):
    session: AsyncSession
    mapper: OrderDBMapper

    async def get_by_id(self, id: str | UUID) -> OrderEntity | None:
        try:
            stmt = (
                select(Order)
                .where(Order.inventory_id == id)
                .options(selectinload(Order.statuses))
            )
            result = await self.session.execute(stmt)
            order_model = result.scalar_one_or_none()
            if order_model is None:
                return None
            return self.mapper.to_entity(order_model)
        except SQLAlchemyError as e:
            raise RepositorySaveError(
                f"Failed to retrieve order by id '{id}': {e}"
            ) from e

    async def save(self, order: OrderEntity) -> None:
        try:
            stmt = select(Order).where(Order.id == order.inventory_id)
            result = await self.session.execute(stmt)
            model = result.scalar_one_or_none()

            # if model:
            #     # Update existing model using mapper
            #     self.mapper.update_model_from_entity(model, order)
            # else:

            # Create new model using mapper
            model = self.mapper.to_model(order)

            self.session.add(model)
        except IntegrityError as e:
            raise RepositoryConflictError(
                f"Conflict while saving order '{order.id}': {e}"
            ) from e
        except SQLAlchemyError as e:
            raise RepositorySaveError(f"Failed to save order '{order.id}': {e}") from e
        except Exception as e:
            raise RepositorySaveError(
                f"Unexpected error while saving oreder '{order.id}': {e}"
            ) from e
