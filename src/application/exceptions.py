from typing import final


@final
class OrderNotFoundError(Exception):
    """Exception raised when order is not found."""
