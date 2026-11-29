import pytest

from tests.conftest import KEY

LINE = {"quantity": 2, "unit_price": 4990}


def test_health_endpoint(api):
    resp = api.get("/health")
    assert resp.status_code == 200 and resp.json()["status"] == "ok"


def test_product_roundtrip(api, seller, new_product):
    created = new_product()
    fetched = api.get(f"/products/{created['id']}").json()
    assert fetched == created
    assert fetched["seller_id"] == seller
    assert [p["id"] for p in api.get("/products").json()] == [created["id"]]


def test_put_replaces_fields(api, seller, new_product):
    pid = new_product()["id"]
    changes = {"seller_id": seller, "name": "Наушники Pro", "description": None,
               "price": 5990, "stock": 15, "category": "electronics", "rating": 4.7}
    resp = api.put(f"/products/{pid}", json=changes, headers=KEY)
    assert resp.status_code == 200
    assert {k: resp.json()[k] for k in changes} == changes


def test_delete_then_404(api, new_product):
    pid = new_product()["id"]
    assert api.delete(f"/products/{pid}", headers=KEY).status_code == 204
    assert api.get(f"/products/{pid}").status_code == 404


@pytest.mark.parametrize("method", ["get", "put", "delete"])
def test_missing_product(api, seller, method):
    kwargs = {"headers": KEY}
    if method == "put":
        kwargs["json"] = {"seller_id": seller, "name": "Зонт", "price": 900, "stock": 1, "category": "other"}
    assert getattr(api, method)("/products/4242", **kwargs).status_code == 404


@pytest.mark.parametrize("field,value", [
    ("price", 0), ("stock", -1), ("category", "food"), ("rating", 9), ("name", "x"),
])
def test_validation(api, seller, field, value):
    body = {"seller_id": seller, "name": "Чайник", "price": 1500, "stock": 3, "category": "home", field: value}
    assert api.post("/products", json=body, headers=KEY).status_code == 422


def test_seller_must_exist(api, seller, new_product):
    body = {"seller_id": 555, "name": "Книга", "price": 300, "stock": 1, "category": "books"}
    assert api.post("/products", json=body, headers=KEY).status_code == 422
    pid = new_product()["id"]
    assert api.put(f"/products/{pid}", json=body, headers=KEY).status_code == 422


@pytest.mark.parametrize("headers", [{}, {"X-API-Key": "nope"}, {"X-API-Key": "ключ".encode()}])
def test_write_without_valid_key(api, seller, headers):
    body = {"seller_id": seller, "name": "Книга", "price": 300, "stock": 1, "category": "books"}
    assert api.post("/products", json=body, headers=headers).status_code == 401


def test_seller_name_unique(api, seller):
    assert api.post("/sellers", json={"name": "ООО Ромашка"}, headers=KEY).status_code == 409
    assert len(api.get("/sellers").json()) == 1


def test_limit_offset(api, new_product):
    ids = [new_product(name=f"Товар {i}")["id"] for i in range(3)]
    assert [p["id"] for p in api.get("/products", params={"limit": 2}).json()] == ids[:2]
    assert [p["id"] for p in api.get("/products", params={"limit": 2, "offset": 2}).json()] == ids[2:]
    assert api.get("/products", params={"limit": 0}).status_code == 422


def test_order_items_lifecycle(api, new_product):
    pid = new_product()["id"]
    resp = api.post(f"/products/{pid}/order-items", json=LINE, headers=KEY)
    assert resp.status_code == 201 and resp.json()["product_id"] == pid
    assert len(api.get(f"/products/{pid}/order-items").json()) == 1
    assert api.post("/products/4242/order-items", json=LINE, headers=KEY).status_code == 404
    api.delete(f"/products/{pid}", headers=KEY)
    assert api.get(f"/products/{pid}/order-items").status_code == 404


def test_top_report_counts_units(api, new_product):
    first, second = new_product(name="Мышь")["id"], new_product(name="Коврик")["id"]
    api.post(f"/products/{first}/order-items", json={"quantity": 1, "unit_price": 100}, headers=KEY)
    api.post(f"/products/{second}/order-items", json={"quantity": 5, "unit_price": 10}, headers=KEY)
    report = api.get("/reports/top").json()
    assert [row["name"] for row in report] == ["Коврик", "Мышь"]
    assert report[0]["units"] == 5 and report[0]["revenue"] == 50
