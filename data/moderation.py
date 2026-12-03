import hashlib
import hmac
import os

from fastapi import Request

ADMIN_COOKIE = "nefro_admin"


def admin_key() -> str:
    return os.getenv("ADMIN_KEY", "").strip()


def admin_token() -> str:
    return hashlib.sha256(f"nefroaprende:{admin_key()}".encode()).hexdigest()


def check_key(candidate: str) -> bool:
    key = admin_key()
    return bool(key) and hmac.compare_digest((candidate or "").strip().encode(), key.encode())


def is_admin(request: Request) -> bool:
    return bool(admin_key()) and hmac.compare_digest(request.cookies.get(ADMIN_COOKIE, ""), admin_token())
