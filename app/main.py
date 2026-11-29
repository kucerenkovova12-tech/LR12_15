from contextlib import asynccontextmanager

from fastapi import FastAPI

from .db import Base, engine
from .routers import products, sellers, stats


@asynccontextmanager
async def lifespan(_: FastAPI):
    # локально на SQLite таблицы создаю сам; в контейнере их создаёт alembic
    if engine.dialect.name == "sqlite":
        Base.metadata.create_all(engine)
    yield


def create_app() -> FastAPI:
    api = FastAPI(title="Marketplace API", version="1.0.0", lifespan=lifespan)

    @api.get("/health", tags=["service"])
    def health() -> dict[str, str]:
        return {"status": "ok"}

    for module in (sellers, products, stats):
        api.include_router(module.router)
    return api


app = create_app()
