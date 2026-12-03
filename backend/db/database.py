import os
from pathlib import Path

from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, DeclarativeBase

_DEFAULT_DB = Path(__file__).resolve().parent.parent / "kolikkopeli.db"
DB_PATH = Path(os.getenv("DB_PATH", str(_DEFAULT_DB)))
DB_PATH.parent.mkdir(parents=True, exist_ok=True)
DATABASE_URL = f"sqlite:///{DB_PATH}"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},  # tarvitaan SQLitelle + FastAPI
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
    _ensure_spin_count()


def _ensure_spin_count() -> None:
    """Vanha sqlite-tiedosto ei saa uutta saraketta pelkällä create_allilla."""
    with engine.begin() as conn:
        columns = {
            row[1] for row in conn.execute(text("PRAGMA table_info(users)")).fetchall()
        }
        if "spin_count" not in columns:
            conn.execute(
                text(
                    "ALTER TABLE users ADD COLUMN spin_count INTEGER NOT NULL DEFAULT 0"
                )
            )