from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from ..auth import write_guard
from ..db import session_dep
from ..models import Seller
from ..schemas import SellerIn, SellerOut

router = APIRouter(prefix="/sellers", tags=["sellers"])


@router.get("", response_model=list[SellerOut])
def all_sellers(db: Session = Depends(session_dep)):
    return db.scalars(select(Seller).order_by(Seller.id)).all()


@router.post("", response_model=SellerOut, status_code=201, dependencies=write_guard)
def new_seller(payload: SellerIn, db: Session = Depends(session_dep)):
    seller = Seller(name=payload.name)
    db.add(seller)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "name already exists") from None
    return seller
