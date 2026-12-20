"""Pràctiques d'aula de nombres (build_practiques.py): votacions, criptografia, dígits de
control, trucs de xifres i quadrats màgics. Cada funció torna (títol, cos HTML) per a un
idioma i per a la versió de l'alumne o la de solucions. Les dades (quocients, xifrats,
lletres del DNI…) es calculen aquí mateix perquè no hi hagi cap error de còpia."""
from collections import Counter

AB = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
URL = {"es": "alexreyes.es/docencia/juegos/", "ca": "alexreyes.es/ca/docencia/juegos/", "en": "alexreyes.es/en/docencia/juegos/"}


def _B():
    import build_practiques as B
    return B


def taula(capcal, files):
    th = "".join(f"<th>{c}</th>" for c in capcal)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in f) + "</tr>" for f in files)
    return f"<table><tr>{th}</tr>{tr}</table>"


def graella(files):
    """Quadrícula sense capçalera (quadrats màgics, lletres del DNI)."""
    return "<table>" + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in f) + "</tr>" for f in files) + "</table>"


def mil(n, lang):
    s = f"{n:,}"
    return s if lang == "en" else s.replace(",", "\u202f")


def cesar(s, k):
    return "".join(AB[(AB.index(c) + k) % 26] if c in AB else c for c in s)


# ─── Votacions ──────────────────────────────────────────────────────────────
VOTS = {"A": 41000, "B": 29000, "C": 17000, "D": 9000, "E": 4000}
ESCONS = 7


def dhondt():
    q = sorted(((v / d, p) for p, v in VOTS.items() for d in range(1, ESCONS + 1)), reverse=True)[:ESCONS]
    return {p: sum(1 for _, x in q if x == p) for p in VOTS}, min(v for v, _ in q)


TX_VOT = {
    "es": {"t": "Repartir escaños", "niv": "4.º de ESO y 1.º de bachillerato (CCSS) · una sesión · con la página proyectada: " + URL["es"] + "votaciones/",
           "intro": "Material: calculadora. En unas elecciones hay 100 000 votos válidos y 7 escaños. Los resultados son estos:",
           "part": "Partido", "vots": "Votos", "pc": "% de votos",
           "b1": "La ley D'Hondt", "e1": "La tabla de cocientes",
           "e1p": "Divide los votos de cada partido entre 1, 2, 3 y 4 (redondea a unidades). Después rodea los 7 cocientes más grandes: cada uno es un escaño.",
           "e1q": "¿Cuántos escaños tiene cada partido? ¿Cuál es el último cociente que entra?",
           "e1r": lambda e, u: f"A {e['A']}, B {e['B']}, C {e['C']}, D {e['D']} y E {e['E']}. El último cociente que entra es {u:,.0f} (A ÷ 4); el siguiente sería 9667 (B ÷ 3).".replace(",", "\u202f"),
           "e2": "¿Es proporcional?", "e2p": "Calcula qué porcentaje de los escaños tiene cada partido y compáralo con su porcentaje de votos. ¿A quién favorece el reparto?",
           "e2r": "A tiene el 41 % de los votos y 4 de 7 escaños, el 57 %. D, con el 9 %, no saca ninguno. D'Hondt favorece a los partidos grandes, sobre todo cuando hay pocos escaños.",
           "b2": "Otros métodos", "e3": "Restos mayores",
           "e3p": "La cuota es 100 000 ÷ 7 ≈ 14 286 votos por escaño. Divide los votos de cada partido entre la cuota: la parte entera son escaños seguros, y los escaños que faltan van a los restos (decimales) más grandes.",
           "e3r": "A 2,87 · B 2,03 · C 1,19 · D 0,63 · E 0,28. Seguros: 2 + 2 + 1 = 5. Los 2 que faltan van a los restos más grandes, A (0,87) y D (0,63): A 3, B 2, C 1, D 1. Es el mismo reparto que da Sainte-Laguë (divisores 1, 3, 5…).",
           "e4": "El umbral", "e4p": "Muchas leyes exigen un mínimo de votos para entrar en el reparto. ¿Cambia algo un umbral del 5 % con estos datos? ¿Y con restos mayores?",
           "e4r": "Con D'Hondt no cambia nada: E (4 %) no sacaba escaño. Con restos mayores tampoco: E no llegaba y D (9 %) supera el 5 %.",
           "b3": "Para pensar", "e5": "La paradoja de Condorcet",
           "e5p": "Tres opciones X, Y, Z. El 35 % de la clase prefiere X > Y > Z; el 33 %, Y > Z > X; el 32 %, Z > X > Y. ¿Qué opción gana si cada uno vota solo a su favorita? Ahora enfréntalas de dos en dos: ¿quién gana cada duelo? ¿Hay una opción que gane a todas? Pruébalo en la pestaña «Condorcet» de la página.",
           "e5r": "Votando a la favorita gana X (35 %). En duelos: X gana a Y 67–33, Y gana a Z 68–32 y Z gana a X 65–35. Es un ciclo: ninguna gana a todas. La preferencia del grupo no es transitiva aunque la de cada persona sí lo sea, y el resultado depende del método de votación."},
    "ca": {"t": "Repartir escons", "niv": "4t d'ESO i 1r de batxillerat (CCSS) · una sessió · amb la pàgina projectada: " + URL["ca"] + "votaciones/",
           "intro": "Material: calculadora. En unes eleccions hi ha 100 000 vots vàlids i 7 escons. Els resultats són aquests:",
           "part": "Partit", "vots": "Vots", "pc": "% de vots",
           "b1": "La llei D'Hondt", "e1": "La taula de quocients",
           "e1p": "Divideix els vots de cada partit entre 1, 2, 3 i 4 (arrodoneix a unitats). Després encercla els 7 quocients més grans: cadascun és un escó.",
           "e1q": "Quants escons té cada partit? Quin és l'últim quocient que entra?",
           "e1r": lambda e, u: f"A {e['A']}, B {e['B']}, C {e['C']}, D {e['D']} i E {e['E']}. L'últim quocient que entra és {u:,.0f} (A ÷ 4); el següent seria 9667 (B ÷ 3).".replace(",", "\u202f"),
           "e2": "És proporcional?", "e2p": "Calcula quin percentatge dels escons té cada partit i compara'l amb el seu percentatge de vots. A qui afavoreix el repartiment?",
           "e2r": "A té el 41 % dels vots i 4 de 7 escons, el 57 %. D, amb el 9 %, no en treu cap. D'Hondt afavoreix els partits grans, sobretot quan hi ha pocs escons.",
           "b2": "Altres mètodes", "e3": "Restes més grans",
           "e3p": "La quota és 100 000 ÷ 7 ≈ 14 286 vots per escó. Divideix els vots de cada partit entre la quota: la part entera són escons segurs, i els escons que falten van a les restes (decimals) més grans.",
           "e3r": "A 2,87 · B 2,03 · C 1,19 · D 0,63 · E 0,28. Segurs: 2 + 2 + 1 = 5. Els 2 que falten van a les restes més grans, A (0,87) i D (0,63): A 3, B 2, C 1, D 1. És el mateix repartiment que dona Sainte-Laguë (divisors 1, 3, 5…).",
           "e4": "El llindar", "e4p": "Moltes lleis exigeixen un mínim de vots per entrar al repartiment. Canvia res un llindar del 5 % amb aquestes dades? I amb restes més grans?",
           "e4r": "Amb D'Hondt no canvia res: E (4 %) no treia escó. Amb restes més grans tampoc: E no hi arribava i D (9 %) supera el 5 %.",
           "b3": "Per pensar", "e5": "La paradoxa de Condorcet",
           "e5p": "Tres opcions X, Y, Z. El 35 % de la classe prefereix X > Y > Z; el 33 %, Y > Z > X; el 32 %, Z > X > Y. Quina opció guanya si cadascú vota només la seva preferida? Ara enfronta-les de dues en dues: qui guanya cada duel? Hi ha una opció que guanyi totes les altres? Prova-ho a la pestanya «Condorcet» de la pàgina.",
           "e5r": "Votant la preferida guanya X (35 %). En duels: X guanya Y 67–33, Y guanya Z 68–32 i Z guanya X 65–35. És un cicle: cap no les guanya totes. La preferència del grup no és transitiva encara que la de cada persona sí que ho sigui, i el resultat depèn del mètode de votació."},
    "en": {"t": "Sharing out seats", "niv": "4th ESO and 1st BTL (social sciences) · one lesson · with the page on the board: " + URL["en"] + "votaciones/",
           "intro": "Materials: a calculator. In an election there are 100,000 valid votes and 7 seats. These are the results:",
           "part": "Party", "vots": "Votes", "pc": "% of votes",
           "b1": "The D'Hondt method", "e1": "The table of quotients",
           "e1p": "Divide each party's votes by 1, 2, 3 and 4 (round to whole numbers). Then circle the 7 largest quotients: each one is a seat.",
           "e1q": "How many seats does each party get? What is the last quotient that gets in?",
           "e1r": lambda e, u: f"A {e['A']}, B {e['B']}, C {e['C']}, D {e['D']} and E {e['E']}. The last quotient that gets in is {u:,.0f} (A ÷ 4); the next would be 9,667 (B ÷ 3).",
           "e2": "Is it proportional?", "e2p": "Work out what percentage of the seats each party has and compare it with its percentage of votes. Who does the method favour?",
           "e2r": "A has 41% of the votes and 4 of the 7 seats, 57%. D, with 9%, gets none. D'Hondt favours large parties, especially when there are few seats.",
           "b2": "Other methods", "e3": "Largest remainder",
           "e3p": "The quota is 100,000 ÷ 7 ≈ 14,286 votes per seat. Divide each party's votes by the quota: the whole part gives sure seats, and the seats left over go to the largest remainders (decimals).",
           "e3r": "A 2.87 · B 2.03 · C 1.19 · D 0.63 · E 0.28. Sure seats: 2 + 2 + 1 = 5. The 2 left go to the largest remainders, A (0.87) and D (0.63): A 3, B 2, C 1, D 1. Sainte-Laguë (divisors 1, 3, 5…) gives the same result.",
           "e4": "The threshold", "e4p": "Many electoral laws require a minimum share of the vote to take part in the allocation. Does a 5% threshold change anything with these data? And with largest remainder?",
           "e4r": "With D'Hondt nothing changes: E (4%) won no seat anyway. With largest remainder, nothing either: E did not get one and D (9%) is above 5%.",
           "b3": "To think about", "e5": "Condorcet's paradox",
           "e5p": "Three options X, Y, Z. 35% of the class prefers X > Y > Z; 33%, Y > Z > X; 32%, Z > X > Y. Which option wins if everyone votes only for their favourite? Now pit them against each other in pairs: who wins each duel? Is there one option that beats all the others? Try it on the «Condorcet» tab of the page.",
           "e5r": "Voting for the favourite, X wins (35%). In duels: X beats Y 67–33, Y beats Z 68–32 and Z beats X 65–35. It is a cycle: none beats all the others. The group's preference is not transitive even though each person's is, and the result depends on the voting method."},
}


