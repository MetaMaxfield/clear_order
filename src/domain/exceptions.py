from typing import final


@final
class InvalidStatusException(Exception): ...


@final
class OrderValidationError(Exception): ...
