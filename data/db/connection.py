"""Conexión y sesión de base de datos (SQLModel).

- Producción: PostgreSQL en Neon, leído de DATABASE_URL (.env / variables de Vercel).
- Desarrollo sin DATABASE_URL: SQLite local (nefroaprende.db) para poder probar de inmediato.
"""

import logging
import os
from pathlib import Path
from typing import Annotated, Iterator

from dotenv import load_dotenv
from fastapi import Depends
from sqlmodel import Session, SQLModel, create_engine

load_dotenv()
logger = logging.getLogger("nefroaprende.db")

BASE_DIR = Path(__file__).resolve().parents[2]


def _database_url() -> str:
    url = os.getenv("DATABASE_URL", "").strip()
    if url:
        # Neon/Heroku a veces entregan "postgres://", SQLAlchemy necesita "postgresql://"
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


def init_db() -> None:
    """Crea las tablas y carga los datos base una sola vez por proceso.

    Se llama desde el lifespan de main.py (y como respaldo en la primera sesión,
    útil en entornos serverless).
    """
    global _initialized
    if _initialized:
        return
    import models  # noqa: F401  (registra las tablas en SQLModel.metadata)
    from data.db.seed import seed_database

    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        seed_database(session)
    _initialized = True
    logger.info("Base de datos lista (%s)", "SQLite" if IS_SQLITE else "PostgreSQL")


def get_session() -> Iterator[Session]:
    init_db()
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]
