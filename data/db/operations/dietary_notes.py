from sqlmodel import Session, col, select

from data.db.operations.errors import NotFoundError
from enums import NoteStatus
from models import DietaryNote, DietaryNoteCreate, DietaryNoteRead, DietaryNoteUpdate, utcnow


def list_notes(session: Session, owner: str | None, status: NoteStatus | None = None) -> list[DietaryNote]:
    stmt = select(DietaryNote).where(DietaryNote.owner_token == owner)
    if status:
        stmt = stmt.where(DietaryNote.status == status)
    stmt = stmt.order_by(col(DietaryNote.status).asc(), col(DietaryNote.created_at).desc())
    return list(session.exec(stmt).all())


def count_by_status(session: Session, owner: str | None) -> dict[str, int]:
    notes = list_notes(session, owner)
    pending = sum(1 for n in notes if n.status == NoteStatus.PENDING)
    return {"total": len(notes), "pendiente": pending, "resuelta": len(notes) - pending}


def get_note(session: Session, note_id: int, owner: str | None) -> DietaryNote:
    note = session.get(DietaryNote, note_id)
    if not note or note.owner_token != owner:
        raise NotFoundError(f"No existe la nota con id {note_id}")
    return note


def create_note(
    session: Session, data: DietaryNoteCreate, owner: str | None, image_url: str | None = None
) -> DietaryNote:
    note = DietaryNote.model_validate(data, update={"owner_token": owner, "image_url": image_url})
    session.add(note)
    session.commit()
    session.refresh(note)
    return note


def update_note(session: Session, note_id: int, data: DietaryNoteUpdate, owner: str | None) -> DietaryNote:
    note = get_note(session, note_id, owner)
    changes = data.model_dump(exclude_unset=True)
    for field in ("personal_note", "professional_guidance"):
        if field in changes and isinstance(changes[field], str) and not changes[field].strip():
            changes[field] = None
    for field in ("topic_or_food", "question_for_appointment", "food_context", "status"):
        if field in changes and changes[field] is None:
            changes.pop(field)
    note.sqlmodel_update(changes)
    note.updated_at = utcnow()
    session.add(note)
    session.commit()
    session.refresh(note)
    return note


def set_image(session: Session, note_id: int, image_url: str, owner: str | None) -> DietaryNote:
    note = get_note(session, note_id, owner)
    note.image_url = image_url
    note.updated_at = utcnow()
    session.add(note)
    session.commit()
    session.refresh(note)
    return note


def toggle_status(session: Session, note_id: int, owner: str | None) -> DietaryNote:
    note = get_note(session, note_id, owner)
    new_status = NoteStatus.RESOLVED if note.status == NoteStatus.PENDING else NoteStatus.PENDING
    return update_note(session, note_id, DietaryNoteUpdate(status=new_status), owner)


def delete_note(session: Session, note_id: int, owner: str | None) -> DietaryNoteRead:
    note = get_note(session, note_id, owner)
    snapshot = DietaryNoteRead.model_validate(note)
    session.delete(note)
    session.commit()
    return snapshot
