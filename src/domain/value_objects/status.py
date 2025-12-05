from dataclasses import dataclass
from typing import ClassVar, final

from src.domain.exceptions import InvalidStatusException


@final
@dataclass(frozen=True, slots=True, kw_only=True, order=True)
class Status:
    _allowed_values: ClassVar[set[str]] = {"NEW", "PAID", "SHIPPED", "CANCELLED"}
    value: str

    def __post_init__(self) -> None:
        if self.value not in self._allowed_values:
            raise InvalidStatusException(f"Invalid status: {self.value}")

    def __str__(self) -> str:
        return self.value
