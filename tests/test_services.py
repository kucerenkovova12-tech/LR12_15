from app.services import commission, commission_rate


def test_rates():
    assert commission_rate("electronics", 1000) == 0.07
    assert commission_rate("electronics", 100_000) == 0.05
    assert commission_rate("electronics", 500_000) == 0.03  # 0.07-0.05=0.02 -> нижняя граница
    assert commission_rate("unknown", 10) == 0.15


def test_commission():
    r = commission("books", 1000, 3)
    assert r == {"total": 3000.0, "rate": 0.10, "fee": 300.0, "seller_gets": 2700.0}
