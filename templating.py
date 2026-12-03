import hashlib
from datetime import datetime
from pathlib import Path

from fastapi.templating import Jinja2Templates

from data import content, i18n
from data.storage import is_configured as storage_configured
from enums import CaseFocus, Difficulty, FoodContext, NoteStatus, QuizSet, StageType

BASE_DIR = Path(__file__).resolve().parent
PROJECT_NAME = "NefroAprende"


def _static_version() -> str:
    digest = hashlib.md5()
    for name in ("css/styles.css", "js/app.js"):
        path = BASE_DIR / "static" / name
        if path.exists():
            digest.update(path.read_bytes())
    return digest.hexdigest()[:10]


STATIC_VERSION = _static_version()

templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

MONTHS = {
    "es": ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"],
    "en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
}


def static(path: str) -> str:
    return f"/static/{path}?v={STATIC_VERSION}"


def mascot(name: str) -> str:
    return static(f"img/mascots/{name}.webp")


def datefmt(value: datetime | None) -> str:
    if not value:
        return ""
    lang = i18n.get_lang()
    month = MONTHS[lang][value.month - 1]
    if lang == "en":
        return f"{month} {value.day}, {value.year}"
    return f"{value.day} {month} {value.year}"


MODULE_MASCOTS = {
    "info": "kidney",
    "paciente": "dr",
    "practicante": "prof",
}

NAV_ITEMS = [
    {"key": "inicio", "label": "Inicio", "href": "/", "icon": "fa-house"},
    {"key": "nefritis", "label": "Nefritis intersticial", "href": "/nefritis-intersticial", "icon": "fa-book-medical"},
    {"key": "paciente", "label": "Paciente", "href": "/paciente", "icon": "fa-user-doctor"},
    {"key": "practicante", "label": "Practicante", "href": "/practicante", "icon": "fa-graduation-cap"},
    {"key": "recursos", "label": "Recursos", "href": "/recursos", "icon": "fa-folder-open"},
]

templates.env.globals.update(
    PROJECT_NAME=PROJECT_NAME,
    NAV_ITEMS=NAV_ITEMS,
    MODULE_MASCOTS=MODULE_MASCOTS,
    DISCLAIMER=content.DISCLAIMER,
    NoteStatus=NoteStatus,
    FoodContext=FoodContext,
    QuizSet=QuizSet,
    StageType=StageType,
    Difficulty=Difficulty,
    CaseFocus=CaseFocus,
    static=static,
    mascot=mascot,
    storage_configured=storage_configured,
    current_year=lambda: datetime.now().year,
    current_lang=i18n.get_lang,
    LANGS=i18n.LANGS,
    _=i18n.t,
)
templates.env.filters["datefmt"] = datefmt
templates.env.filters["tr"] = i18n.tr
