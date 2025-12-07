from abc import abstractmethod
from typing import Protocol

from src.application.dtos.order import OrderDTO
from src.domain.entities.order import OrderEntity


class OrderDtoEntityMapperProtocol(Protocol):
    """Protocol for Application layer mapper (Domain Entity <-> Application DTO)."""

    @abstractmethod
    def to_dto(self, entity: OrderEntity) -> OrderDTO:
        """Converts a Domain Entity to an Application DTO."""
        ...

    @abstractmethod
    def to_entity(self, dto: OrderDTO) -> OrderEntity:
        """Converts an Application DTO to a Domain Entity."""
        ...
