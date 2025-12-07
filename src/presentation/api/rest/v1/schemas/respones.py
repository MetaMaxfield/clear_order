from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field


class StatusResponseSchema(BaseModel):
    value: str
    model_config = ConfigDict(
        frozen=True,
        extra="forbid",
    )


class OrderStatusResponseSchema(BaseModel):
    id: int = Field(..., description="Unique identifier of the order status")
    order_id: UUID = Field(
        ..., description="Identifier of the order associated with this status"
    )
    status: StatusResponseSchema = Field(..., description="Status value and details")
    created_at: datetime = Field(
        ..., description="Date and time when this status was created"
    )

    model_config = ConfigDict(
        frozen=True,
        extra="forbid",
        from_attributes=True,
    )


class OrderResponseSchema(BaseModel):
    id: UUID = Field(..., description="Unique identifier of the order")
    user_id: int = Field(..., description="Identifier of the user who placed the order")
    items: list[dict] = Field(..., description="List of items/products in the order")
    amount: float = Field(..., description="Total amount of the order")
    created_at: datetime = Field(
        ..., description="Date and time when the order was created"
    )
    statuses: list[OrderStatusResponseSchema] = Field(
        ..., description="Order status history"
    )

    model_config = ConfigDict(
        frozen=True,
        extra="forbid",
        from_attributes=True,
    )
