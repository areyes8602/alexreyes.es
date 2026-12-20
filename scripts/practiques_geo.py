"""Pràctiques d'aula de geometria (build_practiques.py): Pitàgores, sòlids platònics,
fórmula d'Euler, Reuleaux, Möbius, pompes de sabó i el voladís. Cada funció torna (títol,
cos HTML) per a un idioma i per a la versió de l'alumne o la de solucions. Les dades de
les taules es calculen aquí mateix."""
from fractions import Fraction
from math import sqrt

URL = {"es": "alexreyes.es/docencia/juegos/", "ca": "alexreyes.es/ca/docencia/juegos/", "en": "alexreyes.es/en/docencia/juegos/"}


def _B():
    import build_practiques as B
    return B


def taula(capcal, files):
    th = "".join(f"<th>{c}</th>" for c in capcal)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in f) + "</tr>" for f in files)
    return f"<table><tr>{th}</tr>{tr}</table>"


def dec(x, lang, d=2):
    s = f"{x:.{d}f}"
    return s if lang == "en" else s.replace(".", ",")


def munta(lang, t, sol, blocs):
    B = _B()
    cos, n = [f'<p class="intro">{t["intro"]}</p>'], 0
    for bt, exs in blocs:
        cos.append(f"<h2>{t[bt]}</h2>")
        for k, extra, ll in exs:
            n += 1
            r = "" if ll is None else B.resp(sol, t[k + "r"], ll)
            cos.append(B.ex(n, t[k], f'<p>{t[k + "p"]}</p>{extra}{r}'))
    return t["t"], B.cap(lang, t["t"], t["niv"], sol) + "".join(cos)


# ─── Pitàgores ──────────────────────────────────────────────────────────────
CATETS = [(3, 4), (6, 8), (5, 12), (1, 1), (2, 3)]
COSTATS = [(7, 24, 25), (5, 6, 8), (6, 7, 9)]

TX_PIT = {
    "es": {"t": "El teorema de Pitágoras", "niv": "2.º y 3.º de ESO · una sesión · con la página proyectada: " + URL["es"] + "pitagoras/",
           "intro": "Material: papel cuadriculado, regla, tijeras y calculadora. En un triángulo rectángulo, a y b son los catetos y c la hipotenusa (el lado opuesto al ángulo recto).",
           "b1": "Comprobar", "e1": "Medir y calcular",
           "e1p": "Dibuja en papel cuadriculado cada triángulo rectángulo con los catetos de la tabla, mide la hipotenusa con la regla (en cuadraditos) y compárala con √(a² + b²).",
           "a": "a", "b": "b", "s": "a² + b²", "c": "c = √(a² + b²)", "m": "c medida",
           "e2": "¿Es rectángulo?", "e2p": "Estos triángulos tienen los lados de la tabla. ¿Cuál es rectángulo? En los que no lo son, ¿el ángulo mayor es agudo u obtuso? Compara c² con a² + b².",
           "e2r": "7, 24, 25: 49 + 576 = 625 = 25², rectángulo. 5, 6, 8: 25 + 36 = 61 < 64, obtuso. 6, 7, 9: 36 + 49 = 85 > 81, acutángulo. Si c² es mayor que a² + b², el ángulo es obtuso; si es menor, agudo.",
           "b2": "Demostrar", "e3": "El puzle",
           "e3p": "Recorta cuatro triángulos iguales de catetos a = 3 y b = 4 y un cuadrado de lado a + b = 7. Colócalos dentro del cuadrado de dos maneras: dejando un hueco inclinado en el centro y dejando dos huecos cuadrados. ¿Qué área tienen los huecos en cada caso? ¿Por qué demuestra el teorema?",
           "e3r": "En la primera manera queda un cuadrado de lado c, de área c² = 25; en la segunda, dos cuadrados de áreas a² = 9 y b² = 16. Al cuadrado grande se le ha quitado lo mismo (los cuatro triángulos), así que los huecos tienen la misma área: c² = a² + b². Y el argumento vale para cualquier a y b.",
           "e4": "La demostración de Garfield",
           "e4p": "Pon dos copias del triángulo una al lado de la otra, de manera que formen un trapecio de bases a y b y altura a + b, con un tercer triángulo en medio de catetos c y c. Calcula el área del trapecio de dos maneras y deduce el teorema. (La publicó en 1876 James Garfield, que más tarde fue presidente de Estados Unidos.)",
           "e4r": "Con la fórmula: (a + b)/2 · (a + b) = (a + b)²/2. Con los tres triángulos: ab/2 + ab/2 + c²/2. Igualando y multiplicando por 2: a² + 2ab + b² = 2ab + c², es decir, a² + b² = c².",
           "b3": "En la vida real", "e5": "La escalera y la cuerda",
           "e5p": "a) Una escalera de 5 m se apoya en una pared con el pie a 1,4 m de la pared. ¿A qué altura llega? b) Los agrimensores egipcios marcaban ángulos rectos con una cuerda de 12 nudos igual de separados. ¿Cómo la colocaban? ¿Funcionaría con 30 nudos?",
           "e5r": "a) √(5² − 1,4²) = √(25 − 1,96) = √23,04 = 4,8 m. b) Formando un triángulo de lados 3, 4 y 5 tramos: 9 + 16 = 25, así que el ángulo entre los lados 3 y 4 es recto. Con 30 nudos, por ejemplo 5, 12 y 13 (25 + 144 = 169)."},
    "ca": {"t": "El teorema de Pitàgores", "niv": "2n i 3r d'ESO · una sessió · amb la pàgina projectada: " + URL["ca"] + "pitagoras/",
           "intro": "Material: paper quadriculat, regle, tisores i calculadora. En un triangle rectangle, a i b són els catets i c la hipotenusa (el costat oposat a l'angle recte).",
           "b1": "Comprovar", "e1": "Mesurar i calcular",
           "e1p": "Dibuixa en paper quadriculat cada triangle rectangle amb els catets de la taula, mesura la hipotenusa amb el regle (en quadradets) i compara-la amb √(a² + b²).",
           "a": "a", "b": "b", "s": "a² + b²", "c": "c = √(a² + b²)", "m": "c mesurada",
           "e2": "És rectangle?", "e2p": "Aquests triangles tenen els costats de la taula. Quin és rectangle? En els que no ho són, l'angle més gran és agut o obtús? Compara c² amb a² + b².",
           "e2r": "7, 24, 25: 49 + 576 = 625 = 25², rectangle. 5, 6, 8: 25 + 36 = 61 < 64, obtús. 6, 7, 9: 36 + 49 = 85 > 81, acutangle. Si c² és més gran que a² + b², l'angle és obtús; si és més petit, agut.",
           "b2": "Demostrar", "e3": "El trencaclosques",
           "e3p": "Retalla quatre triangles iguals de catets a = 3 i b = 4 i un quadrat de costat a + b = 7. Col·loca'ls dins el quadrat de dues maneres: deixant un forat inclinat al centre i deixant dos forats quadrats. Quina àrea tenen els forats en cada cas? Per què demostra el teorema?",
           "e3r": "De la primera manera queda un quadrat de costat c, d'àrea c² = 25; de la segona, dos quadrats d'àrees a² = 9 i b² = 16. Al quadrat gran se li ha tret el mateix (els quatre triangles), així que els forats tenen la mateixa àrea: c² = a² + b². I l'argument val per a qualsevol a i b.",
           "e4": "La demostració de Garfield",
           "e4p": "Posa dues còpies del triangle l'una al costat de l'altra, de manera que formin un trapezi de bases a i b i altura a + b, amb un tercer triangle al mig de catets c i c. Calcula l'àrea del trapezi de dues maneres i dedueix el teorema. (La va publicar el 1876 James Garfield, que més tard va ser president dels Estats Units.)",
           "e4r": "Amb la fórmula: (a + b)/2 · (a + b) = (a + b)²/2. Amb els tres triangles: ab/2 + ab/2 + c²/2. Igualant i multiplicant per 2: a² + 2ab + b² = 2ab + c², és a dir, a² + b² = c².",
           "b3": "A la vida real", "e5": "L'escala i la corda",
           "e5p": "a) Una escala de 5 m es recolza en una paret amb el peu a 1,4 m de la paret. A quina altura arriba? b) Els agrimensors egipcis marcaven angles rectes amb una corda de 12 nusos igual de separats. Com la col·locaven? Funcionaria amb 30 nusos?",
           "e5r": "a) √(5² − 1,4²) = √(25 − 1,96) = √23,04 = 4,8 m. b) Formant un triangle de costats 3, 4 i 5 trams: 9 + 16 = 25, així que l'angle entre els costats 3 i 4 és recte. Amb 30 nusos, per exemple 5, 12 i 13 (25 + 144 = 169)."},
    "en": {"t": "Pythagoras' theorem", "niv": "2nd and 3rd ESO · one lesson · with the page on the board: " + URL["en"] + "pitagoras/",
           "intro": "Materials: squared paper, a ruler, scissors and a calculator. In a right-angled triangle, a and b are the legs and c is the hypotenuse (the side opposite the right angle).",
           "b1": "Checking", "e1": "Measure and calculate",
           "e1p": "On squared paper, draw each right-angled triangle with the legs in the table, measure the hypotenuse with a ruler (in squares) and compare it with √(a² + b²).",
           "a": "a", "b": "b", "s": "a² + b²", "c": "c = √(a² + b²)", "m": "c measured",
           "e2": "Is it right-angled?", "e2p": "These triangles have the sides in the table. Which one is right-angled? For the others, is the largest angle acute or obtuse? Compare c² with a² + b².",
           "e2r": "7, 24, 25: 49 + 576 = 625 = 25², right-angled. 5, 6, 8: 25 + 36 = 61 < 64, obtuse. 6, 7, 9: 36 + 49 = 85 > 81, acute. If c² is larger than a² + b² the angle is obtuse; if smaller, acute.",
           "b2": "Proving it", "e3": "The puzzle",
           "e3p": "Cut out four equal triangles with legs a = 3 and b = 4 and a square of side a + b = 7. Place them inside the square in two ways: leaving a tilted hole in the middle, and leaving two square holes. What is the area of the holes in each case? Why does this prove the theorem?",
           "e3r": "The first way leaves a square of side c, area c² = 25; the second, two squares of areas a² = 9 and b² = 16. The same thing (the four triangles) was taken from the big square, so the holes have the same area: c² = a² + b². And the argument works for any a and b.",
           "e4": "Garfield's proof",
           "e4p": "Put two copies of the triangle side by side so that they form a trapezium with bases a and b and height a + b, with a third triangle in the middle whose legs are c and c. Work out the area of the trapezium in two ways and deduce the theorem. (It was published in 1876 by James Garfield, who later became President of the United States.)",
           "e4r": "With the formula: (a + b)/2 · (a + b) = (a + b)²/2. With the three triangles: ab/2 + ab/2 + c²/2. Setting them equal and multiplying by 2: a² + 2ab + b² = 2ab + c², that is, a² + b² = c².",
           "b3": "In real life", "e5": "The ladder and the rope",
           "e5p": "a) A 5 m ladder leans against a wall with its foot 1.4 m from the wall. How high does it reach? b) Egyptian surveyors marked right angles with a rope with 12 equally spaced knots. How did they lay it out? Would it work with 30 knots?",
           "e5r": "a) √(5² − 1.4²) = √(25 − 1.96) = √23.04 = 4.8 m. b) As a triangle with sides of 3, 4 and 5 sections: 9 + 16 = 25, so the angle between sides 3 and 4 is a right angle. With 30 knots, for example 5, 12 and 13 (25 + 144 = 169)."},
}