def votaciones(lang, sol):
    B = _B(); t = TX_VOT[lang]; c = lambda v: B.cel(sol, v)
    esc, ult = dhondt()
    tot = sum(VOTS.values())
    dades = taula([t["part"], t["vots"], t["pc"]], [[f"<b>{p}</b>", mil(v, lang), f"{100 * v // tot}"] for p, v in VOTS.items()])
    q = sorted((v / d for v in VOTS.values() for d in range(1, ESCONS + 1)), reverse=True)[:ESCONS]

    def qc(v, d):
        x = v / d
        s = mil(round(x), lang)
        return c(f"<u>{s}</u>" if x in q else s)
    quoc = taula([t["part"], "÷ 1", "÷ 2", "÷ 3", "÷ 4", "Σ"],
                 [[f"<b>{p}</b>"] + [qc(v, d) for d in range(1, 5)] + [c(esc[p])] for p, v in VOTS.items()])
    cos = [
        f'<p class="intro">{t["intro"]}</p>{dades}',
        f'<h2>{t["b1"]}</h2>',
        B.ex(1, t["e1"], f'<p>{t["e1p"]}</p>{quoc}<p>{t["e1q"]}</p>' + B.resp(sol, t["e1r"](esc, ult))),
        B.ex(2, t["e2"], f'<p>{t["e2p"]}</p>' + B.resp(sol, t["e2r"], 3)),
        f'<h2>{t["b2"]}</h2>',
        B.ex(3, t["e3"], f'<p>{t["e3p"]}</p>' + B.resp(sol, t["e3r"], 4)),
        B.ex(4, t["e4"], f'<p>{t["e4p"]}</p>' + B.resp(sol, t["e4r"], 2)),
        f'<h2>{t["b3"]}</h2>',
        B.ex(5, t["e5"], f'<p>{t["e5p"]}</p>' + B.resp(sol, t["e5r"], 5)),
    ]
    return t["t"], B.cap(lang, t["t"], t["niv"], sol) + "".join(cos)


# ─── Criptografia ───────────────────────────────────────────────────────────
TEXT_FREQ = {
    "es": "EL CIFRADO DE CESAR ES MUY ANTIGUO. JULIO CESAR LO USABA PARA MANDAR ORDENES A SUS GENERALES. CADA LETRA SE CAMBIA POR LA QUE ESTA UNOS LUGARES MAS ADELANTE EN EL ALFABETO. PARECE SEGURO, PERO SE ROMPE CONTANDO LAS LETRAS QUE MAS SE REPITEN.",
    "ca": "EL XIFRATGE DE CESAR ES MOLT ANTIC. JULI CESAR EL FEIA SERVIR PER ENVIAR ORDRES ALS SEUS GENERALS. CADA LLETRA ES CANVIA PER LA QUE ESTA UNS LLOCS MES ENDAVANT A L ALFABET. SEMBLA SEGUR, PERO ES TRENCA COMPTANT LES LLETRES QUE ES REPETEIXEN MES.",
    "en": "THE CAESAR CIPHER IS VERY OLD. JULIUS CAESAR USED IT TO SEND ORDERS TO HIS GENERALS. EACH LETTER IS REPLACED BY THE ONE A FEW PLACES FURTHER ALONG THE ALPHABET. IT LOOKS SAFE, BUT IT BREAKS WHEN YOU COUNT THE LETTERS THAT APPEAR MOST OFTEN.",
}
MSG = {"es": ("LAS MATEMATICAS SON UN JUEGO", "NOS VEMOS EN EL PATIO"),
       "ca": ("LES MATEMATIQUES SON UN JOC", "ENS VEIEM AL PATI"),
       "en": ("MATHS IS A GAME", "SEE YOU IN THE PLAYGROUND")}
