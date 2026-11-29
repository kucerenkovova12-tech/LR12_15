import pytest

from bad_code.legacy import f
from bad_code.refactored import fees

ITEMS = [
    {"price": 100, "qty": 2, "cat": "electronics"},
    {"price": 50000, "qty": 3, "cat": "clothes"},
    {"price": 1000, "qty": 100, "cat": "books"},
    {"price": 10, "qty": 1, "cat": "toys"},
    {"price": 200000, "qty": 1, "cat": "toys"},
    {"price": 3000, "qty": 5, "cat": "home"},
    {"price": 999, "qty": 0, "cat": "books"},
]


@pytest.mark.parametrize("biggest_first", [False, True])
def test_same_behaviour(biggest_first):
    old_fees, old_commission, old_seller = f(ITEMS, int(biggest_first))
    new = fees(ITEMS, biggest_first)
    assert new.fees == pytest.approx(old_fees)
    assert new.commission == pytest.approx(old_commission)
    assert new.seller_gets == pytest.approx(old_seller)


def test_zero_qty_skipped():
    assert len(fees(ITEMS).fees) == 6
