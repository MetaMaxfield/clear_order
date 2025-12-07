from typing import final


@final
class RepositoryGetError(Exception):
    """Exception raised when an error occurs during repository get operation."""


@final
class RepositoryConflictError(Exception):
    """Exception raised when a conflict occurs during a repository operation."""
