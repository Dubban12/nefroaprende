"""Módulo Practicante: casos clínicos simulados por etapas con opciones de decisión."""

from sqlmodel import Field, Relationship, SQLModel

from enums import CaseFocus, Difficulty, OptionLetter, StageType


class ClinicalCaseBase(SQLModel):
    title: str = Field(min_length=5, max_length=150)
    summary: str = Field(min_length=10, max_length=600)
    patient_profile: str = Field(min_length=5, max_length=300)
    difficulty: Difficulty = Field(default=Difficulty.INTERMEDIATE)
    focus: CaseFocus = Field(default=CaseFocus.ACUTE)


class ClinicalCase(ClinicalCaseBase, table=True):
    __tablename__ = "clinical_cases"

    id: int | None = Field(default=None, primary_key=True)
    stages: list["CaseStage"] = Relationship(
        back_populates="case",
        sa_relationship_kwargs={"order_by": "CaseStage.position", "cascade": "all, delete-orphan"},
    )


class CaseStageBase(SQLModel):
    position: int = Field(ge=1, description="Orden de la etapa dentro del caso")
    stage_type: StageType
    narrative: str = Field(min_length=5, max_length=1200, description="Información que recibe el practicante")
    question: str = Field(min_length=5, max_length=400)
    option_a: str = Field(max_length=250)
    option_b: str = Field(max_length=250)
    option_c: str = Field(max_length=250)
    option_d: str = Field(max_length=250)
    correct_option: OptionLetter
    explanation: str = Field(min_length=5, max_length=800, description="Retroalimentación al finalizar")


class CaseStage(CaseStageBase, table=True):
    __tablename__ = "case_stages"

    id: int | None = Field(default=None, primary_key=True)
    case_id: int = Field(foreign_key="clinical_cases.id", index=True)
    case: ClinicalCase | None = Relationship(back_populates="stages")

    def options(self) -> list[tuple[str, str]]:
        return [("A", self.option_a), ("B", self.option_b), ("C", self.option_c), ("D", self.option_d)]


class CaseStageRead(CaseStageBase):
    id: int


class CaseStagePublic(SQLModel):
    """Etapa sin respuesta correcta ni explicación (la evaluación ocurre en el servidor)."""

    id: int
    position: int
    stage_type: StageType
    stage_label: str
    narrative: str
    question: str
    options: list[tuple[str, str]]


class ClinicalCaseCreate(ClinicalCaseBase):
    stages: list[CaseStageBase] = Field(default_factory=list)


class ClinicalCaseSummary(ClinicalCaseBase):
    id: int
    stage_count: int = 0


class ClinicalCaseRead(ClinicalCaseBase):
    id: int
    stages: list[CaseStageRead] = Field(default_factory=list)
