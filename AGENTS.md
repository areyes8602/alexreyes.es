# AGENTS.md — alexreyes.es

Guía de trabajo para Claude (y para mí) sobre cómo mantener este repo sin
ensuciarlo. Si vas a crear o modificar páginas, lee esto primero.

## Estructura clave

```
/templates/
  _chrome/
    nav.es.html          ← nav canónico para páginas con html lang="es"
    nav.ca.html          ← nav canónico para páginas con html lang="ca"
    footer.html          ← footer canónico en castellano
    footer.ca.html       ← el mismo en catalán: sync-aula-chrome.py lo pone en las
                            páginas con lang="ca" (10/12/2026)
    ibo-disclaimer.html  ← disclaimer IBO bilingüe (sólo IB)
  apunte.template.html   ← esqueleto para nuevas páginas de apuntes
  ejercicio.template.html← esqueleto para nuevas fichas de ejercicios

/scripts/
  sync-aula-chrome.py    ← sincroniza nav/footer/ibo en todos los HTML
  bump-css-version.py    ← cache-busting: actualiza ?v={timestamp} en refs de CSS
                            Y de JS (/assets/js/*.js). Correr tras editar cualquier
                            .css o .js para que el CDN/navegador sirva la versión nueva.
  add-seo-to-hubs.py     ← inyecta canonical + hreflang + OG + Twitter en hubs
  add_og_tags.py         ← PASO FINAL: OG/Twitter en TODA página sin OG (catch-all,
                            idempotente; deriva de <title>/description/canonical).
                            Correr siempre al final tras generar /aula/ (apuntes,
                            ejercicios, exámenes), que no inyectan OG por sí mismos.
  add_jsonld.py          ← PASO FINAL: datos estructurados schema.org (JSON-LD).
                            BreadcrumbList (de cada breadcrumb), LearningResource
                            (hojas de /aula/) y WebSite (homes). Idempotente; correr
                            tras add_og_tags.py. No inventa datos: deriva del HTML.
  add_hreflang.py        ← PASO FINAL: canonical + <link rel=alternate hreflang>.
                            Solo emite hreflang para los idiomas que EXISTEN en disco
                            (+ x-default→raíz); las páginas aún sin traducir no apuntan
                            a CA/EN 404. Re-ejecutable: se actualiza al traducir.
                            La raíz cuenta como el idioma de su <html lang>: una raíz
                            catalana es la versión «ca» y no hay «es». Además (10/12/2026):
                            rehace el selector ES·CA·EN (lo que no existe sale apagado,
                            lang-off), escribe <html data-versions> (lang-persist.js solo
                            redirige a una versión que exista) y assets/data/i18n-rutes.json
                            (en /ca/ y /en/, los enlaces a la raíz con traducción pasan a
                            ella). Correrlo SIEMPRE tras publicar o traducir páginas.
  etiquetes_examens.py   ← portadas de examen: etiquetas (Fecha/Curso/puntos/Fácil…) y
                            fecha en el idioma de la página, tarjetas con el título y el
                            resumen de la pregunta en su idioma, y raíz «es» con preguntas
                            catalanas → lang="ca". Idempotente; antes de add_hreflang.py.
  add_skiplink.py        ← PASO FINAL: cablea el skip-link de accesibilidad
                            (<a class="skip-link" href="#main"> tras <body> + id="main"
                            en <main>), localizado es/ca/en. Idempotente y auto-corrige
                            el texto si no casa con el idioma. CSS ya en style.css.
  build_bibliografia.py  ← bibliografía del doctorado: lee assets/data/bibliografia-doctorado.json,
                            ordena alfabético (bibtex 'plain'), numera [n] e inyecta la lista +
                            filtro por facetas (tipo/área/MSC/dificultad/acceso/importancia) entre
                            los marcadores BIB:START/END de doctorado/bibliografia/index.html.
                            Edita el JSON y re-ejecuta. CSS y JS del filtro viven en la página.
  build_cronologia.py    ← cronología del doctorado: lee assets/data/cronologia-doctorado.json
                            y genera las 3 páginas completas (es/ca/en) de /doctorado/cronologia/
                            con línea del tiempo vertical graduada por años (2026–2033 color
                            principal, 2034–2035 prórroga) y marcador del momento actual.
  catala_arrel.py        ← páginas con lang="ca": migas «Inici / Docència» y pie en
                            catalán (muchas nacieron de las plantillas en castellano).
                            Idempotente; correr tras copiar una plantilla a una página catalana.
  build_feed.py          ← genera feed.xml (RSS 2.0) desde las noticias de la home
  plegar_soluciones.py   ← comprueba que ninguna solución de /aula/ está a la
                            vista; --apply la pliega con el ▶ de 1r BTL CCSS
                            (<details>). Ver «Regla: las soluciones… plegadas».
  check_i18n.py          ← CI: verifica que cada selector ES·CA·EN resuelve (no 404)
                            y es coherente. Usa i18n-baseline.txt (fallos conocidos);
                            solo falla ante regresiones. --strict = auditoría completa.
  build_sitemap.py       ← regenera sitemap.xml con todas las páginas vivas
  build_archived_subjects.py ← landings simples de asignatura (es/ca/en). Cada
                            entrada de SUBJECTS lleva "status": "archived" (por
                            defecto) o "active" + "year" (materia que imparto
                            este curso pero sin temario propio publicado: chip
                            verde con el curso en vez de "Archivada"). Las
                            asignaturas con temario y unidades van en
                            build_active_subjects.py, no aquí.
  build_ejercicios.py    ← reconstruye el índice del banco. Emite DOS ficheros:
                            ejercicios-index.json (búsqueda/filtros, ligero) y
                            ejercicios-apartados.json (los apartados, cargados aparte
                            solo por /docencia/mi-examen/). Commitea ambos.
  build_exam_pages.py    ← genera páginas de exámenes desde JSON
  add_pdf_toolbar.py     ← inyecta la barra «Descargar en PDF» (1 botón, o «sin / con
                            soluciones» si la página trae soluciones) bajo la cabecera de
                            cada apunte y ficha de /aula/ (es/ca/en). Idempotente. Ver
                            «Workflow: PDFs de apuntes y fichas».
  build_pdfs.js          ← genera esos PDF con Playwright junto a cada HTML. Solo
                            regenera lo que cambió (assets/data/pdf-manifest.json).
  build_contact_feedback.py ← regenera el desplegable "Sobre la web" de /contacto/
                            (es/ca/en). Cursos = lista curada en el script;
                            notas y papers se leen del disco con su título por
                            idioma. Correr tras publicar una nota o un paper.

/aula/
  ib-ai-hl/{apuntes,ejercicios,examenes}/   ← IB lang="es"
  ccss-1btl/{apuntes,ejercicios,examenes}/  ← CCSS lang="ca"
  eso-2/{apuntes,examenes}/                 ← ESO lang="ca"

/ca/, /en/  ← versiones traducidas con URLs propias y lang switcher.
              NO sincronizadas por sync-aula-chrome.py (chrome distinto).
```

## Workflow: añadir un apunte nuevo

1. Copia `templates/apunte.template.html` a la ruta correspondiente:
   ```
   /aula/{materia}/apuntes/{unidad}/{NN-slug}.html
   ```
2. Pon el `<html lang="...">` correcto (`es` para IB, `ca` para CCSS/ESO).
3. Rellena los placeholders `{{...}}` y reemplaza `{{V}}` por el timestamp
   actual (formato `YYYYMMDDhhmm`) o ejecuta `bump-css-version.py` después.
4. Si NO es página IB, borra el bloque `<aside class="ibo-disclaimer">`.
5. Corre `python3 scripts/sync-aula-chrome.py` para asegurar que el nav y
   footer del archivo nuevo quedan sincronizados al canónico.
6. Sigue el **código de colores de los apuntes** (sección siguiente).

## Apuntes fijos de una unidad (IB)

Àlex (13/12/2026): además de las clases del curso (GoodNotes), cada unidad puede
tener sus **apuntes fijos**: los suyos, que no cambian de un curso a otro y se ven
siempre. El primero es `aula/ib-ai-hl/apuntes/u13-distribuciones/`, con mini-apps
propias en `distribuciones.js` y enlaces «Para ampliar» a vídeos comprobados.

- Una página por apartado, no todo seguido (Àlex, 13/12/2026): `index.html` es la
  portada con el índice de apartados (`.dist-caps`) y cada apartado vive en su
  carpeta (`01-variable-aleatoria/`, …, `resumen/`, `ejemplos-resueltos/`,
  `examen/`) con navegación fija anterior · índice · siguiente al pie. Solo la
  portada carga `apunts-ib-nav.js` (navegación entre apuntes de la unidad).
- Los enlaces «Para ampliar» llevan icono según el tipo: `rec-video` (YouTube)
  o `rec-web` (simulación o web).
- `build_sitemap.py` recoge también `aula/*/apuntes/*/*/index.html`.
- Están en castellano (raíz), catalán (`/ca/`) y inglés (`/en/`), con los mismos
  slugs. Las mini-apps (`distribuciones.js`) traducen sus textos según
  `<html lang>` y en inglés escriben los decimales con punto. El hub enlaza los
  apuntes fijos con el prefijo de idioma, y la lista `TRAD` de
  `/ca|en/aula/ib-ai-hl/apuntes/index.html` debe incluir todo slug traducido.

- En `ib-unidades.json`, la unidad lleva `apuntes_fijos` (su URL) y el slug va el
  primero en `apuntes_orden`. En `conceptos-apuntes.json`, la entrada lleva
  `"fijos": true`.
