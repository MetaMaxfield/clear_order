from dataclasses import dataclass, field
from datetime import UTC, datetime
from typing import Literal, final
from uuid import UUID


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class StatusDTO:
    value: Literal["NEW", "PAID", "SHIPPED", "CANCELLED"]


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class OrderStatusDTO:
    id: int
    order_id: UUID
    status: StatusDTO
    created_at: datetime = field(default_factory=lambda: datetime.now(UTC))


@final
@dataclass(frozen=True, slots=True, kw_only=True)
class OrderDTO:
    id: UUID
    user_id: int
    items: dict
    amount: float
    created_at: datetime = field(default_factory=lambda: datetime.now(datetime.UTC))
    statuses: list[OrderStatusDTO]
