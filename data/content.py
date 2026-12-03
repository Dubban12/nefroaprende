DISCLAIMER = "NefroAprende es un espacio educativo y de organización: no hace diagnósticos ni reemplaza el criterio de tu equipo de salud."

WHAT_IS = {
    "lead": "La nefritis intersticial (o tubulointersticial) es una inflamación del tejido que rodea a los túbulos del riñón: el intersticio.",
    "paragraphs": [
        "Los túbulos son pequeños conductos que reabsorben agua, sales y otras sustancias para formar la orina. Cuando el intersticio se inflama, los túbulos dejan de trabajar bien y el riñón filtra peor la sangre.",
        "Puede ser aguda (aparece en días o semanas y muchas veces mejora si se retira la causa a tiempo) o crónica (la inflamación persiste, deja cicatrices y la pérdida de función puede ser permanente).",
        "Sus síntomas suelen ser inespecíficos y se confunden con los de otras enfermedades, por eso el diagnóstico puede ser difícil y requiere valoración médica.",
    ],
    "facts": [
        {"icon": "fa-pills", "value": "60-70 %", "label": "de los casos agudos se asocian a medicamentos*"},
        {"icon": "fa-shield-virus", "value": "10-15 %", "label": "se relacionan con enfermedades autoinmunes*"},
        {"icon": "fa-virus", "value": "5-10 %", "label": "se asocian a infecciones*"},
    ],
    "facts_note": "*Porcentajes de etiología tomados del material del equipo; pendiente de referencia bibliográfica.",
}

CAUSES = [
    {
        "icon": "fa-pills",
        "title": "Medicamentos",
        "text": "La causa más frecuente. Antibióticos (como los beta-lactámicos y las sulfonamidas), antiinflamatorios (AINEs como ibuprofeno, naproxeno o diclofenaco) y medicamentos para el ácido del estómago (IBP).",
    },
    {
        "icon": "fa-virus",
        "title": "Infecciones",
        "text": "Algunas infecciones pueden desencadenar la inflamación del intersticio renal.",
    },
    {
        "icon": "fa-shield-virus",
        "title": "Enfermedades autoinmunes",
        "text": "Síndrome de Sjögren, sarcoidosis, enfermedad relacionada con IgG4 o síndrome TINU (nefritis con inflamación del ojo), entre otras.",
    },
    {
        "icon": "fa-clock-rotate-left",
        "title": "Exposición prolongada",
        "text": "El uso sostenido de un fármaco dañino o el diagnóstico tardío favorecen que el daño se vuelva crónico.",
    },
]

SYMPTOMS = {
    "common": [
        "Cansancio o malestar general",
        "Náuseas o vómito",
        "Cambios en la cantidad de orina (menos o mucho más de lo normal)",
        "Mucha sed o boca seca",
        "Hinchazón en piernas o cara",
    ],
    "classic": [
        "Fiebre",
        "Ronchas o exantema en la piel",
        "Eosinofilia (un tipo de glóbulo blanco elevado en sangre)",
    ],
    "classic_note": "La tríada fiebre + exantema + eosinofilia aparece en menos del 10 % de los casos: su ausencia no descarta la enfermedad.",
}

TREATMENT = [
    {
        "icon": "fa-ban",
        "title": "Retirar la causa",
        "text": "Suspender el medicamento sospechoso (siempre bajo indicación médica) es la medida más importante.",
    },
    {
        "icon": "fa-shield-halved",
        "title": "Proteger el riñón",
        "text": "Evitar otros medicamentos que dañan el riñón y ajustar las dosis a la función renal.",
    },
    {
        "icon": "fa-scale-balanced",
        "title": "Corregir el equilibrio",
        "text": "Vigilar y corregir líquidos, potasio y acidez de la sangre.",
    },
    {
        "icon": "fa-capsules",
        "title": "Corticoides",
        "text": "En algunos casos, si no hay mejoría al retirar la causa, el médico puede indicarlos.",
    },
    {
        "icon": "fa-heart-pulse",
        "title": "Tratar complicaciones",
        "text": "Presión alta, anemia o alteraciones de minerales requieren su propio manejo y seguimiento.",
    },
    {
        "icon": "fa-droplet",
        "title": "Diálisis si es grave",
        "text": "Se reserva para complicaciones graves: potasio muy alto, acidosis, exceso de líquidos o uremia.",
    },
]

