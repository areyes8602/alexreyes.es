#!/usr/bin/env python3
"""Build active subject hubs in 3 languages from a single source.

Generates 12 hub files (4 subjects × 3 languages):
  - 2eso, ccss-1btl, ib-ai/2024-2026, ib-ai/2025-2027

Each subject has its UNITS / CHAPTERS array in the language of instruction.
UI chrome (nav, headings, button labels, descriptions) is translated.

Re-run after editing data/labels to keep all 3 langs in sync.
"""
import unicodedata
import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
LANGS = ["es", "ca", "en"]


# ─── i18n shared chrome ──────────────────────────────────────────
LABELS = {
    "es": {
        "html_lang": "es",
        "home": "Inicio", "docencia": "Docencia",
        "doctorado_nav": "Doctorado", "notas_nav": "Divulgación", "cv_nav": "CV", "contacto_nav": "Contacto",
        "info_cta_h": "Información de la asignatura",
        "privat_h": "Área privada",
        "lang_no_es": "Esta materia se imparte en catalán: no tiene versión en castellano.",
        "llicencies": "Licencias",
        "info_cta_p": "Horario, criterios de evaluación, temario, calendario y material necesario.",
        "year_picker_label": "Curso",
        "promo_label": "Promoción",
        "year_picker_current": "actual",
        "year_picker_empty": "No hay cursos archivados todavía.",
        "year_picker_archived": "archivado",
        "units_empty_year": "El temario de este curso todavía no está publicado. Ir\u00e1 apareciendo a lo largo del a\u00f1o.",
        "archived_year_notice": "Est\u00e1s viendo un curso ya cerrado. Su contenido no se actualiza.",
        "units_h2_regular": "Unidades didácticas",
        "arx_g_units": "Unidades",
        "arx_g_eval": "Evaluación",
        "arx_back": "‹ Todas las unidades",
        "arx_apunts_h": "Apuntes de la unidad",
        "arx_material_h": "Material",
        "arx_now": "ahora",
        "arx_globals_sub": "Globales, simulacros y finales",
        "arx_no_apunts": "Todavía no hay apuntes publicados de esta unidad.",
        "arx_n_apunts": "apuntes",
        "arx_fixos": "Teoría de la unidad",
        "arx_classes": "Apuntes de clase",
        "ib_blocks_h2": "Buscar por syllabus IB",
        "units_help_regular": "Cada unidad contiene los apuntes de clase, las fichas de ejercicios con sus soluciones, y los exámenes realizados.",
        "ib_blocks_help": "Índice del syllabus oficial: 5 bloques (T1-T5) con sus subtemas NM (común SL/HL) y TANS (solo HL). Útil para revisar de cara al examen — cada subtema lista las unidades didácticas y ejercicios que lo cubren.",
        "ib_units_h2": "Unidades didácticas",
        "ib_units_help": "Las unidades en el orden en que se imparten en clase. Cada unidad agrupa apuntes, ejercicios y materiales de varios subtemas del syllabus IB.",
        "exams_h2": "Exámenes",
        "exams_help": "Listado cronológico de los exámenes oficiales realizados. Cada examen está etiquetado con los subtemas NM/TANS que cubre.",
        "subtema_empty": "Aún no hay material publicado para este subtema",
        "subtema_with_content": "Material disponible",
        "unidad_empty": "Sin contenido publicado todavía",
        "unidad_covers": "Cubre",
        "globals_h2": "Exámenes globales",
        "globals_help": "Globales de evaluación, simulacros, recuperaciones y exámenes finales — pruebas que cubren varias unidades.",
        "globals_loading": "cargando…",
        "globals_empty": "No hay exámenes globales publicados todavía.",
        "globals_load_error": "No se ha podido cargar el listado de exámenes.",
        "exams_unit_title": "Exámenes de esta unidad",
        "exam_questions": "preguntas", "exam_question": "pregunta",
        "exam_points": "puntos",
        "exam_btn_pdf": "PDF", "exam_btn_html": "Ver enunciados y correcciones",
        "no_exams_unit": "No hay exámenes publicados de esta unidad todavía.",
        "trimestre_tag": "evaluación",
        "summary_exams_label": "Exámenes",
        "summary_fitxes_label": "Listado",
        "summary_apunts_label": "Apuntes",
        "summary_yes": "Sí",
        "summary_no": "No",
        "footer_brand": "Matemáticas, docencia y doctorado",
        "promo_tab_hl": "HL — Higher Level",
        "promo_tab_sl": "SL — Standard Level",
        "promo_sl_intro": "El SL comparte la mayoría de capítulos con el HL, con menor profundidad en algunos temas y sin los capítulos exclusivos de HL.",
        "ib_chapter_hlonly": "Este capítulo es exclusivo del nivel HL.",
        "meta_concepto": "apartado",
        "meta_conceptos": "apartados",
        "meta_ejercicio": "ejercicio",
        "meta_ejercicios": "ejercicios",
        "section_card_apunts": "Apuntes de clase",
        "section_card_teoria": "Teoría de la unidad",
        "desc_teoria": "lo esencial, igual cada curso",
        "desc_apunts": "las clases de este curso, a limpio",
        "desc_manuscrits": "las mismas clases, tal como las escribo",
        "desc_fitxes": "los ejercicios de la unidad, para practicar",
        "desc_examens": "los de este curso y los de años anteriores",
        "desc_formulari": "las fórmulas de la unidad",
        "section_card_fitxes": "Lista de ejercicios",
        "section_card_solucions": "Soluciones",
        "section_card_formulari": "Formulario",
        "section_card_manuscrits": "Manuscritos de clase",
        "section_card_examens": "Exámenes",
        "cerca_g": "Buscar",
        "cerca_apunts": "En los apuntes",
        "cerca_apunts_s": "Banco de apuntes, solo de esta asignatura",
        "cerca_ex": "En los ejercicios y exámenes",
        "cerca_ex_s": "Banco de ejercicios, solo de esta asignatura",
        "arx_exams_sub": "Todos: de unidad, globales y de cursos anteriores",
        "exams_this_year": "Este curso",
        "exams_prev": "De cursos anteriores",
        "exams_prev_course": "Curso",
        "exams_all_help": "Todos los exámenes: primero los de este curso (de unidad y globales) y después los de cursos anteriores.",
        "exams_all_help_ib": "Todos los exámenes: primero los de esta promoción y después los de promociones anteriores.",
        "exams_prev_promo": "Promoción",
        "section_card_extra": "Recursos extra",
        "section_card_examen": "Examen y corrección",
        "unit_meta_book": "Libro",
        "unit_meta_dates": "Fechas",
        "unit_meta_trim": "evaluación",
        "examens_count_one": "examen", "examens_count_many": "exámenes",
    },
    "ca": {
        "html_lang": "ca",
        "home": "Inici", "docencia": "Docència",
        "doctorado_nav": "Doctorat", "notas_nav": "Divulgació", "cv_nav": "CV", "contacto_nav": "Contacte",
        "info_cta_h": "Informació de l'assignatura",
        "privat_h": "Àrea privada",
        "lang_no_es": "Aquesta matèria es fa en català: no té versió en castellà.",
        "llicencies": "Llicències",
        "info_cta_p": "Horari, criteris d'avaluació, temari, calendari i material necessari.",
        "year_picker_label": "Curs",
        "promo_label": "Promoció",
        "year_picker_current": "actual",
        "year_picker_empty": "Encara no hi ha cursos arxivats.",
        "year_picker_archived": "arxivat",
        "units_empty_year": "El temari d'aquest curs encara no est\u00e0 publicat. Anir\u00e0 apareixent al llarg de l'any.",
        "archived_year_notice": "Est\u00e0s veient un curs ja tancat. El seu contingut no s'actualitza.",
        "units_h2_regular": "Unitats didàctiques",
        "arx_g_units": "Unitats",
        "arx_g_eval": "Avaluació",
        "arx_back": "‹ Totes les unitats",
        "arx_apunts_h": "Apunts de la unitat",
        "arx_material_h": "Material",
        "arx_now": "ara",
        "arx_globals_sub": "Globals, simulacres i finals",
        "arx_no_apunts": "Encara no hi ha apunts publicats d'aquesta unitat.",
        "arx_n_apunts": "apunts",
        "arx_fixos": "Teoria de la unitat",
        "arx_classes": "Apunts de classe",
        "ib_blocks_h2": "Cercar pel syllabus IB",
        "units_help_regular": "Cada unitat conté els apunts de classe, les fitxes d'exercicis amb les seves solucions, i els exàmens realitzats.",
        "ib_blocks_help": "Índex del syllabus oficial: 5 blocs (T1-T5) amb els seus subtemes NM (comú SL/HL) i TANS (només HL). Útil per repassar de cara a l'examen — cada subtema llista les unitats didàctiques i exercicis que el cobreixen.",
        "ib_units_h2": "Unitats didàctiques",
        "ib_units_help": "Les unitats en l'ordre en què s'imparteixen a classe. Cada unitat agrupa apunts, exercicis i materials de diversos subtemes del syllabus IB.",
        "exams_h2": "Exàmens",
        "exams_help": "Llistat cronològic dels exàmens oficials realitzats. Cada examen està etiquetat amb els subtemes NM/TANS que cobreix.",
        "subtema_empty": "Encara no hi ha material publicat per a aquest subtema",
        "subtema_with_content": "Material disponible",
        "unidad_empty": "Sense contingut publicat encara",
        "unidad_covers": "Cobreix",
        "globals_h2": "Exàmens globals",
        "globals_help": "Globals d'avaluació, simulacres, recuperacions i exàmens finals — proves que cobreixen diverses unitats.",
        "globals_loading": "carregant…",
        "globals_empty": "Encara no hi ha exàmens globals publicats.",
        "globals_load_error": "No s'ha pogut carregar el llistat d'exàmens.",
        "exams_unit_title": "Exàmens d'aquesta unitat",
        "exam_questions": "preguntes", "exam_question": "pregunta",
        "exam_points": "punts",
        "exam_btn_pdf": "PDF", "exam_btn_html": "Veure enunciats i correccions",
        "no_exams_unit": "No hi ha exàmens publicats d'aquesta unitat encara.",
        "trimestre_tag": "avaluació",
        "summary_exams_label": "Exàmens",
        "summary_fitxes_label": "Llistat",
        "summary_apunts_label": "Apunts",
        "summary_yes": "Sí",
        "summary_no": "No",
        "footer_brand": "Matemàtiques, docència i doctorat",
        "promo_tab_hl": "HL — Higher Level",
        "promo_tab_sl": "SL — Standard Level",
        "promo_sl_intro": "El SL comparteix la majoria de capítols amb l'HL, amb menor profunditat en alguns temes i sense els capítols exclusius d'HL.",
        "ib_chapter_hlonly": "Aquest capítol és exclusiu del nivell HL.",
        "meta_concepto": "apartat",
        "meta_conceptos": "apartats",
        "meta_ejercicio": "exercici",
        "meta_ejercicios": "exercicis",
        "section_card_apunts": "Apunts de classe",
        "section_card_teoria": "Teoria de la unitat",
        "desc_teoria": "l'essencial, igual cada curs",
        "desc_apunts": "les classes d'aquest curs, en net",
        "desc_manuscrits": "les mateixes classes, tal com les escric",
        "desc_fitxes": "els exercicis de la unitat, per practicar",
        "desc_examens": "els d'aquest curs i els d'anys anteriors",
        "desc_formulari": "les fórmules de la unitat",
        "section_card_fitxes": "Llista d'exercicis",
        "section_card_solucions": "Solucions",
        "section_card_formulari": "Formulari",
        "section_card_manuscrits": "Manuscrits de classe",
        "section_card_examens": "Exàmens",
        "cerca_g": "Cercar",
        "cerca_apunts": "Als apunts",
        "cerca_apunts_s": "Banc d'apunts, només d'aquesta assignatura",
        "cerca_ex": "Als exercicis i exàmens",
        "cerca_ex_s": "Banc d'exercicis, només d'aquesta assignatura",
        "arx_exams_sub": "Tots: d'unitat, globals i de cursos anteriors",
        "exams_this_year": "Aquest curs",
        "exams_prev": "De cursos anteriors",
        "exams_prev_course": "Curs",
        "exams_all_help": "Tots els exàmens: primer els d'aquest curs (d'unitat i globals) i després els de cursos anteriors.",
        "exams_all_help_ib": "Tots els exàmens: primer els d'aquesta promoció i després els de promocions anteriors.",
        "exams_prev_promo": "Promoció",
        "section_card_extra": "Recursos extra",
        "section_card_examen": "Examen i correcció",
        "unit_meta_book": "Llibre",
        "unit_meta_dates": "Dates",
        "unit_meta_trim": "avaluació",
        "examens_count_one": "examen", "examens_count_many": "exàmens",
    },
    "en": {
        "html_lang": "en",
        "home": "Home", "docencia": "Teaching",
        "doctorado_nav": "PhD", "notas_nav": "Outreach", "cv_nav": "CV", "contacto_nav": "Contact",
        "info_cta_h": "Subject information",
        "privat_h": "Private area",
        "lang_no_es": "This subject is taught in Catalan: there is no Spanish version.",
        "llicencies": "Licences",
        "info_cta_p": "Schedule, assessment criteria, syllabus, calendar and required material.",
        "year_picker_label": "Year",
        "promo_label": "Cohort",
        "year_picker_current": "current",
        "year_picker_empty": "No archived years yet.",
        "year_picker_archived": "archived",
        "units_empty_year": "This year's syllabus is not published yet. It will appear over the course of the year.",
        "archived_year_notice": "You are viewing a closed academic year. Its content is no longer updated.",
        "units_h2_regular": "Teaching units",
        "arx_g_units": "Units",
        "arx_g_eval": "Assessment",
        "arx_back": "‹ All units",
        "arx_apunts_h": "Notes for this unit",
        "arx_material_h": "Material",
        "arx_now": "now",
        "arx_globals_sub": "Comprehensive, mock and final exams",
        "arx_no_apunts": "No notes published for this unit yet.",
        "arx_n_apunts": "notes",
        "arx_fixos": "Unit theory",
        "arx_classes": "Class notes",
        "ib_blocks_h2": "Search by IB syllabus",
        "units_help_regular": "Each unit contains the class notes, exercise sheets with solutions, and the exams from that unit.",
        "ib_blocks_help": "Official syllabus index: 5 topics (T1-T5) with their NM subtopics (shared SL/HL) and TANS (HL only). Useful for exam revision — each subtopic lists the teaching units and exercises that cover it.",
        "ib_units_h2": "Teaching units",
        "ib_units_help": "Units in the order they are taught in class. Each unit groups notes, exercises and resources covering several IB syllabus subtopics.",
        "exams_h2": "Exams",
        "exams_help": "Chronological list of official exams. Each exam is tagged with the NM/TANS subtopics it covers.",
        "subtema_empty": "No content published yet for this subtopic",
        "subtema_with_content": "Content available",
        "unidad_empty": "No content published yet",
        "unidad_covers": "Covers",
        "globals_h2": "Comprehensive exams",
        "globals_help": "Term-final exams, mocks, retakes and final exams — assessments covering several units.",
        "globals_loading": "loading…",
        "globals_empty": "No comprehensive exams published yet.",
        "globals_load_error": "Could not load the exam list.",
        "exams_unit_title": "Exams from this unit",
        "exam_questions": "questions", "exam_question": "question",
        "exam_points": "points",
        "exam_btn_pdf": "PDF", "exam_btn_html": "View questions and solutions",
        "no_exams_unit": "No exams published for this unit yet.",
        "trimestre_tag": "term",
        "summary_exams_label": "Exams",
        "summary_fitxes_label": "Lists",
        "summary_apunts_label": "Notes",
        "summary_yes": "Yes",
        "summary_no": "No",
        "footer_brand": "Mathematics, teaching and research",
        "promo_tab_hl": "HL — Higher Level",
        "promo_tab_sl": "SL — Standard Level",
        "promo_sl_intro": "SL shares most chapters with HL, with less depth on some topics and without the HL-exclusive chapters.",
        "ib_chapter_hlonly": "This chapter is exclusive to the HL level.",
        "meta_concepto": "section",
        "meta_conceptos": "sections",
        "meta_ejercicio": "exercise",
        "meta_ejercicios": "exercises",
        "section_card_apunts": "Class notes",
        "section_card_teoria": "Unit theory",
        "desc_teoria": "the essentials, the same every year",
        "desc_apunts": "this year's classes, written up",
        "desc_manuscrits": "the same classes, as I wrote them",
        "desc_fitxes": "the unit's exercises, for practice",
        "desc_examens": "this year's and previous years'",
        "desc_formulari": "the unit's formulas",
        "section_card_fitxes": "Exercise list",
        "section_card_solucions": "Solutions",
        "section_card_formulari": "Formula sheet",
        "section_card_manuscrits": "Handwritten class notes",
        "section_card_examens": "Exams",
        "cerca_g": "Search",
        "cerca_apunts": "In the notes",
        "cerca_apunts_s": "Notes bank, this subject only",
        "cerca_ex": "In exercises and exams",
        "cerca_ex_s": "Exercise bank, this subject only",
        "arx_exams_sub": "All: unit, comprehensive and previous years",
        "exams_this_year": "This year",
        "exams_prev": "From previous years",
        "exams_prev_course": "Year",
        "exams_all_help": "Every exam: first this year's (unit and comprehensive), then those from previous years.",
        "exams_all_help_ib": "Every exam: first this cohort's, then those from previous cohorts.",
        "exams_prev_promo": "Cohort",
        "section_card_extra": "Extra resources",
        "section_card_examen": "Exam and solutions",
        "unit_meta_book": "Book",
        "unit_meta_dates": "Dates",
        "unit_meta_trim": "term",
        "examens_count_one": "exam", "examens_count_many": "exams",
    },
}

# Months for date formatting per language
MONTHS = {
    "es": ['ene','feb','mar','abr','may','jun','jul','ago','sep','oct','nov','dic'],
    "ca": ['gen','feb','març','abr','maig','juny','jul','ag','set','oct','nov','des'],
    "en": ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],
}


# ─── Subject configs ─────────────────────────────────────────────

