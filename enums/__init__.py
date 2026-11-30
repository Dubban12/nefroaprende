"""Valores controlados de NefroAprende (evitan cadenas libres propensas a error)."""

from enums.dietary import FoodContext, NoteStatus
from enums.practice import CaseFocus, Difficulty, OptionLetter, QuizSet, StageType
from enums.storage import UploadFolder

__all__ = [
    "CaseFocus",
    "Difficulty",
    "FoodContext",
    "NoteStatus",
    "OptionLetter",
    "QuizSet",
    "StageType",
    "UploadFolder",
]
