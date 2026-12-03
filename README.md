# NefroAprende 🫘

Plataforma educativa sobre **nefritis intersticial** (proyecto COIL), hecha con **FastAPI + SQLModel + Jinja2 + Bulma**.

- **Módulo Paciente (Dr. Renito)**: para personas ya diagnosticadas. Bitácora CRUD de dudas alimentarias para la consulta, complicaciones (pop-ups), checklist, prevención, diagnóstico paso a paso, preguntas frecuentes y resumen imprimible en PDF.
- **Módulo Practicante (Prof. Renito)**: casos clínicos por etapas evaluados en el servidor, pretest y postest (agudo y crónico), información de alto rendimiento y banco colaborativo de preguntas (CRUD).
- **Nefritis intersticial (Kidney Renito)**: qué es, causas, síntomas, diagnóstico, tratamiento, complicaciones y riñón interactivo (sano / agudo / crónico).

> NefroAprende es educativo: no hace diagnósticos ni prescribe dietas.

## Idiomas

La interfaz está en español por defecto y se puede cambiar a inglés con el selector **ES | EN** del menú (o con `?lang=en`). La elección se guarda en la cookie `nefro_lang`. Las traducciones están centralizadas en `data/i18n.py`, `data/translations_en.py` y `data/translations_en_content.py`.

## Estructura

```
nefroaprende/
├── main.py                 # App, lifespan (crea tablas y datos base), routers, static, errores
├── templating.py           # Jinja2Templates + variables globales (enums, mascotas, navegación)
├── enums/                  # Valores controlados (estado de nota, contexto alimentario, sets, etapas…)
├── models/                 # SQLModel: tablas (table=True) y esquemas Base / Create / Update / Read
├── routers/
│   ├── dietary_notes.py    # API  /api/dietary-notes   (Paciente)
│   ├── question_bank.py    # API  /api/question-bank   (Practicante)
│   ├── clinical_cases.py   # API  /api/clinical-cases  (Practicante)
│   ├── web.py              # Vistas HTML (Jinja2)
│   └── deps.py             # Dependencias compartidas
├── data/
│   ├── db/connection.py    # Engine, sesión e init_db()
│   ├── db/operations/      # Acceso a datos (lo usan la API y la web)
│   ├── db/seed.py          # Carga inicial desde data/csv/
│   ├── csv/                # Preguntas y casos clínicos base
│   ├── content.py          # Contenido educativo de las páginas
│   ├── i18n.py             # Idioma actual y traducción es → en
│   └── storage.py          # Supabase Storage (fotos de etiquetas)
├── templates/              # base.html, partials/, macros/ui.html, paciente/, practicante/
├── static/                 # css/styles.css, js/app.js, img/mascots/*.webp
├── requirements.txt
├── vercel.json
└── .env.example
```

## Ejecutar en local (PyCharm)

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate   ·   macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env            # opcional: sin DATABASE_URL se usa SQLite local
uvicorn main:app --reload
```

- Sitio: http://127.0.0.1:8000

Luego fija las versiones exactas con `pip freeze > requirements.txt`.

## Variables de entorno

| Variable | Uso |
|---|---|
| `DATABASE_URL` | Cadena de conexión de Neon (`postgresql://…?sslmode=require`). Vacía = SQLite local. |
| `SUPABASE_URL`, `SUPABASE_KEY`, `SUPABASE_BUCKET` | Opcional: solo para el endpoint de fotos de la API. |
| `MAX_UPLOAD_MB` | Tamaño máximo de imagen (4 por defecto, por el límite de Vercel). |

## API (CRUD)

| Método | Ruta | Descripción |
|---|---|---|
| POST | `/api/dietary-notes/` | Crear nota (201) |
| GET | `/api/dietary-notes/` | Listar notas (404 si está vacía) |
| GET/PATCH/DELETE | `/api/dietary-notes/{id}` | Ver, actualizar o eliminar |
| POST | `/api/dietary-notes/{id}/image` | Adjuntar foto (Supabase) |
| POST | `/api/question-bank/` | Crear pregunta colaborativa (201) |
| GET | `/api/question-bank/?quiz_set=…` | Listar preguntas (404 si está vacía) |
| GET/PATCH/DELETE | `/api/question-bank/{id}` | Ver, actualizar o eliminar (solo quien la creó) |
| POST | `/api/question-bank/evaluate` | Evaluar respuestas (`?reveal=false` para el pretest) |
| GET/POST | `/api/clinical-cases/` | Listar o crear casos con etapas |
| GET/DELETE | `/api/clinical-cases/{id}` | Ver o eliminar un caso |
| POST | `/api/clinical-cases/{id}/evaluate` | Retroalimentación del caso |

Cada navegador recibe una cookie anónima (`nefro_owner`): las notas del paciente solo son visibles para quien las creó, y en el banco cada persona solo puede editar sus propias preguntas.

## Supabase Storage (opcional)

1. Crea un bucket público llamado `nefroaprende`.
2. Usa la key `service_role` en `SUPABASE_KEY` (solo en el servidor), o crea una política de INSERT para la carpeta `etiquetas/`.
3. Formatos permitidos: JPG, PNG y WEBP.

## Despliegue en Vercel

1. Conecta el repositorio de GitHub en Vercel.
2. Configura `DATABASE_URL` (Neon) y, si aplica, las variables de Supabase.
3. Haz push y revisa los logs de compilación; prueba `/`, `/?lang=en` y las operaciones CRUD en la URL pública.