def pitagoras(lang, sol):
    B = _B(); t = TX_PIT[lang]; c = lambda v: B.cel(sol, v)

    def hip(a, b):
        h = sqrt(a * a + b * b)
        return str(int(h)) if h == int(h) else "≈ " + dec(h, lang)
    t1 = taula([t["a"], t["b"], t["s"], t["c"], t["m"]], [[a, b, c(a * a + b * b), c(hip(a, b)), ""] for a, b in CATETS])
    t2 = taula(["", "a", "b", "c", "a² + b²", "c²"], [[f"<b>{'ABC'[i]}</b>", x, y, z, c(x * x + y * y), c(z * z)] for i, (x, y, z) in enumerate(COSTATS)])
    return munta(lang, t, sol, [("b1", [("e1", t1, None), ("e2", t2, 3)]), ("b2", [("e3", "", 4), ("e4", "", 4)]), ("b3", [("e5", "", 4)])])


# ─── Sòlids platònics ───────────────────────────────────────────────────────
SOLIDS = [(4, 6, 4, 3), (8, 12, 6, 4), (6, 12, 8, 3), (20, 30, 12, 5), (12, 30, 20, 3)]  # V, A, C, costats de cada cara
NOMS_S = {"es": ["Tetraedro", "Cubo", "Octaedro", "Dodecaedro", "Icosaedro"], "ca": ["Tetraedre", "Cub", "Octàedre", "Dodecàedre", "Icosàedre"],
          "en": ["Tetrahedron", "Cube", "Octahedron", "Dodecahedron", "Icosahedron"]}
POLS = [(3, 60), (4, 90), (5, 108), (6, 120)]

TX_SOL = {
    "es": {"t": "Los sólidos platónicos", "niv": "1.º a 3.º de ESO · una o dos sesiones · con la página proyectada: " + URL["es"] + "solidos-platonicos/",
           "intro": "Material: cartulina, tijeras y cinta adhesiva (o palillos y plastilina). Un poliedro es regular si todas sus caras son el mismo polígono regular y en cada vértice se juntan las mismas caras.",
           "b1": "Contar", "e1": "Vértices, aristas y caras",
           "e1p": "Con la página o con modelos de cartulina, cuenta los vértices (V), las aristas (A) y las caras (C) de cada sólido. Calcula V − A + C.",
           "nom": "Sólido", "cara": "Cara", "noms_c": {3: "triángulo", 4: "cuadrado", 5: "pentágono"},
           "e2": "Contar sin contar", "e2p": "El icosaedro tiene 20 caras triangulares. Cada arista la comparten dos caras y en cada vértice se juntan 5. ¿Cuántas aristas y vértices tiene, sin contarlos uno a uno?",
           "e2r": "Las 20 caras tienen 20 · 3 = 60 lados, y cada arista se cuenta dos veces: A = 30. Las 60 esquinas de las caras se juntan de 5 en 5: V = 12.",
           "b2": "Por qué hay solo cinco", "e3": "Alrededor de un vértice",
           "e3p": "Para hacer una esquina hacen falta al menos 3 caras, y la suma de sus ángulos tiene que ser menor que 360° (si es 360°, queda plano). Completa la tabla.",
           "pol": "Polígono", "ang": "Ángulo", "cab": "¿Cuántos caben (menos de 360°)?", "sol_": "Sólido",
           "pols": {3: "triángulo", 4: "cuadrado", 5: "pentágono", 6: "hexágono"},
           "e4": "Duales", "e4p": "Une los centros de las caras de un cubo: sale otro sólido platónico, su dual. ¿Cuál? ¿Qué les pasa a los números de vértices y de caras? ¿Cuál es el dual del dodecaedro? ¿Y el del tetraedro?",
           "e4r": "El dual del cubo es el octaedro: los vértices de uno son las caras del otro (8 y 6 se intercambian) y las aristas no cambian (12). El dual del dodecaedro es el icosaedro, y el tetraedro es dual de sí mismo.",
           "b3": "En la vida real", "e5": "Dados justos",
           "e5p": "En muchos juegos de mesa se usan dados de 4, 6, 8, 12 y 20 caras. ¿Por qué son justamente estos números? ¿Se podría hacer un dado justo de 7 caras con caras iguales?",
           "e5r": "Son los cinco sólidos platónicos: todas las caras son iguales y están colocadas igual, así que cada una sale con la misma probabilidad. Un dado de 7 caras iguales y regulares no existe (aunque hay dados justos de otras formas, como los prismas largos o las bipirámides)."},
    "ca": {"t": "Els sòlids platònics", "niv": "1r a 3r d'ESO · una o dues sessions · amb la pàgina projectada: " + URL["ca"] + "solidos-platonicos/",
           "intro": "Material: cartolina, tisores i cinta adhesiva (o escuradents i plastilina). Un políedre és regular si totes les cares són el mateix polígon regular i a cada vèrtex s'hi ajunten les mateixes cares.",
           "b1": "Comptar", "e1": "Vèrtexs, arestes i cares",
           "e1p": "Amb la pàgina o amb models de cartolina, compta els vèrtexs (V), les arestes (A) i les cares (C) de cada sòlid. Calcula V − A + C.",
           "nom": "Sòlid", "cara": "Cara", "noms_c": {3: "triangle", 4: "quadrat", 5: "pentàgon"},
           "e2": "Comptar sense comptar", "e2p": "L'icosàedre té 20 cares triangulars. Cada aresta la comparteixen dues cares i a cada vèrtex se n'hi ajunten 5. Quantes arestes i vèrtexs té, sense comptar-los un per un?",
           "e2r": "Les 20 cares tenen 20 · 3 = 60 costats, i cada aresta es compta dues vegades: A = 30. Les 60 cantonades de les cares s'ajunten de 5 en 5: V = 12.",
           "b2": "Per què només n'hi ha cinc", "e3": "Al voltant d'un vèrtex",
           "e3p": "Per fer una cantonada calen almenys 3 cares, i la suma dels seus angles ha de ser més petita que 360° (si és 360°, queda pla). Completa la taula.",
           "pol": "Polígon", "ang": "Angle", "cab": "Quants n'hi caben (menys de 360°)?", "sol_": "Sòlid",
           "pols": {3: "triangle", 4: "quadrat", 5: "pentàgon", 6: "hexàgon"},
           "e4": "Duals", "e4p": "Uneix els centres de les cares d'un cub: en surt un altre sòlid platònic, el seu dual. Quin? Què els passa als nombres de vèrtexs i de cares? Quin és el dual del dodecàedre? I el del tetraedre?",
           "e4r": "El dual del cub és l'octàedre: els vèrtexs de l'un són les cares de l'altre (8 i 6 s'intercanvien) i les arestes no canvien (12). El dual del dodecàedre és l'icosàedre, i el tetraedre és dual d'ell mateix.",
           "b3": "A la vida real", "e5": "Daus justos",
           "e5p": "En molts jocs de taula es fan servir daus de 4, 6, 8, 12 i 20 cares. Per què són justament aquests nombres? Es podria fer un dau just de 7 cares amb cares iguals?",
           "e5r": "Són els cinc sòlids platònics: totes les cares són iguals i estan col·locades igual, així que cadascuna surt amb la mateixa probabilitat. Un dau de 7 cares iguals i regulars no existeix (tot i que hi ha daus justos d'altres formes, com els prismes llargs o les bipiràmides)."},
    "en": {"t": "The Platonic solids", "niv": "1st to 3rd ESO · one or two lessons · with the page on the board: " + URL["en"] + "solidos-platonicos/",
           "intro": "Materials: card, scissors and sticky tape (or cocktail sticks and modelling clay). A polyhedron is regular if all its faces are the same regular polygon and the same number of faces meet at every vertex.",
           "b1": "Counting", "e1": "Vertices, edges and faces",
           "e1p": "Using the page or card models, count the vertices (V), edges (E) and faces (F) of each solid. Work out V − E + F.",
           "nom": "Solid", "cara": "Face", "noms_c": {3: "triangle", 4: "square", 5: "pentagon"},
           "e2": "Counting without counting", "e2p": "The icosahedron has 20 triangular faces. Each edge is shared by two faces and 5 faces meet at each vertex. How many edges and vertices does it have, without counting them one by one?",
           "e2r": "The 20 faces have 20 · 3 = 60 sides, and each edge is counted twice: E = 30. The 60 corners of the faces meet in fives: V = 12.",
           "b2": "Why there are only five", "e3": "Around a vertex",
           "e3p": "To make a corner you need at least 3 faces, and their angles must add up to less than 360° (at 360° it lies flat). Fill in the table.",
           "pol": "Polygon", "ang": "Angle", "cab": "How many fit (under 360°)?", "sol_": "Solid",
           "pols": {3: "triangle", 4: "square", 5: "pentagon", 6: "hexagon"},
           "e4": "Duals", "e4p": "Join the centres of the faces of a cube: you get another Platonic solid, its dual. Which one? What happens to the numbers of vertices and faces? What is the dual of the dodecahedron? And of the tetrahedron?",
           "e4r": "The dual of the cube is the octahedron: the vertices of one are the faces of the other (8 and 6 swap) and the edges stay the same (12). The dual of the dodecahedron is the icosahedron, and the tetrahedron is its own dual.",
           "b3": "In real life", "e5": "Fair dice",
           "e5p": "Many board games use dice with 4, 6, 8, 12 and 20 faces. Why exactly these numbers? Could you make a fair 7-sided die with identical faces?",
           "e5r": "They are the five Platonic solids: all the faces are identical and placed in the same way, so each one is equally likely. A die with 7 identical regular faces does not exist (although there are fair dice of other shapes, such as long prisms or bipyramids)."},
}


