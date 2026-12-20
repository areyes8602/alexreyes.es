"""Pràctiques d'aula d'equacions, piràmides, grafs i jocs (build_practiques.py): balança i
capses de mistos, piràmide de nombres, ponts de Königsberg, Nim i torres de Hanoi. Cada
funció torna (títol, cos HTML) per a un idioma i per a la versió de l'alumne o la de
solucions. Els dibuixos (balances, piràmides, grafs) són SVG fets aquí mateix."""
from math import cos, sin, pi

URL = {"es": "alexreyes.es/docencia/juegos/", "ca": "alexreyes.es/ca/docencia/juegos/", "en": "alexreyes.es/en/docencia/juegos/"}
IND, VERD, GRIS = "#4338ca", "#15803d", "#64748b"


def _B():
    import build_practiques as B
    return B


def taula(capcal, files):
    th = "".join(f"<th>{c}</th>" for c in capcal)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in f) + "</tr>" for f in files)
    return f"<table><tr>{th}</tr>{tr}</table>"


def figs(items):
    return '<div class="figs">' + "".join(f"<figure>{svg}<figcaption>{cap}</figcaption></figure>" for svg, cap in items) + "</div>"


# ─── Dibuixos ───────────────────────────────────────────────────────────────
def balanca(esq, dre):
    """Balança en equilibri: cada plat és (nombre de x, nombre d'unitats)."""
    W, H = 300, 120
    o = [f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">',
         f'<path d="M150 112 L150 30 M120 112 L180 112" stroke="{GRIS}" stroke-width="3"/>',
         f'<path d="M20 30 L280 30" stroke="{GRIS}" stroke-width="3"/><circle cx="150" cy="30" r="4" fill="{GRIS}"/>']
    for cx, (nx, n1) in ((75, esq), (225, dre)):
        o.append(f'<path d="M{cx - 60} 82 L{cx + 60} 82 M{cx - 50} 30 L{cx - 60} 82 M{cx + 50} 30 L{cx + 60} 82" stroke="{GRIS}" stroke-width="1.5" fill="none"/>')
        peces = ["x"] * nx + ["1"] * n1
        files = [peces[i:i + 8] for i in range(0, len(peces), 8)]
        for f, fila in enumerate(files):
            x0 = cx - len(fila) * 14 / 2
            y = 66 - f * 16
            for k, p in enumerate(fila):
                x = x0 + k * 14
                if p == "x":
                    o.append(f'<rect x="{x}" y="{y}" width="13" height="15" rx="2" fill="#e0e7ff" stroke="{IND}"/>'
                             f'<text x="{x + 6.5}" y="{y + 11.5}" font-size="10" text-anchor="middle" fill="{IND}" font-style="italic" font-weight="700">x</text>')
                else:
                    o.append(f'<circle cx="{x + 6.5}" cy="{y + 9}" r="6" fill="#fef3c7" stroke="#b45309"/>'
                             f'<text x="{x + 6.5}" y="{y + 12.5}" font-size="9" text-anchor="middle" fill="#92400e">1</text>')
    o.append("</svg>")
    return "".join(o)


