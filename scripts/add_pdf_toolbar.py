#!/usr/bin/env python3
"""add_pdf_toolbar.py — Botones «Descargar en PDF» en apuntes y fichas de /aula/.

Qué hace: en cada página de contenido de apuntes o de ejercicios (árbol raíz,
/ca/ y /en/) inserta, justo debajo de la cabecera `.exam-header`, una barra

    <div class="pdf-toolbar" data-pdf-toolbar data-pdf-base="…" data-pdf-solutions="0|1">

con un botón de descarga del PDF o, si la página lleva soluciones plegadas,
dos botones: PDF sin soluciones y PDF con soluciones. Los PDF los genera después
`scripts/build_pdfs.js`, que lee precisamente estos atributos para saber qué
páginas convertir y qué variantes producir (la barra es la única fuente de
verdad: si una página no la lleva, no tiene PDF).

Nombres de fichero, al lado del HTML:
    03-bayes.html             → 03-bayes.pdf  y  03-bayes-soluciones.pdf
    ejercicios/voronoi/index.html → voronoi.pdf y voronoi-soluciones.pdf
El sufijo va en el idioma de la página (soluciones / solucions / solutions).

Qué páginas NO se tocan (y por qué):
  - índices: el general de apuntes, los de unidad (listas de secciones) y los
    hubs de fichas (`.exam-list`). No tienen contenido propio.
  - los ejercicios sueltos `N.html` de una colección de clase: su índice recibe
    la barra con data-pdf-collection="1" y el PDF junta todos los ejercicios.
  - páginas con PDFs hechos a mano (un `<a class="pdf-download">` a un .pdf de
    su misma carpeta): ya ofrecen su descarga.
  - páginas con el comentario `<!-- pdf-toolbar: off -->`.

Idempotente: la barra va entre los marcadores `<!-- pdf-toolbar:start -->` y
`<!-- pdf-toolbar:end -->` y se regenera en cada pasada (si cambia el idioma,
el nombre o aparecen/desaparecen soluciones, la barra se actualiza). También
retira las toolbars antiguas `.fitxa-toolbar` que apuntaban a un
`original-enunciados.pdf` que nunca existió.

Uso:
    python3 scripts/add_pdf_toolbar.py            # informe: qué cambiaría
    python3 scripts/add_pdf_toolbar.py --apply    # escribe
    python3 scripts/add_pdf_toolbar.py --apply fichero.html…   # solo esos

Después:  node scripts/build_pdfs.js   (genera o actualiza los PDF).
"""
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
TREES = [REPO / "aula", REPO / "ca" / "aula", REPO / "en" / "aula"]

START = "<!-- pdf-toolbar:start -->"
END = "<!-- pdf-toolbar:end -->"
OFF = "<!-- pdf-toolbar: off -->"

LABELS = {
    "es": {"one": "Descargar en PDF", "sin": "PDF sin soluciones", "con": "PDF con soluciones", "suf": "soluciones"},
    "ca": {"one": "Descarrega en PDF", "sin": "PDF sense solucions", "con": "PDF amb solucions", "suf": "solucions"},
    "en": {"one": "Download as PDF", "sin": "PDF without solutions", "con": "PDF with solutions", "suf": "solutions"},
}

ICON = ('<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>'
        '<polyline points="14 2 14 8 20 8"/><line x1="12" y1="12" x2="12" y2="18"/><polyline points="9 15 12 18 15 15"/></svg>')

RE_LANG = re.compile(r'<html[^>]*\blang="([a-z]{2})', re.I)
RE_TAG = re.compile(r"<(/?)([a-zA-Z][a-zA-Z0-9-]*)[^>]*?(/?)>")
VOID = {"br", "img", "hr", "input", "source", "wbr", "meta", "link", "area", "base", "col", "embed", "track", "param"}

# Marcas de que la página lleva alguna solución (plegada o no).
RE_SOL_CLASS = re.compile(
    r'class="[^"]*(?<![\w-])(?:apart-solution|solucion-cuerpo|apartado-sol|solucion|solution)(?![\w-])[^"]*"')
RE_SOL_SUMMARY = re.compile(
    r"<summary[^>]*>\s*(?:<[^>]+>\s*)*(?:Mostrar|Ver|Veure|Show|See|Solución|Solució|Solution|Resolución|Resolució)", re.I)
# Enlace a un PDF hecho a mano (misma carpeta).
RE_PDF_LINK = re.compile(r'<a\b[^>]*\bhref="([^"]+\.pdf)"[^>]*>', re.I)


