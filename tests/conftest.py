import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.db import Base, session_dep
from app.main import app

KEY = {"X-API-Key": "dev-key"}


@pytest.fixture()
def api():
    # одна in-memory база на тест: StaticPool держит единственное соединение
    engine = create_engine("sqlite://", poolclass=StaticPool, connect_args={"check_same_thread": False})
    Base.metadata.create_all(engine)
    testing_session = sessionmaker(bind=engine, expire_on_commit=False)

    def _session():
        with testing_session() as s:
            yield s

    app.dependency_overrides[session_dep] = _session
    with TestClient(app) as client:
        yield client
    app.dependency_overrides.clear()
    engine.dispose()


@pytest.fixture()
def seller(api):
    resp = api.post("/sellers", json={"name": "ООО Ромашка"}, headers=KEY)
    assert resp.status_code == 201
    return resp.json()["id"]


@pytest.fixture()
def new_product(api, seller):
    def _create(**fields):
        body = {
            "seller_id": seller,
            "name": "Наушники",
            "description": "Беспроводные",
            "price": 4990,
            "stock": 20,
            "category": "electronics",
            "rating": 4.5,
        } | fields
        resp = api.post("/products", json=body, headers=KEY)
        assert resp.status_code == 201, resp.text
        return resp.json()

    return _create