def solidos(lang, sol):
    B = _B(); t = TX_SOL[lang]; c = lambda v: B.cel(sol, v)
    A_ = "E" if lang == "en" else "A"
    C_ = "F" if lang == "en" else "C"
    t1 = taula([t["nom"], t["cara"], "V", A_, C_, f"V − {A_} + {C_}"],
               [[NOMS_S[lang][i], t["noms_c"][k], c(v), c(a), c(cc), c(v - a + cc)] for i, (v, a, cc, k) in enumerate(SOLIDS)])
    solid_de = {(3, 3): 0, (3, 4): 2, (3, 5): 4, (4, 3): 1, (5, 3): 3}
    files = []
    for k, ang in POLS:
        caben = [n for n in range(3, 7) if n * ang < 360]
        quins = ", ".join(NOMS_S[lang][solid_de[(k, n)]] for n in caben) or "—"
        files.append([t["pols"][k], f"{ang}°", c(", ".join(map(str, caben)) or "0"), c(quins)])
    t2 = taula([t["pol"], t["ang"], t["cab"], t["sol_"]], files)
    return munta(lang, t, sol, [("b1", [("e1", t1, None), ("e2", "", 2)]), ("b2", [("e3", t2, None), ("e4", "", 3)]), ("b3", [("e5", "", 3)])])


# ─── Fórmula d'Euler ────────────────────────────────────────────────────────
TX_EUL = {
    "es": {"t": "La fórmula de Euler", "niv": "3.º y 4.º de ESO (el último ejercicio, bachillerato) · una sesión · con la página proyectada: " + URL["es"] + "formula-euler/",
           "intro": "En un poliedro, V es el número de vértices, A el de aristas y C el de caras. La fórmula de Euler dice que, si el poliedro no tiene agujeros, V − A + C = 2.",
           "b1": "Familias de poliedros", "e1": "Prismas y pirámides",
           "e1p": "Completa la tabla para prismas y pirámides cuya base es un polígono de n lados. Escribe la fila general y comprueba la fórmula.",
           "pol": "Poliedro", "pr": "Prisma", "pi": "Pirámide", "gen": "general",
           "e2": "Cortar una punta", "e2p": "Corta una esquina de un cubo con un corte plano (en esa esquina se juntan 3 aristas). ¿Cuánto cambian V, A y C? ¿Y V − A + C? ¿Y si cortas la punta de una pirámide de base cuadrada?",
           "e2r": "En el cubo se pierde 1 vértice y salen 3: V sube 2; salen 3 aristas nuevas y 1 cara nueva: +2 − 3 + 1 = 0. En la punta de la pirámide se juntan 4 aristas: V sube 3, A sube 4 y C sube 1: +3 − 4 + 1 = 0. El total sigue siendo 2.",
           "b2": "Contar con la fórmula", "e3": "El balón de fútbol",
           "e3p": "El balón clásico está hecho de 12 pentágonos y 20 hexágonos, y en cada vértice se juntan 3 caras. Calcula C, A y V sin contarlos y comprueba la fórmula.",
           "e3r": "C = 32. Lados: 12 · 5 + 20 · 6 = 180; cada arista la comparten 2 caras: A = 90; cada vértice, 3: V = 60. 60 − 90 + 32 = 2.",
           "e4": "Un marco de cuadro", "e4p": "Un marco de cuadro cuadrado, como poliedro, tiene un agujero. Cuenta sus elementos: tiene 16 vértices (8 en el cuadrado de fuera y 8 en el de dentro), y caras arriba, abajo, fuera y dentro. ¿Cuánto da V − A + C?",
           "e4r": "16 caras (4 arriba, 4 abajo, 4 fuera y 4 dentro) y 32 aristas (12 arriba, 12 abajo y 8 verticales): 16 − 32 + 16 = 0. Con un agujero da 0, como el toro de la página; con g agujeros, 2 − 2g.",
           "b3": "Para pensar", "e5": "Siempre 12 pentágonos",
           "e5p": "Un poliedro está hecho solo de pentágonos (p) y hexágonos (h), y en cada vértice se juntan 3 caras. Escribe C, A y V en función de p y h, usa la fórmula de Euler y demuestra que p = 12, haya los hexágonos que haya.",
           "e5r": "C = p + h, A = (5p + 6h)/2 y V = (5p + 6h)/3. Multiplicando V − A + C = 2 por 6: 10p + 12h − 15p − 18h + 6p + 6h = 12, que da p = 12. Por eso el balón, las moléculas de fullereno y las cúpulas geodésicas tienen siempre 12 pentágonos."},
    "ca": {"t": "La fórmula d'Euler", "niv": "3r i 4t d'ESO (l'últim exercici, batxillerat) · una sessió · amb la pàgina projectada: " + URL["ca"] + "formula-euler/",
           "intro": "En un políedre, V és el nombre de vèrtexs, A el d'arestes i C el de cares. La fórmula d'Euler diu que, si el políedre no té forats, V − A + C = 2.",
           "b1": "Famílies de políedres", "e1": "Prismes i piràmides",
           "e1p": "Completa la taula per a prismes i piràmides la base dels quals és un polígon de n costats. Escriu la fila general i comprova la fórmula.",
           "pol": "Políedre", "pr": "Prisma", "pi": "Piràmide", "gen": "general",
           "e2": "Tallar una punta", "e2p": "Talla una cantonada d'un cub amb un tall pla (en aquesta cantonada s'hi ajunten 3 arestes). Quant canvien V, A i C? I V − A + C? I si talles la punta d'una piràmide de base quadrada?",
           "e2r": "Al cub es perd 1 vèrtex i en surten 3: V puja 2; surten 3 arestes noves i 1 cara nova: +2 − 3 + 1 = 0. A la punta de la piràmide s'hi ajunten 4 arestes: V puja 3, A puja 4 i C puja 1: +3 − 4 + 1 = 0. El total continua sent 2.",
           "b2": "Comptar amb la fórmula", "e3": "La pilota de futbol",
           "e3p": "La pilota clàssica està feta de 12 pentàgons i 20 hexàgons, i a cada vèrtex s'hi ajunten 3 cares. Calcula C, A i V sense comptar-los i comprova la fórmula.",
           "e3r": "C = 32. Costats: 12 · 5 + 20 · 6 = 180; cada aresta la comparteixen 2 cares: A = 90; cada vèrtex, 3: V = 60. 60 − 90 + 32 = 2.",
           "e4": "Un marc de quadre", "e4p": "Un marc de quadre quadrat, com a políedre, té un forat. Compta'n els elements: té 16 vèrtexs (8 al quadrat de fora i 8 al de dins), i cares a dalt, a baix, a fora i a dins. Quant dona V − A + C?",
           "e4r": "16 cares (4 a dalt, 4 a baix, 4 a fora i 4 a dins) i 32 arestes (12 a dalt, 12 a baix i 8 verticals): 16 − 32 + 16 = 0. Amb un forat dona 0, com el tor de la pàgina; amb g forats, 2 − 2g.",
           "b3": "Per pensar", "e5": "Sempre 12 pentàgons",
           "e5p": "Un políedre està fet només de pentàgons (p) i hexàgons (h), i a cada vèrtex s'hi ajunten 3 cares. Escriu C, A i V en funció de p i h, fes servir la fórmula d'Euler i demostra que p = 12, hi hagi els hexàgons que hi hagi.",
           "e5r": "C = p + h, A = (5p + 6h)/2 i V = (5p + 6h)/3. Multiplicant V − A + C = 2 per 6: 10p + 12h − 15p − 18h + 6p + 6h = 12, que dona p = 12. Per això la pilota, les molècules de ful·lerè i les cúpules geodèsiques tenen sempre 12 pentàgons."},
    "en": {"t": "Euler's formula", "niv": "3rd and 4th ESO (the last exercise, BTL) · one lesson · with the page on the board: " + URL["en"] + "formula-euler/",
           "intro": "In a polyhedron, V is the number of vertices, E the number of edges and F the number of faces. Euler's formula says that, if the polyhedron has no holes, V − E + F = 2.",
           "b1": "Families of polyhedra", "e1": "Prisms and pyramids",
           "e1p": "Fill in the table for prisms and pyramids whose base is a polygon with n sides. Write the general row and check the formula.",
           "pol": "Polyhedron", "pr": "Prism", "pi": "Pyramid", "gen": "general",
           "e2": "Cutting off a corner", "e2p": "Cut a corner off a cube with a flat cut (3 edges meet at that corner). How much do V, E and F change? And V − E + F? And if you cut the tip off a square-based pyramid?",
           "e2r": "On the cube, 1 vertex is lost and 3 appear: V goes up by 2; there are 3 new edges and 1 new face: +2 − 3 + 1 = 0. At the tip of the pyramid 4 edges meet: V goes up by 3, E by 4 and F by 1: +3 − 4 + 1 = 0. The total is still 2.",
           "b2": "Counting with the formula", "e3": "The football",
           "e3p": "The classic football is made of 12 pentagons and 20 hexagons, and 3 faces meet at every vertex. Work out F, E and V without counting them and check the formula.",
           "e3r": "F = 32. Sides: 12 · 5 + 20 · 6 = 180; each edge is shared by 2 faces: E = 90; each vertex by 3: V = 60. 60 − 90 + 32 = 2.",
           "e4": "A picture frame", "e4p": "A square picture frame, seen as a polyhedron, has a hole. Count its parts: it has 16 vertices (8 on the outer square and 8 on the inner one), and faces on top, underneath, outside and inside. What is V − E + F?",
           "e4r": "16 faces (4 on top, 4 underneath, 4 outside and 4 inside) and 32 edges (12 on top, 12 underneath and 8 vertical): 16 − 32 + 16 = 0. With one hole it is 0, like the torus on the page; with g holes, 2 − 2g.",
           "b3": "To think about", "e5": "Always 12 pentagons",
           "e5p": "A polyhedron is made only of pentagons (p) and hexagons (h), and 3 faces meet at every vertex. Write F, E and V in terms of p and h, use Euler's formula and prove that p = 12, however many hexagons there are.",
           "e5r": "F = p + h, E = (5p + 6h)/2 and V = (5p + 6h)/3. Multiplying V − E + F = 2 by 6: 10p + 12h − 15p − 18h + 6p + 6h = 12, which gives p = 12. That is why footballs, fullerene molecules and geodesic domes always have 12 pentagons."},
}


