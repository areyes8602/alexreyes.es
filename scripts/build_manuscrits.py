#!/usr/bin/env python3
"""build_manuscrits.py — Genera las páginas «Apuntes manuscritos» de cada unidad.

Lee data/manuscrits.json y, para cada unidad, escribe
    aula/<curso>/manuscrits/<unidad>/index.html      (es)
    ca/aula/<curso>/manuscrits/<unidad>/index.html   (ca)
    en/aula/<curso>/manuscrits/<unidad>/index.html   (en)
con la lista de clases (fecha, título, PDF de GoodNotes y, si existe, la
transcripción). Los PDF viven una sola vez, en aula/<curso>/manuscrits/<unidad>/.

El esqueleto (head, nav, footer) se copia del índice de apuntes de la misma
unidad en cada idioma, para que la página sea igual que sus vecinas.

Uso:
    python3 scripts/build_manuscrits.py
"""
import html
import json
import re
from datetime import date
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
DATOS = REPO / "data" / "manuscrits.json"
PREFIJO = {"es": "", "ca": "ca/", "en": "en/"}
# Idioma de la raíz de cada curso: en algunos (CCSS 1r BTL) la raíz está en catalán.
IDIOMA_RAIZ = {"ccss-1btl": "ca"}

TXT = {
    "es": {"seccion": "Apuntes manuscritos", "curso": "Curso 2026&ndash;27",
           "intro": "Los apuntes tal como los escribo en clase, en PDF. Se publican el mismo día de la clase.",
           "pdf": "PDF manuscrito", "trans": "Versión transcrita", "pags": "páginas", "pag": "página",
           "vacio": "Todavía no hay apuntes manuscritos de esta unidad.",
           "meses": ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]},
    "ca": {"seccion": "Apunts manuscrits", "curso": "Curs 2026&ndash;27",
           "intro": "Els apunts tal com els escric a classe, en PDF. Es publiquen el mateix dia de la classe.",
           "pdf": "PDF manuscrit", "trans": "Versió transcrita", "pags": "pàgines", "pag": "pàgina",
           "vacio": "Encara no hi ha apunts manuscrits d'aquesta unitat.",
           "meses": ["gen", "febr", "març", "abr", "maig", "juny", "jul", "ag", "set", "oct", "nov", "des"]},
    "en": {"seccion": "Handwritten notes", "curso": "Course 2026&ndash;27",
           "intro": "My notes exactly as I write them in class, as a PDF. They are published on the day of the class.",
           "pdf": "Handwritten PDF", "trans": "Typed version", "pags": "pages", "pag": "page",
           "vacio": "There are no handwritten notes for this unit yet.",
           "meses": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]},
}


def fecha(iso, lang):
    d = date.fromisoformat(iso)
    m = TXT[lang]["meses"][d.month - 1]
    return f"{m} {d.day}, {d.year}" if lang == "en" else f"{d.day} {m} {d.year}"


def sustituye_uno(s, viejo, nuevo):
    assert s.count(viejo) >= 1, viejo[:80]
    return s.replace(viejo, nuevo)


