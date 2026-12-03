from fastapi import APIRouter, File, HTTPException, UploadFile, status

from data import i18n
from data.db import SessionDep
from data.db.operations import dietary_notes as ops
from data.db.operations.errors import NotFoundError
from data.storage import StorageError, upload_image
from enums import NoteStatus, UploadFolder
from models import Confirmation, DietaryNoteCreate, DietaryNoteRead, DietaryNoteUpdate
from routers.deps import OwnerDep, to_http

router = APIRouter()


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=Confirmation[DietaryNoteRead])
def create_note(note: DietaryNoteCreate, session: SessionDep, owner: OwnerDep):
    created = ops.create_note(session, note, owner)
    return {"message": i18n.t("Nota creada para tu próxima consulta"), "data": created}


@router.get("/", response_model=list[DietaryNoteRead])
def list_notes(session: SessionDep, owner: OwnerDep, note_status: NoteStatus | None = None):
    notes = ops.list_notes(session, owner, note_status)
    if not notes:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=i18n.t("No hay notas registradas"))
    return notes


@router.get("/{note_id}", response_model=DietaryNoteRead)
def get_note(note_id: int, session: SessionDep, owner: OwnerDep):
    try:
        return ops.get_note(session, note_id, owner)
    except NotFoundError as exc:
        raise to_http(exc) from exc


@router.patch("/{note_id}", response_model=Confirmation[DietaryNoteRead])
def update_note(note_id: int, changes: DietaryNoteUpdate, session: SessionDep, owner: OwnerDep):
    try:
        updated = ops.update_note(session, note_id, changes, owner)
    except NotFoundError as exc:
        raise to_http(exc) from exc
    return {"message": i18n.t("Nota actualizada"), "data": updated}


@router.delete("/{note_id}", response_model=Confirmation[DietaryNoteRead])
def delete_note(note_id: int, session: SessionDep, owner: OwnerDep):
    try:
        deleted = ops.delete_note(session, note_id, owner)
    except NotFoundError as exc:
        raise to_http(exc) from exc
    return {"message": i18n.t("Nota eliminada"), "data": deleted}


@router.post("/{note_id}/image", response_model=Confirmation[DietaryNoteRead])
async def upload_note_image(note_id: int, session: SessionDep, owner: OwnerDep, image: UploadFile = File(...)):
    try:
        ops.get_note(session, note_id, owner)
        url = await upload_image(image, UploadFolder.FOOD_LABELS)
        updated = ops.set_image(session, note_id, url, owner)
    except NotFoundError as exc:
        raise to_http(exc) from exc
    except StorageError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=i18n.t(str(exc))) from exc
    return {"message": i18n.t("Imagen adjuntada"), "data": updated}
