from fastapi import APIRouter, File, Form, Request, UploadFile
from fastapi.responses import HTMLResponse, RedirectResponse
from pydantic import ValidationError

from data import content, i18n, moderation
from data.db import SessionDep
from data.db.operations import clinical_cases as case_ops
from data.db.operations import dietary_notes as note_ops
from data.db.operations import question_bank as question_ops
from data.db.operations.errors import ForbiddenError, NotFoundError
from data.storage import StorageError, has_file, upload_image
from enums import NoteStatus, QuizSet, UploadFolder
from models import DietaryNoteCreate, DietaryNoteUpdate, QuestionCreate, QuestionPublic, QuestionUpdate
from routers.deps import OwnerDep
from templating import templates

router = APIRouter(include_in_schema=False)

FLASH = {
    "nota_creada": ("success", "¡Listo! Tu nota quedó guardada para tu próxima consulta."),
    "nota_actualizada": ("success", "Nota actualizada."),
    "nota_eliminada": ("info", "Nota eliminada."),
    "nota_estado": ("success", "Estado de la nota actualizado."),
    "pregunta_creada": ("success", "¡Gracias por aportar! Tu pregunta quedó en revisión y aparecerá en el banco cuando sea aprobada."),
    "pregunta_actualizada": ("success", "Pregunta actualizada. Volverá a aparecer en el banco cuando sea revisada."),
    "pregunta_aprobada": ("success", "Pregunta aprobada y publicada en el banco."),
    "pregunta_moderada": ("info", "Pregunta eliminada del banco."),
    "pregunta_eliminada": ("info", "Pregunta eliminada."),
    "no_encontrado": ("warning", "No encontramos ese elemento."),
    "no_permitido": ("warning", "Solo puedes modificar las preguntas que tú creaste."),
}


def render(request: Request, name: str, active: str, status_code: int = 200, **context) -> HTMLResponse:
    flash = FLASH.get(request.query_params.get("msg", ""))
    if context.get("errors"):
        context["errors"] = {field: i18n.t(message) for field, message in context["errors"].items()}
    return templates.TemplateResponse(
        request, name, {"active": active, "flash": flash, **context}, status_code=status_code
    )


def redirect(url: str, msg: str | None = None) -> RedirectResponse:
    separator = "&" if "?" in url else "?"
    return RedirectResponse(f"{url}{separator}msg={msg}" if msg else url, status_code=303)


def safe_next(value: str | None, default: str) -> str:
    return value if value and value.startswith("/") and not value.startswith("//") else default


def clean(value: str | None) -> str | None:
    value = (value or "").strip()
    return value or None


def form_errors(exc: ValidationError) -> dict[str, str]:
    messages: dict[str, str] = {}
    for error in exc.errors():
        field = str(error["loc"][-1]) if error["loc"] else "__all__"
        ctx = error.get("ctx", {})
        kind = error["type"]
        if kind == "string_too_short":
            text = f"Escribe al menos {ctx.get('min_length')} caracteres."
        elif kind == "string_too_long":
            text = f"Máximo {ctx.get('max_length')} caracteres."
        elif kind in {"enum", "literal_error"}:
            text = "Selecciona una opción válida."
        elif kind in {"missing", "string_type"}:
            text = "Este campo es obligatorio."
        else:
            text = "Revisa este campo."
        messages.setdefault(field, text)
    return messages


@router.get("/", response_class=HTMLResponse)
def home(request: Request):
    return render(request, "index.html", "inicio")


@router.get("/recursos", response_class=HTMLResponse)
def resources(request: Request):
    return render(request, "recursos.html", "recursos", c=i18n.Localized(content))


@router.get("/nefritis-intersticial", response_class=HTMLResponse)
def nephritis(request: Request):
    return render(request, "nefritis.html", "nefritis", c=i18n.Localized(content))


@router.get("/paciente", response_class=HTMLResponse)
def patient_home(request: Request, session: SessionDep, owner: OwnerDep):
    return render(
        request,
        "paciente/index.html",
        "paciente",
        c=i18n.Localized(content),
        counts=note_ops.count_by_status(session, owner),
    )


