#!/usr/bin/env python3
"""build_jocs.py — El racó «Jocs i curiositats» de Docència (es, ca, en).

Escriu el hub /docencia/juegos/ i el primer joc, Cifras (/docencia/juegos/cifras/),
a l'arrel (castellà), a /ca/ i a /en/, amb els mateixos slugs. La barra i el peu
surten de la /docencia/index.html de cada idioma, així no se separen. El joc és
assets/js/diana.js i el seu estil, assets/css/jocs.css.

Un joc nou és una entrada més a JOCS i una pàgina més (i la seva entrada al
desc del racó de scripts/build_docencia_index.py).

Uso:
    python3 scripts/build_jocs.py
    # i després, com sempre: add_hreflang.py, add_og_tags.py, add_jsonld.py, build_sitemap.py
"""
import re
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PREFIX = {"es": "", "ca": "/ca", "en": "/en"}
BASE = "https://alexreyes.es"
V = "202612160045"

T = {
    "es": {
        "inici": "Inicio", "doc": "Docencia", "raco": "Juegos y curiosidades", "skip": "Saltar al contenido",
        "hub_desc": "Juegos de matemáticas para jugar en clase, con el proyector, o en casa, y curiosidades para pensar un rato.",
        "hub_p": "Juegos de matemáticas para jugar en clase, con el proyector, o en casa. Y, poco a poco, curiosidades para pensar un rato.",
        "jocs": "Juegos", "curios": "Curiosidades", "aviat": "próximamente",
        "curios_p": "Problemas curiosos, paradojas y números con historia.",
        "diana": "Cifras",
        "diana_sub": "juego de cálculo",
        "diana_desc": "Con seis números y las cuatro operaciones, llega al número objetivo o acércate lo máximo antes de que se acabe el tiempo.",
        "diana_p": "Elige seis números, saca un objetivo de tres cifras y, con sumas, restas, multiplicaciones y divisiones, llega a él o quédate lo más cerca posible antes de que se acabe el tiempo. Al final verás la mejor solución.",
        "cats": [("Bajos", "1, 2, 3"), ("Medios", "4, 5, 6"), ("Altos", "7, 8, 9, 10"), ("Grandes", "25, 50, 75, 100"), ("Muy grandes", "150, 200, 250, 500")],
        "pick": "Elige seis números", "pick_p": "Cada vez que tocas una categoría sale un número al azar de esa categoría.",
        "azar": "Completar al azar", "borrar": "Vaciar", "lanzar": "Sacar el objetivo",
        "nivell": "Nivel", "normal": "Normal", "dificil": "Difícil", "obj": "Objetivo", "tiempo": "Tiempo", "durada": "Tiempo por ronda", "so": "Sonido",
        "pantalla": "Pantalla completa", "nova": "Nueva partida",
        "jugar": "Tus números", "ops": "Operaciones", "desfes": "Deshacer", "reinicia": "Volver a empezar",
        "pasos": "Tus operaciones", "millor": "Tu mejor número", "pausa": "Pausa", "acaba": "Ver la solución", "pista": "¿Se puede llegar exactamente?",
        "regles": "Reglas",
        "regles_l": [
            "Cada número se usa como mucho una vez, y no hace falta usarlos todos.",
            "Solo sumas, restas, multiplicaciones y divisiones, y solo con números naturales: nada de negativos ni de fracciones (la división tiene que ser exacta).",
            "Cada resultado se puede volver a usar como un número más.",
            "Nivel difícil: siete números, una categoría más (150, 200, 250 y 500) y un objetivo de cuatro cifras, del 1000 al 9999.",
            "Gana quien llega al objetivo o, si nadie llega, quien se queda más cerca.",
            "En clase: el proyector enseña los números y el tiempo, cada uno lo intenta en su papel y, al acabar, se comparan los resultados con la mejor solución.",
        ],
        "como": "Cómo se juega en la pantalla",
        "como_p": "Arrastra un número encima de otro y elige la operación en el menú que sale, con el resultado ya hecho. También puedes tocar un número, una operación y otro número. Los dos se cambian por el resultado y «Deshacer» quita la última operación. Funciona con ratón, en el móvil y en una pantalla táctil o pizarra digital.",
    },
    "ca": {
        "inici": "Inici", "doc": "Docència", "raco": "Jocs i curiositats", "skip": "Salta al contingut",
        "hub_desc": "Jocs de matemàtiques per jugar a classe, amb el projector, o a casa, i curiositats per pensar una estona.",
        "hub_p": "Jocs de matemàtiques per jugar a classe, amb el projector, o a casa. I, a poc a poc, curiositats per pensar una estona.",
        "jocs": "Jocs", "curios": "Curiositats", "aviat": "aviat",
        "curios_p": "Problemes curiosos, paradoxes i nombres amb història.",
        "diana": "Xifres",
        "diana_sub": "joc de càlcul",
        "diana_desc": "Amb sis nombres i les quatre operacions, arriba al nombre objectiu o acosta-t'hi tant com puguis abans que s'acabi el temps.",
        "diana_p": "Tria sis nombres, treu un objectiu de tres xifres i, amb sumes, restes, multiplicacions i divisions, arriba-hi o queda't tan a prop com puguis abans que s'acabi el temps. Al final veuràs la millor solució.",
        "cats": [("Baixos", "1, 2, 3"), ("Mitjans", "4, 5, 6"), ("Alts", "7, 8, 9, 10"), ("Grans", "25, 50, 75, 100"), ("Molt grans", "150, 200, 250, 500")],
        "pick": "Tria sis nombres", "pick_p": "Cada cop que toques una categoria en surt un nombre a l'atzar.",
        "azar": "Completa a l'atzar", "borrar": "Buida", "lanzar": "Treu l'objectiu",
        "nivell": "Nivell", "normal": "Normal", "dificil": "Difícil", "obj": "Objectiu", "tiempo": "Temps", "durada": "Temps per ronda", "so": "So",
        "pantalla": "Pantalla completa", "nova": "Partida nova",
        "jugar": "Els teus nombres", "ops": "Operacions", "desfes": "Desfés", "reinicia": "Torna a començar",
        "pasos": "Les teves operacions", "millor": "El teu millor nombre", "pausa": "Pausa", "acaba": "Mostra la solució", "pista": "S'hi pot arribar exactament?",
        "regles": "Regles",
        "regles_l": [
            "Cada nombre es fa servir com a molt un cop, i no cal fer-los servir tots.",
            "Només sumes, restes, multiplicacions i divisions, i només amb nombres naturals: res de negatius ni de fraccions (la divisió ha de ser exacta).",
            "Cada resultat es pot tornar a fer servir com un nombre més.",
            "Nivell difícil: set nombres, una categoria més (150, 200, 250 i 500) i un objectiu de quatre xifres, del 1000 al 9999.",
            "Guanya qui arriba a l'objectiu o, si no hi arriba ningú, qui s'hi queda més a prop.",
            "A classe: el projector ensenya els nombres i el temps, cadascú ho prova al seu paper i, en acabar, es comparen els resultats amb la millor solució.",
        ],
        "como": "Com es juga a la pantalla",
        "como_p": "Arrossega un nombre damunt d'un altre i tria l'operació al menú que surt, amb el resultat ja fet. També pots tocar un nombre, una operació i un altre nombre. Tots dos es canvien pel resultat i «Desfés» treu l'última operació. Funciona amb ratolí, al mòbil i en una pantalla tàctil o pissarra digital.",
    },
    "en": {
        "inici": "Home", "doc": "Teaching", "raco": "Games and curiosities", "skip": "Skip to content",
        "hub_desc": "Maths games to play in class, on the projector, or at home, and curiosities to think about for a while.",
        "hub_p": "Maths games to play in class, on the projector, or at home. And, little by little, curiosities to think about for a while.",
        "jocs": "Games", "curios": "Curiosities", "aviat": "coming soon",
        "curios_p": "Curious problems, paradoxes and numbers with a story.",
        "diana": "Numbers",
        "diana_sub": "arithmetic game",
        "diana_desc": "With six numbers and the four operations, reach the target number or get as close as you can before time runs out.",
        "diana_p": "Pick six numbers, draw a three-digit target and, adding, subtracting, multiplying and dividing, reach it or get as close as you can before time runs out. At the end you will see the best solution.",
        "cats": [("Low", "1, 2, 3"), ("Middle", "4, 5, 6"), ("High", "7, 8, 9, 10"), ("Big", "25, 50, 75, 100"), ("Very big", "150, 200, 250, 500")],
        "pick": "Pick six numbers", "pick_p": "Each time you tap a category, a random number from it comes out.",
        "azar": "Fill at random", "borrar": "Clear", "lanzar": "Draw the target",
        "nivell": "Level", "normal": "Normal", "dificil": "Hard", "obj": "Target", "tiempo": "Time", "durada": "Time per round", "so": "Sound",
        "pantalla": "Full screen", "nova": "New game",
        "jugar": "Your numbers", "ops": "Operations", "desfes": "Undo", "reinicia": "Start over",
        "pasos": "Your operations", "millor": "Your best number", "pausa": "Pause", "acaba": "Show the solution", "pista": "Can it be reached exactly?",
        "regles": "Rules",
        "regles_l": [
            "Each number can be used at most once, and you don't have to use them all.",
            "Only addition, subtraction, multiplication and division, and only with whole numbers: no negatives and no fractions (division must be exact).",
            "Every result can be used again as one more number.",
            "Hard level: seven numbers, one more category (150, 200, 250 and 500) and a four-digit target, from 1000 to 9999.",
            "Whoever reaches the target wins or, if nobody does, whoever gets closest.",
            "In class: the projector shows the numbers and the time, everyone tries on paper and, at the end, the results are compared with the best solution.",
        ],
        "como": "How to play on screen",
        "como_p": "Drag one number onto another and pick the operation from the menu that appears, with the result already worked out. You can also tap a number, an operation and another number. Both are replaced by the result, and “Undo” removes the last operation. It works with a mouse, on a phone and on a touch screen or interactive whiteboard.",
    },
}
OG_LOCALE = {"es": "es_ES", "ca": "ca_ES", "en": "en_US"}