def find_block_end(html: str, start: int) -> int:
    """Índice justo después del cierre del elemento que abre en `start`."""
    depth = 0
    for m in RE_TAG.finditer(html, start):
        closing, name, selfclose = m.group(1), m.group(2).lower(), m.group(3)
        if name in VOID or selfclose:
            continue
        if closing:
            depth -= 1
            if depth == 0:
                return m.end()
        else:
            depth += 1
    return -1


def strip_markers(html: str) -> str:
    """Quita una barra anterior: es el inverso exacto de la inserción ("\n\n" + bloque con sangría)."""
    a = html.find(START)
    if a == -1:
        return html
    b = html.find(END, a)
    if b == -1:
        return html
    b += len(END)
    while a > 0 and html[a - 1] in " \t":
        a -= 1
    for _ in range(2):
        if a > 0 and html[a - 1] == "\n":
            a -= 1
    return html[:a] + html[b:]


def strip_legacy_toolbar(html: str) -> str:
    """Toolbars antiguas (.fitxa-toolbar) con enlaces a original-enunciados.pdf inexistente."""
    while True:
        m = re.search(r'<div class="fitxa-toolbar">', html)
        if not m:
            return html
        end = find_block_end(html, m.start())
        if end == -1:
            return html
        block = html[m.start():end]
        if "original-enunciados.pdf" not in block:
            return html
        a = m.start()
        while a > 0 and html[a - 1] in " \t":
            a -= 1
        b = end
        while b < len(html) and html[b] == "\n":
            b += 1
        html = html[:a] + html[b:]


def page_lang(html: str) -> str:
    m = RE_LANG.search(html)
    return m.group(1).lower() if m else "es"


def has_solutions(html: str) -> bool:
    body = html[html.find("<body"):] if "<body" in html else html
    return bool(RE_SOL_CLASS.search(body) or RE_SOL_SUMMARY.search(body))


def has_handmade_pdf(html: str) -> bool:
    """¿Enlaza la página a un PDF hecho a mano (en cualquier carpeta, también la de otro idioma)?"""
    for m in RE_PDF_LINK.finditer(html):
        tag, href = m.group(0), m.group(1)
        if "pdf-download" not in tag and "download" not in tag:
            continue
        if href.rsplit("/", 1)[-1].startswith("original-"):
            continue  # los antiguos original-*.pdf de fichas nunca llegaron a existir
        return True
    return False


def classify(path: Path):
    """Devuelve (kind, reason). kind ∈ {'page','collection',None}."""
    rel = path.relative_to(REPO).as_posix()
    parts = rel.split("/")
    body = parts[2:] if parts[0] in ("ca", "en") else parts[1:]
    if len(body) < 3:
        return None, "fuera de apuntes/ejercicios"
    kind_dir = body[1]
    inner = body[2:]
    name = inner[-1]
    html = path.read_text(encoding="utf-8")
    if OFF in html:
        return None, "pdf-toolbar: off"
    if 'class="question-cards"' in html:
        return None, "listado de tarjetas sin enunciados"
    if kind_dir == "apuntes":
        if len(inner) == 1:
            return None, "índice general"
        if name == "index.html" and not re.match(r"^(NM|TANS|SL|HL)-\d", inner[0], re.I):
            return None, "índice de unidad"
    elif kind_dir == "ejercicios":
        if len(inner) == 1:
            return None, "hub de fichas"
        if name == "index.html":
            if 'class="exam-list"' in html:
                return None, "hub de fichas"
            if 'class="ej-list"' in html:
                return "collection", ""
        else:
            idx = path.parent / "index.html"
            if idx.exists() and 'class="ej-list"' in idx.read_text(encoding="utf-8"):
                return None, "ejercicio suelto de una colección (el PDF va en el índice)"
    else:
        return None, "fuera de apuntes/ejercicios"
    # ojo: hay que ignorar nuestra propia barra, o se tomaría por un PDF hecho a mano
    if has_handmade_pdf(strip_markers(html)):
        return None, "ya tiene PDF hecho a mano"
    return "page", ""


