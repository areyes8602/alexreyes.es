#!/usr/bin/env python3
"""add_hreflang.py — Inyecta/actualiza canonical + hreflang en todas las páginas,
rehace el selector ES·CA·EN y escribe el mapa de rutas traducidas.

Para cada página deriva sus URLs ES/CA/EN del esquema de rutas (raíz=ES, /ca/, /en/)
y emite:
  - <link rel="canonical">  (su propia URL), si falta.
  - <link rel="alternate" hreflang="..">  SOLO para los idiomas cuyo fichero EXISTE
    en disco (+ x-default → ES). Así las páginas que aún no están traducidas no
    apuntan a CA/EN inexistentes (evita errores de hreflang en Google).

La raíz no siempre es castellano: las materias que se dan en catalán tienen la
raíz en catalán (lang="ca"). Entonces la raíz NO se anuncia como «es»: es la
versión «ca» si no hay copia en /ca/, y no hay hreflang «es».

Además (10/12/2026):
  - Selector ES·CA·EN (<div class="lang-sw">): cada idioma enlaza a la versión
    que existe en disco; el que no existe sale apagado (<span class="lang-off">),
    nunca como enlace a un 404. Solo se reescribe si lo que dice es distinto.
  - assets/data/i18n-rutes.json: qué rutas de la raíz tienen versión en /ca/ y
    en /en/. Lo lee assets/js/lang-persist.js para que, en /ca/ y /en/, los
    enlaces a la raíz que tienen traducción apunten a ella.

Re-ejecutable: regenera el bloque hreflang cada vez (borra el anterior y lo rehace),
así que a medida que se añaden traducciones, volver a correrlo actualiza todo.
Pensado como paso final del pipeline, junto a add_og_tags.py / add_jsonld.py.

Uso:
    python3 scripts/add_hreflang.py [--dry-run]
"""
import json
import re
import sys
from pathlib import Path

from _zones_privades import ZONES_PRIVADES

REPO = Path(__file__).resolve().parent.parent
BASE = "https://alexreyes.es"
# Las zonas privadas (panel, tutoria, mates-2eso…) tienen gate de servidor:
# no llevan SEO, ni buscador, ni nada que las haga descubribles. La lista
# está en scripts/_zones_privades.py, para no repetirla en seis ficheros.
SKIP_DIRS = {"node_modules", ".git", "templates", "editor", "scripts",
             "assets"} | ZONES_PRIVADES

HREFLANG_LINE_RE = re.compile(r'[ \t]*<link\s+rel="alternate"\s+hreflang="[^"]*"[^>]*>\n?')
CANON_RE = re.compile(r'<link\s+rel="canonical"\s+href="[^"]*"\s*/?>')
HTML_LANG_RE = re.compile(r'<html[^>]*\blang="([a-z]{2})')
SW_RE = re.compile(r'(<div class="lang-sw">)(.*?)(</div>)', re.S)
SW_LINK_RE = re.compile(r'<a\s+href="([^"]+)"([^>]*)>\s*(ES|CA|EN)\s*</a>')
SW_OFF_RE = re.compile(r'<span class="lang-off"[^>]*>\s*(ES|CA|EN)\s*</span>')
HTML_TAG_RE = re.compile(r'<html\b[^>]*>')
DV_RE = re.compile(r'\s+data-versions="[^"]*"')


def html_tag(tag, dv):
    tag = DV_RE.sub("", tag)
    return tag[:-1] + f' data-versions="{dv}">' if dv else tag


RUTES = REPO / "assets" / "data" / "i18n-rutes.json"

# Título del idioma apagado, en el idioma de la página.
OFF_TITLE = {
    "es": {"es": "", "ca": "Esta página no tiene versión en catalán.", "en": "Esta página no tiene versión en inglés."},
    "ca": {"es": "Aquesta pàgina no té versió en castellà.", "ca": "", "en": "Aquesta pàgina no té versió en anglès."},
    "en": {"es": "This page has no Spanish version.", "ca": "This page has no Catalan version.", "en": ""},
}

_LANG_CACHE = {}


def html_lang(path):
    """Idioma declarado en <html lang> (por defecto «es»)."""
    if path not in _LANG_CACHE:
        try:
            m = HTML_LANG_RE.search(path.read_text(encoding="utf-8", errors="ignore")[:4000])
        except Exception:
            m = None
        _LANG_CACHE[path] = m.group(1) if m else "es"
    return _LANG_CACHE[path]


def rel_url(url):
    return url[len(BASE):] if url.startswith(BASE) else url


def versions(es_path):
    """{idioma: url} de las versiones que existen de verdad. La raíz cuenta
    como el idioma que declara su <html lang>."""
    out = {}
    root = file_for(es_path, "es")
    root_lang = html_lang(root) if root.exists() else None
    if root_lang == "es":
        out["es"] = url_for(es_path, "es")
    for lang in ("ca", "en"):
        # Si la raíz ya está en este idioma, es ella (como en los hubs de las
        # materias en catalán); la copia en /ca/, si la hay, es la misma página.
        if root_lang == lang:
            out[lang] = url_for(es_path, "es")
        elif file_for(es_path, lang).exists():
            out[lang] = url_for(es_path, lang)
    return out, root_lang


