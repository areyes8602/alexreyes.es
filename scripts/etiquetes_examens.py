#!/usr/bin/env python3
"""etiquetes_examens.py — Las etiquetas de las portadas de examen, en el idioma de la página.

Por qué (10/12/2026): muchas portadas de examen (/aula/*/examenes/*/index.html y
/aula/selectivitat/*/) nacieron de la plantilla en castellano y, en /ca/ y /en/,
conservaban «Curso», «Fecha», «puntos» o las dificultades «Fácil / Media».
Además, en algunas el título y el resumen de cada tarjeta estaban en otro
idioma (el del original), aunque la pregunta enlazada ya estaba traducida.

Qué hace, en cada portada:
  1. Si la raíz (lang="es") enlaza preguntas que son todas lang="ca", la portada
     también es catalana: pasa a lang="ca" (las materias que se dan en catalán).
  2. Etiquetas fijas (Fecha, Curso, puntos, Preguntas, Descargar…, Fácil/Media/
     Difícil) en el idioma de la página.
  3. Tarjetas: si el título o el resumen es el de la pregunta en OTRO idioma, se
     cambia por el de la pregunta enlazada (su <h1> y el inicio del enunciado).

Idempotente. Correr antes de add_hreflang.py / catala_arrel.py / sync-aula-chrome.py.
Uso: python3 scripts/etiquetes_examens.py [--dry-run]
"""
import html
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent

ETIQUETES = {
    "ca": [("<span>Fecha <strong>", "<span>Data <strong>"),
           ("<span>Curso <strong>", "<span>Curs <strong>"),
           ("</strong>puntos</div>", "</strong>punts</div>"),
           ("<strong>{} puntos</strong>", None),
           ('1rem">Preguntas</h2>', '1rem">Preguntes</h2>'),
           ("Cada tarjeta abre el enunciado correspondiente.", "Cada targeta obre l'enunciat corresponent."),
           ("> Descargar enunciados (PDF)", "> Descarregar enunciats (PDF)"),
           ("> Descargar soluciones (PDF)", "> Descarregar solucions (PDF)"),
           ('dif-facil">Fácil<', 'dif-facil">Fàcil<'),
           ('dif-media">Media<', 'dif-media">Mitjana<')],
    "en": [("<span>Fecha <strong>", "<span>Date <strong>"),
           ("<span>Curso <strong>", "<span>Course <strong>"),
           ("<span>Curs <strong>", "<span>Course <strong>"),
           ("</strong>puntos</div>", "</strong>points</div>"),
           ("</strong>punts</div>", "</strong>points</div>"),
           ('dif-facil">Fácil<', 'dif-facil">Easy<'),
           ('dif-facil">Fàcil<', 'dif-facil">Easy<'),
           ('dif-media">Media<', 'dif-media">Medium<'),
           ('dif-media">Mitjana<', 'dif-media">Medium<'),
           ('dif-dificil">Difícil<', 'dif-dificil">Hard<')],
}
PUNTS = {"ca": "punts", "en": "points"}
# Abreviatura del mes de la fecha de la cabecera, en el idioma de la página.
MESOS = {
    "ca": {"ene": "gen", "may": "maig", "ago": "ag", "sep": "set", "dic": "des"},
    "en": {"ene": "Jan", "gen": "Jan", "feb": "Feb", "mar": "Mar", "abr": "Apr", "may": "May",
           "maig": "May", "jun": "Jun", "jul": "Jul", "ago": "Aug", "ag": "Aug", "sep": "Sep",
           "set": "Sep", "oct": "Oct", "nov": "Nov", "dic": "Dec", "des": "Dec"},
}
DATA_RE = re.compile(r"(<span>(?:Data|Date) <strong>\d{1,2} )([a-zé]+)( \d{4}</strong>)")

CARD = re.compile(r'(<a href="([^"]+)" class="question-card">.*?<h3>)(.*?)(</h3>\s*<p style="color:var\(--text-soft\);font-size:0\.88rem">)(.*?)(</p>)', re.S)
LANG_RE = re.compile(r'<html[^>]*\blang="([a-z]{2})"')