# 2n ESO — language of instruction: Catalan
SUBJ_2ESO = {
    "code": "2eso",
    # El quadern de notes i els grups de nivell, darrere del gate de
    # functions/mates-2eso/. Aquí només hi va el botó: el contingut no és
    # públic ni ho ha de ser.
    "privat_url": "/mates-2eso/",
    "type": "regular",
    "lang_taught": "ca",
    "title": {"es": "Matemáticas 2º ESO", "ca": "Matemàtiques 2n ESO", "en": "Mathematics 2nd ESO"},
    "subtitle": {
        "es": "Grupos A y E",
        "ca": "Grups A i E",
        "en": "Groups A and E",
    },
    "section_label": "ESO",
    "tag_year": "2026–27",
    "info_grid": [
        {"label_key": "year_picker_label", "value": "2n ESO"},
        {"label": {"es": "Grupos", "ca": "Grups", "en": "Groups"}, "value": "A &middot; E"},
        {"label": {"es": "Idioma", "ca": "Idioma", "en": "Language"}, "value": {"es":"Català","ca":"Català","en":"Catalan"}, "small": True},
        {"label": {"es": "Unidades", "ca": "Unitats", "en": "Units"}, "value": "10"},
    ],
    "year_current": "2026–27",
    "materia_filter": "eso-2",
    # Units in language of instruction (Catalan), descriptions in language of instruction
    # Curs 2026–27: les mateixes deu unitats de l'any passat, però el
    # llenguatge algebraic i les equacions passen davant de les funcions.
    # Sense dates ni trimestre encara: amb la seqüència canviada, els de
    # l'any passat ja no valen.
    "units": [
                {"num":"01","slug":"fraccions","title":"Nombres fraccionaris","llibre":"U3",
                 "desc_l":{"ca":"Fraccions equivalents, ordenació, operacions amb fraccions, decimals i potències.",
                           "es":"Fracciones equivalentes, ordenación, operaciones con fracciones, decimales y potencias.",
                           "en":"Equivalent fractions, ordering, operations with fractions, decimals and powers."},
                 # Apunts d'aquest curs. Els de 2025–26 es queden al seu any arxivat,
                 # a /aula/eso-2/apuntes/u-fraccions/: cada curs té els seus.
                 "apunts":"/aula/eso-2/apuntes/2627-u-fraccions/",
                 "fitxes":"/aula/eso-2/ejercicios/2627-u-fraccions/",
                 "teoria":"/aula/eso-2/apuntes/fraccions/",
                 "teoria_titol":"Fraccions"},
                {"num":"02","slug":"decimals","title":"Nombres decimals","llibre":"U4",
                 "desc_l":{"ca":"Decimals exactes i periòdics, fracció generatriu, aproximacions.",
                           "es":"Decimales exactos y periódicos, fracción generatriz, aproximaciones.",
                           "en":"Exact and periodic decimals, generating fraction, approximations."},
                 "apunts":"/aula/eso-2/apuntes/2627-u-decimals/",
                 "fitxes":"/aula/eso-2/ejercicios/2627-u-decimals/",
                 "teoria":"/aula/eso-2/apuntes/decimals/",
                 "teoria_titol":"Nombres decimals"},
                {"num":"03","slug":"probabilitat","title":"Probabilitat","llibre":"U15",
                 "desc_l":{"ca":"Experiments aleatoris, regla de Laplace i probabilitat.",
                           "es":"Experimentos aleatorios, regla de Laplace y probabilidad.",
                           "en":"Random experiments, Laplace's rule and probability."},
                 "apunts":"/aula/eso-2/apuntes/2627-u-probabilitat/",
                 "fitxes":"/aula/eso-2/ejercicios/2627-u-probabilitat/",
                 "teoria":"/aula/eso-2/apuntes/probabilitat/",
                 "teoria_titol":"Probabilitat"},
                {"num":"04","slug":"proporcionalitat","title":"Proporcionalitat","llibre":"U5",
                 "desc_l":{"ca":"Magnituds proporcionals, regla de tres i percentatges.",
                           "es":"Magnitudes proporcionales, regla de tres y porcentajes.",
                           "en":"Proportional magnitudes, rule of three and percentages."},
                 "apunts":"/aula/eso-2/apuntes/2627-u-proporcionalitat/",
                 "manuscrits":"/aula/eso-2/manuscrits/2627-u-proporcionalitat/",
                 "fitxes":"/aula/eso-2/ejercicios/2627-u-proporcionalitat/",
                 "teoria":"/aula/eso-2/apuntes/proporcionalitat/",
                 "teoria_titol":"Proporcionalitat"},
                {"num":"05","slug":"algebra","title":"Llenguatge algebraic","llibre":"U6",
                 "desc_l":{"ca":"Expressions algebraiques, monomis i polinomis.",
                           "es":"Expresiones algebraicas, monomios y polinomios.",
                           "en":"Algebraic expressions, monomials and polynomials."},
                 "apunts":"/aula/eso-2/apuntes/2627-u-llenguatge-algebraic/",
                 "manuscrits":"/aula/eso-2/manuscrits/2627-u-llenguatge-algebraic/",
                 "fitxes":"/aula/eso-2/ejercicios/2627-u-llenguatge-algebraic/",
                 # La teoria de la unitat (els apunts fixos de l'Àlex).
                 "teoria":"/aula/eso-2/apuntes/llenguatge-algebraic/",
                 "teoria_titol":"Llenguatge algebraic"},
                {"num":"06","slug":"equacions","title":"Equacions i sistemes","llibre":"U7",
                 "desc_l":{"ca":"Equacions de 1r grau, sistemes 2×2 i resolució de problemes.",
                           "es":"Ecuaciones de 1er grado, sistemas 2×2 y resolución de problemas.",
                           "en":"1st degree equations, 2×2 systems and problem solving."},
                 "fitxes":"/aula/eso-2/ejercicios/2627-u-equacions/",
                 "teoria":"/aula/eso-2/apuntes/equacions-i-sistemes/",
                 "teoria_titol":"Equacions i sistemes"},
                {"num":"07","slug":"funcions","title":"Funcions","llibre":"U8–U9",
                 "desc_l":{"ca":"Coordenades, concepte de funció, taules i gràfiques, funció lineal, afí i constant, rectes i problemes.",
                           "es":"Coordenadas, concepto de función, tablas y gráficas, función lineal, afín y constante, rectas y problemas.",
                           "en":"Coordinates, the idea of a function, tables and graphs, linear, affine and constant functions, lines and problems."},
                 "fitxes":"/aula/eso-2/ejercicios/2627-u-funcions/",
                 "teoria":"/aula/eso-2/apuntes/funcions/",
                 "teoria_titol":"Funcions"},
                {"num":"08","slug":"pitagores","title":"Teorema de Pitàgores","llibre":"U10",
                 "desc_l":{"ca":"Triangles, catets i hipotenusa, el teorema i el recíproc, àrees, Pitàgores a les figures planes (diagonals, altures, apotemes) i problemes.",
                           "es":"Triángulos, catetos e hipotenusa, el teorema y el recíproco, áreas, Pitágoras en las figuras planas (diagonales, alturas, apotemas) y problemas.",
                           "en":"Triangles, legs and hypotenuse, the theorem and its converse, areas, Pythagoras in plane shapes (diagonals, heights, apothems) and problems."},
                 "fitxes":"/aula/eso-2/ejercicios/2627-u-pitagores/",
                 "teoria":"/aula/eso-2/apuntes/pitagores/",
                 "teoria_titol":"Teorema de Pitàgores"},
                {"num":"09","slug":"poliedres","title":"Poliedres","llibre":"U12",
                 "desc_l":{"ca":"Elements, classificació, fórmula d'Euler, poliedres regulars, prismes i piràmides (desenvolupament, àrea i volum) i problemes.",
                           "es":"Elementos, clasificación, fórmula de Euler, poliedros regulares, prismas y pirámides (desarrollo, área y volumen) y problemas.",
                           "en":"Parts, classification, Euler's formula, regular polyhedra, prisms and pyramids (nets, surface area and volume) and problems."},
                 "fitxes":"/aula/eso-2/ejercicios/2627-u-poliedres/",
                 "teoria":"/aula/eso-2/apuntes/poliedres/",
                 "teoria_titol":"Poliedres"},
                {"num":"10","slug":"cossos-revolucio","title":"Cossos de revolució","llibre":"U13",
                 "desc_l":{"ca":"Cossos de revolució, cilindre, con i esfera (elements, desenvolupament, àrea i volum), Arquimedes i problemes.",
                           "es":"Cuerpos de revolución, cilindro, cono y esfera (elementos, desarrollo, área y volumen), Arquímedes y problemas.",
                           "en":"Solids of revolution, cylinder, cone and sphere (parts, nets, surface area and volume), Archimedes and problems."},
                 "fitxes":"/aula/eso-2/ejercicios/2627-u-cossos-revolucio/",
                 "teoria":"/aula/eso-2/apuntes/cossos-revolucio/",
                 "teoria_titol":"Cossos de revolució"},
    ],
    # Cursos anteriores. Se sirven en /docencia/<code>/<slug>/ y se listan en el
    # selector de curso de la página viva. Su temario ya no cambia.
    "archived_years": [
        {
            "year": "2025–26",
            "slug": "2025-2026",
            "units": [
                {"num":"01","slug":"fraccions","title":"Nombres fraccionaris","llibre":"U3","inici":"9 set","final":"1 oct","trimestre":"1a",
                 "desc_l":{"ca":"Fraccions equivalents, ordenació, operacions amb fraccions, decimals i potències.",
                           "es":"Fracciones equivalentes, ordenación, operaciones con fracciones, decimales y potencias.",
                           "en":"Equivalent fractions, ordering, operations with fractions, decimals and powers."},
                 "apunts":"/aula/eso-2/apuntes/u-fraccions/"},
                {"num":"02","slug":"decimals","title":"Nombres decimals","llibre":"U4","inici":"7 oct","final":"17 oct","trimestre":"1a",
                 "desc_l":{"ca":"Decimals exactes i periòdics, fracció generatriu, aproximacions.",
                           "es":"Decimales exactos y periódicos, fracción generatriz, aproximaciones.",
                           "en":"Exact and periodic decimals, generating fraction, approximations."}},
                {"num":"03","slug":"probabilitat","title":"Probabilitat","llibre":"U15","inici":"21 oct","final":"7 nov","trimestre":"1a",
                 "desc_l":{"ca":"Experiments aleatoris, regla de Laplace i probabilitat.",
                           "es":"Experimentos aleatorios, regla de Laplace y probabilidad.",
                           "en":"Random experiments, Laplace's rule and probability."}},
                {"num":"04","slug":"proporcionalitat","title":"Proporcionalitat","llibre":"U5","inici":"11 nov","final":"28 nov","trimestre":"1a",
                 "desc_l":{"ca":"Magnituds proporcionals, regla de tres i percentatges.",
                           "es":"Magnitudes proporcionales, regla de tres y porcentajes.",
                           "en":"Proportional magnitudes, rule of three and percentages."}},
                {"num":"05","slug":"funcions","title":"Funcions i funcions elementals","llibre":"U8–U9","inici":"5 des","final":"23 gen","trimestre":"2a",
                 "desc_l":{"ca":"Concepte de funció, funció lineal, afí, quadràtica i de proporcionalitat inversa.",
                           "es":"Concepto de función, función lineal, afín, cuadrática y de proporcionalidad inversa.",
                           "en":"Function concept, linear, affine, quadratic and inverse proportionality functions."}},
                {"num":"06","slug":"pitagores","title":"Pitàgores","llibre":"U10","inici":"27 gen","final":"30 gen","trimestre":"2a",
                 "desc_l":{"ca":"Teorema de Pitàgores i les seves aplicacions.",
                           "es":"Teorema de Pitágoras y sus aplicaciones.",
                           "en":"Pythagorean theorem and its applications."}},
                {"num":"07","slug":"poliedres","title":"Poliedres","llibre":"U12","inici":"3 feb","final":"27 feb","trimestre":"2a",
                 "desc_l":{"ca":"Prismes, piràmides, àrees i volums.",
                           "es":"Prismas, pirámides, áreas y volúmenes.",
                           "en":"Prisms, pyramids, areas and volumes."}},
                {"num":"08","slug":"cossos-revolucio","title":"Cossos de revolució","llibre":"U13","inici":"3 mar","final":"10 mar","trimestre":"2a",
                 "desc_l":{"ca":"Cilindre, con i esfera. Àrees i volums.",
                           "es":"Cilindro, cono y esfera. Áreas y volúmenes.",
                           "en":"Cylinder, cone and sphere. Areas and volumes."},
                 "apunts":"/aula/eso-2/apuntes/u-cossos-revolucio/"},
                {"num":"09","slug":"algebra","title":"Llenguatge algebraic","llibre":"U6","inici":"17 mar","final":"28 abr","trimestre":"3a",
                 "desc_l":{"ca":"Expressions algebraiques, monomis i polinomis.",
                           "es":"Expresiones algebraicas, monomios y polinomios.",
                           "en":"Algebraic expressions, monomials and polynomials."}},
                {"num":"10","slug":"equacions","title":"Equacions i sistemes","llibre":"U7","inici":"29 abr","final":"29 mai","trimestre":"3a",
                 "desc_l":{"ca":"Equacions de 1r grau, sistemes 2×2 i resolució de problemes.",
                           "es":"Ecuaciones de 1er grado, sistemas 2×2 y resolución de problemas.",
                           "en":"1st degree equations, 2×2 systems and problem solving."}},
            ],
        },
    ],
}

# 3r ESO — language of instruction: Catalan
# Assignatura nova d'aquest curs: l'estructura hi és, el temari encara no.
SUBJ_3ESO = {
    "code": "eso-3",
    # El quadern d'avaluació, darrere del gate de functions/mates-3eso/.
    "privat_url": "/mates-3eso/",
    "type": "regular",
    "lang_taught": "ca",
    "title": {"es": "Matemáticas 3º ESO", "ca": "Matemàtiques 3r ESO", "en": "Mathematics 3rd ESO"},
    "subtitle": {
        "es": "Grupo C",
        "ca": "Grup C",
        "en": "Group C",
    },
    "section_label": "ESO",
    "tag_year": "2026–27",
    "info_grid": [
        {"label_key": "year_picker_label", "value": "3r ESO"},
        {"label": {"es": "Grupo", "ca": "Grup", "en": "Group"}, "value": "C"},
        {"label": {"es": "Idioma", "ca": "Idioma", "en": "Language"}, "value": {"es":"Català","ca":"Català","en":"Catalan"}, "small": True},
        {"label": {"es": "Unidades", "ca": "Unitats", "en": "Units"}, "value": "8"},
    ],
    "year_current": "2026–27",
    "materia_filter": "eso-3",
    "units": [
                # Totes les matèries comencen a la unitat 1 (l'Àlex, 16/12/2026): els
                # reptes de començament de curs són la 01, com a la programació d'Aunova.
                {"num":"01","slug":"reptes","title":"Reptes matemàtics",
                 "desc_l":{"ca":"Revisem 2n d'ESO amb problemes de context: superfícies, volums, litres, percentatges i equacions.",
                           "es":"Repasamos 2.º de ESO con problemas de contexto: superficies, volúmenes, litros, porcentajes y ecuaciones.",
                           "en":"Revising 2nd ESO through real-context problems: areas, volumes, litres, percentages and equations."},
                 "apunts":"/aula/eso-3/apuntes/2627-u-reptes/",
                 "fitxes":"/aula/eso-3/ejercicios/2627-u-reptes/"},
                {"num":"02","slug":"nombres-racionals","title":"Nombres racionals",
                 "desc_l":{"ca":"Conjunts numèrics, fraccions i la seva representació a la recta, i nombres decimals exactes i periòdics.",
                           "es":"Conjuntos numéricos, fracciones y su representación en la recta, y números decimales exactos y periódicos.",
                           "en":"Number sets, fractions and how to place them on the number line, and terminating and recurring decimals."},
                 "apunts":"/aula/eso-3/apuntes/2627-u-nombres-racionals/"},
                {"num":"03","slug":"polinomis","title":"Polinomis",
                 "desc_l":{"ca":"Monomis i polinomis, suma, resta, multiplicació i divisió, i productes notables.",
                           "es":"Monomios y polinomios, suma, resta, multiplicación y división, y productos notables.",
                           "en":"Monomials and polynomials, addition, subtraction, multiplication and division, and special products."},
                 "apunts":"/aula/eso-3/apuntes/2627-u-polinomis/"},
                {"num":"04","slug":"equacions","title":"Equacions i sistemes",
                 "desc_l":{"ca":"Equacions de primer i segon grau i sistemes d'equacions de primer grau.",
                           "es":"Ecuaciones de primer y segundo grado y sistemas de ecuaciones de primer grado.",
                           "en":"Linear and quadratic equations and systems of linear equations."},
                 "apunts":"/aula/eso-3/apuntes/2627-u-equacions/",
                 "manuscrits":"/aula/eso-3/manuscrits/2627-u-equacions/",
                 # La teoria de la unitat (els apunts fixos de l'Àlex).
                 "teoria":"/aula/eso-3/apuntes/equacions-i-sistemes/",
                 "teoria_titol":"Equacions i sistemes"},
    ],
    "archived_years": [],
}

# 4t ESO — language of instruction: Catalan
SUBJ_4ESO = {
    "code": "eso-4",
    # El quadern d'avaluació, darrere del gate de functions/mates-4eso/.
    "privat_url": "/mates-4eso/",
    "type": "regular",
    "lang_taught": "ca",
    "title": {"es": "Matemáticas 4º ESO", "ca": "Matemàtiques 4t ESO", "en": "Mathematics 4th ESO"},
    "subtitle": {
        "es": "Grupo D",
        "ca": "Grup D",
        "en": "Group D",
    },
    "section_label": "ESO",
    "tag_year": "2026–27",
    "info_grid": [
        {"label_key": "year_picker_label", "value": "4t ESO"},
        {"label": {"es": "Grupo", "ca": "Grup", "en": "Group"}, "value": "D"},
        {"label": {"es": "Idioma", "ca": "Idioma", "en": "Language"}, "value": {"es":"Català","ca":"Català","en":"Catalan"}, "small": True},
        {"label": {"es": "Unidades", "ca": "Unitats", "en": "Units"}, "value": "8"},
    ],
    "year_current": "2026–27",
    "materia_filter": "eso-4",
    "units": [
                {"num":"01","slug":"reptes","title":"Reptes matemàtics",
                 "desc_l":{"ca":"Problemes de context real que demanen combinar Pitàgores, escales, àrees, factors de conversió i percentatges.",
                           "es":"Problemas de contexto real que piden combinar Pitágoras, escalas, áreas, factores de conversión y porcentajes.",
                           "en":"Real-context problems that combine Pythagoras, scales, areas, conversion factors and percentages."},
                 "apunts":"/aula/eso-4/apuntes/2627-u-reptes/",
                 # Formulari de geometria de la unitat (HTML i PDF en tres idiomes).
                 "formulari":"/aula/eso-4/apuntes/2627-u-reptes/formulari.html"},
                {"num":"02","slug":"nombres-reals","title":"Nombres reals",
                 "desc_l":{"ca":"Conjunts numèrics, operacions amb racionals, potències de fraccions, arrels i radicals.",
                           "es":"Conjuntos numéricos, operaciones con racionales, potencias de fracciones, raíces y radicales.",
                           "en":"Number sets, operations with rationals, powers of fractions, roots and radicals."},
                 "apunts":"/aula/eso-4/apuntes/2627-u-nombres-reals/",
                 "fitxes":"/aula/eso-4/ejercicios/2627-u-nombres-reals/"},
                {"num":"03","slug":"polinomis","title":"Polinomis",
                 "desc_l":{"ca":"Operacions, divisió i regla de Ruffini, teorema del residu, factorització i fraccions algebraiques.",
                           "es":"Operaciones, división y regla de Ruffini, teorema del resto, factorización y fracciones algebraicas.",
                           "en":"Operations, division and Ruffini's rule, the remainder theorem, factorisation and algebraic fractions."},
                 "apunts":"/aula/eso-4/apuntes/2627-u-polinomis/",
                 "fitxes":"/aula/eso-4/ejercicios/2627-u-polinomis/",
                 "manuscrits":"/aula/eso-4/manuscrits/2627-u-polinomis/",
                 # La teoria de la unitat (els apunts fixos de l'Àlex).
                 "teoria":"/aula/eso-4/apuntes/polinomis/",
                 "teoria_titol":"Polinomis"},
    ],
    "archived_years": [],
}