TX_CRIP = {
    "es": {"t": "Mensajes secretos", "niv": "1.º a 3.º de ESO · una sesión · con la página proyectada: " + URL["es"] + "criptografia/",
           "intro": "En el cifrado de César cada letra se cambia por la que está k lugares más adelante en el alfabeto (después de la Z se vuelve a la A). El número k es la clave. Usamos el alfabeto de 26 letras, sin Ñ ni acentos.",
           "abc": "Clave 3", "b1": "Cifrar y descifrar", "e1": "Cifrar",
           "e1p": "Cifra este mensaje con la clave 3:", "e2": "Descifrar", "e2p": "Este mensaje se ha cifrado con la clave 3. Descífralo:",
           "e3": "¿Cuántas claves hay?", "e3p": "¿Cuántas claves distintas tiene el cifrado de César? ¿Cuánto tardarías en probarlas todas si tardas un minuto en cada una?",
           "e3r": "25 claves útiles (la clave 26 deja el mensaje igual que la 0). En menos de media hora se prueban todas: por eso el cifrado de César no es seguro.",
           "b2": "Romperlo sin la clave", "e4": "Contar letras",
           "e4p": "Este texto está cifrado con una clave que no conoces. Debajo tienes las letras que más se repiten. En castellano la letra más frecuente es la E, y después la A. Deduce la clave y descifra la primera frase.",
           "frq": "Letras más frecuentes del mensaje cifrado", "let": "Letra", "vegades": "Veces",
           "e4r": lambda t: f"La L es la más frecuente, y la E se convierte en L si se avanzan 7 lugares: la clave es 7 (y la H es la A). Primera frase: {t.split('.')[0]}.",
           "b3": "Para pensar", "e5": "Cifrar dos veces",
           "e5p": "Cifras un mensaje con la clave 9 y el resultado lo vuelves a cifrar con la clave 20. ¿Con qué clave habrías obtenido lo mismo de una sola vez? ¿Es más seguro cifrar dos veces?",
           "e5r": "9 + 20 = 29, y como el alfabeto tiene 26 letras, 29 equivale a 3: es lo mismo que cifrar con la clave 3. No es más seguro: dos cifrados de César seguidos son otro cifrado de César (se suma «módulo 26»)."},
    "ca": {"t": "Missatges secrets", "niv": "1r a 3r d'ESO · una sessió · amb la pàgina projectada: " + URL["ca"] + "criptografia/",
           "intro": "En el xifratge de Cèsar cada lletra es canvia per la que és k llocs més endavant a l'alfabet (després de la Z es torna a l'A). El nombre k és la clau. Fem servir l'alfabet de 26 lletres, sense Ç ni accents.",
           "abc": "Clau 3", "b1": "Xifrar i desxifrar", "e1": "Xifrar",
           "e1p": "Xifra aquest missatge amb la clau 3:", "e2": "Desxifrar", "e2p": "Aquest missatge s'ha xifrat amb la clau 3. Desxifra'l:",
           "e3": "Quantes claus hi ha?", "e3p": "Quantes claus diferents té el xifratge de Cèsar? Quant trigaries a provar-les totes si tardes un minut en cadascuna?",
           "e3r": "25 claus útils (la clau 26 deixa el missatge igual que la 0). En menys de mitja hora es proven totes: per això el xifratge de Cèsar no és segur.",
           "b2": "Trencar-lo sense la clau", "e4": "Comptar lletres",
           "e4p": "Aquest text està xifrat amb una clau que no coneixes. A sota tens les lletres que més es repeteixen. En català la lletra més freqüent és la E, i després l'A. Dedueix la clau i desxifra la primera frase.",
           "frq": "Lletres més freqüents del missatge xifrat", "let": "Lletra", "vegades": "Vegades",
           "e4r": lambda t: f"La L és la més freqüent, i la E es converteix en L si s'avança 7 llocs: la clau és 7 (i la H és l'A). Primera frase: {t.split('.')[0]}.",
           "b3": "Per pensar", "e5": "Xifrar dues vegades",
           "e5p": "Xifres un missatge amb la clau 9 i el resultat el tornes a xifrar amb la clau 20. Amb quina clau hauries obtingut el mateix d'un sol cop? És més segur xifrar dues vegades?",
           "e5r": "9 + 20 = 29, i com que l'alfabet té 26 lletres, 29 equival a 3: és el mateix que xifrar amb la clau 3. No és més segur: dos xifratges de Cèsar seguits són un altre xifratge de Cèsar (se suma «mòdul 26»)."},
    "en": {"t": "Secret messages", "niv": "1st to 3rd ESO · one lesson · with the page on the board: " + URL["en"] + "criptografia/",
           "intro": "In the Caesar cipher each letter is replaced by the one k places further along the alphabet (after Z you go back to A). The number k is the key. We use the 26-letter alphabet.",
           "abc": "Key 3", "b1": "Encrypting and decrypting", "e1": "Encrypt",
           "e1p": "Encrypt this message with key 3:", "e2": "Decrypt", "e2p": "This message was encrypted with key 3. Decrypt it:",
           "e3": "How many keys are there?", "e3p": "How many different keys does the Caesar cipher have? How long would it take you to try them all if each one takes a minute?",
           "e3r": "25 useful keys (key 26 leaves the message the same as key 0). You can try them all in under half an hour: that is why the Caesar cipher is not safe.",
           "b2": "Breaking it without the key", "e4": "Counting letters",
           "e4p": "This text was encrypted with a key you do not know. Below are the letters that appear most often. In English the most common letter is E, followed by T and A. Work out the key and decrypt the first sentence.",
           "frq": "Most common letters in the encrypted message", "let": "Letter", "vegades": "Times",
           "e4r": lambda t: f"L is the most common, and E turns into L if you move 7 places: the key is 7 (A is T and H is A). First sentence: {t.split('.')[0]}.",
           "b3": "To think about", "e5": "Encrypting twice",
           "e5p": "You encrypt a message with key 9 and then encrypt the result again with key 20. Which single key would have given the same result? Is encrypting twice safer?",
           "e5r": "9 + 20 = 29, and since the alphabet has 26 letters, 29 is the same as 3: it is the same as encrypting with key 3. It is not safer: two Caesar ciphers in a row are just another Caesar cipher (keys add «modulo 26»)."},
}


