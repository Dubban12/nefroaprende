from datetime import datetime
from typing import Generic, TypeVar

from pydantic import BaseModel

T = TypeVar("T")


def utcnow() -> datetime:
    return datetime.utcnow()


class Confirmation(BaseModel, Generic[T]):
    message: str
    data: T