# 1r BTL MACS — language of instruction: Spanish
SUBJ_1BTL = {
    "code": "ccss-1btl",
    # El quadern d'avaluació, darrere del gate de functions/mates-1btl/.
    "privat_url": "/mates-1btl/",
    "type": "regular",
    "lang_taught": "es",
    "title": {"es": "Mat. Aplicadas a las CCSS", "ca": "Mat. Aplicades a les CCSS", "en": "Applied Maths for Social Sciences"},
    "subtitle": {
        "es": "1&ordm; de Bachillerato",
        "ca": "1r de Batxillerat",
        "en": "1st year Bachillerato",
    },
    "section_label": {"es": "Bachillerato", "ca": "Batxillerat", "en": "Bachillerato"},
    "tag_year": "2026–27",
    "info_grid": [
        {"label_key": "year_picker_label", "value": {"es":"1º Bachillerato","ca":"1r Batxillerat","en":"1st Bachillerato"}},
        {"label": {"es":"Modalidad","ca":"Modalitat","en":"Track"}, "value":{"es":"Ciencias Sociales","ca":"Ciències Socials","en":"Social Sciences"}, "small": True},
        {"label": {"es":"Calculadora","ca":"Calculadora","en":"Calculator"}, "value":{"es":"Científica (no gráfica)","ca":"Científica (no gràfica)","en":"Scientific (non-graphic)"}, "small": True},
        {"label": {"es":"Unidades","ca":"Unitats","en":"Units"}, "value":"10"},
    ],
    "year_current": "2026–27",
    "materia_filter": "ccss-1btl",
    # Units in language of instruction (Catalan), descriptions per language.
    # Keep keys aligned with SUBJ_2ESO so the regular hub renderer can use them.
    # El temari del curs 2026–27 encara no està tancat: de moment només hi ha la
    # unitat que ja s'està fent a classe. Els apunts de 2025–26 es queden al seu
    # any arxivat, a /aula/ccss-1btl/apuntes/u-nombres-reals/.
    "units": [
                {"num":"01","slug":"nombres-reals","title":"Nombres reals","llibre":"Baula 1",
                 "desc_l":{"ca":"Nombres reals, intervals, valor absolut, aproximació i errors.",
                           "es":"Números reales, intervalos, valor absoluto, aproximación y errores.",
                           "en":"Real numbers, intervals, absolute value, approximation and errors."},
                 "apunts":"/aula/ccss-1btl/apuntes/2627-u-nombres-reals/"},
                {"num":"02","slug":"polinomis","title":"Polinomis",
                 "desc_l":{"ca":"Polinomis, arrels, regla de Ruffini, factorització, fraccions algebraiques i equacions.",
                           "es":"Polinomios, raíces, regla de Ruffini, factorización, fracciones algebraicas y ecuaciones.",
                           "en":"Polynomials, roots, Ruffini's rule, factorisation, algebraic fractions and equations."},
                 "apunts":"/aula/ccss-1btl/apuntes/2627-u-polinomis/"},
                {"num":"03","slug":"equacions-sistemes-inequacions","title":"Equacions, sistemes i inequacions",
                 "desc_l":{"ca":"Equacions, sistemes no lineals i inequacions.",
                           "es":"Ecuaciones, sistemas no lineales e inecuaciones.",
                           "en":"Equations, non-linear systems and inequalities."},
                 "apunts":"/aula/ccss-1btl/apuntes/2627-u-equacions-sistemes-inequacions/",
                 "manuscrits":"/aula/ccss-1btl/manuscrits/2627-u-equacions-sistemes-inequacions/"},
                {"num":"04","slug":"funcions","title":"Funcions I",
                 "desc_l":{"ca":"Concepte de funció, domini i recorregut.",
                           "es":"Concepto de función, dominio y recorrido.",
                           "en":"The idea of a function, domain and range."},
                 "apunts":"/aula/ccss-1btl/apuntes/2627-u-funcions/",
                 "manuscrits":"/aula/ccss-1btl/manuscrits/2627-u-funcions/",
                 # La teoria de la unitat (els apunts fixos de l'Àlex, que no
                 # canvien d'un curs a l'altre): de moment, Funcions elementals I.
                 "teoria":"/aula/ccss-1btl/apuntes/funcions-elementals-1/",
                 "teoria_titol":"Funcions elementals I"},
                # Funcions II (l'Àlex, 17/12/2026): exponencial, logarítmica,
                # inversa, composició i funcions a trossos. Més endavant, Funcions III.
                {"num":"05","slug":"funcions-2","title":"Funcions II",
                 "desc_l":{"ca":"Funció exponencial i logarítmica, funció inversa, composició i funcions a trossos.",
                           "es":"Función exponencial y logarítmica, función inversa, composición y funciones a trozos.",
                           "en":"Exponential and logarithmic functions, inverse functions, composition and piecewise functions."},
                 "apunts":"/aula/ccss-1btl/apuntes/2627-u-funcions-2/",
                 "manuscrits":"/aula/ccss-1btl/manuscrits/2627-u-funcions-2/",
                 "fitxes":"/aula/ccss-1btl/ejercicios/2627-u-funcions-2/",
                 "teoria":"/aula/ccss-1btl/apuntes/funcions-elementals-2/",
                 "teoria_titol":"Funcions elementals II"},
                # Funcions III (l'Àlex, 17/12/2026): límits, indeterminacions sense
                # L'Hôpital, asímptotes, derivades, regla de la cadena, monotonia,
                # curvatura i optimització. De moment, només la teoria i el llistat.
                {"num":"06","slug":"funcions-3","title":"Funcions III",
                 "desc_l":{"ca":"Límits, límits laterals, indeterminacions, asímptotes, derivades, regla de la cadena, monotonia, curvatura i optimització.",
                           "es":"Límites, límites laterales, indeterminaciones, asíntotas, derivadas, regla de la cadena, monotonía, curvatura y optimización.",
                           "en":"Limits, one-sided limits, indeterminate forms, asymptotes, derivatives, the chain rule, monotonicity, concavity and optimisation."},
                 "fitxes":"/aula/ccss-1btl/ejercicios/2627-u-funcions-3/",
                 "teoria":"/aula/ccss-1btl/apuntes/limits-i-derivades/",
                 "teoria_titol":"Límits i derivades"},
    ],
    # Cursos anteriores. Se sirven en /docencia/<code>/<slug>/ y se listan en el
    # selector de curso de la página viva. Su temario ya no cambia.
    "archived_years": [
        {
            "year": "2025–26",
            "slug": "2025-2026",
            "units": [
                {"num":"01","slug":"nombres-reals","title":"Nombres reals","llibre":"Baula 1","inici":"16 sep 2025","final":"7 oct 2025","trimestre":"1a",
                 "desc_l":{"ca":"Nombres reals, intervals, valor absolut, aproximació i errors.",
                           "es":"Números reales, intervalos, valor absoluto, aproximación y errores.",
                           "en":"Real numbers, intervals, absolute value, approximation and errors."},
                 "apunts":"/aula/ccss-1btl/apuntes/u-nombres-reals/"},
                {"num":"02","slug":"polinomis","title":"Polinomis","llibre":"—","inici":"8 oct 2025","final":"28 oct 2025","trimestre":"1a",
                 "desc_l":{"ca":"Operacions amb polinomis, divisió, regla de Ruffini i factorització.",
                           "es":"Operaciones con polinomios, división, regla de Ruffini y factorización.",
                           "en":"Polynomial operations, division, Ruffini's rule and factorization."}},
                {"num":"03","slug":"equacions-sistemes","title":"Equacions i sistemes d'equacions","llibre":"Baula 3","inici":"29 oct 2025","final":"11 nov 2025","trimestre":"1a",
                 "desc_l":{"ca":"Equacions de 1r i 2n grau, exponencials, logarítmiques i sistemes lineals i no lineals.",
                           "es":"Ecuaciones de primer y segundo grado, exponenciales, logarítmicas y sistemas lineales y no lineales.",
                           "en":"First and second degree, exponential and logarithmic equations and linear/non-linear systems."},
                 "fitxes":"/aula/ccss-1btl/ejercicios/u-equacions-pol-bi-rac/"},
                {"num":"04","slug":"inequacions","title":"Inequacions i sistemes d'inequacions","llibre":"Baula 4","inici":"12 nov 2025","final":"19 nov 2025","trimestre":"1a",
                 "desc_l":{"ca":"Inequacions lineals i quadràtiques, sistemes d'inequacions i resolució de problemes.",
                           "es":"Inecuaciones lineales y cuadráticas, sistemas de inecuaciones y resolución de problemas.",
                           "en":"Linear and quadratic inequalities, systems of inequalities and problem solving."}},
                {"num":"05","slug":"funcions-reals","title":"Funcions reals de variable real","llibre":"Baula 5","inici":"2 dic 2025","final":"13 ene 2026","trimestre":"2a",
                 "desc_l":{"ca":"Concepte de funció, domini, recorregut, simetries i operacions amb funcions.",
                           "es":"Concepto de función, dominio, recorrido, simetrías y operaciones con funciones.",
                           "en":"Function concept, domain, range, symmetries and operations with functions."}},
                {"num":"06","slug":"representacio-funcions","title":"Estudi i representació de funcions","llibre":"Baula 8","inici":"14 ene 2026","final":"30 ene 2026","trimestre":"2a",
                 "desc_l":{"ca":"Estudi analític i representació gràfica de funcions elementals.",
                           "es":"Estudio analítico y representación gráfica de funciones elementales.",
                           "en":"Analytical study and graphical representation of elementary functions."}},
                {"num":"07","slug":"derivades","title":"Derivada d'una funció","llibre":"Baula 7","inici":"3 feb 2026","final":"20 feb 2026","trimestre":"2a",
                 "desc_l":{"ca":"Taxa de variació, concepte de derivada, regles de derivació i aplicacions.",
                           "es":"Tasa de variación, concepto de derivada, reglas de derivación y aplicaciones.",
                           "en":"Rate of change, derivative concept, differentiation rules and applications."}},
                {"num":"08","slug":"estadistica","title":"Estadística","llibre":"Baula 9","inici":"3 mar 2026","final":"10 abr 2026","trimestre":"3a",
                 "desc_l":{"ca":"Estadística descriptiva, paràmetres i distribucions bidimensionals.",
                           "es":"Estadística descriptiva, parámetros y distribuciones bidimensionales.",
                           "en":"Descriptive statistics, parameters and two-dimensional distributions."}},
                {"num":"09","slug":"probabilitat","title":"Probabilitat","llibre":"Baula 10","inici":"14 abr 2026","final":"15 may 2026","trimestre":"3a",
                 "desc_l":{"ca":"Successos, probabilitat condicionada i teorema de Bayes.",
                           "es":"Sucesos, probabilidad condicionada y teorema de Bayes.",
                           "en":"Events, conditional probability and Bayes' theorem."},
                 "apunts":"/aula/ccss-1btl/apuntes/u-probabilitat/"},
                {"num":"10","slug":"distribucions","title":"Distribucions discretes i contínues. Distribució binomial i normal","llibre":"Baula 11","inici":"19 may 2026","final":"29 may 2026","trimestre":"3a",
                 "desc_l":{"ca":"Distribucions discretes i contínues. Binomial i normal.",
                           "es":"Distribuciones discretas y continuas. Binomial y normal.",
                           "en":"Discrete and continuous distributions. Binomial and normal."},
                 "apunts":"/aula/ccss-1btl/apuntes/u-distribucions-probabilitat/"},
            ],
        },
    ],
}

# IB AI HL/SL — Estructura oficial del syllabus IBO (5 bloques · NM/TANS)
# Se carga directamente desde assets/data/tags.json (la única fuente de verdad).
# Los códigos NM (Nivel Medio = SL) aplican a HL y SL.
# Los códigos TANS (Temas Adicionales del Nivel Superior) aplican solo a HL.
def load_ib_temas():
    """Lee tags.json y devuelve la lista de bloques con sus subtemas."""
    tags = json.loads((REPO / "assets/data/tags.json").read_text(encoding="utf-8"))
    bloques = tags["namespaces"]["ambito_iba"]["valores"]
    subtemas = tags["namespaces"]["concepto_iba"]["valores"]
    out = []
    for tcode in ["T1", "T2", "T3", "T4", "T5"]:
        bloque_label = bloques[tcode]["label"]  # dict con es/ca/en
        sub_lista = []
        for code, meta in subtemas.items():
            if meta.get("ambito_iba") != tcode:
                continue
            label = meta["label"]
            # El título en los tres idiomas, sin el prefijo del código:
            # "NM 1.1 — Notación científica" → "Notación científica".
            titles = {}
            for lg in ("es", "ca", "en"):
                lab = label.get(lg) or label.get("es", code)
                titles[lg] = lab.split(" — ", 1)[1] if " — " in lab else lab
            slug = code.replace(" ", "-").replace(".", "-")  # "NM 1.1" → "NM-1-1"
            nivel = "HL" if code.startswith("TANS") else "NM"  # NM = ambos, TANS = HL
            sub_lista.append({
                "code": code, "slug": slug, "title": titles, "nivel": nivel,
            })
        # Ordenar: NM primero (alfanumérico), luego TANS (alfanumérico)
        def sort_key(s):
            parts = s["code"].replace("NM ", "").replace("TANS ", "").split(".")
            tema = int(parts[0])
            num = int(parts[1])
            return (0 if s["code"].startswith("NM") else 1, tema, num)
        sub_lista.sort(key=sort_key)
        out.append({
            "code": tcode,
            "label": bloque_label,
            "subtemas": sub_lista,
        })
    return out

IB_TEMAS = load_ib_temas()


def load_ib_unidades():
    """Lee assets/data/ib-unidades.json: dos listas (HL y SL) de unidades didácticas propias."""
    fp = REPO / "assets/data/ib-unidades.json"
    if not fp.exists():
        return [], []
    data = json.loads(fp.read_text(encoding="utf-8"))
    # Compatibilidad con schema anterior (unidades única) si todavía existe
    if "unidades" in data and "unidades_hl" not in data:
        return data.get("unidades", []), []
    return data.get("unidades_hl", []), data.get("unidades_sl", [])

IB_UNIDADES_HL, IB_UNIDADES_SL = load_ib_unidades()

def make_ib_subject(promo, anyo_examen):
    return {
        "code": f"ib-ai/{promo}",
        "type": "ib",
        "lang_taught": "en",
        "promo": promo,
        "title": {"es": f"Promoción {promo}", "ca": f"Promoció {promo}", "en": f"{promo} Cohort"},
        "subtitle": {
            "es": f"Exámenes oficiales mayo {anyo_examen}",
            "ca": f"Exàmens oficials maig {anyo_examen}",
            "en": f"Official exams May {anyo_examen}",
        },
        "section_label": "IB Mathematics AI",
        "tag_year": promo.replace("-", "–"),
        "info_grid": [
            {"label": {"es":"Libro HL","ca":"Llibre HL","en":"HL textbook"}, "value":"Mathematics: AI HL — Oxford (2019)", "small": True},
            {"label": {"es":"Evaluación","ca":"Avaluació","en":"Assessment"}, "value":"Paper 1, 2, 3 (HL) · Paper 1, 2 (SL) · IA", "small": True},
            {"label": {"es":"Calculadora","ca":"Calculadora","en":"Calculator"}, "value":"Casio CG-50", "small": True},
            {"label": {"es":"Acceso","ca":"Accés","en":"Access"}, "value":{"es":"Alumnos de la promoción","ca":"Alumnes de la promoció","en":"Cohort students"}, "small": True},
        ],
        "year_current": None,  # IB doesn't use year picker (uses promo subfolders)
        "materia_filter": ["ib-ai-hl", "ib-ai-sl"],
        "promo_filter": promo,
    }


SUBJ_IBAI_2426 = make_ib_subject("2024-2026", 2026)
# Promoción examinada en mayo de 2026: cerrada. Se queda publicada —los
# apuntes y los exámenes siguen sirviendo a quien los busque— con el aviso
# de que ya no se actualiza.
SUBJ_IBAI_2426["archived"] = True
SUBJ_IBAI_2527 = make_ib_subject("2025-2027", 2027)
# El quadern d'avaluació de la promoció en curs, darrere de functions/mates-ib/.
SUBJ_IBAI_2527["privat_url"] = "/mates-ib/"


SUBJECTS = [SUBJ_2ESO, SUBJ_3ESO, SUBJ_4ESO, SUBJ_1BTL, SUBJ_IBAI_2426, SUBJ_IBAI_2527]


# ─── Rendering helpers ───────────────────────────────────────────
def lang_prefix(lang):
    return "" if lang == "es" else f"/{lang}"


