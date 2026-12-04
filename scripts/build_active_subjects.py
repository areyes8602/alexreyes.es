#!/usr/bin/env python3
"""Build active subject hubs in 3 languages from a single source.

Generates 12 hub files (4 subjects × 3 languages):
  - 2eso, ccss-1btl, ib-ai/2024-2026, ib-ai/2025-2027

Each subject has its UNITS / CHAPTERS array in the language of instruction.
UI chrome (nav, headings, button labels, descriptions) is translated.

Re-run after editing data/labels to keep all 3 langs in sync.
"""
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
        "doctorado_nav": "Doctorado", "notas_nav": "Notas", "cv_nav": "CV", "contacto_nav": "Contacto",
        "info_cta_h": "Información de la asignatura",
        "privat_h": "Área privada",
        "info_cta_p": "Horario, criterios de evaluación, temario, calendario y material necesario.",
        "year_picker_label": "Curso",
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
        "section_card_apunts": "Apuntes",
        "section_card_fitxes": "Lista de ejercicios",
        "section_card_solucions": "Soluciones",
        "section_card_formulari": "Formulario",
        "section_card_manuscrits": "Apuntes manuscritos",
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
        "doctorado_nav": "Doctorat", "notas_nav": "Notes", "cv_nav": "CV", "contacto_nav": "Contacte",
        "info_cta_h": "Informació de l'assignatura",
        "privat_h": "Àrea privada",
        "info_cta_p": "Horari, criteris d'avaluació, temari, calendari i material necessari.",
        "year_picker_label": "Curs",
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
        "section_card_apunts": "Apunts",
        "section_card_fitxes": "Llista d'exercicis",
        "section_card_solucions": "Solucions",
        "section_card_formulari": "Formulari",
        "section_card_manuscrits": "Apunts manuscrits",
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
        "doctorado_nav": "PhD", "notas_nav": "Notes", "cv_nav": "CV", "contacto_nav": "Contact",
        "info_cta_h": "Subject information",
        "privat_h": "Private area",
        "info_cta_p": "Schedule, assessment criteria, syllabus, calendar and required material.",
        "year_picker_label": "Year",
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
        "section_card_apunts": "Notes",
        "section_card_fitxes": "Exercise list",
        "section_card_solucions": "Solutions",
        "section_card_formulari": "Formula sheet",
        "section_card_manuscrits": "Handwritten notes",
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
    "title": {"es": "Matemàtiques 2n ESO", "ca": "Matemàtiques 2n ESO", "en": "Mathematics 2n ESO"},
    "subtitle": {
        "es": "Grupos A y E &middot; Currículum LOMLOE",
        "ca": "Grups A i E &middot; Currículum LOMLOE",
        "en": "Groups A and E &middot; LOMLOE curriculum",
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
                 "fitxes":"/aula/eso-2/ejercicios/2627-u-fraccions/"},
                {"num":"02","slug":"decimals","title":"Nombres decimals","llibre":"U4",
                 "desc_l":{"ca":"Decimals exactes i periòdics, fracció generatriu, aproximacions.",
                           "es":"Decimales exactos y periódicos, fracción generatriz, aproximaciones.",
                           "en":"Exact and periodic decimals, generating fraction, approximations."},
                 "apunts":"/aula/eso-2/apuntes/2627-u-decimals/"},
                {"num":"03","slug":"probabilitat","title":"Probabilitat","llibre":"U15",
                 "desc_l":{"ca":"Experiments aleatoris, regla de Laplace i probabilitat.",
                           "es":"Experimentos aleatorios, regla de Laplace y probabilidad.",
                           "en":"Random experiments, Laplace's rule and probability."},
                 "apunts":"/aula/eso-2/apuntes/2627-u-probabilitat/"},
                {"num":"04","slug":"proporcionalitat","title":"Proporcionalitat","llibre":"U5",
                 "desc_l":{"ca":"Magnituds proporcionals, regla de tres i percentatges.",
                           "es":"Magnitudes proporcionales, regla de tres y porcentajes.",
                           "en":"Proportional magnitudes, rule of three and percentages."},
                 "apunts":"/aula/eso-2/apuntes/2627-u-proporcionalitat/",
                 "manuscrits":"/aula/eso-2/manuscrits/2627-u-proporcionalitat/"},
                {"num":"05","slug":"algebra","title":"Llenguatge algebraic","llibre":"U6",
                 "desc_l":{"ca":"Expressions algebraiques, monomis i polinomis.",
                           "es":"Expresiones algebraicas, monomios y polinomios.",
                           "en":"Algebraic expressions, monomials and polynomials."}},
                {"num":"06","slug":"equacions","title":"Equacions i sistemes","llibre":"U7",
                 "desc_l":{"ca":"Equacions de 1r grau, sistemes 2×2 i resolució de problemes.",
                           "es":"Ecuaciones de 1er grado, sistemas 2×2 y resolución de problemas.",
                           "en":"1st degree equations, 2×2 systems and problem solving."}},
                {"num":"07","slug":"funcions","title":"Funcions i funcions elementals","llibre":"U8–U9",
                 "desc_l":{"ca":"Concepte de funció, funció lineal, afí, quadràtica i de proporcionalitat inversa.",
                           "es":"Concepto de función, función lineal, afín, cuadrática y de proporcionalidad inversa.",
                           "en":"Function concept, linear, affine, quadratic and inverse proportionality functions."}},
                {"num":"08","slug":"pitagores","title":"Pitàgores","llibre":"U10",
                 "desc_l":{"ca":"Teorema de Pitàgores i les seves aplicacions.",
                           "es":"Teorema de Pitágoras y sus aplicaciones.",
                           "en":"Pythagorean theorem and its applications."}},
                {"num":"09","slug":"poliedres","title":"Poliedres","llibre":"U12",
                 "desc_l":{"ca":"Prismes, piràmides, àrees i volums.",
                           "es":"Prismas, pirámides, áreas y volúmenes.",
                           "en":"Prisms, pyramids, areas and volumes."}},
                {"num":"10","slug":"cossos-revolucio","title":"Cossos de revolució","llibre":"U13",
                 "desc_l":{"ca":"Cilindre, con i esfera. Àrees i volums.",
                           "es":"Cilindro, cono y esfera. Áreas y volúmenes.",
                           "en":"Cylinder, cone and sphere. Areas and volumes."}},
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
    "type": "regular",
    "lang_taught": "ca",
    "title": {"es": "Matemàtiques 3r ESO", "ca": "Matemàtiques 3r ESO", "en": "Mathematics 3r ESO"},
    "subtitle": {
        "es": "Grupo C &middot; Currículum LOMLOE",
        "ca": "Grup C &middot; Currículum LOMLOE",
        "en": "Group C &middot; LOMLOE curriculum",
    },
    "section_label": "ESO",
    "tag_year": "2026–27",
    "info_grid": [
        {"label_key": "year_picker_label", "value": "3r ESO"},
        {"label": {"es": "Grupo", "ca": "Grup", "en": "Group"}, "value": "C"},
        {"label": {"es": "Idioma", "ca": "Idioma", "en": "Language"}, "value": {"es":"Català","ca":"Català","en":"Catalan"}, "small": True},
        {"label": {"es": "Unidades", "ca": "Unitats", "en": "Units"}, "value": "—"},
    ],
    "year_current": "2026–27",
    "materia_filter": "eso-3",
    "units": [
                # Els reptes de començament de curs són un repàs, no una unitat del
                # temari: van com a 00 perquè la unitat 1 és la de nombres racionals.
                {"num":"00","slug":"reptes","title":"Reptes matemàtics",
                 "desc_l":{"ca":"Revisem 2n d'ESO amb problemes de context: superfícies, volums, litres, percentatges i equacions.",
                           "es":"Repasamos 2.º de ESO con problemas de contexto: superficies, volúmenes, litros, porcentajes y ecuaciones.",
                           "en":"Revising 2n ESO through real-context problems: areas, volumes, litres, percentages and equations."},
                 "apunts":"/aula/eso-3/apuntes/2627-u-reptes/",
                 "fitxes":"/aula/eso-3/ejercicios/2627-u-reptes/"},
                {"num":"01","slug":"nombres-racionals","title":"Nombres racionals",
                 "desc_l":{"ca":"Conjunts numèrics, fraccions i la seva representació a la recta, i nombres decimals exactes i periòdics.",
                           "es":"Conjuntos numéricos, fracciones y su representación en la recta, y números decimales exactos y periódicos.",
                           "en":"Number sets, fractions and how to place them on the number line, and terminating and recurring decimals."},
                 "apunts":"/aula/eso-3/apuntes/2627-u-nombres-racionals/"},
                {"num":"02","slug":"polinomis","title":"Polinomis",
                 "desc_l":{"ca":"Monomis i polinomis, suma, resta, multiplicació i divisió, i productes notables.",
                           "es":"Monomios y polinomios, suma, resta, multiplicación y división, y productos notables.",
                           "en":"Monomials and polynomials, addition, subtraction, multiplication and division, and special products."},
                 "apunts":"/aula/eso-3/apuntes/2627-u-polinomis/"},
    ],
    "archived_years": [],
}

