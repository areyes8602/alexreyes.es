"""Pràctiques d'aula en PDF de Jocs i curiositats (Àlex, 20/12/2026).

Per a cada pàgina que en té sentit, una fitxa per imprimir i treballar a classe, en
es/ca/en, amb la versió de l'alumne i la de solucions. Aquest script escriu l'HTML de
cada fitxa a /tmp/practiques/ i scripts/build_practiques.js en fa els PDF, al costat
de la pàgina del joc:
    docencia/juegos/<slug>/practica-aula.pdf  (+ -soluciones / -solucions / -solutions)
Format de les llistes de Docència: una sola capçalera a la 1a pàgina, peu amb el títol
i el número de pàgina en pastilla índigo (el posa el .js).
"""
import json
from math import gcd
from pathlib import Path

SORTIDA = Path("/tmp/practiques")
PREFIX = {"es": "", "ca": "ca/", "en": "en/"}
NOMS = {"es": ("practica-aula", "soluciones"), "ca": ("practica-aula", "solucions"), "en": ("classroom-worksheet", "solutions")}
CAP = {
    "es": {"marca": "alexreyes.es · Divulgación · Juegos y curiosidades", "tipus": "Práctica de aula", "sol": "Soluciones",
           "nom": "Nombre y apellidos", "grup": "Grupo", "data": "Fecha"},
    "ca": {"marca": "alexreyes.es · Divulgació · Jocs i curiositats", "tipus": "Pràctica d'aula", "sol": "Solucions",
           "nom": "Nom i cognoms", "grup": "Grup", "data": "Data"},
    "en": {"marca": "alexreyes.es · Outreach · Games and curiosities", "tipus": "Classroom worksheet", "sol": "Solutions",
           "nom": "Name", "grup": "Group", "data": "Date"},
}

CSS = """
@page { size: A4; }
* { box-sizing: border-box; }
body { font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; font-size: 10.5pt; color: #111; line-height: 1.45; margin: 0; }
.cap { border: 1.5px solid #4338ca; border-radius: 8px; padding: 0.55rem 0.9rem 0.6rem; margin: 0 0 0.9rem; }
.cap .curs { display: flex; justify-content: space-between; align-items: center; font-size: 8.5pt; color: #4338ca; font-weight: 700; }
.cap .tipus { background: #4338ca; color: #fff; border-radius: 999px; padding: 0.05rem 0.6rem; font-size: 7.5pt; letter-spacing: 0.06em; text-transform: uppercase; }
.cap .tipus.s { background: #15803d; }
.cap h1 { font-size: 17pt; margin: 0.2rem 0 0.1rem; line-height: 1.2; }
.cap .niv { font-size: 9pt; color: #444; }
.cap .dades { display: grid; grid-template-columns: 3fr 1fr 1fr; gap: 1.2rem; margin-top: 0.55rem; font-size: 9pt; color: #333; }
.cap .dades span { border-bottom: 1px solid #999; padding-bottom: 0.1rem; }
.intro { font-size: 9.5pt; color: #333; margin: 0 0 0.4rem; }
h2 { font-size: 11pt; font-weight: 700; color: #3730a3; background: #eef2ff; border-left: 4px solid #4338ca; padding: 0.32rem 0.65rem; margin: 1.3rem 0 0.6rem; border-radius: 0 4px 4px 0; break-after: avoid; }
.ex { break-inside: avoid; margin: 0 0 0.6rem; }
.ex > p { margin: 0.2rem 0 0.35rem; }
.n { display: inline-flex; align-items: center; justify-content: center; width: 1.45rem; height: 1.45rem; border-radius: 50%; background: #15803d; color: #fff; font-weight: 700; font-size: 9pt; margin-right: 0.4rem; }
.let { color: #15803d; font-weight: 700; margin-right: 0.25rem; }
table { border-collapse: collapse; margin: 0.3rem 0 0.4rem; font-size: 9.5pt; }
th, td { border: 1px solid #94a3b8; padding: 0.25rem 0.6rem; text-align: center; min-width: 3.2rem; }
th { background: #f1f5f9; font-weight: 600; }
td.esq, th.esq { text-align: left; }
.figs { display: flex; flex-wrap: wrap; gap: 0.8rem 1.4rem; align-items: flex-end; margin: 0.3rem 0 0.4rem; }
.figs figure { margin: 0; text-align: center; font-size: 9pt; font-weight: 700; color: #3730a3; }
.ll { border-bottom: 1px solid #bbb; height: 1.45rem; }
.sol { color: #15803d; font-weight: 600; }
.solp { color: #15803d; margin: 0.15rem 0 0.4rem; }
"""