KIDNEY_COMPARISON = [
    {
        "key": "sano",
        "title": "Riñón sano",
        "tone": "is-success",
        "text": "Filtra la sangre y controla líquidos, sales y presión. Tamaño y color normales, túbulos abiertos y análisis normales.",
    },
    {
        "key": "agudo",
        "title": "Enfermedad aguda",
        "tone": "is-warning",
        "text": "Inflamado, más grande y enrojecido. Filtra menos (creatinina elevada). Puede haber poca o mucha orina, potasio alto y acidosis. Suele mejorar si se quita la causa a tiempo.",
    },
    {
        "key": "cronico",
        "title": "Enfermedad crónica",
        "tone": "is-danger",
        "text": "Más pequeño, pálido y con cicatrices. Pérdida permanente de filtrado. Riesgo de hipertensión, anemia y daño en huesos; puede avanzar a diálisis o trasplante.",
    },
]

KIDNEY_PARTS = {
    "corteza": {
        "title": "Corteza renal",
        "simple": "Es la capa externa. Aquí están los glomérulos, los filtros que limpian la sangre.",
        "detail": "En la nefritis intersticial el glomérulo suele estar respetado al inicio; el daño principal está en el intersticio y los túbulos.",
    },
    "medula": {
        "title": "Médula y pirámides",
        "simple": "Zona interna con forma de pirámides donde los túbulos concentran la orina.",
        "detail": "El daño tubular altera la concentración urinaria: puede haber poliuria, pérdida de sales y deshidratación.",
    },
    "intersticio": {
        "title": "Intersticio y túbulos (aquí ocurre la enfermedad)",
        "simple": "Es el tejido que rodea a los túbulos. En la nefritis intersticial se inflama y los túbulos dejan de funcionar bien.",
        "detail": "Infiltrado de linfocitos T, macrófagos y eosinófilos, con edema y tubulitis. Si persiste: fibrosis intersticial y atrofia tubular.",
    },
    "pelvis": {
        "title": "Pelvis renal",
        "simple": "Recoge la orina que se forma en el riñón y la lleva hacia el uréter.",
        "detail": "El ultrasonido ayuda a descartar obstrucción, una causa distinta de lesión renal.",
    },
    "ureter": {
        "title": "Uréter",
        "simple": "Tubo que lleva la orina del riñón a la vejiga.",
        "detail": "En la NTIA el examen de orina muestra piuria estéril, cilindros leucocitarios y proteinuria leve.",
    },
    "vasos": {
        "title": "Arteria y vena renal",
        "simple": "Llevan la sangre al riñón para filtrarla y la regresan limpia al cuerpo.",
        "detail": "Un riñón dañado regula peor la presión arterial: la hipertensión es una complicación crónica frecuente.",
    },
}

