from enum import Enum


class OptionLetter(str, Enum):
    A = "A"
    B = "B"
    C = "C"
    D = "D"


class Difficulty(str, Enum):
    BASIC = "basico"
    INTERMEDIATE = "intermedio"
    ADVANCED = "avanzado"

    @property
    def label(self) -> str:
        return {"basico": "Básico", "intermedio": "Intermedio", "avanzado": "Avanzado"}[self.value]


class CaseFocus(str, Enum):
    ACUTE = "agudo"
    CHRONIC = "cronico"

    @property
    def label(self) -> str:
        return {"agudo": "Agudo", "cronico": "Crónico"}[self.value]


class StageType(str, Enum):
    PRESENTATION = "presentacion"
    HISTORY = "anamnesis"
    LABS = "laboratorio"
    DIAGNOSIS = "diagnostico"
    MANAGEMENT = "manejo"
    FOLLOW_UP = "seguimiento"

    @property
    def label(self) -> str:
        return {
            "presentacion": "Presentación",
            "anamnesis": "Anamnesis",
            "laboratorio": "Laboratorio",
            "diagnostico": "Diagnóstico",
            "manejo": "Manejo",
            "seguimiento": "Seguimiento",
        }[self.value]


class QuizSet(str, Enum):
    PRE_ACUTE = "pretest_agudo"
    POST_ACUTE = "postest_agudo"
    PRE_CHRONIC = "pretest_cronico"
    POST_CHRONIC = "postest_cronico"
    COLLABORATIVE = "colaborativa"

    @property
    def label(self) -> str:
        return {
            "pretest_agudo": "Pretest · Agudo",
            "postest_agudo": "Postest · Agudo",
            "pretest_cronico": "Pretest · Crónico",
            "postest_cronico": "Postest · Crónico",
            "colaborativa": "Banco colaborativo",
        }[self.value]

    @property
    def is_pretest(self) -> bool:
        return self.value.startswith("pretest")

    @property
    def topic(self) -> str | None:
        if self is QuizSet.COLLABORATIVE:
            return None
        return self.value.split("_", 1)[1]

    @property
    def pair(self) -> "QuizSet | None":
        pairs = {
            QuizSet.PRE_ACUTE: QuizSet.POST_ACUTE,
            QuizSet.POST_ACUTE: QuizSet.PRE_ACUTE,
            QuizSet.PRE_CHRONIC: QuizSet.POST_CHRONIC,
            QuizSet.POST_CHRONIC: QuizSet.PRE_CHRONIC,
        }
        return pairs.get(self)