def poly_dades(P):
    """(I, B, A) d'un polígon de la trama: àrea pel cordó de sabata, vora pel mcd."""
    a2 = b = 0
    for i, (x1, y1) in enumerate(P):
        x2, y2 = P[(i + 1) % len(P)]
        a2 += x1 * y2 - x2 * y1
        b += gcd(abs(x2 - x1), abs(y2 - y1))
    a = abs(a2) / 2
    return int(a - b / 2 + 1), b, a


def trama(w, h, polis=(), u=17, forat=None):
    """SVG d'una trama de punts de w × h amb els polígons dibuixats."""
    m = 8
    W, H = w * u + 2 * m, h * u + 2 * m
    X = lambda x: m + x * u
    Y = lambda y: m + (h - y) * u
    out = [f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    for P in polis:
        pts = " ".join(f"{X(x)},{Y(y)}" for x, y in P)
        out.append(f'<polygon points="{pts}" fill="#e0e7ff" stroke="#4338ca" stroke-width="1.6" fill-rule="evenodd"/>')
    if forat:
        pts = " ".join(f"{X(x)},{Y(y)}" for x, y in forat)
        out.append(f'<polygon points="{pts}" fill="#fff" stroke="#4338ca" stroke-width="1.6"/>')
    for i in range(w + 1):
        for j in range(h + 1):
            out.append(f'<circle cx="{X(i)}" cy="{Y(j)}" r="1.5" fill="#64748b"/>')
    out.append("</svg>")
    return "".join(out)


def num(x, lang):
    s = f"{x:g}"
    return s if lang == "en" else s.replace(".", ",")


def cap(lang, titol, nivell, sol):
    c = CAP[lang]
    t = f'<span class="tipus s">{c["sol"]}</span>' if sol else f'<span class="tipus">{c["tipus"]}</span>'
    return f"""<div class="cap"><div class="curs"><span>{c["marca"]}</span>{t}</div>
<h1>{titol}</h1><div class="niv">{nivell}</div>
<div class="dades"><span>{c["nom"]}:</span><span>{c["grup"]}:</span><span>{c["data"]}:</span></div></div>"""


def ex(n, titol, cos):
    return f'<div class="ex"><p><span class="n">{n}</span><b>{titol}</b></p>{cos}</div>'


def resp(sol, text, linies=2):
    """La resposta: en verd a les solucions, ratlles per escriure a la de l'alumne."""
    return f'<p class="solp">{text}</p>' if sol else '<div class="ll"></div>' * linies


def cel(sol, valor):
    return f'<span class="sol">{valor}</span>' if sol else ""


# ─── El teorema de Pick ─────────────────────────────────────────────────────
PICK_FIGS = [[(0, 0), (4, 0), (4, 3), (0, 3)], [(0, 0), (5, 0), (2, 3)], [(0, 0), (4, 0), (4, 1), (2, 3), (0, 2)],
             [(0, 0), (3, 1), (6, 0), (4, 3), (3, 5), (2, 3)]]
PICK_I0 = [[(0, 0), (1, 0), (0, 1)], [(0, 0), (2, 0), (0, 1)], [(0, 0), (3, 0), (0, 1)], [(0, 0), (3, 0), (3, 1), (0, 1)]]
PICK_B3 = [[(0, 0), (2, 1), (1, 2)], [(0, 0), (3, 1), (1, 2)], [(0, 0), (4, 1), (1, 2)]]

TX_PICK = {
    "es": {"t": "El teorema de Pick", "niv": "1.º y 2.º de ESO · una sesión · con la página proyectada: alexreyes.es/docencia/juegos/teorema-pick/",
           "intro": "Material: lápiz y regla. En una trama de puntos, I son los puntos que quedan dentro del polígono y B los que están en el borde (los vértices cuentan como borde).",
           "b1": "Contar y medir", "e1": "Contar puntos y calcular áreas",
           "e1p": "Para cada figura, cuenta I y B. Calcula el área en cuadraditos: cuéntalos o parte la figura en rectángulos y triángulos rectángulos (un triángulo rectángulo es medio rectángulo).",
           "fig": "Figura", "I": "I (dentro)", "B": "B (borde)", "A": "Área",
           "b2": "Descubrir la regla", "e2": "Polígonos sin puntos dentro",
           "e2p": "Estas figuras tienen I = 0. Completa la tabla. ¿Qué relación hay entre B y el área?",
           "e2r": "El área es la mitad de B menos 1: A = B/2 − 1.",
           "e3": "Triángulos con tres puntos en el borde", "e3p": "Ahora B = 3 siempre. Completa la tabla. ¿Cómo cambia el área cuando I aumenta en 1?",
           "e3r": "Cada punto de dentro suma 1 al área: con B = 3, A = I + 1/2, que es lo mismo que I + 3/2 − 1.",
           "e4": "La conjetura", "e4p": "Junta lo que has visto en 2 y 3 y escribe una fórmula para el área con I y B. Compruébala con las cuatro figuras de la actividad 1.",
           "e4r": "A = I + B/2 − 1 (teorema de Pick, 1899). Figura 1: 6 + 7 − 1 = 12; figura 2: 4 + 4,5 − 1 = 7,5; figura 3: 5 + 5 − 1 = 9; figura 4: 9 + 3 − 1 = 11.",
           "b3": "Retos", "e5": "Dibuja y comprueba",
           "e5p": "En la trama, dibuja <span class=\"let\">a)</span> un polígono de área 5 sin puntos dentro; <span class=\"let\">b)</span> un polígono de área 4 con dos puntos dentro. Comprueba en la página que la fórmula coincide.",
           "e5r": "a) Hace falta B = 12, por ejemplo un rectángulo de 1 × 5. b) Hace falta B = 6, por ejemplo el triángulo de vértices (0, 0), (4, 0) y (1, 2).",
           "e6": "Un museo con un patio", "e6p": "Esta figura tiene un agujero. Cuenta I y B (los dos bordes cuentan) y calcula el área de lo coloreado. ¿Funciona la fórmula? ¿Por cuánto falla?",
           "e6r": "I = 0, B = 16 + 8 = 24 y el área es 16 − 4 = 12. La fórmula da 0 + 12 − 1 = 11: falla por 1. Con h agujeros, A = I + B/2 − 1 + h.",
           "e7": "Para pensar", "e7p": "¿Se puede dibujar en la trama un triángulo equilátero? Piensa qué tipo de número da la fórmula de Pick y qué tipo de número es el área de un equilátero.",
           "e7r": "No. Por Pick, el área es un entero o la mitad de uno. Un equilátero de lado l tiene área (√3/4)·l² con l² entero (Pitágoras): sería irracional."},
    "ca": {"t": "El teorema de Pick", "niv": "1r i 2n d'ESO · una sessió · amb la pàgina projectada: alexreyes.es/ca/docencia/juegos/teorema-pick/",
           "intro": "Material: llapis i regle. En una trama de punts, I són els punts que queden dins del polígon i B els que són a la vora (els vèrtexs compten com a vora).",
           "b1": "Comptar i mesurar", "e1": "Comptar punts i calcular àrees",
           "e1p": "Per a cada figura, compta I i B. Calcula l'àrea en quadradets: compta'ls o parteix la figura en rectangles i triangles rectangles (un triangle rectangle és mig rectangle).",
           "fig": "Figura", "I": "I (dins)", "B": "B (vora)", "A": "Àrea",
           "b2": "Descobrir la regla", "e2": "Polígons sense punts a dins",
           "e2p": "Aquestes figures tenen I = 0. Completa la taula. Quina relació hi ha entre B i l'àrea?",
           "e2r": "L'àrea és la meitat de B menys 1: A = B/2 − 1.",
           "e3": "Triangles amb tres punts a la vora", "e3p": "Ara B = 3 sempre. Completa la taula. Com canvia l'àrea quan I augmenta en 1?",
           "e3r": "Cada punt de dins suma 1 a l'àrea: amb B = 3, A = I + 1/2, que és el mateix que I + 3/2 − 1.",
           "e4": "La conjectura", "e4p": "Ajunta el que has vist a la 2 i a la 3 i escriu una fórmula per a l'àrea amb I i B. Comprova-la amb les quatre figures de l'activitat 1.",
           "e4r": "A = I + B/2 − 1 (teorema de Pick, 1899). Figura 1: 6 + 7 − 1 = 12; figura 2: 4 + 4,5 − 1 = 7,5; figura 3: 5 + 5 − 1 = 9; figura 4: 9 + 3 − 1 = 11.",
           "b3": "Reptes", "e5": "Dibuixa i comprova",
           "e5p": "A la trama, dibuixa <span class=\"let\">a)</span> un polígon d'àrea 5 sense punts a dins; <span class=\"let\">b)</span> un polígon d'àrea 4 amb dos punts a dins. Comprova a la pàgina que la fórmula coincideix.",
           "e5r": "a) Calen B = 12, per exemple un rectangle d'1 × 5. b) Calen B = 6, per exemple el triangle de vèrtexs (0, 0), (4, 0) i (1, 2).",
           "e6": "Un museu amb un pati", "e6p": "Aquesta figura té un forat. Compta I i B (les dues vores compten) i calcula l'àrea del que està pintat. Funciona la fórmula? Per quant falla?",
           "e6r": "I = 0, B = 16 + 8 = 24 i l'àrea és 16 − 4 = 12. La fórmula dona 0 + 12 − 1 = 11: falla per 1. Amb h forats, A = I + B/2 − 1 + h.",
           "e7": "Per pensar", "e7p": "Es pot dibuixar a la trama un triangle equilàter? Pensa quin tipus de nombre dona la fórmula de Pick i quin tipus de nombre és l'àrea d'un equilàter.",
           "e7r": "No. Per Pick, l'àrea és un enter o la meitat d'un. Un equilàter de costat l té àrea (√3/4)·l² amb l² enter (Pitàgores): seria irracional."},
    "en": {"t": "Pick's theorem", "niv": "1st and 2nd ESO · one lesson · with the page on the board: alexreyes.es/en/docencia/juegos/teorema-pick/",
           "intro": "You need a pencil and a ruler. On a dot grid, I is the number of points inside the polygon and B the number on its boundary (corners count as boundary).",
           "b1": "Count and measure", "e1": "Counting points and finding areas",
           "e1p": "For each shape, count I and B. Find the area in unit squares: count them, or split the shape into rectangles and right triangles (a right triangle is half a rectangle).",
           "fig": "Shape", "I": "I (inside)", "B": "B (boundary)", "A": "Area",
           "b2": "Find the rule", "e2": "Polygons with no points inside",
           "e2p": "These shapes have I = 0. Fill in the table. How are B and the area related?",
           "e2r": "The area is half of B minus 1: A = B/2 − 1.",
           "e3": "Triangles with three boundary points", "e3p": "Now B = 3 every time. Fill in the table. How does the area change when I goes up by 1?",
           "e3r": "Each inside point adds 1 to the area: with B = 3, A = I + 1/2, which is the same as I + 3/2 − 1.",
           "e4": "The conjecture", "e4p": "Put together what you found in 2 and 3 and write a formula for the area in terms of I and B. Test it on the four shapes in activity 1.",
           "e4r": "A = I + B/2 − 1 (Pick's theorem, 1899). Shape 1: 6 + 7 − 1 = 12; shape 2: 4 + 4.5 − 1 = 7.5; shape 3: 5 + 5 − 1 = 9; shape 4: 9 + 3 − 1 = 11.",
           "b3": "Challenges", "e5": "Draw and check",
           "e5p": "On the grid, draw <span class=\"let\">a)</span> a polygon of area 5 with no points inside; <span class=\"let\">b)</span> a polygon of area 4 with two points inside. Check on the web page that the formula agrees.",
           "e5r": "a) You need B = 12, for example a 1 × 5 rectangle. b) You need B = 6, for example the triangle with corners (0, 0), (4, 0) and (1, 2).",
           "e6": "A museum with a courtyard", "e6p": "This shape has a hole. Count I and B (both boundaries count) and work out the shaded area. Does the formula work? By how much is it off?",
           "e6r": "I = 0, B = 16 + 8 = 24 and the area is 16 − 4 = 12. The formula gives 0 + 12 − 1 = 11: it is off by 1. With h holes, A = I + B/2 − 1 + h.",
           "e7": "Think about it", "e7p": "Can you draw an equilateral triangle on the grid? Think about what kind of number Pick's formula gives and what kind of number the area of an equilateral triangle is.",
           "e7r": "No. By Pick, the area is a whole number or half of one. An equilateral triangle with side l has area (√3/4)·l² with l² a whole number (Pythagoras): it would be irrational."},
}


def taula_pick(lang, figs, sol, noms, cols=("I", "B", "A")):
    t = TX_PICK[lang]
    cap_ = "".join(f"<th>{t[c]}</th>" for c in cols)
    files = []
    for nom, P in zip(noms, figs):
        I, B, A = poly_dades(P)
        v = {"I": I, "B": B, "A": num(A, lang)}
        files.append(f'<tr><td>{nom}</td>' + "".join(f"<td>{cel(sol, v[c]) if c != 'given' else ''}</td>" for c in cols) + "</tr>")
    return f'<table><tr><th>{t["fig"]}</th>{cap_}</tr>{"".join(files)}</table>'


def pick(lang, sol):
    t = TX_PICK[lang]
    figs = "".join(f"<figure>{trama(6, 5, [P])}<figcaption>{i + 1}</figcaption></figure>" for i, P in enumerate(PICK_FIGS))
    i0 = "".join(f"<figure>{trama(3, 1, [P], u=24)}<figcaption>{c}</figcaption></figure>" for c, P in zip("ABCD", PICK_I0))
    b3 = "".join(f"<figure>{trama(4, 2, [P], u=22)}<figcaption>{c}</figcaption></figure>" for c, P in zip("EFG", PICK_B3))
    # a la taula de B = 3, el B ja es dona; a la d'I = 0, la I
    def taula_fixa(figs_, noms, fix):
        cols = ("B", "A") if fix == "I" else ("I", "A")
        files = []
        for nom, P in zip(noms, figs_):
            I, B, A = poly_dades(P)
            v = {"I": I, "B": B, "A": num(A, lang)}
            files.append(f"<tr><td>{nom}</td><td>{v[fix]}</td>" + "".join(f"<td>{cel(sol, v[c])}</td>" for c in cols) + "</tr>")
        return f'<table><tr><th>{t["fig"]}</th><th>{t[fix]}</th>' + "".join(f"<th>{t[c]}</th>" for c in cols) + f'</tr>{"".join(files)}</table>'
    forat = trama(4, 4, [[(0, 0), (4, 0), (4, 4), (0, 4)]], forat=[(1, 1), (3, 1), (3, 3), (1, 3)])
    buida = trama(16, 7)
    cos = [
        f'<p class="intro">{t["intro"]}</p>',
        f'<h2>{t["b1"]}</h2>',
        ex(1, t["e1"], f'<p>{t["e1p"]}</p><div class="figs">{figs}</div>' + taula_pick(lang, PICK_FIGS, sol, "1234")),
        f'<h2>{t["b2"]}</h2>',
        ex(2, t["e2"], f'<p>{t["e2p"]}</p><div class="figs">{i0}</div>' + taula_fixa(PICK_I0, "ABCD", "I") + resp(sol, t["e2r"])),
        ex(3, t["e3"], f'<p>{t["e3p"]}</p><div class="figs">{b3}</div>' + taula_fixa(PICK_B3, "EFG", "B") + resp(sol, t["e3r"])),
        ex(4, t["e4"], f'<p>{t["e4p"]}</p>' + resp(sol, t["e4r"], 3)),
        f'<h2>{t["b3"]}</h2>',
        ex(5, t["e5"], f'<p>{t["e5p"]}</p><div class="figs">{buida}</div>' + resp(sol, t["e5r"], 0)),
        ex(6, t["e6"], f'<p>{t["e6p"]}</p><div class="figs"><figure>{forat}</figure></div>' + resp(sol, t["e6r"])),
        ex(7, t["e7"], f'<p>{t["e7p"]}</p>' + resp(sol, t["e7r"], 3)),
    ]
    return t["t"], cap(lang, t["t"], t["niv"], sol) + "".join(cos)


# ─── La paradoxa de Simpson ─────────────────────────────────────────────────
TX_SIMPSON = {
    "es": {"t": "La paradoja de Simpson", "niv": "4.º de ESO y bachillerato · una sesión · con la página proyectada: alexreyes.es/docencia/juegos/simpson/",
           "intro": "Material: calculadora. Redondea los porcentajes a una cifra decimal.",
           "b1": "Un caso real", "e1": "Cálculos renales",
           "e1p": "Un estudio de 1986 comparó dos tratamientos para quitar cálculos del riñón. Son los casos con éxito y los casos tratados. Completa los porcentajes.",
           "pet": "Cálculos pequeños", "gran": "Cálculos grandes", "tot": "Total", "tA": "Tratamiento A", "tB": "Tratamiento B",
           "e1q": "¿Qué tratamiento funciona mejor con los cálculos pequeños? ¿Y con los grandes? ¿Y en el total?",
           "e1r": "A gana en los pequeños (93,1 % frente a 86,7 %) y en los grandes (73,0 % frente a 68,8 %). B gana en el total (82,6 % frente a 78,0 %).",
           "e2": "El total es una media ponderada",
           "e2p": "Calcula qué fracción w de los casos de cada tratamiento eran cálculos pequeños. Comprueba que el total es w · (% pequeños) + (1 − w) · (% grandes).",
           "e2r": "A: w = 87/350 ≈ 0,25 y 0,25 · 93,1 + 0,75 · 73,0 ≈ 78,0 %. B: w = 270/350 ≈ 0,77 y 0,77 · 86,7 + 0,23 · 68,8 ≈ 82,6 %. B se aplicó sobre todo a los casos fáciles.",
           "b2": "Otro contexto", "e3": "Dos jugadoras de baloncesto",
           "e3p": "Son los tiros encestados y los tiros intentados en una temporada (datos inventados). Completa la tabla y contesta: ¿quién tira mejor?",
           "t2": "Tiros de 2", "t3": "Triples", "jA": "Jugadora A", "jB": "Jugadora B",
           "e3r": "A: 60 % en tiros de 2, 40 % en triples y 45 % en total. B: 55 %, 35 % y 53 %. A tira mejor de cada tipo, pero B tiene más acierto total porque casi todos sus tiros son de 2, que son más fáciles.",
           "e4": "Constrúyelo tú",
           "e4p": "Inventa los números de una tabla con dos opciones y dos grupos en la que una opción gane en los dos grupos y pierda en el total. Pista: dale a la opción mejor casi todos sus casos en el grupo difícil. Compruébalo en la pestaña «El tuyo» de la página.",
           "e4r": "Por ejemplo: A con 9/10 y 30/90 (90 % y 33 %, total 39 %) y B con 72/90 y 3/10 (80 % y 30 %, total 75 %).",
           "b3": "Para pensar", "e5": "¿Qué comparación es la buena?",
           "e5p": "<span class=\"let\">a)</span> Un médico no sabe aún si tu cálculo es grande o pequeño. ¿Qué tratamiento debería elegir? ¿Por qué? <span class=\"let\">b)</span> ¿Cuándo no puede aparecer la paradoja, aunque los porcentajes sean distintos?",
           "e5r": "a) A. El tamaño del cálculo influye a la vez en qué tratamiento se elige y en el resultado: la comparación justa es dentro de cada grupo. b) Cuando las dos opciones tienen la misma proporción de casos en cada grupo (mismo w): entonces quien gana en los dos grupos gana en el total. Por eso los ensayos reparten a los pacientes al azar."},
    "ca": {"t": "La paradoxa de Simpson", "niv": "4t d'ESO i batxillerat · una sessió · amb la pàgina projectada: alexreyes.es/ca/docencia/juegos/simpson/",
           "intro": "Material: calculadora. Arrodoneix els percentatges a una xifra decimal.",
           "b1": "Un cas real", "e1": "Càlculs renals",
           "e1p": "Un estudi de 1986 va comparar dos tractaments per treure càlculs del ronyó. Són els casos amb èxit i els casos tractats. Completa els percentatges.",
           "pet": "Càlculs petits", "gran": "Càlculs grans", "tot": "Total", "tA": "Tractament A", "tB": "Tractament B",
           "e1q": "Quin tractament funciona millor amb els càlculs petits? I amb els grans? I en el total?",
           "e1r": "A guanya en els petits (93,1 % davant del 86,7 %) i en els grans (73,0 % davant del 68,8 %). B guanya en el total (82,6 % davant del 78,0 %).",
           "e2": "El total és una mitjana ponderada",
           "e2p": "Calcula quina fracció w dels casos de cada tractament eren càlculs petits. Comprova que el total és w · (% petits) + (1 − w) · (% grans).",
           "e2r": "A: w = 87/350 ≈ 0,25 i 0,25 · 93,1 + 0,75 · 73,0 ≈ 78,0 %. B: w = 270/350 ≈ 0,77 i 0,77 · 86,7 + 0,23 · 68,8 ≈ 82,6 %. B es va aplicar sobretot als casos fàcils.",
           "b2": "Un altre context", "e3": "Dues jugadores de bàsquet",
           "e3p": "Són els tirs encistellats i els tirs intentats en una temporada (dades inventades). Completa la taula i contesta: qui tira millor?",
           "t2": "Tirs de 2", "t3": "Triples", "jA": "Jugadora A", "jB": "Jugadora B",
           "e3r": "A: 60 % en tirs de 2, 40 % en triples i 45 % en total. B: 55 %, 35 % i 53 %. A tira millor de cada tipus, però B té més encert total perquè gairebé tots els seus tirs són de 2, que són més fàcils.",
           "e4": "Construeix-lo tu",
           "e4p": "Inventa els nombres d'una taula amb dues opcions i dos grups en què una opció guanyi als dos grups i perdi en el total. Pista: dona a l'opció millor gairebé tots els seus casos al grup difícil. Comprova-ho a la pestanya «El teu» de la pàgina.",
           "e4r": "Per exemple: A amb 9/10 i 30/90 (90 % i 33 %, total 39 %) i B amb 72/90 i 3/10 (80 % i 30 %, total 75 %).",
           "b3": "Per pensar", "e5": "Quina comparació és la bona?",
           "e5p": "<span class=\"let\">a)</span> Una metgessa encara no sap si el teu càlcul és gran o petit. Quin tractament hauria de triar? Per què? <span class=\"let\">b)</span> Quan no pot aparèixer la paradoxa, encara que els percentatges siguin diferents?",
           "e5r": "a) A. La mida del càlcul influeix alhora en quin tractament es tria i en el resultat: la comparació justa és dins de cada grup. b) Quan les dues opcions tenen la mateixa proporció de casos a cada grup (mateix w): aleshores qui guanya als dos grups guanya en el total. Per això els assajos reparteixen els pacients a l'atzar."},
    "en": {"t": "Simpson's paradox", "niv": "4th ESO and BTL · one lesson · with the page on the board: alexreyes.es/en/docencia/juegos/simpson/",
           "intro": "You need a calculator. Round percentages to one decimal place.",
           "b1": "A real case", "e1": "Kidney stones",
           "e1p": "A 1986 study compared two treatments for removing kidney stones. These are the successful cases and the cases treated. Fill in the percentages.",
           "pet": "Small stones", "gran": "Large stones", "tot": "Total", "tA": "Treatment A", "tB": "Treatment B",
           "e1q": "Which treatment works better for small stones? And for large ones? And overall?",
           "e1r": "A wins for small stones (93.1 % against 86.7 %) and for large ones (73.0 % against 68.8 %). B wins overall (82.6 % against 78.0 %).",
           "e2": "The total is a weighted mean",
           "e2p": "Work out what fraction w of each treatment's cases were small stones. Check that the total is w · (% small) + (1 − w) · (% large).",
           "e2r": "A: w = 87/350 ≈ 0.25 and 0.25 · 93.1 + 0.75 · 73.0 ≈ 78.0 %. B: w = 270/350 ≈ 0.77 and 0.77 · 86.7 + 0.23 · 68.8 ≈ 82.6 %. B was used mostly on the easy cases.",
           "b2": "Another context", "e3": "Two basketball players",
           "e3p": "These are the shots made and shots taken in one season (made-up data). Fill in the table and answer: who is the better shooter?",
           "t2": "2-pointers", "t3": "3-pointers", "jA": "Player A", "jB": "Player B",
           "e3r": "A: 60 % on 2-pointers, 40 % on 3-pointers and 45 % overall. B: 55 %, 35 % and 53 %. A is better at each type of shot, but B has the higher overall rate because almost all her shots are 2-pointers, which are easier.",
           "e4": "Build your own",
           "e4p": "Make up the numbers for a table with two options and two groups in which one option wins in both groups and loses overall. Hint: give the better option almost all its cases in the hard group. Check it on the «Yours» tab of the page.",
           "e4r": "For example: A with 9/10 and 30/90 (90 % and 33 %, total 39 %) and B with 72/90 and 3/10 (80 % and 30 %, total 75 %).",
           "b3": "Think about it", "e5": "Which comparison is the right one?",
           "e5p": "<span class=\"let\">a)</span> A doctor doesn't know yet whether your stone is large or small. Which treatment should she choose? Why? <span class=\"let\">b)</span> When can the paradox not happen, even if the percentages are different?",
           "e5r": "a) A. The size of the stone affects both which treatment is chosen and the outcome: the fair comparison is within each group. b) When both options have the same proportion of cases in each group (the same w): then whoever wins in both groups wins overall. That is why trials assign patients at random."},
}


GRUP = {"es": "Grupo", "ca": "Grup", "en": "Group"}


def pct(s, n, lang):
    return num(round(100 * s / n, 1), lang) + " %"


def taula_2x2(lang, sol, files, g1, g2, tot):
    out = [f'<table><tr><th class="esq"></th><th>{g1}</th><th>%</th><th>{g2}</th><th>%</th><th>{tot}</th><th>%</th></tr>']
    for nom, (s1, n1), (s2, n2) in files:
        out.append(f'<tr><td class="esq"><b>{nom}</b></td><td>{s1} / {n1}</td><td>{cel(sol, pct(s1, n1, lang))}</td>'
                   f'<td>{s2} / {n2}</td><td>{cel(sol, pct(s2, n2, lang))}</td>'
                   f'<td>{cel(sol, f"{s1 + s2} / {n1 + n2}")}</td><td>{cel(sol, pct(s1 + s2, n1 + n2, lang))}</td></tr>')
    return "".join(out) + "</table>"


def simpson(lang, sol):
    t = TX_SIMPSON[lang]
    renal = taula_2x2(lang, sol, [(t["tA"], (81, 87), (192, 263)), (t["tB"], (234, 270), (55, 80))], t["pet"], t["gran"], t["tot"])
    basquet = taula_2x2(lang, sol, [(t["jA"], (30, 50), (60, 150)), (t["jB"], (99, 180), (7, 20))], t["t2"], t["t3"], t["tot"])
    buida = (f'<table><tr><th class="esq"></th><th>{GRUP[lang]} 1</th><th>%</th><th>{GRUP[lang]} 2</th><th>%</th><th>{t["tot"]}</th><th>%</th></tr>'
             + "".join(f'<tr><td class="esq"><b>{x}</b></td>' + "<td>&nbsp;&nbsp;&nbsp;/&nbsp;&nbsp;&nbsp;</td><td></td>" * 3 + "</tr>" for x in ("A", "B")) + "</table>")
    cos = [
        f'<p class="intro">{t["intro"]}</p>',
        f'<h2>{t["b1"]}</h2>',
        ex(1, t["e1"], f'<p>{t["e1p"]}</p>{renal}<p>{t["e1q"]}</p>' + resp(sol, t["e1r"])),
        ex(2, t["e2"], f'<p>{t["e2p"]}</p>' + resp(sol, t["e2r"], 3)),
        f'<h2>{t["b2"]}</h2>',
        ex(3, t["e3"], f'<p>{t["e3p"]}</p>{basquet}' + resp(sol, t["e3r"], 3)),
        ex(4, t["e4"], f'<p>{t["e4p"]}</p>' + ("" if sol else buida) + resp(sol, t["e4r"], 0)),
        f'<h2>{t["b3"]}</h2>',
        ex(5, t["e5"], f'<p>{t["e5p"]}</p>' + resp(sol, t["e5r"], 5)),
    ]
    return t["t"], cap(lang, t["t"], t["niv"], sol) + "".join(cos)


PRACTIQUES = {"teorema-pick": pick, "simpson": simpson}
for _m in ("practiques_prob", "practiques_num", "practiques_jocs", "practiques_geo"):
    PRACTIQUES.update(__import__(_m).PRACTIQUES)


def main():
    SORTIDA.mkdir(parents=True, exist_ok=True)
    feines = []
    import sys
    nomes = sys.argv[1:]
    for slug, fn in PRACTIQUES.items():
        if nomes and slug not in nomes:
            continue
        for lang in ("es", "ca", "en"):
            base, suf = NOMS[lang]
            for sol in (False, True):
                titol, cos = fn(lang, sol)
                html = f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{cos}</body></html>'
                nom = f"{slug}-{lang}-{'s' if sol else 'a'}.html"
                (SORTIDA / nom).write_text(html, encoding="utf-8")
                pdf = f"{PREFIX[lang]}docencia/juegos/{slug}/{base}{'-' + suf if sol else ''}.pdf"
                feines.append({"html": str(SORTIDA / nom), "pdf": pdf, "titol": titol + (f" · {CAP[lang]['sol']}" if sol else "")})
    (SORTIDA / "feines.json").write_text(json.dumps(feines, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"  ✓ {len(feines)} fitxes a {SORTIDA}")


if __name__ == "__main__":
    main()
