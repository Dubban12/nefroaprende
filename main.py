import uuid
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.exception_handlers import http_exception_handler, request_validation_exception_handler
from fastapi.exceptions import RequestValidationError
from fastapi.staticfiles import StaticFiles
from starlette.exceptions import HTTPException as StarletteHTTPException

from data import i18n
from data.db import init_db
from routers import clinical_cases, dietary_notes, question_bank, web
from routers.deps import OWNER_COOKIE
from templating import PROJECT_NAME, templates

BASE_DIR = Path(__file__).resolve().parent


@asynccontextmanager
async def lifespan(_: FastAPI):
    init_db()
    yield


app = FastAPI(
    title=f"{PROJECT_NAME} API",
    description=(
        "Plataforma educativa sobre nefritis intersticial. "
        "Módulo Paciente (bitácora de dudas alimentarias para la consulta) y "
        "Módulo Practicante (casos clínicos y banco colaborativo de preguntas). "
        "No realiza diagnósticos ni prescribe dietas."
    ),
    version="1.0.0",
    lifespan=lifespan,
    docs_url=None,
    redoc_url=None,
    openapi_url=None,
)

app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")


@app.middleware("http")
async def anonymous_owner(request: Request, call_next):
    token = request.cookies.get(OWNER_COOKIE)
    is_new = not token
    request.state.owner = token or uuid.uuid4().hex
    response = await call_next(request)
    if is_new and not request.url.path.startswith("/static"):
        secure = request.headers.get("x-forwarded-proto", request.url.scheme) == "https"
        response.set_cookie(
            OWNER_COOKIE,
            request.state.owner,
            max_age=60 * 60 * 24 * 365,
            httponly=True,
            samesite="lax",
            secure=secure,
        )
    return response


@app.middleware("http")
async def language(request: Request, call_next):
    chosen = i18n.normalize(request.query_params.get("lang"))
    i18n.set_lang(i18n.resolve(chosen, request.cookies.get(i18n.LANG_COOKIE)))
    response = await call_next(request)
    if chosen and chosen != request.cookies.get(i18n.LANG_COOKIE):
        response.set_cookie(i18n.LANG_COOKIE, chosen, max_age=60 * 60 * 24 * 365, samesite="lax")
    return response


app.include_router(web.router)
app.include_router(dietary_notes.router, prefix="/api/dietary-notes", tags=["Paciente · Notas alimentarias"])
app.include_router(question_bank.router, prefix="/api/question-bank", tags=["Practicante · Banco de preguntas"])
app.include_router(clinical_cases.router, prefix="/api/clinical-cases", tags=["Practicante · Casos clínicos"])


def _wants_html(request: Request) -> bool:
    path = request.url.path
    if path.startswith(("/api", "/docs", "/redoc", "/openapi", "/static")):
        return False
    return "text/html" in request.headers.get("accept", "")


def _error_page(request: Request, status_code: int, detail: str):
    return templates.TemplateResponse(
        request,
        "error.html",
        {"active": "", "flash": None, "status_code": status_code, "detail": detail},
        status_code=status_code,
    )


@app.exception_handler(StarletteHTTPException)
async def html_errors(request: Request, exc: StarletteHTTPException):
    if not _wants_html(request):
        return await http_exception_handler(request, exc)
    return _error_page(request, exc.status_code, str(exc.detail))


@app.exception_handler(RequestValidationError)
async def html_validation_errors(request: Request, exc: RequestValidationError):
    if not _wants_html(request):
        return await request_validation_exception_handler(request, exc)
    return _error_page(request, 404, "Not Found")


@app.get("/health", tags=["Sistema"])
def health():
    return {"status": "ok", "app": PROJECT_NAME}