ACUTE_COMPLICATIONS = [
    {
        "id": "lra",
        "icon": "fa-filter",
        "title": "Los riñones filtran menos",
        "technical": "Lesión renal aguda",
        "what": "La inflamación hincha el riñón y filtra peor la sangre.",
        "notice": "Cansancio, náuseas, vómito, orinar menos de lo normal.",
        "todo": "Acude pronto a urgencias o con tu médico. Con tratamiento a tiempo suele mejorar.",
    },
    {
        "id": "acidosis",
        "icon": "fa-flask",
        "title": "Sangre más ácida",
        "technical": "Acidosis metabólica",
        "what": "El riñón dañado no logra sacar bien los ácidos del cuerpo.",
        "notice": "Respiración rápida, cansancio, malestar general.",
        "todo": "Se detecta con análisis de sangre; tu médico lo corrige.",
    },
    {
        "id": "potasio",
        "icon": "fa-heart-pulse",
        "title": "Potasio alto en sangre",
        "technical": "Hiperpotasemia",
        "what": "El potasio se acumula cuando el riñón no lo elimina. Puede afectar el ritmo del corazón.",
        "notice": "Debilidad muscular, palpitaciones, hormigueo.",
        "todo": "Es una urgencia si hay palpitaciones. No tomes suplementos de potasio por tu cuenta.",
    },
    {
        "id": "poliuria",
        "icon": "fa-glass-water",
        "title": "Orinar mucho y deshidratarse",
        "technical": "Poliuria y pérdida de sales",
        "what": "Los túbulos no retienen agua ni sodio y pierdes líquido.",
        "notice": "Mucha sed, orinar con frecuencia, boca seca, mareo.",
        "todo": "Toma líquidos según te indique tu médico y avisa si orinas demasiado.",
    },
]

CHRONIC_COMPLICATIONS = [
    {
        "id": "tfg",
        "icon": "fa-chart-line",
        "title": "Función renal que no se recupera",
        "technical": "Disminución persistente de la TFG",
        "what": "Si la inflamación dura, el riñón se llena de cicatrices (fibrosis) y filtra menos para siempre.",
        "notice": "Al inicio casi no hay síntomas; se ve en análisis.",
        "todo": "Control periódico de creatinina y filtrado glomerular.",
    },
    {
        "id": "hta",
        "icon": "fa-gauge-high",
        "title": "Presión arterial alta",
        "technical": "Hipertensión",
        "what": "Un riñón dañado deja de regular bien la presión.",
        "notice": "Puede no dar síntomas, o dolor de cabeza e hinchazón.",
        "todo": "Mide tu presión seguido y toma tu tratamiento sin saltarlo.",
    },
    {
        "id": "anemia",
        "icon": "fa-droplet",
        "title": "Anemia",
        "technical": "Pocos glóbulos rojos",
        "what": "El riñón enfermo produce menos de la hormona que fabrica sangre.",
        "notice": "Palidez, cansancio, falta de aire, frío.",
        "todo": "Tu médico puede indicar hierro u otros medicamentos.",
    },
    {
        "id": "huesos",
        "icon": "fa-bone",
        "title": "Huesos y minerales",
        "technical": "Trastorno mineral y óseo",
        "what": "El riñón no equilibra bien calcio y fósforo, y los huesos se debilitan.",
        "notice": "Dolor de huesos o articulaciones, comezón.",
        "todo": "Sigue la dieta indicada y tus análisis de control.",
    },
    {
        "id": "ert",
        "icon": "fa-house-medical",
        "title": "Insuficiencia renal terminal",
        "technical": "Necesidad de diálisis o trasplante",
        "what": "En casos graves el riñón deja de funcionar casi por completo.",
        "notice": "Hinchazón, náuseas, mucho cansancio, casi no orinar.",
        "todo": "Prevenirla es clave: detecta pronto y evita lo que daña tu riñón.",
    },
]

CHECKLIST = [
    {
        "title": "Síntomas",
        "icon": "fa-face-frown-open",
        "items": [
            ("Cansancio o malestar general", "aguda"),
            ("Náuseas o vómito", "aguda"),
            ("Mucha sed o boca seca", "aguda"),
            ("Falta de aire o palidez", "cronica"),
            ("Dolor de huesos o comezón persistente", "cronica"),
        ],
    },
    {
        "title": "Signos (los puedes notar o medir)",
        "icon": "fa-stethoscope",
        "items": [
            ("Orino menos de lo normal", "aguda"),
            ("Orino mucho más de lo normal", "aguda"),
            ("Hinchazón en piernas o cara", "cronica"),
            ("Presión arterial alta", "cronica"),
            ("Fiebre o ronchas en la piel", "aguda"),
        ],
    },
    {
        "title": "Factores de riesgo",
        "icon": "fa-triangle-exclamation",
        "items": [
            ("Uso frecuente de antiinflamatorios (AINEs)", "aguda"),
            ("Tomé antibióticos recientemente", "aguda"),
            ("Uso medicamentos para el ácido del estómago", "aguda"),
            ("Tengo enfermedad autoinmune", "cronica"),
            ("Ya tengo enfermedad renal, diabetes o hipertensión", "cronica"),
            ("Retraso en atención médica o uso prolongado del fármaco", "cronica"),
        ],
    },
]

