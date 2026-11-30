from datetime import datetime
from typing import Generic, TypeVar

from pydantic import BaseModel

T = TypeVar("T")


def utcnow() -> datetime:
    """Fecha/hora actual en UTC."""
    return datetime.utcnow()


class Confirmation(BaseModel, Generic[T]):
    """Respuesta estándar de confirmación: mensaje + elemento afectado."""

    message: str
    data: T
