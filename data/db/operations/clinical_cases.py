from sqlmodel import Session, select

from data.db.operations.errors import NotFoundError
from data.db.operations.question_bank import score_message
from models import (
    AnswerResult,
    CaseStage,
    CaseStagePublic,
    ClinicalCase,
    ClinicalCaseCreate,
    ClinicalCaseSummary,
    EvaluationResult,
)


def list_cases(session: Session) -> list[ClinicalCaseSummary]:
    cases = session.exec(select(ClinicalCase).order_by(ClinicalCase.id)).all()
    return [ClinicalCaseSummary.model_validate(case, update={"stage_count": len(case.stages)}) for case in cases]


def get_case(session: Session, case_id: int) -> ClinicalCase:
    case = session.get(ClinicalCase, case_id)
    if not case:
        raise NotFoundError(f"No existe el caso clínico con id {case_id}")
    return case


def public_stages(case: ClinicalCase) -> list[CaseStagePublic]:
    return [
        CaseStagePublic(
            id=stage.id,
            position=stage.position,
            stage_type=stage.stage_type,
            stage_label=stage.stage_type.label,
            narrative=stage.narrative,
            question=stage.question,
            options=stage.options(),
        )
        for stage in case.stages
    ]


def create_case(session: Session, data: ClinicalCaseCreate) -> ClinicalCase:
    case = ClinicalCase.model_validate(data.model_dump(exclude={"stages"}))
    case.stages = [CaseStage.model_validate(stage) for stage in data.stages]
    session.add(case)
    session.commit()
    session.refresh(case)
    return case


def delete_case(session: Session, case_id: int) -> ClinicalCaseSummary:
    case = get_case(session, case_id)
    snapshot = ClinicalCaseSummary.model_validate(case, update={"stage_count": len(case.stages)})
    session.delete(case)
    session.commit()
    return snapshot


def evaluate_case(session: Session, case_id: int, answers: dict[int, str]) -> EvaluationResult:
    case = get_case(session, case_id)
    results: list[AnswerResult] = []
    for stage in case.stages:
        selected = answers.get(stage.id)
        results.append(
            AnswerResult(
                item_id=stage.id,
                selected=selected,
                is_correct=selected == stage.correct_option,
                correct_option=stage.correct_option,
                explanation=stage.explanation,
                label=f"Etapa {stage.position} · {stage.stage_type.label}",
            )
        )
    total = len(results)
    correct = sum(r.is_correct for r in results)
    pct = round(correct * 100 / total) if total else 0
    return EvaluationResult(total=total, correct=correct, score_pct=pct, message=score_message(pct), results=results)