PREVENTION = [
    {
        "icon": "fa-prescription-bottle-medical",
        "title": "Evita la automedicación",
        "text": "Ibuprofeno, naproxeno o diclofenaco parecen inofensivos, pero su uso prolongado puede dañar el riñón.",
    },
    {
        "icon": "fa-comments",
        "title": "Cuéntale todo a tu médico",
        "text": "Lleva una lista de tus medicamentos y suplementos, y avisa si has tenido reacciones antes.",
    },
    {
        "icon": "fa-vial",
        "title": "Chequeos si tomas fármacos de riesgo",
        "text": "Análisis de creatinina y filtrado ayudan a detectar el daño a tiempo.",
    },
    {
        "icon": "fa-bell",
        "title": "No ignores las señales",
        "text": "Cansancio, náuseas, cambios en la orina, hinchazón o fiebre: consulta pronto.",
    },
    {
        "icon": "fa-glass-water",
        "title": "Hidrátate bien",
        "text": "Mantén una buena hidratación, salvo que tu médico te indique lo contrario.",
    },
    {
        "icon": "fa-heart-circle-check",
        "title": "Controla tus otras enfermedades",
        "text": "La presión alta y la diabetes aceleran el daño renal.",
    },
]

DIAGNOSIS_STEPS = [
    {"title": "Platicamos contigo", "text": "Preguntas sobre síntomas y todos los medicamentos que has tomado."},
    {"title": "Análisis de sangre y orina", "text": "Miden creatinina, células en orina y proteínas."},
    {"title": "Estudios de imagen", "text": "Un ultrasonido ayuda a descartar otras causas."},
    {
        "title": "Biopsia si hay dudas",
        "text": "Una muestra pequeña del riñón confirma el diagnóstico cuando no está claro.",
    },
]

FAQ = [
    (
        "¿La nefritis intersticial se cura?",
        "Muchas veces sí, o mejora mucho si se detecta pronto y se retira la causa, como un medicamento.",
    ),
    (
        "¿Puedo dejar mis medicamentos por mi cuenta?",
        "No. Consulta primero a tu médico; él decidirá qué suspender o cambiar.",
    ),
    (
        "¿Podré volver a tomar el medicamento que lo causó?",
        "Lo habitual es evitarlo. Tu médico lo registrará en tu expediente.",
    ),
    ("¿Voy a necesitar diálisis?", "Solo en casos graves o muy tardíos. Detectarla temprano reduce mucho ese riesgo."),
    ("¿Cuándo debo ir a urgencias?", "Si casi no orinas, tienes palpitaciones, debilidad intensa o mucha hinchazón."),
    (
        "¿Por qué NefroAprende no me da una dieta?",
        "Porque la alimentación en enfermedad renal se individualiza según tus exámenes y tu evolución. Usa la bitácora para llevar tus dudas a tu nefrólogo o nutricionista.",
    ),
]

URGENT_SIGNS = ["Casi no orinas", "Palpitaciones", "Debilidad intensa", "Mucha hinchazón"]

