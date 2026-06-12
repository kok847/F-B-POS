from pydantic import BaseModel, conint
from typing import List, Optional


class ProductCreate(BaseModel):
    name: str
    price_cents: conint(ge=0)
    stock: conint(ge=0) = 0


class ProductOut(BaseModel):
    id: int
    name: str
    price_cents: int
    stock: int

    class Config:
        orm_mode = True


class OrderItemCreate(BaseModel):
    product_id: int
    quantity: conint(gt=0)


class OrderCreate(BaseModel):
    items: List[OrderItemCreate]


class OrderItemOut(BaseModel):
    product_id: int
    quantity: int
    unit_price_cents: int

    class Config:
        orm_mode = True


class OrderOut(BaseModel):
    id: int
    total_cents: int
    items: List[OrderItemOut]

    class Config:
        orm_mode = True