def pagina(lang, curso, unidad, info, p):
    t = TXT[lang]
    base = (REPO / f"{p}aula/{curso}/apuntes/{unidad}/index.html").read_text(encoding="utf-8")
    titulo_u = info["titol"][lang]
    ruta_ap = f"/{p}aula/{curso}/apuntes/{unidad}/"
    ruta_ma = f"/{p}aula/{curso}/manuscrits/{unidad}/"

    # Cabecera: título, descripción, rutas.
    viejo_titulo = re.search(r"<title>(.*?)</title>", base).group(1)
    viejo_desc = re.search(r'<meta name="description" content="(.*?)">', base).group(1)
    viejo_crumb = re.search(r'<span class="current">(.*?)</span>', base).group(1)
    nuevo_titulo = f"{titulo_u} · {t['seccion']} · {info['curs']}"
    s = base.replace(viejo_titulo, nuevo_titulo)
    s = s.replace(viejo_desc, t["intro"])
    # Totes les URL absolutes (canonical i hreflang de les tres llengües) passen
    # dels apunts als manuscrits, no només la de la llengua de la pàgina.
    for q in ("", "ca/", "en/"):
        s = s.replace(f"https://alexreyes.es/{q}aula/{curso}/apuntes/{unidad}/",
                      f"https://alexreyes.es/{q}aula/{curso}/manuscrits/{unidad}/")
    # El selector ES·CA·EN també ha de portar als manuscrits, no als apunts
    # (abans hi duia: 10/12/2026). Només dins del selector: la molla de pa sí
    # que porta als apunts de la unitat.
    s = re.sub(r'<div class="lang-sw">.*?</div>',
               lambda m: re.sub(rf'/((?:ca/|en/)?)aula/{curso}/apuntes/{unidad}/(?:index\.html)?',
                                lambda k: f"/{k.group(1)}aula/{curso}/manuscrits/{unidad}/", m.group(0)),
               s, count=1, flags=re.S)
    s = s.replace(viejo_crumb, f"{t['seccion']} · {titulo_u}")
    s = re.sub(r'(<span class="section-label">[^<]*</span>\s*<span class="tag tag-orange">)[^<]*(</span>)',
               lambda m: m.group(1) + t["seccion"] + m.group(2), s, count=1)
    # Breadcrumb: la unidad apunta a los apuntes; añadimos nada más.

    # Cuerpo.
    tarjetas = []
    for c in sorted(info["classes"], key=lambda c: c["data"], reverse=True):
        pdf = f"/aula/{curso}/manuscrits/{unidad}/{c['pdf']}"
        n = c["pagines"]
        meta = f"{n} {t['pag'] if n == 1 else t['pags']}"
        enlaces = f'<a href="{pdf}" target="_blank" rel="noopener" class="exam-card-btn pdf">✍️ {t["pdf"]}</a>'
        if c.get("transcripcio"):
            enlaces += f'<a href="{ruta_ap}{c["transcripcio"]}" class="exam-card-btn html">📄 {t["trans"]}</a>'
        tarjetas.append(
            f'<article class="exam-card"><div class="exam-card-head"><span class="exam-card-date">{fecha(c["data"], lang)}</span></div>'
            f'<h3 class="exam-card-title">{html.escape(c["titol"][lang])}</h3><p class="exam-card-meta">{meta}</p>'
            f'<div class="exam-card-actions">{enlaces}</div></article>')
    lista = "\n".join(tarjetas) if tarjetas else f'<p style="color:var(--text-faint)">{t["vacio"]}</p>'
    cuerpo = (f'\n<div class="exam-list" style="grid-template-columns:1fr">\n{lista}\n</div>\n')
    if '<article class="question-block"' in s:
        s = re.sub(r'(<article class="question-block"[^>]*>).*?(\n\s*</article>)',
                   lambda m: m.group(1) + "\n" + cuerpo + m.group(2), s, count=1, flags=re.S)
    else:
        # Índices sin artículo (CCSS): se cambia la lista de tarjetas entera.
        s, n = re.subn(r'\n\s*<div class="exam-list".*?(?=\n\s*</div>\s*</main>)',
                       lambda m: cuerpo.rstrip("\n"), s, count=1, flags=re.S)
        assert n == 1, unidad
    s = re.sub(r'(<p style="color:var\(--text-soft\);margin:0\.4rem 0 0;font-size:0\.95rem">).*?(</p>)',
               lambda m: m.group(1) + t["intro"] + m.group(2), s, count=1, flags=re.S)
    return s


def main():
    datos = json.loads(DATOS.read_text(encoding="utf-8"))
    for clave, info in datos.items():
        curso, unidad = clave.split("/")
        for p in ("", "ca/", "en/"):
            lang = {"ca/": "ca", "en/": "en"}.get(p, IDIOMA_RAIZ.get(curso, "es"))
            destino = REPO / f"{p}aula/{curso}/manuscrits/{unidad}/index.html"
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_text(pagina(lang, curso, unidad, info, p), encoding="utf-8")
            print(f"  ✓ {destino.relative_to(REPO)}")


if __name__ == "__main__":
    main()
