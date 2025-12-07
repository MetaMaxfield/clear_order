from dataclasses import dataclass
from typing import final
from src.application.interfaces.mappers import OrderDtoEntityMapperProtocol
from src.domain.entities.order import OrderEntity, OrderStatusEntity
from src.application.dtos.order import OrderDTO, OrderStatusDTO, StatusDTO
from src.domain.value_objects.status import Status


@final
@dataclass(frozen=True, slots=True)
class OrderDtoEntityMapper(OrderDtoEntityMapperProtocol):
    """Mapper for converting between Domain Entities and Application DTOs.

    This mapper is part of the Application layer and handles conversions between:
    - Domain Entities (business logic)
    - Application DTOs (use case data transfer)

    It does NOT handle infrastructure concerns like JSON serialization.
    """

    def to_dto(self, entity: OrderEntity) -> OrderDTO:
        """Convert Domain Entity to Application DTO."""
        return OrderDTO(
            id=entity.id,
            user_id=entity.user_id,
            items=entity.items,
            amount=entity.amount,
            created_at=entity.created_at,
            statuses=[
                OrderStatusDTO(
                    id=order_entity.id,
                    order_id=order_entity.order_id,
                    status=StatusDTO(value=order_entity.status.value),
                    created_at=order_entity.created_at,
                )
                for order_entity in entity.statuses
            ],
        )

    def to_entity(self, dto: OrderDTO) -> OrderEntity:
        """Convert Application DTO to Domain Entity."""
        return OrderEntity(
            id=dto.id,
            user_id=dto.user_id,
            items=dto.items,
            amount=dto.amount,
            created_at=dto.created_at,
            statuses=[
                OrderStatusEntity(
                    id=status_dto.id,
                    order_id=status_dto.order_id,
                    status=Status(value=status_dto.status.value),
                    created_at=status_dto.created_at,
                )
                for status_dto in dto.statuses
            ],
        )