- **Tres tipos de apuntes, con nombre fijo** (Àlex, 13/12/2026), en todas las
  materias y en los tres idiomas: «Teoría de la unidad» (los fijos) · «Apuntes de
  clase» (las clases del curso transcritas) · «Manuscritos de clase» (los PDF de
  GoodNotes). En inglés: Unit theory · Class notes · Handwritten class notes. Así
  se llaman en el material de Docència (`materia.js`, claves `mat_te`, `mat_ap`,
  `mat_ms`), en las tarjetas de material de los hubs (`section_card_teoria`,
  `section_card_apunts`, `section_card_manuscrits`) y en la etiqueta naranja de
  cada página. Donde hay teoría, una línea corta debajo del material explica
  cada uno (`mat_dte`…, `desc_teoria`…).
- **«Material de la unidad» en Docència, igual en todas las materias** (Àlex,
  16/12/2026): cuatro tarjetas fijas y en este orden, Teoría de la unidad · Apuntes
  de clase · Manuscritos de clase · Lista de ejercicios (`materialAra` en
  `materia.js`), a todo el ancho bajo la unidad y los deberes; la que falta sale en
  gris y sin enlace. Todas las materias empiezan en la unidad 01 (nada de 00), y el
  total del curso («unidad 3 de 8») sale de «Unitats» en la `info_grid`.
- En `docencia-unitats.json` la unidad lleva `teoria` (los fijos) y `apunts` (las
  clases: el hub `/aula/ib-ai-hl/apuntes/#<unidad>`). El hub de la materia los pone
  primero en «Apuntes de la unidad», con «Teoría de la unidad» en la columna del
  código, y debajo «Apuntes de clase».
- Cada apartado abre con su código oficial (`p.temario`: NM/TANS en es y ca, SL/AHL
  en inglés) y cada fórmula importante lleva debajo si está o no en el cuadernillo
  de fórmulas oficial del IB (`p.fb.fb-si` / `p.fb.fb-no`). El resumen empieza con la
  tabla de fórmulas clave de la unidad.
- Dentro de cada apartado, casos («Caso N · …», `h3.caso` y una línea de método) y
  varios ejemplos por caso, directos y con contexto (`span.tipo`), con TODAS las
  resoluciones plegadas (`<details>`). «Al nivel del examen» incluye los problemas
  de la ficha tipo Prueba 2 de la unidad; nunca preguntas oficiales del IB.
- No llevan barra de PDF (`<!-- pdf-toolbar: off -->`): son interactivos.

## IB: HL y SL son dos materias (Àlex, 17/12/2026)

- Cada nivel tiene sus unidades (`unidades_hl` y `unidades_sl` en `assets/data/ib-unidades.json`) y su unidad actual (`unidad_actual` y `unidad_actual_sl`). El SL solo lleva contenidos NM.
- Conmutador HL / SL en la cabecera del hub (`.hub-niv`) y en el resumen de /docencia/ (`.dc-niv`). El nivel va en la URL (`?nivel=sl`) y se recuerda en `localStorage['ib-ai-nivel']`, compartido por las dos páginas.
- En SL, «Inicio» usa las unidades SL y la agenda `ib-ai-sl` (vacía: no salen las clases ni los deberes del HL); las fichas y los exámenes solo cuentan si todos sus ejercicios son NM o de `ib-ai-sl` (`esNM`/`delNivell` en el hub).
- `build_agenda.py` escribe también `ib-ai-sl` en `docencia-unitats.json`. `UNIDAD_ACTUAL_SL` está escrita a mano en los 3 hubs de la promoción (como `UNIDAD_ACTUAL`): al cambiar de unidad, cambiarla en el JSON y en los hubs. La plantilla del hub de `build_active_subjects.py` no lleva este cambio (ya estaba desfasada).

## Vista de diapositivas de los apuntes

Àlex (14/12/2026): los apuntes (Teoría de la unidad y Apuntes de clase) se pueden ver
también como presentación incrustada y bajar en PDF (solo PDF 16:9: Àlex lo eligió,
14/12/2026, nada de .pptx). En TODAS las páginas de apuntes de `/aula/*/apuntes/`, es/ca/en.
Una página de apuntes nueva (también las de la automatización de GoodNotes) se engancha con
`add_diapos.py` + `build_diapos.js` al publicarla. Se saltan las portadas de unidad, los
listados (manuscritos en PDF, índices de tarjetas) y las páginas sin cajas de apuntes.

- **El HTML no cambia**: `assets/js/diapositivas.js` corta el `<article class="question-block">`
  en diapositivas 16:9 (1280×720) al vuelo y carga solo su CSS (`assets/css/diapositivas.css`).
  Las cajas de color salen de `apunts.css` como en el texto.
- Reglas de corte: cada caja va entera si cabe; si no, se parte por sus hijos y la parte
  siguiente repite el título con «(cont.)». Los títulos (`h2`, `h3.caso`, `.caso-met`,
  `.exercise-head`, `.exercise-intro`) se pegan a lo que sigue; el enunciado de un apartado,
  a su `.apart`; un `<p>` justo antes de una `.mini-app`, a la mini-app. Cada `section` empieza
  diapositiva. Lo que no cabe ni partido se reduce.
- En la web: selector «Texto | Diapositivas» (recordado en `localStorage`, `#diapo-N` en la
  URL), flechas y teclado, pantalla completa. Las soluciones siguen plegadas; al abrir una, la
  diapositiva se reduce para que quepa. Las mini-apps son las de la página: se mueven a la
  diapositiva y siguen funcionando.
- PDF: `?diapos=pdf` monta todas con las soluciones abiertas y las mini-apps como imagen fija
  con nota. Se engancha con `python3 scripts/add_diapos.py <carpeta>` (raíz; aplica también
  `/ca/` y `/en/`; `--off` lo quita; vale `python3 scripts/add_diapos.py $(ls -d aula/*/apuntes)`) y se genera con `node scripts/build_diapos.js`
  (`--check`, `--force`, manifest `assets/data/diapos-manifest.json`). Nombre:
  `<carpeta>-diapositivas.pdf` / `-diapositives.pdf` / `-slides.pdf` junto al HTML (o
  `<fichero>-diapositivas.pdf` si la página no es un `index.html`). Un `h2` suelto, una
  `section` o una `.seccion-aula` empiezan diapositiva.
- `build_pdfs.js` ignora el bloque `<!-- diapos:start -->…<!-- diapos:end -->` al calcular el hash.

## Cuerpos geométricos en 3D: un solo visor

Todos los cuerpos (poliedros, cilindros, conos, esferas) se dibujan con
`assets/js/cos3d.js` + `assets/css/cos3d.css` (Àlex, 22/12/2026): se giran arrastrando o
con las flechas, la opacidad se regula y, por defecto, **se ve el fondo** (aristas ocultas
discontinuas). No dibujar cuerpos a mano en SVG.

- En el HTML: un contenedor `.c3-grup` (figura o fila; comparten las herramientas) con
  `<div class="c3" data-c3='{…}' data-aria="…"></div>`. La especificación (cuerpos,
  segmentos con etiqueta, tonos…) está descrita al principio de `cos3d.js`.
- `node scripts/build_cos3d.js [páginas]` pone dentro el SVG estático (sin JavaScript y PDF)
  y el CSS/JS en el `<head>`. `--check` avisa de lo desfasado. Ejecutarlo siempre después
  de tocar `cos3d.js`, `cos3d.css` o un `data-c3`, y antes de `build_pdfs.js`/`build_diapos.js`.
- En una mini-app: `Cos3D.viu(svg, vista, redibuja)`, `Cos3D.pinta(svg, spec, vista)` y
  `Cos3D.eines(grupo)` (ver `poliedres.js` y `revolucio.js`).
- En Divulgación, `platonics.js` y `euler.js` tienen motor propio (canvas) con el mismo criterio.

## Código de colores de los apuntes

Obligatorio en TODA página de apuntes (`/aula/*/apuntes/`, en es, ca y en),
la escriba quien la escriba: a mano, la automatización de GoodNotes o la de
OneNote. Tres colores con significado, y el resto neutro:

| Color | Significa | Clases |
|---|---|---|
| **Índigo** | Teoría e importante: definición, propiedad, fórmula, teorema, demostración, «recuerda», truco | `.def-box` `.prop-box` `.proof-box` `.tip-box` |
| **Ámbar** | Ejemplo resuelto dentro de la teoría | `.example-box` |
| **Verde** | Ejercicio: el número del ejercicio y el resultado final | `.exercise` + `.exercise-head .num`, `.ex-final` (o `.final`) |
| **Rojo** | Solo «Cuidado» / error típico. Poco | `.warn-box` |
| Neutro | Todo lo demás: fórmulas sueltas, pasos (`.step`), desarrollo de las soluciones, notas (`.note`) | — |

Reglas:

- **Los colores viven en un solo sitio: `/assets/css/apunts.css`.** Cada
  página lo enlaza justo después de su `<style>` propio. En ese `<style>` no
  se definen ni `.def-box`, ni `.example-box`, ni `.exercise`, ni `.apart`…
  (solo cosas propias de la página: figuras, tablas, SVG). Si una página
  nueva sale de copiar otra, que copie también el `<link>` a `apunts.css`.
  `python3 scripts/apunts_codi_colors.py` lo arregla en todas (enlaza el CSS y
  quita las reglas duplicadas); se puede pasar las veces que haga falta.
- **Cada caja lleva su etiqueta** como primer hijo: `<h3>Definició</h3>`,
  `<h3>Exemple</h3>`, `<h3>Propietat</h3>`, `<h3>Compte</h3>`… (en el idioma de
  la página).
