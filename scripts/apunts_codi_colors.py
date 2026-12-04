#!/usr/bin/env python3
"""
apunts_codi_colors.py — aplica el código de colores de los apuntes.

1. Enlaza /assets/css/apunts.css en cada página de /aula/*/apuntes/ (es, ca, en)
   justo DESPUÉS de su <style> propio, para que mande sobre él.
2. Quita del <style> de la página las reglas que ya define apunts.css
   (cajas de teoría/ejemplo/cuidado, tarjeta de ejercicio, apartados,
   resultado), para que no queden dos fuentes del mismo color.
   Solo quita reglas cuyo selector esté ENTERO en la lista PROPIAS; todo lo
   demás (figuras, tablas, SVG, @media…) se queda tal cual.

Uso:  python3 scripts/apunts_codi_colors.py [--dry]
Es idempotente: se puede volver a pasar sobre páginas nuevas.
"""
import glob
import re
import sys

V = "202612041430"
LINK = f'<link rel="stylesheet" href="/assets/css/apunts.css?v={V}">'

CAIXES = ["def-box", "prop-box", "proof-box", "tip-box", "example-box",
          "warn-box", "fix-note", "step"]
PROPIES = {".apunt-section", ".apunt-section > h2", ".note",
           ".exercise", ".exercise-head", ".exercise-head .num",
           ".exercise-head .ttl", ".exercise-intro",
           ".apart", ".apart > details > summary",
           ".apart > details > summary::-webkit-details-marker",
           ".apart > details > summary::before",
           ".apart > details[open] > summary::before",
           ".apart > details > summary:hover", ".apart > details[open]",
           ".apart > details > summary .letter",
           ".apart-solution", ".apart-solution p",
           ".apart-solution .math-block"}
for c in CAIXES:
    for suf in ["", " h3", " p", " ol", " li", " .math-block"]:
        PROPIES.add(f".{c}{suf}")
FOSC = {f'[data-theme="dark"] {s}' for s in PROPIES}
PROPIES |= FOSC
PROPIES |= {'[data-theme="dark"] .apart > details[open]'}
EX = re.compile(r'^(\[data-theme="dark"\] )?:is\(\.exercise-card, ?\.apart-solution\) '
                r'\.ex-(final|steps|label|statement)( p| \.math-block|::before)?$')


def norm(sel):
    sel = re.sub(r"/\*.*?\*/", "", sel, flags=re.S)
    return re.sub(r"\s+", " ", sel).strip()


def propia(sel):
    """Cierto si TODOS los selectores de la lista son de apunts.css."""
    parts = [norm(x) for x in sel.split(",")]
    # «:is(.a, .b) .x» tiene una coma dentro del paréntesis: se vuelve a juntar
    junts, buf = [], ""
    for p in parts:
        buf = f"{buf}, {p}" if buf else p
        if buf.count("(") == buf.count(")"):
            junts.append(buf)
            buf = ""
    if buf:
        return False
    return all(s in PROPIES or EX.match(s) for s in junts)


def neteja_style(css):
    """Quita las reglas propias de primer nivel; deja @media y el resto."""
    out, i, n, trets = [], 0, len(css), 0
    while i < n:
        j = css.find("{", i)
        if j < 0:
            out.append(css[i:])
            break
        sel = css[i:j]
        if sel.strip().startswith("@"):
            # bloque @media / @keyframes: se copia entero
            depth, k = 0, j
            while k < n:
                if css[k] == "{":
                    depth += 1
                elif css[k] == "}":
                    depth -= 1
                    if depth == 0:
                        break
                k += 1
            out.append(css[i:k + 1])
            i = k + 1
            continue
        k = css.find("}", j)
        if k < 0:
            out.append(css[i:])
            break
        if propia(sel):
            # conserva el salto de línea previo, quita la regla y su final de línea
            pre = re.match(r"\s*", sel).group(0)
            out.append(pre[:pre.rfind("\n") + 1] if "\n" in pre else "")
            i = k + 1
            if i < n and css[i] == "\n":
                i += 1
            trets += 1
        else:
            out.append(css[i:k + 1])
            i = k + 1
    return "".join(out), trets


def processa(f, dry):
    s = open(f, encoding="utf-8").read()
    original = s
    head_fi = s.find("</head>")
    if head_fi < 0:
        return 0, False
    head = s[:head_fi]
    trets = 0
    # limpia cada <style> del head
    def subst(m):
        nonlocal trets
        nou, t = neteja_style(m.group(2))
        trets += t
        return m.group(1) + nou + m.group(3)
    head = re.sub(r"(<style[^>]*>)(.*?)(</style>)", subst, head, flags=re.S)
    if "/assets/css/apunts.css" not in head:
        fi = head.rfind("</style>")
        if fi >= 0:
            fi += len("</style>")
            head = head[:fi] + "\n" + LINK + head[fi:]
        else:
            head = head + LINK + "\n"
    s = head + s[head_fi:]
    canvi = s != original
    if canvi and not dry:
        open(f, "w", encoding="utf-8").write(s)
    return trets, canvi


def pagines():
    for arrel in ["aula", "ca/aula", "en/aula"]:
        for f in sorted(glob.glob(f"{arrel}/*/apuntes/**/*.html", recursive=True)):
            if "manuscrit" in f:
                continue
            yield f
        # páginas «Exercicis de classe» (scripts/build_classe_pages.py)
        for f in sorted(glob.glob(f"{arrel}/*/ejercicios/*-classe/*.html")):
            if not f.endswith("/index.html"):
                yield f


if __name__ == "__main__":
    dry = "--dry" in sys.argv
    tot, canviats = 0, 0
    for f in pagines():
        t, c = processa(f, dry)
        tot += t
        canviats += c
    print(f"{canviats} páginas cambiadas, {tot} reglas quitadas del <style> propio"
          + (" (simulación)" if dry else ""))
