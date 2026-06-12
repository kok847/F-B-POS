from fastapi import APIRouter, Depends, HTTPException
from typing import List
from . import schemas
from .deps import get_uow, get_pos_service

router = APIRouter()


@router.post("/products", response_model=schemas.ProductOut)
def create_product(p: schemas.ProductCreate, uow=Depends(get_uow)):
    with uow:
        service = get_pos_service(uow)
        prod = service.create_product(name=p.name, price_cents=p.price_cents, stock=p.stock)
        return prod


@router.get("/products", response_model=List[schemas.ProductOut])
def list_products(service=Depends(get_pos_service)):
    return service.list_products()


@router.post("/orders", response_model=schemas.OrderOut)
def create_order(order_in: schemas.OrderCreate, uow=Depends(get_uow)):
    with uow:
        service = get_pos_service(uow)
        try:
            ord = service.create_order(order_in.items)
        except ValueError as e:
            raise HTTPException(status_code=400, detail=str(e))
        return ord


@router.get("/orders/{order_id}", response_model=schemas.OrderOut)
def get_order(order_id: int, service=Depends(get_pos_service)):
    ord = service.orders.get(order_id)
    if not ord:
        raise HTTPException(status_code=404, detail="Order not found")
    return ord