@router.get("/paciente/notas", response_class=HTMLResponse)
def notes_list(request: Request, session: SessionDep, owner: OwnerDep, estado: str | None = None):
    status_filter = NoteStatus(estado) if estado in {s.value for s in NoteStatus} else None
    return render(
        request,
        "paciente/notas.html",
        "paciente",
        notes=note_ops.list_notes(session, owner, status_filter),
        counts=note_ops.count_by_status(session, owner),
        estado=status_filter.value if status_filter else "",
    )


@router.get("/paciente/notas/nueva", response_class=HTMLResponse)
def note_new(request: Request):
    return render(request, "paciente/nota_form.html", "paciente", note=None, values={}, errors={})


@router.post("/paciente/notas", response_class=HTMLResponse)
async def note_create(
    request: Request,
    session: SessionDep,
    owner: OwnerDep,
    topic_or_food: str = Form(""),
    food_context: str = Form("otro"),
    question_for_appointment: str = Form(""),
    personal_note: str = Form(""),
    image: UploadFile | None = File(None),
):
    values = {
        "topic_or_food": topic_or_food.strip(),
        "food_context": food_context,
        "question_for_appointment": question_for_appointment.strip(),
        "personal_note": clean(personal_note),
    }
    try:
        data = DietaryNoteCreate.model_validate(values)
    except ValidationError as exc:
        return render(
            request, "paciente/nota_form.html", "paciente", 422, note=None, values=values, errors=form_errors(exc)
        )

    image_url = None
    if has_file(image):
        try:
            image_url = await upload_image(image, UploadFolder.FOOD_LABELS)
        except StorageError as exc:
            return render(
                request,
                "paciente/nota_form.html",
                "paciente",
                400,
                note=None,
                values=values,
                errors={"image": str(exc)},
            )

    note_ops.create_note(session, data, owner, image_url)
    return redirect("/paciente/notas", "nota_creada")


@router.get("/paciente/notas/imprimir", response_class=HTMLResponse)
def notes_print(request: Request, session: SessionDep, owner: OwnerDep):
    notes = note_ops.list_notes(session, owner)
    return render(
        request,
        "paciente/imprimir.html",
        "paciente",
        pending=[n for n in notes if n.status == NoteStatus.PENDING],
        resolved=[n for n in notes if n.status == NoteStatus.RESOLVED],
    )


@router.get("/paciente/notas/{note_id}/editar", response_class=HTMLResponse)
def note_edit(request: Request, note_id: int, session: SessionDep, owner: OwnerDep):
    try:
        note = note_ops.get_note(session, note_id, owner)
    except NotFoundError:
        return redirect("/paciente/notas", "no_encontrado")
    return render(request, "paciente/nota_form.html", "paciente", note=note, values=note.model_dump(), errors={})


@router.post("/paciente/notas/{note_id}/editar", response_class=HTMLResponse)
async def note_update(
    request: Request,
    note_id: int,
    session: SessionDep,
    owner: OwnerDep,
    topic_or_food: str = Form(""),
    food_context: str = Form("otro"),
    question_for_appointment: str = Form(""),
    personal_note: str = Form(""),
    status: str = Form(NoteStatus.PENDING.value),
    professional_guidance: str = Form(""),
    remove_image: bool = Form(False),
    image: UploadFile | None = File(None),
):
    try:
        note = note_ops.get_note(session, note_id, owner)
    except NotFoundError:
        return redirect("/paciente/notas", "no_encontrado")

    values = {
        "topic_or_food": topic_or_food.strip(),
        "food_context": food_context,
        "question_for_appointment": question_for_appointment.strip(),
        "personal_note": personal_note.strip(),
        "status": status,
        "professional_guidance": professional_guidance.strip(),
    }
    try:
        changes = DietaryNoteUpdate.model_validate(values)
        DietaryNoteCreate.model_validate({**values, "personal_note": clean(personal_note)})
    except ValidationError as exc:
        return render(
            request, "paciente/nota_form.html", "paciente", 422, note=note, values=values, errors=form_errors(exc)
        )

    if has_file(image):
        try:
            note_ops.set_image(session, note_id, await upload_image(image, UploadFolder.FOOD_LABELS), owner)
        except StorageError as exc:
            return render(
                request,
                "paciente/nota_form.html",
                "paciente",
                400,
                note=note,
                values=values,
                errors={"image": str(exc)},
            )
    elif remove_image and note.image_url:
        note.image_url = None
        session.add(note)
        session.commit()

    note_ops.update_note(session, note_id, changes, owner)
    return redirect("/paciente/notas", "nota_actualizada")


