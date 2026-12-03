Plataforma educativa sobre nefritis intersticial (proyecto COIL), hecha con FastAPI + SQLModel + Jinja2 + Bulma.

Modulo Paciente (Dr. Renito): para personas ya diagnosticadas. Bitacora CRUD de dudas alimentarias para la consulta, complicaciones (pop-ups), checklist, prevencion, diagnostico paso a paso, preguntas frecuentes y resumen imprimible en PDF.

Modulo Practicante (Prof. Renito): casos clinicos por etapas evaluados en el servidor, pretest y postest (agudo y cronico), informacion de alto rendimiento y banco colaborativo de preguntas (CRUD).

Nefritis intersticial (Kidney Renito): que es, causas, sintomas, diagnostico, tratamiento, complicaciones y rinon interactivo (sano / agudo / cronico).

NefroAprende es educativo: no hace diagnosticos ni prescribe dietas.

Idiomas
La interfaz esta en espanol por defecto y se puede cambiar a ingles con el selector ES | EN del menu (o con ?lang=en). La eleccion se guarda en la cookie nefro_lang. Las traducciones estan centralizadas en data/i18n.py, data/translations_en.py y data/translations_en_content.py.

1. Conecta el repositorio de GitHub en Vercel.
2. Configura `DATABASE_URL` (Neon) y, si aplica, las variables de Supabase.
3. Haz push y revisa los logs de compilación; prueba `/`, `/?lang=en` y las operaciones CRUD en la URL pública.

EJECUTAR EN LOCAL PYCHARM:
python -m venv .venv
# Windows: .venv\Scripts\activate   ·   macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env            # opcional: sin DATABASE_URL se usa SQLite local
uvicorn main:app --reload


Cada navegador recibe una cookie anonima (nefro_owner): las notas del paciente solo son visibles para quien las creo, y en el banco cada persona solo puede editar sus propias preguntas.
