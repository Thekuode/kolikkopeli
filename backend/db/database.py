import os

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg://kolikkopeli:kolikkopeli@127.0.0.1:5432/kolikkopeli",
)

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_timeout=3,
    connect_args={"connect_timeout": 3},
)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db() -> None:
    from db import models  # noqa: F401 — rekisteröi mallit

    Base.metadata.create_all(bind=engine)