def plain(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def resum(t, n=200):
    """Inicio del enunciado, sin cortar dentro de una fórmula."""
    if len(t) <= n:
        return t
    cut = t[:n]
    cut = cut[:cut.rfind(" ")] if " " in cut else cut
    while cut.count("$") % 2 or cut.count("\\(") > cut.count("\\)") or cut.count("\\[") > cut.count("\\]"):
        i = max(cut.rfind("$"), cut.rfind("\\("), cut.rfind("\\["))
        cut = cut[:i].rstrip()
    return cut.rstrip(" ,;:") + "…"


def pregunta(f):
    """(títol, inici de l'enunciat, idioma) d'una pàgina de pregunta."""
    if not f.exists():
        return None
    q = f.read_text(encoding="utf-8")
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", q, re.S)
    st = re.search(r'<div class="statement">(.*?)</div>', q, re.S)
    lg = LANG_RE.search(q)
    if not h1:
        return None
    body = ""
    if st:
        body = re.sub(r"<(figure|table|svg|script)[^>]*>.*?</\1>|<img[^>]*>", " ", st.group(1), flags=re.S)
        body = plain(body)
    return plain(h1.group(1)).split("·", 1)[-1].strip(), body, lg.group(1) if lg else "es"


def targetes(s, lang):
    def sub(m):
        href = m.group(2)
        own = pregunta(REPO / href.lstrip("/"))
        if not own or own[2] != lang:
            return m.group(0)
        base = re.sub(r"^/(ca|en)/", "/", href)
        altres = [pregunta(REPO / (pre + base).lstrip("/")) for pre in ("", "/ca", "/en")]
        altres = [a for a in altres if a and a[2] != lang]
        tit, desc = plain(m.group(3)), plain(m.group(5))
        titol_alie = tit != own[0] and any(tit == a[0] for a in altres)
        desc_alie = bool(own[1]) and not desc.startswith(own[1][:20]) and any(
            a[1] and desc[:20] == a[1][:20] for a in altres)
        if not titol_alie and not desc_alie:
            return m.group(0)
        t = html.escape(own[0], quote=False) if titol_alie else m.group(3)
        d = html.escape(resum(own[1]), quote=False) if desc_alie else m.group(5)
        return m.group(1) + t + m.group(4) + d + m.group(6)
    return CARD.sub(sub, s)


def main():
    dry = "--dry-run" in sys.argv[1:]
    portades = sorted(set(REPO.glob("**/aula/*/examenes/*/index.html")) | set(REPO.glob("**/aula/selectivitat/*/index.html")))
    canviades = 0
    for p in portades:
        rel = p.relative_to(REPO).as_posix()
        if rel.split("/")[0] not in ("aula", "ca", "en"):
            continue
        s = p.read_text(encoding="utf-8")
        t = s
        lang = LANG_RE.search(t).group(1)
        # 1) Raíz «es» con preguntas catalanas → portada catalana.
        if rel.startswith("aula/") and lang == "es":
            ls = {x[2] for h in re.findall(r'<a href="([^"]+)" class="question-card"', t)
                  if (x := pregunta(REPO / h.lstrip("/")))}
            if ls == {"ca"}:
                t = LANG_RE.sub(lambda m: m.group(0).replace('"es"', '"ca"'), t, count=1)
                lang = "ca"
        # 2) Etiquetas.
        for a, b in ETIQUETES.get(lang, []):
            if b:
                t = t.replace(a, b)
        if lang in PUNTS:
            t = re.sub(r"(Total <strong>[\d.,]+ )(?:puntos|punts|points)(</strong>)",
                       lambda m: m.group(1) + PUNTS[lang] + m.group(2), t)
        if lang in MESOS:
            t = DATA_RE.sub(lambda m: m.group(1) + MESOS[lang].get(m.group(2), m.group(2)) + m.group(3), t)
        # 3) Tarjetas.
        t = targetes(t, lang)
        if t != s:
            canviades += 1
            if not dry:
                p.write_text(t, encoding="utf-8")
            print(("[dry] " if dry else "") + rel)
    print(f"Portades canviades: {canviades}")


if __name__ == "__main__":
    main()
