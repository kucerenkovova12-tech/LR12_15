from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from .. import services
from ..auth import write_guard
from ..db import session_dep
from ..models import OrderItem, Product, Seller
from ..schemas import OrderItemIn, OrderItemOut, ProductIn, ProductOut

router = APIRouter(prefix="/products")
PAGE_DEFAULT, PAGE_MAX = 50, 200
QTY_MAX = 100_000


def load_product(product_id: int, db: Session = Depends(session_dep)) -> Product:
    product = db.get(Product, product_id)
    if product is None:
        raise HTTPException(404, "not found")
    return product


def check_seller(db: Session, seller_id: int) -> None:
    if db.get(Seller, seller_id) is None:
        raise HTTPException(422, "seller_id does not exist")


@router.get("", response_model=list[ProductOut], tags=["products"])
def page(
    limit: int = Query(PAGE_DEFAULT, ge=1, le=PAGE_MAX),
    offset: int = Query(0, ge=0),
    db: Session = Depends(session_dep),
):
    query = select(Product).order_by(Product.id).offset(offset).limit(limit)
    return db.scalars(query).all()


@router.post("", response_model=ProductOut, status_code=201, tags=["products"], dependencies=write_guard)
def add(payload: ProductIn, db: Session = Depends(session_dep)):
    check_seller(db, payload.seller_id)
    product = Product(**payload.model_dump())
    db.add(product)
    db.commit()
    return product


@router.get("/{product_id}", response_model=ProductOut, tags=["products"])
def one(product: Product = Depends(load_product)):
    return product


@router.put("/{product_id}", response_model=ProductOut, tags=["products"], dependencies=write_guard)
def replace(payload: ProductIn, product: Product = Depends(load_product), db: Session = Depends(session_dep)):
    check_seller(db, payload.seller_id)
    for field, value in payload.model_dump().items():
        setattr(product, field, value)
    db.commit()
    return product


@router.delete("/{product_id}", status_code=204, tags=["products"], dependencies=write_guard)
def remove(product: Product = Depends(load_product), db: Session = Depends(session_dep)):
    db.delete(product)
    db.commit()


@router.get("/{product_id}/commission", tags=["products"])
def commission(product: Product = Depends(load_product), quantity: int = Query(1, gt=0, le=QTY_MAX)):
    """Сколько заберёт маркетплейс и сколько получит продавец при покупке quantity штук."""
    return services.commission(product.category, product.price, quantity)


@router.get("/{product_id}/order-items", response_model=list[OrderItemOut], tags=["order-items"])
def items_of(product: Product = Depends(load_product)):
    return product.order_items


@router.post("/{product_id}/order-items", response_model=OrderItemOut, status_code=201,
             tags=["order-items"], dependencies=write_guard)
def add_item(payload: OrderItemIn, product: Product = Depends(load_product), db: Session = Depends(session_dep)):
    item = OrderItem(product_id=product.id, **payload.model_dump())
    db.add(item)
    db.commit()
    return item
