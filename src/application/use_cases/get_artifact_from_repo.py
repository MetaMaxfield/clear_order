from dataclasses import dataclass
from typing import TYPE_CHECKING, final

import structlog

from src.application.dtos.order import OrderDTO
from src.application.exceptions import OrderNotFoundError
from src.application.interfaces.mappers import OrderDtoEntityMapperProtocol

# from src.application.interfaces.repositories import OrderRepositoryProtocol
from src.application.interfaces.uow import UnitOfWorkProtocol

if TYPE_CHECKING:
    from src.domain.entities.order import OrderEntity

logger = structlog.get_logger(__name__)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class GetOrderFromRepoUseCase:
    uow: UnitOfWorkProtocol
    order_mapper: OrderDtoEntityMapperProtocol

    async def __call__(self, order_id: str) -> OrderDTO | None:
        async with self.uow:
            order_entity: OrderEntity | None = await self.uow.repository.get_by_id(
                order_id
            )
            if order_entity:
                logger.info("Order found in repository", order_id=order_id)
                return self.order_mapper.to_dto(order_entity)
            logger.info("Order not found in repository", order_id=order_id)
            raise OrderNotFoundError(f"Order with id '{order_id}' not found")