def xrom(lang):
    """La barra i el peu de la /docencia/ de l'idioma, tal com són."""
    s = (REPO / PREFIX[lang].lstrip("/") / "docencia/index.html").read_text(encoding="utf-8")
    nav = re.search(r"<nav>.*?</nav>", s, re.S).group(0)
    peu = re.search(r"<footer>.*?</footer>", s, re.S).group(0)
    return nav, peu


def lang_sw(path, lang):
    parts = []
    for l in ("es", "ca", "en"):
        act = ' class="lang-active"' if l == lang else ''
        parts.append(f'<a href="{PREFIX[l]}{path}"{act}>{l.upper()}</a>')
    return '<span class="lang-sep">&middot;</span>'.join(parts)


def pagina(lang, path, titol, desc, migues, cos, extra_head=""):
    t = T[lang]
    nav, peu = xrom(lang)
    nav = re.sub(r'(<div class="lang-sw">\s*).*?(\s*</div>)', lambda m: m.group(1) + lang_sw(path, lang) + m.group(2), nav, count=1, flags=re.S)
    url = f"{BASE}{PREFIX[lang]}{path}"
    alt = "\n".join(f'<meta property="og:locale:alternate" content="{OG_LOCALE[l]}">' for l in ("es", "ca", "en") if l != lang)
    mig = []
    for nom, href in migues:
        mig.append(f'      <a href="{href}">{nom}</a>\n      <span class="sep">/</span>')
    return f"""<!DOCTYPE html>
<html lang="{lang}" data-versions="es={path} ca=/ca{path} en=/en{path}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{titol} — Àlex Reyes</title>
<meta name="description" content="{desc}">
<script>(function(){{var s=localStorage.getItem('theme');if(s)document.documentElement.setAttribute('data-theme',s);else document.documentElement.setAttribute('data-theme','light');}})();</script>
<script src="/assets/js/lang-persist.js?v=202612102213"></script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" media="print" onload="this.media='all'"><noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap"></noscript>
<link rel="stylesheet" href="/style.css?v=202612132215">
<link rel="stylesheet" href="/assets/css/jocs.css?v={V}">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{titol} — Àlex Reyes">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://alexreyes.es/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{OG_LOCALE[lang]}">
{alt}
<meta property="og:site_name" content="alexreyes.es">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{titol} — Àlex Reyes">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="https://alexreyes.es/og-image.jpg">
{extra_head}</head>
<body>
<a class="skip-link" href="#main">{t["skip"]}</a>
{nav}

<main id="main">
  <div class="container ample" style="padding-top:2.2rem;padding-bottom:5rem">

    <div class="breadcrumb">
{chr(10).join(mig)}
      <span class="current">{titol}</span>
    </div>
{cos}
  </div>
</main>

{peu}

<script>
function toggleMenu(){{document.querySelector("nav").classList.toggle("open");}}function toggleTheme(){{var h=document.documentElement,n=h.getAttribute('data-theme')==='dark'?'light':'dark';h.setAttribute('data-theme',n);localStorage.setItem('theme',n);}}
</script>
<script defer src="/assets/js/search.js?v=202612102213"></script>
</body>
</html>
"""


