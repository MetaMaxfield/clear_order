from dataclasses import dataclass
from typing import TYPE_CHECKING, final

import structlog

from src.application.dtos.order import OrderDTO
from src.application.interfaces.mappers import DtoEntityMapperProtocol
from src.application.interfaces.uow import UnitOfWorkProtocol

if TYPE_CHECKING:
    from src.domain.entities.order import OrderEntity

logger = structlog.get_logger(__name__)


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class SaveArtifactToRepoUseCase:
    uow: UnitOfWorkProtocol
    order_mapper: DtoEntityMapperProtocol

    async def __call__(self, order_dto: OrderDTO) -> None:
        async with self.uow:
            order_entity: OrderEntity = self.order_mapper.to_entity(order_dto)
            await self.uow.repository.save(order_entity)
        logger.info("Order saved to repository", inventory_id=order_dto.inventory_id)
