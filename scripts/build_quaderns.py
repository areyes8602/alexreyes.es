#!/usr/bin/env python3
"""Les zones privades de les matèries: el quadern d'avaluació de cadascuna.

Cada matèria del curs té la seva zona (/mates-2eso/, /mates-4eso/…) amb el
seu gate, la seva cookie i el mateix quadern: alumnes del grup, les
activitats de cada trimestre i l'avaluació final amb la nota dels tres.

D'aquí surten, per a cada zona de ZONES:

  <zona>/index.html                   la pàgina, de scripts/quadern_plantilla.html
  functions/<zona>/_auth.js           la sessió (fesSessio)
  functions/<zona>/_middleware.js     el gate (porta)
  functions/<zona>/api/login.js       entrar (fesLogin)
  functions/<zona>/api/logout.js      sortir (fesLogout)
  functions/<zona>/api/quadern.js     el quadern (fesQuadern)

Tota la lògica és a functions/_quadern.js, _entrada.js, _zona.js i
_sessio.js: aquí només hi ha els fils que la lliguen a cada carpeta.

Per afegir una matèria: una entrada a ZONES, la zona a
scripts/_zones_privades.py, el seu bloc a `_headers` i "privat_url" a la
matèria de build_active_subjects.py. Després:

  python3 scripts/build_quaderns.py
"""
import json
import re
from pathlib import Path

ARREL = Path(__file__).resolve().parent.parent
PLANTILLA = ARREL / "scripts" / "quadern_plantilla.html"

ZONES = [
    {
        "base": "/mates-2eso",
        "titol": "Matemàtiques · 2n d'ESO",
        "subtitol": "Acceso privado",
        "emoji": "📐",
        "cookie": "mates2eso_session",
        "hub": "/docencia/2eso/",
        # Els sis grups de nivell els porta scripts/mates_import_nivells.py;
        # el seu és Mig 3, i els dels companys es poden mirar.
        "grup": None,
        "meu": "Mig 3",
        "aules": True,
        # La classe d'on ve cada alumne: és el que creua amb la tutoria.
        "origen": True,
        "enllacos": [("/tutoria/", "Tutoria 2n ESO E")],
    },
    {
        "base": "/mates-3eso",
        "titol": "Matemàtiques · 3r d'ESO",
        "subtitol": "Acceso privado",
        "emoji": "📐",
        "cookie": "mates3eso_session",
        "hub": "/docencia/eso-3/",
        "grup": "3r ESO C",
    },
    {
        "base": "/mates-4eso",
        "titol": "Matemàtiques · 4t d'ESO",
        "subtitol": "Acceso privado",
        "emoji": "📐",
        "cookie": "mates4eso_session",
        "hub": "/docencia/eso-4/",
        "grup": "4t ESO D",
    },
    {
        "base": "/mates-1btl",
        "titol": "Matemàtiques Aplicades a les CCSS · 1r de Batxillerat",
        "subtitol": "Acceso privado",
        "emoji": "📊",
        "cookie": "mates1btl_session",
        "hub": "/docencia/ccss-1btl/",
        "grup": "1r BTL CCSS",
    },
    {
        "base": "/mates-ib",
        "titol": "IB Mathematics: AI · Promoció 2025-2027",
        "subtitol": "Acceso privado",
        "emoji": "🎓",
        "cookie": "matesib_session",
        "hub": "/docencia/ib-ai/2025-2027/",
        "grup": "IB AI 2025-27",
        # Les preguntes d'examen de l'IB (darrere de Cloudflare Access): l'Àlex
        # ho veu tot des d'aquí; l'alumnat només hi entra amb l'adreça.
        "enllacos": [("/mates-ib/api/preguntes", "Preguntes d'examen")],
    },
]

CAP = "// Generat per scripts/build_quaderns.py: no s'edita aquí.\n"


def versio_css():
    m = re.search(r"style\.css\?v=(\d+)", (ARREL / "index.html").read_text(encoding="utf-8"))
    return m.group(1) if m else "1"


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
             .replace('"', "&quot;"))


def pagina(z, plantilla, v):
    enllacos = [(href, text) for href, text in z.get("enllacos", [])]
    # La Copa Cangur es pot fer des de qualsevol matèria (l'Àlex, 14/12/2026).
    enllacos.append((f'{z["base"]}/copa/', "Copa Cangur"))
    enllacos.append((z["hub"], "Pàgina de la matèria"))
    enllacos.append((f'{z["base"]}/api/logout', "Tancar sessió"))
    html_enllacos = "\n        ".join(f'<a href="{esc(h)}">{esc(t)}</a>' for h, t in enllacos)
    config = {
        "base": z["base"],
        "titol": z["titol"],
        "meu": z.get("meu"),
        "aules": bool(z.get("aules")),
        "origen": bool(z.get("origen")),
    }
    s = plantilla
    for clau, valor in [
        ("__TITOL__", esc(z["titol"])),
        ("__CSS_V__", v),
        ("__ENLLACOS__", html_enllacos),
        # Dins d'un <script>: que cap «</» del JSON no el tanqui.
        ("__ZONA__", json.dumps(config, ensure_ascii=False).replace("</", "<\\/")),
    ]:
        assert clau in s, clau
        s = s.replace(clau, valor)
    return s


