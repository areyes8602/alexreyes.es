#!/usr/bin/env python3
"""goodnotes_estat.py — Detecta las páginas nuevas o cambiadas de los cuadernos de GoodNotes.

GoodNotes sube a Drive el cuaderno ENTERO en cada copia. Este script compara cada
página con lo que ya se vio la última vez (data/goodnotes-estado.json) y deja, para
las páginas nuevas o cambiadas, una imagen de la página entera y otra de la cabecera
(fecha, unidad, título, tipo y marca Web / No web) para leerlas.

Solo cuentan las páginas que llevan la plantilla (su capa de texto tiene el campo
«TÍTOL DE LA CLASSE» o «TÍTULO DE LA CLASE»): la portada y las páginas sueltas se ignoran.

Uso:
    python3 scripts/goodnotes_estat.py detecta <carpeta_con_pdfs> <carpeta_salida>
        → escribe <salida>/pendientes.json y las imágenes; NO toca el estado.
    python3 scripts/goodnotes_estat.py confirma <carpeta_salida>
        → guarda en data/goodnotes-estado.json los hashes de pendientes.json
          (se llama cuando el PR ya está abierto).

El hash es del render en gris a 50 ppp, no de los bytes del PDF, porque GoodNotes
regenera el archivo cada vez aunque la página no cambie.
"""
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
ESTADO = REPO / "data" / "goodnotes-estado.json"
MARCAS_PLANTILLA = ("TÍTOL DE LA CLASSE", "TÍTULO DE LA CLASE")


def num_paginas(pdf):
    out = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True, check=True).stdout
    for linea in out.splitlines():
        if linea.startswith("Pages:"):
            return int(linea.split()[1])
    return 0


def tiene_plantilla(pdf, n):
    txt = subprocess.run(["pdftotext", "-f", str(n), "-l", str(n), str(pdf), "-"],
                         capture_output=True, text=True).stdout
    return any(m in txt for m in MARCAS_PLANTILLA)


def hash_pagina(pdf, n):
    ppm = subprocess.run(["pdftoppm", "-f", str(n), "-l", str(n), "-r", "50", "-gray", str(pdf)],
                         capture_output=True, check=True).stdout
    return hashlib.sha256(ppm).hexdigest()[:16]


def render(pdf, n, destino, dpi, recorte_cabecera=False):
    args = ["pdftoppm", "-f", str(n), "-l", str(n), "-r", str(dpi), "-png", "-singlefile"]
    if recorte_cabecera:
        # La cabecera ocupa más o menos el 17 % superior de la página.
        ancho = subprocess.run(["pdfinfo", "-f", str(n), "-l", str(n), str(pdf)],
                               capture_output=True, text=True).stdout
        w = h = None
        for linea in ancho.splitlines():
            if linea.startswith(f"Page {n:>4} size:") or (linea.startswith("Page") and "size:" in linea):
                partes = linea.split("size:")[1].split()
                w, h = float(partes[0]), float(partes[2])
        if w and h:
            args += ["-x", "0", "-y", "0", "-W", str(int(w * dpi / 72)), "-H", str(int(h * 0.17 * dpi / 72))]
    subprocess.run(args + [str(pdf), str(destino)], check=True, stderr=subprocess.DEVNULL)


def cargar_estado():
    if ESTADO.exists():
        return json.loads(ESTADO.read_text(encoding="utf-8"))
    return {"cuadernos": {}}


def detecta(carpeta, salida):
    salida.mkdir(parents=True, exist_ok=True)
    estado = cargar_estado()
    pendientes = []
    for pdf in sorted(carpeta.glob("*.pdf")):
        cuaderno = pdf.stem
        vistos = estado["cuadernos"].get(cuaderno, {}).get("paginas", {})
        total = num_paginas(pdf)
        for n in range(1, total + 1):
            if not tiene_plantilla(pdf, n):
                continue
            h = hash_pagina(pdf, n)
            if vistos.get(str(n)) == h:
                continue
            base = salida / f"{cuaderno} p{n:03d}"
            render(pdf, n, base, 110)
            render(pdf, n, Path(f"{base} cabecera"), 150, recorte_cabecera=True)
            pendientes.append({"cuaderno": cuaderno, "pdf": str(pdf), "pagina": n, "hash": h,
                               "nueva": str(n) not in vistos,
                               "imagen": f"{base}.png", "cabecera": f"{base} cabecera.png"})
        print(f"{cuaderno}: {total} páginas, {sum(1 for p in pendientes if p['cuaderno'] == cuaderno)} nuevas o cambiadas")
    (salida / "pendientes.json").write_text(json.dumps(pendientes, ensure_ascii=False, indent=2), encoding="utf-8")


def confirma(salida):
    estado = cargar_estado()
    pendientes = json.loads((salida / "pendientes.json").read_text(encoding="utf-8"))
    ahora = datetime.now(timezone.utc).isoformat(timespec="seconds")
    for p in pendientes:
        c = estado["cuadernos"].setdefault(p["cuaderno"], {"paginas": {}})
        c["paginas"][str(p["pagina"])] = p["hash"]
        c["actualizado"] = ahora
    ESTADO.parent.mkdir(parents=True, exist_ok=True)
    ESTADO.write_text(json.dumps(estado, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"Estado guardado: {len(pendientes)} páginas")


if __name__ == "__main__":
    if len(sys.argv) >= 4 and sys.argv[1] == "detecta":
        detecta(Path(sys.argv[2]), Path(sys.argv[3]))
    elif len(sys.argv) >= 3 and sys.argv[1] == "confirma":
        confirma(Path(sys.argv[2]))
    else:
        print(__doc__)
        sys.exit(1)