DECISION_TREE = {
    "start": {
        "question": "¿Qué situación tienes hoy?",
        "options": [
            {"label": "Tengo una duda sobre un alimento, bebida o etiqueta", "icon": "fa-apple-whole", "next": "food"},
            {"label": "Me duele algo y quiero tomar un analgésico", "icon": "fa-pills", "next": "pain"},
            {"label": "Me recetaron un medicamento o suplemento nuevo", "icon": "fa-prescription", "next": "new_med"},
            {"label": "Noto síntomas o cambios en mi cuerpo", "icon": "fa-stethoscope", "next": "symptoms"},
            {"label": "Tengo cita de control pronto", "icon": "fa-calendar-check", "next": "appointment"},
        ],
    },
    "food": {
        "result": {
            "tone": "info",
            "title": "Anótalo para tu consulta",
            "text": "En la enfermedad renal la alimentación se individualiza según tus exámenes (por ejemplo, potasio, fósforo o sodio) y tu evolución. Por eso aquí no damos dietas: registra el alimento y tu pregunta en la bitácora para resolverla con tu nefrólogo o nutricionista.",
            "cta": {"label": "Crear nota en mi bitácora", "href": "/paciente/notas/nueva"},
        }
    },
    "pain": {
        "question": "¿Es un antiinflamatorio como ibuprofeno, naproxeno o diclofenaco?",
        "options": [
            {"label": "Sí", "icon": "fa-check", "next": "pain_nsaid"},
            {"label": "No / no estoy seguro", "icon": "fa-circle-question", "next": "pain_other"},
        ],
    },
    "pain_nsaid": {
        "result": {
            "tone": "warning",
            "title": "Mejor no por tu cuenta",
            "text": "Los antiinflamatorios (AINEs) pueden dañar el riñón, sobre todo si se usan seguido. Pregunta a tu médico qué opción es segura para ti y no te automediques.",
            "cta": {"label": "Anotar esta duda", "href": "/paciente/notas/nueva"},
        }
    },
    "pain_other": {
        "result": {
            "tone": "info",
            "title": "Consulta antes de tomarlo",
            "text": "Revisa el nombre del medicamento con tu farmacéutico o médico y menciona que tienes nefritis intersticial. Lleva siempre tu lista de medicamentos.",
            "cta": None,
        }
    },
    "new_med": {
        "result": {
            "tone": "info",
            "title": "Avisa sobre tu diagnóstico",
            "text": "Dile a quien te receta que tuviste nefritis intersticial y qué medicamento la causó (si se sabe). No suspendas ni cambies tratamientos por tu cuenta.",
            "cta": None,
        }
    },
    "symptoms": {
        "question": "¿Tienes alguno de estos: casi no orinas, palpitaciones, debilidad intensa o mucha hinchazón?",
        "options": [
            {"label": "Sí, tengo alguno", "icon": "fa-triangle-exclamation", "next": "urgent"},
            {"label": "No", "icon": "fa-xmark", "next": "symptoms_mild"},
        ],
    },
    "urgent": {
        "result": {
            "tone": "danger",
            "title": "Acude a urgencias",
            "text": "Estas señales pueden indicar una complicación que necesita atención inmediata. Busca atención médica ahora.",
            "cta": None,
        }
    },
    "symptoms_mild": {
        "question": "¿Notas cansancio, náuseas, cambios en la orina, sed intensa o fiebre?",
        "options": [
            {"label": "Sí", "icon": "fa-check", "next": "consult_soon"},
            {"label": "No", "icon": "fa-xmark", "next": "keep_controls"},
        ],
    },
    "consult_soon": {
        "result": {
            "tone": "warning",
            "title": "Consulta pronto",
            "text": "No ignores las señales: coméntalas con tu médico en los próximos días. Puedes usar el checklist para organizar lo que sientes.",
            "cta": {"label": "Ir al checklist", "href": "#checklist"},
        }
    },
    "keep_controls": {
        "result": {
            "tone": "success",
            "title": "Sigue con tus controles",
            "text": "Mantén tus análisis de control, tu hidratación según indicación médica y evita la automedicación.",
            "cta": None,
        }
    },
    "appointment": {
        "result": {
            "tone": "success",
            "title": "Prepara tu cita",
            "text": "Revisa tus notas pendientes, imprime o guarda el resumen en PDF y lleva tus exámenes y tu lista de medicamentos.",
            "cta": {"label": "Ver resumen para mi cita", "href": "/paciente/notas/imprimir"},
        }
    },
}

