import logging
import os
from pathlib import Path
from typing import Annotated, Iterator

from dotenv import load_dotenv
from fastapi import Depends
from sqlalchemy import inspect, text
from sqlmodel import Session, SQLModel, create_engine

load_dotenv()
logger = logging.getLogger("nefroaprende.db")

BASE_DIR = Path(__file__).resolve().parents[2]


def _database_url() -> str:
    url = os.getenv("DATABASE_URL", "").strip()
    if url:
        if url.startswith("postgres://"):
            url = "postgresql://" + url[len("postgres://") :]
        return url
    if os.getenv("VERCEL"):
        logger.warning(
            "DATABASE_URL no está configurada en Vercel: se usa SQLite temporal en /tmp (los datos no persisten)."
        )
        return "sqlite:////tmp/nefroaprende.db"
    return f"sqlite:///{BASE_DIR / 'nefroaprende.db'}"


DATABASE_URL = _database_url()
IS_SQLITE = DATABASE_URL.startswith("sqlite")

engine = create_engine(
    DATABASE_URL,
    echo=os.getenv("SQL_ECHO", "0") == "1",
    connect_args={"check_same_thread": False} if IS_SQLITE else {},
    pool_pre_ping=True,
    pool_recycle=300,
)

_initialized = False


def _migrate() -> None:
    columns = {column["name"] for column in inspect(engine).get_columns("question_bank")}
    if "approved" in columns:
        return
    exists = "" if IS_SQLITE else "IF NOT EXISTS "
    try:
        with engine.begin() as conn:
            conn.execute(text(f"ALTER TABLE question_bank ADD COLUMN {exists}approved BOOLEAN NOT NULL DEFAULT TRUE"))
    except Exception:
        logger.warning("No se pudo agregar la columna approved (puede que ya exista)")


def init_db() -> None:
    global _initialized
    if _initialized:
        return
    import models
    from data.db.seed import seed_database

    SQLModel.metadata.create_all(engine)
    _migrate()
    with Session(engine) as session:
        seed_database(session)
    _initialized = True
    logger.info("Base de datos lista (%s)", "SQLite" if IS_SQLITE else "PostgreSQL")


def get_session() -> Iterator[Session]:
    init_db()
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]
