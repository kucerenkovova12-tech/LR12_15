from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class SellerIn(BaseModel):
    name: str = Field(min_length=2, max_length=120)


class SellerOut(SellerIn):
    model_config = ConfigDict(from_attributes=True)
    id: int


class ProductIn(BaseModel):
    seller_id: int = Field(gt=0)
    name: str = Field(min_length=2, max_length=120)
    description: str | None = Field(default=None, max_length=5000)
    price: float = Field(gt=0)
    stock: int = Field(ge=0)
    category: str = Field(pattern='^(electronics|clothes|books|home|other)$')
    rating: float = Field(default=0, ge=0, le=5)


class ProductOut(ProductIn):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: datetime


class OrderItemIn(BaseModel):
    quantity: int = Field(gt=0)
    unit_price: float = Field(gt=0)


class OrderItemOut(OrderItemIn):
    model_config = ConfigDict(from_attributes=True)
    id: int
    product_id: int
    created_at: datetime