def criptografia(lang, sol):
    B = _B(); t = TX_CRIP[lang]
    abc = graella([[f"<b>{x}</b>" for x in AB[:13]], [cesar(x, 3) for x in AB[:13]], [f"<b>{x}</b>" for x in AB[13:]], [cesar(x, 3) for x in AB[13:]]])
    m1, m2 = MSG[lang]
    xif = cesar(TEXT_FREQ[lang], 7)
    top = Counter(x for x in xif if x in AB).most_common(5)
    frq = taula([t["let"]] + [x for x, _ in top], [[t["vegades"]] + [str(n) for _, n in top]])
    cos = [
        f'<p class="intro">{t["intro"]}</p><p><b>{t["abc"]}</b></p>{abc}',
        f'<h2>{t["b1"]}</h2>',
        B.ex(1, t["e1"], f'<p>{t["e1p"]} <b>{m1}</b></p>' + B.resp(sol, cesar(m1, 3), 1)),
        B.ex(2, t["e2"], f'<p>{t["e2p"]} <b>{cesar(m2, 3)}</b></p>' + B.resp(sol, m2, 1)),
        B.ex(3, t["e3"], f'<p>{t["e3p"]}</p>' + B.resp(sol, t["e3r"], 2)),
        f'<h2>{t["b2"]}</h2>',
        B.ex(4, t["e4"], f'<p>{t["e4p"]}</p><p style="font-family:Courier,monospace;font-size:10pt;letter-spacing:0.04em">{xif}</p><p>{t["frq"]}:</p>{frq}' + B.resp(sol, t["e4r"](TEXT_FREQ[lang]), 3)),
        f'<h2>{t["b3"]}</h2>',
        B.ex(5, t["e5"], f'<p>{t["e5p"]}</p>' + B.resp(sol, t["e5r"], 3)),
    ]
    return t["t"], B.cap(lang, t["t"], t["niv"], sol) + "".join(cos)


# ─── Dígits de control ──────────────────────────────────────────────────────
LLETRES = "TRWAGMYFPDXBNJZSQVHLCKE"
DNIS = [12345678, 23456789, 50000000]


def suma_isbn(d):
    return sum(int(x) * (3 if i % 2 else 1) for i, x in enumerate(d[:12]))


TX_CTRL = {
    "es": {"t": "Dígitos de control", "niv": "2.º a 4.º de ESO · una sesión · con la página proyectada: " + URL["es"] + "digitos-control/",
           "intro": "Material: calculadora. Muchos números llevan al final una letra o unas cifras que no aportan información: sirven para detectar errores al copiarlos. Todos los números de esta ficha son inventados.",
           "b1": "La letra del DNI", "e1": "Calcular la letra",
           "e1p": "La letra del DNI es el resto de dividir el número entre 23, cambiado por la letra de esta tabla. Completa la tabla de abajo.",
           "rest": "Resto", "lletra": "Letra", "dni": "Número",
           "e2": "¿Detecta el error?", "e2p": "Alguien copia 12345679 en lugar de 12345678 (un error en la última cifra). ¿Qué letra le saldría? ¿Se nota el error? ¿Y si escribe 21345678 (las dos primeras cifras cambiadas de orden)?",
           "e2r": "12345679 da resto 15, letra S, en lugar de Z: se detecta. 21345678 da resto 22, letra E: también se detecta. Con 23, que es primo y mayor que 10, cualquier cambio de una cifra cambia la letra.",
           "b2": "El ISBN de los libros", "e3": "El último dígito",
           "e3p": "En el ISBN de 13 cifras se multiplican las 12 primeras, alternando, por 1 y por 3, y se suman. El dígito de control es lo que falta para llegar a la siguiente decena (0 si ya es múltiplo de 10). Calcula el dígito de control:",
           "suma": "Suma", "ctrl": "Dígito de control",
           "e4": "Un error que se escapa", "e4p": "El ISBN 9780306406157 es correcto. Si se intercambian las cifras 6 y 1 (posiciones 10 y 11) queda 9780306406517. ¿Se detecta? ¿Por qué? Prueba en la página con «Intercambiar dos seguidas».",
           "e4r": "No se detecta: una cifra pasa de pesar 1 a pesar 3 y la otra al revés, así que la suma cambia en 2 × (6 − 1) = 10, y un cambio de 10 no se ve en la última cifra. Pasa siempre que las dos cifras se diferencian en 5.",
           "b3": "Para pensar", "e5": "¿Por qué 23 y 97?",
           "e5p": "El DNI usa el resto entre 23 y el IBAN de las cuentas bancarias, el resto entre 97. ¿Por qué no usar el resto entre 10 o entre 100, que es mucho más fácil?",
           "e5r": "El resto entre 10 o 100 solo depende de las últimas cifras: un error en las primeras no cambiaría nada. 23 y 97 son primos: un cambio en cualquier cifra, o el intercambio de dos seguidas, cambia el resto. El 97 es el primo más grande de dos cifras, así que caben todos los restos en los dos dígitos del IBAN."},
    "ca": {"t": "Dígits de control", "niv": "2n a 4t d'ESO · una sessió · amb la pàgina projectada: " + URL["ca"] + "digitos-control/",
           "intro": "Material: calculadora. Molts números porten al final una lletra o unes xifres que no aporten informació: serveixen per detectar errors en copiar-los. Tots els números d'aquesta fitxa són inventats.",
           "b1": "La lletra del DNI", "e1": "Calcular la lletra",
           "e1p": "La lletra del DNI és el residu de dividir el número entre 23, canviat per la lletra d'aquesta taula. Completa la taula de sota.",
           "rest": "Residu", "lletra": "Lletra", "dni": "Número",
           "e2": "Detecta l'error?", "e2p": "Algú copia 12345679 en lloc de 12345678 (un error a l'última xifra). Quina lletra li sortiria? Es nota l'error? I si escriu 21345678 (les dues primeres xifres canviades d'ordre)?",
           "e2r": "12345679 dona residu 15, lletra S, en lloc de Z: es detecta. 21345678 dona residu 22, lletra E: també es detecta. Amb 23, que és primer i més gran que 10, qualsevol canvi d'una xifra canvia la lletra.",
           "b2": "L'ISBN dels llibres", "e3": "L'últim dígit",
           "e3p": "A l'ISBN de 13 xifres es multipliquen les 12 primeres, alternant, per 1 i per 3, i se sumen. El dígit de control és el que falta per arribar a la desena següent (0 si ja és múltiple de 10). Calcula el dígit de control:",
           "suma": "Suma", "ctrl": "Dígit de control",
           "e4": "Un error que s'escapa", "e4p": "L'ISBN 9780306406157 és correcte. Si s'intercanvien les xifres 6 i 1 (posicions 10 i 11) queda 9780306406517. Es detecta? Per què? Prova-ho a la pàgina amb «Intercanviar-ne dues de seguides».",
           "e4r": "No es detecta: una xifra passa de pesar 1 a pesar 3 i l'altra al revés, així que la suma canvia en 2 × (6 − 1) = 10, i un canvi de 10 no es veu a l'última xifra. Passa sempre que les dues xifres es diferencien en 5.",
           "b3": "Per pensar", "e5": "Per què 23 i 97?",
           "e5p": "El DNI fa servir el residu entre 23 i l'IBAN dels comptes bancaris, el residu entre 97. Per què no fer servir el residu entre 10 o entre 100, que és molt més fàcil?",
           "e5r": "El residu entre 10 o 100 només depèn de les últimes xifres: un error a les primeres no canviaria res. 23 i 97 són primers: un canvi a qualsevol xifra, o l'intercanvi de dues de seguides, canvia el residu. El 97 és el primer més gran de dues xifres, així que tots els residus caben als dos dígits de l'IBAN."},
    "en": {"t": "Check digits", "niv": "2nd to 4th ESO · one lesson · with the page on the board: " + URL["en"] + "digitos-control/",
           "intro": "Materials: a calculator. Many numbers end with a letter or a few digits that carry no information: they are there to catch copying mistakes. Every number on this sheet is made up.",
           "b1": "The letter of the Spanish ID card (DNI)", "e1": "Working out the letter",
           "e1p": "The DNI letter is the remainder when the number is divided by 23, swapped for the letter in this table. Fill in the table below.",
           "rest": "Remainder", "lletra": "Letter", "dni": "Number",
           "e2": "Does it catch the mistake?", "e2p": "Someone copies 12345679 instead of 12345678 (a mistake in the last digit). Which letter would they get? Is the mistake noticed? And if they write 21345678 (the first two digits swapped)?",
           "e2r": "12345679 leaves remainder 15, letter S, instead of Z: it is caught. 21345678 leaves remainder 22, letter E: also caught. With 23, which is prime and larger than 10, changing any single digit changes the letter.",
           "b2": "The ISBN of books", "e3": "The last digit",
           "e3p": "In a 13-digit ISBN, the first 12 digits are multiplied alternately by 1 and by 3 and added up. The check digit is what is needed to reach the next multiple of 10 (0 if it already is one). Work out the check digit:",
           "suma": "Sum", "ctrl": "Check digit",
           "e4": "A mistake that slips through", "e4p": "The ISBN 9780306406157 is correct. If the digits 6 and 1 (positions 10 and 11) are swapped it becomes 9780306406517. Is it caught? Why? Try it on the page with «Swap two neighbours».",
           "e4r": "It is not caught: one digit goes from weight 1 to weight 3 and the other the other way round, so the sum changes by 2 × (6 − 1) = 10, and a change of 10 does not show in the last digit. It happens whenever the two digits differ by 5.",
           "b3": "To think about", "e5": "Why 23 and 97?",
           "e5p": "The DNI uses the remainder on division by 23, and the IBAN of bank accounts the remainder on division by 97. Why not use the remainder on division by 10 or 100, which is much easier?",
           "e5r": "The remainder on division by 10 or 100 depends only on the last digits: a mistake in the first ones would change nothing. 23 and 97 are prime: changing any digit, or swapping two neighbours, changes the remainder. 97 is the largest two-digit prime, so every remainder fits in the two check digits of the IBAN."},
}


