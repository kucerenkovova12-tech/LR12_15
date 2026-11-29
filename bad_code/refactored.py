"""Результат рефакторинга: константы, маленькие функции, понятные имена, именованный результат."""
from typing import NamedTuple

RATES = {"electronics": 0.07, "clothes": 0.12, "books": 0.10, "home": 0.09}
DEFAULT_RATE = 0.15
BIG_ORDER_FROM = 100_000
BIG_ORDER_DISCOUNT = 0.02


class OrderFees(NamedTuple):
    fees: list[float]
    commission: float
    seller_gets: float


def rate_for(category: str, total: float) -> float:
    rate = RATES.get(category, DEFAULT_RATE)
    return rate - BIG_ORDER_DISCOUNT if total >= BIG_ORDER_FROM else rate


def fee_for(item: dict) -> float:
    total = item["price"] * item["qty"]
    return total * rate_for(item["cat"], total)


def fees(items: list[dict], biggest_first: bool = False) -> OrderFees:
    """Комиссия по каждой позиции (позиции с qty <= 0 пропускаются), общая комиссия и выплата продавцу."""
    valid = [i for i in items if i["qty"] > 0]
    per_item = [fee_for(i) for i in valid]
    commission = sum(per_item)
    revenue = sum(i["price"] * i["qty"] for i in valid)
    if biggest_first:
        per_item.sort(reverse=True)
    return OrderFees(per_item, round(commission, 2), round(revenue - commission, 2))
