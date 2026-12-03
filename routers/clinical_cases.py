from fastapi import APIRouter, HTTPException, status

from data import i18n
from data.db import SessionDep
from data.db.operations import clinical_cases as ops
from data.db.operations.errors import NotFoundError
from models import (
    AnswerSubmission,
    ClinicalCaseCreate,
    ClinicalCaseRead,
    ClinicalCaseSummary,
    Confirmation,
    EvaluationResult,
)
from routers.deps import to_http

router = APIRouter()


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=Confirmation[ClinicalCaseRead])
def create_case(case: ClinicalCaseCreate, session: SessionDep):
    created = ops.create_case(session, case)
    return {"message": i18n.t("Caso clínico creado"), "data": created}


@router.get("/", response_model=list[ClinicalCaseSummary])
def list_cases(session: SessionDep):
    cases = ops.list_cases(session)
    if not cases:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=i18n.t("No hay casos clínicos registrados"))
    return cases


@router.get("/{case_id}", response_model=ClinicalCaseRead)
def get_case(case_id: int, session: SessionDep):
    try:
        return ops.get_case(session, case_id)
    except NotFoundError as exc:
        raise to_http(exc) from exc


@router.post("/{case_id}/evaluate", response_model=EvaluationResult)
def evaluate_case(case_id: int, submission: AnswerSubmission, session: SessionDep):
    try:
        return i18n.tr(ops.evaluate_case(session, case_id, submission.answers).model_dump())
    except NotFoundError as exc:
        raise to_http(exc) from exc


@router.delete("/{case_id}", response_model=Confirmation[ClinicalCaseSummary])
def delete_case(case_id: int, session: SessionDep):
    try:
        deleted = ops.delete_case(session, case_id)
    except NotFoundError as exc:
        raise to_http(exc) from exc
    return {"message": i18n.t("Caso clínico eliminado"), "data": deleted}