def digitos(lang, sol):
    B = _B(); t = TX_CTRL[lang]; c = lambda v: B.cel(sol, v)
    lt = graella([[f"<b>{t['rest']}</b>"] + [str(i) for i in range(12)], [f"<b>{t['lletra']}</b>"] + list(LLETRES[:12]),
                  [f"<b>{t['rest']}</b>"] + [str(i) for i in range(12, 23)] + [""], [f"<b>{t['lletra']}</b>"] + list(LLETRES[12:]) + [""]])
    dni = taula([t["dni"], t["rest"], t["lletra"]], [[str(n), c(n % 23), c(LLETRES[n % 23])] for n in DNIS])
    isbn = taula(["ISBN", t["suma"], t["ctrl"]],
                 [[f"{d} _", c(suma_isbn(d)), c((10 - suma_isbn(d) % 10) % 10)] for d in ("978030640615", "978316148410", "978849804574")])
    cos = [
        f'<p class="intro">{t["intro"]}</p>',
        f'<h2>{t["b1"]}</h2>',
        B.ex(1, t["e1"], f'<p>{t["e1p"]}</p>{lt}{dni}'),
        B.ex(2, t["e2"], f'<p>{t["e2p"]}</p>' + B.resp(sol, t["e2r"], 3)),
        f'<h2>{t["b2"]}</h2>',
        B.ex(3, t["e3"], f'<p>{t["e3p"]}</p>{isbn}'),
        B.ex(4, t["e4"], f'<p>{t["e4p"]}</p>' + B.resp(sol, t["e4r"], 3)),
        f'<h2>{t["b3"]}</h2>',
        B.ex(5, t["e5"], f'<p>{t["e5p"]}</p>' + B.resp(sol, t["e5r"], 4)),
    ]
    return t["t"], B.cap(lang, t["t"], t["niv"], sol) + "".join(cos)


