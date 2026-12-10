#!/usr/bin/env python3
"""catala_arrel.py — Les pàgines en català, amb les molles i el peu en català.

Per què (l'Àlex, 10/12/2026): moltes pàgines de /aula/ en català (lang="ca") van
néixer de les plantilles en castellà i en conservaven «Inicio / Docencia» a les
molles i «Matemáticas, docencia y doctorado» al peu. Es veia barrejat.

Què fa, a les pàgines amb <html lang="ca"> (l'arrel i /ca/; /en/ no):
  - dins de <div class="breadcrumb">: Inicio → Inici, Docencia → Docència;
  - al peu: el text del peu en català (templates/_chrome/footer.ca.html).
És idempotent. Ús: python3 scripts/catala_arrel.py [--dry-run]
"""
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
MOLLES = {">Inicio</a>": ">Inici</a>", ">Docencia</a>": ">Docència</a>"}
PEU = {"Matemáticas, docencia y doctorado": "Matemàtiques, docència i doctorat",
       '>Licencias</a>': '>Llicències</a>'}


def arregla(text):
    m = re.search(r'<div class="breadcrumb">.*?</div>', text, re.S)
    if m:
        b = m.group(0)
        for a, n in MOLLES.items():
            b = b.replace(a, n)
        text = text[:m.start()] + b + text[m.end():]
    f = re.search(r'<footer>.*?</footer>', text, re.S)
    if f:
        p = f.group(0)
        for a, n in PEU.items():
            p = p.replace(a, n)
        text = text[:f.start()] + p + text[f.end():]
    return text


def main():
    dry = "--dry-run" in sys.argv
    n = 0
    for f in REPO.rglob("*.html"):
        rel = f.relative_to(REPO).parts
        if rel[0] in ("en", "templates", "node_modules") or rel[0].startswith("."):
            continue
        t = f.read_text(encoding="utf-8")
        if not re.search(r'<html[^>]*\slang="ca"', t):
            continue
        t2 = arregla(t)
        if t2 != t:
            n += 1
            if not dry:
                f.write_text(t2, encoding="utf-8")
    print(f"{'(simulació) ' if dry else ''}Pàgines arreglades: {n}")


if __name__ == "__main__":
    main()
