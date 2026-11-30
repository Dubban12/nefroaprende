"""Esquemas para evaluar respuestas (quizzes y casos clínicos) en el servidor."""

from pydantic import BaseModel, Field

from enums import OptionLetter


class AnswerSubmission(BaseModel):
    answers: dict[int, OptionLetter] = Field(description="{id_pregunta_o_etapa: letra elegida}")


class AnswerResult(BaseModel):
    item_id: int
    selected: OptionLetter | None
    is_correct: bool
    correct_option: OptionLetter | None = None
    explanation: str | None = None
    label: str | None = None


class EvaluationResult(BaseModel):
    total: int
    correct: int
    score_pct: int
    message: str
    results: list[AnswerResult]