def euler(lang, sol):
    B = _B(); t = TX_EUL[lang]; c = lambda v: B.cel(sol, v)
    A_, C_ = ("E", "F") if lang == "en" else ("A", "C")
    files = []
    for nom, f in ((t["pr"], lambda n: (2 * n, 3 * n, n + 2)), (t["pi"], lambda n: (n + 1, 2 * n, n + 1))):
        for n in (3, 4, 6):
            v, a, cc = f(n)
            files.append([f"{nom}, n = {n}", c(v), c(a), c(cc), c(v - a + cc)])
        g = ("2n", "3n", "n + 2") if nom == t["pr"] else ("n + 1", "2n", "n + 1")
        files.append([f"{nom}, {t['gen']}", c(g[0]), c(g[1]), c(g[2]), c(2)])
    t1 = taula([t["pol"], "V", A_, C_, f"V − {A_} + {C_}"], files)
    assert 60 - 90 + 32 == 2 and 16 - 32 + 16 == 0
    return munta(lang, t, sol, [("b1", [("e1", t1, None), ("e2", "", 3)]), ("b2", [("e3", "", 2), ("e4", "", 3)]), ("b3", [("e5", "", 4)])])


# ─── Reuleaux ───────────────────────────────────────────────────────────────
TX_REU = {
    "es": {"t": "El triángulo de Reuleaux", "niv": "2.º a 4.º de ESO · una sesión · con la página proyectada: " + URL["es"] + "reuleaux/",
           "intro": "Material: compás, regla, cartulina, tijeras y calculadora. Una figura tiene anchura constante si, entre dos rectas paralelas que la tocan, la distancia es siempre la misma, la gires como la gires.",
           "b1": "Construirlo", "e1": "Con el compás",
           "e1p": "Dibuja un triángulo equilátero de 6 cm de lado. Pincha el compás en cada vértice y traza el arco que une los otros dos. Recórtalo. Mide su anchura en varias direcciones con dos reglas paralelas. ¿Qué observas?",
           "e1r": "La anchura es siempre 6 cm, el lado del triángulo: desde cualquier punto de un arco, el punto más alejado es el vértice opuesto, que está a 6 cm. Por eso un libro apoyado sobre tres de estos rodillos avanza sin subir ni bajar.",
           "e2": "El perímetro", "e2p": "Cada arco es de 60° y tiene radio 6 cm. ¿Cuánto mide el perímetro? Compáralo con el de un círculo de 6 cm de diámetro.",
           "e2r": "Cada arco mide 2π · 6 · 60/360 = 2π cm; los tres, 6π ≈ 18,85 cm. El círculo de diámetro 6 mide también 6π. Es el teorema de Barbier: todas las figuras de anchura w tienen perímetro π · w.",
           "b2": "El área", "e3": "Sectores y triángulos",
           "e3p": "El triángulo de Reuleaux es la unión de tres sectores circulares de 60° y radio w que se solapan en el triángulo equilátero. Calcula su área con w = 6 cm y compárala con la del círculo de la misma anchura.",
           "e3r": "Tres sectores: 3 · πw²/6 = πw²/2; el triángulo se ha contado tres veces y sobra dos: A = πw²/2 − 2 · (√3/4)w² = (π − √3)/2 · w² ≈ 0,705 · 36 ≈ 25,4 cm². El círculo: π · 3² ≈ 28,3 cm². Tiene menos área: es la figura de anchura constante con menos área posible.",
           "b3": "En la vida real", "e4": "Tapas y monedas",
           "e4p": "¿Por qué una tapa de alcantarilla cuadrada se puede caer por su agujero y una redonda no? ¿Serviría una tapa con forma de Reuleaux? Busca qué monedas del Reino Unido tienen forma de heptágono de Reuleaux y para qué sirve esa forma en las máquinas.",
           "e4r": "La diagonal del cuadrado es más larga que el lado: girada, la tapa cabe por el agujero. Una tapa de anchura constante no cabe en ninguna posición, así que la de Reuleaux también serviría. Las monedas de 20 y 50 peniques son heptágonos de Reuleaux: tienen la misma anchura en todas las direcciones y las máquinas las miden como si fueran redondas.",
           "e5": "¿Rueda o rodillo?", "e5p": "Fíjate en el centro del triángulo cuando rueda en la página. ¿Serviría como rueda de una bicicleta, con el eje en el centro? ¿Por qué sí sirve como rodillo?",
           "e5r": "No como rueda: el centro sube y baja al rodar, y la bici daría botes. Como rodillo sí, porque lo que se apoya encima solo toca el borde, y la altura entre el suelo y lo de arriba es siempre la anchura."},
    "ca": {"t": "El triangle de Reuleaux", "niv": "2n a 4t d'ESO · una sessió · amb la pàgina projectada: " + URL["ca"] + "reuleaux/",
           "intro": "Material: compàs, regle, cartolina, tisores i calculadora. Una figura té amplada constant si, entre dues rectes paral·leles que la toquen, la distància és sempre la mateixa, la giris com la giris.",
           "b1": "Construir-lo", "e1": "Amb el compàs",
           "e1p": "Dibuixa un triangle equilàter de 6 cm de costat. Punxa el compàs a cada vèrtex i traça l'arc que uneix els altres dos. Retalla'l. Mesura'n l'amplada en diverses direccions amb dos regles paral·lels. Què hi observes?",
           "e1r": "L'amplada és sempre 6 cm, el costat del triangle: des de qualsevol punt d'un arc, el punt més allunyat és el vèrtex oposat, que és a 6 cm. Per això un llibre recolzat sobre tres d'aquests corrons avança sense pujar ni baixar.",
           "e2": "El perímetre", "e2p": "Cada arc és de 60° i té radi 6 cm. Quant fa el perímetre? Compara'l amb el d'un cercle de 6 cm de diàmetre.",
           "e2r": "Cada arc fa 2π · 6 · 60/360 = 2π cm; els tres, 6π ≈ 18,85 cm. El cercle de diàmetre 6 també fa 6π. És el teorema de Barbier: totes les figures d'amplada w tenen perímetre π · w.",
           "b2": "L'àrea", "e3": "Sectors i triangles",
           "e3p": "El triangle de Reuleaux és la unió de tres sectors circulars de 60° i radi w que se superposen al triangle equilàter. Calcula'n l'àrea amb w = 6 cm i compara-la amb la del cercle de la mateixa amplada.",
           "e3r": "Tres sectors: 3 · πw²/6 = πw²/2; el triangle s'ha comptat tres vegades i en sobren dues: A = πw²/2 − 2 · (√3/4)w² = (π − √3)/2 · w² ≈ 0,705 · 36 ≈ 25,4 cm². El cercle: π · 3² ≈ 28,3 cm². Té menys àrea: és la figura d'amplada constant amb menys àrea possible.",
           "b3": "A la vida real", "e4": "Tapes i monedes",
           "e4p": "Per què una tapa de claveguera quadrada pot caure pel seu forat i una de rodona no? Serviria una tapa amb forma de Reuleaux? Busca quines monedes del Regne Unit tenen forma d'heptàgon de Reuleaux i per a què serveix aquesta forma a les màquines.",
           "e4r": "La diagonal del quadrat és més llarga que el costat: girada, la tapa cap pel forat. Una tapa d'amplada constant no hi cap en cap posició, així que la de Reuleaux també serviria. Les monedes de 20 i 50 penics són heptàgons de Reuleaux: tenen la mateixa amplada en totes les direccions i les màquines les mesuren com si fossin rodones.",
           "e5": "Roda o corró?", "e5p": "Fixa't en el centre del triangle quan roda a la pàgina. Serviria com a roda d'una bicicleta, amb l'eix al centre? Per què sí que serveix com a corró?",
           "e5r": "Com a roda no: el centre puja i baixa en rodar, i la bici faria bots. Com a corró sí, perquè el que s'hi recolza a sobre només toca la vora, i l'altura entre el terra i el que hi ha a dalt és sempre l'amplada."},
    "en": {"t": "The Reuleaux triangle", "niv": "2nd to 4th ESO · one lesson · with the page on the board: " + URL["en"] + "reuleaux/",
           "intro": "Materials: compasses, a ruler, card, scissors and a calculator. A shape has constant width if the distance between two parallel lines touching it is always the same, however you turn it.",
           "b1": "Building it", "e1": "With compasses",
           "e1p": "Draw an equilateral triangle with 6 cm sides. Put the compass point on each vertex and draw the arc joining the other two. Cut it out. Measure its width in several directions with two parallel rulers. What do you notice?",
           "e1r": "The width is always 6 cm, the side of the triangle: from any point on an arc, the furthest point is the opposite vertex, 6 cm away. That is why a book resting on three of these rollers moves along without going up or down.",
           "e2": "The perimeter", "e2p": "Each arc is 60° with radius 6 cm. What is the perimeter? Compare it with that of a circle 6 cm across.",
           "e2r": "Each arc is 2π · 6 · 60/360 = 2π cm; the three together, 6π ≈ 18.85 cm. The circle of diameter 6 is also 6π. This is Barbier's theorem: every shape of width w has perimeter π · w.",
           "b2": "The area", "e3": "Sectors and triangles",
           "e3p": "The Reuleaux triangle is the union of three 60° circular sectors of radius w that overlap on the equilateral triangle. Work out its area with w = 6 cm and compare it with the circle of the same width.",
           "e3r": "Three sectors: 3 · πw²/6 = πw²/2; the triangle has been counted three times, two too many: A = πw²/2 − 2 · (√3/4)w² = (π − √3)/2 · w² ≈ 0.705 · 36 ≈ 25.4 cm². The circle: π · 3² ≈ 28.3 cm². It has less area: it is the shape of constant width with the smallest possible area.",
           "b3": "In real life", "e4": "Covers and coins",
           "e4p": "Why can a square manhole cover fall through its hole while a round one cannot? Would a Reuleaux-shaped cover work? Find out which UK coins are Reuleaux heptagons and why that shape is useful in machines.",
           "e4r": "The square's diagonal is longer than its side: turned, the cover fits through the hole. A cover of constant width does not fit in any position, so a Reuleaux one would also work. The 20p and 50p coins are Reuleaux heptagons: they have the same width in every direction, so machines measure them as if they were round.",
           "e5": "Wheel or roller?", "e5p": "Watch the centre of the triangle as it rolls on the page. Would it work as a bicycle wheel, with the axle at the centre? Why does it work as a roller?",
           "e5r": "Not as a wheel: the centre goes up and down as it rolls, and the bike would bounce. As a roller, yes, because whatever rests on top only touches the edge, and the height between the floor and the top is always the width."},
}


