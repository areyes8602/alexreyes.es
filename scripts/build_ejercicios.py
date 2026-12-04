#!/usr/bin/env python3
"""
Build ejercicios-index.json from the per-colección JSON files.

Run from the repo root:
    python3 scripts/build_ejercicios.py

What it does:
  1. Loads tags.json (the canonical taxonomy).
  2. Loads every file in assets/data/ejercicios/*.json.
  3. Validates each ejercicio:
     - tags use only known namespaces and known values
     - IDs are unique
     - puntos de los apartados suman la puntuacion del ejercicio
     - puntuaciones de ejercicios suman puntuacion_total de la colección
     - URLs del ejercicio apuntan a ficheros que existen (si son rutas relativas al sitio)
  4. Emits assets/data/ejercicios-index.json — una lista plana y enriquecida lista
     para filtrar en el cliente.

Exit code != 0 si hay cualquier error.
"""
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "assets" / "data"
TAGS_FILE = DATA_DIR / "tags.json"
EJERCICIOS_DIR = DATA_DIR / "ejercicios"
INDEX_OUT = DATA_DIR / "ejercicios-index.json"
APARTADOS_OUT = DATA_DIR / "ejercicios-apartados.json"


class BuildError(Exception):
    pass


def load_json(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError as e:
        raise BuildError(f"JSON inválido en {path}: {e}")
    except FileNotFoundError:
        raise BuildError(f"No existe: {path}")


def validate_tags(tags_dict, taxonomy, context):
    """Validate a tags dict {namespace: value_or_list}. Returns list of errors."""
    errors = []
    namespaces = taxonomy["namespaces"]
    for ns, value in tags_dict.items():
        if ns not in namespaces:
            errors.append(f"{context}: namespace '{ns}' no existe en tags.json")
            continue
        ns_def = namespaces[ns]
        allowed = set(ns_def["valores"].keys())
        multi = ns_def.get("multi", False)

        if multi:
            if not isinstance(value, list):
                errors.append(f"{context}: namespace '{ns}' es multi-valor, debe ser lista (recibido: {type(value).__name__})")
                continue
            for v in value:
                if v not in allowed:
                    errors.append(f"{context}: valor '{v}' no existe en namespace '{ns}'")
        else:
            if isinstance(value, list):
                errors.append(f"{context}: namespace '{ns}' es de valor único, no lista")
                continue
            if value not in allowed:
                errors.append(f"{context}: valor '{value}' no existe en namespace '{ns}'")
    return errors


def validate_url_exists(url, context):
    """Check a site-relative URL points to an existing file. Non-fatal (warning).
    Strips ?query and #fragment (e.g. #page=2 for PDF anchors)."""
    if not url.startswith("/"):
        return []  # external URL, skip
    clean = url.split("#", 1)[0].split("?", 1)[0]
    candidates = []
    if clean.endswith("/"):
        candidates.append(REPO_ROOT / (clean.lstrip("/") + "index.html"))
    else:
        candidates.append(REPO_ROOT / clean.lstrip("/"))
    for c in candidates:
        if c.exists():
            return []
    return [f"{context}: URL '{url}' no resuelve a ningún fichero en el repo"]


def build_index_entry(ejercicio, coleccion, taxonomy):
    """Flatten an ejercicio + its colección into a single index entry."""
    # Merge tags: coleccion.tags_coleccion act as defaults for the ejercicio
    # (sin sobrescribir lo que ya trae el ejercicio).
    col_tags = coleccion.get("tags_coleccion", {}) or {}
    ej_tags = ejercicio.get("tags", {}) or {}
    merged_tags = {**col_tags, **ej_tags}

    # Compute tag labels in 3 languages for indexing/search
    label_snippets = {"es": [], "ca": [], "en": []}
    for ns, value in merged_tags.items():
        ns_def = taxonomy["namespaces"].get(ns)
        if not ns_def:
            continue
        values = value if isinstance(value, list) else [value]
        for v in values:
            v_def = ns_def["valores"].get(v)
            if v_def and "label" in v_def:
                for lang in ("es", "ca", "en"):
                    if lang in v_def["label"]:
                        label_snippets[lang].append(v_def["label"][lang])

    # New fields: url_enunciado (HTML with solution) and url_pdf (PDF page anchor).
    # Backwards-compat: if only "url" is set, infer — .html → url_enunciado, .pdf → url_pdf.
    url_enunciado = ejercicio.get("url_enunciado")
    url_pdf = ejercicio.get("url_pdf")
    legacy = ejercicio.get("url")
    if not url_enunciado and not url_pdf and legacy:
        if ".pdf" in legacy.lower():
            url_pdf = legacy
        else:
            url_enunciado = legacy

    # Extract page numbers within the exam PDFs.
    # Priority: explicit pages_enunciado/pages_solucion → #page= anchor in url → None
    def extract_page_from_url(u):
        if not u: return None
        import re as _re
        m = _re.search(r'#page=(\d+)', u)
        return int(m.group(1)) if m else None

    pages_enunciado = ejercicio.get("pages_enunciado")
    if pages_enunciado is None:
        p = extract_page_from_url(url_pdf)
        pages_enunciado = [p] if p else []
    elif isinstance(pages_enunciado, int):
        pages_enunciado = [pages_enunciado]

    pages_solucion = ejercicio.get("pages_solucion")
    if isinstance(pages_solucion, int):
        pages_solucion = [pages_solucion]

    # Solution URLs (optional)
    url_solucion_pdf = ejercicio.get("url_solucion_pdf")
    url_solucion_html = ejercicio.get("url_solucion_html")

    return {
        "id": ejercicio["id"],
        "titulo": ejercicio.get("titulo") or ejercicio.get("descriptor") or ejercicio["id"],
        "url_enunciado": url_enunciado,
        "url_pdf": url_pdf,
        "url_solucion_pdf": url_solucion_pdf,
        "url_solucion_html": url_solucion_html,
        "pages_enunciado": pages_enunciado or [],
        "pages_solucion": pages_solucion or [],
        "url": url_enunciado or url_pdf,
        "numero": ejercicio.get("numero"),
        "puntuacion": ejercicio.get("puntuacion"),
        "apartados": ejercicio.get("apartados", []),
        "apartados_count": len(ejercicio.get("apartados", [])),
        "coleccion": {
            "id": coleccion["id"],
            "titulo": coleccion.get("titulo"),
            "tipo": coleccion.get("tipo_coleccion"),
            "fecha": coleccion.get("fecha"),
            "url_index": coleccion.get("url_index"),
            "grupo": coleccion.get("grupo"),
            "promocion": coleccion.get("promocion"),
            "pdf_enunciados": coleccion.get("pdf_enunciados") or coleccion.get("pdf_original"),
            "pdf_soluciones": coleccion.get("pdf_soluciones"),
            "unidades_implicadas": coleccion.get("unidades_implicadas"),
        },
        "tags": merged_tags,
        "search_text": {
            "es": " ".join([ejercicio.get("titulo", "")] + label_snippets["es"]).lower(),
            "ca": " ".join([ejercicio.get("titulo", "")] + label_snippets["ca"]).lower(),
            "en": " ".join([ejercicio.get("titulo", "")] + label_snippets["en"]).lower(),
        },
    }


def main():
    errors = []
    warnings = []

    # 1. Load taxonomy
    taxonomy = load_json(TAGS_FILE)
    print(f"✓ Taxonomía cargada: {len(taxonomy['namespaces'])} namespaces")

    # 2. Load colecciones
    if not EJERCICIOS_DIR.exists():
        raise BuildError(f"No existe {EJERCICIOS_DIR}")
    coleccion_files = sorted(EJERCICIOS_DIR.glob("*.json"))
    print(f"✓ Colecciones encontradas: {len(coleccion_files)}")

    all_ids = {}
    index_entries = []

    skipped_old = []
    for cf in coleccion_files:
        col = load_json(cf)
        # Schema version filter: only process v3+. Older formats are kept on disk
        # but ignored (they used the old "TANS X.Y inventado" tagging).
        sv = col.get("schema_version", 1)
        if sv < 3:
            skipped_old.append(f"{cf.name} (schema_version={sv})")
            continue
        ctx_col = f"[{cf.name}] coleccion '{col.get('id')}'"

        # Validate colección-level tags
        errors += validate_tags(col.get("tags_coleccion", {}), taxonomy, ctx_col)

        # Suma de puntuaciones por ejercicio = puntuacion_total
        expected_total = col.get("puntuacion_total")
        suma = 0
        for ej in col.get("ejercicios", []):
            ctx_ej = f"[{cf.name}] ejercicio '{ej.get('id')}'"

            # Unique IDs
            if ej["id"] in all_ids:
                errors.append(f"{ctx_ej}: ID duplicado (ya en {all_ids[ej['id']]})")
            else:
                all_ids[ej["id"]] = cf.name

            # Sum apartados puntos = puntuacion
            punts_ap = sorted((a.get("puntos", 0) for a in ej.get("apartados", [])), reverse=True)
            # «Resol n de les m»: només compten els n apartats que l'alumne tria
            if ej.get("apartados_a_triar"):
                punts_ap = punts_ap[:ej["apartados_a_triar"]]
            apart_sum = sum(punts_ap)
            if "puntuacion" in ej and apart_sum != ej["puntuacion"]:
                errors.append(f"{ctx_ej}: suma de apartados={apart_sum} ≠ puntuacion={ej['puntuacion']}")
            suma += ej.get("puntuacion", 0)

            # Validate ejercicio-level tags
            errors += validate_tags(ej.get("tags", {}), taxonomy, ctx_ej)

            # Validate URLs exist (warning, not error)
            for url_field in ("url", "url_enunciado", "url_pdf"):
                u = ej.get(url_field)
                if u:
                    warnings += validate_url_exists(u, f"{ctx_ej} [{url_field}]")

            # Build index entry
            index_entries.append(build_index_entry(ej, col, taxonomy))

        if expected_total is not None and suma != expected_total:
            errors.append(f"{ctx_col}: suma ejercicios={suma} ≠ puntuacion_total={expected_total}")

        if col.get("url_index"):
            warnings += validate_url_exists(col["url_index"], ctx_col)

    # 3. Split apartados out of the index. Son texto único (~½ del peso del
    #    índice tras gzip) y la búsqueda del banco NO los necesita; solo
    #    /docencia/mi-examen/ los usa, y los carga aparte bajo demanda.
    apartados_map = {e["id"]: e.pop("apartados", []) for e in index_entries}

    index = {
        "schema_version": 3,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "taxonomy_path": "/assets/data/tags.json",
        "count": len(index_entries),
        "ejercicios": index_entries,
    }

    if skipped_old:
        print(f"\n⏭  Colecciones ignoradas (formato antiguo, schema_version<3):")
        for s in skipped_old:
            print(f"     {s}")

    # Print report
    print(f"\n─── Ejercicios indexados: {len(index_entries)} ───")
    for e in index_entries:
        print(f"  · {e['id']:30s} {e['titulo'][:60]}")

    if warnings:
        print(f"\n⚠ Warnings ({len(warnings)}):")
        for w in warnings:
            print(f"  {w}")

    if errors:
        print(f"\n✗ ERRORES ({len(errors)}):")
        for e in errors:
            print(f"  {e}")
        print("\nBuild abortado. Corrige los errores arriba.")
        sys.exit(1)

    with open(INDEX_OUT, "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False, indent=2)
    with open(APARTADOS_OUT, "w", encoding="utf-8") as f:
        json.dump(apartados_map, f, ensure_ascii=False, indent=2)

    print(f"\n✓ Índice escrito en {INDEX_OUT.relative_to(REPO_ROOT)} ({os.path.getsize(INDEX_OUT)} bytes)")
    print(f"✓ Apartados escritos en {APARTADOS_OUT.relative_to(REPO_ROOT)} ({os.path.getsize(APARTADOS_OUT)} bytes)")


if __name__ == "__main__":
    try:
        main()
    except BuildError as e:
        print(f"\n✗ {e}", file=sys.stderr)
        sys.exit(2)
