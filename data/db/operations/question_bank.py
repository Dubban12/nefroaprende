from sqlmodel import Session, col, or_, select

from data.db.operations.errors import ForbiddenError, NotFoundError
from enums import QuizSet
from models import AnswerResult, EvaluationResult, Question, QuestionCreate, QuestionRead, QuestionUpdate, utcnow

ORDER = [QuizSet.PRE_ACUTE, QuizSet.POST_ACUTE, QuizSet.PRE_CHRONIC, QuizSet.POST_CHRONIC, QuizSet.COLLABORATIVE]


def list_questions(session: Session, quiz_set: QuizSet | None = None, owner: str | None = None) -> list[Question]:
    visible = col(Question.approved)
    if owner:
        visible = or_(col(Question.approved), Question.owner_token == owner)
    stmt = select(Question).where(visible)
    if quiz_set:
        stmt = stmt.where(Question.quiz_set == quiz_set)
    stmt = stmt.order_by(col(Question.is_seed).desc(), col(Question.id))
    return list(session.exec(stmt).all())


def summary(session: Session) -> dict[str, int]:
    counts = {s.value: 0 for s in ORDER}
    for q in session.exec(select(Question).where(col(Question.approved))).all():
        counts[q.quiz_set.value] += 1
    return counts


def pending_questions(session: Session) -> list[Question]:
    stmt = select(Question).where(col(Question.approved).is_(False)).order_by(col(Question.created_at))
    return list(session.exec(stmt).all())


def published_contributions(session: Session) -> list[Question]:
    stmt = (
        select(Question)
        .where(col(Question.approved), col(Question.is_seed).is_(False))
        .order_by(col(Question.created_at).desc())
    )
    return list(session.exec(stmt).all())


def get_question(session: Session, question_id: int) -> Question:
    question = session.get(Question, question_id)
    if not question:
        raise NotFoundError(f"No existe la pregunta con id {question_id}")
    return question


def _editable(question: Question, owner: str | None) -> None:
    if question.is_seed:
        raise ForbiddenError("Las preguntas base del equipo NefroAprende no se pueden modificar.")
    if question.owner_token and question.owner_token != owner:
        raise ForbiddenError("Solo quien creó la pregunta puede modificarla o eliminarla.")


def can_edit(question: Question, owner: str | None) -> bool:
    try:
        _editable(question, owner)
        return True
    except ForbiddenError:
        return False


def create_question(session: Session, data: QuestionCreate, owner: str | None) -> Question:
    question = Question.model_validate(
        data,
        update={"owner_token": owner, "is_seed": False, "approved": False, "quiz_set": QuizSet.COLLABORATIVE},
    )
    session.add(question)
    session.commit()
    session.refresh(question)
    return question


def update_question(session: Session, question_id: int, data: QuestionUpdate, owner: str | None) -> Question:
    question = get_question(session, question_id)
    _editable(question, owner)
    changes = {k: v for k, v in data.model_dump(exclude_unset=True).items() if v is not None or k == "author"}
    question.sqlmodel_update(changes)
    question.approved = False
    question.updated_at = utcnow()
    session.add(question)
    session.commit()
    session.refresh(question)
    return question


def delete_question(session: Session, question_id: int, owner: str | None) -> QuestionRead:
    question = get_question(session, question_id)
    _editable(question, owner)
    snapshot = QuestionRead.model_validate(question)
    session.delete(question)
    session.commit()
    return snapshot


def approve_question(session: Session, question_id: int) -> Question:
    question = get_question(session, question_id)
    question.approved = True
    session.add(question)
    session.commit()
    session.refresh(question)
    return question


def moderate_delete(session: Session, question_id: int) -> None:
    question = get_question(session, question_id)
    if question.is_seed:
        raise ForbiddenError("Las preguntas base del equipo NefroAprende no se pueden modificar.")
    session.delete(question)
    session.commit()


def score_message(pct: int) -> str:
    if pct >= 80:
        return "¡Excelente! Dominas este tema."
    if pct >= 60:
        return "Buen trabajo. Repasa las explicaciones para afianzar."
    if pct >= 40:
        return "Vas en camino: revisa la información de alto rendimiento."
    return "Este tema requiere más estudio. ¡Tú puedes!"


def evaluate(session: Session, submission: dict[int, str], reveal: bool = True) -> EvaluationResult:
    results: list[AnswerResult] = []
    for question_id, selected in submission.items():
        question = session.get(Question, question_id)
        if not question:
            raise NotFoundError(f"No existe la pregunta con id {question_id}")
        is_correct = selected == question.correct_option
        results.append(
            AnswerResult(
                item_id=question_id,
                selected=selected,
                is_correct=is_correct,
                correct_option=question.correct_option if reveal else None,
                explanation=question.explanation if reveal else None,
            )
        )
    total = len(results)
    correct = sum(r.is_correct for r in results)
    pct = round(correct * 100 / total) if total else 0
    return EvaluationResult(total=total, correct=correct, score_pct=pct, message=score_message(pct), results=results)
