from fastapi import APIRouter

from src.presentation.api.rest.v1.controllers.order_controller import (
    router as order_router,
)


api_v1_router = APIRouter()
api_v1_router.include_router(order_router)
