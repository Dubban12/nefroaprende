from typing import Annotated

from fastapi import Depends, HTTPException, Request, status

from data.db.operations.errors import ForbiddenError, NotFoundError

OWNER_COOKIE = "nefro_owner"


def get_owner(request: Request) -> str | None:
    return getattr(request.state, "owner", None) or request.cookies.get(OWNER_COOKIE)


OwnerDep = Annotated[str | None, Depends(get_owner)]


def to_http(exc: Exception) -> HTTPException:
    if isinstance(exc, NotFoundError):
        return HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc))
    if isinstance(exc, ForbiddenError):
        return HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(exc))
    return HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc))
