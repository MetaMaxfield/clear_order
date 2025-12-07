from dataclasses import dataclass, field
from datetime import UTC, datetime
from typing import final
from uuid import UUID

from src.domain.exceptions import OrderValidationError
from src.domain.value_objects.status import Status


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class OrderStatusEntity:
    id: int
    order_id: UUID
    status: Status
    created_at: datetime = field(default_factory=lambda: datetime.now(UTC))


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class OrderEntity:
    id: UUID
    user_id: int
    items: dict
    amount: float
    created_at: datetime = field(default_factory=lambda: datetime.now(UTC))
    statuses: list[OrderStatusEntity]

    def __post_init__(self) -> None:
        if self.user_id <= 0:
            raise OrderValidationError("user_id must be a positive integer")
        if self.amount <= 0:
            raise OrderValidationError("amount must be a positive number")
        if not self.items:
            raise OrderValidationError("items must be a non-empty dictionary")
