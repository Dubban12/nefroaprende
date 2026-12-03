import csv
import logging
from pathlib import Path

from sqlalchemy import text
from sqlmodel import Session, col, select

from enums import CaseFocus, Difficulty, OptionLetter, QuizSet, StageType
from models import CaseStage, ClinicalCase, Question

logger = logging.getLogger("nefroaprende.seed")
CSV_DIR = Path(__file__).resolve().parents[1] / "csv"
SEED_LOCK_ID = 724501


def _read(name: str) -> list[dict[str, str]]:
    with open(CSV_DIR / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def seed_questions(session: Session) -> None:
    if session.exec(select(Question).where(col(Question.is_seed)).limit(1)).first():
        return
    for row in _read("question_bank_seed.csv"):
        session.add(
            Question(
                statement=row["statement"],
                option_a=row["option_a"],
                option_b=row["option_b"],
                option_c=row["option_c"],
                option_d=row["option_d"],
                correct_option=OptionLetter(row["correct_option"]),
                explanation=row["explanation"],
                quiz_set=QuizSet(row["quiz_set"]),
                author="Equipo NefroAprende",
                is_seed=True,
                approved=True,
            )
        )
    session.flush()
    logger.info("Banco de preguntas inicial cargado")


def seed_cases(session: Session) -> None:
    existing = set(session.exec(select(ClinicalCase.title)).all())
    stages_by_case: dict[str, list[dict[str, str]]] = {}
    for row in _read("clinical_case_stages.csv"):
        stages_by_case.setdefault(row["case_key"], []).append(row)
    added = 0
    for row in _read("clinical_cases.csv"):
        if row["title"] in existing:
            continue
        case = ClinicalCase(
            title=row["title"],
            summary=row["summary"],
            patient_profile=row["patient_profile"],
            difficulty=Difficulty(row["difficulty"]),
            focus=CaseFocus(row["focus"]),
        )
        case.stages = [
            CaseStage(
                position=int(s["position"]),
                stage_type=StageType(s["stage_type"]),
                narrative=s["narrative"],
                question=s["question"],
                option_a=s["option_a"],
                option_b=s["option_b"],
                option_c=s["option_c"],
                option_d=s["option_d"],
                correct_option=OptionLetter(s["correct_option"]),
                explanation=s["explanation"],
            )
            for s in sorted(stages_by_case.get(row["key"], []), key=lambda s: int(s["position"]))
        ]
        session.add(case)
        existing.add(row["title"])
        added += 1
    if added:
        session.flush()
        logger.info("Casos clínicos iniciales cargados")


def remove_duplicates(session: Session) -> None:
    seen_cases: set[str] = set()
    for case in session.exec(select(ClinicalCase).order_by(col(ClinicalCase.id))).all():
        if case.title in seen_cases:
            session.delete(case)
        else:
            seen_cases.add(case.title)
    seen_questions: set[tuple[str, str]] = set()
    for question in session.exec(select(Question).where(col(Question.is_seed)).order_by(col(Question.id))).all():
        key = (question.quiz_set.value, question.statement)
        if key in seen_questions:
            session.delete(question)
        else:
            seen_questions.add(key)
    session.flush()


def seed_database(session: Session) -> None:
    if session.get_bind().dialect.name == "postgresql":
        session.connection().execute(text("SELECT pg_advisory_xact_lock(:id)"), {"id": SEED_LOCK_ID})
    seed_questions(session)
    seed_cases(session)
    remove_duplicates(session)
    session.commit()
