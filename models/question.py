"""Módulo Practicante: banco colaborativo de preguntas (enunciado, opciones, respuesta y explicación)."""

from datetime import datetime

from sqlmodel import Field, SQLModel

from enums import OptionLetter, QuizSet
from models.common import utcnow


class QuestionBase(SQLModel):
    statement: str = Field(min_length=10, max_length=600, description="Enunciado o viñeta clínica")
    option_a: str = Field(min_length=1, max_length=250)
    option_b: str = Field(min_length=1, max_length=250)
    option_c: str = Field(min_length=1, max_length=250)
    option_d: str = Field(min_length=1, max_length=250)
    correct_option: OptionLetter
    explanation: str = Field(min_length=5, max_length=800, description="Por qué la respuesta es correcta")
    quiz_set: QuizSet = Field(default=QuizSet.COLLABORATIVE)
    author: str | None = Field(default=None, max_length=80, description="Nombre o alias (opcional)")


class Question(QuestionBase, table=True):
    __tablename__ = "question_bank"

    id: int | None = Field(default=None, primary_key=True)
    is_seed: bool = Field(default=False, description="Pregunta base del equipo (no editable por usuarios)")
    owner_token: str | None = Field(default=None, index=True, max_length=64)
    created_at: datetime = Field(default_factory=utcnow)
    updated_at: datetime = Field(default_factory=utcnow)

    def options(self) -> list[tuple[str, str]]:
        return [("A", self.option_a), ("B", self.option_b), ("C", self.option_c), ("D", self.option_d)]


class QuestionCreate(QuestionBase):
    """Los aportes de usuarios siempre van al set colaborativo."""


class QuestionUpdate(SQLModel):
    statement: str | None = Field(default=None, min_length=10, max_length=600)
    option_a: str | None = Field(default=None, min_length=1, max_length=250)
    option_b: str | None = Field(default=None, min_length=1, max_length=250)
    option_c: str | None = Field(default=None, min_length=1, max_length=250)
    option_d: str | None = Field(default=None, min_length=1, max_length=250)
    correct_option: OptionLetter | None = None
    explanation: str | None = Field(default=None, min_length=5, max_length=800)
    author: str | None = Field(default=None, max_length=80)


class QuestionRead(QuestionBase):
    id: int
    is_seed: bool
    created_at: datetime
    updated_at: datetime


class QuestionPublic(SQLModel):
    """Versión sin respuesta correcta (para mostrar en quizzes)."""

    id: int
    statement: str
    options: list[tuple[str, str]]