def lang_switch(lang, code, sense_es=False):
    """ES · CA · EN. Les matèries que es fan en català (`sense_es`) no tenen versió
    en castellà: l'arrel /docencia/<codi>/ és la catalana, així que CA porta a
    l'arrel i ES surt apagat, amb el perquè al títol (l'Àlex, 10/12/2026: sortia
    «ES» marcat sobre una pàgina en català)."""
    parts = []
    for l in ("es", "ca", "en"):
        if sense_es and l == "es":
            parts.append(f'<span class="lang-off" title="{LABELS[lang]["lang_no_es"]}">ES</span>')
            continue
        if l == "es" or (l == "ca" and sense_es):
            href = f"/docencia/{code}/"
        else:
            href = f"/{l}/docencia/{code}/"
        cls = ' class="lang-active"' if l == lang else ""
        parts.append(f'<a href="{href}"{cls}>{l.upper()}</a>')
    return '<span class="lang-sep">&middot;</span>'.join(parts)


def nav_block(lang):
    L = LABELS[lang]
    return (
        f'<a href="{lang_prefix(lang)}/docencia/" class="nav-active">{L["docencia"]}</a>'
        f'<a href="{lang_prefix(lang)}/doctorado/">{L["doctorado_nav"]}</a>'
        f'<a href="{lang_prefix(lang)}/notas/">{L["notas_nav"]}</a>'
        f'<a href="{lang_prefix(lang)}/cv/">{L["cv_nav"]}</a>'
        f'<a href="{lang_prefix(lang)}/contacto/">{L["contacto_nav"]}</a>'
    )


def picker_lang_value(field, lang):
    """Resolve a field that may be a string or a {lang: str} dict."""
    if isinstance(field, dict):
        return field.get(lang, field.get("en", ""))
    return field


def info_grid_html(grid, lang):
    L = LABELS[lang]
    cells = []
    for c in grid:
        if "label_key" in c:
            label = L[c["label_key"]]
        else:
            label = picker_lang_value(c["label"], lang)
        value = picker_lang_value(c["value"], lang)
        small = ' style="font-size:0.88rem"' if c.get("small") else ""
        cells.append(f'<div class="info-card"><div class="info-card-label">{label}</div><div class="info-card-value"{small}>{value}</div></div>')
    return "\n      ".join(cells)


def head_block(L, title, desc, code, extra_styles=""):
    es_canon = f"https://alexreyes.es/docencia/{code}/"
    ca_canon = f"https://alexreyes.es/ca/docencia/{code}/"
    en_canon = f"https://alexreyes.es/en/docencia/{code}/"
    canonical = {"es": es_canon, "ca": ca_canon, "en": en_canon}[L["html_lang"]]
    return f"""<!DOCTYPE html>
<html lang="{L['html_lang']}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} — Àlex Reyes</title>
<meta name="description" content="{desc}">
<script>(function(){{var s=localStorage.getItem('theme');if(s)document.documentElement.setAttribute('data-theme',s);else document.documentElement.setAttribute('data-theme','light');}})();</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" media="print" onload="this.media='all'"><noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap"></noscript>
<link rel="stylesheet" href="/style.css">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="es" href="{es_canon}">
<link rel="alternate" hreflang="ca" href="{ca_canon}">
<link rel="alternate" hreflang="en" href="{en_canon}">
<link rel="alternate" hreflang="x-default" href="{es_canon}">
<style>
  .info-cta {{ display:flex; align-items:center; gap:1rem; padding:0.75rem 1.3rem; background:var(--bg-subtle); border:1px solid var(--border); border-radius:var(--radius); text-decoration:none; color:inherit; transition:border-color 0.15s, transform 0.15s; margin-bottom:2rem; }}
  .info-cta:hover {{ border-color:var(--border-strong); transform:translateY(-1px); }}
  .info-cta-icon {{ font-size:1.3rem; flex:0 0 auto; }}
  .info-cta-body {{ flex:1; min-width:0; }}
  .info-cta-body h3 {{ margin:0; font-size:0.98rem; font-weight:600; color:var(--text); }}
  .info-cta-body p {{ margin:0; font-size:0.88rem; color:var(--text-soft); }}
  .info-cta-arrow {{ font-size:1.2rem; color:var(--text-faint); flex:0 0 auto; }}
  .unit-meta {{ display:flex; gap:0.7rem; flex-wrap:wrap; font-size:0.75rem; color:var(--text-faint); margin-bottom:0.6rem; }}
  .unit-meta span {{ display:inline-flex; align-items:center; gap:0.3rem; }}
{extra_styles}
</style>
</head>"""


def nav_html(lang, code, sense_es=False):
    return f"""<nav>
  <div class="nav-inner">
    <a href="{lang_prefix(lang)}/" class="nav-brand">alexreyes.es</a>
    <div class="nav-links">{nav_block(lang)}</div>
    <div class="nav-right">
      <div class="lang-sw">{lang_switch(lang, code, sense_es)}</div>
      <button class="nav-hamburger" onclick="toggleMenu()" aria-label="Menu"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><line x1="4" y1="7" x2="20" y2="7"/><line x1="4" y1="12" x2="20" y2="12"/><line x1="4" y1="17" x2="20" y2="17"/></svg></button>
      <button class="theme-btn" onclick="toggleTheme()" aria-label="Toggle theme">
        <svg class="icon-sun" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="5"/><line x1="12" y1="1" x2="12" y2="3"/><line x1="12" y1="21" x2="12" y2="23"/><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"/><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"/><line x1="1" y1="12" x2="3" y2="12"/><line x1="21" y1="12" x2="23" y2="12"/><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"/><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"/></svg>
        <svg class="icon-moon" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>
      </button>
    </div>
  </div>
</nav>"""


def footer_html(L):
    return f"""<footer>
  <div class="container">
    <div class="footer-inner">
      <span><strong>Àlex Reyes</strong> &middot; {L['footer_brand']}</span>
      <span>Barcelona &middot; &copy; 2026 Àlex Reyes &middot; <a href="/assets/NOTICES.txt" style="color:inherit">{L['llicencies']}</a></span>
    </div>
  </div>
</footer>"""


# ─── Render: regular subject hub (2eso, ccss-1btl) ───────────────
def total_unitats(s):
    """Les unitats del curs, no només les publicades: les diu la franja de dades
    («Unitats: 10»). L'índex deia «4 de 4» quan el curs en té deu."""
    for c in s.get("info_grid", []):
        lab = c.get("label")
        if isinstance(lab, dict) and lab.get("ca") == "Unitats":
            v = picker_lang_value(c.get("value"), "ca")
            if str(v).isdigit():
                return max(int(v), len(s.get("units", [])))
    return len(s.get("units", []))


ICO_PANY = ('<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><rect x="5" y="11" width="14" '
            'height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>')


def hub_cap_html(s, lang, L, title, subtitle, extra_meta=""):
    """La capçalera d'un hub (redisseny del 10/12/2026): el títol, una línia de
    dades amb el curs com a pastilla que obre els cursos arxivats, i l'àrea
    privada com un enllaç discret. Sense l'etiqueta de secció ni l'etiqueta
    taronja de l'any, que repetien el que ja diu la línia de dades."""
    privat = (f'<a href="{s["privat_url"]}" class="hub-privat" rel="nofollow">{ICO_PANY}{L["privat_h"]}</a>'
              if s.get("privat_url") else "")
    meta = [f'<span>{subtitle}</span>'] if subtitle else []
    if extra_meta:
        meta.insert(0, extra_meta)
    curs = year_picker_html(s, lang, L)
    if curs:
        meta.append(curs)
    elif s.get("tag_year"):
        meta.append(f'<span>{s["tag_year"]}</span>')
    sep = '<span class="hub-sep" aria-hidden="true">·</span>'
    return f"""    <div class="hub-cap">
      <div class="hub-cap-t">
        <h1>{title}</h1>
        <div class="hub-meta">{sep.join(meta)}</div>
      </div>
      {privat}
    </div>
"""


def year_picker_html(s, lang, L):
    """Selector de curso: el vivo primero, luego los archivados (más reciente antes).

    Se renderiza igual para la página viva y para la de un año archivado; sólo
    cambia cuál lleva la clase `active`.
    """
    if s.get("type") == "ib":
        return promo_picker_html(s, lang, L)
    live_code = s.get("live_code", s["code"])
    if not s.get("year_current"):
        return ""
    viewing = s["year_current"]
    live_year = s.get("live_year", viewing)
    pre = lang_prefix(lang)

    rows = [(live_year, f"{pre}/docencia/{live_code}/", L["year_picker_current"])]
    for a in s.get("archived_years", []):
        rows.append((a["year"], f"{pre}/docencia/{live_code}/{a['slug']}/",
                     L["year_picker_archived"]))

    parts = []
    for year, href, note in rows:
        cls = ' class="active"' if year == viewing else ''
        parts.append(f'\n        <a href="{href}"{cls}>{year} ({note})</a>')
    items = "".join(parts)
    empty = f'\n        <p class="year-empty">{L["year_picker_empty"]}</p>' if len(rows) == 1 else ""
    # Una pastilla «Curs 2026–27 ▾» dins la línia de dades; en obrir-la, els cursos.
    return (f'<details class="curs-tria"><summary>{L["year_picker_label"]} {viewing}'
            f'<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="2" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></summary>'
            f'<div class="curs-menu">{items}{empty}</div></details>')


def promo_picker_html(s, lang, L):
    """A l'IB el «curs» és la promoció: la mateixa pastilla que el selector de
    curs, amb la promoció viva primer i les examinades com a arxivades. Substitueix
    la pantalla /docencia/ib-ai/ que només servia per triar la promoció (l'Àlex,
    10/12/2026)."""
    pre = lang_prefix(lang)
    promos = [x for x in SUBJECTS if x.get("type") == "ib"]
    promos.sort(key=lambda x: (bool(x.get("archived")), [-int(n) for n in x["promo"].split("-")]))
    parts = []
    for x in promos:
        cls = ' class="active"' if x["code"] == s["code"] else ''
        nota = L["year_picker_archived"] if x.get("archived") else L["year_picker_current"]
        parts.append(f'\n        <a href="{pre}/docencia/{x["code"]}/"{cls}>{x["tag_year"]} ({nota})</a>')
    return (f'<details class="curs-tria"><summary>{L["promo_label"]} {s["tag_year"]}'
            f'<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="2" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></summary>'
            f'<div class="curs-menu">{"".join(parts)}</div></details>')


def archived_variant(s, a):
    """Deriva la asignatura de un año archivado a partir de la viva.

    El truco es el `code` compuesto ("2eso/2025-2026"): todas las URLs del
    render se construyen como /docencia/{code}/..., así que la variante cae
    sola en su subcarpeta, con su canonical, su info/ y su lang switcher.
    """
    v = dict(s)
    v["code"] = f"{s['code']}/{a['slug']}"
    v["live_code"] = s["code"]
    v["live_year"] = s["year_current"]
    v["year_current"] = a["year"]
    v["tag_year"] = a["year"]
    v["units"] = a["units"]
    v["archived"] = True
    # El área privada es la del curso en marcha: en el archivo del año pasado
    # el botón llevaría a un cuaderno que ya no habla de esos alumnos.
    v.pop("privat_url", None)
    if "notice" in a:
        v["notice"] = a["notice"]
    else:
        v.pop("notice", None)
    return v


def any_tag(year):
    """"2026–27" → "2026-2027", que és com el banc etiqueta el curs."""
    if not year:
        return None
    m = re.match(r"^(\d{4})\s*[–-]\s*(\d{2})$", year.strip())
    return f"{m.group(1)}-{m.group(1)[:2]}{m.group(2)}" if m else None