- **Un ejemplo va DENTRO de `.example-box`**, enunciado y desarrollo. Nunca
  como `<p><strong>Ejemplo.</strong> …</p>` suelto seguido de fórmulas.
- **Un ejercicio va en `.exercise`**, con `.exercise-head` (pill verde con el
  número y, si hace falta, `.ttl` con un título corto) y los apartados en
  `.apart > details`. **Nunca un ejercicio dentro de `.def-box`** (eso es
  teoría) ni un ejemplo dentro de `.exercise`.
- Dentro de la solución no hay cajas de color: el desarrollo es neutro y solo
  el resultado (`.ex-final` / `.final`) va en verde.
- No se inventan colores nuevos por página. Los colores propios de una
  figura (signos en la recta, semirrectas…) siguen la metodología de Àlex y
  no cuentan como cajas.
- Plantilla: `templates/apunte.template.html` tiene un ejemplo de cada caja.
- **Listas y espaciado**: no se pone `style=` a párrafos ni listas para darles
  margen; `apunts.css` ya da aire a `p`, `ul`, `ol` y `li` (el reset de
  `style.css` lo quita todo). Una lista de apartados lleva la letra en
  `<span class="letter">a)</span>` como primer hijo de cada `<li>`: así sale
  sin viñeta y en columnas. Para subgrupos dentro de un ejercicio (p. ej. unos
  deberes: «Amb arrels:», «Exponencials:»…), un `<p>` corto justo antes de su
  `<ul>`, dentro de `.exercise`: sale como subtítulo pequeño.


## Workflow: añadir una ficha de ejercicios

Igual que apuntes pero con `templates/ejercicio.template.html`:

```
/aula/{materia}/ejercicios/{slug}/index.html
```

Después, crea el JSON correspondiente en
`/assets/data/ejercicios/{slug}.json` con etiquetas curriculares y
ejecuta `python3 scripts/build_ejercicios.py` para refrescar el índice.

## Workflow: PDFs de apuntes y fichas

Cada apunte (`/aula/*/apuntes/…`) y cada ficha de ejercicios (`/aula/*/ejercicios/…`)
se puede bajar en PDF; si lleva soluciones, en dos versiones: sin y con ellas.
Los PDF viven junto al HTML y se commitean (como los de exámenes):

```
03-bayes.html  → 03-bayes.pdf   y   03-bayes-soluciones.pdf      (sufijo: soluciones / solucions / solutions)
ejercicios/voronoi/index.html → voronoi.pdf (+ voronoi-soluciones.pdf si procede)
```

Tras crear o editar un apunte o ficha, en este orden:

```
python3 scripts/add_pdf_toolbar.py --apply     # barra de botones (la página nueva no la lleva)
node scripts/build_pdfs.js                      # solo genera lo nuevo o cambiado
```

- Setup una vez: `npm install && npx playwright install chromium` (KaTeX y fuentes
  vienen de la red; `KATEX_LOCAL_DIR` permite un espejo local).
- `node scripts/build_pdfs.js --check` lista PDF que faltan o están desfasados (exit 1).
  `--force` regenera todo; `--audit` avisa de restos de solución en la versión «sin».
- La barra es la fuente de verdad: `build_pdfs.js` solo procesa páginas que la llevan
  (lee `data-pdf-base` / `data-pdf-solutions`). Para excluir una página, pon
  `<!-- pdf-toolbar: off -->`; el script la deja sin barra.
- Qué no recibe barra: índices de unidad y hubs, ejercicios sueltos `N.html` de una
  colección de clase (su índice lleva UN PDF con todos), listados de tarjetas sin
  enunciados y páginas que ya enlazan a un PDF hecho a mano (fichas de Retos).
- «Sin soluciones» quita los `<details>` de solución (en el patrón 1r BTL CCSS deja el
  enunciado del apartado). Los «ejemplos resueltos» de la teoría se mantienen en ambas.
  Si inventas un patrón nuevo de solución, comprueba con `--audit` y mira un PDF.
- Un PDF nunca sale idéntico byte a byte: por eso el manifest guarda un hash del
  contenido y no se regenera lo que no cambió. Si tocas `style.css`, `aula.css` o
  `examenes.css`, el hash cambia y `build_pdfs.js` regenera todo (~3 min, ~70 MB).
- Fuente del PDF: sistema (Helvetica), no Inter: Inter variable se incrusta como Type 3
  (el doble de peso y se copia mal). Las fórmulas siguen en KaTeX.
- **Listas de ejercicios (`/ejercicios/`) con formato propio, no copia de la web** (Àlex,
  17/12/2026, «este es el formato para todos los listados de la web en docencia»): una sola
  cabecera, que es la ficha de la 1.ª página (alexreyes.es · curso · unidad, título y
  Nom/Grup/Data, o pastilla verde «Solucions»), sin cabecera repetida en las demás; pie con el
  título y la página en pastilla índigo; leyenda de niveles; bandas índigo para los bloques
  (`h2.ll-h` o cualquier `h2` suelto); número en círculo verde; apartados cortos en 2–4
  columnas medidas con el ancho de impresión (673 px). Lo hace `build_pdfs.js` (`normalizeList`,
  `listHeader`, `listGrid`, `LIST_CSS`), que lleva también al mismo formato las listas de
  1r BTL (`.seccion-aula` + `.ejercicio`) y las colecciones de clase (`article.classe-exercise`).
  Apuntes y exámenes no cambian. Una lista nueva con `.exercise`/`.apart` sale así sola.

## Workflow: cambiar nav o footer del sitio entero

1. Edita el template canónico:
   - `templates/_chrome/nav.es.html` — afecta a páginas `lang="es"`
   - `templates/_chrome/nav.ca.html` — afecta a páginas `lang="ca"`
   - `templates/_chrome/footer.html` — afecta a TODAS las páginas (root)
   - `templates/_chrome/ibo-disclaimer.html` — afecta a páginas IB
2. Comprueba qué cambiaría:
   ```
   python3 scripts/sync-aula-chrome.py --dry-run
   ```
3. Aplica los cambios:
   ```
   python3 scripts/sync-aula-chrome.py
   ```
4. Idempotente: correrlo dos veces seguidas no rompe nada.

## Workflow: cambiar las asignaturas de un curso académico

Al empezar curso hay que tocar, en este orden:

1. `scripts/build_archived_subjects.py` — mueve asignaturas entre
   `"status": "archived"` y `"status": "active"` (+ `"year"`), y añade las
   nuevas que aún no tengan temario. Ejecútalo.
2. `/docencia/index.html`, `/ca/…`, `/en/…` — la etiqueta `Curso XXXX–YY`, las
   tarjetas de la rejilla de activas y la lista del bloque Archivo. Es HTML a
   mano en los 3 idiomas.
3. `scripts/build_active_subjects.py` — `tag_year` y `year_current` de las
   asignaturas CON temario, más sus unidades y fechas del curso nuevo.
4. `scripts/build_contact_feedback.py` — la lista curada `COURSES`.
5. `scripts/build_sitemap.py` — añade los hubs nuevos a `trilingual_paths`.
6. Home (`index.html` ×3): la línea de "Ahora mismo" con el curso en marcha.
7. Pasos finales de siempre: `add_og_tags.py`, `add_jsonld.py`,
   `add_hreflang.py`, `add_skiplink.py --apply`, `add_search.py`,
   `add-lang-persist-script.py`, `build_sitemap.py`, `check_i18n.py`.

⚠️ Estos scripts corren sobre TODO el repo y arrastran cambios pendientes de
otras pasadas (p. ej. `add_search.py` tocando ~1800 exámenes). Revisa
`git status` y revierte lo que quede fuera del cambio que estás haciendo.

## Workflow: el horario de clase de 2n ESO E

`scripts/build_horari_classe.py` genera `/docencia/tutoria-2eso/horari/` en los
3 idiomas: la rejilla semanal COMPLETA del grupo (todas las materias y su
profesorado), no solo mis horas. Es la parte pública de la tutoría; no hay
ningún dato de alumnos.

- `SUBJECTS` — nombre por idioma + profesorado. `"meu": True` resalta las que
  imparto yo (Matemàtiques, Tutoria, Projectes).
- `GRID` — una entrada por franja: `(ini, fi, [lun…vie])`, o
  `("break", "pati"|"migdia", (ini, fi))` para patio y mediodía.
- `"col"` — pareja de pastel (claro, oscuro) por materia. Se emite como
  variables CSS `--mc-l` / `--mc-d` en cada celda, así no hacen falta 15
  reglas duplicadas por tema.
- Dos vistas opcionales, con casilla y recordadas en `localStorage`:
  destacar mis materias (`h-meu`, por defecto ON) y color por materia
  (`h-colors`, por defecto OFF). Las clases las pone un script del `<head>`
  sobre `<html>`, antes del primer pintado, para que no parpadee.
  ⚠️ `data-theme` vive en ese MISMO `<html>`: para el tema oscuro hace falta
  `.h-colors[data-theme="dark"]` (sin espacio), no un selector descendente.
- La tabla es `table-layout:fixed`: una palabra más ancha que su columna se
  SALE de la celda en vez de partirse. Por eso `overflow-wrap:anywhere` +
  `hyphens:auto` en todas las celdas, y `min-width` en `rem` y no en `px`
  (si el lector sube el tamaño de letra en el móvil, la tabla crece con él).
  Para comprobarlo hay que medir `scrollWidth > clientWidth` del `<span>`:
  su caja es `display:block` y nunca desborda, lo que desborda es el texto.
- El PDF se hace desde el navegador: `@media print` + `window.print()`, igual
  que `/tutoria/imprimir/`. Cabe en una A4 horizontal; si añades filas,
  comprueba que sigue siendo 1 página. En papel se fuerza siempre la paleta
  clara y `print-color-adjust:exact`, se navegue en el tema que se navegue.