def funcions(z):
    base, nom = z["base"], z["base"].strip("/")
    zona = {
        "base": base, "titol": z["titol"], "subtitol": z["subtitol"], "emoji": z["emoji"],
    }
    quadern = {"materia": nom}
    if z.get("grup"):
        quadern["grup"] = z["grup"]
    return {
        "_auth.js": CAP + f"""// La sessió de {base}/: la seva cookie, amb Path={base}.
//
// Mateix usuari, mateixa contrasenya i mateix secret que la tutoria: és la
// mateixa persona entrant a coses seves. El que no comparteixen és la sessió:
// cada zona s'obre i es tanca per separat.
import {{ fesSessio }} from "../_sessio.js";

export {{ makeToken, verifyToken, timingEqual, privateHeaders, json, unauthorized, MAX_AGE }}
  from "../_sessio.js";

export const COOKIE = {json.dumps(z["cookie"])};
const sessio = fesSessio(COOKIE, {json.dumps(base)});

export const getSessionCookie = sessio.getSessionCookie;
export const sessionCookie = sessio.sessionCookie;
export const clearCookie = sessio.clearCookie;
export const requireSession = sessio.requireSession;
""",
        "_middleware.js": CAP + f"""// Guarda {base}/*: sense sessió vàlida no se serveix res.
import {{ porta }} from "../_zona.js";
import {{ requireSession }} from "./_auth.js";

export const ZONA = {{
  ...{json.dumps(zona, ensure_ascii=False)},
  requireSession,
}};

export async function onRequest(context) {{
  return porta(context, ZONA);
}}
""",
        "api/login.js": CAP + f"""// POST {base}/api/login — valida credencials i obre la sessió de la zona.
import {{ fesLogin }} from "../../_entrada.js";
import {{ sessionCookie }} from "../_auth.js";

export const {{ onRequestPost, onRequestGet }} = fesLogin({{ sessionCookie }}, {json.dumps(base)});
""",
        "api/logout.js": CAP + f"""// {base}/api/logout — tanca la sessió d'aquesta zona i torna a la matèria.
import {{ fesLogout }} from "../../_entrada.js";
import {{ clearCookie }} from "../_auth.js";

export const onRequest = fesLogout({{ clearCookie }}, {json.dumps(z["hub"])});
""",
        "api/copa.js": CAP + f"""// {base}/api/copa — la taula del jurat de la Copa Cangur (functions/_copa.js).
// Aquí sí que hi ha les solucions: només amb la sessió de la zona.
import {{ fesCopa }} from "../../_copa.js";
import {{ requireSession }} from "../_auth.js";

export const {{ onRequestGet, onRequestPost }} = fesCopa({{ materia: {json.dumps(nom)}, requireSession }});
""",
        "api/quadern.js": CAP + f"""// {base}/api/quadern — el quadern d'avaluació (functions/_quadern.js).
import {{ fesQuadern }} from "../../_quadern.js";
import {{ requireSession }} from "../_auth.js";

export const {{ onRequestGet, onRequestPost }} = fesQuadern({{
  ...{json.dumps(quadern, ensure_ascii=False)},
  requireSession,
}});
""",
    }


def main():
    plantilla = PLANTILLA.read_text(encoding="utf-8")
    copa_plantilla = (ARREL / "scripts" / "copa_plantilla.html").read_text(encoding="utf-8")
    v = versio_css()
    for z in ZONES:
        nom = z["base"].strip("/")
        dest = ARREL / nom / "index.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(pagina(z, plantilla, v), encoding="utf-8")
        # La taula del jurat de la Copa Cangur: la mateixa pàgina a totes les
        # zones, amb el nom de la matèria a la capçalera.
        copa = ARREL / nom / "copa" / "index.html"
        copa.parent.mkdir(parents=True, exist_ok=True)
        assert "__MATERIA__" in copa_plantilla
        copa.write_text(copa_plantilla.replace("__MATERIA__", esc(z["titol"])), encoding="utf-8")
        for rel, contingut in funcions(z).items():
            f = ARREL / "functions" / nom / rel
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(contingut, encoding="utf-8")
        print(f"✓ {nom}")


if __name__ == "__main__":
    main()
