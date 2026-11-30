"""Modelos SQLModel (tablas) y esquemas de entrada/salida.

Importar este paquete registra todas las tablas en SQLModel.metadata.
"""

from models.clinical_case import (
    CaseStage,
    CaseStageBase,
    CaseStagePublic,
    CaseStageRead,
    ClinicalCase,
    ClinicalCaseBase,
    ClinicalCaseCreate,
    ClinicalCaseRead,
    ClinicalCaseSummary,
)
from models.common import Confirmation, utcnow
from models.dietary_note import DietaryNote, DietaryNoteBase, DietaryNoteCreate, DietaryNoteRead, DietaryNoteUpdate
from models.evaluation import AnswerResult, AnswerSubmission, EvaluationResult
from models.question import Question, QuestionBase, QuestionCreate, QuestionPublic, QuestionRead, QuestionUpdate

__all__ = [
    "AnswerResult",
    "AnswerSubmission",
    "CaseStage",
    "CaseStageBase",
    "CaseStagePublic",
    "CaseStageRead",
    "ClinicalCase",
    "ClinicalCaseBase",
    "ClinicalCaseCreate",
    "ClinicalCaseRead",
    "ClinicalCaseSummary",
    "Confirmation",
    "DietaryNote",
    "DietaryNoteBase",
    "DietaryNoteCreate",
    "DietaryNoteRead",
    "DietaryNoteUpdate",
    "EvaluationResult",
    "Question",
    "QuestionBase",
    "QuestionCreate",
    "QuestionPublic",
    "QuestionRead",
    "QuestionUpdate",
    "utcnow",
]