def _arrels(titol):
    """Les arrels (cinc lletres, sense accents) de les paraules amb contingut d'un títol."""
    t = unicodedata.normalize("NFKD", titol.lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    buides = {"dels", "les", "una", "con", "sus", "para", "and", "the", "amb", "per"}
    return [w[:5] for w in re.findall(r"[a-z]+", t) if len(w) > 3 and w not in buides]


def mapa_anteriors(s):
    """Per a cada curs arxivat anterior al de la pàgina: número d'unitat d'aquell
    curs → número de la unitat d'ara que tracta el mateix.

    Els números canvien d'un curs a l'altre, per això es casen pel TÍTOL: guanya
    la unitat d'ara amb més arrels en comú i, en empat, la que conté la primera
    paraula del títol vell. Si no en comparteix cap, l'examen surt només al
    llistat d'exàmens, no a cap unitat. Una unitat pot forçar-ho amb
    `"anteriors": {"2025-2026": ["03", "04"]}`.
    """
    actual = any_tag(s.get("year_current")) or ""
    ara = [(u["num"], _arrels(u["title"])) for u in s.get("units", [])]
    out = {}
    for a in s.get("archived_years", []):
        if a["slug"] >= actual:
            continue
        m = {}
        for v in a.get("units", []):
            rv = _arrels(v["title"])
            if not rv:
                continue
            millor, punts = None, (0, 0)
            for num, ru in ara:
                p = (len(set(rv) & set(ru)), 1 if rv[0] in ru else 0)
                if p[0] and p > punts:
                    millor, punts = num, p
            if millor:
                m[v["num"]] = millor
        for u in s.get("units", []):
            for vnum in (u.get("anteriors") or {}).get(a["slug"], []):
                m[vnum] = u["num"]
        out[a["slug"]] = m
    return out


def render_regular_hub(s, lang):
    L = LABELS[lang]
    code = s["code"]
    title = picker_lang_value(s["title"], lang)
    subtitle = picker_lang_value(s["subtitle"], lang)
    # Botón al área privada, junto al título y solo si la asignatura la tiene.
    # El contenido no está aquí: vive tras el gate de functions/<zona>/. Mismo
    # markup que en build_archived_subjects.py, para que se vean iguales.
    info_url = f"{lang_prefix(lang)}/docencia/{code}/info/"

    # Etiqueta del curs tal com l'escriu el banc d'exercicis: "2026-2027".
    # `year_current` fa servir any curt i guionet mig ("2026–27"); les variants
    # d'anys arxivats hi porten el seu propi any.
    curs_tag_json = json.dumps(any_tag(s.get("year_current")))

    # Build UNITS JSON for JS (descriptions in current language)
    units_for_js = []
    for u in s["units"]:
        u2 = {k: v for k, v in u.items() if k != "desc_l"}
        u2["desc"] = u["desc_l"][lang]
        units_for_js.append(u2)
    # Las URLs (apunts, fitxes, solucions) se mantienen apuntando al raíz /aula/...
    # El JS lang-persist.js se encarga de redirigir al idioma preferido si hace falta,
    # comparando el lang del documento destino con la preferencia del usuario.
    units_json = json.dumps(units_for_js, ensure_ascii=False)

    # Year picker: curso vivo arriba + un enlace por año archivado.
    # `s` puede ser la asignatura viva o la variante derivada de un año archivado
    # (misma función de render, distinto `code` y distintas unidades).

    # Sin unidades (curso vivo aún sin temario): estado vacío en vez de hueco mudo.
    units_empty = ("" if s["units"] else
                   f'<p style="color:var(--text-faint);font-size:0.92rem;'
                   f'padding:0.75rem 0">{L["units_empty_year"]}</p>')

    # Página de un año ya cerrado: dejarlo claro arriba del todo.
    archived_banner = ("" if not s.get("archived") else
                       f'    <aside class="curso-banner" role="status" style="display:flex;'
                       f'gap:.75rem;align-items:flex-start;padding:.85rem 1rem;margin-bottom:1.25rem;'
                       f'border:1px solid var(--border);border-left:3px solid #6b7280;'
                       f'border-radius:var(--radius-sm,6px);background:var(--bg-subtle)">'
                       f'<span style="font-size:.92rem;'
                       f'color:var(--text-soft)">{L["archived_year_notice"]}</span></aside>\n')

    breadcrumb = (
        f'<a href="{lang_prefix(lang)}/">{L["home"]}</a>'
        f'<span class="sep">/</span>'
        f'<a href="{lang_prefix(lang)}/docencia/">{L["docencia"]}</a>'
        f'<span class="sep">/</span>'
        f'<span class="current">{title}</span>'
    )

    info_grid = info_grid_html(s["info_grid"], lang)
    months_js = json.dumps(MONTHS[lang])
    info_cta = (f'<a href="{info_url}" class="info-cta"><span class="info-cta-icon" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 7.6v.01"/></svg></span>'
                f'<div class="info-cta-body"><h3>{L["info_cta_h"]}</h3><p>{L["info_cta_p"]}</p></div>'
                f'<span class="info-cta-arrow">→</span></a>')
    # Al curs viu, la informació és un full més de l'arxiu («Informació», assets/js/materia.js);
    # als cursos arxivats es queda a dalt, com sempre.
    viva = not s.get("archived")
    info_block = (f'\n    <template id="materia-info"><div class="info-grid">{info_grid}</div>{info_cta}</template>\n' if viva else
                  f'\n    <div class="info-grid">\n      {info_grid}\n    </div>\n\n    {info_cta}\n')

    # Avís opcional (es mostra fins a la data d'expiració, després s'amaga sol via JS)
    notice_html = ""
    notice = s.get("notice")
    if notice:
        notice_text = picker_lang_value(notice["text"], lang)
        expire_iso = notice["expire_iso"]
        notice_html = (
            '\n    <div id="subject-notice" class="subject-notice" style="display:none;background:rgba(245,158,11,0.10);border:1px solid rgba(245,158,11,0.35);border-left:4px solid #f59e0b;padding:0.85rem 1.1rem;border-radius:8px;margin:1.2rem 0 0;color:var(--text);font-size:0.95rem;line-height:1.45">'
            f'\n      {notice_text}'
            '\n    </div>'
            '\n    <script>(function(){'
            f'var d=new Date("{expire_iso}");'
            'if(new Date()<d){var n=document.getElementById("subject-notice");if(n)n.style.display="block";}'
            '})();</script>\n'
        )

    return f"""{head_block(L, title, subtitle, code)}
<body>
{nav_html(lang, code, sense_es=True)}

<main>
  <div class="container ample" style="padding-top:1.6rem;padding-bottom:4rem">

    <div class="breadcrumb">{breadcrumb}</div>

{archived_banner}{hub_cap_html(s, lang, L, title, subtitle)}{notice_html}{info_block}
    <div class="arx" id="arx">
      <div class="arx-l" id="arx-l" role="navigation" aria-label="{L['units_h2_regular']}">{units_empty}</div>
      <section class="arx-p" id="arx-p" aria-live="polite"></section>
    </div>

  </div>
</main>

{footer_html(L)}

<script src="/assets/js/materia.js?v=202612122030"></script>
<script>
function toggleMenu(){{document.querySelector("nav").classList.toggle("open");}}
function toggleTheme(){{var h=document.documentElement,n=h.getAttribute('data-theme')==='dark'?'light':'dark';h.setAttribute('data-theme',n);localStorage.setItem('theme',n);}}
function toggleChapter(h){{h.parentElement.classList.toggle('open');}}

const UNITS = {units_json};
const MATERIA = {json.dumps(s['materia_filter'])};
// La matèria viva, amb el resum, el calendari i la informació (assets/js/materia.js).
const VIVA = {json.dumps(not s.get("archived"))};
// Curs d'aquesta pàgina, en el format de l'etiqueta del banc. Els exàmens
// s'enganxen a la unitat pel seu NÚMERO, i els números canvien d'un curs a
// l'altre: sense aquest filtre, un examen de la 09 de l'any passat sortiria
// aquest any sota la unitat que ara porta el número 09, que és una altra.
const CURS = {curs_tag_json};
// Exàmens de cursos anteriors: número de la unitat d'aquell curs → unitat d'ara
// (es casen pel títol, a mapa_anteriors). Els que no hi casen surten només al llistat.
const ANTERIORS = {json.dumps(mapa_anteriors(s), ensure_ascii=False)};
const MONTHS = {months_js};
const LANG = {json.dumps(lang)};
// Els dos bancs, ja filtrats per aquesta matèria (llegeixen el filtre de l'adreça).
const BANCS = {json.dumps({'apunts': f"{lang_prefix(lang)}/docencia/apuntes/#materia={s['materia_filter']}", 'ex': f"{lang_prefix(lang)}/docencia/ejercicios/#materia={s['materia_filter']}"})};
const LABELS_JS = {json.dumps({k: L[k] for k in ['exam_questions','exam_question','exam_points','exam_btn_pdf','exam_btn_html','no_exams_unit','exams_unit_title','globals_empty','globals_load_error','section_card_apunts','section_card_fitxes','section_card_solucions','section_card_formulari','section_card_manuscrits','section_card_teoria','arx_fixos','arx_classes','unit_meta_book','unit_meta_dates','unit_meta_trim','examens_count_one','examens_count_many','trimestre_tag','summary_exams_label','summary_fitxes_label','summary_apunts_label','summary_yes','summary_no','arx_g_units','arx_g_eval','arx_back','arx_apunts_h','arx_material_h','arx_now','arx_globals_sub','arx_no_apunts','arx_n_apunts','globals_h2','globals_help','units_h2_regular','section_card_examens','arx_exams_sub','exams_this_year','exams_prev','exams_prev_course','exams_all_help','exams_h2','cerca_g','cerca_apunts','cerca_apunts_s','cerca_ex','cerca_ex_s']}, ensure_ascii=False)};

function unitNumOf(colId) {{ const m=(colId||'').match(/-u(\\d{{1,2}})\\b/); return m ? m[1].padStart(2,'0') : null; }}
function isGlobal(colId) {{ if(!colId) return false; if(unitNumOf(colId)) return false; return /-g\\d+\\b|-final\\b|-rec\\b|-simulacre\\b/.test(colId); }}
function fmtFecha(iso) {{ if(!iso) return ''; const [y,m,d]=iso.split('-'); return `${{parseInt(d,10)}} ${{MONTHS[parseInt(m,10)-1]}} ${{y}}`; }}
function escHtml(s) {{ return String(s||'').replace(/[&<>"']/g, c => ({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[c])); }}
// ─── L'ARXIU: l'índex de les unitats a l'esquerra i, a la dreta, la que s'ha triat ──
// (el mateix patró que l'arxivador d'Aunova). L'adreça porta la unitat (#u04)
// per poder-hi tornar i enllaçar-la; d'entrada s'obre la que toca ara.
const EST = {{ byUnit: {{}}, globals: [], prevByUnit: {{}}, prev: {{}}, apunts: null, examsOk: null }};
// Les dates de les unitats són a la llengua de la font (sovint en català), no a la de la
// pàgina: es reconeixen els mesos en català, castellà i anglès.
const MESOS = [{json.dumps(MONTHS['ca'])}, {json.dumps(MONTHS['es'])}, {json.dumps(MONTHS['en'])}].map(l => l.map(m => m.toLowerCase()));

// La unitat «ara»: la que té les dates d'avui; si no n'hi ha cap amb dates,
// l'última que ja té apunts publicats.
function dataDe(txt, primerAny) {{
  const m = String(txt||'').trim().toLowerCase().match(/^(\\d{{1,2}})\\s+(\\S+)/);
  if (!m) return null;
  let mes = -1;
  for (const llista of MESOS) {{ mes = llista.findIndex(x => m[2].startsWith(x.slice(0,3))); if (mes >= 0) break; }}
  if (mes < 0) return null;
  return new Date(mes >= 8 ? primerAny : primerAny + 1, mes, +m[1]);
}}
function unitatAra() {{
  const any0 = parseInt(String(CURS||'').slice(0,4), 10) || new Date().getFullYear();
  const avui = new Date();
  let darrera = null;
  for (const u of UNITS) {{
    const a = dataDe(u.inici, any0), b = dataDe(u.final, any0);
    if (a && b) {{ b.setDate(b.getDate()+1); if (avui >= a && avui < b) return u.num; }}
    if (a && avui >= a) darrera = u.num;
  }}
  if (darrera) return darrera;
  const amb = UNITS.filter(u => u.apunts || u.manuscrits);
  return (amb.length ? amb[amb.length-1] : UNITS[0] || {{}}).num;
}}
const ARA = UNITS.length ? unitatAra() : null;
const TORNA = `<button class="arx-torna" type="button" onclick="surt()">${{LABELS_JS.arx_back}}</button>`;
const MT = VIVA && window.Materia ? {{ codi: {json.dumps(s['code'])}, units: UNITS, total: {total_unitats(s)}, ara: ARA, unitHref: n => '#u' + n, calHref: '#calendari', cap: TORNA}} : null;

function renderExamCard(col, ejs) {{
  const ptos = ejs.reduce((s,e) => s + (e.puntuacion||0), 0);
  const npreg = ejs.length;
  const pdfBtn = col.pdf_enunciados ? `<a href="${{escHtml(col.pdf_enunciados)}}" target="_blank" rel="noopener">${{LABELS_JS.exam_btn_pdf}}</a>` : '';
  const idxBtn = col.url_index ? `<a href="${{escHtml(col.url_index)}}">${{LABELS_JS.exam_btn_html}}</a>` : '';
  // Una fila: la data, el títol amb les preguntes i els punts, i els enllaços (10/12/2026).
  return `<article class="exam-fila"><span class="exam-fila-d">${{escHtml(fmtFecha(col.fecha))}}</span><div class="exam-fila-c"><h3 class="exam-fila-t">${{escHtml(col.titulo||col.id)}}</h3><p class="exam-fila-m">${{col.grupo?`${{escHtml(col.grupo)}} &middot; `:''}}${{npreg}} ${{npreg===1?LABELS_JS.exam_question:LABELS_JS.exam_questions}} &middot; ${{ptos}} ${{LABELS_JS.exam_points}}</p></div><div class="exam-fila-a">${{idxBtn}}${{pdfBtn}}</div></article>`;
}}
// Els tres tipus d'apunts (te, ap, ms) porten el seu color i una línia que diu què són.
const TIPUS_DESC = {{ te: 'desc_teoria', ap: 'desc_apunts', ms: 'desc_manuscrits', ll: 'desc_fitxes', ex: 'desc_examens', fo: 'desc_formulari' }};
function buildSectionCard(href, icon, label, tipus) {{
  const ico = (window.Materia && Materia.icEmoji(icon)) || '';
  const cls = tipus ? ` cs-tipus cs-${{tipus}}` : '';
  const txt = tipus ? `<span class="cs-t"><b>${{label}}</b><small>${{LABELS_JS[TIPUS_DESC[tipus]] || ''}}</small></span>` : `<span>${{label}}</span>`;
  if (href) return `<a href="${{href}}" class="chapter-section available${{cls}}" style="text-decoration:none">${{ico}}${{txt}}</a>`;
  return `<div class="chapter-section empty${{cls}}">${{ico}}${{txt}}</div>`;
}}

// Els apunts d'una unitat, de l'índex del banc d'apunts: un per apartat, en
// l'idioma de la pàgina i, si no n'hi ha, en el que hi hagi.
function apuntsDe(u) {{
  if (!EST.apunts || !u.apunts) return null;
  const base = u.apunts.replace(/index\\.html$/, '');
  const treu = url => url.replace(/^\\/(en|ca)\\//, '/');
  const per = {{}};
  for (const a of EST.apunts) {{
    if (a.tipo !== 'seccion' || !treu(a.url).startsWith(base)) continue;
    const k = a.section_num || a.url;
    (per[k] = per[k] || []).push(a);
  }}
  const ordre = [LANG, 'ca', 'es', 'en'];
  return Object.keys(per).sort().map(k => {{
    const vs = per[k].sort((x,y) => ordre.indexOf(x.lang) - ordre.indexOf(y.lang));
    const a = vs[0];
    const titol = String(a.titulo||'').split(/ · | — /)[0].replace(/^\\d+\\.\\s*/, '');
    return {{ num: a.section_num, titol, url: a.url }};
  }});
}}

function etiquetaTrim(t) {{ return `${{t}} ${{LABELS_JS.trimestre_tag}}`; }}

// L'índex: Inici i Calendari (si la matèria és viva), una sola entrada
// «Unitats» que obre la d'ara a la dreta, els exàmens, la informació i els
// cercadors. Cada entrada amb la seva icona i sense descripció a sota
// (l'Àlex, 04/12/2026).
function entrada(triat, id, t, icona, n, href) {{
  if (window.Materia) return Materia.item(id, t, icona, triat, n, href);
  return `<a class="arx-i${{id===triat?' on':''}}" href="${{href||'#'+id}}" data-id="${{id}}"><span class="arx-it"><span class="arx-tt">${{escHtml(t)}}</span>${{n?`<span class="arx-n">${{n}}</span>`:''}}</span></a>`;
}}
function pintaIndex(triat) {{
  const nav = document.getElementById('arx-l');
  if (!UNITS.length && !MT) return;
  const enUnitat = /^u\\d+$/.test(triat);
  const uIni = enUnitat ? triat : 'u' + (ARA || (UNITS[0] || {{}}).num || '');
  let html = MT ? Materia.index(triat, MT) : '';
  // Les publicades sobre el total del curs: «4/10» (10/12/2026).
  if (UNITS.length) html += entrada(triat, uIni, LABELS_JS.arx_g_units, 'unitats', MT && MT.total > UNITS.length ? `${{UNITS.length}}/${{MT.total}}` : UNITS.length);
  const nG = EST.examsOk ? totsAra().length + Object.values(EST.prev).reduce((a, l) => a + l.length, 0) : '';
  html += entrada(triat, 'globals', LABELS_JS.exams_h2, 'examens', nG);
  if (MT) html += Materia.indexInfo(triat);
  html += window.Materia ? Materia.cerca(BANCS, LABELS_JS.cerca_g, LABELS_JS.cerca_apunts, LABELS_JS.cerca_ex)
    : `<div class="arx-g">${{LABELS_JS.cerca_g}}</div>` + entrada(triat, '', LABELS_JS.cerca_apunts, 'cerca', '↗', BANCS.apunts) + entrada(triat, '', LABELS_JS.cerca_ex, 'cerca', '↗', BANCS.ex);
  nav.innerHTML = html;
}}

function pintaUnitat(u) {{
  const exs = (EST.byUnit[u.num]||[]).slice().sort((a,b) => (a.col.fecha||'').localeCompare(b.col.fecha||''));
  const meta = (u.llibre || u.inici || u.trimestre) ? `<div class="unit-meta">${{u.llibre?`<span>${{LABELS_JS.unit_meta_book}} ${{escHtml(u.llibre)}}</span>`:''}}${{u.inici?`<span>${{escHtml(u.inici)}} – ${{escHtml(u.final||'')}}</span>`:''}}${{u.trimestre?`<span>${{escHtml(etiquetaTrim(u.trimestre))}}</span>`:''}}</div>` : '';
  const prev = (EST.prevByUnit[u.num]||[]).slice().sort((a,b) => (b.col.fecha||'').localeCompare(a.col.fecha||''));
  // El material, igual i en el mateix ordre a totes les matèries (també a l'IB):
  // apunts, apunts manuscrits, llista d'exercicis i exàmens. El que no hi és surt apagat.
  const nEx = exs.length + prev.length;
  const seccions = [
    buildSectionCard(u.teoria, '📘', LABELS_JS.section_card_teoria, 'te'),
    buildSectionCard(u.apunts, '📄', LABELS_JS.section_card_apunts, 'ap'),
    buildSectionCard(u.manuscrits, '✍️', LABELS_JS.section_card_manuscrits, 'ms'),
    buildSectionCard(u.fitxes, '📝', LABELS_JS.section_card_fitxes, 'll'),
    nEx ? `<a href="#" class="chapter-section available cs-tipus cs-ex" style="text-decoration:none" onclick="document.getElementById('arx-examens').scrollIntoView({{behavior:'smooth',block:'start'}});return false">${{(window.Materia && Materia.icEmoji('📋')) || ''}}<span class="cs-t"><b>${{LABELS_JS.section_card_examens}}</b><small>${{LABELS_JS.desc_examens || ''}}</small></span><span class="chapter-section-meta">${{nEx}}</span></a>` : buildSectionCard(null, '📋', LABELS_JS.section_card_examens, 'ex'),
    u.formulari ? buildSectionCard(u.formulari, '📐', LABELS_JS.section_card_formulari, 'fo') : '',
  ].join('');
  const ap = apuntsDe(u);
  let apHtml = '';
  if (u.apunts) {{
    if (ap === null) apHtml = `<p class="arx-buit">…</p>`;
    else if (!ap.length) apHtml = `<p class="arx-buit">${{LABELS_JS.arx_no_apunts}}</p>`;
    else apHtml = `<ol class="arx-llista amb-data">${{ap.map(a => {{
      // «Domini d'una funció (2 des)» o «(10 de novembre)»: la data, curta
      // («10 nov»), va a la dreta del títol, abans de la fletxa. Abans tenia
      // una columna fixa a l'esquerra i les dates llargues trepitjaven el
      // títol (l'Àlex, a l'iPad, 10/12/2026).
      const m = String(a.titol).match(/^(.*?)\\s*\\((\\d{{1,2}}\\s+[^()\\d]+)\\)$/);
      const dt = m ? m[2].trim().replace(/^(\\d{{1,2}})\\s+(?:de\\s+|d['’]\\s*)?(\\p{{L}}{{3}})\\p{{L}}*\\.?$/u, '$1 $2') : '';
      return `<li><a href="${{escHtml(a.url)}}"><span class="arx-num">${{escHtml(a.num||'')}}</span><span class="arx-tt">${{escHtml(m ? m[1] : a.titol)}}</span><span class="arx-dt">${{escHtml(dt)}}</span><span class="arx-fl">→</span></a></li>`;
    }}).join('')}}</ol>`;
  }} else apHtml = `<p class="arx-buit">${{LABELS_JS.arx_no_apunts}}</p>`;
  // La teoria de la unitat va primer i sempre; a sota, les classes del curs
  // (com a l'IB).
  if (u.teoria) apHtml = `<ol class="arx-llista"><li><a href="${{escHtml(u.teoria)}}"><span class="arx-num">${{escHtml(LABELS_JS.arx_fixos)}}</span><span class="arx-tt">${{escHtml(u.teoria_titol || '')}}</span><span class="arx-fl">→</span></a></li></ol>`
    + (ap && ap.length ? `<p class="arx-sub">${{LABELS_JS.arx_classes}}</p>` + apHtml : '');
  // Primer els d'aquest curs; després els d'aquesta unitat en cursos anteriors.
  const exHtml = EST.examsOk === null ? '' : ((exs.length || !prev.length)
    ? (exs.length ? `<div class="exam-list">${{exs.map(({{col,ejs}}) => renderExamCard(col, ejs)).join('')}}</div>` : `<p class="arx-buit">${{LABELS_JS.no_exams_unit}}</p>`)
    : '') + (prev.length ? `<p class="arx-sub">${{LABELS_JS.exams_prev}}</p><div class="exam-list">${{prev.map(({{col,ejs}}) => renderExamCard(col, ejs)).join('')}}</div>` : '');
  return `<div class="arx-pag">
    <button class="arx-torna" type="button" onclick="surt()">${{LABELS_JS.arx_back}}</button>
    ${{window.Materia ? Materia.capUnitat(u.num, u.title, UNITS.map(x => ({{ id: 'u' + x.num, num: x.num, title: x.title }})), 'u' + u.num, VIVA && u.num === ARA, LABELS_JS.arx_now) : `<div class="arx-cap"><span class="arx-capn">${{u.num}}</span><h2>${{escHtml(u.title)}}</h2></div>`}}
    ${{meta}}<p class="arx-desc">${{escHtml(u.desc||'')}}</p>
    <h3 class="arx-h3">${{LABELS_JS.arx_material_h}}</h3>
    <div class="chapter-sections">${{seccions}}</div>
    <h3 class="arx-h3">${{LABELS_JS.arx_apunts_h}}${{ap && ap.length ? ` <span class="arx-comp">${{ap.length}}</span>` : ''}}</h3>
    ${{apHtml}}
    <h3 class="arx-h3" id="arx-examens">${{LABELS_JS.exams_unit_title}}${{nEx ? ` <span class="arx-comp">${{nEx}}</span>` : ''}}</h3>
    ${{exHtml}}
  </div>`;
}}

// Tots els exàmens d'aquest curs, de unitat i globals, sense repetir-ne cap
// (un parcial de tres unitats és a les tres).
function totsAra() {{
  const vist = new Map();
  for (const l of Object.values(EST.byUnit).concat([EST.globals])) for (const x of l) vist.set(x.col.id, x);
  return [...vist.values()].sort((a,b) => (a.col.fecha||'').localeCompare(b.col.fecha||''));
}}
function pintaGlobals() {{
  const llista = l => `<div class="exam-list">${{l.map(({{col,ejs}}) => renderExamCard(col, ejs)).join('')}}</div>`;
  let cos;
  if (EST.examsOk === false) cos = `<p class="arx-buit">${{LABELS_JS.globals_load_error}}</p>`;
  else if (EST.examsOk === null) cos = `<p class="arx-buit">…</p>`;
  else {{
    const ara = totsAra();
    cos = `<h3 class="arx-h3">${{LABELS_JS.exams_this_year}}${{ara.length ? ` <span class="arx-comp">${{ara.length}}</span>` : ''}}</h3>`
      + (ara.length ? llista(ara) : `<p class="arx-buit">${{LABELS_JS.globals_empty}}</p>`);
    for (const curs of Object.keys(EST.prev).sort().reverse()) {{
      const l = EST.prev[curs].slice().sort((a,b) => (a.col.fecha||'').localeCompare(b.col.fecha||''));
      cos += `<h3 class="arx-h3">${{LABELS_JS.exams_prev_course}} ${{escHtml(curs.replace('-', '–'))}} <span class="arx-comp">${{l.length}}</span></h3>` + llista(l);
    }}
  }}
  return `<div class="arx-pag">
    <button class="arx-torna" type="button" onclick="surt()">${{LABELS_JS.arx_back}}</button>
    <div class="arx-cap"><h2>${{LABELS_JS.exams_h2}}</h2></div>
    <p class="arx-desc">${{LABELS_JS.exams_all_help}}</p>
    ${{cos}}
  </div>`;
}}

function triat() {{
  const h = decodeURIComponent(location.hash.slice(1));
  if (h === 'globals') return h;
  if (MT && Materia.IDS.includes(h)) return h;
  if (/^u\\d+$/.test(h) && UNITS.some(u => 'u'+u.num === h)) return h;
  if (MT) return 'inici';
  return ARA ? 'u' + ARA : 'globals';
}}
function pinta() {{
  if (!UNITS.length && !EST.examsOk) {{ /* curs sense temari: queda l'avís buit */ }}
  const id = triat();
  pintaIndex(id);
  const panell = document.getElementById('arx-p');
  if (MT && Materia.IDS.includes(id)) {{ panell.innerHTML = Materia.pinta(id, MT); Materia.lliga(panell, MT, pinta); return; }}
  const u = UNITS.find(x => 'u'+x.num === id);
  panell.innerHTML = u ? pintaUnitat(u) : pintaGlobals();
  if (u && window.Materia) Materia.lligaUnitat(panell, ves);
}}
// Canviar de unitat des del selector de la dreta.
function ves(id) {{ history.replaceState(null, '', '#' + id); pinta(); }}
function surt() {{
  document.getElementById('arx').classList.remove('dins');
  history.replaceState(null, '', location.pathname + location.search);
  document.getElementById('arx').scrollIntoView({{ block: 'start' }});
}}
document.getElementById('arx-l').addEventListener('click', ev => {{
  const a = ev.target.closest('.arx-i');
  if (!a || !a.dataset.id) return;
  ev.preventDefault();
  history.replaceState(null, '', '#' + a.dataset.id);
  document.getElementById('arx').classList.add('dins');
  pinta();
  if (window.matchMedia('(max-width: 760px)').matches) document.getElementById('arx').scrollIntoView({{ block: 'start' }});
}});
window.addEventListener('hashchange', pinta);
if (location.hash) document.getElementById('arx').classList.add('dins');
pinta();
if (MT) Materia.carrega(pinta);

fetch('/assets/data/apuntes-index.json', {{ cache: 'no-cache' }})
  .then(r => r.ok ? r.json() : Promise.reject(r.status))
  .then(d => {{ EST.apunts = d.apuntes || []; pinta(); }})
  .catch(err => {{ EST.apunts = []; pinta(); console.error('apunts:', err); }});

fetch('/assets/data/ejercicios-index.json', {{ cache: 'no-cache' }})
  .then(r => r.ok ? r.json() : Promise.reject(r.status))
  .then(idx => {{
    const cols = new Map();
    for (const e of (idx.ejercicios || [])) {{
      const c = e.coleccion || {{}};
      if (e.tags && e.tags.materia !== MATERIA) continue;
      // Els d'aquest curs, i els de cursos anteriors a part (mai els de cursos posteriors,
      // que a la pàgina d'un curs arxivat serien el futur).
      const ca = (e.tags && e.tags.curso_academico) || '';
      if (CURS && ca !== CURS) {{
        if (!ca || ca > CURS) continue;
        if (c.tipo && c.tipo !== 'examen') continue;
        const k = 'p:' + c.id;
        if (!cols.has(k)) cols.set(k, {{ col: c, ejs: [], curs: ca }});
        cols.get(k).ejs.push(e);
        continue;
      }}
      // Només els exàmens: les pràctiques i els exercicis de classe es llisten a /aula/<materia>/apuntes/
      if (c.tipo && c.tipo !== 'examen') continue;
      if (!cols.has(c.id)) cols.set(c.id, {{ col: c, ejs: [] }});
      cols.get(c.id).ejs.push(e);
    }}
    for (const entry of cols.values()) {{
      if (entry.curs) {{
        // D'un curs anterior: al llistat del seu curs i, si casa amb alguna unitat d'ara, a aquesta.
        (EST.prev[entry.curs] = EST.prev[entry.curs] || []).push(entry);
        const mapa = ANTERIORS[entry.curs] || {{}};
        const ui = Array.isArray(entry.col.unidades_implicadas) && entry.col.unidades_implicadas.length
          ? entry.col.unidades_implicadas.map(n => String(n).padStart(2,'0')) : [unitNumOf(entry.col.id)].filter(Boolean);
        for (const k of new Set(ui.map(n => mapa[n]).filter(Boolean))) (EST.prevByUnit[k] = EST.prevByUnit[k] || []).push(entry);
        continue;
      }}
      // Si la col·lecció declara `unidades_implicadas`, l'examen surt a cadascuna.
      const ui = Array.isArray(entry.col.unidades_implicadas) ? entry.col.unidades_implicadas : null;
      if (ui && ui.length > 0) {{
        for (const num of ui) {{ const k = String(num).padStart(2,'0'); (EST.byUnit[k] = EST.byUnit[k] || []).push(entry); }}
        continue;
      }}
      const u = unitNumOf(entry.col.id);
      if (u) (EST.byUnit[u] = EST.byUnit[u] || []).push(entry);
      else EST.globals.push(entry);
    }}
    EST.examsOk = true; pinta();
  }})
  .catch(err => {{ EST.examsOk = false; pinta(); console.error('exams:', err); }});
</script>
</body>
</html>
"""


def titol_amb_privat(s, title, L):
    """El títol del hub i, si la matèria en té, el botó a l'àrea privada."""
    if not s.get("privat_url"):
        return f'<h1 style="margin:0.3rem 0 0.6rem">{title}</h1>'
    return (
        '<div style="display:flex;align-items:center;justify-content:space-between;'
        'gap:1rem;flex-wrap:wrap;margin:0.3rem 0 0.6rem">'
        f'<h1 style="margin:0">{title}</h1>'
        f'<a href="{s["privat_url"]}" class="btn btn-secondary" rel="nofollow" '
        'style="flex:none;text-decoration:none">'
        f'<span aria-hidden="true">\U0001F512</span>{L["privat_h"]}</a></div>'
    )


# ─── Render: IB AI hub (with HL/SL tabs) ─────────────────────────
def render_ib_hub(s, lang):
    L = LABELS[lang]
    code = s["code"]
    promo = s["promo"]
    title = picker_lang_value(s["title"], lang)
    subtitle = picker_lang_value(s["subtitle"], lang)
    info_url = f"{lang_prefix(lang)}/docencia/{code}/info/"

    # Estructura para JS: bloques T1-T5 con sus subtemas NM/TANS
    temas_for_js = []
    for t in IB_TEMAS:
        temas_for_js.append({
            "code": t["code"],
            "label": t["label"].get(lang, t["label"]["es"]),
            "subtemas": [dict(sub, title=sub["title"].get(lang) or sub["title"]["es"])
                         for sub in t["subtemas"]],
        })
    temas_json = json.dumps(temas_for_js, ensure_ascii=False)

    # Unidades didácticas propias — dos listas independientes (HL y SL)
    def serialize_unidades(unidades_src):
        out = []
        for u in unidades_src:
            if u.get("promo", "all") not in ("all", promo):
                continue
            out.append({
                "id": u["id"],
                "title": u["title"].get(lang, u["title"]["es"]),
                "intro": u.get("intro", {}).get(lang, u.get("intro", {}).get("es", "")),
                "tags_iba": u.get("tags_iba", []),
                "orden": u.get("orden", 999),
                "trimestre": u.get("trimestre", ""),
                "tier": u.get("tier", "free"),
                "apuntes_orden": u.get("apuntes_orden", []),
                "manuscritos": u.get("manuscritos"),
                "apuntes_fijos": u.get("apuntes_fijos"),
                "examenes_anteriores": u.get("examenes_anteriores", []),
            })
        out.sort(key=lambda u: u["orden"])
        return out

    unidades_hl_for_js = serialize_unidades(IB_UNIDADES_HL)
    unidades_sl_for_js = serialize_unidades(IB_UNIDADES_SL)
    unidades_hl_json = json.dumps(unidades_hl_for_js, ensure_ascii=False)
    unidades_sl_json = json.dumps(unidades_sl_for_js, ensure_ascii=False)

    # Etiquetas de trimestre y unidad en curso (de ib-unidades.json)
    trimestres_data = {}
    unidad_actual = ""
    try:
        ibu = json.loads((REPO / "assets/data/ib-unidades.json").read_text(encoding="utf-8"))
        for tcode, tinfo in ibu.get("trimestres", {}).items():
            trimestres_data[tcode] = tinfo["label"].get(lang, tinfo["label"]["es"])
        unidad_actual = ibu.get("unidad_actual") or ""
    except Exception:
        pass
    trimestres_json = json.dumps(trimestres_data, ensure_ascii=False)
    unidad_actual_json = json.dumps(unidad_actual, ensure_ascii=False)

    breadcrumb = (
        f'<a href="{lang_prefix(lang)}/">{L["home"]}</a>'
        f'<span class="sep">/</span>'
        f'<a href="{lang_prefix(lang)}/docencia/">{L["docencia"]}</a>'
        f'<span class="sep">/</span>'
        f'<span class="current">IB Mathematics AI</span>'
    )

    info_grid = info_grid_html(s["info_grid"], lang)
    months_js = json.dumps(MONTHS[lang])
    info_cta = (f'<a href="{info_url}" class="info-cta"><span class="info-cta-icon" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 7.6v.01"/></svg></span>'
                f'<div class="info-cta-body"><h3>{L["info_cta_h"]}</h3><p>{L["info_cta_p"]}</p></div>'
                f'<span class="info-cta-arrow">→</span></a>')
    # La promoció viva porta la informació dins de l'arxiu («Informació»); les examinades, a dalt.
    info_block = (f'    <template id="materia-info"><div class="info-grid">{info_grid}</div>{info_cta}</template>\n' if not s.get("archived") else
                  f'    <div class="info-grid">\n      {info_grid}\n    </div>\n\n    {info_cta}\n')

    # Promoción ya examinada: el mismo aviso que los cursos archivados de ESO y
    # bachillerato. La promoción no se borra —sus apuntes y exámenes siguen
    # sirviendo— pero quien entre tiene que saber que ya no se toca.
    archived_banner = ("" if not s.get("archived") else
                       f'    <aside class="curso-banner" role="status" style="display:flex;'
                       f'gap:.75rem;align-items:flex-start;padding:.85rem 1rem;margin-bottom:1.25rem;'
                       f'border:1px solid var(--border);border-left:3px solid #6b7280;'
                       f'border-radius:var(--radius-sm,6px);background:var(--bg-subtle)">'
                       f'<span style="font-size:.92rem;'
                       f'color:var(--text-soft)">{L["archived_year_notice"]}</span></aside>\n')

    return f"""{head_block(L, "IB Mathematics AI · " + title, subtitle, code)}
<body>
{nav_html(lang, code)}

<main>
  <div class="container ample" style="padding-top:1.6rem;padding-bottom:4rem">

    <div class="breadcrumb">{breadcrumb}</div>

{archived_banner}{hub_cap_html(s, lang, L, "IB Mathematics AI", subtitle, '<span><span class="level-badge level-hl">HL</span> <span class="level-badge level-sl">SL</span></span>')}
{info_block}

    <!-- L'arxiu, com als altres hubs: a l'esquerra les unitats (HL o SL), els
         exàmens i el syllabus; a la dreta, el que s'ha triat. -->
    <div class="arx" id="arx">
      <div class="arx-l" role="navigation" aria-label="{L['ib_units_h2']}">
        <div class="arx-niv" role="tablist">
          <button type="button" data-niv="hl" role="tab">HL</button>
          <button type="button" data-niv="sl" role="tab">SL</button>
        </div>
        <div id="arx-l"></div>
      </div>
      <section class="arx-p" id="arx-p" aria-live="polite"></section>
    </div>

  </div>
  <aside class="ibo-disclaimer">
    <p><strong>Aviso · Notice:</strong> Este material ha sido desarrollado de forma independiente y no está aprobado, patrocinado ni endorsado por la International Baccalaureate Organization. <em>This work has been developed independently from and is not endorsed by the International Baccalaureate Organization.</em></p>
    <p class="ibo-disclaimer-marks">"International Baccalaureate®", "IB Diploma Programme®", "Bachillerato Internacional®" y "IB®" son marcas registradas de la International Baccalaureate Organization.</p>
  </aside>
</main>

{footer_html(L)}

<script src="/assets/js/materia.js?v=202612122030"></script>
<script>
const TEMAS = {temas_json};
const UNIDADES_HL = {unidades_hl_json};
const UNIDADES_SL = {unidades_sl_json};
const TRIMESTRES = {trimestres_json};
// Una promoció ja examinada no té unitat «d'ara».
const UNIDAD_ACTUAL = {json.dumps("" if s.get("archived") else unidad_actual, ensure_ascii=False)};
const PROMO = {json.dumps(promo)};
const LP = {json.dumps(lang_prefix(lang))};
const LANG = {json.dumps(lang)};
const BANCS = {json.dumps({'apunts': f"{lang_prefix(lang)}/docencia/apuntes/#materia=ib-ai-hl", 'ex': f"{lang_prefix(lang)}/docencia/ejercicios/#materia=ib-ai-hl,ib-ai-sl"})};
const MONTHS = {months_js};
const LABELS_JS = {json.dumps({k: L[k] for k in ['arx_g_units','exam_questions','exam_question','exam_points','exam_btn_pdf','exam_btn_html','globals_empty','globals_load_error','section_card_apunts','section_card_fitxes','section_card_examen','unidad_empty','unidad_covers','meta_ejercicio','meta_ejercicios','arx_g_eval','arx_back','arx_apunts_h','arx_material_h','arx_now','arx_no_apunts','arx_n_apunts','exams_unit_title','no_exams_unit','exams_h2','exams_help','ib_blocks_h2','ib_blocks_help','promo_sl_intro','arx_fixos','arx_classes','section_card_manuscrits','section_card_examens','arx_exams_sub','exams_this_year','exams_prev','exams_prev_promo','exams_all_help_ib','cerca_g','cerca_apunts','cerca_apunts_s','cerca_ex','cerca_ex_s']}, ensure_ascii=False)};

function fmtFecha(iso) {{ if(!iso) return ''; const [y,m,d]=iso.split('-'); return `${{parseInt(d,10)}} ${{MONTHS[parseInt(m,10)-1]}} ${{y}}`; }}
function escHtml(s) {{ return String(s||'').replace(/[&<>"']/g, c => ({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[c])); }}
function renderExamCard(col, ejs) {{
  const ptos = ejs.reduce((s,e) => s + (e.puntuacion||0), 0);
  const npreg = ejs.length;
  const pdfBtn = col.pdf_enunciados ? `<a href="${{escHtml(col.pdf_enunciados)}}" target="_blank" rel="noopener">${{LABELS_JS.exam_btn_pdf}}</a>` : '';
  const idxBtn = col.url_index ? `<a href="${{escHtml(col.url_index)}}">${{LABELS_JS.exam_btn_html}}</a>` : '';
  // Una fila: la data, el títol amb les preguntes i els punts, i els enllaços (10/12/2026).
  return `<article class="exam-fila"><span class="exam-fila-d">${{escHtml(fmtFecha(col.fecha))}}</span><div class="exam-fila-c"><h3 class="exam-fila-t">${{escHtml(col.titulo||col.id)}}</h3><p class="exam-fila-m">${{col.grupo?`${{escHtml(col.grupo)}} &middot; `:''}}${{npreg}} ${{npreg===1?LABELS_JS.exam_question:LABELS_JS.exam_questions}} &middot; ${{ptos}} ${{LABELS_JS.exam_points}}</p></div><div class="exam-fila-a">${{idxBtn}}${{pdfBtn}}</div></article>`;
}}
// Totes les targetes de material porten el seu color i una línia que diu què són (l'Àlex, 17/12/2026);
// la que no hi és, igual però més transparent.
const TIPUS_DESC = {{ te: 'desc_teoria', ap: 'desc_apunts', ms: 'desc_manuscrits', ll: 'desc_fitxes', ex: 'desc_examens', fo: 'desc_formulari' }};
function buildSectionCard(href, icon, label, meta, tipus) {{
  const metaHtml = meta ? `<span class="chapter-section-meta">${{escHtml(meta)}}</span>` : '';
  const ico = (window.Materia && Materia.icEmoji(icon)) || '';
  const cls = tipus ? ` cs-tipus cs-${{tipus}}` : '';
  const txt = tipus ? `<span class="cs-t"><b>${{escHtml(label)}}</b><small>${{escHtml(LABELS_JS[TIPUS_DESC[tipus]] || '')}}</small></span>` : `<span>${{escHtml(label)}}</span>`;
  if (href) return `<a href="${{escHtml(href)}}" class="chapter-section available${{cls}}" style="text-decoration:none">${{ico}}${{txt}}${{metaHtml}}</a>`;
  return `<div class="chapter-section empty${{cls}}">${{ico}}${{txt}}</div>`;
}}

// ─── Dades: es carreguen un cop i l'arxiu es torna a pintar quan arriben ──
const EST = {{ ok: null, conceptos: [], subtemas: {{}}, allEjs: [], exams: [], prev: [], conContingut: new Set() }};

// Els apartats d'apunts d'una unitat, en l'ordre en què s'han fet a classe
// (apuntes_orden, amb slugs o codis); el que no hi és va al final. La mateixa
// regla que /aula/ib-ai-hl/apuntes/.
function apuntsDe(u) {{
  const orden = u.apuntes_orden || [];
  const pos = e => {{ const i = orden.indexOf(e.slug); if (i >= 0) return i; const j = orden.indexOf(e.code); return j >= 0 ? j : Infinity; }};
  return EST.conceptos
    .map((e, k) => ({{ e, k, p: pos(e) }}))
    .filter(x => (u.tags_iba || []).includes(x.e.code) && (!x.e.unidades || x.e.unidades.includes(u.id)))
    .filter(x => !u.manuscritos || `/aula/ib-ai-hl/apuntes/${{x.e.slug}}/` !== u.manuscritos)
    .sort((a, b) => (a.p === b.p ? 0 : (a.p < b.p ? -1 : 1)) || (a.k - b.k))
    .map(({{ e }}) => {{
      const info = EST.subtemas[e.code];
      const t0 = (e.titulo && (e.titulo[LANG] || e.titulo.es)) || (info && info.label && (info.label[LANG] || info.label.es)) || e.code;
      const titol = !e.titulo && t0.includes(' — ') ? t0.split(' — ')[1] : t0;
      return {{ code: e.code, titol, fix: !!e.fijos, url: `${{LP}}/aula/ib-ai-hl/apuntes/${{e.slug}}/?from=${{encodeURIComponent(u.id)}}` }};
    }});
}}
// Fitxes (per solapament d'etiquetes NM/TANS) i exàmens (la col·lecció declara
// la unitat a unidades_implicadas, i només els de la promoció que es mira).
function fitxesDe(u) {{
  const tags = u.tags_iba || [], per = {{}};
  for (const e of EST.allEjs) {{
    const c = e.coleccion || {{}};
    if (c.tipo !== 'ficha') continue;
    const et = (e.tags && e.tags.concepto_iba) || [];
    if (!tags.some(t => et.includes(t))) continue;
    (per[c.id] = per[c.id] || {{ titulo: c.titulo, url: c.url_index, n: 0 }}).n++;
  }}
  return Object.values(per);
}}
function examensDe(u) {{
  return EST.exams.filter(x => (x.col.unidades_implicadas || []).includes(u.id));
}}
// Els de promocions anteriors que tracten el mateix (examenes_anteriores, a ib-unidades.json).
function anteriorsDe(u) {{
  const ids = u.examenes_anteriores || [];
  return EST.prev.filter(x => ids.includes(x.col.id));
}}

// ─── L'índex ──────────────────────────────────────────────────────────────
const PARAMS = new URLSearchParams(location.search);
let NIVELL = PARAMS.get('nivel') === 'sl' ? 'sl' : 'hl';
const llista = () => NIVELL === 'sl' ? UNIDADES_SL : UNIDADES_HL;
const numDe = u => String(u.orden).padStart(2, '0');
const prefDe = u => u.id.startsWith('us') ? 'US' : 'U';

function entrada(triat, id, t, icona, n, href) {{
  if (window.Materia) return Materia.item(id, t, icona, triat, n, href);
  return `<a class="arx-i${{id===triat?' on':''}}" href="${{href||'#'+id}}" data-id="${{id}}"><span class="arx-it"><span class="arx-tt">${{escHtml(t)}}</span>${{n?`<span class="arx-n">${{n}}</span>`:''}}</span></a>`;
}}
function pintaIndex(triat) {{
  document.querySelectorAll('.arx-niv button').forEach(b => {{
    const on = b.dataset.niv === NIVELL;
    b.classList.toggle('on', on); b.setAttribute('aria-selected', on);
  }});
  const us = llista();
  let html = (MT ? Materia.index(triat, MT) : '') + (NIVELL === 'sl' ? `<p class="arx-niv-nota">${{escHtml(LABELS_JS.promo_sl_intro)}}</p>` : '');
  // Una sola entrada «Unitats»: la unitat es tria a la dreta.
  const enUnitat = us.some(u => u.id === triat);
  const uIni = enUnitat ? triat : ((us.find(u => u.id === UNIDAD_ACTUAL) || us[0] || {{}}).id || '');
  if (us.length) html += entrada(triat, uIni, LABELS_JS.arx_g_units, 'unitats', us.length);
  else html += `<p class="arx-buit" style="padding:0.75rem">${{LABELS_JS.unidad_empty}}</p>`;
  const nEx = EST.ok ? EST.exams.length + EST.prev.length : '';
  html += entrada(triat, 'examenes', LABELS_JS.exams_h2, 'examens', nEx)
    + entrada(triat, 'syllabus', LABELS_JS.ib_blocks_h2, 'syllabus');
  if (MT) html += Materia.indexInfo(triat);
  html += window.Materia ? Materia.cerca(BANCS, LABELS_JS.cerca_g, LABELS_JS.cerca_apunts, LABELS_JS.cerca_ex)
    : `<div class="arx-g">${{LABELS_JS.cerca_g}}</div>` + entrada(triat, '', LABELS_JS.cerca_apunts, 'cerca', '↗', BANCS.apunts) + entrada(triat, '', LABELS_JS.cerca_ex, 'cerca', '↗', BANCS.ex);
  document.getElementById('arx-l').innerHTML = html;
}}

// ─── Les fulles de la dreta ──────────────────────────────────────────────
const torna = `<button class="arx-torna" type="button" onclick="surt()">${{LABELS_JS.arx_back}}</button>`;
// La promoció viva, amb el resum, el calendari i la informació (assets/js/materia.js),
// amb les unitats HL, que són les de les classes.
const MT = UNIDAD_ACTUAL && window.Materia ? {{ codi: 'ib-ai', cap: torna, calHref: '#calendari',
  units: UNIDADES_HL.map(u => ({{ num: numDe(u), title: u.title, desc: u.intro, id: u.id, trimestre: u.trimestre, manuscrits: u.manuscritos, teoria: u.apuntes_fijos ? LP + u.apuntes_fijos : null, apunts: u.apuntes_fijos ? `${{LP}}/aula/ib-ai-hl/apuntes/#${{u.id}}` : null }})),
  ara: numDe(UNIDADES_HL.find(u => u.id === UNIDAD_ACTUAL) || {{ orden: '' }}),
  unitHref: n => '#' + ((UNIDADES_HL.find(u => numDe(u) === n) || {{}}).id || '') }} : null;
function pintaUnitat(u) {{
  const trim = u.trimestre ? `<div class="unit-meta"><span>${{escHtml(TRIMESTRES[u.trimestre] || u.trimestre)}}</span></div>` : '';
  const tags = (u.tags_iba || []).map(t => {{
    const cls = t.startsWith('TANS') ? 'subtema-nivel-hl' : 'subtema-nivel-nm';
    return `<a href="${{LP}}/aula/ib-ai-hl/syllabus/#${{t.replace(/\\s|\\./g, '-')}}" class="unidad-tag ${{cls}}">${{escHtml(t)}}</a>`;
  }}).join(' ');
  const tagsBox = tags ? `<div class="unidad-tags"><span class="unidad-tags-label">${{LABELS_JS.unidad_covers}}:</span> ${{tags}}</div>` : '';
  if (!EST.ok) return `<div class="arx-pag">${{torna}}<div class="arx-cap"><span class="arx-capn">${{prefDe(u)}}${{numDe(u)}}</span><h2>${{escHtml(u.title)}}</h2></div>${{trim}}<p class="arx-desc">${{escHtml(u.intro)}}</p>${{tagsBox}}<p class="arx-buit">${{EST.ok === false ? LABELS_JS.globals_load_error : '…'}}</p></div>`;
  const ap = apuntsDe(u), fx = fitxesDe(u), ex = examensDe(u), prev = anteriorsDe(u);
  const nFx = fx.reduce((a, f) => a + f.n, 0), nEx = ex.length + prev.length;
  // El material, igual i en el mateix ordre que a les altres matèries:
  // apunts, apunts manuscrits, llista d'exercicis i exàmens.
  const seccions = [
    buildSectionCard(u.apuntes_fijos ? LP + u.apuntes_fijos : null, '📘', LABELS_JS.section_card_teoria, '', 'te'),
    buildSectionCard(ap.some(a => !a.fix) ? `${{LP}}/aula/ib-ai-hl/apuntes/#${{u.id}}` : null, '📄', LABELS_JS.section_card_apunts, '', 'ap'),
    buildSectionCard(u.manuscritos ? LP + u.manuscritos : null, '✍️', LABELS_JS.section_card_manuscrits, '', 'ms'),
    buildSectionCard(fx[0] ? fx[0].url : null, '📝', LABELS_JS.section_card_fitxes, nFx ? `${{nFx}} ${{nFx === 1 ? LABELS_JS.meta_ejercicio : LABELS_JS.meta_ejercicios}}` : '', 'll'),
    nEx ? `<a href="#" class="chapter-section available cs-tipus cs-ex" style="text-decoration:none" onclick="document.getElementById('arx-examens').scrollIntoView({{behavior:'smooth',block:'start'}});return false">${{(window.Materia && Materia.icEmoji('📋')) || ''}}<span class="cs-t"><b>${{LABELS_JS.section_card_examens}}</b><small>${{LABELS_JS.desc_examens || ''}}</small></span><span class="chapter-section-meta">${{nEx}}</span></a>` : buildSectionCard(null, '📋', LABELS_JS.section_card_examens, '', 'ex'),
  ].join('');
  // Els apunts fixos de la unitat (els de l'Àlex, que no canvien d'un curs a
  // l'altre) van primer i sempre; a sota, les classes del curs. De moment només
  // són en castellà: l'enllaç va a l'arrel, i i18n-rutes.json el passa a /ca/ o
  // /en/ quan n'hi hagi traducció.
  const fila = a => `<li><a href="${{escHtml(a.url)}}"><span class="arx-num">${{escHtml(a.fix ? LABELS_JS.arx_fixos : a.code)}}</span><span>${{escHtml(a.titol)}}</span><span class="arx-fl">→</span></a></li>`;
  const apFix = ap.filter(a => a.fix), apCl = ap.filter(a => !a.fix);
  const apHtml = !ap.length ? `<p class="arx-buit">${{LABELS_JS.arx_no_apunts}}</p>`
    : (apFix.length ? `<ol class="arx-llista">${{apFix.map(fila).join('')}}</ol>` : '')
      + (apFix.length && apCl.length ? `<p class="arx-sub">${{LABELS_JS.arx_classes}}</p>` : '')
      + (apCl.length ? `<ol class="arx-llista">${{apCl.map(fila).join('')}}</ol>` : '');
  const llista = l => `<div class="exam-list">${{l.map(({{col,ejs}}) => renderExamCard(col, ejs)).join('')}}</div>`;
  const exHtml = (ex.length ? llista(ex) : (prev.length ? '' : `<p class="arx-buit">${{LABELS_JS.no_exams_unit}}</p>`))
    + (prev.length ? `<p class="arx-sub">${{LABELS_JS.exams_prev}}</p>` + llista(prev) : '');
  return `<div class="arx-pag">
    ${{torna}}
    ${{window.Materia ? Materia.capUnitat(prefDe(u) + numDe(u), u.title, (NIVELL === 'sl' ? UNIDADES_SL : UNIDADES_HL).map(x => ({{ id: x.id, num: prefDe(x) + numDe(x), title: x.title }})), u.id, u.id === UNIDAD_ACTUAL, LABELS_JS.arx_now) : `<div class="arx-cap"><span class="arx-capn">${{prefDe(u)}}${{numDe(u)}}</span><h2>${{escHtml(u.title)}}</h2></div>`}}
    ${{trim}}<p class="arx-desc">${{escHtml(u.intro)}}</p>
    ${{tagsBox}}
    <h3 class="arx-h3">${{LABELS_JS.arx_material_h}}</h3>
    <div class="chapter-sections">${{seccions}}</div>
    <h3 class="arx-h3">${{LABELS_JS.arx_apunts_h}}${{ap.length ? ` <span class="arx-comp">${{ap.length}}</span>` : ''}}</h3>
    ${{apHtml}}
    <h3 class="arx-h3" id="arx-examens">${{LABELS_JS.exams_unit_title}}${{nEx ? ` <span class="arx-comp">${{nEx}}</span>` : ''}}</h3>
    ${{exHtml}}
  </div>`;
}}
function pintaExamens() {{
  let cos;
  if (EST.ok === false) cos = `<p class="arx-buit">${{LABELS_JS.globals_load_error}}</p>`;
  else if (EST.ok === null) cos = `<p class="arx-buit">…</p>`;
  else {{
    const llista = l => `<div class="exam-list">${{l.map(({{col,ejs}}) => renderExamCard(col, ejs)).join('')}}</div>`;
    cos = `<h3 class="arx-h3">${{LABELS_JS.exams_prev_promo}} ${{escHtml(PROMO.replace('-', '–'))}}${{EST.exams.length ? ` <span class="arx-comp">${{EST.exams.length}}</span>` : ''}}</h3>`
      + (EST.exams.length ? llista(EST.exams) : `<p class="arx-buit">${{LABELS_JS.globals_empty}}</p>`);
    const per = {{}};
    for (const x of EST.prev) (per[x.col.promocion] = per[x.col.promocion] || []).push(x);
    for (const pr of Object.keys(per).sort().reverse())
      cos += `<h3 class="arx-h3">${{LABELS_JS.exams_prev_promo}} ${{escHtml(pr.replace('-', '–'))}} <span class="arx-comp">${{per[pr].length}}</span></h3>` + llista(per[pr]);
  }}
  return `<div class="arx-pag">${{torna}}<div class="arx-cap"><h2>${{LABELS_JS.exams_h2}}</h2></div><p class="arx-desc">${{LABELS_JS.exams_all_help_ib}}</p>${{cos}}</div>`;
}}
// El syllabus oficial: els cinc blocs amb els subtemes NM (comuns) i TANS (només
// HL). El punt verd diu si el subtema ja té apunts o exercicis.
function pintaSyllabus() {{
  const blocs = TEMAS.map(t => {{
    const subs = t.subtemas.filter(x => NIVELL === 'hl' || x.nivel === 'NM');
    const files = subs.map(x => {{
      const ple = EST.conContingut.has(x.code);
      return `<li><a href="${{LP}}/aula/ib-ai-hl/syllabus/#${{x.slug}}"><span class="arx-num">${{escHtml(x.code)}}</span><span${{ple ? '' : ' style="color:var(--text-faint)"'}}>${{escHtml(x.title)}}</span>${{ple ? '<span class="arx-n" style="color:var(--accent)">●</span>' : ''}}<span class="arx-fl">→</span></a></li>`;
    }}).join('');
    return `<h3 class="arx-h3">${{escHtml(t.code)}} · ${{escHtml(t.label)}} <span class="arx-comp">${{subs.length}}</span></h3><ol class="arx-llista">${{files}}</ol>`;
  }}).join('');
  return `<div class="arx-pag">${{torna}}<div class="arx-cap"><h2>${{LABELS_JS.ib_blocks_h2}}</h2></div><p class="arx-desc">${{LABELS_JS.ib_blocks_help}}</p>${{blocs}}</div>`;
}}

function triat() {{
  const h = decodeURIComponent(location.hash.slice(1));
  if (h === 'examenes' || h === 'syllabus') return h;
  if (MT && Materia.IDS.includes(h)) return h;
  if (UNIDADES_HL.some(u => u.id === h)) {{ NIVELL = 'hl'; return h; }}
  if (UNIDADES_SL.some(u => u.id === h)) {{ NIVELL = 'sl'; return h; }}
  if (MT) return 'inici';
  const us = llista();
  const ara = us.find(u => u.id === UNIDAD_ACTUAL);
  return ara ? ara.id : (us[0] ? us[0].id : 'examenes');
}}
function pinta() {{
  const id = triat();
  pintaIndex(id);
  const panell = document.getElementById('arx-p');
  if (MT && Materia.IDS.includes(id)) {{ panell.innerHTML = Materia.pinta(id, MT); Materia.lliga(panell, MT, pinta); return; }}
  const u = UNIDADES_HL.concat(UNIDADES_SL).find(x => x.id === id);
  document.getElementById('arx-p').innerHTML = u ? pintaUnitat(u) : (id === 'syllabus' ? pintaSyllabus() : pintaExamens());
  if (u && window.Materia) Materia.lligaUnitat(panell, ves);
}}
function ves(id) {{ history.replaceState(null, '', '#' + id); pinta(); }}
function surt() {{
  document.getElementById('arx').classList.remove('dins');
  history.replaceState(null, '', location.pathname + location.search);
  document.getElementById('arx').scrollIntoView({{ block: 'start' }});
}}
document.getElementById('arx-l').addEventListener('click', ev => {{
  const a = ev.target.closest('.arx-i');
  if (!a || !a.dataset.id) return;
  ev.preventDefault();
  history.replaceState(null, '', '#' + a.dataset.id);
  document.getElementById('arx').classList.add('dins');
  pinta();
  if (window.matchMedia('(max-width: 760px)').matches) document.getElementById('arx').scrollIntoView({{ block: 'start' }});
}});
document.querySelectorAll('.arx-niv button').forEach(b => b.addEventListener('click', () => {{
  NIVELL = b.dataset.niv;
  const h = location.hash.slice(1);
  if (h !== 'examenes' && h !== 'syllabus') history.replaceState(null, '', location.pathname + location.search);
  pinta();
}}));
function toggleMenu(){{document.querySelector("nav").classList.toggle("open");}}
function toggleTheme(){{var h=document.documentElement,n=h.getAttribute('data-theme')==='dark'?'light':'dark';h.setAttribute('data-theme',n);localStorage.setItem('theme',n);}}
window.addEventListener('hashchange', pinta);
if (location.hash) document.getElementById('arx').classList.add('dins');
pinta();
if (MT) Materia.carrega(pinta);

Promise.all([
  fetch('/assets/data/ejercicios-index.json', {{ cache: 'no-cache' }}).then(r => r.ok ? r.json() : Promise.reject(r.status)),
  fetch('/assets/data/conceptos-apuntes.json', {{ cache: 'no-cache' }}).then(r => r.ok ? r.json() : {{conceptos:[]}}).catch(() => ({{conceptos:[]}})),
  fetch('/assets/data/tags.json', {{ cache: 'no-cache' }}).then(r => r.ok ? r.json() : {{namespaces:{{}}}}).catch(() => ({{namespaces:{{}}}})),
])
  .then(([idx, conceptosRaw, tagsData]) => {{
    const cols = new Map();
    for (const e of (idx.ejercicios || [])) {{
      const c = e.coleccion || {{}};
      const m = e.tags && e.tags.materia;
      if (m !== 'ib-ai-hl' && m !== 'ib-ai-sl') continue;
      // Exàmens de promocions anteriors: a part (mai els de promocions posteriors).
      if (c.tipo === 'examen' && c.promocion && c.promocion !== 'all' && c.promocion < PROMO) {{
        const k = 'p:' + c.id;
        if (!cols.has(k)) cols.set(k, {{ col: c, ejs: [], prev: true }});
        cols.get(k).ejs.push(e);
        continue;
      }}
      // Les fitxes solen ser de totes les promocions ('all'); els exàmens, d'una.
      if (!(c.promocion === PROMO || c.promocion === 'all' || !c.promocion)) continue;
      if (c.tipo === 'examen' && c.promocion === PROMO) {{
        if (!cols.has(c.id)) cols.set(c.id, {{ col: c, ejs: [] }});
        cols.get(c.id).ejs.push(e);
      }}
      EST.allEjs.push(e);
      ((e.tags && e.tags.concepto_iba) || []).forEach(x => EST.conContingut.add(x));
    }}
    // Un concepte amb apunts propis també té contingut, encara que no tingui exercicis.
    EST.conceptos = (conceptosRaw && conceptosRaw.conceptos) || [];
    for (const c of EST.conceptos) if (c && c.code) EST.conContingut.add(c.code);
    EST.subtemas = (tagsData && tagsData.namespaces && tagsData.namespaces.concepto_iba && tagsData.namespaces.concepto_iba.valores) || {{}};
    const totes = [...cols.values()].sort((a,b) => (a.col.fecha||'').localeCompare(b.col.fecha||''));
    EST.exams = totes.filter(x => !x.prev);
    EST.prev = totes.filter(x => x.prev);
    EST.ok = true; pinta();
  }})
  .catch(err => {{ EST.ok = false; pinta(); console.error('ib:', err); }});
</script>
</body>
</html>
"""


def write_with_retry(path, content, max_retries=20, delay=1.5):
    """Escribe con reintentos. Usa write→tmp + os.replace para evitar deadlocks
    del sandbox cuando el archivo destino está siendo accedido por el host."""
    import time, os, tempfile
    for attempt in range(max_retries):
        try:
            # Escribir a un tmp en el mismo directorio (mismo filesystem para os.replace atómico)
            tmp_fd, tmp_path = tempfile.mkstemp(dir=str(path.parent), suffix='.tmp')
            with os.fdopen(tmp_fd, 'w', encoding='utf-8') as f:
                f.write(content)
            os.replace(tmp_path, str(path))
            return
        except OSError as e:
            if attempt == max_retries - 1:
                raise
            try:
                if 'tmp_path' in dir() and os.path.exists(tmp_path):
                    os.unlink(tmp_path)
            except Exception:
                pass
            time.sleep(delay)


def all_renderables():
    """Asignaturas vivas + una variante por cada año archivado."""
    out = []
    for s in SUBJECTS:
        out.append(s)
        for a in s.get("archived_years", []):
            out.append(archived_variant(s, a))
    return out


def _titols_dels_hubs(code):
    """Els títols de les unitats en els tres idiomes, tal com surten als hubs.

    Els hubs de castellà i anglès es van traduir a mà (PR 94) i el generador
    només coneix el títol català. Perquè el resum de /docencia/ no ensenyi el
    català a les tres versions (revisió del 16/12/2026), es llegeixen del
    `const UNITS` de cada hub: {num: {"ca": …, "es": …, "en": …}}.
    """
    out = {}
    for lang, pre in (("es", ""), ("ca", "ca/"), ("en", "en/")):
        f = REPO / pre / "docencia" / code / "index.html"
        try:
            m = re.search(r"const UNITS = (\[.*?\]);\n", f.read_text(encoding="utf-8"), re.S)
            for u in json.loads(m.group(1)) if m else []:
                if u.get("num") and u.get("title"):
                    out.setdefault(u["num"], {})[lang] = u["title"]
        except (OSError, ValueError):
            pass
    return out


def escriu_unitats_docencia():
    """Les unitats de cada assignatura viva, per a l'arxiu de /docencia/.

    /docencia/ (HTML a mà, tres idiomes) les llegeix d'aquí per ensenyar, al full
    de cada assignatura, la llista d'unitats sense haver d'obrir el hub. Els
    apunts de cada unitat es compten al navegador amb apuntes-index.json, que
    canvia més sovint que això.
    """
    out = {}
    for s in SUBJECTS:
        if s["type"] == "ib" or not s.get("units"):
            continue
        # «de»: el total d'unitats del curs, per a «Ara som a la unitat 4 de 10».
        titols = _titols_dels_hubs(s["code"])
        out[s["code"]] = [
            {"num": u["num"], "title": {"ca": u["title"], **titols.get(u["num"], {})}, "apunts": u.get("apunts"),
             "manuscrits": u.get("manuscrits"), "fitxes": u.get("fitxes"),
             "teoria": u.get("teoria"),
             "desc": u.get("desc_l", {}), "trimestre": u.get("trimestre"),
             "de": total_unitats(s)}
            for u in s["units"]
        ]
    # L'IB: les unitats HL de la promoció viva, amb la mateixa forma. El títol i
    # la descripció van per idiomes, l'enllaç porta a la unitat dins del hub de
    # la promoció i els apartats d'apunts es compten aquí (conceptos-apuntes.json
    # no és a apuntes-index.json per unitats).
    viva = next((x for x in SUBJECTS if x["type"] == "ib" and not x.get("archived")), None)
    if viva:
        try:
            ibu = json.loads((REPO / "assets/data/ib-unidades.json").read_text(encoding="utf-8"))
            conceptes = json.loads((REPO / "assets/data/conceptos-apuntes.json").read_text(encoding="utf-8")).get("conceptos", [])
        except Exception:
            ibu, conceptes = {}, []
        ara = ibu.get("unidad_actual") or ""
        def n_apunts(u):
            return sum(1 for c in conceptes
                       if c.get("code") in (u.get("tags_iba") or [])
                       and (not c.get("unidades") or u["id"] in c["unidades"])
                       and f'/aula/ib-ai-hl/apuntes/{c.get("slug")}/' != u.get("manuscritos"))
        out["ib-ai"] = [
            {"num": str(u.get("orden", "")).zfill(2), "title": u["title"],
             "ruta": f'{viva["promo"]}/#{u["id"]}', "n_apunts": n_apunts(u),
             "desc": u.get("intro", {}), "trimestre": u.get("trimestre"),
             "teoria": u.get("apuntes_fijos"), "apunts": ("/aula/ib-ai-hl/apuntes/#" + u["id"]) if u.get("apuntes_fijos") else None,
             "manuscrits": u.get("manuscritos"), "ara": u["id"] == ara}
            for u in sorted(IB_UNIDADES_HL, key=lambda x: x.get("orden", 999))
        ]
        # I les de l'SL, que és una matèria a part, amb unitats pròpies i només
        # continguts NM (l'Àlex, 17/12/2026): el resum de /docencia/ en SL.
        ara_sl = ibu.get("unidad_actual_sl") or ""
        out["ib-ai-sl"] = [
            {"num": str(u.get("orden", "")).zfill(2), "title": u["title"],
             "ruta": f'{viva["promo"]}/#{u["id"]}', "n_apunts": n_apunts(u),
             "desc": u.get("intro", {}), "trimestre": u.get("trimestre"),
             "teoria": u.get("apuntes_fijos"), "apunts": ("/aula/ib-ai-hl/apuntes/#" + u["id"]) if u.get("apuntes_fijos") else None,
             "manuscrits": u.get("manuscritos"), "ara": u["id"] == ara_sl}
            for u in sorted(IB_UNIDADES_SL, key=lambda x: x.get("orden", 999))
        ]
    dest = REPO / "assets" / "data" / "docencia-unitats.json"
    dest.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"  ✓ {dest.relative_to(REPO)}")
    escriu_sessions_docencia(out)


