from dataclasses import dataclass
from typing import final
from src.application.dtos.order import OrderDTO
from src.presentation.api.rest.v1.schemas.respones import OrderResponseSchema


@final
@dataclass(frozen=True, slots=True)
class OrderPresentationMapper:
    def to_response(self, dto: OrderDTO) -> OrderResponseSchema:
        """Convert Application DTO to API Response model."""
        return OrderResponseSchema(
            id=dto.id,
            user_id=dto.user_id,
            items=dto.items,
            amount=dto.amount,
            created_at=dto.created_at,
            statuses=dto.statuses,
        )