- No subir la foto/captura del horario Untis: la rejilla es HTML para que sea
  accesible, traducible y buscable.

El enlace al horario vive en el CUERPO del hub de tutoría (`link-card`), no
como botón de cabecera: la derecha del título queda reservada al área privada.

Si cambia el horario, edita `GRID` y ejecuta el script; y revisa que las horas
de `schedule` en `build_archived_subjects.py` / `build_active_info_pages.py`
sigan cuadrando con la rejilla (son dos fuentes distintas: la hoja Untis del
profesor y la del grupo).

Franjas contiguas del mismo día se muestran fusionadas (`merge_slots()` en
`build_archived_subjects.py`): Projectes son dos sesiones seguidas el viernes y
sale como "Viernes 15:30–17:30", pero cuentan 2 en horas/semana.

⚠️ `.gitignore` tiene `tutoria-*/` como red de seguridad contra volcados de
datos. Está negado para `docencia/tutoria-*/` (y sus `ca/`, `en/`), que es
sitio público generado. Si creas otra subpágina pública ahí, comprueba con
`git check-ignore -v <ruta>` que no queda ignorada.

## Los exámenes se enganchan por NÚMERO de unidad

En el hub, cada examen del banco cae bajo su unidad por el número que lleva
en el id de la colección (`2526-2eso-u01-a` → unidad 01) o por
`unidades_implicadas`. **El número, no el slug.**

Eso importa cada vez que se reordena un temario: si la unidad 09 del curso
pasado era álgebra y este año es poliedros, el examen de álgebra aparecería
bajo poliedros. Por eso el hub filtra además por `tags.curso_academico`,
comparándolo con `CURS`, que sale de `any_tag(year_current)`
(`"2026–27"` → `"2026-2027"`). Los años archivados traen su propio año, así
que siguen enseñando lo suyo.

Al empezar un curso, la página nueva arranca **vacía**: ni apuntes ni
exámenes heredados. El material del año anterior se queda en su curso
archivado, que es donde tiene sentido. Si un apunte sirve igual este año,
se vuelve a enlazar a mano en la unidad que toque.

## Workflow: pasar una asignatura de landing simple a hub con temario

Dos scripts escriben `docencia/<code>/index.html`, así que una asignatura
está en uno **o** en el otro, nunca en los dos: el último que corra gana y el
resultado depende del orden, que es justo lo que no quieres descubrir en
producción.

- `build_archived_subjects.py` — landing simple: descripción, horario y la
  rejilla de años. Para asignaturas sin temario propio.
- `build_active_subjects.py` — hub completo: unidades didácticas desplegables
  con apuntes, listado de ejercicios y los exámenes, que se enganchan solos
  desde `assets/data/ejercicios-index.json` filtrando por `tags.materia`.

Para promover una (lo que se hizo con 3r y 4t ESO):

1. Quitar su entrada de `SUBJECTS` en `build_archived_subjects.py`.
2. Añadir el `SUBJ_…` en `build_active_subjects.py` y meterlo en `SUBJECTS`.
   `materia_filter` debe casar con el `tags.materia` del banco (`eso-2`,
   `eso-3`, `ccss-1btl`…) o los exámenes no aparecerán nunca.
3. Añadir su config en `build_active_info_pages.py`: el hub enlaza a
   `<code>/info/` y sin esto es un 404.
4. `build_sitemap.py` — añadir `/docencia/<code>/info/` a `trilingual_paths`.
5. Borrar el `assets/data/archive/<code>.json` que dejó la landing: el hub no
   lo lee y queda huérfano.

Una asignatura con `"units": []` enseña el estado vacío («el temario todavía
no está publicado»). Ese texto lo pinta el servidor dentro de `#units-list`;
el JS solo debe sobrescribirlo si hay unidades, o queda un hueco mudo.

## Workflow: archivar el curso anterior de una asignatura activa

Las asignaturas con temario (`build_active_subjects.py` + `build_active_info_pages.py`)
guardan sus cursos pasados en la clave `archived_years` de la propia asignatura:

```python
"year_current": "2026–27",
"units": [],                      # el temario del curso vivo
"archived_years": [
    {"year": "2025–26", "slug": "2025-2026", "units": [ ... ]},
],
```

El truco de render es el **`code` compuesto**: la variante archivada se genera
con `code = "2eso/2025-2026"`, y como todas las URLs se construyen igual
(`/docencia/{code}/…`), la página, su `info/`, su canonical y su lang switcher
caen solas en la subcarpeta. Es el mismo esquema que ya usan las promociones IB
(`ib-ai/2024-2026`).

Para archivar un curso al terminarlo:

1. Mueve `units` (y `schedule`/`aval`/`documents` en las info pages) a una
   entrada nueva de `archived_years`, con su `year` y su `slug` (`AAAA-AAAA`,
   sin guion largo: va en una URL).