def reuleaux(lang, sol):
    assert abs((3.141592653589793 - sqrt(3)) / 2 * 36 - 25.37) < 0.01
    return munta(lang, TX_REU[lang], sol, [("b1", [("e1", "", 3), ("e2", "", 3)]), ("b2", [("e3", "", 4)]), ("b3", [("e4", "", 4), ("e5", "", 3)])])


# ─── Möbius ─────────────────────────────────────────────────────────────────
MOB = {0: (2, 2), 1: (1, 1), 2: (2, 2), 3: (1, 1)}

TX_MOB = {
    "es": {"t": "La banda de Möbius", "niv": "1.º a 4.º de ESO · una sesión · con la página proyectada: " + URL["es"] + "mobius/",
           "intro": "Material: tiras de papel de unos 3 × 30 cm (mejor de dos colores, o pintadas por un lado), cinta adhesiva, tijeras y un rotulador. Una media vuelta es girar un extremo 180° antes de pegarlo con el otro.",
           "b1": "Caras y bordes", "e1": "Cuatro bandas",
           "e1p": "Haz bandas con 0, 1, 2 y 3 medias vueltas. Para contar las caras, dibuja una línea por el centro sin levantar el rotulador hasta volver al inicio; para contar los bordes, recorre el borde con el dedo. Apunta primero tu predicción.",
           "mv": "Medias vueltas", "car": "Caras", "vor": "Bordes", "tall": "Al cortar por la mitad sale…",
           "talls": {0: "dos bandas iguales", 1: "una banda el doble de larga, con 2 caras", 2: "dos bandas enlazadas", 3: "una banda larga con un nudo"},
           "e2": "La regla", "e2p": "Mirando la tabla, ¿qué bandas tienen una sola cara? ¿Puedes saberlo sin construirla con 7 medias vueltas? ¿Y con 10?",
           "e2r": "Las de un número impar de medias vueltas tienen 1 cara y 1 borde; las de un número par, 2 y 2. Con 7, una cara; con 10, dos.",
           "b2": "Cortar", "e3": "Por la mitad",
           "e3p": "Antes de cortar, apuesta. Después corta cada banda por la línea del centro y completa la última columna de la tabla.",
           "e4": "A un tercio", "e4p": "Haz otra banda de Möbius (1 media vuelta) y córtala a un tercio del borde, sin salirte, hasta volver al inicio. ¿Qué sale? ¿Cuántas vueltas has dado con las tijeras?",
           "e4r": "Dos vueltas con las tijeras, y salen dos bandas enlazadas: una de Möbius de la misma longitud (el tercio central) y otra el doble de larga con 2 caras.",
           "b3": "En la vida real", "e5": "Cintas y reciclaje",
           "e5p": "Algunas cintas transportadoras y cintas de impresora se montan con media vuelta. ¿Qué ventaja tiene? ¿Dónde has visto el símbolo del reciclaje y qué tiene que ver con esta banda?",
           "e5r": "Con media vuelta la cinta tiene una sola cara: se gasta por igual por todas partes y dura el doble. El símbolo del reciclaje, con sus tres flechas, se dibuja como una banda de Möbius."},
    "ca": {"t": "La banda de Möbius", "niv": "1r a 4t d'ESO · una sessió · amb la pàgina projectada: " + URL["ca"] + "mobius/",
           "intro": "Material: tires de paper d'uns 3 × 30 cm (millor de dos colors, o pintades per una cara), cinta adhesiva, tisores i un retolador. Una mitja volta és girar un extrem 180° abans d'enganxar-lo amb l'altre.",
           "b1": "Cares i vores", "e1": "Quatre bandes",
           "e1p": "Fes bandes amb 0, 1, 2 i 3 mitges voltes. Per comptar les cares, dibuixa una línia pel centre sense aixecar el retolador fins a tornar a l'inici; per comptar les vores, ressegueix la vora amb el dit. Apunta primer la teva predicció.",
           "mv": "Mitges voltes", "car": "Cares", "vor": "Vores", "tall": "En tallar-la pel mig surt…",
           "talls": {0: "dues bandes iguals", 1: "una banda el doble de llarga, amb 2 cares", 2: "dues bandes enllaçades", 3: "una banda llarga amb un nus"},
           "e2": "La regla", "e2p": "Mirant la taula, quines bandes tenen una sola cara? Ho pots saber sense construir-la amb 7 mitges voltes? I amb 10?",
           "e2r": "Les d'un nombre senar de mitges voltes tenen 1 cara i 1 vora; les d'un nombre parell, 2 i 2. Amb 7, una cara; amb 10, dues.",
           "b2": "Tallar", "e3": "Pel mig",
           "e3p": "Abans de tallar, aposta. Després talla cada banda per la línia del centre i completa l'última columna de la taula.",
           "e4": "A un terç", "e4p": "Fes una altra banda de Möbius (1 mitja volta) i talla-la a un terç de la vora, sense sortir-te'n, fins a tornar a l'inici. Què en surt? Quantes voltes has fet amb les tisores?",
           "e4r": "Dues voltes amb les tisores, i surten dues bandes enllaçades: una de Möbius de la mateixa longitud (el terç central) i una altra el doble de llarga amb 2 cares.",
           "b3": "A la vida real", "e5": "Cintes i reciclatge",
           "e5p": "Algunes cintes transportadores i cintes d'impressora es munten amb mitja volta. Quin avantatge té? On has vist el símbol del reciclatge i què té a veure amb aquesta banda?",
           "e5r": "Amb mitja volta la cinta té una sola cara: es gasta igual per tot arreu i dura el doble. El símbol del reciclatge, amb les seves tres fletxes, es dibuixa com una banda de Möbius."},
    "en": {"t": "The Möbius strip", "niv": "1st to 4th ESO · one lesson · with the page on the board: " + URL["en"] + "mobius/",
           "intro": "Materials: paper strips about 3 × 30 cm (ideally two-coloured, or coloured on one side), sticky tape, scissors and a marker. A half-twist means turning one end through 180° before taping it to the other.",
           "b1": "Sides and edges", "e1": "Four strips",
           "e1p": "Make strips with 0, 1, 2 and 3 half-twists. To count the sides, draw a line along the middle without lifting the marker until you get back to the start; to count the edges, run your finger along the edge. Write your prediction first.",
           "mv": "Half-twists", "car": "Sides", "vor": "Edges", "tall": "Cutting along the middle gives…",
           "talls": {0: "two identical strips", 1: "one strip twice as long, with 2 sides", 2: "two linked strips", 3: "one long strip with a knot"},
           "e2": "The rule", "e2p": "Looking at the table, which strips have only one side? Can you tell without making it for 7 half-twists? And for 10?",
           "e2r": "Strips with an odd number of half-twists have 1 side and 1 edge; with an even number, 2 and 2. With 7, one side; with 10, two.",
           "b2": "Cutting", "e3": "Along the middle",
           "e3p": "Before cutting, make a bet. Then cut each strip along the middle line and fill in the last column of the table.",
           "e4": "A third of the way in", "e4p": "Make another Möbius strip (1 half-twist) and cut it a third of the way in from the edge, keeping the same distance, until you get back to the start. What do you get? How many times did you go round with the scissors?",
           "e4r": "Twice round with the scissors, and you get two linked strips: a Möbius strip of the same length (the middle third) and another twice as long with 2 sides.",
           "b3": "In real life", "e5": "Belts and recycling",
           "e5p": "Some conveyor belts and printer ribbons are fitted with a half-twist. What is the advantage? Where have you seen the recycling symbol, and what does it have to do with this strip?",
           "e5r": "With a half-twist the belt has only one side: it wears evenly all over and lasts twice as long. The recycling symbol, with its three arrows, is drawn as a Möbius strip."},
}


