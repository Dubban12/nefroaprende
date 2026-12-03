from datetime import datetime, timezone
from typing import Generic, TypeVar

from pydantic import BaseModel

T = TypeVar("T")


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


class Confirmation(BaseModel, Generic[T]):
    message: str
    data: T
