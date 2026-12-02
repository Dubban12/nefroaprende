import os
import uuid
from functools import lru_cache
from pathlib import PurePath

from dotenv import load_dotenv
from fastapi import UploadFile

from enums import UploadFolder

load_dotenv()

ALLOWED_EXTENSIONS = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".webp": "image/webp"}
MAX_BYTES = int(os.getenv("MAX_UPLOAD_MB", "4")) * 1024 * 1024


class StorageError(Exception):
    pass


def is_configured() -> bool:
    return bool(os.getenv("SUPABASE_URL") and os.getenv("SUPABASE_KEY"))


@lru_cache
def _client():
    from supabase import create_client

    return create_client(os.environ["SUPABASE_URL"], os.environ["SUPABASE_KEY"])


def _bucket() -> str:
    return os.getenv("SUPABASE_BUCKET", "nefroaprende")


def has_file(upload: UploadFile | None) -> bool:
    return bool(upload and upload.filename)


async def upload_image(upload: UploadFile, folder: UploadFolder) -> str:
    if not is_configured():
        raise StorageError("El almacenamiento de imágenes no está configurado (Supabase).")
    if not isinstance(folder, UploadFolder):
        raise StorageError("Carpeta de destino no permitida.")

    ext = PurePath(upload.filename or "").suffix.lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise StorageError("Formato no permitido. Usa JPG, PNG o WEBP.")

    content = await upload.read()
    if not content:
        raise StorageError("El archivo está vacío.")
    if len(content) > MAX_BYTES:
        raise StorageError(f"La imagen supera el máximo de {MAX_BYTES // (1024 * 1024)} MB.")

    path = f"{folder.value}/{uuid.uuid4().hex}{ext}"
    try:
        bucket = _client().storage.from_(_bucket())
        bucket.upload(
            path=path, file=content, file_options={"content-type": ALLOWED_EXTENSIONS[ext], "upsert": "false"}
        )
        return bucket.get_public_url(path).rstrip("?")
    except Exception as exc:
        raise StorageError("No se pudo subir la imagen. Inténtalo de nuevo más tarde.") from exc