# Els mesos abreujats dels noms de les pàgines d'IB («…-3-dic»), en castellà.
_MES_ES = {"ene": 1, "feb": 2, "mar": 3, "abr": 4, "may": 5, "jun": 6, "jul": 7,
           "ago": 8, "sep": 9, "oct": 10, "nov": 11, "dic": 12}


def escriu_sessions_docencia(unitats):
    """L'agenda de cada assignatura viva, per al resum de /docencia/ i per a
    «Inici» i «Calendari» dels hubs (assets/data/docencia-agenda.json):
    { <hub>: { sessions, deures, examens, entregues } }.

    Tot surt del flux de GoodNotes, no d'Aunova (l'Àlex, 04/12/2026):
      · sessions: data/manuscrits.json (una classe = un PDF de GoodNotes i, si
        n'hi ha, la seva transcripció) i, a l'IB, els PDF de la carpeta de
        manuscrits de la unitat i els apartats transcrits que porten el dia al nom;
      · i les classes de setembre a novembre, d'abans de GoodNotes: els apartats
        importats de OneNote amb el dia que diu data/classes-onenote.json;
      · deures, exàmens i entregues: data/agenda.json, que omple la pasada de
        després de cada classe amb el que l'Àlex hi apunta a GoodNotes.
    """
    out = {}
    # La carpeta d'/aula/ de cada hub (eso-2 → 2eso).
    per_aula = {s.get("materia_filter"): s["code"] for s in SUBJECTS
                if s["type"] != "ib" and isinstance(s.get("materia_filter"), str)}
    try:
        man = json.loads((REPO / "data" / "manuscrits.json").read_text(encoding="utf-8"))
    except Exception:
        man = {}
    for clau, info in man.items():
        curs, unitat = clau.split("/", 1)
        hub = per_aula.get(curs)
        if not hub:
            continue
        num = next((u["num"] for u in unitats.get(hub, [])
                    if (u.get("apunts") or "").rstrip("/").endswith("/" + unitat)), None)
        for c in info.get("classes", []):
            ses = {"data": c["data"], "titol": c.get("titol"), "unitat": num,
                   "pdf": f"/aula/{curs}/manuscrits/{unitat}/{c['pdf']}"}
            if c.get("transcripcio"):
                ses["apunts"] = f"/aula/{curs}/apuntes/{unitat}/{c['transcripcio']}"
            out.setdefault(hub, []).append(ses)
    # L'IB: la unitat que té carpeta de manuscrits.
    try:
        ibu = json.loads((REPO / "assets/data/ib-unidades.json").read_text(encoding="utf-8"))
        conceptes = json.loads((REPO / "assets/data/conceptos-apuntes.json").read_text(encoding="utf-8")).get("conceptos", [])
    except Exception:
        ibu, conceptes = {}, []
    for u in ibu.get("unidades_hl", []):
        carpeta = (u.get("manuscritos") or "").strip("/")
        if not carpeta or not (REPO / carpeta).is_dir():
            continue
        num = str(u.get("orden", "")).zfill(2)
        for pdf in sorted((REPO / carpeta).glob("20??-??-??-*.pdf")):
            data = pdf.name[:10]
            any_, mes, dia = (int(x) for x in data.split("-"))
            ses = {"data": data, "titol": None, "unitat": num, "pdf": f"/{carpeta}/{pdf.name}"}
            for c in conceptes:
                m = re.search(r"-(\d{1,2})-([a-z]{3})$", c.get("slug", ""))
                if m and int(m.group(1)) == dia and _MES_ES.get(m.group(2)) == mes and u["id"] in (c.get("unidades") or [u["id"]]):
                    ses["titol"] = c.get("titulo")
                    ses["apunts"] = f"/aula/ib-ai-hl/apuntes/{c['slug']}/"
                    break
            out.setdefault("ib-ai", []).append(ses)
    # Les classes d'abans de GoodNotes (setembre-novembre), importades de
    # OneNote: data/classes-onenote.json diu el dia de cada apartat. Els apartats
    # del mateix dia i de la mateixa unitat fan una sola classe; els que ja són
    # la transcripció d'una classe de GoodNotes no es repeteixen.
    try:
        onenote = json.loads((REPO / "data" / "classes-onenote.json").read_text(encoding="utf-8"))
    except Exception:
        onenote = {}

    def titol_apartat(curs, unitat, fitxer):
        t = {}
        for idioma, pre in (("es", ""), ("ca", "ca/"), ("en", "en/")):
            f = REPO / f"{pre}aula/{curs}/apuntes/{unitat}/{fitxer}.html"
            if not f.is_file():
                continue
            m = re.search(r"<title>([^<]*)", f.read_text(encoding="utf-8"))
            if m:
                nom = re.split(r"\s+[·—]\s+", m.group(1).strip())[0]
                t[idioma] = re.sub(r"^\d+\.\s*", "", nom)
        return t or None

    # L'IB: «ib-ai-hl» → {slug de l'apartat: dia}; el títol, de
    # conceptos-apuntes.json, i la unitat, la que té l'apartat a apuntes_orden.
    ib_titol = {c.get("slug"): c.get("titulo") for c in conceptes}
    ib_unitat = {slug: str(u.get("orden", "")).zfill(2)
                 for u in ibu.get("unidades_hl", []) for slug in (u.get("apuntes_orden") or [])}
    ib_per_dia = {}
    ja = {x.get("apunts") for x in out.get("ib-ai", [])}
    for slug, data in (onenote.get("ib-ai-hl") or {}).items():
        url = f"/aula/ib-ai-hl/apuntes/{slug}/"
        if url in ja or not (REPO / url.lstrip("/") / "index.html").is_file():
            continue
        ib_per_dia.setdefault((data, ib_unitat.get(slug)), []).append((slug, url))
    for (data, num), llista in ib_per_dia.items():
        titols = [ib_titol.get(slug) for slug, _ in llista if ib_titol.get(slug)]
        titol = {i: " · ".join(t.get(i) or t.get("es") or "" for t in titols)
                 for i in ("es", "ca", "en")} if titols else None
        out.setdefault("ib-ai", []).append({"data": data, "titol": titol, "unitat": num,
                                            "apunts": llista[0][1], "origen": "onenote"})
    for clau, apartats in onenote.items():
        if clau.startswith("_") or clau == "ib-ai-hl" or not isinstance(apartats, dict):
            continue
        curs, unitat = clau.split("/", 1)
        hub = per_aula.get(curs)
        if not hub:
            continue
        num = next((u["num"] for u in unitats.get(hub, [])
                    if (u.get("apunts") or "").rstrip("/").endswith("/" + unitat)), None)
        ja = {x.get("apunts") for x in out.get(hub, [])}
        per_dia = {}
        for fitxer, data in apartats.items():
            url = f"/aula/{curs}/apuntes/{unitat}/{fitxer}.html"
            if url in ja or not (REPO / url.lstrip("/")).is_file():
                continue
            per_dia.setdefault(data, []).append((fitxer, url))
        for data, llista in per_dia.items():
            llista.sort()
            titols = [titol_apartat(curs, unitat, f) for f, _ in llista]
            titols = [t for t in titols if t]
            titol = {i: " · ".join(t.get(i) or t.get("ca") or t.get("es") or "" for t in titols)
                     for i in ("es", "ca", "en")} if titols else None
            out.setdefault(hub, []).append({"data": data, "titol": titol, "unitat": num,
                                            "apunts": llista[0][1], "origen": "onenote"})
    # Deures, exàmens i entregues (data/agenda.json), amb el número de la unitat.
    try:
        agenda = json.loads((REPO / "data" / "agenda.json").read_text(encoding="utf-8"))
    except Exception:
        agenda = {}
    per_aula["ib-ai-hl"] = "ib-ai"
    res = {}
    for hub, ses in out.items():
        res.setdefault(hub, {})["sessions"] = sorted(ses, key=lambda x: (x["data"], x.get("origen") != "onenote"))
    for curs, ag in agenda.items():
        hub = per_aula.get(curs)
        if not hub or not isinstance(ag, dict):
            continue
        def num_de(carpeta):
            if not carpeta:
                return None
            return next((u["num"] for u in unitats.get(hub, [])
                         if (u.get("apunts") or "").rstrip("/").endswith("/" + carpeta)), None)
        r = res.setdefault(hub, {})
        for k, camp in (("deures", "per"), ("examens", "data"), ("entregues", "data")):
            llista = []
            for x in ag.get(k) or []:
                y = dict(x)
                if y.get("unitat"):
                    y["unitat_num"] = num_de(y["unitat"])
                llista.append(y)
            r[k] = sorted(llista, key=lambda x: (x.get(camp) or x.get("posat") or ""))
        # Avisos destacats (una fitxa per a una guàrdia…): surten a dalt de la
        # vista prèvia de /docencia/ i de l'Inici de la matèria fins a «fins».
        if ag.get("avisos"):
            r["avisos"] = ag["avisos"]
    out = res
    dest = REPO / "assets" / "data" / "docencia-agenda.json"
    dest.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"  ✓ {dest.relative_to(REPO)}")