# ─── Trucs de xifres ────────────────────────────────────────────────────────
TX_TRUC = {
    "es": {"t": "Trucos con cifras", "niv": "1.º a 3.º de ESO · una sesión · con la página proyectada: " + URL["es"] + "trucos-cifras/",
           "intro": "Cada truco parece magia y tiene una explicación con álgebra. Primero hazlo, después intenta descubrir por qué funciona.",
           "b1": "El número 1089", "e1": "Hazlo tres veces",
           "e1p": "Escribe un número de tres cifras con la primera y la última distintas (por ejemplo 732). Dale la vuelta (237) y resta el pequeño del grande (495). Dale la vuelta al resultado (594) y súmalos. Hazlo con tres números diferentes.",
           "num": "Número", "rev": "Al revés", "res": "Resta", "sum": "Resta + su vuelta",
           "e1r": "Siempre sale 1089 (si la resta tiene dos cifras, se escribe con un 0 delante: 099).",
           "e2": "¿Por qué?", "e2p": "Escribe el número como 100a + 10b + c. Calcula la resta con el número al revés. ¿Qué resultados puede dar?",
           "e2r": "(100a + 10b + c) − (100c + 10b + a) = 99(a − c): sale 99, 198, 297, … o 891. En todos, la cifra del medio es 9 y las otras dos suman 9, y por eso cada uno más su vuelta da 1089.",
           "b2": "Adivinar números", "e3": "Piensa un número",
           "e3p": "Piensa un número, multiplícalo por 2, súmale 10, divide entre 2 y réstale el número que habías pensado. ¿Qué te sale? Explícalo llamando x al número.",
           "e3r": "Siempre 5: (2x + 10) ÷ 2 − x = x + 5 − x = 5.",
           "e4": "Las cartas binarias", "e4p": "En la página hay 6 cartas que empiezan por 1, 2, 4, 8, 16 y 32. Si alguien te dice en qué cartas está su número, lo adivinas sumando los primeros números de esas cartas. ¿En qué cartas está el 45? ¿Y el 27? ¿Por qué ningún número del 1 al 63 está repetido?",
           "e4r": "45 = 32 + 8 + 4 + 1: cartas del 32, el 8, el 4 y el 1. 27 = 16 + 8 + 2 + 1. Cada número se escribe de una sola manera como suma de potencias de 2 distintas: es su escritura en binario (45 = 101101).",
           "b3": "Para pensar", "e5": "El número 142857",
           "e5p": "Multiplica 142857 por 2, 3, 4, 5 y 6. ¿Qué observas? ¿Y si lo multiplicas por 7? Calcula 1 ÷ 7 con la calculadora.",
           "e5r": "142857 × 2 = 285714, × 3 = 428571, × 4 = 571428, × 5 = 714285, × 6 = 857142: siempre las mismas cifras, giradas. × 7 = 999999. Es porque 1/7 = 0,142857142857…, con un periodo de 6 cifras."},
    "ca": {"t": "Trucs amb xifres", "niv": "1r a 3r d'ESO · una sessió · amb la pàgina projectada: " + URL["ca"] + "trucos-cifras/",
           "intro": "Cada truc sembla màgia i té una explicació amb àlgebra. Primer fes-lo, després intenta descobrir per què funciona.",
           "b1": "El nombre 1089", "e1": "Fes-ho tres vegades",
           "e1p": "Escriu un nombre de tres xifres amb la primera i l'última diferents (per exemple 732). Gira'l (237) i resta el petit del gran (495). Gira el resultat (594) i suma'ls. Fes-ho amb tres nombres diferents.",
           "num": "Nombre", "rev": "Girat", "res": "Resta", "sum": "Resta + girada",
           "e1r": "Sempre surt 1089 (si la resta té dues xifres, s'escriu amb un 0 davant: 099).",
           "e2": "Per què?", "e2p": "Escriu el nombre com 100a + 10b + c. Calcula la resta amb el nombre girat. Quins resultats pot donar?",
           "e2r": "(100a + 10b + c) − (100c + 10b + a) = 99(a − c): surt 99, 198, 297, … o 891. En tots, la xifra del mig és 9 i les altres dues sumen 9, i per això cadascun més el seu girat dona 1089.",
           "b2": "Endevinar nombres", "e3": "Pensa un nombre",
           "e3p": "Pensa un nombre, multiplica'l per 2, suma-hi 10, divideix entre 2 i resta-hi el nombre que havies pensat. Què et surt? Explica-ho anomenant x el nombre.",
           "e3r": "Sempre 5: (2x + 10) ÷ 2 − x = x + 5 − x = 5.",
           "e4": "Les cartes binàries", "e4p": "A la pàgina hi ha 6 cartes que comencen per 1, 2, 4, 8, 16 i 32. Si algú et diu en quines cartes és el seu nombre, l'endevines sumant els primers nombres d'aquestes cartes. En quines cartes és el 45? I el 27? Per què cap nombre de l'1 al 63 no es repeteix?",
           "e4r": "45 = 32 + 8 + 4 + 1: cartes del 32, el 8, el 4 i l'1. 27 = 16 + 8 + 2 + 1. Cada nombre s'escriu d'una sola manera com a suma de potències de 2 diferents: és la seva escriptura en binari (45 = 101101).",
           "b3": "Per pensar", "e5": "El nombre 142857",
           "e5p": "Multiplica 142857 per 2, 3, 4, 5 i 6. Què hi observes? I si el multipliques per 7? Calcula 1 ÷ 7 amb la calculadora.",
           "e5r": "142857 × 2 = 285714, × 3 = 428571, × 4 = 571428, × 5 = 714285, × 6 = 857142: sempre les mateixes xifres, girades. × 7 = 999999. És perquè 1/7 = 0,142857142857…, amb un període de 6 xifres."},
    "en": {"t": "Number tricks", "niv": "1st to 3rd ESO · one lesson · with the page on the board: " + URL["en"] + "trucos-cifras/",
           "intro": "Each trick looks like magic and has an algebraic explanation. Do it first, then try to find out why it works.",
           "b1": "The number 1089", "e1": "Do it three times",
           "e1p": "Write a three-digit number whose first and last digits are different (for example 732). Reverse it (237) and subtract the smaller from the larger (495). Reverse the result (594) and add the two. Do it with three different numbers.",
           "num": "Number", "rev": "Reversed", "res": "Difference", "sum": "Difference + reversed",
           "e1r": "It is always 1089 (if the difference has two digits, write it with a leading 0: 099).",
           "e2": "Why?", "e2p": "Write the number as 100a + 10b + c. Work out the difference with the reversed number. What results can it give?",
           "e2r": "(100a + 10b + c) − (100c + 10b + a) = 99(a − c): you get 99, 198, 297, … or 891. In each one the middle digit is 9 and the other two add up to 9, which is why each one plus its reverse gives 1089.",
           "b2": "Guessing numbers", "e3": "Think of a number",
           "e3p": "Think of a number, multiply it by 2, add 10, divide by 2 and subtract the number you first thought of. What do you get? Explain it by calling the number x.",
           "e3r": "Always 5: (2x + 10) ÷ 2 − x = x + 5 − x = 5.",
           "e4": "The binary cards", "e4p": "On the page there are 6 cards that start with 1, 2, 4, 8, 16 and 32. If someone tells you which cards their number is on, you guess it by adding the first numbers of those cards. Which cards is 45 on? And 27? Why does no number from 1 to 63 come out twice?",
           "e4r": "45 = 32 + 8 + 4 + 1: the cards for 32, 8, 4 and 1. 27 = 16 + 8 + 2 + 1. Each number can be written in only one way as a sum of different powers of 2: that is how it is written in binary (45 = 101101).",
           "b3": "To think about", "e5": "The number 142857",
           "e5p": "Multiply 142857 by 2, 3, 4, 5 and 6. What do you notice? And if you multiply it by 7? Work out 1 ÷ 7 on a calculator.",
           "e5r": "142857 × 2 = 285714, × 3 = 428571, × 4 = 571428, × 5 = 714285, × 6 = 857142: always the same digits, rotated. × 7 = 999999. It is because 1/7 = 0.142857142857…, which repeats every 6 digits."},
}


def trucos(lang, sol):
    B = _B(); t = TX_TRUC[lang]
    files = [["732", "237", "495", "495 + 594 = 1089"]] + [["", "", "", ""] for _ in range(3)]
    tab = taula([t["num"], t["rev"], t["res"], t["sum"]], files)
    cos = [
        f'<p class="intro">{t["intro"]}</p>',
        f'<h2>{t["b1"]}</h2>',
        B.ex(1, t["e1"], f'<p>{t["e1p"]}</p>{tab}' + B.resp(sol, t["e1r"], 0)),
        B.ex(2, t["e2"], f'<p>{t["e2p"]}</p>' + B.resp(sol, t["e2r"], 4)),
        f'<h2>{t["b2"]}</h2>',
        B.ex(3, t["e3"], f'<p>{t["e3p"]}</p>' + B.resp(sol, t["e3r"], 2)),
        B.ex(4, t["e4"], f'<p>{t["e4p"]}</p>' + B.resp(sol, t["e4r"], 3)),
        f'<h2>{t["b3"]}</h2>',
        B.ex(5, t["e5"], f'<p>{t["e5p"]}</p>' + B.resp(sol, t["e5r"], 4)),
    ]
    return t["t"], B.cap(lang, t["t"], t["niv"], sol) + "".join(cos)


