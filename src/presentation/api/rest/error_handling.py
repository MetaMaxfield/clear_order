from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from src.domain.exceptions import OrderValidationError, InvalidStatusException
from src.infrastructure.db.exceptions import RepositoryGetError


def setup_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(RepositoryGetError)
    async def order_not_found_exception_handler(
        request: Request,
        exc: RepositoryGetError,
    ) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={"message": str(exc)},
        )

    @app.exception_handler(OrderValidationError)
    async def order_validation_error_handler(
        request: Request,
        exc: OrderValidationError,
    ) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={"message": str(exc)},
        )

    @app.exception_handler(InvalidStatusException)
    async def invalid_status_exception_handler(
        request: Request,
        exc: InvalidStatusException,
    ) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={"message": str(exc)},
        )