def mobius(lang, sol):
    B = _B(); t = TX_MOB[lang]; c = lambda v: B.cel(sol, v)
    tab = taula([t["mv"], t["car"], t["vor"], t["tall"]], [[n, c(cc), c(v), c(t["talls"][n])] for n, (cc, v) in MOB.items()])
    return munta(lang, t, sol, [("b1", [("e1", tab, None), ("e2", "", 2)]), ("b2", [("e3", "", None), ("e4", "", 3)]), ("b3", [("e5", "", 3)])])


# ─── Pompes de sabó ─────────────────────────────────────────────────────────
TX_POM = {
    "es": {"t": "Pompas de jabón", "niv": "1.º de ESO a bachillerato · una o dos sesiones (mejor en el patio o el laboratorio) · con la página proyectada: " + URL["es"] + "superficies-minimas/",
           "intro": "Material: un barreño con agua, lavavajillas y un poco de glicerina (o azúcar), alambre o pajitas con hilo para hacer armazones (tetraedro, cubo, prisma) y dos aros. Una película de jabón siempre adopta la forma de menor área posible.",
           "b1": "Observar", "e1": "Los armazones",
           "e1p": "Mete el armazón del tetraedro en el jabón y sácalo despacio. ¿Cuántas películas se forman? ¿Cuántas se juntan en cada línea? Repite con el cubo y con el prisma. Dibuja lo que ves.",
           "e1r": "En el tetraedro, 6 películas triangulares que se juntan de 3 en 3 a lo largo de 4 líneas, y las 4 líneas en el centro. Siempre se juntan 3 películas por línea, a 120°, y 4 líneas por punto, a unos 109,5°: son las leyes de Plateau.",
           "e2": "Dos pompas juntas", "e2p": "Sopla dos pompas de distinto tamaño y júntalas. ¿Hacia dónde se curva la pared que comparten? ¿Y si son iguales?",
           "e2r": "Hacia la grande: la pequeña tiene más presión dentro y empuja la pared. Si son iguales, la pared es plana. Las tres películas siempre se juntan a 120°.",
           "b2": "Calcular", "e3": "El camino más corto",
           "e3p": "Tres pueblos están en los vértices de un triángulo equilátero de 10 km de lado y hay que unirlos con carreteras de longitud total mínima. Compara: a) dos lados del triángulo; b) tres carreteras desde el centro. ¿Y con cuatro pueblos en los vértices de un cuadrado de 10 km? Compruébalo con el jabón entre dos placas y en la página.",
           "e3r": "a) 20 km. b) Cada carretera mide 10/√3 ≈ 5,77 km: en total ≈ 17,3 km, y se juntan a 120°. Con el cuadrado: tres lados, 30 km; las dos diagonales, ≈ 28,3 km; lo mínimo es con dos puntos de cruce a 120°, 10 · (1 + √3) ≈ 27,3 km.",
           "e4": "¿Por qué redondas?", "e4p": "Una pompa encierra un volumen de aire con la menor superficie. Compara el área de un cubo de 1 litro (1000 cm³) con la de una esfera de 1 litro.",
           "e4r": "El cubo tiene 10 cm de lado: 6 · 100 = 600 cm². La esfera: r = ∛(3000/(4π)) ≈ 6,20 cm y área 4πr² ≈ 484 cm². La esfera gasta un 20 % menos de superficie.",
           "b3": "En la vida real", "e5": "Las celdas de las abejas",
           "e5p": "Para teselar el plano con polígonos regulares de área 1 solo sirven triángulos, cuadrados o hexágonos. Calcula el perímetro de cada uno. ¿Cuál gasta menos cera? (Área del triángulo √3/4 · l², del hexágono 3√3/2 · l².)",
           "pol": "Polígono", "cost": "Lado", "per": "Perímetro", "pols": ["Triángulo", "Cuadrado", "Hexágono"],
           "e5r": "El hexágono: con la misma área tiene el perímetro más pequeño, así que con la misma cera las abejas encierran más miel. Es lo mismo que hacen las pompas en una capa plana de espuma."},
    "ca": {"t": "Bombolles de sabó", "niv": "1r d'ESO a batxillerat · una o dues sessions (millor al pati o al laboratori) · amb la pàgina projectada: " + URL["ca"] + "superficies-minimas/",
           "intro": "Material: una gibrella amb aigua, sabó de rentar plats i una mica de glicerina (o sucre), filferro o palletes amb fil per fer armadures (tetraedre, cub, prisma) i dos anells. Una pel·lícula de sabó sempre pren la forma d'àrea més petita possible.",
           "b1": "Observar", "e1": "Les armadures",
           "e1p": "Fica l'armadura del tetraedre al sabó i treu-la a poc a poc. Quantes pel·lícules es formen? Quantes s'ajunten a cada línia? Repeteix-ho amb el cub i amb el prisma. Dibuixa el que veus.",
           "e1r": "Al tetraedre, 6 pel·lícules triangulars que s'ajunten de 3 en 3 al llarg de 4 línies, i les 4 línies al centre. Sempre s'ajunten 3 pel·lícules per línia, a 120°, i 4 línies per punt, a uns 109,5°: són les lleis de Plateau.",
           "e2": "Dues bombolles juntes", "e2p": "Bufa dues bombolles de mida diferent i ajunta-les. Cap a on es corba la paret que comparteixen? I si són iguals?",
           "e2r": "Cap a la gran: la petita té més pressió a dins i empeny la paret. Si són iguals, la paret és plana. Les tres pel·lícules sempre s'ajunten a 120°.",
           "b2": "Calcular", "e3": "El camí més curt",
           "e3p": "Tres pobles són als vèrtexs d'un triangle equilàter de 10 km de costat i cal unir-los amb carreteres de longitud total mínima. Compara: a) dos costats del triangle; b) tres carreteres des del centre. I amb quatre pobles als vèrtexs d'un quadrat de 10 km? Comprova-ho amb el sabó entre dues plaques i a la pàgina.",
           "e3r": "a) 20 km. b) Cada carretera fa 10/√3 ≈ 5,77 km: en total ≈ 17,3 km, i s'ajunten a 120°. Amb el quadrat: tres costats, 30 km; les dues diagonals, ≈ 28,3 km; el mínim és amb dos punts d'encreuament a 120°, 10 · (1 + √3) ≈ 27,3 km.",
           "e4": "Per què rodones?", "e4p": "Una bombolla tanca un volum d'aire amb la superfície més petita. Compara l'àrea d'un cub d'1 litre (1000 cm³) amb la d'una esfera d'1 litre.",
           "e4r": "El cub té 10 cm de costat: 6 · 100 = 600 cm². L'esfera: r = ∛(3000/(4π)) ≈ 6,20 cm i àrea 4πr² ≈ 484 cm². L'esfera gasta un 20 % menys de superfície.",
           "b3": "A la vida real", "e5": "Les cel·les de les abelles",
           "e5p": "Per tessel·lar el pla amb polígons regulars d'àrea 1 només serveixen triangles, quadrats o hexàgons. Calcula el perímetre de cadascun. Quin gasta menys cera? (Àrea del triangle √3/4 · l², de l'hexàgon 3√3/2 · l².)",
           "pol": "Polígon", "cost": "Costat", "per": "Perímetre", "pols": ["Triangle", "Quadrat", "Hexàgon"],
           "e5r": "L'hexàgon: amb la mateixa àrea té el perímetre més petit, així que amb la mateixa cera les abelles tanquen més mel. És el mateix que fan les bombolles en una capa plana d'escuma."},
    "en": {"t": "Soap bubbles", "niv": "1st ESO to BTL · one or two lessons (best outdoors or in the lab) · with the page on the board: " + URL["en"] + "superficies-minimas/",
           "intro": "Materials: a basin of water, washing-up liquid and a little glycerine (or sugar), wire or straws with string to make frames (tetrahedron, cube, prism) and two rings. A soap film always takes the shape with the smallest possible area.",
           "b1": "Observing", "e1": "The frames",
           "e1p": "Dip the tetrahedron frame in the soap and lift it out slowly. How many films form? How many meet along each line? Repeat with the cube and the prism. Draw what you see.",
           "e1r": "In the tetrahedron, 6 triangular films meeting in threes along 4 lines, and the 4 lines meet at the centre. Films always meet three at a time along a line, at 120°, and lines four at a time at a point, at about 109.5°: these are Plateau's laws.",
           "e2": "Two bubbles together", "e2p": "Blow two bubbles of different sizes and push them together. Which way does the shared wall bulge? And if they are the same size?",
           "e2r": "Into the larger one: the smaller bubble has higher pressure inside and pushes the wall. If they are equal, the wall is flat. The three films always meet at 120°.",
           "b2": "Calculating", "e3": "The shortest road",
           "e3p": "Three villages sit at the corners of an equilateral triangle with 10 km sides and must be joined by roads of the smallest total length. Compare: a) two sides of the triangle; b) three roads from the centre. And with four villages at the corners of a 10 km square? Check it with soap between two plates and on the page.",
           "e3r": "a) 20 km. b) Each road is 10/√3 ≈ 5.77 km: about 17.3 km in total, meeting at 120°. With the square: three sides, 30 km; both diagonals, ≈ 28.3 km; the minimum uses two junctions at 120°, 10 · (1 + √3) ≈ 27.3 km.",
           "e4": "Why round?", "e4p": "A bubble encloses a volume of air with the smallest surface. Compare the area of a 1-litre cube (1000 cm³) with that of a 1-litre sphere.",
           "e4r": "The cube has 10 cm sides: 6 · 100 = 600 cm². The sphere: r = ∛(3000/(4π)) ≈ 6.20 cm and area 4πr² ≈ 484 cm². The sphere uses 20% less surface.",
           "b3": "In real life", "e5": "Honeycomb cells",
           "e5p": "Only triangles, squares or hexagons can tile the plane with regular polygons. Make each one with area 1 and work out its perimeter. Which uses the least wax? (Area of the triangle √3/4 · s², of the hexagon 3√3/2 · s².)",
           "pol": "Polygon", "cost": "Side", "per": "Perimeter", "pols": ["Triangle", "Square", "Hexagon"],
           "e5r": "The hexagon: with the same area it has the smallest perimeter, so with the same wax the bees enclose more honey. Soap bubbles do the same in a flat layer of foam."},
}