@router.post("/paciente/notas/{note_id}/estado")
def note_toggle(note_id: int, session: SessionDep, owner: OwnerDep, next: str = Form("/paciente/notas")):
    try:
        note_ops.toggle_status(session, note_id, owner)
    except NotFoundError:
        return redirect("/paciente/notas", "no_encontrado")
    return redirect(safe_next(next, "/paciente/notas"), "nota_estado")


@router.post("/paciente/notas/{note_id}/eliminar")
def note_delete(note_id: int, session: SessionDep, owner: OwnerDep):
    try:
        note_ops.delete_note(session, note_id, owner)
    except NotFoundError:
        return redirect("/paciente/notas", "no_encontrado")
    return redirect("/paciente/notas", "nota_eliminada")


@router.get("/practicante", response_class=HTMLResponse)
def student_home(request: Request, session: SessionDep):
    return render(
        request,
        "practicante/index.html",
        "practicante",
        c=i18n.Localized(content),
        cases=case_ops.list_cases(session),
        question_counts=question_ops.summary(session),
    )


@router.get("/practicante/casos/{case_id}", response_class=HTMLResponse)
def case_simulation(request: Request, case_id: int, session: SessionDep):
    try:
        case = case_ops.get_case(session, case_id)
    except NotFoundError:
        return redirect("/practicante", "no_encontrado")
    stages = i18n.tr([s.model_dump(mode="json") for s in case_ops.public_stages(case)])
    return render(request, "practicante/caso.html", "practicante", case=case, stages=stages)


@router.get("/practicante/quiz/{quiz_set}", response_class=HTMLResponse)
def quiz(request: Request, quiz_set: QuizSet, session: SessionDep):
    questions = i18n.tr(
        [
            QuestionPublic(id=q.id, statement=q.statement, options=q.options()).model_dump(mode="json")
            for q in question_ops.list_questions(session, quiz_set)
        ]
    )
    return render(request, "practicante/quiz.html", "practicante", quiz_set=quiz_set, questions=questions)


@router.get("/practicante/banco", response_class=HTMLResponse)
def question_bank(request: Request, session: SessionDep, owner: OwnerDep, set: str | None = None):
    set_filter = QuizSet(set) if set in {s.value for s in QuizSet} else None
    questions = question_ops.list_questions(session, set_filter, owner)
    editable = {q.id for q in questions if question_ops.can_edit(q, owner)}
    return render(
        request,
        "practicante/banco.html",
        "practicante",
        questions=questions,
        editable=editable,
        counts=question_ops.summary(session),
        current_set=set_filter.value if set_filter else "",
    )


@router.get("/practicante/banco/nueva", response_class=HTMLResponse)
def question_new(request: Request):
    return render(request, "practicante/pregunta_form.html", "practicante", question=None, values={}, errors={})


def _question_values(statement, option_a, option_b, option_c, option_d, correct_option, explanation, author) -> dict:
    return {
        "statement": statement.strip(),
        "option_a": option_a.strip(),
        "option_b": option_b.strip(),
        "option_c": option_c.strip(),
        "option_d": option_d.strip(),
        "correct_option": correct_option,
        "explanation": explanation.strip(),
        "author": clean(author),
    }


@router.post("/practicante/banco", response_class=HTMLResponse)
def question_create(
    request: Request,
    session: SessionDep,
    owner: OwnerDep,
    statement: str = Form(""),
    option_a: str = Form(""),
    option_b: str = Form(""),
    option_c: str = Form(""),
    option_d: str = Form(""),
    correct_option: str = Form(""),
    explanation: str = Form(""),
    author: str = Form(""),
):
    values = _question_values(statement, option_a, option_b, option_c, option_d, correct_option, explanation, author)
    try:
        data = QuestionCreate.model_validate({**values, "quiz_set": QuizSet.COLLABORATIVE})
    except ValidationError as exc:
        return render(
            request,
            "practicante/pregunta_form.html",
            "practicante",
            422,
            question=None,
            values=values,
            errors=form_errors(exc),
        )
    question_ops.create_question(session, data, owner)
    return redirect("/practicante/banco?set=colaborativa", "pregunta_creada")