def hub(lang):
    t = T[lang]; p = PREFIX[lang]
    cos = f"""
    <div class="page-header">
      <span class="section-label">{t["doc"]}</span>
      <h1 style="margin:0.3rem 0 0.8rem">{t["raco"]}</h1>
      <p style="font-size:1rem;color:var(--text-soft)">{t["hub_p"]}</p>
    </div>

    <section class="jc-seccio">
      <h2>{t["jocs"]}</h2>
      <ul class="jc-llista">
        <li><a href="{p}/docencia/juegos/cifras/"><span class="jc-nom">{t["diana"]}</span><span class="jc-sub">{t["diana_sub"]}</span></a><p>{t["diana_desc"]}</p></li>
      </ul>
    </section>

    <section class="jc-seccio">
      <h2>{t["curios"]}</h2>
      <ul class="jc-llista">
        <li class="jc-off"><span class="jc-nom">{t["curios_p"]}</span><span class="jc-sub">{t["aviat"]}</span></li>
      </ul>
    </section>
"""
    return pagina(lang, "/docencia/juegos/", t["raco"], t["hub_desc"],
                  [(t["inici"], f"{p}/"), (t["doc"], f"{p}/docencia/")], cos)


def diana(lang):
    t = T[lang]; p = PREFIX[lang]
    cats = "\n".join(
        f'          <button type="button" class="dn-cat" data-cat="{i}"><span>{nom}</span><small>{rang}</small></button>'
        for i, (nom, rang) in enumerate(t["cats"]))
    ops = "".join(f'<button type="button" class="dn-op" data-op="{o}" aria-label="{o}">{o}</button>' for o in ("+", "−", "×", "÷"))
    regles = "\n".join(f"        <li>{r}</li>" for r in t["regles_l"])
    cos = f"""
    <div class="page-header dn-cap">
      <span class="section-label">{t["raco"]}</span>
      <h1 style="margin:0.3rem 0 0.8rem">{t["diana"]}</h1>
      <p style="font-size:1rem;color:var(--text-soft)">{t["diana_p"]}</p>
    </div>

    <div id="diana" class="dn" data-fase="tria">
      <div class="dn-eines">
        <div class="dn-nivell" role="group" aria-label="{t["nivell"]}"><button type="button" data-nivell="normal">{t["normal"]}</button><button type="button" data-nivell="dificil">{t["dificil"]}</button></div>
        <label class="dn-camp">{t["durada"]} <select id="dn-durada"></select></label>
        <label class="dn-camp"><input type="checkbox" id="dn-so"> {t["so"]}</label>
        <span class="dn-espai"></span>
        <button type="button" class="btn btn-secondary" id="dn-pantalla">{t["pantalla"]}</button>
        <button type="button" class="btn btn-tonal" id="dn-nova">{t["nova"]}</button>
      </div>

      <div class="dn-escena">
        <div class="dn-obj-bloc">
          <span class="dn-et">{t["obj"]}</span>
          <span class="dn-obj" id="dn-obj" aria-live="polite">?</span>
        </div>
        <div class="dn-temps">
          <span class="dn-et">{t["tiempo"]}</span>
          <span class="dn-seg" id="dn-seg">60</span>
          <span class="dn-barra"><span class="dn-barra-in" id="dn-barra-in"></span></span>
        </div>
      </div>

      <section class="dn-tria">
        <h2 id="dn-pick">{t["pick"]}</h2>
        <div class="dn-nums" id="dn-tria-nums"></div>
        <p class="dn-nota">{t["pick_p"]} <span id="dn-falten"></span></p>
        <div class="dn-cats">
{cats}
        </div>
        <div class="dn-accions">
          <button type="button" class="btn btn-secondary" id="dn-azar">{t["azar"]}</button>
          <button type="button" class="btn btn-secondary" id="dn-borrar">{t["borrar"]}</button>
          <button type="button" class="btn dn-primari" id="dn-lanzar">{t["lanzar"]}</button>
        </div>
      </section>

      <section class="dn-joc">
        <div class="dn-tauler">
          <div>
            <h2>{t["jugar"]}</h2>
            <div class="dn-fitxes" id="dn-fitxes"></div>
            <div class="dn-ops" role="group" aria-label="{t["ops"]}">{ops}</div>
            <p class="dn-avis" id="dn-avis" role="status"></p>
            <div class="dn-accions">
              <button type="button" class="btn btn-secondary" id="dn-desfes">{t["desfes"]}</button>
              <button type="button" class="btn btn-secondary" id="dn-reinicia">{t["reinicia"]}</button>
              <button type="button" class="btn btn-secondary" id="dn-pausa">{t["pausa"]}</button>
              <button type="button" class="btn btn-secondary" id="dn-pista">{t["pista"]}</button>
              <button type="button" class="btn dn-primari" id="dn-acaba">{t["acaba"]}</button>
            </div>
            <p class="dn-pista-txt" id="dn-pista-txt" role="status"></p>
          </div>
          <div class="dn-costat">
            <p class="dn-et">{t["millor"]}</p>
            <p class="dn-millor" id="dn-millor">—</p>
            <p class="dn-et">{t["pasos"]}</p>
            <ol class="dn-llista" id="dn-passos"></ol>
          </div>
        </div>
        <div class="dn-sol" id="dn-sol" hidden></div>
      </section>
    </div>

    <section class="dn-regles">
      <h2>{t["regles"]}</h2>
      <ul>
{regles}
      </ul>
      <h3>{t["como"]}</h3>
      <p>{t["como_p"]}</p>
    </section>
"""
    titol = t["diana"]
    return pagina(lang, "/docencia/juegos/cifras/", titol, t["diana_desc"],
                  [(t["inici"], f"{p}/"), (t["doc"], f"{p}/docencia/"), (t["raco"], f"{p}/docencia/juegos/")], cos,
                  extra_head=f'<script defer src="/assets/js/diana.js?v={V}"></script>\n')


def main():
    for lang in ("es", "ca", "en"):
        base = REPO / PREFIX[lang].lstrip("/") / "docencia/juegos"
        (base / "cifras").mkdir(parents=True, exist_ok=True)
        (base / "index.html").write_text(hub(lang), encoding="utf-8")
        (base / "cifras/index.html").write_text(diana(lang), encoding="utf-8")
        print(f"  ✓ {base.relative_to(REPO)}/ (hub i cifras)")


if __name__ == "__main__":
    main()