def pompas(lang, sol):
    B = _B(); t = TX_POM[lang]; c = lambda v: B.cel(sol, v)
    costats = [sqrt(4 / sqrt(3)), 1.0, sqrt(2 / (3 * sqrt(3)))]
    tab = taula([t["pol"], t["cost"], t["per"]], [[t["pols"][i], c(dec(l, lang, 3)), c(dec(l * k, lang, 2))] for i, (l, k) in enumerate(zip(costats, (3, 4, 6)))])
    return munta(lang, t, sol, [("b1", [("e1", "", 4), ("e2", "", 2)]), ("b2", [("e3", "", 4), ("e4", "", 3)]), ("b3", [("e5", tab, 2)])])


# ─── Voladís ────────────────────────────────────────────────────────────────
def sobresurt(n):
    return sum(Fraction(1, 2 * k) for k in range(1, n + 1))


def harm_fins(x):
    s, n = 0.0, 0
    while s < x:
        n += 1
        s += 1 / n
    return n


assert harm_fins(4) == 31 and harm_fins(6) == 227

TX_VOL = {
    "es": {"t": "Bloques en voladizo", "niv": "1.º de ESO (la experiencia) a bachillerato (la serie) · una sesión · con la página proyectada: " + URL["es"] + "voladizo/",
           "intro": "Material: por grupos, 4 a 8 objetos iguales (fichas de dominó, libros iguales, cajas de CD) y una mesa con un borde recto. Las medidas, en «bloques»: 1 es la longitud de un bloque.",
           "b1": "Experimentar", "e1": "¿Cuánto puede salir?",
           "e1p": "Apila los bloques en el borde de la mesa, cada uno un poco más fuera que el de debajo, sin que se caiga. ¿Puedes conseguir que el de arriba quede entero fuera de la mesa? Apunta cuánto sobresale con 2, 3 y 4 bloques.",
           "e1r": "Con 4 bloques bien colocados sí: el de arriba queda entero fuera (sobresale 25/24 de bloque).",
           "b2": "Entender", "e2": "El bloque de arriba",
           "e2p": "Un bloque no cae mientras su centro de gravedad esté encima del de debajo. ¿Cuánto puede sobresalir el de arriba respecto al segundo? Los dos de arriba juntos tienen su centro de gravedad en el punto medio de sus centros: ¿cuánto puede sobresalir el segundo respecto al tercero?",
           "e2r": "El de arriba, 1/2 (su centro en el borde del segundo). El centro de los dos de arriba queda a 1/4 del borde del segundo, así que el segundo puede salir 1/4 del tercero. Con tres bloques, el siguiente sale 1/6: la media de 3 centros.",
           "e3": "La tabla", "e3p": "Cada bloque nuevo, puesto debajo de una pila de n − 1, puede salir 1/(2n). Completa la tabla.",
           "n": "Bloques (n)", "add": "Añade", "tot": "Sobresale en total",
           "b3": "Para pensar", "e4": "Tan lejos como quieras",
           "e4p": "El total es la mitad de 1 + 1/2 + 1/3 + … + 1/n (la serie armónica). Agrupa los términos así: 1 + 1/2 + (1/3 + 1/4) + (1/5 + … + 1/8) + … ¿Cuánto vale como mínimo cada grupo? ¿Qué quiere decir para la pila?",
           "e4r": "Cada grupo suma al menos 1/2 (por ejemplo, 1/3 + 1/4 > 1/4 + 1/4). La suma crece sin límite, aunque muy despacio: con bloques suficientes la pila llega tan lejos como se quiera.",
           "e5": "Pero muy despacio", "e5p": "¿Cuántos bloques hacen falta para que la pila sobresalga 2 bloques enteros? ¿Y 3? (Usa la calculadora o una hoja de cálculo.)",
           "e5r": "Para 2 bloques, la serie tiene que llegar a 4: hacen falta 31 bloques. Para 3, a 6: 227 bloques. Cada bloque más de voladizo multiplica por unos 7,4 los que hacen falta (e² ≈ 7,4)."},
    "ca": {"t": "Blocs en voladís", "niv": "1r d'ESO (l'experiència) a batxillerat (la sèrie) · una sessió · amb la pàgina projectada: " + URL["ca"] + "voladizo/",
           "intro": "Material: per grups, de 4 a 8 objectes iguals (fitxes de dòmino, llibres iguals, capses de CD) i una taula amb una vora recta. Les mesures, en «blocs»: 1 és la llargada d'un bloc.",
           "b1": "Experimentar", "e1": "Quant pot sortir?",
           "e1p": "Apila els blocs a la vora de la taula, cadascun una mica més enfora que el de sota, sense que caigui. Pots aconseguir que el de dalt quedi sencer fora de la taula? Apunta quant sobresurt amb 2, 3 i 4 blocs.",
           "e1r": "Amb 4 blocs ben col·locats sí: el de dalt queda sencer fora (sobresurt 25/24 de bloc).",
           "b2": "Entendre", "e2": "El bloc de dalt",
           "e2p": "Un bloc no cau mentre el seu centre de gravetat sigui damunt del de sota. Quant pot sobresortir el de dalt respecte al segon? Els dos de dalt junts tenen el centre de gravetat al punt mitjà dels seus centres: quant pot sobresortir el segon respecte al tercer?",
           "e2r": "El de dalt, 1/2 (el seu centre a la vora del segon). El centre dels dos de dalt queda a 1/4 de la vora del segon, així que el segon pot sortir 1/4 del tercer. Amb tres blocs, el següent surt 1/6: la mitjana de 3 centres.",
           "e3": "La taula", "e3p": "Cada bloc nou, posat sota una pila de n − 1, pot sortir 1/(2n). Completa la taula.",
           "n": "Blocs (n)", "add": "Afegeix", "tot": "Sobresurt en total",
           "b3": "Per pensar", "e4": "Tan lluny com vulguis",
           "e4p": "El total és la meitat de 1 + 1/2 + 1/3 + … + 1/n (la sèrie harmònica). Agrupa els termes així: 1 + 1/2 + (1/3 + 1/4) + (1/5 + … + 1/8) + … Quant val com a mínim cada grup? Què vol dir per a la pila?",
           "e4r": "Cada grup suma almenys 1/2 (per exemple, 1/3 + 1/4 > 1/4 + 1/4). La suma creix sense límit, encara que molt a poc a poc: amb prou blocs la pila arriba tan lluny com es vulgui.",
           "e5": "Però molt a poc a poc", "e5p": "Quants blocs calen perquè la pila sobresurti 2 blocs sencers? I 3? (Fes servir la calculadora o un full de càlcul.)",
           "e5r": "Per a 2 blocs, la sèrie ha d'arribar a 4: calen 31 blocs. Per a 3, a 6: 227 blocs. Cada bloc més de voladís multiplica per uns 7,4 els que calen (e² ≈ 7,4)."},
    "en": {"t": "Overhanging blocks", "niv": "1st ESO (the experiment) to BTL (the series) · one lesson · with the page on the board: " + URL["en"] + "voladizo/",
           "intro": "Materials: in groups, 4 to 8 identical objects (dominoes, identical books, CD cases) and a table with a straight edge. Measurements are in «blocks»: 1 is the length of one block.",
           "b1": "Experimenting", "e1": "How far can it stick out?",
           "e1p": "Stack the blocks at the edge of the table, each a little further out than the one below, without it falling. Can you get the top one completely beyond the table? Record how far it sticks out with 2, 3 and 4 blocks.",
           "e1r": "With 4 blocks well placed, yes: the top one is completely beyond the edge (it overhangs by 25/24 of a block).",
           "b2": "Understanding", "e2": "The top block",
           "e2p": "A block does not fall as long as its centre of gravity is above the block below. How far can the top block stick out beyond the second? The top two together have their centre of gravity halfway between their centres: how far can the second stick out beyond the third?",
           "e2r": "The top one, 1/2 (its centre on the edge of the second). The centre of the top two is 1/4 from the edge of the second, so the second can stick out 1/4 beyond the third. With three blocks, the next goes out 1/6: the average of 3 centres.",
           "e3": "The table", "e3p": "Each new block, placed under a stack of n − 1, can stick out 1/(2n). Fill in the table.",
           "n": "Blocks (n)", "add": "Adds", "tot": "Total overhang",
           "b3": "To think about", "e4": "As far as you like",
           "e4p": "The total is half of 1 + 1/2 + 1/3 + … + 1/n (the harmonic series). Group the terms like this: 1 + 1/2 + (1/3 + 1/4) + (1/5 + … + 1/8) + … What is the smallest each group can be? What does that mean for the stack?",
           "e4r": "Each group adds up to at least 1/2 (for example, 1/3 + 1/4 > 1/4 + 1/4). The sum grows without limit, though very slowly: with enough blocks the stack reaches as far as you like.",
           "e5": "But very slowly", "e5p": "How many blocks do you need for the stack to overhang by 2 whole blocks? And 3? (Use a calculator or a spreadsheet.)",
           "e5r": "For 2 blocks the series has to reach 4: you need 31 blocks. For 3, it has to reach 6: 227 blocks. Each extra block of overhang multiplies the number needed by about 7.4 (e² ≈ 7.4)."},
}


