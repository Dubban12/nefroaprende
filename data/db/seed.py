import csv
import logging
from pathlib import Path

from sqlmodel import Session, select

from enums import CaseFocus, Difficulty, OptionLetter, QuizSet, StageType
from models import CaseStage, ClinicalCase, Question

logger = logging.getLogger("nefroaprende.seed")
CSV_DIR = Path(__file__).resolve().parents[1] / "csv"


def _read(name: str) -> list[dict[str, str]]:
    with open(CSV_DIR / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def seed_questions(session: Session) -> None:
    if session.exec(select(Question).limit(1)).first():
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
            )
        )
    session.commit()
    logger.info("Banco de preguntas inicial cargado")


def seed_cases(session: Session) -> None:
    if session.exec(select(ClinicalCase).limit(1)).first():
        return
    stages_by_case: dict[str, list[dict[str, str]]] = {}
    for row in _read("clinical_case_stages.csv"):
        stages_by_case.setdefault(row["case_key"], []).append(row)
    for row in _read("clinical_cases.csv"):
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
    session.commit()
    logger.info("Casos clínicos iniciales cargados")


def seed_database(session: Session) -> None:
    seed_questions(session)
    seed_cases(session)
