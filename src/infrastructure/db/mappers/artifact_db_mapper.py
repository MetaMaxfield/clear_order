"""Database mapper for converting between Domain Entities and SQLAlchemy Models.

This mapper is responsible for the conversion logic between the domain layer
and the database persistence layer, following the Single Responsibility Principle.
"""

from dataclasses import dataclass
from typing import final

from src.domain.entities.order import OrderEntity, OrderStatusEntity
from src.domain.value_objects.status import Status
from src.infrastructure.db.models.order import Order, OrderStatus


@final
@dataclass(frozen=True, slots=True)
class OrderDBMapper:
    def to_entity(self, model: Order) -> OrderEntity:
        return OrderEntity(
            id=model.id,
            user_id=model.user_id,
            items=model.items,
            amount=model.amount,
            created_at=model.created_at,
            statuses=[
                OrderStatusEntity(
                    id=status_model.id,
                    order_id=status_model.order_id,
                    status=Status(value=status_model.status),
                )
                for status_model in model.statuses
            ],
        )

    def to_model(self, entity: OrderEntity) -> Order:
        return Order(
            id=entity.id,
            user_id=entity.user_id,
            items=entity.items,
            amount=entity.amount,
            created_at=entity.created_at,
            statuses=[
                OrderStatus(
                    id=status_entity.id,
                    order_id=status_entity.order_id,
                    status=status_entity.status,
                )
                for status_entity in entity.statuses
            ],
        )
