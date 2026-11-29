from collections.abc import Iterator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from .settings import settings


def _engine_for(url: str):
    # SQLite в одном процессе FastAPI дергают из разных потоков
    extra = {"check_same_thread": False} if url.startswith("sqlite") else {}
    return create_engine(url, connect_args=extra, pool_pre_ping=True)


engine = _engine_for(settings.database_url)
make_session = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


class Base(DeclarativeBase):
    pass


def session_dep() -> Iterator[Session]:
    with make_session() as session:
        yield session
