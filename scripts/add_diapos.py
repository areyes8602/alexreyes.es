#!/usr/bin/env python3
"""add_diapos.py — engancha la vista de diapositivas a páginas de apuntes.

Pone, antes de </body>, el script de la vista de presentación:

    <!-- diapos:start --><script defer src="/assets/js/diapositivas.js?v=…"
        data-pdf="/…/<slug>-diapositivas.pdf"></script><!-- diapos:end -->

El PDF se llama como la carpeta de la página (o como el fichero, si no es un index.html), con el sufijo en su idioma
(-diapositivas, -diapositives, -slides), y lo genera scripts/build_diapos.js.
Idempotente: si la página ya lo lleva, lo reescribe.

Uso:
    python3 scripts/add_diapos.py aula/ib-ai-hl/apuntes/u13-distribuciones   (carpetas o .html)
    python3 scripts/add_diapos.py --off <ruta>     lo quita
Las rutas son de la raíz: el script aplica también /ca/ y /en/ si existen.
No se pone en las portadas de unidad (índices con la lista de apartados).
"""
import re
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SUFIX = {"es": "diapositivas", "ca": "diapositives", "en": "slides"}
BLOC = re.compile(r"\n?<!-- diapos:start -->.*?<!-- diapos:end -->", re.S)


def es_portada(f: Path, html: str) -> bool:
    # Portada de unidad: no hay <article class="question-block"> o la carpeta tiene
    # subcarpetas de apartados con su index.html (p. ej. u13-distribuciones/).
    if 'class="question-block' not in html:
        return True
    # Listados (manuscritos de clase en PDF, fichas) y páginas sin cajas de apuntes.
    if 'class="exam-list' in html or "manuscrit" in f.parent.name:
        return True
    if not re.search(r'class="[^"]*\b(def-box|prop-box|tip-box|warn-box|example-box|exercise|apunt-section|seccion-aula)\b', html):
        return True
    if f.name != "index.html":
        return False
    return any((d / "index.html").exists() for d in f.parent.iterdir() if d.is_dir())


def pagines(arg: str):
    p = (REPO / arg).resolve()
    if p.is_file():
        yield p
        return
    for f in sorted(p.rglob("*.html")):
        yield f


def versions(f: Path):
    rel = f.relative_to(REPO)
    yield f
    for pre in ("ca", "en"):
        g = REPO / pre / rel
        if g.exists():
            yield g


def aplica(f: Path, off: bool, v: str) -> bool:
    html = f.read_text(encoding="utf-8")
    nou = BLOC.sub("", html)
    if not off:
        if es_portada(f, nou):
            if nou != html:
                f.write_text(nou, encoding="utf-8")
                return True
            return False
        lang = (re.search(r'<html[^>]*\blang="([a-z]{2})', nou) or [None, "es"])[1]
        lang = lang if lang in SUFIX else "es"
        url = "/" + str(f.parent.relative_to(REPO)).replace("\\", "/") + "/"
        nom = f.parent.name if f.name == "index.html" else f.stem
        pdf = f"{url}{nom}-{SUFIX[lang]}.pdf"
        tag = (f'<!-- diapos:start --><script defer src="/assets/js/diapositivas.js?v={v}" '
               f'data-pdf="{pdf}"></script><!-- diapos:end -->')
        assert nou.count("</body>") == 1, f
        nou = nou.replace("</body>", tag + "\n</body>")
    if nou != html:
        f.write_text(nou, encoding="utf-8")
        return True
    return False


def main():
    args = sys.argv[1:]
    off = "--off" in args
    args = [a for a in args if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(1)
    v = time.strftime("%Y%m%d%H%M")
    n = 0
    for a in args:
        for f in pagines(a):
            for g in versions(f):
                if aplica(g, off, v):
                    n += 1
                    print(g.relative_to(REPO))
    print(f"{n} páginas {'sin' if off else 'con'} diapositivas")


if __name__ == "__main__":
    main()