def voladizo(lang, sol):
    B = _B(); t = TX_VOL[lang]; c = lambda v: B.cel(sol, v)
    fr = lambda q: f"{q.numerator}/{q.denominator}" if q.denominator != 1 else str(q.numerator)
    tab = taula([t["n"]] + [str(n) for n in range(1, 7)],
                [[t["add"]] + [c(fr(Fraction(1, 2 * n))) for n in range(1, 7)],
                 [t["tot"]] + [c(f"{fr(sobresurt(n))} ≈ {dec(float(sobresurt(n)), lang)}") for n in range(1, 7)]])
    return munta(lang, t, sol, [("b1", [("e1", "", 2)]), ("b2", [("e2", "", 4), ("e3", tab, None)]), ("b3", [("e4", "", 3), ("e5", "", 3)])])


PRACTIQUES = {"pitagoras": pitagoras, "solidos-platonicos": solidos, "formula-euler": euler, "reuleaux": reuleaux,
              "mobius": mobius, "superficies-minimas": pompas, "voladizo": voladizo}

CLASSE = {
    "pitagoras": {
        "es": "Una sesión de 2.º o 3.º de ESO: comprobar el teorema en papel cuadriculado, decidir si un triángulo es rectángulo, demostrarlo con un puzle recortable y con el trapecio de Garfield, y usarlo con una escalera y la cuerda egipcia.",
        "ca": "Una sessió de 2n o 3r d'ESO: comprovar el teorema en paper quadriculat, decidir si un triangle és rectangle, demostrar-lo amb un trencaclosques retallable i amb el trapezi de Garfield, i fer-lo servir amb una escala i la corda egípcia.",
        "en": "One lesson for 2nd or 3rd ESO: check the theorem on squared paper, decide whether a triangle is right-angled, prove it with a cut-out puzzle and Garfield's trapezium, and use it with a ladder and the Egyptian rope.",
    },
    "solidos-platonicos": {
        "es": "Una o dos sesiones de 1.º a 3.º de ESO con cartulina: contar vértices, aristas y caras, razonar por qué solo hay cinco poliedros regulares, descubrir los duales y entender por qué los dados de rol tienen 4, 6, 8, 12 y 20 caras.",
        "ca": "Una o dues sessions de 1r a 3r d'ESO amb cartolina: comptar vèrtexs, arestes i cares, raonar per què només hi ha cinc políedres regulars, descobrir els duals i entendre per què els daus de rol tenen 4, 6, 8, 12 i 20 cares.",
        "en": "One or two lessons for 1st to 3rd ESO with card: count vertices, edges and faces, reason why there are only five regular polyhedra, discover duals and see why role-playing dice have 4, 6, 8, 12 and 20 faces.",
    },
    "formula-euler": {
        "es": "Una sesión de 3.º o 4.º de ESO: comprobar V − A + C = 2 en prismas y pirámides, ver que no cambia al cortar una punta, contar el balón de fútbol, descubrir que un marco da 0 y, en bachillerato, demostrar que siempre hay 12 pentágonos.",
        "ca": "Una sessió de 3r o 4t d'ESO: comprovar V − A + C = 2 en prismes i piràmides, veure que no canvia en tallar una punta, comptar la pilota de futbol, descobrir que un marc dona 0 i, a batxillerat, demostrar que sempre hi ha 12 pentàgons.",
        "en": "One lesson for 3rd or 4th ESO: check V − E + F = 2 on prisms and pyramids, see that it does not change when a corner is cut off, count the football, find that a frame gives 0 and, in BTL, prove that there are always 12 pentagons.",
    },
    "reuleaux": {
        "es": "Una sesión de 2.º a 4.º de ESO con compás y cartulina: construir el triángulo de Reuleaux, medir su anchura, calcular su perímetro y su área, y entender las tapas de alcantarilla y las monedas británicas.",
        "ca": "Una sessió de 2n a 4t d'ESO amb compàs i cartolina: construir el triangle de Reuleaux, mesurar-ne l'amplada, calcular-ne el perímetre i l'àrea, i entendre les tapes de claveguera i les monedes britàniques.",
        "en": "One lesson for 2nd to 4th ESO with compasses and card: build the Reuleaux triangle, measure its width, work out its perimeter and area, and understand manhole covers and British coins.",
    },
    "mobius": {
        "es": "Una sesión de 1.º a 4.º de ESO con tiras de papel y tijeras: construir bandas con 0 a 3 medias vueltas, contar caras y bordes, apostar y cortar, y descubrir la regla de los impares.",
        "ca": "Una sessió de 1r a 4t d'ESO amb tires de paper i tisores: construir bandes amb 0 a 3 mitges voltes, comptar cares i vores, apostar i tallar, i descobrir la regla dels senars.",
        "en": "One lesson for 1st to 4th ESO with paper strips and scissors: make strips with 0 to 3 half-twists, count sides and edges, bet and cut, and discover the odd-number rule.",
    },
    "superficies-minimas": {
        "es": "Una o dos sesiones con jabón, alambre y pajitas: observar las películas en los armazones y las leyes de los 120°, calcular el camino más corto entre pueblos, comparar la esfera con el cubo y entender las celdas de las abejas.",
        "ca": "Una o dues sessions amb sabó, filferro i palletes: observar les pel·lícules a les armadures i les lleis dels 120°, calcular el camí més curt entre pobles, comparar l'esfera amb el cub i entendre les cel·les de les abelles.",
        "en": "One or two lessons with soap, wire and straws: watch the films on the frames and the 120° laws, work out the shortest road between villages, compare the sphere with the cube and understand honeycomb cells.",
    },
    "voladizo": {
        "es": "Una sesión con fichas de dominó o libros iguales: conseguir que el bloque de arriba quede fuera de la mesa, explicarlo con el centro de gravedad, completar la tabla de 1/(2n) y, en bachillerato, ver que la serie armónica no tiene límite.",
        "ca": "Una sessió amb fitxes de dòmino o llibres iguals: aconseguir que el bloc de dalt quedi fora de la taula, explicar-ho amb el centre de gravetat, completar la taula d'1/(2n) i, a batxillerat, veure que la sèrie harmònica no té límit.",
        "en": "One lesson with dominoes or identical books: get the top block beyond the table, explain it with the centre of gravity, fill in the 1/(2n) table and, in BTL, see that the harmonic series has no limit.",
    },
}