# ─── Quadrats màgics ────────────────────────────────────────────────────────
LOSHU = [[8, 1, 6], [3, 5, 7], [4, 9, 2]]
DURER = [[16, 3, 2, 13], [5, 10, 11, 8], [9, 6, 7, 12], [4, 15, 14, 1]]
SAGRADA = [[1, 14, 14, 4], [11, 7, 6, 9], [8, 10, 10, 5], [13, 2, 3, 15]]
SIAMES = [[17, 24, 1, 8, 15], [23, 5, 7, 14, 16], [4, 6, 13, 20, 22], [10, 12, 19, 21, 3], [11, 18, 25, 2, 9]]


def es_magic(q):
    n = len(q); s = sum(q[0])
    return all(sum(f) == s for f in q) and all(sum(q[i][j] for i in range(n)) == s for j in range(n)) \
        and sum(q[i][i] for i in range(n)) == s and sum(q[i][n - 1 - i] for i in range(n)) == s


assert es_magic(LOSHU) and es_magic(DURER) and es_magic(SAGRADA) and es_magic(SIAMES)

TX_MAG = {
    "es": {"t": "Cuadrados mágicos", "niv": "1.º y 2.º de ESO · una sesión · con la página proyectada: " + URL["es"] + "cuadrados-magicos/",
           "intro": "En un cuadrado mágico todas las filas, todas las columnas y las dos diagonales suman lo mismo: es la constante mágica.",
           "b1": "El 3 × 3", "e1": "La constante", "e1p": "Un cuadrado 3 × 3 usa los números del 1 al 9 una vez cada uno. ¿Cuánto suman los nueve? ¿Cuánto tiene que sumar cada fila?",
           "e1r": "1 + 2 + … + 9 = 45. Las tres filas se reparten el total: cada una suma 45 ÷ 3 = 15.",
           "e2": "Complétalo", "e2p": "Completa este cuadrado mágico. Después explica por qué el centro tiene que ser el 5.",
           "e2r": "Las cuatro rectas que pasan por el centro (fila y columna del medio y las dos diagonales) suman 4 × 15 = 60 y usan todos los números una vez, salvo el centro, que se cuenta cuatro veces: 45 + 3 × centro = 60, centro = 5. Es el cuadrado Lo Shu, de la antigua China.",
           "b2": "Cuadrados famosos", "e3": "El cuadrado de Durero",
           "e3p": "Durero lo puso en su grabado «Melancolía I». Comprueba la constante. Busca más grupos de cuatro casillas que sumen lo mismo. ¿Qué año escondió en la última fila?",
           "e3r": "La constante es 34. También suman 34 las cuatro esquinas, los cuatro cuadrados 2 × 2 de las esquinas y el del centro. En la última fila, 15 y 14 forman 1514, el año del grabado.",
           "e4": "El de la Sagrada Familia",
           "e4p": "Este cuadrado está en la fachada de la Pasión de la Sagrada Familia. ¿Cuál es su constante? ¿Qué números se repiten y cuáles faltan? ¿Es un cuadrado mágico «de verdad»?",
           "e4r": "Suma 33. Se repiten el 10 y el 14, y faltan el 12 y el 16. No es un cuadrado mágico normal, porque no usa los números del 1 al 16; se cambiaron para que sumara 33 y no 34.",
           "b3": "Para construir", "e5": "El método siamés",
           "e5p": "Para un 5 × 5: pon el 1 en el centro de la fila de arriba. Cada número siguiente va una casilla arriba y a la derecha; si sales por arriba, entras por abajo, y si sales por la derecha, entras por la izquierda. Si la casilla ya está ocupada, pon el número justo debajo del anterior. Complétalo hasta el 25. ¿Cuál es la constante?",
           "e5r": "La constante es 65 = (1 + 2 + … + 25) ÷ 5 = 325 ÷ 5. En general, un cuadrado n × n con los números del 1 al n² suma n(n² + 1)/2: 15, 34, 65, 111…"},
    "ca": {"t": "Quadrats màgics", "niv": "1r i 2n d'ESO · una sessió · amb la pàgina projectada: " + URL["ca"] + "cuadrados-magicos/",
           "intro": "En un quadrat màgic totes les files, totes les columnes i les dues diagonals sumen el mateix: és la constant màgica.",
           "b1": "El 3 × 3", "e1": "La constant", "e1p": "Un quadrat 3 × 3 fa servir els nombres de l'1 al 9 una vegada cadascun. Quant sumen tots nou? Quant ha de sumar cada fila?",
           "e1r": "1 + 2 + … + 9 = 45. Les tres files es reparteixen el total: cadascuna suma 45 ÷ 3 = 15.",
           "e2": "Completa'l", "e2p": "Completa aquest quadrat màgic. Després explica per què el centre ha de ser el 5.",
           "e2r": "Les quatre rectes que passen pel centre (fila i columna del mig i les dues diagonals) sumen 4 × 15 = 60 i fan servir tots els nombres una vegada, llevat del centre, que es compta quatre vegades: 45 + 3 × centre = 60, centre = 5. És el quadrat Lo Shu, de l'antiga Xina.",
           "b2": "Quadrats famosos", "e3": "El quadrat de Dürer",
           "e3p": "Dürer el va posar al seu gravat «Melancolia I». Comprova la constant. Busca més grups de quatre caselles que sumin el mateix. Quin any va amagar a l'última fila?",
           "e3r": "La constant és 34. També sumen 34 les quatre cantonades, els quatre quadrats 2 × 2 de les cantonades i el del centre. A l'última fila, 15 i 14 formen 1514, l'any del gravat.",
           "e4": "El de la Sagrada Família",
           "e4p": "Aquest quadrat és a la façana de la Passió de la Sagrada Família. Quina és la seva constant? Quins nombres es repeteixen i quins falten? És un quadrat màgic «de debò»?",
           "e4r": "Suma 33. Es repeteixen el 10 i el 14, i falten el 12 i el 16. No és un quadrat màgic normal, perquè no fa servir els nombres de l'1 al 16; es van canviar perquè sumés 33 i no 34.",
           "b3": "Per construir", "e5": "El mètode siamès",
           "e5p": "Per a un 5 × 5: posa l'1 al centre de la fila de dalt. Cada nombre següent va una casella amunt i a la dreta; si surts per dalt, entres per baix, i si surts per la dreta, entres per l'esquerra. Si la casella ja és ocupada, posa el nombre just a sota de l'anterior. Completa'l fins al 25. Quina és la constant?",
           "e5r": "La constant és 65 = (1 + 2 + … + 25) ÷ 5 = 325 ÷ 5. En general, un quadrat n × n amb els nombres de l'1 a n² suma n(n² + 1)/2: 15, 34, 65, 111…"},
    "en": {"t": "Magic squares", "niv": "1st and 2nd ESO · one lesson · with the page on the board: " + URL["en"] + "cuadrados-magicos/",
           "intro": "In a magic square every row, every column and both diagonals add up to the same number: the magic constant.",
           "b1": "The 3 × 3", "e1": "The constant", "e1p": "A 3 × 3 square uses the numbers 1 to 9 once each. What do all nine add up to? What must each row add up to?",
           "e1r": "1 + 2 + … + 9 = 45. The three rows share the total: each one adds up to 45 ÷ 3 = 15.",
           "e2": "Complete it", "e2p": "Complete this magic square. Then explain why the centre has to be 5.",
           "e2r": "The four lines through the centre (middle row, middle column and both diagonals) add up to 4 × 15 = 60 and use every number once, except the centre, which is counted four times: 45 + 3 × centre = 60, so centre = 5. It is the Lo Shu square from ancient China.",
           "b2": "Famous squares", "e3": "Dürer's square",
           "e3p": "Dürer put it in his engraving «Melencolia I». Check the constant. Look for more groups of four cells with the same sum. Which year did he hide in the bottom row?",
           "e3r": "The constant is 34. The four corners, the four 2 × 2 corner squares and the central one also add up to 34. In the bottom row, 15 and 14 make 1514, the year of the engraving.",
           "e4": "The Sagrada Família square",
           "e4p": "This square is on the Passion façade of the Sagrada Família in Barcelona. What is its constant? Which numbers are repeated and which are missing? Is it a «real» magic square?",
           "e4r": "It adds up to 33. 10 and 14 are repeated, and 12 and 16 are missing. It is not a normal magic square, because it does not use the numbers 1 to 16; they were changed so that it would add up to 33 instead of 34.",
           "b3": "To build", "e5": "The Siamese method",
           "e5p": "For a 5 × 5: put 1 in the middle of the top row. Each next number goes one cell up and one to the right; if you leave at the top, come back in at the bottom, and if you leave on the right, come back in on the left. If the cell is already taken, put the number just below the previous one. Fill it in up to 25. What is the constant?",
           "e5r": "The constant is 65 = (1 + 2 + … + 25) ÷ 5 = 325 ÷ 5. In general, an n × n square with the numbers 1 to n² adds up to n(n² + 1)/2: 15, 34, 65, 111…"},
}