# 4t ESO — language of instruction: Catalan
SUBJ_4ESO = {
    "code": "eso-4",
    "type": "regular",
    "lang_taught": "ca",
    "title": {"es": "Matemàtiques 4t ESO", "ca": "Matemàtiques 4t ESO", "en": "Mathematics 4t ESO"},
    "subtitle": {
        "es": "Grupo D &middot; Currículum LOMLOE",
        "ca": "Grup D &middot; Currículum LOMLOE",
        "en": "Group D &middot; LOMLOE curriculum",
    },
    "section_label": "ESO",
    "tag_year": "2026–27",
    "info_grid": [
        {"label_key": "year_picker_label", "value": "4t ESO"},
        {"label": {"es": "Grupo", "ca": "Grup", "en": "Group"}, "value": "D"},
        {"label": {"es": "Idioma", "ca": "Idioma", "en": "Language"}, "value": {"es":"Català","ca":"Català","en":"Catalan"}, "small": True},
        {"label": {"es": "Unidades", "ca": "Unitats", "en": "Units"}, "value": "—"},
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
                 "manuscrits":"/aula/eso-4/manuscrits/2627-u-polinomis/"},
    ],
    "archived_years": [],
}

# 1r BTL MACS — language of instruction: Spanish
SUBJ_1BTL = {
    "code": "ccss-1btl",
    "type": "regular",
    "lang_taught": "es",
    "title": {"es": "Mat. Aplicadas a las CCSS", "ca": "Mat. Aplicades a les CCSS", "en": "Applied Maths for Social Sciences"},
    "subtitle": {
        "es": "1&ordm; de Bachillerato &middot; Currículum LOMLOE",
        "ca": "1r de Batxillerat &middot; Currículum LOMLOE",
        "en": "1st year Bachillerato &middot; LOMLOE curriculum",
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
    # Avís temporal (es mostra mentre `new Date() < expire_iso`).
    # `expire_iso` és en hora local del navegador (sense Z), així que l'avís
    # desapareix automàticament a les 00:00 del dia indicat (hora de Barcelona).
    "notice": {
        "text": {
            "es": "📌 <strong>Aviso:</strong> el <strong>22 de mayo de 2026 a las 23:59</strong> es la fecha límite para entregar el trabajo de Estadística al Teams de la asignatura.",
            "ca": "📌 <strong>Avís:</strong> el <strong>22 de maig de 2026 a les 23:59</strong> és la data límit per entregar el treball d'Estadística al Teams de l'assignatura.",
            "en": "📌 <strong>Notice:</strong> <strong>22 May 2026 at 23:59</strong> is the deadline to submit the Statistics project on the subject's Teams.",
        },
        "expire_iso": "2026-05-23T00:00:00",
    },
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
                {"num":"04","slug":"funcions","title":"Funcions",
                 "desc_l":{"ca":"Concepte de funció, domini i recorregut.",
                           "es":"Concepto de función, dominio y recorrido.",
                           "en":"The idea of a function, domain and range."},
                 "apunts":"/aula/ccss-1btl/apuntes/2627-u-funcions/",
                 "manuscrits":"/aula/ccss-1btl/manuscrits/2627-u-funcions/"},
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


SUBJECTS = [SUBJ_2ESO, SUBJ_3ESO, SUBJ_4ESO, SUBJ_1BTL, SUBJ_IBAI_2426, SUBJ_IBAI_2527]


# ─── Rendering helpers ───────────────────────────────────────────
def lang_prefix(lang):
    return "" if lang == "es" else f"/{lang}"


def lang_switch(lang, code):
    parts = []
    for l in ("es", "ca", "en"):
        href = f"/docencia/{code}/" if l == "es" else f"/{l}/docencia/{code}/"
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


def nav_html(lang, code):
    return f"""<nav>
  <div class="nav-inner">
    <a href="{lang_prefix(lang)}/" class="nav-brand">alexreyes.es</a>
    <div class="nav-links">{nav_block(lang)}</div>
    <div class="nav-right">
      <div class="lang-sw">{lang_switch(lang, code)}</div>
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
      <span>Barcelona &middot; &copy; 2026 Àlex Reyes &middot; <a href="/assets/NOTICES.txt" style="color:inherit">Licencias</a></span>
    </div>
  </div>
</footer>"""


# ─── Render: regular subject hub (2eso, ccss-1btl) ───────────────
def year_picker_html(s, lang, L):
    """Selector de curso: el vivo primero, luego los archivados (más reciente antes).

    Se renderiza igual para la página viva y para la de un año archivado; sólo
    cambia cuál lleva la clase `active`.
    """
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
    return f"""    <details class="year-picker">
      <summary>📅 {L['year_picker_label']} {viewing}</summary>
      <div class="year-menu">{items}{empty}
      </div>
    </details>
"""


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


def render_regular_hub(s, lang):
    L = LABELS[lang]
    code = s["code"]
    title = picker_lang_value(s["title"], lang)
    subtitle = picker_lang_value(s["subtitle"], lang)
    # Botón al área privada, junto al título y solo si la asignatura la tiene.
    # El contenido no está aquí: vive tras el gate de functions/<zona>/. Mismo
    # markup que en build_archived_subjects.py, para que se vean iguales.
    titol_html = f'<h1 style="margin:0.3rem 0 0.6rem">{title}</h1>'
    if s.get("privat_url"):
        titol_html = (
            '<div style="display:flex;align-items:center;justify-content:space-between;'
            'gap:1rem;flex-wrap:wrap;margin:0.3rem 0 0.6rem">'
            f'<h1 style="margin:0">{title}</h1>'
            f'<a href="{s["privat_url"]}" class="btn btn-secondary" rel="nofollow" '
            'style="flex:none;text-decoration:none">'
            f'<span aria-hidden="true">\U0001F512</span>{L["privat_h"]}</a></div>'
        )
    section_label = picker_lang_value(s["section_label"], lang)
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
    year_picker = year_picker_html(s, lang, L)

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
                       f'<span aria-hidden="true">🗄️</span><span style="font-size:.92rem;'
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
{nav_html(lang, code)}

<main>
  <div class="container ample" style="padding-top:2.2rem;padding-bottom:5rem">

    <div class="breadcrumb">{breadcrumb}</div>

{archived_banner}{year_picker}    <div class="page-header">
      <div style="display:flex;align-items:center;gap:0.6rem;margin-bottom:0.6rem;flex-wrap:wrap">
        <span class="section-label">{section_label}</span>
        <span class="tag tag-orange">{s['tag_year']}</span>
      </div>
      {titol_html}
      <p style="font-size:0.98rem;color:var(--text-soft)">{subtitle}</p>
    </div>
{notice_html}
    <div class="info-grid">
      {info_grid}
    </div>

    <a href="{info_url}" class="info-cta">
      <span class="info-cta-icon">📋</span>
      <div class="info-cta-body">
        <h3>{L['info_cta_h']}</h3>
        <p>{L['info_cta_p']}</p>
      </div>
      <span class="info-cta-arrow">→</span>
    </a>

    <div class="arx" id="arx">
      <div class="arx-l" id="arx-l" role="navigation" aria-label="{L['units_h2_regular']}">{units_empty}</div>
      <section class="arx-p" id="arx-p" aria-live="polite"></section>
    </div>

  </div>
</main>

{footer_html(L)}

<script>
function toggleMenu(){{document.querySelector("nav").classList.toggle("open");}}
function toggleTheme(){{var h=document.documentElement,n=h.getAttribute('data-theme')==='dark'?'light':'dark';h.setAttribute('data-theme',n);localStorage.setItem('theme',n);}}
function toggleChapter(h){{h.parentElement.classList.toggle('open');}}

const UNITS = {units_json};
const MATERIA = {json.dumps(s['materia_filter'])};
// Curs d'aquesta pàgina, en el format de l'etiqueta del banc. Els exàmens
// s'enganxen a la unitat pel seu NÚMERO, i els números canvien d'un curs a
// l'altre: sense aquest filtre, un examen de la 09 de l'any passat sortiria
// aquest any sota la unitat que ara porta el número 09, que és una altra.
const CURS = {curs_tag_json};
const MONTHS = {months_js};
const LANG = {json.dumps(lang)};
const LABELS_JS = {json.dumps({k: L[k] for k in ['exam_questions','exam_question','exam_points','exam_btn_pdf','exam_btn_html','no_exams_unit','exams_unit_title','globals_empty','globals_load_error','section_card_apunts','section_card_fitxes','section_card_solucions','section_card_formulari','section_card_manuscrits','unit_meta_book','unit_meta_dates','unit_meta_trim','examens_count_one','examens_count_many','trimestre_tag','summary_exams_label','summary_fitxes_label','summary_apunts_label','summary_yes','summary_no','arx_g_units','arx_g_eval','arx_back','arx_apunts_h','arx_material_h','arx_now','arx_globals_sub','arx_no_apunts','arx_n_apunts','globals_h2','globals_help','units_h2_regular']}, ensure_ascii=False)};

function unitNumOf(colId) {{ const m=(colId||'').match(/-u(\\d{{1,2}})\\b/); return m ? m[1].padStart(2,'0') : null; }}
function isGlobal(colId) {{ if(!colId) return false; if(unitNumOf(colId)) return false; return /-g\\d+\\b|-final\\b|-rec\\b|-simulacre\\b/.test(colId); }}
function fmtFecha(iso) {{ if(!iso) return ''; const [y,m,d]=iso.split('-'); return `${{parseInt(d,10)}} ${{MONTHS[parseInt(m,10)-1]}} ${{y}}`; }}
function escHtml(s) {{ return String(s||'').replace(/[&<>"']/g, c => ({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[c])); }}
// ─── L'ARXIU: l'índex de les unitats a l'esquerra i, a la dreta, la que s'ha triat ──
// (el mateix patró que l'arxivador d'Aunova). L'adreça porta la unitat (#u04)
// per poder-hi tornar i enllaçar-la; d'entrada s'obre la que toca ara.
const EST = {{ byUnit: {{}}, globals: [], apunts: null, examsOk: null }};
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

function renderExamCard(col, ejs) {{
  const ptos = ejs.reduce((s,e) => s + (e.puntuacion||0), 0);
  const npreg = ejs.length;
  const pdfBtn = col.pdf_enunciados ? `<a class="exam-card-btn pdf" href="${{escHtml(col.pdf_enunciados)}}" target="_blank" rel="noopener" title="${{LABELS_JS.exam_btn_pdf}}">📄 ${{LABELS_JS.exam_btn_pdf}}</a>` : '';
  const idxBtn = col.url_index ? `<a class="exam-card-btn html" href="${{escHtml(col.url_index)}}">📋 ${{LABELS_JS.exam_btn_html}}</a>` : '';
  return `<article class="exam-card"><div class="exam-card-head"><span class="exam-card-date">${{escHtml(fmtFecha(col.fecha))}}</span>${{col.grupo?`<span class="tag tag-orange" style="font-size:0.7rem">${{escHtml(col.grupo)}}</span>`:''}}</div><h3 class="exam-card-title">${{escHtml(col.titulo||col.id)}}</h3><p class="exam-card-meta">${{npreg}} ${{npreg===1?LABELS_JS.exam_question:LABELS_JS.exam_questions}} &middot; ${{ptos}} ${{LABELS_JS.exam_points}}</p><div class="exam-card-actions">${{idxBtn}}${{pdfBtn}}</div></article>`;
}}
function buildSectionCard(href, icon, label) {{
  if (href) return `<a href="${{href}}" class="chapter-section available" style="text-decoration:none"><span>${{icon}}</span><span>${{label}}</span></a>`;
  return `<div class="chapter-section empty"><span>${{icon}}</span><span>${{label}}</span></div>`;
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

function pintaIndex(triat) {{
  const nav = document.getElementById('arx-l');
  if (!UNITS.length) return;
  const ambTrim = UNITS.some(u => u.trimestre);
  let html = '', grup = null;
  if (!ambTrim) html += `<div class="arx-g">${{LABELS_JS.arx_g_units}}</div>`;
  for (const u of UNITS) {{
    if (ambTrim && u.trimestre !== grup) {{ grup = u.trimestre; html += `<div class="arx-g">${{escHtml(etiquetaTrim(grup||''))}}</div>`; }}
    const ap = apuntsDe(u);
    const nEx = (EST.byUnit[u.num]||[]).length;
    const sub = [u.llibre ? `📖 ${{escHtml(u.llibre)}}` : '', u.inici ? `${{escHtml(u.inici)}} → ${{escHtml(u.final||'')}}` : ''].filter(Boolean).join(' · ');
    const n = ap && ap.length ? `<span class="arx-n" title="${{ap.length}} ${{LABELS_JS.arx_n_apunts}}">${{ap.length}}</span>` : '';
    const ara = u.num === ARA ? `<span class="arx-ara">${{LABELS_JS.arx_now}}</span>` : '';
    const buida = !(u.apunts || u.manuscrits || u.fitxes || nEx) ? ' buida' : '';
    html += `<a class="arx-i${{'u'+u.num===triat?' on':''}}${{buida}}" href="#u${{u.num}}" data-id="u${{u.num}}"><span class="arx-it"><span class="arx-num">${{u.num}}</span><span class="arx-tt">${{escHtml(u.title)}}</span>${{ara}}${{n}}</span>${{sub?`<span class="arx-is">${{sub}}</span>`:''}}</a>`;
  }}
  const nG = EST.examsOk ? EST.globals.length : '';
  html += `<div class="arx-g">${{LABELS_JS.arx_g_eval}}</div><a class="arx-i${{triat==='globals'?' on':''}}" href="#globals" data-id="globals"><span class="arx-it"><span class="arx-tt">${{LABELS_JS.globals_h2}}</span>${{nG!==''?`<span class="arx-n">${{nG}}</span>`:''}}</span><span class="arx-is">${{LABELS_JS.arx_globals_sub}}</span></a>`;
  nav.innerHTML = html;
}}

function pintaUnitat(u) {{
  const exs = (EST.byUnit[u.num]||[]).slice().sort((a,b) => (a.col.fecha||'').localeCompare(b.col.fecha||''));
  const meta = (u.llibre || u.inici || u.trimestre) ? `<div class="unit-meta">${{u.llibre?`<span>📖 ${{LABELS_JS.unit_meta_book}} ${{escHtml(u.llibre)}}</span>`:''}}${{u.inici?`<span>📅 ${{escHtml(u.inici)}} → ${{escHtml(u.final||'')}}</span>`:''}}${{u.trimestre?`<span>🎯 ${{escHtml(etiquetaTrim(u.trimestre))}}</span>`:''}}</div>` : '';
  const seccions = [
    buildSectionCard(u.apunts, '📄', LABELS_JS.section_card_apunts),
    buildSectionCard(u.fitxes, '📝', LABELS_JS.section_card_fitxes),
    buildSectionCard(u.solucions, '✅', LABELS_JS.section_card_solucions),
    u.formulari ? buildSectionCard(u.formulari, '📐', LABELS_JS.section_card_formulari) : '',
    u.manuscrits ? buildSectionCard(u.manuscrits, '✍️', LABELS_JS.section_card_manuscrits) : '',
  ].join('');
  const ap = apuntsDe(u);
  let apHtml = '';
  if (u.apunts) {{
    if (ap === null) apHtml = `<p class="arx-buit">…</p>`;
    else if (!ap.length) apHtml = `<p class="arx-buit">${{LABELS_JS.arx_no_apunts}}</p>`;
    else apHtml = `<ol class="arx-llista">${{ap.map(a => `<li><a href="${{escHtml(a.url)}}"><span class="arx-num">${{escHtml(a.num||'')}}</span><span>${{escHtml(a.titol)}}</span><span class="arx-fl">→</span></a></li>`).join('')}}</ol>`;
  }} else apHtml = `<p class="arx-buit">${{LABELS_JS.arx_no_apunts}}</p>`;
  const exHtml = EST.examsOk === null ? '' : (exs.length
    ? `<div class="exam-list">${{exs.map(({{col,ejs}}) => renderExamCard(col, ejs)).join('')}}</div>`
    : `<p class="arx-buit">${{LABELS_JS.no_exams_unit}}</p>`);
  return `<div class="arx-pag">
    <button class="arx-torna" type="button" onclick="surt()">${{LABELS_JS.arx_back}}</button>
    <div class="arx-cap"><span class="arx-capn">${{u.num}}</span><h2>${{escHtml(u.title)}}</h2></div>
    ${{meta}}<p class="arx-desc">${{escHtml(u.desc||'')}}</p>
    <h3 class="arx-h3">${{LABELS_JS.arx_material_h}}</h3>
    <div class="chapter-sections">${{seccions}}</div>
    <h3 class="arx-h3">${{LABELS_JS.arx_apunts_h}}${{ap && ap.length ? ` <span class="arx-comp">${{ap.length}}</span>` : ''}}</h3>
    ${{apHtml}}
    <h3 class="arx-h3">${{LABELS_JS.exams_unit_title}}${{exs.length ? ` <span class="arx-comp">${{exs.length}}</span>` : ''}}</h3>
    ${{exHtml}}
  </div>`;
}}

function pintaGlobals() {{
  const gs = EST.globals.slice().sort((a,b) => (a.col.fecha||'').localeCompare(b.col.fecha||''));
  let cos;
  if (EST.examsOk === false) cos = `<p class="arx-buit">${{LABELS_JS.globals_load_error}}</p>`;
  else if (EST.examsOk === null) cos = `<p class="arx-buit">…</p>`;
  else if (!gs.length) cos = `<p class="arx-buit">${{LABELS_JS.globals_empty}}</p>`;
  else cos = `<div class="exam-list">${{gs.map(({{col,ejs}}) => renderExamCard(col, ejs)).join('')}}</div>`;
  return `<div class="arx-pag">
    <button class="arx-torna" type="button" onclick="surt()">${{LABELS_JS.arx_back}}</button>
    <div class="arx-cap"><h2>${{LABELS_JS.globals_h2}}</h2></div>
    <p class="arx-desc">${{LABELS_JS.globals_help}}</p>
    ${{cos}}
  </div>`;
}}

function triat() {{
  const h = decodeURIComponent(location.hash.slice(1));
  if (h === 'globals') return h;
  if (/^u\\d+$/.test(h) && UNITS.some(u => 'u'+u.num === h)) return h;
  return ARA ? 'u' + ARA : 'globals';
}}
function pinta() {{
  if (!UNITS.length && !EST.examsOk) {{ /* curs sense temari: queda l'avís buit */ }}
  const id = triat();
  pintaIndex(id);
  const u = UNITS.find(x => 'u'+x.num === id);
  document.getElementById('arx-p').innerHTML = u ? pintaUnitat(u) : pintaGlobals();
}}
function surt() {{
  document.getElementById('arx').classList.remove('dins');
  history.replaceState(null, '', location.pathname + location.search);
  document.getElementById('arx').scrollIntoView({{ block: 'start' }});
}}
document.getElementById('arx-l').addEventListener('click', ev => {{
  const a = ev.target.closest('.arx-i');
  if (!a) return;
  ev.preventDefault();
  history.replaceState(null, '', '#' + a.dataset.id);
  document.getElementById('arx').classList.add('dins');
  pinta();
  if (window.matchMedia('(max-width: 760px)').matches) document.getElementById('arx').scrollIntoView({{ block: 'start' }});
}});
window.addEventListener('hashchange', pinta);
if (location.hash) document.getElementById('arx').classList.add('dins');
pinta();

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
      if (CURS && (!e.tags || e.tags.curso_academico !== CURS)) continue;
      // Només els exàmens: les pràctiques i els exercicis de classe es llisten a /aula/<materia>/apuntes/
      if (c.tipo && c.tipo !== 'examen') continue;
      if (!cols.has(c.id)) cols.set(c.id, {{ col: c, ejs: [] }});
      cols.get(c.id).ejs.push(e);
    }}
    for (const entry of cols.values()) {{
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
        f'<a href="{lang_prefix(lang)}/docencia/ib-ai/">IB Mathematics AI</a>'
        f'<span class="sep">/</span>'
        f'<span class="current">{title}</span>'
    )

    info_grid = info_grid_html(s["info_grid"], lang)
    months_js = json.dumps(MONTHS[lang])

    # Promoción ya examinada: el mismo aviso que los cursos archivados de ESO y
    # bachillerato. La promoción no se borra —sus apuntes y exámenes siguen
    # sirviendo— pero quien entre tiene que saber que ya no se toca.
    archived_banner = ("" if not s.get("archived") else
                       f'    <aside class="curso-banner" role="status" style="display:flex;'
                       f'gap:.75rem;align-items:flex-start;padding:.85rem 1rem;margin-bottom:1.25rem;'
                       f'border:1px solid var(--border);border-left:3px solid #6b7280;'
                       f'border-radius:var(--radius-sm,6px);background:var(--bg-subtle)">'
                       f'<span aria-hidden="true">\U0001F5C4\uFE0F</span><span style="font-size:.92rem;'
                       f'color:var(--text-soft)">{L["archived_year_notice"]}</span></aside>\n')

    return f"""{head_block(L, title, subtitle, code)}
<body>
{nav_html(lang, code)}

<main>
  <div class="container" style="padding-top:3rem;padding-bottom:6rem">

    <div class="breadcrumb">{breadcrumb}</div>

{archived_banner}
    <div class="page-header">
      <div style="display:flex;align-items:center;gap:0.6rem;margin-bottom:0.6rem;flex-wrap:wrap">
        <span class="section-label">{s['section_label']}</span>
        <span class="level-badge level-hl">HL</span>
        <span class="level-badge level-sl">SL</span>
        <span class="tag tag-orange">{s['tag_year']}</span>
      </div>
      <h1 style="margin:0.3rem 0 0.6rem">{title}</h1>
      <p style="font-size:0.98rem;color:var(--text-soft)">{subtitle}</p>
    </div>

    <div class="info-grid">
      {info_grid}
    </div>

    <a href="{info_url}" class="info-cta">
      <span class="info-cta-icon">📋</span>
      <div class="info-cta-body">
        <h3>{L['info_cta_h']}</h3>
        <p>{L['info_cta_p']}</p>
      </div>
      <span class="info-cta-arrow">→</span>
    </a>

    <!-- ━━━ Eje 1: UNIDADES DIDÁCTICAS (pedagógicas, propias) ━━━ -->
    <h2 style="font-size:1.1rem;margin:2.5rem 0 0.4rem">{L['ib_units_h2']}</h2>
    <p style="color:var(--text-soft);font-size:0.92rem;margin-bottom:1rem">{L['ib_units_help']}</p>

    <div class="promo-tabs">
      <button class="promo-tab active" onclick="showNivel('hl', this)">{L['promo_tab_hl']}</button>
      <button class="promo-tab" onclick="showNivel('sl', this)">{L['promo_tab_sl']}</button>
    </div>

    <div id="nivel-hl" class="promo-panel active">
      <div class="chapter-list" id="unidades-hl"></div>
    </div>

    <div id="nivel-sl" class="promo-panel">
      <p style="color:var(--text-soft);font-size:0.92rem;margin-bottom:1rem">{L['promo_sl_intro']}</p>
      <div class="chapter-list" id="unidades-sl"></div>
    </div>

    <!-- ━━━ Eje 2: SYLLABUS IB (referencia, colapsado) ━━━ -->
    <details class="syllabus-section" style="margin-top:2.5rem">
      <summary style="cursor:pointer;font-size:1.1rem;font-weight:600;padding:0.5rem 0;color:var(--text)">
        📚 {L['ib_blocks_h2']}
      </summary>
      <p style="color:var(--text-soft);font-size:0.92rem;margin:0.6rem 0 1rem">{L['ib_blocks_help']}</p>
      <div class="bloque-list" id="bloques-hl"></div>
    </details>

    <section style="margin-top:3rem">
      <div style="display:flex;align-items:baseline;gap:0.6rem;flex-wrap:wrap;margin-bottom:0.4rem">
        <h2 style="font-size:1.2rem;margin:0">{L['exams_h2']}</h2>
        <span class="tag tag-gray" id="exams-count" style="font-size:0.7rem">{L['globals_loading']}</span>
      </div>
      <p style="color:var(--text-soft);font-size:0.92rem;margin-bottom:1rem">{L['exams_help']}</p>
      <div id="exams-list" class="exam-list"></div>
    </section>

  </div>
  <aside class="ibo-disclaimer">
    <p><strong>Aviso · Notice:</strong> Este material ha sido desarrollado de forma independiente y no está aprobado, patrocinado ni endorsado por la International Baccalaureate Organization. <em>This work has been developed independently from and is not endorsed by the International Baccalaureate Organization.</em></p>
    <p class="ibo-disclaimer-marks">"International Baccalaureate®", "IB Diploma Programme®", "Bachillerato Internacional®" y "IB®" son marcas registradas de la International Baccalaureate Organization.</p>
  </aside>
</main>

{footer_html(L)}

<script>
const TEMAS = {temas_json};
const UNIDADES_HL = {unidades_hl_json};
const UNIDADES_SL = {unidades_sl_json};
const TRIMESTRES = {trimestres_json};
const UNIDAD_ACTUAL = {unidad_actual_json};
const PROMO = {json.dumps(promo)};
const MONTHS = {months_js};
const LABELS_JS = {json.dumps({k: L[k] for k in ['exam_questions','exam_question','exam_points','exam_btn_pdf','exam_btn_html','globals_empty','globals_load_error','examens_count_one','examens_count_many','subtema_empty','subtema_with_content','section_card_apunts','section_card_fitxes','section_card_solucions','section_card_extra','section_card_examen','unidad_empty','unidad_covers','meta_concepto','meta_conceptos','meta_ejercicio','meta_ejercicios']}, ensure_ascii=False)};

function fmtFecha(iso) {{ if(!iso) return ''; const [y,m,d]=iso.split('-'); return `${{parseInt(d,10)}} ${{MONTHS[parseInt(m,10)-1]}} ${{y}}`; }}
function escHtml(s) {{ return String(s||'').replace(/[&<>"']/g, c => ({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[c])); }}
function renderExamCard(col, ejs) {{
  const ptos = ejs.reduce((s,e) => s + (e.puntuacion||0), 0);
  const npreg = ejs.length;
  const pdfBtn = col.pdf_enunciados ? `<a class="exam-card-btn pdf" href="${{escHtml(col.pdf_enunciados)}}" target="_blank" rel="noopener" title="${{LABELS_JS.exam_btn_pdf}}">📄 ${{LABELS_JS.exam_btn_pdf}}</a>` : '';
  const idxBtn = col.url_index ? `<a class="exam-card-btn html" href="${{escHtml(col.url_index)}}">📋 ${{LABELS_JS.exam_btn_html}}</a>` : '';
  return `<article class="exam-card"><div class="exam-card-head"><span class="exam-card-date">${{escHtml(fmtFecha(col.fecha))}}</span>${{col.grupo?`<span class="tag tag-orange" style="font-size:0.7rem">${{escHtml(col.grupo)}}</span>`:''}}</div><h3 class="exam-card-title">${{escHtml(col.titulo||col.id)}}</h3><p class="exam-card-meta">${{npreg}} ${{npreg===1?LABELS_JS.exam_question:LABELS_JS.exam_questions}} &middot; ${{ptos}} ${{LABELS_JS.exam_points}}</p><div class="exam-card-actions">${{idxBtn}}${{pdfBtn}}</div></article>`;
}}

// Card de sección dentro de un subtema (apuntes/ejercicios/soluciones/materiales)
function buildSectionCard(href, icon, label) {{
  if (href) return `<a href="${{href}}" class="chapter-section available" style="text-decoration:none"><span>${{icon}}</span><span>${{label}}</span></a>`;
  return `<div class="chapter-section empty"><span>${{icon}}</span><span>${{label}}</span></div>`;
}}

// Subtema (NM o TANS) — link a /aula/ib-ai-hl/syllabus/#<slug>
function buildSubtema(sub, conceptosConContenido) {{
  const tieneContenido = conceptosConContenido.has(sub.code);
  const url = `{lang_prefix(lang)}/aula/ib-ai-hl/syllabus/#${{sub.slug}}`;
  const nivelClass = `subtema-nivel-${{sub.nivel.toLowerCase()}}`;
  const statusBadge = tieneContenido
    ? `<span class="tag tag-green" style="font-size:0.62rem;margin-left:auto">●</span>`
    : `<span class="tag tag-gray" style="font-size:0.62rem;margin-left:auto;opacity:0.5">○</span>`;
  return `<a href="${{url}}" class="subtema-link ${{nivelClass}}"><span class="chapter-num subtema-num">${{escHtml(sub.code)}}</span><span class="chapter-title">${{escHtml(sub.title)}}</span>${{statusBadge}}<span class="chapter-arrow">→</span></a>`;
}}

// Calcula apuntes, fichas y exámenes asociados a una unidad por solapamiento
// de tags concepto_iba. Devuelve URLs y conteos por tipo.
function getUnidadResources(u, ctx) {{
  const unidadTags = u.tags_iba || [];
  // Apuntes: enlace a la página intermedia /apuntes/#u02-... (índice de conceptos
  // de la unidad, mismo patrón que CCSS donde Apuntes lleva a un índice y no al
  // primer subapunte directo). Solo si hay ≥1 concepto con apuntes propios.
  let apuntesHref = null;
  let apuntesCount = 0;
  for (const c of (ctx.conceptosApuntes || [])) {{
    if (!unidadTags.includes(c.code)) continue;
    if (c.unidades && !c.unidades.includes(u.id)) continue;
    apuntesCount++;
  }}
  if (apuntesCount > 0) {{
    apuntesHref = `{lang_prefix(lang)}/aula/ib-ai-hl/apuntes/#${{u.id}}`;
  }}
  // Ejercicios (fichas) y exámenes
  const fichasMap = {{}};
  const examenesArr = [];
  // Examen de la unidad: la colección lo declara en unidades_implicadas con el
  // id de la unidad, y solo cuenta el de la promoción que se está mirando.
  const examenes = {{}};
  for (const e of (ctx.allEjs || [])) {{
    const c = e.coleccion || {{}};
    if (c.tipo === 'examen' && c.promocion === PROMO && (c.unidades_implicadas || []).includes(u.id)) {{
      examenes[c.id] = c;
    }}
  }}
  const examenesUnidad = Object.values(examenes).sort((a, b) => (a.fecha || '').localeCompare(b.fecha || ''));
  const examenHref = examenesUnidad[0] ? `{lang_prefix(lang)}${{examenesUnidad[0].url_index}}` : null;
  for (const e of (ctx.allEjs || [])) {{
    const ejTags = (e.tags && e.tags.concepto_iba) || [];
    if (!unidadTags.some(t => ejTags.includes(t))) continue;
    const tipo = e.coleccion && e.coleccion.tipo;
    if (tipo === 'ficha') {{
      const id = e.coleccion.id;
      if (!fichasMap[id]) fichasMap[id] = {{ id, titulo: e.coleccion.titulo, url: e.coleccion.url_index, count: 0 }};
      fichasMap[id].count++;
    }}
  }}
  const fichas = Object.values(fichasMap);
  const ejerciciosHref = fichas[0] ? fichas[0].url : null;
  const ejerciciosCount = fichas.reduce((acc, f) => acc + f.count, 0);
  return {{
    apuntesHref, apuntesCount,
    ejerciciosHref, ejerciciosCount,
    examenHref,
  }};
}}

// Section card con icono + label + opcionalmente meta. Igual al patrón CCSS.
function buildIBSectionCard(href, icon, label, meta) {{
  const metaHtml = meta ? `<span class="chapter-section-meta">${{escHtml(meta)}}</span>` : '';
  if (href) return `<a href="${{escHtml(href)}}" class="chapter-section available" style="text-decoration:none"><span>${{icon}}</span><span>${{escHtml(label)}}</span>${{metaHtml}}</a>`;
  return `<div class="chapter-section empty"><span>${{icon}}</span><span>${{escHtml(label)}}</span></div>`;
}}

// Unidad didáctica (eje pedagógico) — chapter-item plegable con sus 3 section cards
// nivel: 'hl' o 'sl'. Las listas son independientes (HL y SL son currículos distintos).
function buildUnidad(u, nivel, ctx) {{
  const isSL = nivel === 'sl';
  const res = getUnidadResources(u, ctx || {{conceptosApuntes:[], allEjs:[]}});
  const tagsBadges = (u.tags_iba || []).map(t => {{
    const cls = t.startsWith('TANS') ? 'subtema-nivel-hl' : 'subtema-nivel-nm';
    const slug = t.replace(/\\s|\\./g, '-');
    return `<a href="{lang_prefix(lang)}/aula/ib-ai-hl/syllabus/#${{slug}}" class="unidad-tag ${{cls}}">${{escHtml(t)}}</a>`;
  }}).join(' ');
  const intro = u.intro ? `<p class="unidad-intro">${{escHtml(u.intro)}}</p>` : '';
  const tagsBox = tagsBadges
    ? `<div class="unidad-tags"><span class="unidad-tags-label">${{LABELS_JS.unidad_covers}}:</span> ${{tagsBadges}}</div>`
    : '';
  const prefix = isSL ? 'US' : 'U';
  const numero = u.orden ? `<span class="chapter-num unidad-num">${{prefix}}${{String(u.orden).padStart(2,'0')}}</span>` : '';

  // 3 section cards igual que CCSS: Apuntes / Ejercicios / Material extra
  const apuntesMeta = res.apuntesCount > 0 ? `${{res.apuntesCount}} ${{res.apuntesCount === 1 ? LABELS_JS.meta_concepto : LABELS_JS.meta_conceptos}}` : '';
  const ejerciciosMeta = res.ejerciciosCount > 0 ? `${{res.ejerciciosCount}} ${{res.ejerciciosCount === 1 ? LABELS_JS.meta_ejercicio : LABELS_JS.meta_ejercicios}}` : '';
  const sections = [
    buildIBSectionCard(res.apuntesHref, '📄', LABELS_JS.section_card_apunts, apuntesMeta),
    buildIBSectionCard(res.ejerciciosHref, '📝', LABELS_JS.section_card_fitxes, ejerciciosMeta),
    buildIBSectionCard(null, '🔗', LABELS_JS.section_card_extra, ''),
  ].concat(res.examenHref ? [buildIBSectionCard(res.examenHref, '📋', LABELS_JS.section_card_examen, '')] : []).join('');

  return `<div class="chapter-item unidad-item"><div class="chapter-header" onclick="toggleChapter(this)">${{numero}}<span class="chapter-title">${{escHtml(u.title)}}</span><span class="chapter-arrow">&#9660;</span></div><div class="chapter-body">${{intro}}${{tagsBox}}<div class="chapter-sections">${{sections}}</div></div></div>`;
}}

// Bloque (T1-T5) — chapter-item plegable que contiene los subtemas dentro
function buildBloque(t, nivel, conceptosConContenido) {{
  const subs = t.subtemas.filter(s => nivel === 'hl' || s.nivel === 'NM');
  const subtemasHtml = subs.map(s => buildSubtema(s, conceptosConContenido)).join('');
  const countBadge = `<span class="tag tag-purple" style="font-size:0.65rem;margin-left:auto">${{subs.length}} subtemas</span>`;
  return `<div class="chapter-item bloque-tema"><div class="chapter-header" onclick="toggleChapter(this)"><span class="chapter-num bloque-num">${{t.code}}</span><span class="chapter-title">${{escHtml(t.label)}}</span>${{countBadge}}<span class="chapter-arrow">&#9660;</span></div><div class="chapter-body"><div class="subtemas-stack">${{subtemasHtml}}</div></div></div>`;
}}

function renderBloques(nivel, conceptosConContenido) {{
  // Solo hay un panel de bloques (visible siempre, dentro del details)
  // pero filtramos NM/TANS según el nivel activo.
  const el = document.getElementById('bloques-' + nivel);
  if (el) el.innerHTML = TEMAS.map(t => buildBloque(t, nivel, conceptosConContenido)).join('');
}}
function renderUnidades(nivel, ctx) {{
  // HL y SL son currículos independientes con sus propias listas.
  const lista = nivel === 'sl' ? UNIDADES_SL : UNIDADES_HL;
  const el = document.getElementById('unidades-' + nivel);
  if (!el) return;
  if (lista.length === 0) {{
    el.innerHTML = `<p style="color:var(--text-faint);font-size:0.9rem;padding:1rem 0">${{LABELS_JS.unidad_empty}}</p>`;
    return;
  }}
  // Agrupar por trimestre, cada uno plegable. Solo se abre el que contiene la
  // unidad que se está dando (UNIDAD_ACTUAL, en ib-unidades.json): con los
  // cuatro o cinco trimestres abiertos, la unidad de hoy queda a dos pantallas
  // de scroll y hay que buscarla.
  const grupos = [];
  for (const u of lista) {{
    const t = u.trimestre || '';
    if (!grupos.length || grupos[grupos.length - 1].t !== t) {{
      grupos.push({{ t, label: TRIMESTRES[t] || t, us: [] }});
    }}
    grupos[grupos.length - 1].us.push(u);
  }}
  const parts = grupos.map(g => {{
    const cuerpo = g.us.map(u => buildUnidad(u, nivel, ctx)).join('');
    // Una unidad sin trimestre no cuelga de ningún grupo: se pinta suelta.
    if (!g.t) return cuerpo;
    const abierto = g.us.some(u => u.id === UNIDAD_ACTUAL);
    const badge = `<span class="tag tag-purple" style="font-size:0.65rem;margin-left:auto">${{g.us.length}}</span>`;
    return `<div class="chapter-item bloque-tema${{abierto ? ' open' : ''}}">`
      + `<div class="chapter-header" onclick="toggleChapter(this)">`
      + `<span class="chapter-title">${{escHtml(g.label)}}</span>${{badge}}`
      + `<span class="chapter-arrow">&#9660;</span></div>`
      + `<div class="chapter-body">${{cuerpo}}</div></div>`;
  }});
  el.innerHTML = parts.join('');
}}
function toggleChapter(h) {{ h.parentElement.classList.toggle('open'); }}
function showNivel(id, btn) {{
  document.querySelectorAll('.promo-panel').forEach(p => p.classList.remove('active'));
  document.querySelectorAll('.promo-tab').forEach(t => t.classList.remove('active'));
  document.getElementById('nivel-' + id).classList.add('active');
  btn.classList.add('active');
}}
function toggleMenu(){{document.querySelector("nav").classList.toggle("open");}}
function toggleTheme(){{var h=document.documentElement,n=h.getAttribute('data-theme')==='dark'?'light':'dark';h.setAttribute('data-theme',n);localStorage.setItem('theme',n);}}

Promise.all([
  fetch('/assets/data/ejercicios-index.json', {{ cache: 'no-cache' }}).then(r => r.ok ? r.json() : Promise.reject(r.status)),
  fetch('/assets/data/conceptos-apuntes.json', {{ cache: 'no-cache' }}).then(r => r.ok ? r.json() : {{conceptos:[]}}).catch(() => ({{conceptos:[]}})),
  fetch('/assets/data/tags.json', {{ cache: 'no-cache' }}).then(r => r.ok ? r.json() : {{namespaces:{{}}}}).catch(() => ({{namespaces:{{}}}})),
])
  .then(([idx, conceptosApuntesRaw, tagsData]) => {{
    const cols = new Map();
    const conceptosConContenido = new Set();
    // Filtrar ejercicios IB (todos, no solo exámenes) para la lista plana de las unidades
    const allEjsIB = [];
    for (const e of (idx.ejercicios || [])) {{
      const c = e.coleccion || {{}};
      const m = e.tags && e.tags.materia;
      if (m !== 'ib-ai-hl' && m !== 'ib-ai-sl') continue;
      // Filtrar por promoción solo cuando aplica (las fichas y apuntes_concepto suelen ser promo='all')
      const promoMatch = (c.promocion === PROMO || c.promocion === 'all' || !c.promocion);
      if (!promoMatch) continue;
      // Para la lista de exámenes globales (más abajo), seguimos solo con tipo=examen + promo específica
      if (c.tipo === 'examen' && c.promocion === PROMO) {{
        if (!cols.has(c.id)) cols.set(c.id, {{ col: c, ejs: [] }});
        cols.get(c.id).ejs.push(e);
      }}
      allEjsIB.push(e);
      // Marcar conceptos IB que tienen al menos un ejercicio
      const cs = (e.tags && e.tags.concepto_iba) || [];
      cs.forEach(x => conceptosConContenido.add(x));
    }}
    // Un concepto con APUNTES propios también tiene contenido, aunque no tenga
    // ningún ejercicio. Antes el punto de la lista por NM y TANS solo miraba el
    // banco de ejercicios, así que un concepto con apuntes publicados salía
    // marcado como vacío y no había manera de llegar a ellos desde ahí.
    for (const c of ((conceptosApuntesRaw && conceptosApuntesRaw.conceptos) || [])) {{
      if (c && c.code) conceptosConContenido.add(c.code);
    }}
    // Construir contexto que necesita buildItemsList
    const subtemasInfo = (tagsData && tagsData.namespaces && tagsData.namespaces.concepto_iba && tagsData.namespaces.concepto_iba.valores) || {{}};
    const ctx = {{
      conceptosApuntes: conceptosApuntesRaw.conceptos || [],
      allEjs: allEjsIB,
      subtemasInfo: subtemasInfo,
    }};
    renderBloques('hl', conceptosConContenido);
    renderUnidades('hl', ctx);
    renderUnidades('sl', ctx);
    const params = new URLSearchParams(window.location.search);
    if (params.get('nivel') === 'sl') document.querySelectorAll('.promo-tab')[1].click();

    // Lista de exámenes (ordenados cronológicamente ASC, todos juntos)
    const exams = [...cols.values()].sort((a,b) => (a.col.fecha||'').localeCompare(b.col.fecha||''));
    const cont = document.getElementById('exams-list');
    const count = document.getElementById('exams-count');
    if (exams.length === 0) {{
      count.textContent = '0';
      cont.innerHTML = `<p style="color:var(--text-faint);font-size:0.9rem;padding:1rem 0">${{LABELS_JS.globals_empty}}</p>`;
    }} else {{
      count.textContent = exams.length + (exams.length===1 ? ' ' + LABELS_JS.examens_count_one : ' ' + LABELS_JS.examens_count_many);
      cont.innerHTML = exams.map(({{col,ejs}}) => renderExamCard(col, ejs)).join('');
    }}
  }})
  .catch(err => {{
    renderBloques('hl', new Set());
    renderBloques('sl', new Set());
    document.getElementById('exams-count').textContent = 'error';
    document.getElementById('exams-list').innerHTML = `<p style="color:var(--text-faint);font-size:0.9rem">${{LABELS_JS.globals_load_error}}</p>`;
    console.error('exams:', err);
  }});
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
        out[s["code"]] = [
            {"num": u["num"], "title": u["title"], "apunts": u.get("apunts"),
             "desc": u.get("desc_l", {}), "trimestre": u.get("trimestre")}
            for u in s["units"]
        ]
    dest = REPO / "assets" / "data" / "docencia-unitats.json"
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
        # Lang switcher: tras estos replaces, "CA" apunta ahora a la URL raíz.
        # Eso es lo que queremos: ES → raíz (CA real), CA → /ca/, EN → /en/.
        # Pero la clase lang-active debe estar en la primera opción del switcher (ES,
        # que es la URL que el visitante está viendo). Reasignamos:
        # Quitar lang-active de CA (si lo tenía) y ponerlo en ES (la primera).
        html = _re.sub(
            r'<a href="/docencia/' + code + r'/" class="lang-active">CA</a>',
            f'<a href="/docencia/{code}/">CA</a>',
            html,
        )
        html = _re.sub(
            r'<a href="/docencia/' + code + r'/">ES</a>',
            f'<a href="/docencia/{code}/" class="lang-active">ES</a>',
            html,
        )
        dst.write_text(html, encoding="utf-8")
        print(f"  ✓ {dst.relative_to(REPO)} (post-build: CA→raíz)")


if __name__ == "__main__":
    main()
