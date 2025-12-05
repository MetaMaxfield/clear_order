from abc import abstractmethod
from typing import Protocol
from uuid import UUID

from src.domain.entities.order import OrderEntity


class OrderRepositoryProtocol(Protocol):
    @abstractmethod
    async def get_by_inventory_id(
        self, inventory_id: str | UUID
    ) -> OrderEntity | None: ...

    @abstractmethod
    async def save(self, artifact: OrderEntity) -> None: ...