def cuadrados(lang, sol):
    B = _B(); t = TX_MAG[lang]; c = lambda v: B.cel(sol, v)
    loshu_mostra = {(0, 0), (1, 2), (2, 1)}
    loshu = graella([[str(v) if (i, j) in loshu_mostra else c(v) for j, v in enumerate(f)] for i, f in enumerate(LOSHU)])
    siam_mostra = {1, 2, 3}
    siam = graella([[str(v) if v in siam_mostra else c(v) for v in f] for f in SIAMES])
    durer = graella([[str(v) for v in f] for f in DURER])
    sagr = graella([[str(v) for v in f] for f in SAGRADA])
    cos = [
        f'<p class="intro">{t["intro"]}</p>',
        f'<h2>{t["b1"]}</h2>',
        B.ex(1, t["e1"], f'<p>{t["e1p"]}</p>' + B.resp(sol, t["e1r"], 2)),
        B.ex(2, t["e2"], f'<p>{t["e2p"]}</p>{loshu}' + B.resp(sol, t["e2r"], 3)),
        f'<h2>{t["b2"]}</h2>',
        B.ex(3, t["e3"], f'<p>{t["e3p"]}</p>{durer}' + B.resp(sol, t["e3r"], 3)),
        B.ex(4, t["e4"], f'<p>{t["e4p"]}</p>{sagr}' + B.resp(sol, t["e4r"], 3)),
        f'<h2>{t["b3"]}</h2>',
        B.ex(5, t["e5"], f'<p>{t["e5p"]}</p>{siam}' + B.resp(sol, t["e5r"], 1)),
    ]
    return t["t"], B.cap(lang, t["t"], t["niv"], sol) + "".join(cos)


PRACTIQUES = {"votaciones": votaciones, "criptografia": criptografia, "digitos-control": digitos,
              "trucos-cifras": trucos, "cuadrados-magicos": cuadrados}

CLASSE = {
    "votaciones": {
        "es": "Una sesión de 4.º de ESO o 1.º de bachillerato de CCSS: repartir 7 escaños con la tabla de cocientes de D'Hondt, compararlo con los restos mayores y el umbral, y descubrir con la paradoja de Condorcet que el resultado depende del método.",
        "ca": "Una sessió de 4t d'ESO o 1r de batxillerat de CCSS: repartir 7 escons amb la taula de quocients de D'Hondt, comparar-ho amb les restes més grans i el llindar, i descobrir amb la paradoxa de Condorcet que el resultat depèn del mètode.",
        "en": "One lesson for 4th ESO or 1st BTL social sciences: share out 7 seats with D'Hondt's table of quotients, compare it with largest remainder and the threshold, and discover through Condorcet's paradox that the result depends on the method.",
    },
    "criptografia": {
        "es": "Una sesión de 1.º a 3.º de ESO: cifrar y descifrar con César, contar las claves, romper un mensaje contando letras y ver que cifrar dos veces es sumar módulo 26.",
        "ca": "Una sessió de 1r a 3r d'ESO: xifrar i desxifrar amb Cèsar, comptar les claus, trencar un missatge comptant lletres i veure que xifrar dues vegades és sumar mòdul 26.",
        "en": "One lesson for 1st to 3rd ESO: encrypt and decrypt with Caesar, count the keys, break a message by counting letters and see that encrypting twice means adding modulo 26.",
    },
    "digitos-control": {
        "es": "Una sesión de 2.º a 4.º de ESO con calculadora: la letra del DNI con el resto entre 23, el último dígito del ISBN, el error que se escapa y por qué se usan números primos.",
        "ca": "Una sessió de 2n a 4t d'ESO amb calculadora: la lletra del DNI amb el residu entre 23, l'últim dígit de l'ISBN, l'error que s'escapa i per què es fan servir nombres primers.",
        "en": "One lesson for 2nd to 4th ESO with a calculator: the DNI letter from the remainder on division by 23, the last digit of an ISBN, the mistake that slips through and why prime numbers are used.",
    },
    "trucos-cifras": {
        "es": "Una sesión de 1.º a 3.º de ESO: hacer el truco del 1089, «piensa un número» y las cartas binarias, y explicarlos con álgebra; para acabar, el curioso 142857.",
        "ca": "Una sessió de 1r a 3r d'ESO: fer el truc del 1089, «pensa un nombre» i les cartes binàries, i explicar-los amb àlgebra; per acabar, el curiós 142857.",
        "en": "One lesson for 1st to 3rd ESO: do the 1089 trick, «think of a number» and the binary cards, and explain them with algebra; to finish, the curious 142857.",
    },
    "cuadrados-magicos": {
        "es": "Una sesión de 1.º y 2.º de ESO: la constante del 3 × 3 y por qué el centro es 5, los cuadrados de Durero y de la Sagrada Familia, y construir un 5 × 5 con el método siamés.",
        "ca": "Una sessió de 1r i 2n d'ESO: la constant del 3 × 3 i per què el centre és 5, els quadrats de Dürer i de la Sagrada Família, i construir un 5 × 5 amb el mètode siamès.",
        "en": "One lesson for 1st and 2nd ESO: the constant of the 3 × 3 and why the centre is 5, the Dürer and Sagrada Família squares, and building a 5 × 5 with the Siamese method.",
    },
}
