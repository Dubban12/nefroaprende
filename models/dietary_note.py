"""Módulo Paciente (ya diagnosticado): bitácora de dudas alimentarias para la consulta.

Enfoque educativo y de organización: no se guardan diagnósticos ni dietas clínicas.
"""

from datetime import datetime

from sqlmodel import Field, SQLModel

from enums import FoodContext, NoteStatus
from models.common import utcnow


class DietaryNoteBase(SQLModel):
    topic_or_food: str = Field(min_length=2, max_length=120, description="Alimento, bebida, producto o situación")
    food_context: FoodContext = Field(default=FoodContext.OTHER, description="Momento o contexto alimentario")
    question_for_appointment: str = Field(
        min_length=3, max_length=500, description="Pregunta para el nefrólogo o nutricionista"
    )
    personal_note: str | None = Field(default=None, max_length=1000, description="Observación personal (opcional)")
    status: NoteStatus = Field(default=NoteStatus.PENDING)


class DietaryNote(DietaryNoteBase, table=True):
    __tablename__ = "dietary_notes"

    id: int | None = Field(default=None, primary_key=True)
    professional_guidance: str | None = Field(
        default=None, max_length=1000, description="Orientación general recibida en consulta"
    )
    image_url: str | None = Field(default=None, max_length=500)
    owner_token: str | None = Field(default=None, index=True, max_length=64)
    created_at: datetime = Field(default_factory=utcnow)
    updated_at: datetime = Field(default_factory=utcnow)


class DietaryNoteCreate(DietaryNoteBase):
    """Datos para crear una nota."""


class DietaryNoteUpdate(SQLModel):
    """Actualización parcial: editar texto o marcar si ya se revisó en la cita."""

    topic_or_food: str | None = Field(default=None, min_length=2, max_length=120)
    food_context: FoodContext | None = None
    question_for_appointment: str | None = Field(default=None, min_length=3, max_length=500)
    personal_note: str | None = Field(default=None, max_length=1000)
    status: NoteStatus | None = None
    professional_guidance: str | None = Field(default=None, max_length=1000)


class DietaryNoteRead(DietaryNoteBase):
    id: int
    professional_guidance: str | None = None
    image_url: str | None = None
    created_at: datetime
    updated_at: datetime
