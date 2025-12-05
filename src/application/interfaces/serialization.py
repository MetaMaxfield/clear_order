from abc import abstractmethod
from typing import Protocol

from src.application.dtos.order import OrderDTO


class SerializationMapperProtocol(Protocol):
    """Protocol for serialization/deserialization of Application DTOs.

    This interface allows the Application layer to serialize DTOs
    without depending on Infrastructure implementations.
    """

    @abstractmethod
    def to_dict(self, dto: OrderDTO) -> dict: ...

    @abstractmethod
    def from_dict(self, data: dict) -> OrderDTO: ...
