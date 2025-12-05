from dataclasses import dataclass
from typing import final
from src.application.interfaces.mappers import DtoEntityMapperProtocol
from src.domain.entities.order import OrderEntity
from src.application.dtos.order import OrderDTO


@final
@dataclass(frozen=True, slots=True)
class OrderDtoEntityMapper(DtoEntityMapperProtocol):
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
            statuses=entity.statuses,
        )

    def to_entity(self, dto: OrderDTO) -> OrderEntity:
        """Convert Application DTO to Domain Entity."""
        return OrderEntity(
            id=dto.id,
            user_id=dto.user_id,
            items=dto.items,
            amount=dto.amount,
            created_at=dto.created_at,
            statuses=dto.statuses,
        )
