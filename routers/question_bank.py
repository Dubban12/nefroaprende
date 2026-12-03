from fastapi import APIRouter, HTTPException, status

from data import i18n
from data.db import SessionDep
from data.db.operations import question_bank as ops
from data.db.operations.errors import ForbiddenError, NotFoundError
from enums import QuizSet
from models import AnswerSubmission, Confirmation, EvaluationResult, QuestionCreate, QuestionRead, QuestionUpdate
from routers.deps import OwnerDep, to_http

router = APIRouter()


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=Confirmation[QuestionRead])
def create_question(question: QuestionCreate, session: SessionDep, owner: OwnerDep):
    created = ops.create_question(session, question, owner)
    return {"message": i18n.t("¡Gracias! Tu pregunta quedó en revisión y aparecerá en el banco cuando sea aprobada"), "data": created}


@router.get("/", response_model=list[QuestionRead])
def list_questions(session: SessionDep, quiz_set: QuizSet | None = None):
    questions = ops.list_questions(session, quiz_set)
    if not questions:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=i18n.t("No hay preguntas registradas"))
    return questions


@router.get("/summary", response_model=dict[str, int])
def questions_summary(session: SessionDep):
    return ops.summary(session)


@router.post("/evaluate", response_model=EvaluationResult)
def evaluate_answers(submission: AnswerSubmission, session: SessionDep, reveal: bool = True):
    try:
        return i18n.tr(ops.evaluate(session, submission.answers, reveal).model_dump())
    except NotFoundError as exc:
        raise to_http(exc) from exc


@router.get("/{question_id}", response_model=QuestionRead)
def get_question(question_id: int, session: SessionDep):
    try:
        return ops.get_question(session, question_id)
    except NotFoundError as exc:
        raise to_http(exc) from exc


@router.patch("/{question_id}", response_model=Confirmation[QuestionRead])
def update_question(question_id: int, changes: QuestionUpdate, session: SessionDep, owner: OwnerDep):
    try:
        updated = ops.update_question(session, question_id, changes, owner)
    except (NotFoundError, ForbiddenError) as exc:
        raise to_http(exc) from exc
    return {"message": i18n.t("Pregunta actualizada"), "data": updated}


@router.delete("/{question_id}", response_model=Confirmation[QuestionRead])
def delete_question(question_id: int, session: SessionDep, owner: OwnerDep):
    try:
        deleted = ops.delete_question(session, question_id, owner)
    except (NotFoundError, ForbiddenError) as exc:
        raise to_http(exc) from exc
    return {"message": i18n.t("Pregunta eliminada"), "data": deleted}
