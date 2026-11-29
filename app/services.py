"""Бизнес-логика предметной области (без обращения к БД — легко тестировать)."""
BASE_RATES = {"electronics": 0.07, "clothes": 0.12, "books": 0.10, "home": 0.09}
DEFAULT_RATE = 0.15
BIG_ORDER_FROM = 100_000
HUGE_ORDER_FROM = 500_000
BIG_ORDER_DISCOUNT = 0.02
HUGE_ORDER_DISCOUNT = 0.03
MIN_RATE = 0.03


def commission_rate(category: str, order_total: float) -> float:
    """Ставка комиссии: базовая по категории минус скидки за объём заказа, не ниже 3%."""
    rate = BASE_RATES.get(category, DEFAULT_RATE)
    if order_total >= HUGE_ORDER_FROM:
        rate -= BIG_ORDER_DISCOUNT + HUGE_ORDER_DISCOUNT
    elif order_total >= BIG_ORDER_FROM:
        rate -= BIG_ORDER_DISCOUNT
    return max(round(rate, 4), MIN_RATE)


def commission(category: str, price: float, quantity: int) -> dict:
    total = price * quantity
    rate = commission_rate(category, total)
    fee = round(total * rate, 2)
    return {"total": round(total, 2), "rate": rate, "fee": fee, "seller_gets": round(total - fee, 2)}
