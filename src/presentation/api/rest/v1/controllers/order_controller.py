from uuid import UUID

from dishka.integrations.fastapi import FromDishka, inject
from fastapi import APIRouter, Path

from src.application.use_cases.get_artifact_from_repo import GetOrderFromRepoUseCase
from src.presentation.api.rest.v1.mappers.order_mapper import OrderPresentationMapper
from src.presentation.api.rest.v1.schemas import ArtifactResponseSchema
from src.presentation.api.rest.v1.schemas.respones import OrderResponseSchema


router = APIRouter(prefix="/v1/orders", tags=["Orders"])


@router.get(
    "/{id}",
    response_model=OrderResponseSchema,
    summary="Get order by order ID",
    responses={
        200: {"description": "Order retrieved successfully"},
        400: {"description": "Bad request (e.g., invalid external API response)"},
        404: {"description": "Order not found"},
        500: {"description": "Internal server error"},
        502: {"description": "Failed to notify via message broker"},
    },
)
@inject
async def get_order(
    id: UUID = Path(..., description="Order UUID"),
    use_case: FromDishka[GetOrderFromRepoUseCase] = None,
    presentation_mapper: FromDishka[OrderPresentationMapper] = None,
) -> ArtifactResponseSchema:
    order_dto = await use_case(str(id))
    return presentation_mapper.to_response(order_dto)