@router.get("/practicante/banco/{question_id}/editar", response_class=HTMLResponse)
def question_edit(request: Request, question_id: int, session: SessionDep, owner: OwnerDep):
    try:
        question = question_ops.get_question(session, question_id)
    except NotFoundError:
        return redirect("/practicante/banco", "no_encontrado")
    if not question_ops.can_edit(question, owner):
        return redirect("/practicante/banco", "no_permitido")
    return render(
        request,
        "practicante/pregunta_form.html",
        "practicante",
        question=question,
        values=question.model_dump(),
        errors={},
    )


@router.post("/practicante/banco/{question_id}/editar", response_class=HTMLResponse)
def question_update(
    request: Request,
    question_id: int,
    session: SessionDep,
    owner: OwnerDep,
    statement: str = Form(""),
    option_a: str = Form(""),
    option_b: str = Form(""),
    option_c: str = Form(""),
    option_d: str = Form(""),
    correct_option: str = Form(""),
    explanation: str = Form(""),
    author: str = Form(""),
):
    values = _question_values(statement, option_a, option_b, option_c, option_d, correct_option, explanation, author)
    try:
        question = question_ops.get_question(session, question_id)
        QuestionCreate.model_validate(values)
        question_ops.update_question(session, question_id, QuestionUpdate.model_validate(values), owner)
    except NotFoundError:
        return redirect("/practicante/banco", "no_encontrado")
    except ForbiddenError:
        return redirect("/practicante/banco", "no_permitido")
    except ValidationError as exc:
        return render(
            request,
            "practicante/pregunta_form.html",
            "practicante",
            422,
            question=question,
            values=values,
            errors=form_errors(exc),
        )
    return redirect("/practicante/banco?set=colaborativa", "pregunta_actualizada")


@router.post("/practicante/banco/{question_id}/eliminar")
def question_delete(question_id: int, session: SessionDep, owner: OwnerDep):
    try:
        question_ops.delete_question(session, question_id, owner)
    except NotFoundError:
        return redirect("/practicante/banco", "no_encontrado")
    except ForbiddenError:
        return redirect("/practicante/banco", "no_permitido")
    return redirect("/practicante/banco?set=colaborativa", "pregunta_eliminada")


@router.get("/moderacion", response_class=HTMLResponse)
def moderation_panel(request: Request, session: SessionDep):
    admin = moderation.is_admin(request)
    return render(
        request,
        "practicante/moderacion.html",
        "practicante",
        configured=bool(moderation.admin_key()),
        is_admin=admin,
        error=None,
        pending=question_ops.pending_questions(session) if admin else [],
        published=question_ops.published_contributions(session) if admin else [],
    )


@router.post("/moderacion/entrar", response_class=HTMLResponse)
def moderation_login(request: Request, key: str = Form("")):
    if not moderation.check_key(key):
        return render(
            request,
            "practicante/moderacion.html",
            "practicante",
            401,
            configured=bool(moderation.admin_key()),
            is_admin=False,
            error="Clave incorrecta.",
            pending=[],
            published=[],
        )
    response = redirect("/moderacion")
    secure = request.headers.get("x-forwarded-proto", request.url.scheme) == "https"
    response.set_cookie(
        moderation.ADMIN_COOKIE,
        moderation.admin_token(),
        max_age=60 * 60 * 8,
        httponly=True,
        samesite="lax",
        secure=secure,
    )
    return response


@router.post("/moderacion/salir")
def moderation_logout():
    response = redirect("/moderacion")
    response.delete_cookie(moderation.ADMIN_COOKIE)
    return response


@router.post("/moderacion/{question_id}/aprobar")
def moderation_approve(request: Request, question_id: int, session: SessionDep):
    if not moderation.is_admin(request):
        return redirect("/moderacion")
    try:
        question_ops.approve_question(session, question_id)
    except NotFoundError:
        return redirect("/moderacion", "no_encontrado")
    return redirect("/moderacion", "pregunta_aprobada")


@router.post("/moderacion/{question_id}/eliminar")
def moderation_delete(request: Request, question_id: int, session: SessionDep):
    if not moderation.is_admin(request):
        return redirect("/moderacion")
    try:
        question_ops.moderate_delete(session, question_id)
    except NotFoundError:
        return redirect("/moderacion", "no_encontrado")
    except ForbiddenError:
        return redirect("/moderacion", "no_permitido")
    return redirect("/moderacion", "pregunta_moderada")