HIGH_YIELD_ACUTE = [
    {
        "title": "Etiología",
        "text": "Fármacos 60-70 % (beta-lactámicos, sulfonamidas, antiinflamatorios no esteroideos o AINEs, inhibidores de la bomba de protones o IBP); infecciones 5-10 %; enfermedades autoinmunes 10-15 % (síndrome de Sjögren, sarcoidosis, enfermedad relacionada con IgG4 y síndrome de nefritis tubulointersticial con uveítis o TINU).",
    },
    {
        "title": "Fisiopatología",
        "text": "Hipersensibilidad tipo IV por linfocitos T: fármaco/hapteno, citocinas, infiltrado con macrófagos y eosinófilos, edema y tubulitis.",
    },
    {
        "title": "Clínica",
        "text": "Inespecífica: malestar, náuseas, vómito, poca orina (oliguria). La tríada fiebre + sarpullido (exantema) + eosinófilos altos (eosinofilia) aparece en menos del 10 %.",
    },
    {
        "title": "Complicaciones",
        "text": "Lesión renal aguda o LRA (creatinina y urea elevadas, con o sin poca orina); acidosis metabólica (puede aparecer antes de que baje la tasa de filtración glomerular o TFG); potasio alto (hiperpotasemia) con riesgo de arritmia; pérdida de fosfato; mucha orina (poliuria) con deshidratación.",
    },
    {
        "title": "Diagnóstico",
        "text": "Creatinina elevada, piuria estéril, cilindros leucocitarios, proteinuria leve, eosinofilia inconstante. Biopsia = estándar de oro.",
    },
    {
        "title": "Manejo",
        "text": "Suspender el fármaco, evitar sustancias tóxicas para el riñón, ajustar dosis según la tasa de filtración glomerular (TFG), corregir electrolitos, corticoides si no mejora; hemodiálisis si hay potasio alto, acidosis, sobrecarga de líquidos o uremia.",
    },
]

HIGH_YIELD_CHRONIC = [
    {
        "title": "Mecanismo",
        "text": "Inflamación persistente, activación de fibroblastos, depósito de matriz extracelular, fibrosis intersticial y atrofia tubular.",
    },
    {
        "title": "Complicaciones",
        "text": "Tasa de filtración glomerular (TFG) baja persistente, creatinina elevada sostenida, alteración en la concentración de la orina y del equilibrio ácido-base, hipertensión arterial (HTA), anemia, trastorno mineral y óseo.",
    },
    {"title": "Desenlace", "text": "Enfermedad renal crónica (ERC) y, en casos graves, enfermedad renal terminal (ERT) con diálisis o trasplante."},
    {
        "title": "Mal pronóstico",
        "text": "Diagnóstico tardío, exposición prolongada al agente, enfermedad renal crónica (ERC) previa, fibrosis significativa.",
    },
    {
        "title": "Prevención secundaria",
        "text": "Retirar el agente causal; inhibidores de la enzima convertidora de angiotensina (IECA) o antagonistas del receptor de angiotensina II (ARA II) si hay hipertensión; estatinas si hay colesterol alto o alto riesgo cardiovascular; control de la diabetes; hierro o agentes estimulantes de la eritropoyesis (AEE) para la anemia.",
    },
    {"title": "Seguimiento", "text": "Creatinina, tasa de filtración glomerular (TFG), cantidad de orina y electrolitos; ajustar los fármacos que se eliminan por el riñón."},
]

REFERENCES = [
    "Barreto, E. F., & Rule, A. D. (2020).",
    "Finnigan, N. A., et al. (2023).",
    "Kodner, C. M., & Kudrimoti, A. (2003).",
    "Loscalzo, J., et al. (2022).",
    "Raghavan, R., & Eknoyan, G. (2014).",
]