def main():
    escriu_unitats_docencia()
    for s in all_renderables():
        for lang in LANGS:
            if lang == "es":
                out = REPO / "docencia" / s["code"] / "index.html"
            else:
                out = REPO / lang / "docencia" / s["code"] / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            content = render_ib_hub(s, lang) if s["type"] == "ib" else render_regular_hub(s, lang)
            write_with_retry(out, content)
            print(f"  ✓ {out.relative_to(REPO)}")

    # Post-build: para asignaturas no-IB (CCSS, ESO), el árbol raíz /docencia/<code>/
    # debe servir el contenido catalán (alumnado catalanoparlante). Tomamos el HTML
    # generado en /ca/docencia/<code>/index.html, reescribimos los enlaces internos
    # /ca/... → / (sin prefijo) y lo escribimos sobre /docencia/<code>/index.html.
    import re as _re
    for s in all_renderables():
        if s["type"] == "ib":
            continue
        code = s["code"]
        src = REPO / "ca" / "docencia" / code / "index.html"
        dst = REPO / "docencia" / code / "index.html"
        if not src.exists():
            continue
        html = src.read_text(encoding="utf-8")
        # canonical → la URL raíz
        html = html.replace(
            f'<link rel="canonical" href="https://alexreyes.es/ca/docencia/{code}/">',
            f'<link rel="canonical" href="https://alexreyes.es/docencia/{code}/">',
        )
        # nav links y rutas internas: /ca/... → /...
        # OJO: NO reescribimos /ca/aula/ — esos deben apuntar a la versión catalana de los apuntes
        # (los apuntes en /aula/ raíz están en castellano; en /ca/aula/ está la versión catalana).
        # Como la página /docencia/{code}/ es catalán, los enlaces a apuntes deben mantener /ca/aula/.
        html = html.replace(f'href="/ca/docencia/{code}/', f'href="/docencia/{code}/')
        html = _re.sub(r'href="/ca/(docencia|notas|cv|contacto|doctorado)/"', r'href="/\1/"', html)
        html = html.replace('href="/ca/"', 'href="/"')
        # El selector d'idioma ja surt bé de lang_switch(sense_es=True): CA marcat
        # (porta a l'arrel, que és aquesta pàgina) i ES apagat, perquè no n'hi ha
        # versió en castellà. Abans es marcava ES aquí, sobre una pàgina en català.
        dst.write_text(html, encoding="utf-8")
        print(f"  ✓ {dst.relative_to(REPO)} (post-build: CA→raíz)")


if __name__ == "__main__":
    main()