def piramide(pisos, sol, valors_sol=None, w=50):
    """Piràmide de maons: pisos de dalt a baix; None = maó buit (a les solucions, el
    valor de valors_sol en verd)."""
    h = 28
    n = len(pisos)
    W, H = n * w + 4, n * h + 4
    o = [f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    for i, fila in enumerate(pisos):
        x0 = 2 + (n - len(fila)) * w / 2
        for j, v in enumerate(fila):
            x, y = x0 + j * w, 2 + i * h
            o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" stroke="{IND}" stroke-width="1.3"/>')
            if v is None and sol and valors_sol:
                v, col = valors_sol[i][j], VERD
            else:
                col = "#111"
            if v is not None:
                o.append(f'<text x="{x + w / 2}" y="{y + 19}" font-size="12.5" text-anchor="middle" fill="{col}" font-weight="600">{v}</text>')
    o.append("</svg>")
    return "".join(o)


def graf(P, arestes, W=170, H=140):
    """Graf: P = {nom: (x, y)} en [0, 1]; arestes = (a, b, corba) amb corba 0 recta o un
    desplaçament perquè dues arestes entre els mateixos vèrtexs no se solapin."""
    m = 14
    X = lambda p: m + p[0] * (W - 2 * m)
    Y = lambda p: m + p[1] * (H - 2 * m)
    o = [f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    for a, b, k in arestes:
        x1, y1, x2, y2 = X(P[a]), Y(P[a]), X(P[b]), Y(P[b])
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        dx, dy = x2 - x1, y2 - y1
        L = (dx * dx + dy * dy) ** 0.5 or 1
        cx, cy = mx - dy / L * k, my + dx / L * k
        o.append(f'<path d="M{x1:.1f} {y1:.1f} Q{cx:.1f} {cy:.1f} {x2:.1f} {y2:.1f}" fill="none" stroke="{IND}" stroke-width="2"/>')
    for nom, p in P.items():
        o.append(f'<circle cx="{X(p):.1f}" cy="{Y(p):.1f}" r="8" fill="#fff" stroke="{IND}" stroke-width="2"/>'
                 f'<text x="{X(p):.1f}" y="{Y(p) + 3.5:.1f}" font-size="9.5" text-anchor="middle" font-weight="700" fill="{IND}">{nom}</text>')
    o.append("</svg>")
    return "".join(o)


def graus(arestes):
    g = {}
    for a, b, _ in arestes:
        g[a] = g.get(a, 0) + 1
        g[b] = g.get(b, 0) + 1
    return g


KON_P = {"A": (0.5, 0.0), "B": (0.5, 1.0), "C": (0.2, 0.5), "D": (0.92, 0.5)}
KON_E = [("A", "C", 14), ("A", "C", -14), ("B", "C", 14), ("B", "C", -14), ("A", "D", 0), ("B", "D", 0), ("C", "D", 0)]
CASA_P = {"A": (0.1, 1.0), "B": (0.9, 1.0), "C": (0.9, 0.42), "D": (0.1, 0.42), "E": (0.5, 0.0)}
CASA_E = [("A", "B", 0), ("B", "C", 0), ("C", "D", 0), ("D", "A", 0), ("A", "C", 0), ("B", "D", 0), ("C", "E", 0), ("D", "E", 0)]
QUAD_P = {"A": (0.1, 1.0), "B": (0.9, 1.0), "C": (0.9, 0.0), "D": (0.1, 0.0)}
QUAD_E = [("A", "B", 0), ("B", "C", 0), ("C", "D", 0), ("D", "A", 0), ("A", "C", 0), ("B", "D", 0)]
PENT_P = {k: (0.5 + 0.45 * cos(-pi / 2 + 2 * pi * i / 5), 0.52 + 0.48 * sin(-pi / 2 + 2 * pi * i / 5)) for i, k in enumerate("ABCDE")}
PENT_E = [(a, b, 0) for i, a in enumerate("ABCDE") for b in "ABCDE"[i + 1:]]
GRAFS = [(KON_P, KON_E), (CASA_P, CASA_E), (QUAD_P, QUAD_E), (PENT_P, PENT_E)]


# ─── Equacions ──────────────────────────────────────────────────────────────
BAL = [((3, 2), (0, 11), 3), ((2, 5), (1, 9), 4), ((4, 1), (2, 7), 3)]


def eq_txt(p):
    nx, n1 = p
    t = ("x" if nx == 1 else f"{nx}x") if nx else ""
    return f"{t} + {n1}" if t and n1 else (t or str(n1))


TX_EQ = {
    "es": {"t": "Ecuaciones con balanza y cerillas", "niv": "1.º y 2.º de ESO · una sesión · con la página proyectada: " + URL["es"] + "ecuaciones/",
           "intro": "Cada caja con una x pesa lo mismo; cada bola pesa 1. Las balanzas están en equilibrio: los dos platos pesan igual. Si queréis hacerlo con las manos, servid unas cajas de cerillas cerradas, todas con las mismas cerillas dentro, y cerillas sueltas.",
           "b1": "La balanza", "e1": "Escribir y resolver",
           "e1p": "Para cada balanza, escribe la ecuación. Después resuélvela quitando o repartiendo lo mismo en los dos platos, y apunta cada paso como una ecuación nueva.",
           "bal": "Balanza", "eq": "Ecuación", "pas": "Pasos", "x": "x =",
           "pasos": ["3x + 2 = 11 → 3x = 9 → x = 3", "2x + 5 = x + 9 → x + 5 = 9 → x = 4", "4x + 1 = 2x + 7 → 2x + 1 = 7 → 2x = 6 → x = 3"],
           "e2": "Qué quiere decir «pasar»", "e2p": "En clase se dice «pasa restando» o «pasa dividiendo». ¿Qué se hace en la balanza cuando una cosa «pasa restando»? ¿Y cuando «pasa dividiendo»?",
           "e2r": "«Pasar restando» es quitar lo mismo de los dos platos: la balanza sigue en equilibrio. «Pasar dividiendo» es repartir cada plato en partes iguales y quedarse con una: si 3 cajas pesan 9, una pesa 3.",
           "b2": "Las cajas de cerillas", "e3": "¿Cuántas cerillas hay en cada caja?",
           "e3p": "Todas las cajas tienen las mismas cerillas. Escribe la ecuación y resuélvela.",
           "cas": ["En la mesa de la izquierda hay 2 cajas y 3 cerillas sueltas; en la de la derecha, 1 caja y 8 cerillas sueltas. Hay las mismas cerillas en las dos mesas.",
                   "Izquierda: 3 cajas y 1 cerilla. Derecha: 1 caja y 9 cerillas."],
           "cas_r": ["2c + 3 = c + 8 → c + 3 = 8 → c = 5 cerillas.", "3c + 1 = c + 9 → 2c + 1 = 9 → 2c = 8 → c = 4 cerillas."],
           "b3": "Para pensar", "e4": "Una balanza imposible",
           "e4p": "Intenta resolver 2x + 7 = x + 3 con la balanza. ¿Qué pasa? ¿Tiene solución la ecuación?",
           "e4r": "Al quitar una x de cada lado queda x + 7 = 3: una caja y 7 bolas pesan menos que 3 bolas, y eso con pesos no puede pasar. La ecuación sí tiene solución, x = −4, pero es un número negativo: la balanza se queda corta y hace falta el álgebra.",
           "e5": "Inventa la tuya", "e5p": "Inventa una balanza con x en los dos platos cuya solución sea x = 6. Dibújala, escribe la ecuación y pásasela a un compañero.",
           "e5r": "Por ejemplo, 3x + 2 = x + 14: con x = 6, 20 = 20. Cualquier ecuación que se cumpla con x = 6 vale."},
    "ca": {"t": "Equacions amb balança i mistos", "niv": "1r i 2n d'ESO · una sessió · amb la pàgina projectada: " + URL["ca"] + "ecuaciones/",
           "intro": "Cada capsa amb una x pesa el mateix; cada bola pesa 1. Les balances estan en equilibri: els dos plats pesen igual. Si ho voleu fer amb les mans, feu servir unes capses de mistos tancades, totes amb els mateixos mistos a dins, i mistos solts.",
           "b1": "La balança", "e1": "Escriure i resoldre",
           "e1p": "Per a cada balança, escriu l'equació. Després resol-la traient o repartint el mateix als dos plats, i apunta cada pas com una equació nova.",
           "bal": "Balança", "eq": "Equació", "pas": "Passos", "x": "x =",
           "pasos": ["3x + 2 = 11 → 3x = 9 → x = 3", "2x + 5 = x + 9 → x + 5 = 9 → x = 4", "4x + 1 = 2x + 7 → 2x + 1 = 7 → 2x = 6 → x = 3"],
           "e2": "Què vol dir «passar»", "e2p": "A classe es diu «passa restant» o «passa dividint». Què es fa a la balança quan una cosa «passa restant»? I quan «passa dividint»?",
           "e2r": "«Passar restant» és treure el mateix dels dos plats: la balança continua en equilibri. «Passar dividint» és repartir cada plat en parts iguals i quedar-se'n una: si 3 capses pesen 9, una pesa 3.",
           "b2": "Les capses de mistos", "e3": "Quants mistos hi ha a cada capsa?",
           "e3p": "Totes les capses tenen els mateixos mistos. Escriu l'equació i resol-la.",
           "cas": ["A la taula de l'esquerra hi ha 2 capses i 3 mistos solts; a la de la dreta, 1 capsa i 8 mistos solts. Hi ha els mateixos mistos a les dues taules.",
                   "Esquerra: 3 capses i 1 misto. Dreta: 1 capsa i 9 mistos."],
           "cas_r": ["2c + 3 = c + 8 → c + 3 = 8 → c = 5 mistos.", "3c + 1 = c + 9 → 2c + 1 = 9 → 2c = 8 → c = 4 mistos."],
           "b3": "Per pensar", "e4": "Una balança impossible",
           "e4p": "Intenta resoldre 2x + 7 = x + 3 amb la balança. Què passa? Té solució l'equació?",
           "e4r": "En treure una x de cada costat queda x + 7 = 3: una capsa i 7 boles pesen menys que 3 boles, i això amb pesos no pot passar. L'equació sí que té solució, x = −4, però és un nombre negatiu: la balança no hi arriba i cal l'àlgebra.",
           "e5": "Inventa la teva", "e5p": "Inventa una balança amb x als dos plats que tingui la solució x = 6. Dibuixa-la, escriu l'equació i passa-la a un company.",
           "e5r": "Per exemple, 3x + 2 = x + 14: amb x = 6, 20 = 20. Qualsevol equació que es compleixi amb x = 6 serveix."},
    "en": {"t": "Equations with scales and matchboxes", "niv": "1st and 2nd ESO · one lesson · with the page on the board: " + URL["en"] + "ecuaciones/",
           "intro": "Every box marked x weighs the same; every ball weighs 1. The scales balance: both pans weigh the same. To do it with your hands, use some closed matchboxes, all with the same number of matches inside, and loose matches.",
           "b1": "The scales", "e1": "Write it and solve it",
           "e1p": "For each pair of scales, write the equation. Then solve it by removing or sharing out the same on both pans, and write each step as a new equation.",
           "bal": "Scales", "eq": "Equation", "pas": "Steps", "x": "x =",
           "pasos": ["3x + 2 = 11 → 3x = 9 → x = 3", "2x + 5 = x + 9 → x + 5 = 9 → x = 4", "4x + 1 = 2x + 7 → 2x + 1 = 7 → 2x = 6 → x = 3"],
           "e2": "What «moving it across» means", "e2p": "In class people say «move it across and subtract» or «move it across and divide». What do you do on the scales when something is «moved across and subtracted»? And «moved across and divided»?",
           "e2r": "«Moving across and subtracting» means taking the same off both pans: the scales still balance. «Moving across and dividing» means sharing each pan into equal parts and keeping one: if 3 boxes weigh 9, one weighs 3.",
           "b2": "The matchboxes", "e3": "How many matches are in each box?",
           "e3p": "Every box holds the same number of matches. Write the equation and solve it.",
           "cas": ["On the left-hand table there are 2 boxes and 3 loose matches; on the right-hand table, 1 box and 8 loose matches. Both tables have the same number of matches.",
                   "Left: 3 boxes and 1 match. Right: 1 box and 9 matches."],
           "cas_r": ["2c + 3 = c + 8 → c + 3 = 8 → c = 5 matches.", "3c + 1 = c + 9 → 2c + 1 = 9 → 2c = 8 → c = 4 matches."],
           "b3": "To think about", "e4": "Impossible scales",
           "e4p": "Try to solve 2x + 7 = x + 3 with the scales. What happens? Does the equation have a solution?",
           "e4r": "Taking one x off each side leaves x + 7 = 3: a box and 7 balls weigh less than 3 balls, which cannot happen with weights. The equation does have a solution, x = −4, but it is negative: the scales fall short and you need algebra.",
           "e5": "Make up your own", "e5p": "Make up a pair of scales with x on both pans whose solution is x = 6. Draw it, write the equation and give it to a classmate.",
           "e5r": "For example, 3x + 2 = x + 14: with x = 6, 20 = 20. Any equation that holds for x = 6 will do."},
}


def ecuaciones(lang, sol):
    B = _B(); t = TX_EQ[lang]; c = lambda v: B.cel(sol, v)
    bals = figs([(balanca(e, d), f'{t["bal"]} {"abc"[i]}') for i, (e, d, _) in enumerate(BAL)])
    tab = taula([t["bal"], t["eq"], t["pas"], t["x"]],
                [["abc"[i], c(f"{eq_txt(e)} = {eq_txt(d)}"), c(t["pasos"][i]), c(x)] for i, (e, d, x) in enumerate(BAL)])
    cas = "".join(f'<p><span class="let">{"ab"[i]})</span>{p}</p>' + B.resp(sol, t["cas_r"][i], 2) for i, p in enumerate(t["cas"]))
    cos = [
        f'<p class="intro">{t["intro"]}</p>',
        f'<h2>{t["b1"]}</h2>',
        B.ex(1, t["e1"], f'<p>{t["e1p"]}</p>{bals}{tab}'),
        B.ex(2, t["e2"], f'<p>{t["e2p"]}</p>' + B.resp(sol, t["e2r"], 3)),
        f'<h2>{t["b2"]}</h2>',
        B.ex(3, t["e3"], f'<p>{t["e3p"]}</p>{cas}'),
        f'<h2>{t["b3"]}</h2>',
        B.ex(4, t["e4"], f'<p>{t["e4p"]}</p>' + B.resp(sol, t["e4r"], 3)),
        B.ex(5, t["e5"], f'<p>{t["e5p"]}</p>' + B.resp(sol, t["e5r"], 4)),
    ]
    return t["t"], B.cap(lang, t["t"], t["niv"], sol) + "".join(cos)


# ─── Piràmide ───────────────────────────────────────────────────────────────
def omple(base):
    p = [list(base)]
    while len(p[0]) > 1:
        p.insert(0, [p[0][i] + p[0][i + 1] for i in range(len(p[0]) - 1)])
    return p


P1 = omple([4, 7, 2])
P2 = omple([5, 8, 9])
P4 = omple([1, 2, 3, 4])
assert P2[0][0] == 30 and P4[0][0] == 20

TX_PIR = {
    "es": {"t": "Pirámides de números", "niv": "1.º y 2.º de ESO · una sesión · con la página proyectada: " + URL["es"] + "piramide/",
           "intro": "Cada ladrillo es la suma de los dos que tiene justo debajo.",
           "b1": "Sumar y restar", "e1": "Hacia arriba", "e1p": "Completa la pirámide.", "e2": "Hacia abajo",
           "e2p": "Ahora faltan ladrillos de abajo. Complétala. ¿Qué operación usas para bajar?",
           "e2r": "La resta: 30 − 13 = 17, 13 − 5 = 8 y 17 − 8 = 9. Para subir se suma; para bajar se resta.",
           "b2": "Con una incógnita", "e3": "Cuando no basta con restar",
           "e3p": "En esta pirámide no se puede empezar restando. Llama x al ladrillo que falta en la base, escribe los ladrillos del medio en función de x y plantea una ecuación con el de arriba.",
           "e3r": "El medio queda 4 + x y x + 6; arriba, (4 + x) + (x + 6) = 2x + 10 = 30, así que 2x = 20 y x = 10. Los del medio son 14 y 16.",
           "b3": "Para pensar", "e4": "La pirámide de 4 pisos",
           "e4p": "La base es a, b, c, d. Escribe cada piso en función de estas letras. ¿Cuánto vale el ladrillo de arriba? Compruébalo con la base 1, 2, 3, 4.",
           "e4r": "Pisos: a + b, b + c, c + d; a + 2b + c, b + 2c + d; arriba, a + 3b + 3c + d. Con 1, 2, 3, 4: 1 + 6 + 9 + 4 = 20. Los coeficientes 1, 3, 3, 1 son una fila del triángulo de Pascal.",
           "e5": "La más alta", "e5p": "Pon los números 1, 2, 3 y 4 en la base, en el orden que quieras. ¿Qué orden da el ladrillo de arriba más grande? ¿Y el más pequeño?",
           "e5r": "Los del centro cuentan 3 veces: hay que ponerles el 3 y el 4 (por ejemplo 1, 4, 3, 2), y arriba sale 1 + 12 + 9 + 2 = 24. El más pequeño, con el 1 y el 2 en el centro (por ejemplo 3, 1, 2, 4): 3 + 3 + 6 + 4 = 16."},
    "ca": {"t": "Piràmides de nombres", "niv": "1r i 2n d'ESO · una sessió · amb la pàgina projectada: " + URL["ca"] + "piramide/",
           "intro": "Cada maó és la suma dels dos que té just a sota.",
           "b1": "Sumar i restar", "e1": "Cap amunt", "e1p": "Completa la piràmide.", "e2": "Cap avall",
           "e2p": "Ara falten maons de baix. Completa-la. Quina operació fas servir per baixar?",
           "e2r": "La resta: 30 − 13 = 17, 13 − 5 = 8 i 17 − 8 = 9. Per pujar se suma; per baixar es resta.",
           "b2": "Amb una incògnita", "e3": "Quan no n'hi ha prou de restar",
           "e3p": "En aquesta piràmide no es pot començar restant. Anomena x el maó que falta a la base, escriu els maons del mig en funció de x i planteja una equació amb el de dalt.",
           "e3r": "El mig queda 4 + x i x + 6; a dalt, (4 + x) + (x + 6) = 2x + 10 = 30, així que 2x = 20 i x = 10. Els del mig són 14 i 16.",
           "b3": "Per pensar", "e4": "La piràmide de 4 pisos",
           "e4p": "La base és a, b, c, d. Escriu cada pis en funció d'aquestes lletres. Quant val el maó de dalt? Comprova-ho amb la base 1, 2, 3, 4.",
           "e4r": "Pisos: a + b, b + c, c + d; a + 2b + c, b + 2c + d; a dalt, a + 3b + 3c + d. Amb 1, 2, 3, 4: 1 + 6 + 9 + 4 = 20. Els coeficients 1, 3, 3, 1 són una fila del triangle de Pascal.",
           "e5": "La més alta", "e5p": "Posa els nombres 1, 2, 3 i 4 a la base, en l'ordre que vulguis. Quin ordre dona el maó de dalt més gran? I el més petit?",
           "e5r": "Els del centre compten 3 vegades: cal posar-hi el 3 i el 4 (per exemple 1, 4, 3, 2), i a dalt surt 1 + 12 + 9 + 2 = 24. El més petit, amb l'1 i el 2 al centre (per exemple 3, 1, 2, 4): 3 + 3 + 6 + 4 = 16."},
    "en": {"t": "Number pyramids", "niv": "1st and 2nd ESO · one lesson · with the page on the board: " + URL["en"] + "piramide/",
           "intro": "Each brick is the sum of the two bricks directly below it.",
           "b1": "Adding and subtracting", "e1": "Going up", "e1p": "Complete the pyramid.", "e2": "Going down",
           "e2p": "Now some bottom bricks are missing. Complete it. Which operation do you use to go down?",
           "e2r": "Subtraction: 30 − 13 = 17, 13 − 5 = 8 and 17 − 8 = 9. To go up you add; to go down you subtract.",
           "b2": "With an unknown", "e3": "When subtracting is not enough",
           "e3p": "In this pyramid you cannot start by subtracting. Call the missing base brick x, write the middle bricks in terms of x and set up an equation with the top one.",
           "e3r": "The middle row is 4 + x and x + 6; at the top, (4 + x) + (x + 6) = 2x + 10 = 30, so 2x = 20 and x = 10. The middle bricks are 14 and 16.",
           "b3": "To think about", "e4": "The 4-storey pyramid",
           "e4p": "The base is a, b, c, d. Write each row in terms of these letters. What is the top brick? Check it with the base 1, 2, 3, 4.",
           "e4r": "Rows: a + b, b + c, c + d; a + 2b + c, b + 2c + d; at the top, a + 3b + 3c + d. With 1, 2, 3, 4: 1 + 6 + 9 + 4 = 20. The coefficients 1, 3, 3, 1 are a row of Pascal's triangle.",
           "e5": "The tallest one", "e5p": "Put the numbers 1, 2, 3 and 4 in the base, in any order. Which order gives the largest top brick? And the smallest?",
           "e5r": "The middle ones count 3 times, so they should be 3 and 4 (for example 1, 4, 3, 2), and the top is 1 + 12 + 9 + 2 = 24. The smallest has 1 and 2 in the middle (for example 3, 1, 2, 4): 3 + 3 + 6 + 4 = 16."},
}


def piramide_fitxa(lang, sol):
    B = _B(); t = TX_PIR[lang]
    f1 = piramide([[None], [None, None], [4, 7, 2]], sol, P1)
    f2 = piramide([[30], [13, None], [5, None, None]], sol, P2)
    f3 = piramide([[30], [None, None], [4, "x", 6]], sol, [[30], ["4 + x", "x + 6"], [4, "x", 6]])
    f4 = piramide([[None], [None, None], [None, None, None], ["a", "b", "c", "d"]], sol,
                  [["a+3b+3c+d"], ["a+2b+c", "b+2c+d"], ["a+b", "b+c", "c+d"], ["a", "b", "c", "d"]], w=84)
    cos = [
        f'<p class="intro">{t["intro"]}</p>',
        f'<h2>{t["b1"]}</h2>',
        B.ex(1, t["e1"], f'<p>{t["e1p"]}</p>{f1}'),
        B.ex(2, t["e2"], f'<p>{t["e2p"]}</p>{f2}' + B.resp(sol, t["e2r"], 1)),
        f'<h2>{t["b2"]}</h2>',
        B.ex(3, t["e3"], f'<p>{t["e3p"]}</p>{f3}' + B.resp(sol, t["e3r"], 3)),
        f'<h2>{t["b3"]}</h2>',
        B.ex(4, t["e4"], f'<p>{t["e4p"]}</p>' + figs([(f4, "")]) + B.resp(sol, t["e4r"], 2)),
        B.ex(5, t["e5"], f'<p>{t["e5p"]}</p>' + B.resp(sol, t["e5r"], 3)),
    ]
    return t["t"], B.cap(lang, t["t"], t["niv"], sol) + "".join(cos)


# ─── Königsberg ─────────────────────────────────────────────────────────────
TX_KON = {
    "es": {"t": "Sin levantar el lápiz", "niv": "1.º a 3.º de ESO · una sesión · con la página proyectada: " + URL["es"] + "konigsberg/",
           "intro": "Un grafo son puntos (vértices) unidos por líneas (aristas). El grado de un vértice es el número de líneas que salen de él. La pregunta es siempre la misma: ¿se puede dibujar pasando por cada línea exactamente una vez, sin levantar el lápiz?",
           "noms": ["Königsberg", "La casa", "El cuadrado con diagonales", "El pentágono con la estrella"],
           "b1": "Probar y contar", "e1": "Cuatro dibujos",
           "e1p": "Intenta dibujar cada grafo sin levantar el lápiz. Después cuenta el grado de cada vértice y completa la tabla.",
           "g": "Grafo", "gr": "Grados", "imp": "Vértices de grado impar", "es": "¿Se puede?",
           "si": "sí, de A a B", "si2": "sí, y vuelves al inicio", "no": "no",
           "e2": "La regla de Euler", "e2p": "Mirando la tabla, ¿cuándo se puede y cuándo no? ¿Desde dónde hay que salir? Explica por qué cada vez que pasas por un vértice usas dos líneas.",
           "e2r": "Si no hay vértices impares, se puede y se acaba donde se empieza. Si hay exactamente dos, se puede saliendo de uno y llegando al otro. Si hay más, no se puede. Cada vez que el lápiz pasa por un vértice entra por una línea y sale por otra: gasta líneas de dos en dos. Solo el inicio y el final pueden tener una línea suelta.",
           "b2": "Königsberg", "e3": "Arreglar la ciudad",
           "e3p": "En 1736 los vecinos de Königsberg (A y B son las orillas, C la isla y D el otro trozo de tierra) no conseguían cruzar los 7 puentes una sola vez. ¿Cuántos puentes nuevos hacen falta como mínimo para que se pueda? ¿Entre qué zonas? ¿Y para poder volver a casa?",
           "e3r": "Los cuatro vértices son impares (5, 3, 3, 3). Un puente entre dos de ellos (por ejemplo, entre A y B) deja solo dos impares: ya se puede, saliendo de una de las otras dos zonas. Para volver al punto de partida hacen falta dos puentes (A–B y C–D, por ejemplo): todos los grados quedan pares.",
           "b3": "Para pensar", "e4": "Apretones de manos",
           "e4p": "¿Por qué la suma de todos los grados de un grafo es siempre par? En una clase de 25, ¿puede ser que cada persona haya dado la mano exactamente a 3 compañeros?",
           "e4r": "Cada línea tiene dos extremos y suma 1 al grado de cada uno: la suma de grados es el doble del número de líneas. Con 25 personas de grado 3, la suma sería 75, impar: es imposible. Por eso el número de vértices impares siempre es par.",
           "e5": "Tu grafo", "e5p": "Dibuja un grafo con 6 vértices que se pueda recorrer sin levantar el lápiz y volviendo al punto de partida. Pásaselo a un compañero.",
           "e5r": "Sirve cualquiera con todos los grados pares, por ejemplo un hexágono con un triángulo dentro que una vértices alternos (grados 4, 2, 4, 2, 4, 2)."},
    "ca": {"t": "Sense aixecar el llapis", "niv": "1r a 3r d'ESO · una sessió · amb la pàgina projectada: " + URL["ca"] + "konigsberg/",
           "intro": "Un graf són punts (vèrtexs) units per línies (arestes). El grau d'un vèrtex és el nombre de línies que en surten. La pregunta és sempre la mateixa: es pot dibuixar passant per cada línia exactament una vegada, sense aixecar el llapis?",
           "noms": ["Königsberg", "La casa", "El quadrat amb diagonals", "El pentàgon amb l'estrella"],
           "b1": "Provar i comptar", "e1": "Quatre dibuixos",
           "e1p": "Intenta dibuixar cada graf sense aixecar el llapis. Després compta el grau de cada vèrtex i completa la taula.",
           "g": "Graf", "gr": "Graus", "imp": "Vèrtexs de grau senar", "es": "Es pot?",
           "si": "sí, d'A a B", "si2": "sí, i tornes a l'inici", "no": "no",
           "e2": "La regla d'Euler", "e2p": "Mirant la taula, quan es pot i quan no? D'on cal sortir? Explica per què cada vegada que passes per un vèrtex gastes dues línies.",
           "e2r": "Si no hi ha vèrtexs senars, es pot i s'acaba on s'ha començat. Si n'hi ha exactament dos, es pot sortint d'un i arribant a l'altre. Si n'hi ha més, no es pot. Cada vegada que el llapis passa per un vèrtex hi entra per una línia i en surt per una altra: gasta línies de dues en dues. Només l'inici i el final poden tenir una línia solta.",
           "b2": "Königsberg", "e3": "Arreglar la ciutat",
           "e3p": "El 1736 els veïns de Königsberg (A i B són les ribes, C l'illa i D l'altre tros de terra) no aconseguien creuar els 7 ponts una sola vegada. Quants ponts nous calen com a mínim perquè es pugui? Entre quines zones? I per poder tornar a casa?",
           "e3r": "Els quatre vèrtexs són senars (5, 3, 3, 3). Un pont entre dos d'ells (per exemple, entre A i B) deixa només dos senars: ja es pot, sortint d'una de les altres dues zones. Per tornar al punt de partida calen dos ponts (A–B i C–D, per exemple): tots els graus queden parells.",
           "b3": "Per pensar", "e4": "Encaixades de mans",
           "e4p": "Per què la suma de tots els graus d'un graf és sempre parella? En una classe de 25, pot ser que cada persona hagi donat la mà exactament a 3 companys?",
           "e4r": "Cada línia té dos extrems i suma 1 al grau de cadascun: la suma de graus és el doble del nombre de línies. Amb 25 persones de grau 3, la suma seria 75, senar: és impossible. Per això el nombre de vèrtexs senars sempre és parell.",
           "e5": "El teu graf", "e5p": "Dibuixa un graf amb 6 vèrtexs que es pugui recórrer sense aixecar el llapis i tornant al punt de partida. Passa'l a un company.",
           "e5r": "Serveix qualsevol amb tots els graus parells, per exemple un hexàgon amb un triangle a dins que uneixi vèrtexs alterns (graus 4, 2, 4, 2, 4, 2)."},
    "en": {"t": "Without lifting your pencil", "niv": "1st to 3rd ESO · one lesson · with the page on the board: " + URL["en"] + "konigsberg/",
           "intro": "A graph is a set of points (vertices) joined by lines (edges). The degree of a vertex is the number of lines that leave it. The question is always the same: can you draw it using every line exactly once, without lifting your pencil?",
           "noms": ["Königsberg", "The house", "The square with diagonals", "The pentagon with the star"],
           "b1": "Try and count", "e1": "Four drawings",
           "e1p": "Try to draw each graph without lifting your pencil. Then count the degree of each vertex and fill in the table.",
           "g": "Graph", "gr": "Degrees", "imp": "Odd-degree vertices", "es": "Can you?",
           "si": "yes, from A to B", "si2": "yes, and you end where you started", "no": "no",
           "e2": "Euler's rule", "e2p": "Looking at the table, when can you do it and when not? Where do you have to start? Explain why every time you pass through a vertex you use two lines.",
           "e2r": "With no odd vertices you can, and you finish where you started. With exactly two, you can by starting at one and finishing at the other. With more, you cannot. Each time the pencil passes through a vertex it comes in along one line and leaves along another: it uses lines up in pairs. Only the start and the end can have a single line left over.",
           "b2": "Königsberg", "e3": "Fixing the city",
           "e3p": "In 1736 the people of Königsberg (A and B are the riverbanks, C the island and D the other piece of land) could not manage to cross all 7 bridges exactly once. What is the smallest number of new bridges that makes it possible? Between which areas? And to be able to return home?",
           "e3r": "All four vertices are odd (5, 3, 3, 3). One bridge between two of them (between A and B, for example) leaves only two odd ones: now it works, starting from one of the other two areas. To return to the starting point you need two bridges (A–B and C–D, for example): every degree becomes even.",
           "b3": "To think about", "e4": "Handshakes",
           "e4p": "Why is the sum of all the degrees in a graph always even? In a class of 25, could each person have shaken hands with exactly 3 classmates?",
           "e4r": "Each line has two ends and adds 1 to the degree of each: the sum of the degrees is twice the number of lines. With 25 people of degree 3 the sum would be 75, which is odd: impossible. That is why the number of odd vertices is always even.",
           "e5": "Your graph", "e5p": "Draw a graph with 6 vertices that you can trace without lifting your pencil, ending where you started. Give it to a classmate.",
           "e5r": "Any graph whose degrees are all even works, for example a hexagon with a triangle inside joining alternate vertices (degrees 4, 2, 4, 2, 4, 2)."},
}


def konigsberg(lang, sol):
    B = _B(); t = TX_KON[lang]; c = lambda v: B.cel(sol, v)
    dib = figs([(graf(P, E), t["noms"][i]) for i, (P, E) in enumerate(GRAFS)])
    files = []
    for i, (P, E) in enumerate(GRAFS):
        g = graus(E)
        senars = sum(1 for v in g.values() if v % 2)
        txt = ", ".join(f"{k} {g[k]}" for k in P)
        pot = t["si2"] if senars == 0 else (t["si"] if senars == 2 else t["no"])
        files.append([t["noms"][i], c(txt), c(senars), c(pot)])
    assert [r[2] for r in files] and graus(KON_E) == {"A": 3, "C": 5, "B": 3, "D": 3}
    tab = taula([t["g"], t["gr"], t["imp"], t["es"]], files)
    cos = [
        f'<p class="intro">{t["intro"]}</p>',
        f'<h2>{t["b1"]}</h2>',
        B.ex(1, t["e1"], f'<p>{t["e1p"]}</p>{dib}{tab}'),
        B.ex(2, t["e2"], f'<p>{t["e2p"]}</p>' + B.resp(sol, t["e2r"], 4)),
        f'<h2>{t["b2"]}</h2>',
        B.ex(3, t["e3"], f'<p>{t["e3p"]}</p>' + B.resp(sol, t["e3r"], 4)),
        f'<h2>{t["b3"]}</h2>',
        B.ex(4, t["e4"], f'<p>{t["e4p"]}</p>' + B.resp(sol, t["e4r"], 3)),
        B.ex(5, t["e5"], f'<p>{t["e5p"]}</p>' + B.resp(sol, t["e5r"], 0)),
    ]
    return t["t"], B.cap(lang, t["t"], t["niv"], sol) + "".join(cos)


# ─── Nim ────────────────────────────────────────────────────────────────────
def bin3(n):
    return format(n, "03b")


TX_NIM = {
    "es": {"t": "Ganar al Nim", "niv": "1.º a 3.º de ESO · una sesión · con la página proyectada: " + URL["es"] + "nim/",
           "intro": "Material: por parejas, 21 fichas (garbanzos, clips o cuadraditos de papel). En los juegos de esta ficha gana quien se lleva la última ficha.",
           "b1": "El juego del 21", "e1": "Jugar y apuntar",
           "e1p": "Hay 21 fichas en un montón. Por turnos, cada jugador se lleva 1, 2 o 3. Jugad varias partidas. Después completa la tabla: una posición es ganadora (G) si quien tiene el turno puede ganar haga lo que haga el otro, y perdedora (P) si no. Empieza por abajo: con 0 fichas has perdido, porque el otro se ha llevado la última.",
           "fit": "Fichas que quedan", "pos": "G o P",
           "e2": "La estrategia", "e2p": "¿Qué posiciones son perdedoras? Con 21 fichas, ¿te conviene empezar? ¿Cuántas te llevas en la primera jugada?",
           "e2r": "Pierde quien se encuentra 0, 4, 8, 12, 16 o 20 fichas: los múltiplos de 4. Hay que dejarle al otro un múltiplo de 4. Con 21 conviene empezar y llevarse 1 (quedan 20); después, si el otro se lleva k, tú te llevas 4 − k.",
           "b2": "El Nim de verdad", "e3": "Dos montones iguales",
           "e3p": "Ahora hay varios montones y en cada turno te llevas las fichas que quieras, pero de un solo montón. Con dos montones de 4 y 4, ¿quieres empezar tú o que empiece el otro? ¿Cómo ganas siempre?",
           "e3r": "Que empiece el otro. Después, imítalo: quita del otro montón lo mismo que haya quitado él. Los montones vuelven a quedar iguales y la última ficha es tuya.",
           "e4": "La suma nim", "e4p": "Escribe cada montón en binario, uno debajo del otro. En cada columna, cuenta los 1: si es par, escribe 0; si es impar, 1. Eso es la suma nim. Si es 000, quien tiene el turno pierde con buen juego. Calcula la suma nim de los montones 1, 3, 5, 7 y la de 3, 4, 5. ¿Cuál es la única jugada ganadora con 3, 4, 5?",
           "mon": "Montón", "bin": "En binario", "snim": "Suma nim",
           "e4r": "1, 3, 5, 7 → 001, 011, 101, 111: suma nim 000, así que quien empieza pierde si el otro juega bien. 3, 4, 5 → 011, 100, 101: suma nim 010. Hay que dejarla en 000, y solo se puede quitando 2 del montón de 3: quedan 1, 4, 5 (001, 100, 101 → 000).",
           "b3": "Para pensar", "e5": "Quien se lleva la última pierde",
           "e5p": "Volved al juego del 21 (llevarse 1, 2 o 3), pero ahora quien se lleva la última ficha pierde. ¿Qué posiciones son perdedoras? ¿Conviene empezar?",
           "e5r": "Ahora pierde quien se encuentra 1, 5, 9, 13, 17 o 21 fichas (múltiplos de 4 más 1): hay que dejarle al otro una de esas. Con 21 no conviene empezar: el segundo jugador gana si responde siempre llevándose 4 − k."},
    "ca": {"t": "Guanyar al Nim", "niv": "1r a 3r d'ESO · una sessió · amb la pàgina projectada: " + URL["ca"] + "nim/",
           "intro": "Material: per parelles, 21 fitxes (cigrons, clips o quadradets de paper). En els jocs d'aquesta fitxa guanya qui s'emporta l'última fitxa.",
           "b1": "El joc del 21", "e1": "Jugar i apuntar",
           "e1p": "Hi ha 21 fitxes en un munt. Per torns, cada jugador se n'emporta 1, 2 o 3. Jugueu unes quantes partides. Després completa la taula: una posició és guanyadora (G) si qui té el torn pot guanyar faci el que faci l'altre, i perdedora (P) si no. Comença per baix: amb 0 fitxes has perdut, perquè l'altre s'ha endut l'última.",
           "fit": "Fitxes que queden", "pos": "G o P",
           "e2": "L'estratègia", "e2p": "Quines posicions són perdedores? Amb 21 fitxes, et convé començar? Quantes te n'emportes a la primera jugada?",
           "e2r": "Perd qui es troba 0, 4, 8, 12, 16 o 20 fitxes: els múltiples de 4. Cal deixar a l'altre un múltiple de 4. Amb 21 convé començar i emportar-se'n 1 (en queden 20); després, si l'altre se n'emporta k, tu te n'emportes 4 − k.",
           "b2": "El Nim de debò", "e3": "Dos munts iguals",
           "e3p": "Ara hi ha diversos munts i a cada torn t'emportes les fitxes que vulguis, però d'un sol munt. Amb dos munts de 4 i 4, vols començar tu o que comenci l'altre? Com guanyes sempre?",
           "e3r": "Que comenci l'altre. Després, imita'l: treu de l'altre munt el mateix que hagi tret ell. Els munts tornen a quedar iguals i l'última fitxa és teva.",
           "e4": "La suma nim", "e4p": "Escriu cada munt en binari, l'un sota l'altre. A cada columna, compta els 1: si és parell, escriu 0; si és senar, 1. Això és la suma nim. Si és 000, qui té el torn perd amb bon joc. Calcula la suma nim dels munts 1, 3, 5, 7 i la de 3, 4, 5. Quina és l'única jugada guanyadora amb 3, 4, 5?",
           "mon": "Munt", "bin": "En binari", "snim": "Suma nim",
           "e4r": "1, 3, 5, 7 → 001, 011, 101, 111: suma nim 000, així que qui comença perd si l'altre juga bé. 3, 4, 5 → 011, 100, 101: suma nim 010. Cal deixar-la en 000, i només es pot traient 2 del munt de 3: queden 1, 4, 5 (001, 100, 101 → 000).",
           "b3": "Per pensar", "e5": "Qui s'emporta l'última perd",
           "e5p": "Torneu al joc del 21 (emportar-se'n 1, 2 o 3), però ara qui s'emporta l'última fitxa perd. Quines posicions són perdedores? Convé començar?",
           "e5r": "Ara perd qui es troba 1, 5, 9, 13, 17 o 21 fitxes (múltiples de 4 més 1): cal deixar a l'altre una d'aquestes. Amb 21 no convé començar: el segon jugador guanya si respon sempre emportant-se'n 4 − k."},
    "en": {"t": "Winning at Nim", "niv": "1st to 3rd ESO · one lesson · with the page on the board: " + URL["en"] + "nim/",
           "intro": "Materials: in pairs, 21 counters (chickpeas, paper clips or small squares of paper). In the games on this sheet, whoever takes the last counter wins.",
           "b1": "The game of 21", "e1": "Play and record",
           "e1p": "There are 21 counters in one pile. Taking turns, each player takes 1, 2 or 3. Play a few games. Then fill in the table: a position is a win (W) if the player whose turn it is can win whatever the other does, and a loss (L) if not. Start at the bottom: with 0 counters you have lost, because the other player took the last one.",
           "fit": "Counters left", "pos": "W or L",
           "e2": "The strategy", "e2p": "Which positions are losses? With 21 counters, should you go first? How many do you take on your first move?",
           "e2r": "You lose if you face 0, 4, 8, 12, 16 or 20 counters: the multiples of 4. You must leave your opponent a multiple of 4. With 21 you should go first and take 1 (leaving 20); after that, if the other takes k, you take 4 − k.",
           "b2": "Real Nim", "e3": "Two equal piles",
           "e3p": "Now there are several piles and on each turn you take as many counters as you like, but from one pile only. With two piles of 4 and 4, do you want to go first or let the other start? How do you always win?",
           "e3r": "Let the other start. Then copy them: take from the other pile the same number they took. The piles are equal again and the last counter is yours.",
           "e4": "The nim-sum", "e4p": "Write each pile in binary, one below the other. In each column count the 1s: if even, write 0; if odd, 1. That is the nim-sum. If it is 000, the player to move loses against good play. Work out the nim-sum of the piles 1, 3, 5, 7 and of 3, 4, 5. What is the only winning move with 3, 4, 5?",
           "mon": "Pile", "bin": "In binary", "snim": "Nim-sum",
           "e4r": "1, 3, 5, 7 → 001, 011, 101, 111: nim-sum 000, so the first player loses if the other plays well. 3, 4, 5 → 011, 100, 101: nim-sum 010. It has to become 000, and the only way is to take 2 from the pile of 3: leaving 1, 4, 5 (001, 100, 101 → 000).",
           "b3": "To think about", "e5": "Whoever takes the last one loses",
           "e5p": "Go back to the game of 21 (take 1, 2 or 3), but now whoever takes the last counter loses. Which positions are losses? Should you go first?",
           "e5r": "Now you lose if you face 1, 5, 9, 13, 17 or 21 counters (multiples of 4 plus 1): you must leave the other player one of those. With 21 you should not go first: the second player wins by always answering with 4 − k."},
}


def nim(lang, sol):
    B = _B(); t = TX_NIM[lang]; c = lambda v: B.cel(sol, v)
    G, P = ("W", "L") if lang == "en" else ("G", "P")
    taula21 = taula([t["fit"]] + [str(n) for n in range(13)], [[t["pos"]] + [c(P if n % 4 == 0 else G) for n in range(13)]])
    bins = taula([t["mon"], "1", "3", "5", "7", "", "3", "4", "5"],
                 [[t["bin"]] + [c(bin3(n)) for n in (1, 3, 5, 7)] + [""] + [c(bin3(n)) for n in (3, 4, 5)],
                  [t["snim"], "", "", "", c("000"), "", "", "", c("010")]])
    assert 1 ^ 3 ^ 5 ^ 7 == 0 and 3 ^ 4 ^ 5 == 2 and 1 ^ 4 ^ 5 == 0
    cos = [
        f'<p class="intro">{t["intro"]}</p>',
        f'<h2>{t["b1"]}</h2>',
        B.ex(1, t["e1"], f'<p>{t["e1p"]}</p>{taula21}'),
        B.ex(2, t["e2"], f'<p>{t["e2p"]}</p>' + B.resp(sol, t["e2r"], 3)),
        f'<h2>{t["b2"]}</h2>',
        B.ex(3, t["e3"], f'<p>{t["e3p"]}</p>' + B.resp(sol, t["e3r"], 2)),
        B.ex(4, t["e4"], f'<p>{t["e4p"]}</p>{bins}' + B.resp(sol, t["e4r"], 3)),
        f'<h2>{t["b3"]}</h2>',
        B.ex(5, t["e5"], f'<p>{t["e5p"]}</p>' + B.resp(sol, t["e5r"], 3)),
    ]
    return t["t"], B.cap(lang, t["t"], t["niv"], sol) + "".join(cos)


# ─── Hanoi ──────────────────────────────────────────────────────────────────
TX_HAN = {
    "es": {"t": "Las torres de Hanói", "niv": "1.º a 4.º de ESO · una sesión · con la página proyectada: " + URL["es"] + "hanoi/",
           "intro": "Material: por parejas, cinco monedas de tamaños distintos y una hoja con tres círculos (A, B, C). La torre empieza en A, con la moneda más grande abajo, y hay que pasarla a C. Se mueve una moneda cada vez, la de arriba, y nunca puede quedar sobre una más pequeña.",
           "b1": "Contar movimientos", "e1": "Con pocas monedas",
           "e1p": "Resuelve la torre con 1, 2, 3, 4 y 5 monedas con el menor número de movimientos que puedas. Apúntalo en la tabla.",
           "n": "Monedas (n)", "m": "Movimientos mínimos",
           "e2": "La receta", "e2p": "Con 4 monedas: ¿qué tiene que haber pasado justo antes de mover la más grande? Explica por qué M(4) = 2 · M(3) + 1 y escribe la regla para pasar de n − 1 a n monedas.",
           "e2r": "Antes de mover la grande, las otras 3 tienen que estar en B, ordenadas (M(3) = 7 movimientos). Después se mueve la grande a C (1) y se vuelven a poner las 3 encima (7 más): 7 + 1 + 7 = 15. En general, M(n) = 2 · M(n − 1) + 1.",
           "b2": "La fórmula", "e3": "Potencias de 2",
           "e3p": "Suma 1 a cada número de la tabla. ¿Qué observas? Escribe una fórmula para M(n).",
           "e3r": "Salen 2, 4, 8, 16, 32: potencias de 2. Por tanto M(n) = 2ⁿ − 1. Encaja con la receta: 2 · (2ⁿ⁻¹ − 1) + 1 = 2ⁿ − 1.",
           "e4": "La leyenda de los 64 discos",
           "e4p": "Según una leyenda, unos monjes mueven una torre de 64 discos de oro, uno por segundo, y cuando acaben se acabará el mundo. ¿Cuántos movimientos son? ¿Cuántos años tardarán? (Un año tiene unos 31,6 millones de segundos.)",
           "e4r": "2⁶⁴ − 1 ≈ 1,8 · 10¹⁹ movimientos. Entre 3,16 · 10⁷ s por año da unos 5,8 · 10¹¹ años: unos 585 000 millones de años, más de 40 veces la edad del universo.",
           "b3": "Para pensar", "e5": "El primer movimiento",
           "e5p": "Con 4 monedas, ¿cuántas veces se mueve la más pequeña? ¿Y la más grande? ¿Adónde tiene que ir la pequeña en el primer movimiento si hay 5 monedas? ¿Y si hay 6?",
           "e5r": "Con 4: la pequeña se mueve 8 veces y la grande 1 (8 + 4 + 2 + 1 = 15). La pequeña empieza yendo a C si el número de monedas es impar (5) y a B si es par (6); si se equivoca, acaba en B en lugar de C o gasta movimientos de más."},
    "ca": {"t": "Les torres de Hanoi", "niv": "1r a 4t d'ESO · una sessió · amb la pàgina projectada: " + URL["ca"] + "hanoi/",
           "intro": "Material: per parelles, cinc monedes de mides diferents i un full amb tres cercles (A, B, C). La torre comença a A, amb la moneda més gran a sota, i cal passar-la a C. Es mou una moneda cada vegada, la de dalt, i mai no pot quedar sobre una de més petita.",
           "b1": "Comptar moviments", "e1": "Amb poques monedes",
           "e1p": "Resol la torre amb 1, 2, 3, 4 i 5 monedes amb el mínim de moviments que puguis. Apunta-ho a la taula.",
           "n": "Monedes (n)", "m": "Moviments mínims",
           "e2": "La recepta", "e2p": "Amb 4 monedes: què ha d'haver passat just abans de moure la més gran? Explica per què M(4) = 2 · M(3) + 1 i escriu la regla per passar de n − 1 a n monedes.",
           "e2r": "Abans de moure la gran, les altres 3 han de ser a B, ordenades (M(3) = 7 moviments). Després es mou la gran a C (1) i es tornen a posar les 3 a sobre (7 més): 7 + 1 + 7 = 15. En general, M(n) = 2 · M(n − 1) + 1.",
           "b2": "La fórmula", "e3": "Potències de 2",
           "e3p": "Suma 1 a cada nombre de la taula. Què hi observes? Escriu una fórmula per a M(n).",
           "e3r": "Surten 2, 4, 8, 16, 32: potències de 2. Per tant M(n) = 2ⁿ − 1. Encaixa amb la recepta: 2 · (2ⁿ⁻¹ − 1) + 1 = 2ⁿ − 1.",
           "e4": "La llegenda dels 64 discos",
           "e4p": "Segons una llegenda, uns monjos mouen una torre de 64 discos d'or, un per segon, i quan acabin s'acabarà el món. Quants moviments són? Quants anys trigaran? (Un any té uns 31,6 milions de segons.)",
           "e4r": "2⁶⁴ − 1 ≈ 1,8 · 10¹⁹ moviments. Entre 3,16 · 10⁷ s per any dona uns 5,8 · 10¹¹ anys: uns 585 000 milions d'anys, més de 40 vegades l'edat de l'univers.",
           "b3": "Per pensar", "e5": "El primer moviment",
           "e5p": "Amb 4 monedes, quantes vegades es mou la més petita? I la més gran? On ha d'anar la petita al primer moviment si hi ha 5 monedes? I si n'hi ha 6?",
           "e5r": "Amb 4: la petita es mou 8 vegades i la gran 1 (8 + 4 + 2 + 1 = 15). La petita comença anant a C si el nombre de monedes és senar (5) i a B si és parell (6); si s'equivoca, acaba a B en lloc de C o gasta moviments de més."},
    "en": {"t": "The towers of Hanoi", "niv": "1st to 4th ESO · one lesson · with the page on the board: " + URL["en"] + "hanoi/",
           "intro": "Materials: in pairs, five coins of different sizes and a sheet with three circles (A, B, C). The tower starts on A, with the largest coin at the bottom, and has to be moved to C. You move one coin at a time, the top one, and a coin can never sit on a smaller one.",
           "b1": "Counting moves", "e1": "With a few coins",
           "e1p": "Solve the tower with 1, 2, 3, 4 and 5 coins in as few moves as you can. Write it in the table.",
           "n": "Coins (n)", "m": "Fewest moves",
           "e2": "The recipe", "e2p": "With 4 coins: what must have happened just before you move the largest one? Explain why M(4) = 2 · M(3) + 1 and write the rule for going from n − 1 to n coins.",
           "e2r": "Before moving the largest, the other 3 must be on B, in order (M(3) = 7 moves). Then the largest goes to C (1) and the 3 go back on top (7 more): 7 + 1 + 7 = 15. In general, M(n) = 2 · M(n − 1) + 1.",
           "b2": "The formula", "e3": "Powers of 2",
           "e3p": "Add 1 to each number in the table. What do you notice? Write a formula for M(n).",
           "e3r": "You get 2, 4, 8, 16, 32: powers of 2. So M(n) = 2ⁿ − 1. It fits the recipe: 2 · (2ⁿ⁻¹ − 1) + 1 = 2ⁿ − 1.",
           "e4": "The legend of the 64 discs",
           "e4p": "According to a legend, some monks are moving a tower of 64 golden discs, one per second, and when they finish the world will end. How many moves is that? How many years will it take? (A year has about 31.6 million seconds.)",
           "e4r": "2⁶⁴ − 1 ≈ 1.8 · 10¹⁹ moves. Divided by 3.16 · 10⁷ s per year that is about 5.8 · 10¹¹ years: some 585 billion years, more than 40 times the age of the universe.",
           "b3": "To think about", "e5": "The first move",
           "e5p": "With 4 coins, how many times does the smallest one move? And the largest? Where must the small one go on the first move if there are 5 coins? And with 6?",
           "e5r": "With 4: the small one moves 8 times and the large one once (8 + 4 + 2 + 1 = 15). The small one starts by going to C if the number of coins is odd (5) and to B if it is even (6); otherwise the tower ends up on B instead of C, or extra moves are wasted."},
}


def hanoi(lang, sol):
    B = _B(); t = TX_HAN[lang]; c = lambda v: B.cel(sol, v)
    tab = taula([t["n"]] + [str(n) for n in range(1, 6)], [[t["m"]] + [c(2 ** n - 1) for n in range(1, 6)]])
    assert abs((2 ** 64 - 1) / 3.156e7 - 5.845e11) < 1e10
    cos = [
        f'<p class="intro">{t["intro"]}</p>',
        f'<h2>{t["b1"]}</h2>',
        B.ex(1, t["e1"], f'<p>{t["e1p"]}</p>{tab}'),
        B.ex(2, t["e2"], f'<p>{t["e2p"]}</p>' + B.resp(sol, t["e2r"], 3)),
        f'<h2>{t["b2"]}</h2>',
        B.ex(3, t["e3"], f'<p>{t["e3p"]}</p>' + B.resp(sol, t["e3r"], 2)),
        B.ex(4, t["e4"], f'<p>{t["e4p"]}</p>' + B.resp(sol, t["e4r"], 3)),
        f'<h2>{t["b3"]}</h2>',
        B.ex(5, t["e5"], f'<p>{t["e5p"]}</p>' + B.resp(sol, t["e5r"], 3)),
    ]
    return t["t"], B.cap(lang, t["t"], t["niv"], sol) + "".join(cos)


PRACTIQUES = {"ecuaciones": ecuaciones, "piramide": piramide_fitxa, "konigsberg": konigsberg, "nim": nim, "hanoi": hanoi}

CLASSE = {
    "ecuaciones": {
        "es": "Una sesión de 1.º o 2.º de ESO: escribir y resolver ecuaciones dibujadas en balanzas y con cajas de cerillas, entender qué es «pasar restando», ver dónde se queda corta la balanza e inventar una propia.",
        "ca": "Una sessió de 1r o 2n d'ESO: escriure i resoldre equacions dibuixades en balances i amb capses de mistos, entendre què és «passar restant», veure on no hi arriba la balança i inventar-ne una de pròpia.",
        "en": "One lesson for 1st or 2nd ESO: write and solve equations drawn as scales and with matchboxes, understand what «moving it across» means, see where the scales fall short and make up your own.",
    },
    "piramide": {
        "es": "Una sesión de 1.º o 2.º de ESO: completar pirámides sumando y restando, plantear una ecuación cuando no basta con restar, descubrir el triángulo de Pascal en la de 4 pisos y buscar la base que da el ladrillo más alto.",
        "ca": "Una sessió de 1r o 2n d'ESO: completar piràmides sumant i restant, plantejar una equació quan no n'hi ha prou de restar, descobrir el triangle de Pascal a la de 4 pisos i buscar la base que dona el maó més alt.",
        "en": "One lesson for 1st or 2nd ESO: complete pyramids by adding and subtracting, set up an equation when subtracting is not enough, find Pascal's triangle in the 4-storey one and look for the base that gives the tallest top brick.",
    },
    "konigsberg": {
        "es": "Una sesión de 1.º a 3.º de ESO: dibujar cuatro grafos sin levantar el lápiz, contar grados, descubrir la regla de Euler, arreglar Königsberg con puentes nuevos y razonar con apretones de manos.",
        "ca": "Una sessió de 1r a 3r d'ESO: dibuixar quatre grafs sense aixecar el llapis, comptar graus, descobrir la regla d'Euler, arreglar Königsberg amb ponts nous i raonar amb encaixades de mans.",
        "en": "One lesson for 1st to 3rd ESO: draw four graphs without lifting the pencil, count degrees, discover Euler's rule, fix Königsberg with new bridges and reason with handshakes.",
    },
    "nim": {
        "es": "Una sesión de 1.º a 3.º de ESO con 21 fichas por pareja: jugar al 21, encontrar las posiciones perdedoras razonando hacia atrás, ganar con montones iguales y usar la suma nim en binario.",
        "ca": "Una sessió de 1r a 3r d'ESO amb 21 fitxes per parella: jugar al 21, trobar les posicions perdedores raonant cap enrere, guanyar amb munts iguals i fer servir la suma nim en binari.",
        "en": "One lesson for 1st to 3rd ESO with 21 counters per pair: play the game of 21, find the losing positions by working backwards, win with equal piles and use the nim-sum in binary.",
    },
    "hanoi": {
        "es": "Una sesión de 1.º a 4.º de ESO con monedas: resolver la torre con pocas piezas, descubrir la receta recursiva y la fórmula 2ⁿ − 1, calcular la leyenda de los 64 discos y averiguar el primer movimiento.",
        "ca": "Una sessió de 1r a 4t d'ESO amb monedes: resoldre la torre amb poques peces, descobrir la recepta recursiva i la fórmula 2ⁿ − 1, calcular la llegenda dels 64 discos i esbrinar el primer moviment.",
        "en": "One lesson for 1st to 4th ESO with coins: solve the tower with a few pieces, discover the recursive recipe and the formula 2ⁿ − 1, work out the legend of the 64 discs and find the first move.",
    },
}
