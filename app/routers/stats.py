from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..db import session_dep
from ..reports import top_products

router = APIRouter(prefix="/reports", tags=["reports"])


@router.get("/top")
def top(db: Session = Depends(session_dep)):
    """Пять самых продаваемых товаров за 30 дней."""
    return top_products(db)