def toolbar_html(lang: str, href_dir: str, base: str, solutions: bool, collection: bool) -> str:
    L = LABELS.get(lang, LABELS["es"])
    attrs = (f'class="pdf-toolbar" data-pdf-toolbar data-pdf-base="{base}" '
             f'data-pdf-solutions="{1 if solutions else 0}"' + (' data-pdf-collection="1"' if collection else ""))
    if solutions:
        links = (f'  <a href="{href_dir}/{base}.pdf" class="pdf-download" download>{ICON} {L["sin"]}</a>\n'
                 f'  <a href="{href_dir}/{base}-{L["suf"]}.pdf" class="pdf-download" download>{ICON} {L["con"]}</a>\n')
    else:
        links = f'  <a href="{href_dir}/{base}.pdf" class="pdf-download" download>{ICON} {L["one"]}</a>\n'
    return f"{START}\n<div {attrs}>\n{links}</div>\n{END}\n"


def insertion_point(html: str) -> int:
    m = re.search(r'<(?:div|header) class="exam-header[^"]*"[^>]*>', html)
    if m:
        end = find_block_end(html, m.start())
        if end != -1:
            return end
    m = re.search(r'<div class="breadcrumb"[^>]*>', html)
    if m:
        end = find_block_end(html, m.start())
        if end != -1:
            return end
    m = re.search(r'<main[^>]*>\s*<div class="container"[^>]*>', html)
    return m.end() if m else -1


def process(path: Path, apply: bool, report: list) -> bool:
    kind, reason = classify(path)
    rel = path.relative_to(REPO).as_posix()
    if kind is None:
        original = path.read_text(encoding="utf-8")
        if START in original:
            cleaned = strip_markers(original)
            report.append(("write" if apply else "would", rel, f"retiro la barra ({reason})"))
            if apply:
                path.write_text(cleaned, encoding="utf-8")
            return True
        report.append(("skip", rel, reason))
        return False
    original = path.read_text(encoding="utf-8")
    html = strip_legacy_toolbar(strip_markers(original))
    lang = page_lang(html)
    base = path.parent.name if path.name == "index.html" else path.stem
    href_dir = "/" + path.parent.relative_to(REPO).as_posix()
    sols = has_solutions(html)
    if kind == "collection" and not sols:
        # las colecciones de clase llevan la solución en cada N.html
        sols = any(has_solutions(p.read_text(encoding="utf-8"))
                   for p in path.parent.glob("[0-9]*.html"))
    block = toolbar_html(lang, href_dir, base, sols, kind == "collection")
    pos = insertion_point(html)
    if pos == -1:
        report.append(("error", rel, "no encuentro dónde insertar (sin exam-header ni container)"))
        return False
    indent = "    "
    new = html[:pos] + "\n\n" + "\n".join(indent + l if l else l for l in block.rstrip("\n").split("\n")) + html[pos:]
    if "assets/css/examenes.css" not in new and "/style.css" not in new:
        report.append(("warn", rel, "no carga style.css ni examenes.css: la barra saldrá sin estilo"))
    if new == original:
        report.append(("ok", rel, "ya al día"))
        return False
    tag = "collection" if kind == "collection" else ("page+sol" if sols else "page")
    report.append(("write" if apply else "would", rel, f"{tag} · {lang} · {base}"))
    if apply:
        path.write_text(new, encoding="utf-8")
    return True


def targets(args):
    if args:
        return [Path(a).resolve() for a in args]
    out = []
    for tree in TREES:
        if not tree.exists():
            continue
        for p in sorted(tree.rglob("*.html")):
            parts = p.relative_to(REPO).parts
            if "apuntes" in parts or "ejercicios" in parts:
                out.append(p)
    return out


def main():
    argv = sys.argv[1:]
    apply = "--apply" in argv
    quiet = "--quiet" in argv
    files = targets([a for a in argv if not a.startswith("--")])
    report = []
    changed = 0
    for p in files:
        try:
            if process(p, apply, report):
                changed += 1
        except Exception as e:  # noqa: BLE001
            report.append(("error", p.relative_to(REPO).as_posix(), repr(e)))
    counts = {}
    for status, rel, msg in report:
        counts[status] = counts.get(status, 0) + 1
        if quiet and status in ("ok", "skip"):
            continue
        if status == "skip" and msg in ("índice de unidad", "índice general", "hub de fichas",
                                        "ejercicio suelto de una colección (el PDF va en el índice)"):
            continue
        print(f"  [{status:5s}] {rel}  — {msg}")
    print("\nResumen:", ", ".join(f"{k}={v}" for k, v in sorted(counts.items())))
    if not apply and counts.get("would"):
        print("(sin --apply no se escribe nada)")
    sys.exit(1 if counts.get("error") else 0)


if __name__ == "__main__":
    main()