def selector(t, vers, own_lang, page_lang):
    """Rehace el selector si enlaza a versiones que no existen, no apaga las
    que faltan o marca otro idioma como activo. Devuelve el texto nuevo."""
    m = SW_RE.search(t)
    if not m:
        return t
    inner = m.group(2)
    now_links = {lab: href for href, _, lab in SW_LINK_RE.findall(inner)}
    now_active = next((lab for href, a, lab in SW_LINK_RE.findall(inner) if "lang-active" in a), None)
    now_off = set(SW_OFF_RE.findall(inner))
    titols = dict((lab, tit) for tit, lab in re.findall(r'<span class="lang-off" title="([^"]*)"[^>]*>\s*(ES|CA|EN)\s*</span>', inner))
    want_links = {l.upper(): rel_url(u) for l, u in vers.items()}
    want_off = {l.upper() for l in ("es", "ca", "en") if l not in vers}
    want_active = own_lang.upper()
    norm = lambda h: h[:-len("index.html")] if h.endswith("/index.html") else h
    if ({k: norm(v) for k, v in now_links.items()} == want_links
            and now_off == want_off and now_active == want_active):
        return t
    parts = []
    for l in ("es", "ca", "en"):
        L = l.upper()
        if L in want_off:
            title = titols.get(L) or OFF_TITLE[page_lang].get(l, "")
            parts.append(f'<span class="lang-off" title="{title}">{L}</span>')
        else:
            act = ' class="lang-active"' if L == want_active else ""
            parts.append(f'<a href="{want_links[L]}"{act}>{L}</a>')
    nuevo = '<span class="lang-sep">&middot;</span>'.join(parts)
    return t[:m.start(2)] + nuevo + t[m.end(2):]


def es_path_of(rel_posix):
    """Ruta 'ES' (sin prefijo de idioma) a partir de la ruta del fichero."""
    if rel_posix.startswith("ca/"):
        return rel_posix[3:]
    if rel_posix.startswith("en/"):
        return rel_posix[3:]
    return rel_posix


def url_for(es_path, lang):
    """URL pública para un es_path en el idioma dado."""
    if lang == "es":
        prefix = ""
    else:
        prefix = lang + "/"
    p = prefix + es_path
    if p.endswith("index.html"):
        p = p[: -len("index.html")]
    return BASE + "/" + p.lstrip("/")


def file_for(es_path, lang):
    if lang == "es":
        return REPO / es_path
    return REPO / lang / es_path


def main():
    dry = "--dry-run" in sys.argv[1:]
    changed = skipped = 0
    added_canon = 0
    rutes = {"ca": set(), "en": set()}

    for p in REPO.rglob("*.html"):
        rel = p.relative_to(REPO)
        if any(d in SKIP_DIRS for d in rel.parts[:-1]):
            continue
        try:
            t = p.read_text(encoding="utf-8")
        except Exception:
            continue
        if "</head>" not in t:
            continue

        rel_posix = rel.as_posix()
        es_path = es_path_of(rel_posix)
        # versiones que existen (la raíz cuenta como el idioma que declara)
        vers, root_lang = versions(es_path)

        tree = "ca" if rel_posix.startswith("ca/") else "en" if rel_posix.startswith("en/") else "es"
        own_url = url_for(es_path, tree)
        page_lang = html_lang(p)
        # Idioma que esta página representa en el selector.
        own_lang = tree if tree != "es" else (root_lang or "es")

        if tree == "es" and root_lang:
            for lang in ("ca", "en"):
                if file_for(es_path, lang).exists():
                    rutes[lang].add(rel_url(url_for(es_path, "es")))

        # construir bloque
        lines = []
        # canonical (solo si no hay ya uno)
        has_canon = CANON_RE.search(t) is not None
        if not has_canon:
            lines.append(f'<link rel="canonical" href="{own_url}">')
            added_canon += 1
        # hreflang solo si hay 2+ versiones reales
        if len(vers) >= 2:
            for lang, u in vers.items():
                lines.append(f'<link rel="alternate" hreflang="{lang}" href="{u}">')
            if root_lang:
                lines.append(f'<link rel="alternate" hreflang="x-default" href="{url_for(es_path, "es")}">')

        # quitar hreflang antiguos (regenerar)
        new_t = HREFLANG_LINE_RE.sub("", t)
        new_t = selector(new_t, vers, own_lang, page_lang)
        # Las mismas versiones en <html data-versions>, para lang-persist.js:
        # se carga en <head> antes que los <link hreflang> y no los vería.
        dv = " ".join(f"{l}={rel_url(u)}" for l, u in vers.items()) if len(vers) >= 2 else ""
        new_t = HTML_TAG_RE.sub(lambda m: html_tag(m.group(0), dv), new_t, count=1)

        if not lines:
            # nada que añadir (página monolingüe sin hreflang previo)
            if new_t != t:
                # había hreflang colgando (p.ej. apuntaba a versiones borradas) → limpiar
                if not dry:
                    p.write_text(new_t, encoding="utf-8")
                changed += 1
            else:
                skipped += 1
            continue

        block = "\n".join(lines) + "\n"
        # insertar tras canonical si existe, si no antes de </head>
        if has_canon:
            new_t = CANON_RE.sub(lambda m: m.group(0) + "\n" + block.rstrip("\n"), new_t, count=1)
        else:
            new_t = new_t.replace("</head>", block + "</head>", 1)

        if new_t != t:
            if not dry:
                p.write_text(new_t, encoding="utf-8")
            changed += 1
        else:
            skipped += 1

    if not dry:
        RUTES.write_text(json.dumps({l: sorted(v) for l, v in rutes.items()},
                                    ensure_ascii=False, separators=(",", ":")) + "\n",
                         encoding="utf-8")
    pfx = "[DRY-RUN] " if dry else ""
    print(f"{pfx}Páginas actualizadas (canonical/hreflang): {changed}")
    print(f"  canonical añadidos: {added_canon}")
    print(f"  sin cambios: {skipped}")


if __name__ == "__main__":
    main()
