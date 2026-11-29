def test_commission_for_order(api, new_product):
    pid = new_product(price=1000, category="books")["id"]
    resp = api.get(f"/products/{pid}/commission", params={"quantity": 3})
    assert resp.status_code == 200
    assert resp.json() == {"total": 3000, "rate": 0.10, "fee": 300, "seller_gets": 2700}


def test_commission_errors(api, new_product):
    assert api.get("/products/4242/commission").status_code == 404
    pid = new_product()["id"]
    assert api.get(f"/products/{pid}/commission", params={"quantity": 0}).status_code == 422