2. Deja el curso vivo con `units: []` y sube `tag_year` / `year_current`.
3. Ejecuta los dos builders. Generan el curso vivo (con estado "temario aún no
   publicado") y una página por año archivado, con aviso de curso cerrado y el
   selector de curso enlazando ambos.
4. Añade las rutas nuevas a `trilingual_paths` en `build_sitemap.py`.
5. Pasos finales de siempre (OG, JSON-LD, hreflang, skip-link, sitemap).

El material en sí (`/aula/…`) **no se mueve**: las unidades del año archivado
siguen apuntando a las mismas rutas.

## Workflow: añadir un hub nuevo (página índice de materia o sección)

1. Crea el `index.html` del hub en `/{path}/` (raíz), `/ca/{path}/` y `/en/{path}/`.
2. Añade el path a la lista `HUBS` en `scripts/add-seo-to-hubs.py`.
3. Ejecuta `python3 scripts/add-seo-to-hubs.py` — inyecta canonical + hreflang
   + OG + Twitter en las 3 versiones (lee title y description del propio archivo).
4. Ejecuta `python3 scripts/build_sitemap.py` para incluir el nuevo hub en el
   sitemap (si es trilingual, añádelo también a `trilingual_paths` en el script).
5. Idempotente: re-correr el SEO script no duplica nada.

## Regla: las soluciones de docencia van SIEMPRE plegadas

En todo lo que cuelga de `/aula/` (apuntes, deberes, fichas, problemas,
exámenes, en los tres idiomas) **el enunciado se ve y la resolución no**: el
alumnado tiene que poder intentarlo antes de mirar. Una corrección visible de
salida es un error, como un enlace roto.

- Formato: el **▶ de 1r BTL CCSS**. Un `<details>` por apartado; en la línea
  del ▶ va la letra y el enunciado (si es una fórmula) y, al abrirlo, la
  resolución. Los apartados de un mismo ejercicio van dentro de una caja
  `.exercise`.

  ```html
  <div class="exercise">
    <div class="apart"><details>
      <summary><span class="letter">a)</span> <span class="stmt">$\displaystyle \frac{3}{8} - \frac{15}{16} : \frac{3}{4}$</span></summary>
      <div class="apart-solution"> …pasos y resultado… </div>
    </details></div>
  </div>
  ```

  Si el enunciado es un párrafo (un problema, un reto), el enunciado queda a la
  vista y el ▶ dice `Ver la solución` / `Veure la solució` / `See the solution`.
  El CSS (`.exercise`, `.apart`, `.apart-solution`) va en el `<style>` de la
  página, como en las de CCSS; `plegar_soluciones.py --apply` lo pone si falta.
- El botón negro de los exámenes (`solution-toggle`) se queda **solo en los
  exámenes y la selectividad**, que pliegan por pregunta. En apuntes, fichas,
  deberes y ejercicios de clase, no.
- Dentro del pliegue va **todo** lo que delata el resultado: pasos, resultado
  final, notas de «Comprobación» y trucos que citan el apartado.
- **No** se pliegan los ejemplos de teoría («Ejemplo resuelto», «Exemple
  guiat»): son parte de la explicación.
  Excepción: en la «Teoría de la unidad» (apuntes fijos, `apuntes_fijos` / `teoria`)
  la resolución de cada ejemplo va plegada, porque Àlex lo pidió así (13/12/2026)
  para que el alumno lo intente antes de mirar.
- Deberes pendientes: la solución puede publicarse ya, siempre plegada.

Comprobación antes de subir (devuelve 1 si hay alguna solución a la vista o
con el botón negro, y `--apply` las pliega con el ▶):

```
python3 scripts/plegar_soluciones.py
```

## Workflow: añadir contenido en /aula/ (apuntes, ejercicios, exámenes)

Los builds de `/aula/` (`build_classe_pages.py`, exámenes, apuntes a mano) **no
inyectan OG por sí mismos**. Tras generarlos, ejecuta SIEMPRE como paso final:

```
python3 scripts/add_og_tags.py    # OG/Twitter en toda página sin OG (idempotente)
python3 scripts/add_jsonld.py     # JSON-LD schema.org (breadcrumbs, learning resource)
python3 scripts/add_hreflang.py   # canonical + hreflang (solo idiomas existentes)
python3 scripts/add_skiplink.py --apply  # skip-link a11y (localizado es/ca/en, idempotente)
python3 scripts/add_lazy_img.py --apply  # loading="lazy" en figuras (excepto hero y foto CV)
python3 scripts/plegar_soluciones.py     # ninguna solución a la vista (--apply las pliega)
python3 scripts/build_sitemap.py
```

## Páginas «Información» de cada materia (revisión del 16/12/2026)

Se editan a mano: `scripts/build_active_info_pages.py` está desfasado (borra el
selector de idioma, las etiquetas OG y el versionado). Llevan solo lo que hay:
horario y, en ESO, los criterios de Àlex (60 % pruebas de seguimiento, 10 %
actitud, 30 % examen global). En Bachillerato (1.º BTL, IB) no se publican
criterios de momento. Nada de «Disponible próximamente» ni emojis: un bloque sin
contenido no se pone. El hub copia los `.info-block` en su pestaña Información.

## Workflow: regenerar sitemap

Después de cualquier cambio estructural (añadir/quitar páginas, renombrar
carpetas), ejecuta:

```
python3 scripts/build_sitemap.py
```

El script auto-detecta exámenes, apuntes y ejercicios escaneando `aula/*/`.
Las URLs trilingües se mantienen en la lista `trilingual_paths` arriba del
script — añade ahí los hubs nuevos.

## Workflow: bump cache-busting cuando edites CSS

1. Edita `style.css` o `assets/css/*.css`.
2. Ejecuta `python3 scripts/bump-css-version.py` para que todos los HTML
   apunten a la nueva versión.
3. Commit + push. Cloudflare Pages auto-deploya (proyecto `alexreyes-web`).
4. Si hace falta forzar el purge del CDN: panel Cloudflare → Caché → Purgar todo.

## Workflow: añadir una NOTA divulgativa (/notas/)

**Divulgación** (Àlex, 16/12/2026): la entrada «Notas» de la barra se llama ahora «Divulgación» /
«Divulgació» / «Outreach» (misma URL `/notas/`). Su portada es un **arxiu** (Àlex,
16/12/2026): a la izquierda «Notas» y, bajo «Juegos y curiosidades», las 7 secciones; a la derecha el
panel elegido (`#notas`, `#geo`…; `assets/js/divulgacio.js`). El panel de las notas es HTML fijo de la
página (una nota nueva se añade ahí, como siempre); el índex (entre `<!-- DV:NAV:START/END -->`) y los
paneles de las secciones con sus tarjetas (entre `<!-- JOCS:START/END -->`) los escribe `build_jocs.py`.
Los juegos ya no salen en el lateral de Docència; sus páginas siguen en `/docencia/juegos/` con la barra en
Divulgación.

Las notas (ensayos/divulgación, p. ej. `anillo-de-collatz`, `fibonacci-collatz`)
NO van en `/aula/` ni usan sus templates. Convenciones:

- Rutas: `/notas/{slug}/index.html`, `/ca/notas/{slug}/index.html`,
  `/en/notas/{slug}/index.html`. **El slug es el MISMO en los 3 idiomas**
  (no se traduce; p. ej. `fibonacci-collatz` en es/ca/en).
- La nota usa el **chrome del sitio** (nav + breadcrumb + page-header con
  `section-label` "Nota/Note" + `tag` + `<h1>` + fecha + `.nota-body` + footer),
  igual que `notas/anillo-de-collatz/`. Reutiliza nav/footer de esa nota.
- Si la nota lleva matemáticas/interactivos: KaTeX **0.16.9** (misma versión y
  SRI que la home), con delimitadores `$$ \\[ $ \\(`. Para contenido inyectado
  por JS, llamar a `renderMathInElement` sobre el contenedor tras pintarlo.
- CSS propio de la nota va en un `<style>` en su `<head>`, **scopeado** para no
  filtrar al chrome: nada de selectores `body{}`, `main{}`, `h1{}`, `a{}`,
  `footer{}` globales; los de elemento van bajo `.nota-body`. Renombra clases
  que colisionen con el sitio (p. ej. `.pill` → `.rpill`).
- Hub `/notas/index.html` (×3 idiomas): añade el item `note-item` arriba
  (más reciente primero) con su `data-tags` (minúsculas, separadas por espacio).
  El hub tiene **filtro por etiquetas** (`.filter-bar` + `filterNotes()`):
  botón "Todas/Totes/All" + un botón por etiqueta. Añade la etiqueta nueva si
  procede.
- Noticia en la home (ver sección de noticias) y sitemap:
  añade `'/notas/{slug}/'` a `trilingual_paths` en `build_sitemap.py` y re-corre.

## Portada del doctorado: arxiu (`build_doctorado.py`)

Àlex (16/12/2026): `/doctorado/` deja las tarjetas y pasa a **arxiu**, como Docència y
Divulgación. Cabecera, franja de datos (`.info-grid`) y, a la izquierda, «Investigación»
(Paper 1 · Paper 2 · Líneas de trabajo) y «Recorrido y recursos» (Publicaciones y charlas ·
Cronología · Bibliografía · Visualizaciones); a la derecha la ficha elegida (`#paper-1`…),
con el mismo `divulgacio.js`. Todo el `<main>` de las tres versiones lo escribe
`scripts/build_doctorado.py`: los textos se editan ahí y se vuelve a pasar. La ficha de
Cronología lee `assets/data/cronologia-doctorado.json` (la misma fuente que
`build_cronologia.py`). Filas sin enlace: `.doc-files` en `style.css`.

- Lo que es público del doctorado es solo lo que está en arXiv. El Paper 1 **no está
  enviado a ninguna revista** (Àlex, 16/12/2026: *Integers* lo rechazó); no se pone
  «enviado a…» ni el nombre de una revista sin que él lo diga.

## Transcreación i18n (NO traducción literal)

Las versiones /ca/ y /en/ de contenido divulgativo deben **escribirse de forma
nativa**, con la misma calidad que el original — no traducciones literales.
También se localizan **todos** los textos de los interactivos (botones,
leyendas, mensajes dinámicos del JS, tablas).

Terminología matemática:
- **CA**: "resto/residuo" → **residu** (NUNCA *resta*, que es la sustracción);
  graph/vertex/subgraph → **graf / vèrtex / subgraf**; arrow → **fletxa**;
  path → **camí/camins**; número áureo → **nombre auri**; "rodeo" → **marrada**.
- **EN**: remainder; graph/vertex/subgraph; arrow; path(s); **golden ratio**;
  "dos mil trillones" (2·10²¹) → **two sextillion**. Formato numérico inglés:
  `toLocaleString('en-US')` y **decimales con punto** (1.618, no 1{,}618).

## Home: sección de noticias y colores

- Las novedades de la home van en dos columnas (`news-col`): **Docencia** y
  **Doctorado/Doctorat/PhD**. Dentro de cada columna, **una tarjeta `.news-card`
  por tipo**, con cabecera (título + `.news-card-count`) y una lista
  `.news-card-list` con `max-height` + scroll (última noticia visible arriba).
  Tarjetas pueden quedar **vacías** (`.news-card-empty`, p. ej. "Congresos").
- Tipos actuales — Docencia: Copa Cangur · Mat. CCSS 1r BTL · 2n ESO ·
  Selectivitat-PAU. Doctorado: Publicaciones · Notas y divulgación ·
  Congresos · Hitos.
- **Semántica de color (importante):** verde `#10b981` = **Docencia**;
  lila/indigo `#6366f1` = **Doctorado**. Aplica a: puntos `.dot`/`.dot-purple`,
  `.now-dot`/`.now-dot-blue` de "Ahora mismo", y al acento (franja izquierda
  3px) de las `.news-card` por columna (`.news-col:nth-child(1)` verde,
  `nth-child(2)` lila). No cruzar estos colores.
- "Ahora mismo" (`now-section`): un `now-item` por línea de estado; el dot
  define la disciplina (verde docencia / lila doctorado).

## Imágenes de portada / ilustración

- **No usar imágenes autogeneradas por código** (SVG→PNG tipo clip-art): no dan
  la calidad del sitio. Para portada/og:image, usar Figma o encargo a
  ilustrador/a (como el grafo de `anillo-de-collatz`).
- Una nota llena de gráficos interactivos **no necesita** héroe estático; mejor
  sin og:image propio que con uno mediocre (`twitter:card` = `summary`).

## Reglas i18n actual

- El árbol raíz (`/aula/`, `/docencia/`, `/`) tiene contenido español
  (lang="es") o catalán (lang="ca") según la página. La nav y el footer
  son consistentes (script automatiza la elección de "Docencia" vs
  "Docència" según `<html lang>`).
- `/ca/` y `/en/` son árboles paralelos con URLs propias y lang switcher.
  No los toca el sync. Para cambiarlos, edición manual o futuro template
  específico.
- Eventualmente: las 3 lenguas para todas las páginas. No es prioridad
  inmediata.

## /tutoria/ — datos personales de menores

Área privada con las fichas de los alumnos de tutoría. Regla que no se
negocia: **los datos NO viven en el repositorio.** Este repo es público y
tiene forks; cualquier cosa commiteada aquí es permanente y pública.

```
functions/tutoria/_middleware.js  gate de servidor: sin sesión no sale NADA
functions/tutoria/_auth.js        cookie propia (8 h) + TUTORIA_SECRET
functions/tutoria/api/            login · logout · alumnes · fitxa · foto
tutoria/index.html                orla; pinta lo que devuelve la API
tutoria/fitxa/index.html          ficha individual, editable
scripts/tutoria_import_orla.py    carga la orla del centro → D1 + R2
scripts/sql/tutoria_schema.sql    esquema de D1
scripts/tutoria_orla_local.py     alternativa offline: un HTML autocontenido
```

Los nombres van a **D1** (`TUTORIA_DB`) y las fotos a **R2**
(`TUTORIA_FOTOS`), ambos privados. Las fotos no son ficheros estáticos:
salen por `/tutoria/api/foto`, que exige sesión. Sin cookie válida no hay
URL que las alcance.

Variables en Cloudflare Pages (proyecto `alexreyes-web`): `TUTORIA_USER`,
`TUTORIA_PASS`, `TUTORIA_SECRET`. Si falta cualquiera, el middleware sirve
una página de setup y nada más — nunca el contenido.

**`TUTORIA_PASS` es el punto débil de todo el diseño.** El resto (gate en
el edge, bucket privado, cookie firmada, noindex) es sólido; una
contraseña reutilizada o corta lo anula entero. Larga, aleatoria, de
gestor, y usada solo aquí. El login frena un segundo por intento fallido,
que ayuda contra fuerza bruta pero no salva a una contraseña mala.

Al empezar curso, o al cambiar la orla:

```
python3 scripts/tutoria_import_orla.py Orla_2ESO_E.pdf --grup 2ESO-E --curs 2026-27 -J eu
bash <dir que te indique>/subir.sh
rm -rf <ese dir>
```

El `-J eu` es obligatorio porque el bucket se creó con jurisdicción europea:
esos buckets viven en un espacio de nombres aparte y, sin el flag, wrangler
responde «the specified bucket does not exist» aunque el bucket se vea en el
panel. El binding de Pages también tiene que llevar la jurisdicción. D1 no
usa jurisdicciones: solo afecta a los comandos de R2.

El importador se niega a escribir dentro del repo.

`subir.sh` mantiene un `_roster.txt` en el bucket con los alumnos de la
última carga. En la siguiente, borra de R2 las fotos de quien ya no está
antes de subir las nuevas: R2 no tiene «borra lo que sobra», y sin esto
las imágenes de alumnos de cursos pasados se acumularían indefinidamente.
Son datos de menores; la retención importa tanto como el acceso.

`scripts/tutoria_orla_local.py` genera, de la misma orla, un HTML
autocontenido en `~/Tutoria` que funciona sin conexión. Sirve como copia
de trabajo o respaldo, pero **cada copia es otro sitio donde hay datos de
menores**: si la generas, no la dejes olvidada ni sin cifrar.

Los scripts de post-proceso (`add_og_tags`, `add_jsonld`, `add_hreflang`,
`add_search`, `add_skiplink`, `add-lang-persist-script`) **saltan** `panel/`
y `tutoria/`. `robots.txt` las excluye y `_headers` les pone `noindex` +
`no-store`.

## Importadores de tutoría: los datos NO pasan por el repo

Tres scripts leen los PDF que da el centro y dejan el resultado en D1:

```
tutoria_import_orla.py       la orla → fichas + fotos (R2)
tutoria_import_notes.py      las juntas de evaluación → notas del curso anterior
tutoria_import_contactes.py  el listado de direcciones y teléfonos
tutoria_import_fitxa.py      el Forms de la ficha del alumno del primer día
```

Todos siguen las mismas reglas, que no son opcionales:

- **Escriben fuera del repositorio.** El SQL intermedio va a un directorio
  temporal y se comprueba: si `--out` cae dentro del repo, el script se
  niega y sale con error. Este repo es público y tiene forks.
- **No sacan datos por pantalla.** Informan de recuentos («25 leídos, 25 con
  dirección»), nunca de nombres, direcciones ni teléfonos: el historial de
  la terminal es otro sitio donde no deben quedarse.
- El SQL se sube con `wrangler d1 execute` y se borra a continuación.

### Formas que hay que respetar al escribir en una ficha

- `familia` es una **lista JSON**, no texto: `[{nom, relacio, telefon,
  email, notes}]`. La plantilla está en `tutoria/fitxa/index.html`; una
  cadena ahí deja la pestaña Família en blanco.
- `naixement` alimenta un `<input type="date">`: tiene que ir en ISO
  (`aaaa-mm-dd`). El formato dd/mm/aaaa de los listados no se ve.
- `telefon` es el **del alumno**. Los teléfonos del listado de direcciones
  son de la familia y van a `contacte` («contacte ràpid»): el listado da
  Tel 1, Tel 2 y Mòbil sin decir de quién es cada uno, así que repartirlos
  entre padre y madre sería inventar.
- La clave de la ficha es `slug("Cognoms Nom")`, la misma que genera
  `tutoria_import_orla.py`. Si un nombre no cuadra con el de la orla, el
  UPDATE no encuentra nada y falla en silencio: por eso los scripts cuentan
  a cuántos han llegado.


### La ficha inicial la rellena el alumno, no el tutor

La primera tutoría el alumno contesta un Microsoft Forms (las preguntas
están en `scripts/tutoria_import_fitxa.py`, en `CAMPS`, en el mismo orden).
La exportación a Excel se pasa por el importador y acaba en la pestaña
«Fitxa inicial» de la ficha. Tres cosas que no son negociables:

- Los UPDATE van con `COALESCE(NULLIF(<valor>, ''), <columna>)`: una
  pregunta que el alumno deja en blanco **no borra** lo que ya había. Si
  vuelve a enviar el formulario, el importador avisa de los duplicados y
  gana el último envío.
- Las columnas se emparejan por el **número de pregunta** (`1.`, `2.`…),
  no por el texto: Forms añade sus propias columnas («Nombre», «Correo
  electrónico») y buscar por subcadena hace que «Nom» case con «Nombre».
- `salut` guarda alergias y enfermedades, y `situacio_nota` cosas de casa:
  es lo más sensible de toda la base. Vive detrás del gate como el resto
  de la ficha y no sale ni en volcados ni en la copia local.

Las columnas nuevas se crean con `scripts/sql/tutoria_fitxa_inicial.sql`.


### El plano del aula: lo que se ve es lo que se imprime

Las posiciones van en % del plano, y el plano mantiene la proporción 4:5
**también al imprimir**. Si le fijas una altura en centímetros, el folio sale
más ancho que alto, las filas se apelotonan casi un tercio respecto a las
columnas y el papel deja de parecerse a la pantalla. La altura la manda el
ancho del folio: así entra en un A4 y es fiel.

Los sitios son fijos —cinco por fila, seis filas— tanto con los botones de
colocar como arrastrando. Un plano torcido no se lee de un vistazo, que es
justo para lo que sirve la hoja.

Cómo se mira cada distribución (estilo de tarjeta, vista desde la mesa) se
guarda con ella en la columna `vista`, no solo en el navegador: la de trabajar
en pantalla y la del papel no se quieren ver igual. La columna es posterior a
la tabla, así que la API la escribe **aparte y a prueba de fallos**: si no
está, las posiciones se guardan igual y la vista se queda en el navegador. Se
añade con `scripts/sql/tutoria_aula_vista.sql`.




### Reuniones de nivel: una lista más en la ficha

Lo que el equipo docente dice de cada alumno en las reuniones de nivel va en
su ficha, con fecha, en la pestaña junto a Traspàs. Es una lista JSON como
`entrevistes` e `incidencies`, así que reutiliza `PLANTILLES` y `pintaLlista`:
añadir un apartado de este tipo es una entrada en `PLANTILLES`, una pestaña,
una sección y la columna.

La columna `reunions` es posterior a la tabla, y ahí hay una diferencia que
importa: las listas de siempre van en el UPDATE principal, pero si `reunions`
fuera con ellas y faltara la columna, **se caería el guardado de toda la
ficha**. Va aparte, en `LLISTES_NOVES`, con su try. Y como lo que se pierde
son notas recién escritas en una reunión, la respuesta lleva un `noves` que
dice si cada lista se guardó, y la página avisa en rojo — «Desat, però
reunions NO» — en vez de decir «Desat» y perderlas en silencio.

Se añade con `scripts/sql/tutoria_reunions.sql`.

### Grupos y optativas: `/tutoria/grups/`

La clase no va junta a todas partes: se reparte por niveles en matemáticas y
en inglés, y cada uno elige sus optativas. Eso vive en su propia sección, no
en la vista general de la orla: ahí el grupo era ruido sobre la foto.

Las columnas son **datos, no esquema**: él crea «Anglès», «Optativa 1r
trimestre» o lo que haga falta ese curso, y el valor de cada casilla es texto
libre, porque «Grup B», «Robòtica» y «Amb la Núria» son todas respuestas
válidas. Tablas en `scripts/sql/tutoria_grups.sql`.

Los **grupos de nivel** son la excepción: **no son columnas de esa tabla**,
porque no los decide él. Matemáticas se lee de `mates_alumnes`; el resto de
materias que reparten la clase —inglés, de momento— de
`tutoria_materia_grups` y `tutoria_materia_alumne`
(`scripts/sql/tutoria_materies.sql`).

Por qué inglés no va también a `mates_alumnes`: matemáticas tiene tablas
propias porque encima cuelga el cuaderno de notas de `/mates-2eso/`. De
inglés no lleva las notas, solo a qué grupo va cada alumno suyo, con quién y
dónde — y eso vale para cualquier materia que reparta la clase. Por eso la
tabla lleva el nombre de la materia **dentro**, en vez de una tabla por
materia: añadir tecnología el curso que viene son INSERTs, no un `ALTER`.

Otra cosa que la tabla de mates no podía dar: **la clave es `grup`, no
`nivell`**. Inglés tiene tres grupos «Standard» y dos «Baix», así que el
nivel solo no distingue de cuál se habla.

Lo único editable desde tutoría es **el aula**, que cambia y el reparto no.
La de mates tampoco: esa fila es la misma que usa el cuaderno de notas y se
pone en `/mates-2eso/`; aquí solo se ve. Una sesión de tutoría puede mirar a
qué grupo va cada uno, nunca tocarle una nota.

Las dos páginas que lo miran —la ficha de un alumno y la parrilla de
grupos— lo piden **para la clase entera de una sola vez**, con
`functions/tutoria/_nivells.js`. Son veintisiete alumnos: veintisiete
peticiones para pintar una tabla no tienen ningún sentido.

Un detalle que costó un 500: el id de una columna se construía con el segundo
de creación, así que dos columnas hechas dentro del mismo segundo chocaban de
clave primaria. Ahora lleva además una cola al azar. Lo mismo pasaba en el
cuaderno de notas.

## Matemáticas de 2º de ESO: los grupos de nivel

Los cinco grupos-clase de 2º se reparten en seis grupos de nivel (Alt, Mig 1,
Mig 2, Mig 3, Baix 1, Baix 2), uno por profesor. Àlex lleva **Mig 3**. Vive en
la misma base que tutoría porque las dos cosas se miran juntas: de cada alumno
de 2º ESO E quiere saber a qué grupo de mates va, con quién y en qué aula.

```
scripts/sql/mates_schema.sql       mates_grups · mates_alumnes · mates_activitats · mates_notes
scripts/mates_import_nivells.py    el Excel de niveles → D1
functions/mates-2eso/              la zona privada: gate, login y la API del cuaderno
functions/tutoria/_nivells.js      lectura compartida: mates + el resto de materias
functions/tutoria/api/nivells.js   solo lectura: a qué grupo va cada tutorando
mates-2eso/                        el cuaderno de notas de su grupo
```

Cosas que no son negociables:

- **La clave que cruza las dos tablas es el slug** `slug("Cognoms Nom")`, el
  mismo que genera `tutoria_import_orla.py`. Es lo que permite que la ficha de
  tutoría sepa el grupo de mates sin duplicar columnas. Si un nombre no cuadra,
  la ficha dice «Encara no assignat» y calla: por eso el importador cuenta
  cuántos ha leído de cada clase.
- **El aula no viene del centro**: la pone él desde `/mates-2eso/`, es del
  grupo entero y volver a pasar el importador no la borra. En la ficha del
  alumno sale en solo lectura, que editarla 27 veces sería absurdo.
- **Las notas son TEXT**, no números: ahí tiene que caber un 7,5 y también un
  «NP». La media solo promedia lo que es número.
- El peso de cada columna es el **porcentaje de la nota final** que vale, no
  un peso relativo. A mitad de curso la nota se reparte entre el porcentaje
  ya puesto —un 7 sobre el 40% hecho es un 7, no un 2,8— y se dice cuánto
  cubre («6,80 del 100 %»). Debajo de la tabla, la suma de los porcentajes,
  en verde si dan 100. Una columna nueva nace con 0 %: es él quien decide
  cuánto vale, y el aviso se ve enseguida.
- Añadir o borrar una columna recarga la tabla, así que **antes se guarda lo
  tecleado**. Si no, escribías una columna de notas, añadías la siguiente
  actividad y las perdías todas.

### El cuaderno de evaluación de cada asignatura

Todas las asignaturas del curso tienen su zona privada con el mismo cuaderno:
`/mates-2eso/`, `/mates-3eso/`, `/mates-4eso/`, `/mates-1btl/` y `/mates-ib/`.
Sirve para evaluar (la tutoría es otra cosa): los alumnos del grupo, que se
añaden y se quitan desde la página; una pestaña por trimestre, con sus
actividades y sus porcentajes, que suman 100 dentro de cada trimestre; y la
evaluación final, con la nota de los tres trimestres y la media de los tres.

```
scripts/build_quaderns.py          la lista de zonas → páginas y functions de cada una
scripts/quadern_plantilla.html     la página, una sola para todas
functions/_quadern.js              la API del cuaderno (fesQuadern)
functions/_entrada.js              login y logout de las zonas (fesLogin, fesLogout)
```

- Las páginas y los `functions/<zona>/` que salen de `build_quaderns.py` no se
  editan a mano: se cambia la plantilla o `_quadern.js` y se vuelve a pasar.
- Todas usan las tablas `mates_*`. Cada grupo dice de qué zona es
  (`mates_grups.materia`) y cada zona solo lee y escribe sus grupos. Una zona
  sin grupos crea el suyo vacío la primera vez que se abre.
- Las columnas `materia` y `trimestre` las añade `_quadern.js` solo, la
  primera vez: no hay que pasar nada por wrangler.
- Un alumno solo puede estar en un grupo por curso (la clave es el slug de
  «Cognoms Nom», el de la tutoría). Quitarlo del grupo borra sus notas de ese
  grupo.

### Zonas privadas: una por asignatura, un solo usuario

Cada zona privada es una carpeta de primer nivel con su gate y su cookie.
Ahora mismo `/tutoria/` y `/mates-2eso/`, y van a venir más: la idea es una
por asignatura que lleve, con el nombre **`<materia>-<curso>`** para que
escale (`mates-3eso`, `mates-4eso`…).

Lo que comparten es el usuario, la contraseña y el secreto que firma el
testigo: `TUTORIA_USER`, `TUTORIA_PASS` y `TUTORIA_SECRET` valen para todas,
porque es la misma persona entrando a varias cosas suyas. Lo que NO comparten
es la sesión: cada una tiene su cookie con `Path` a su carpeta
(`tutoria_session`, `mates2eso_session`…).

**Para añadir una asignatura nueva** hacen falta cinco cosas, y ninguna es
tocar la autenticación:

1. `functions/<zona>/_auth.js` — diez líneas: `fesSessio("<zona>_session", "/<zona>")`.
2. `functions/<zona>/_middleware.js` — diez líneas: `porta(context, ZONA)`.
3. `functions/<zona>/api/login.js` y `logout.js` — copia de los de mates,
   cambiando la ruta de vuelta.
4. La carpeta `<zona>/` con la página, y su bloque en `_headers`.
5. **La línea en `scripts/_zones_privades.py`**, que es de donde salen los
   seis scripts de post-proceso y el `robots.txt` que genera
   `build_sitemap.py`. Si se olvida, el post-proceso le mete OG y skip-links
   a páginas que no los quieren, y la zona acaba en el `robots.txt` público
   sin `Disallow`.

Consecuencias que hay que respetar:

- Se entra y se sale de cada una por separado. Una sesión de mates no abre la
  tutoría ni al revés, y ninguna de las dos cookies viaja a la parte pública.
- El porter y la página de login están una sola vez, en `functions/_zona.js`,
  parametrizados por zona; las piezas de sesión, en `functions/_sessio.js`.
  Añadir una tercera zona es un `_auth.js` y un `_middleware.js` de diez
  líneas cada uno.
- **Las notas solo se tocan desde `/mates-2eso/`.** La tutoría tiene su propio
  endpoint de solo lectura (`functions/tutoria/api/nivells.js`) que responde a
  qué grupo va cada alumno y nada más: con una sesión de tutoría no se puede
  escribir una nota.
- Al añadir una zona hay que meterla en las listas de salto de los seis
  scripts de post-proceso, en `robots.txt`, en el `robots.txt` que genera
  `build_sitemap.py` y en `_headers`. Si no, el post-proceso le mete OG y
  skip-links a páginas que no los quieren.


### Migraciones de D1: `--file` se para al primer error

`wrangler d1 execute --file` **aborta en el primer error y no ejecuta el
resto**. Y D1 no tiene `ALTER TABLE ... IF NOT EXISTS`, así que un fichero de
`ALTER` ya aplicado revienta en su primera línea («duplicate column name») sin
tocar nada más. No deja nada a medias, pero **no sirve para completar una
migración parcial**: para eso hay que lanzar a mano las líneas que falten.

Los ficheros de `CREATE TABLE IF NOT EXISTS` sí son idempotentes y se pueden
repasar cuando se quiera.

Para saber qué hay puesto sin adivinar:

```
npx wrangler d1 execute tutoria --remote --command "SELECT
 (SELECT COUNT(*) FROM pragma_table_info('tutoria_alumnes') WHERE name='reunions') AS reunions,
 (SELECT COUNT(*) FROM pragma_table_info('tutoria_alumnes') WHERE name='ciutat') AS fitxa_inicial,
 (SELECT COUNT(*) FROM pragma_table_info('tutoria_aules') WHERE name='vista') AS aula_vista,
 (SELECT COUNT(*) FROM sqlite_master WHERE name='tutoria_agrupaments') AS grups,
 (SELECT COUNT(*) FROM sqlite_master WHERE name='mates_alumnes') AS mates,
 (SELECT COUNT(*) FROM sqlite_master WHERE name='tutoria_materia_grups') AS materies"
```

## Cloudflare: qué es qué

- **Pages `alexreyes-web`** — el proyecto que sirve alexreyes.es y despliega
  este repo en cada push a `main`. Aquí viven las variables de entorno y los
  bindings de las Functions (`/panel/`, `/tutoria/`). Existe otro proyecto
  llamado `alexreyes-es`: **no es este**. Si dudas, mira cuál tiene el dominio
  `alexreyes.es` en Custom domains y un deploy reciente.
- **Worker `panel-push`** — avisos Web Push del Centro de Mando. Se despliega
  aparte con `npx wrangler deploy` desde `workers/panel-push/`.
- **D1 y R2** — `tutoria` (fichas) y `tutoria-fotos` (imágenes), enlazados a
  Pages como `TUTORIA_DB` y `TUTORIA_FOTOS`.

## /ib-preguntas/ — preguntas de exámenes oficiales del IB

Material con copyright del IB: solo lo ven los alumnos de IB de Àlex.

- **Acceso, sin Cloudflare Access** (Àlex, 10/12/2026: no quiere entrar dos veces;
  «en Aunova lo hace sin ello»). Los alumnos entran **escribiendo su correo**
  (Àlex, 11/12/2026): solo vale si está en la variable de Pages `IB_CORREUS`
  (separados por comas). Los correos NUNCA van al repositorio (es público), ni a
  la memoria ni a ningún archivo: solo a esa variable, que pone Àlex. La sesión
  guarda una huella HMAC del correo, no el correo; quitarlo de la lista la anula.
  El enlace de clase `/ib-preguntas/entra?c=<código>` sigue valiendo de reserva.
  Àlex entra desde su zona
  `/mates-ib/` («Preguntes d'examen» → `/mates-ib/api/preguntes`, que ya exige su
  login y le abre la sesión de profesor); arriba de la página ve la dirección
  para los alumnos y cuántos correos tienen acceso. Todo en `functions/ib-preguntas/_porta.js`: cookie `ibpreg_session`
  (Path=/ib-preguntas, 30 días) firmada con `TUTORIA_SECRET`. El código sale de
  ese secreto por HMAC; para cambiarlo (un enlace que ha corrido), poner
  `IB_PREGUNTES_VERSIO` en Pages con otro valor: las sesiones de alumnos viejas
  dejan de valer.
- **Banco transcrito** (Àlex, 10/12/2026: «más que PDF, los ejercicios por unidades
  y por contenidos NM o TANS»): las preguntas van en HTML + KaTeX en
  `banco/index.json` (unidades) y `banco/<unidad>.json` (contenidos con su nivel
  NM/TANS, preguntas, apartados de otras unidades marcados `fuera` y solución
  resumida del markscheme), dentro del bucket R2 privado `ib-preguntas` (binding
  `IB_PREGUNTAS`). Salen por `functions/ib-preguntas/banco/[fitxer].js` y
  `ib-preguntas/index.html` las pinta en arxiu (unidad → contenido). Una pregunta
  es TANS si alguno de sus contenidos lo es.
- **PDF originales**: el mismo bucket, claves `u13/<convocatoria>_<prueba>_Qnn.pdf`,
  enlazados como «PDF original» (por las figuras).
- Se sube todo con `scripts/ib_preguntas_puja.sh <carpeta fuera del repo>`
  (`banco/*.json` y `pdf/*.pdf`). **Ningún PDF ni texto de enunciado del IB entra
  en el repo**: la página es solo la estructura que pinta lo que llega de R2.
- Fuera del sitemap, `Disallow` en robots y `noindex` en `_headers`; ningún
  enlace público apunta aquí. Àlex entra desde su zona privada `/mates-ib/`
  (enlace «Preguntes d'examen», `enllacos` en `build_quaderns.py`); los alumnos,
  con la dirección (Àlex, 10/12/2026).

## Reglas de seguridad recurrentes

- Nada de credenciales en el repo (`.gitignore` ya cubre `.env`, `*.key`).
- Scripts SRI en KaTeX siempre presentes (los templates ya los traen).
- El `_headers` del root mantiene CSP, HSTS, X-Frame, Referrer-Policy.
- `/editor/` está protegido con Cloudflare Access; no quitar.

## Convención visual (CCSS pattern)

- `exam-header` con `section-label` + `tag tag-orange` + `<h1>` + intro.
- Secciones: `<div class="seccion-aula"><h2><span class="num">N</span>Título</h2>`.
- Apartados: `<div class="ejercicio">` con pill `.num` verde (#10b981, border-radius 99px).
- Soluciones colapsables: `<details class="solucion"><summary>Solución</summary>`.
- Toolbar PDF en fichas: `.fitxa-toolbar` con `.fitxa-btn-primary` (purple)
  y `.fitxa-btn-secondary` (white).
- Sin "Ver unidad detallada" duplicada.

## Hubs de asignatura: formato arxiu y ancho adaptable

**Inicio, Calendario e Información (Àlex, 04/12/2026).** Los hubs del curso vivo
(y la promoción viva de IB) abren en «Inicio»: la unidad de ahora, el próximo
examen, los deberes, la última clase con sus apuntes y lo que viene. Además,
«Calendario» (clases, exámenes, entregas y deberes) e «Información» (la ficha y
la página `/info/`, dentro del arxiu). Todo en `assets/js/materia.js` y sale
**solo del flujo de GoodNotes**, nunca de Aunova: `assets/data/docencia-agenda.json`,
que escribe `scripts/build_agenda.py` con las clases de `data/manuscrits.json` y
los deberes, exámenes y entregas de `data/agenda.json`. `/docencia/` agrupa las
materias por curso, sin buscadores y con el archivo plegado
(`scripts/build_docencia_index.py`), y enseña el mismo resumen.

(Propuesta del 04/12/2026, PR «formato arxiu».) Sustituye a la antigua regla
«sin grid en hubs, sin TOC sticky» **solo** en los hubs de asignatura:

- Los hubs regulares (`build_active_subjects.py`, `render_regular_hub`) usan el
  **arxiu**, el mismo patrón que el arxivador de Aunova: índice de unidades a la
  izquierda (pegado arriba al hacer scroll) y la unidad elegida a la derecha
  (material, lista de apuntes por apartados y exámenes). La unidad va en la
  dirección (`#u04`); de entrada, la que toca ahora. En el móvil, primero el
  índice y después la unidad con «‹». Clases `.arx*` en `style.css`.
- **Ancho**: la barra, el pie, `/docencia/` y los hubs usan `.container.ample`
  (hasta `--ample`, 1480px). Las páginas de lectura (apuntes, exámenes) se
  quedan en `.container` (1100px).
- **`/docencia/`** también es un arxiu (HTML a mano en los 3 idiomas): a la
  izquierda las asignaturas del curso, los bancos y el archivo; a la derecha la
  elegida con sus unidades (de `assets/data/docencia-unitats.json`, que escribe
  `build_active_subjects.py`) y el número de apuntes de cada una. Una asignatura
  nueva es una entrada `.arx-i` más en el índice, no una tarjeta.
- **Excepción: Juegos y curiosidades** (Àlex, 16/12/2026): el hub `/docencia/juegos/` y su
  panel en `/docencia/` van en tarjetas con icono (`targetes()` de `build_jocs.py`, una sola lista
  para los dos; `build_docencia_index.py` la importa). Un juego nuevo: su ficha en `_totes()`, su sitio en
  `SECCIONS` (las 7 secciones), su nivel en `NIVELLS` (tots / eso / btl, para el filtro del hub) y su icono en
  `ICONES_JOCS`; `fitxes()` se para si falta alguno.
- **Menos tarjetas** (Àlex, 04/12/2026: «en vez de tanta card»): los datos de la
  asignatura (`.info-grid`) son una sola franja con separadores; no se añaden
  rejillas de tarjetas nuevas donde una lista o un arxiu sirven.
- **Color de sección** (Àlex, 04/12/2026): `--accent` vale verde en Docencia y
  lila en Doctorado, y lo decide el enlace activo de la barra
  (`:root:has(.nav-links a.nav-active[href$="/docencia/"])`), sin tocar HTML.
  Lo usan la barra, la etiqueta de la cabecera, la entrada elegida del arxiu,
  los números, los botones y la franja de datos. Para colorear algo por
  sección, `var(--accent)`; nunca el verde o el lila escritos a mano.

**Rediseño del 10/12/2026** (Àlex: «algo le falla»; propuesta aprobada con vista
previa). Sustituye al «arxiu sobre gris» del 04/12:

- **Página blanca, sin hoja**: el arxiu ya no es un folio con borde y sombra sobre
  gris; una línea separa el índice del contenido.
- **Cabecera compacta** (`hub_cap_html`): título, una línea de datos con el curso
  como pastilla «Curs 2026–27 ▾» (abre los cursos archivados) y «Àrea privada»
  como enlace discreto. Sin etiqueta de sección ni etiqueta naranja del año.
- **Inicio** (`materia.js`): «Ara som a la unitat 4 de 10» con barra de progreso
  sobre el TOTAL del curso (`total_unitats`, de la franja «Unitats»), los deberes
  en un bloque verde claro y dos listas, «Pròximament» y «Últimes classes». Unos
  deberes sin fecha dicen «Propera classe», no el día que se pusieron. Sin examen,
  una línea gris, no una casilla.
- **Unidad**: el material en una franja, los apuntes en filas con la fecha en su
  columna y los exámenes como filas con enlaces verdes (`.exam-fila`), no tarjetas.
- **Una sola voz**: etiquetas en Inter, sin mayúsculas espaciadas ni monoespaciada;
  iconos de línea (`Materia.ic`), **ningún emoji**. El verde de texto y botones es
  `--accent-ink` (#047857), que contrasta sobre blanco.
- **Idioma**: TODO va en los 3 idiomas, también las materias que se dan en catalán
  (Àlex, 14/12/2026): castellano en la raíz, catalán en `/ca/` e inglés en `/en/`, con
  los mismos slugs. Ya no hay páginas con el catalán en la raíz ni ES apagado.
- **Móvil**: las secciones son pestañas arriba y el contenido se ve al entrar.

Si modificas estilos visuales, edita `/assets/css/aula.css` (no inline). Los
colores de las cajas de los apuntes están en `/assets/css/apunts.css` (ver
«Código de colores de los apuntes»).
- Segunda ronda (10/12/2026): el IB ya no tiene pantalla para elegir promoción; /docencia/ib-ai/ redirige a la promoción viva (`_redirects` + página stub) y la promoción se elige en el hub con la misma pastilla que el curso (`promo_picker_html`). Botones de Docència: una familia (primario lleno `--accent-ink`, tonal `.btn-tonal`, secundario con borde), 2.5rem de alto y radio 8px. «Obre la matèria» es tonal, a la derecha del título (que también enlaza). HL/SL es un control segmentado. Avisos e info-grid de cursos archivados, sin cajas ni barra de color.

