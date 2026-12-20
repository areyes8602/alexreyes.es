"""Pràctiques d'aula de probabilitat (build_practiques.py): Monty Hall, aniversaris,
agulla de Buffon, Galton i falsos positius. Cada funció torna (títol, cos HTML) per a un
idioma i per a la versió de l'alumne o la de solucions. Les ajudes (cap, ex, resp…) són
les de build_practiques.py, que s'importa en cridar-les."""
from math import comb


def _B():
    import build_practiques as B
    return B


def taula(capcal, files, esq=True):
    """Taula senzilla: capçalera i files ja fetes (llistes de cel·les en HTML)."""
    th = "".join(f'<th{" class=\"esq\"" if esq and i == 0 else ""}>{c}</th>' for i, c in enumerate(capcal))
    tr = "".join("<tr>" + "".join(f'<td{" class=\"esq\"" if esq and i == 0 else ""}>{c}</td>' for i, c in enumerate(f)) + "</tr>" for f in files)
    return f"<table><tr>{th}</tr>{tr}</table>"


def buides(n, k):
    return [[""] * k for _ in range(n)]


# ─── Monty Hall ─────────────────────────────────────────────────────────────
TX_MONTY = {
    "es": {"t": "Las tres puertas", "niv": "3.º y 4.º de ESO · una sesión · con la página proyectada: alexreyes.es/docencia/juegos/monty-hall/",
           "intro": "Material: por parejas, tres cartas boca abajo (un as y dos cartas cualesquiera). El as es el coche; las otras, las cabras.",
           "b1": "Jugar y recoger datos", "e1": "Por parejas",
           "e1p": "Uno hace de presentador: mezcla, mira las cartas sin enseñarlas y las pone boca abajo. El otro elige una. El presentador, que sabe dónde está el as, levanta una de las otras que no sea el as. El jugador decide si se queda o cambia. Jugad 10 partidas quedándoos siempre y 10 cambiando siempre.",
           "est": "Estrategia", "part": "Partidas", "gan": "Ganadas", "frac": "Fracción ganada", "queda": "Quedarse", "canvia": "Cambiar", "classe": "Toda la clase",
           "e1q": "Antes de jugar, apunta tu predicción: ¿da igual quedarse o cambiar?",
           "b2": "Contar los casos", "e2": "Todas las posibilidades",
           "e2p": "Supón que eliges siempre la puerta 1. Completa la tabla según dónde está el coche.",
           "on": "El coche está en", "obre": "El presentador abre", "rq": "Si te quedas", "rc": "Si cambias", "p": "puerta",
           "guanya": "ganas", "perd": "pierdes", "o": "o",
           "e2q": "¿Con qué probabilidad ganas si te quedas? ¿Y si cambias?",
           "e2r": "Quedándote ganas solo si el coche está en la 1: 1/3. Cambiando ganas en los otros dos casos: 2/3. Cambiar dobla las posibilidades.",
           "e3": "Comparar con los datos", "e3p": "Compara las fracciones de la clase con 1/3 y 2/3. ¿Por qué las de tu pareja se parecen menos que las de toda la clase?",
           "e3r": "Con 10 partidas el azar pesa mucho; al juntar las de toda la clase hay muchas más partidas y las frecuencias se acercan a 1/3 y 2/3 (ley de los grandes números).",
           "b3": "Para pensar", "e4": "Con diez puertas",
           "e4p": "Hay 10 puertas y un coche. Eliges una y el presentador abre 8 de las otras, todas con cabra. ¿Te quedas o cambias? ¿Con qué probabilidad ganas cambiando? Compruébalo en la página con 10 puertas.",
           "e4r": "Cambiando ganas siempre que tu primera elección fuera mala: 9/10. Quedándote, 1/10.",
           "e5": "Un presentador despistado",
           "e5p": "Ahora el presentador no sabe dónde está el coche: abre una de las otras dos puertas al azar y, por suerte, sale una cabra. ¿Sigue conviniendo cambiar?",
           "e5r": "No: ahora da igual. De las 6 situaciones igual de probables (coche en 1, 2 o 3 y puerta abierta), se descartan las 2 en que sale el coche; de las 4 que quedan, en 2 ganas quedándote y en 2 cambiando: 1/2 y 1/2. Lo que hace ganar al cambio es que el presentador sabe y nunca abre el coche."},
    "ca": {"t": "Les tres portes", "niv": "3r i 4t d'ESO · una sessió · amb la pàgina projectada: alexreyes.es/ca/docencia/juegos/monty-hall/",
           "intro": "Material: per parelles, tres cartes cap per avall (un as i dues cartes qualssevol). L'as és el cotxe; les altres, les cabres.",
           "b1": "Jugar i recollir dades", "e1": "Per parelles",
           "e1p": "Un fa de presentador: barreja, mira les cartes sense ensenyar-les i les posa cap per avall. L'altre en tria una. El presentador, que sap on és l'as, aixeca una de les altres que no sigui l'as. El jugador decideix si es queda o canvia. Jugueu 10 partides quedant-vos sempre i 10 canviant sempre.",
           "est": "Estratègia", "part": "Partides", "gan": "Guanyades", "frac": "Fracció guanyada", "queda": "Quedar-se", "canvia": "Canviar", "classe": "Tota la classe",
           "e1q": "Abans de jugar, apunta la teva predicció: és igual quedar-se o canviar?",
           "b2": "Comptar els casos", "e2": "Totes les possibilitats",
           "e2p": "Suposa que tries sempre la porta 1. Completa la taula segons on és el cotxe.",
           "on": "El cotxe és a", "obre": "El presentador obre", "rq": "Si et quedes", "rc": "Si canvies", "p": "porta",
           "guanya": "guanyes", "perd": "perds", "o": "o",
           "e2q": "Amb quina probabilitat guanyes si et quedes? I si canvies?",
           "e2r": "Quedant-te només guanyes si el cotxe és a la 1: 1/3. Canviant guanyes en els altres dos casos: 2/3. Canviar dobla les possibilitats.",
           "e3": "Comparar amb les dades", "e3p": "Compara les fraccions de la classe amb 1/3 i 2/3. Per què les de la teva parella s'hi assemblen menys que les de tota la classe?",
           "e3r": "Amb 10 partides l'atzar pesa molt; en ajuntar les de tota la classe hi ha moltes més partides i les freqüències s'acosten a 1/3 i 2/3 (llei dels grans nombres).",
           "b3": "Per pensar", "e4": "Amb deu portes",
           "e4p": "Hi ha 10 portes i un cotxe. En tries una i el presentador n'obre 8 de les altres, totes amb cabra. Et quedes o canvies? Amb quina probabilitat guanyes canviant? Comprova-ho a la pàgina amb 10 portes.",
           "e4r": "Canviant guanyes sempre que la primera tria fos dolenta: 9/10. Quedant-te, 1/10.",
           "e5": "Un presentador despistat",
           "e5p": "Ara el presentador no sap on és el cotxe: obre una de les altres dues portes a l'atzar i, per sort, surt una cabra. Encara convé canviar?",
           "e5r": "No: ara és igual. De les 6 situacions igual de probables (cotxe a 1, 2 o 3 i porta oberta), es descarten les 2 en què surt el cotxe; de les 4 que queden, en 2 guanyes quedant-te i en 2 canviant: 1/2 i 1/2. El que fa guanyar el canvi és que el presentador sap on és i no obre mai el cotxe."},
    "en": {"t": "The three doors", "niv": "3rd and 4th ESO · one lesson · with the page on the board: alexreyes.es/en/docencia/juegos/monty-hall/",
           "intro": "Materials: in pairs, three cards face down (an ace and any two other cards). The ace is the car; the others are the goats.",
           "b1": "Play and collect data", "e1": "In pairs",
           "e1p": "One of you is the host: shuffle, look at the cards without showing them and put them face down. The other picks one. The host, who knows where the ace is, turns over one of the others that is not the ace. The player decides whether to stick or switch. Play 10 games always sticking and 10 always switching.",
           "est": "Strategy", "part": "Games", "gan": "Won", "frac": "Fraction won", "queda": "Stick", "canvia": "Switch", "classe": "Whole class",
           "e1q": "Before playing, write down your prediction: does it matter whether you stick or switch?",
           "b2": "Counting the cases", "e2": "Every possibility",
           "e2p": "Suppose you always pick door 1. Fill in the table according to where the car is.",
           "on": "The car is behind", "obre": "The host opens", "rq": "If you stick", "rc": "If you switch", "p": "door",
           "guanya": "you win", "perd": "you lose", "o": "or",
           "e2q": "What is your probability of winning if you stick? And if you switch?",
           "e2r": "Sticking, you win only if the car is behind door 1: 1/3. Switching, you win in the other two cases: 2/3. Switching doubles your chances.",
           "e3": "Comparing with the data", "e3p": "Compare the class fractions with 1/3 and 2/3. Why are your pair's fractions further off than the whole class's?",
           "e3r": "With 10 games, chance plays a big part; pooling the whole class gives many more games and the frequencies get close to 1/3 and 2/3 (the law of large numbers).",
           "b3": "To think about", "e4": "With ten doors",
           "e4p": "There are 10 doors and one car. You pick one and the host opens 8 of the others, all with goats. Do you stick or switch? What is your probability of winning if you switch? Check it on the page with 10 doors.",
           "e4r": "Switching wins whenever your first choice was wrong: 9/10. Sticking, 1/10.",
           "e5": "A clueless host",
           "e5p": "Now the host does not know where the car is: he opens one of the other two doors at random and, luckily, there is a goat. Is it still better to switch?",
           "e5r": "No: now it makes no difference. Of the 6 equally likely situations (car behind 1, 2 or 3, and the door opened), the 2 in which the car is revealed are ruled out; of the 4 left, you win in 2 by sticking and in 2 by switching: 1/2 and 1/2. What makes switching win is that the host knows and never opens the car."},
}


def monty(lang, sol):
    B = _B(); t = TX_MONTY[lang]; c = lambda v: B.cel(sol, v)
    dades = taula([t["est"], t["part"], t["gan"], t["frac"], t["classe"]],
                  [[t["queda"], "10", "", "", ""], [t["canvia"], "10", "", "", ""]])
    g, pe, o, p = t["guanya"], t["perd"], t["o"], t["p"]
    casos = taula([t["on"], t["obre"], t["rq"], t["rc"]],
                  [[f"{p} 1", c(f"2 {o} 3"), c(g), c(pe)], [f"{p} 2", c("3"), c(pe), c(g)], [f"{p} 3", c("2"), c(pe), c(g)]])
    cos = [
        f'<p class="intro">{t["intro"]}</p>',
        f'<h2>{t["b1"]}</h2>',
        B.ex(1, t["e1"], f'<p>{t["e1q"]}</p>' + B.resp(False, "", 1) + f'<p>{t["e1p"]}</p>{dades}'),
        f'<h2>{t["b2"]}</h2>',
        B.ex(2, t["e2"], f'<p>{t["e2p"]}</p>{casos}<p>{t["e2q"]}</p>' + B.resp(sol, t["e2r"])),
        B.ex(3, t["e3"], f'<p>{t["e3p"]}</p>' + B.resp(sol, t["e3r"])),
        f'<h2>{t["b3"]}</h2>',
        B.ex(4, t["e4"], f'<p>{t["e4p"]}</p>' + B.resp(sol, t["e4r"])),
        B.ex(5, t["e5"], f'<p>{t["e5p"]}</p>' + B.resp(sol, t["e5r"], 4)),
    ]
    return t["t"], B.cap(lang, t["t"], t["niv"], sol) + "".join(cos)


# ─── Aniversaris ────────────────────────────────────────────────────────────
def p_cap(n):
    p = 1.0
    for i in range(n):
        p *= (365 - i) / 365
    return p


TX_ANIV = {
    "es": {"t": "La paradoja de los cumpleaños", "niv": "4.º de ESO · una sesión · con la página proyectada: alexreyes.es/docencia/juegos/cumpleanos/",
           "intro": "Material: calculadora. Supón que todos los días del año (365, sin el 29 de febrero) son igual de probables.",
           "b1": "Antes de calcular", "e1": "Tu predicción",
           "e1p": "¿Cuántas personas tiene que haber en una sala para que sea más probable que no que dos cumplan años el mismo día? Apunta tu predicción y la media de la clase.",
           "b2": "Calcular", "e2": "Que no coincida nadie",
           "e2p": "Con 2 personas, la probabilidad de que no coincidan es 364/365. Con 3, la tercera tiene que evitar dos días: (364/365) · (363/365). Completa la tabla (las tres primeras filas, a mano con la calculadora).",
           "n": "Personas", "pno": "P(nadie coincide)", "psi": "P(alguna coincidencia)", "par": "Parejas",
           "e2q": "¿A partir de cuántas personas la probabilidad de coincidencia pasa del 50 %?",
           "e2r": "Con 23 personas: 50,7 %. Con 30 ya es el 70,6 % y con 50, el 97,0 %.",
           "e3": "¿Por qué tan pocas?",
           "e3p": "Cuenta cuántas parejas distintas se pueden formar con 23 personas. Compáralo con 365.",
           "e3r": "Hay C(23, 2) = 23 · 22 / 2 = 253 parejas, y cada una puede coincidir. Pensamos en 23, pero lo que cuenta son las 253 parejas.",
           "b3": "Para pensar", "e4": "Que alguien cumpla el mismo día que tú",
           "e4p": "En un grupo de 23 personas, ¿qué probabilidad hay de que alguna de las otras 22 cumpla años el mismo día que tú? ¿Cuántas personas harían falta para que esta probabilidad pasara del 50 %?",
           "e4r": "1 − (364/365)²² ≈ 5,9 %, muy poco. Para pasar del 50 % hace falta que (364/365)ⁿ < 0,5: n ≥ 253 personas además de ti.",
           "e5": "Nuestra clase",
           "e5p": "Calcula la probabilidad de que haya alguna coincidencia en vuestra clase. Después comprobadlo diciendo en voz alta solo el mes, y luego el día dentro de cada mes (sin apuntar nombres ni fechas). ¿Ha salido lo que era más probable?",
           "e5r": "Con 25 alumnos, 56,9 %; con 28, 65,4 %; con 30, 70,6 %. Que salga o no es azar: lo que dice el cálculo es qué pasaría en la mayoría de clases como la vuestra."},
    "ca": {"t": "La paradoxa dels aniversaris", "niv": "4t d'ESO · una sessió · amb la pàgina projectada: alexreyes.es/ca/docencia/juegos/cumpleanos/",
           "intro": "Material: calculadora. Suposa que tots els dies de l'any (365, sense el 29 de febrer) són igual de probables.",
           "b1": "Abans de calcular", "e1": "La teva predicció",
           "e1p": "Quantes persones hi ha d'haver en una sala perquè sigui més probable que sí que no que dues facin anys el mateix dia? Apunta la teva predicció i la mitjana de la classe.",
           "b2": "Calcular", "e2": "Que no coincideixi ningú",
           "e2p": "Amb 2 persones, la probabilitat que no coincideixin és 364/365. Amb 3, la tercera ha d'evitar dos dies: (364/365) · (363/365). Completa la taula (les tres primeres files, a mà amb la calculadora).",
           "n": "Persones", "pno": "P(ningú no coincideix)", "psi": "P(alguna coincidència)", "par": "Parelles",
           "e2q": "A partir de quantes persones la probabilitat de coincidència passa del 50 %?",
           "e2r": "Amb 23 persones: 50,7 %. Amb 30 ja és el 70,6 % i amb 50, el 97,0 %.",
           "e3": "Per què tan poques?",
           "e3p": "Compta quantes parelles diferents es poden formar amb 23 persones. Compara-ho amb 365.",
           "e3r": "Hi ha C(23, 2) = 23 · 22 / 2 = 253 parelles, i cadascuna pot coincidir. Pensem en 23, però el que compta són les 253 parelles.",
           "b3": "Per pensar", "e4": "Que algú faci anys el mateix dia que tu",
           "e4p": "En un grup de 23 persones, quina probabilitat hi ha que alguna de les altres 22 faci anys el mateix dia que tu? Quantes persones caldrien perquè aquesta probabilitat passés del 50 %?",
           "e4r": "1 − (364/365)²² ≈ 5,9 %, molt poc. Per passar del 50 % cal que (364/365)ⁿ < 0,5: n ≥ 253 persones a més de tu.",
           "e5": "La nostra classe",
           "e5p": "Calcula la probabilitat que hi hagi alguna coincidència a la vostra classe. Després comproveu-ho dient en veu alta només el mes, i després el dia dins de cada mes (sense apuntar noms ni dates). Ha sortit el que era més probable?",
           "e5r": "Amb 25 alumnes, 56,9 %; amb 28, 65,4 %; amb 30, 70,6 %. Que surti o no és atzar: el que diu el càlcul és què passaria a la majoria de classes com la vostra."},
    "en": {"t": "The birthday paradox", "niv": "4th ESO · one lesson · with the page on the board: alexreyes.es/en/docencia/juegos/cumpleanos/",
           "intro": "Materials: a calculator. Assume every day of the year (365, leaving out 29 February) is equally likely.",
           "b1": "Before calculating", "e1": "Your prediction",
           "e1p": "How many people must there be in a room for it to be more likely than not that two share a birthday? Write down your prediction and the class average.",
           "b2": "Calculating", "e2": "Nobody shares",
           "e2p": "With 2 people, the probability that they do not share is 364/365. With 3, the third must avoid two days: (364/365) · (363/365). Fill in the table (the first three rows by hand, with a calculator).",
           "n": "People", "pno": "P(nobody shares)", "psi": "P(at least one match)", "par": "Pairs",
           "e2q": "From how many people does the probability of a match go above 50 %?",
           "e2r": "With 23 people: 50.7 %. With 30 it is already 70.6 % and with 50, 97.0 %.",
           "e3": "Why so few?",
           "e3p": "Count how many different pairs can be formed from 23 people. Compare that with 365.",
           "e3r": "There are C(23, 2) = 23 · 22 / 2 = 253 pairs, and any of them can match. We think of 23, but what counts is the 253 pairs.",
           "b3": "To think about", "e4": "Someone with your birthday",
           "e4p": "In a group of 23 people, what is the probability that one of the other 22 has the same birthday as you? How many people would it take for this probability to go above 50 %?",
           "e4r": "1 − (364/365)²² ≈ 5.9 %, very little. To go above 50 % you need (364/365)ⁿ < 0.5: n ≥ 253 people besides you.",
           "e5": "Our class",
           "e5p": "Work out the probability of a match in your class. Then check it by saying out loud just the month, and then the day within each month (without writing down names or dates). Did the more likely thing happen?",
           "e5r": "With 25 students, 56.9 %; with 28, 65.4 %; with 30, 70.6 %. Whether it happens is chance: what the calculation tells you is what would happen in most classes like yours."},
}


def aniversaris(lang, sol):
    B = _B(); t = TX_ANIV[lang]; c = lambda v: B.cel(sol, v)
    pc = lambda x: B.num(round(100 * x, 1), lang) + " %"
    fil = []
    for n in (2, 3, 5, 10, 20, 23, 30, 50):
        q = p_cap(n)
        fil.append([str(n), c(pc(q)), c(pc(1 - q)), c(str(comb(n, 2)))])
    cos = [
        f'<p class="intro">{t["intro"]}</p>',
        f'<h2>{t["b1"]}</h2>',
        B.ex(1, t["e1"], f'<p>{t["e1p"]}</p>' + B.resp(False, "", 1)),
        f'<h2>{t["b2"]}</h2>',
        B.ex(2, t["e2"], f'<p>{t["e2p"]}</p>' + taula([t["n"], t["pno"], t["psi"], t["par"]], fil, esq=False) + f'<p>{t["e2q"]}</p>' + B.resp(sol, t["e2r"], 1)),
        B.ex(3, t["e3"], f'<p>{t["e3p"]}</p>' + B.resp(sol, t["e3r"])),
        f'<h2>{t["b3"]}</h2>',
        B.ex(4, t["e4"], f'<p>{t["e4p"]}</p>' + B.resp(sol, t["e4r"], 3)),
        B.ex(5, t["e5"], f'<p>{t["e5p"]}</p>' + B.resp(sol, t["e5r"], 3)),
    ]
    return t["t"], B.cap(lang, t["t"], t["niv"], sol) + "".join(cos)


# ─── L'agulla de Buffon ─────────────────────────────────────────────────────
TX_BUFFON = {
    "es": {"t": "La aguja de Buffon", "niv": "3.º de ESO a bachillerato · una sesión · con la página proyectada: alexreyes.es/docencia/juegos/buffon/",
           "intro": "Material por grupo: 20 palillos iguales (o cerillas sin cabeza) y una hoja grande con rayas paralelas separadas exactamente lo que mide un palillo. Calculadora.",
           "b1": "El experimento", "e1": "Tirar palillos",
           "e1p": "Dejad caer los 20 palillos desde unos 30 cm sobre la hoja, de cualquier manera. Contad cuántos cortan una raya (los que solo tocan cuentan como que cortan). Repetid 5 veces.",
           "tir": "Tirada", "tot": "Total del grupo", "talls": "Cortan una raya", "pal": "Palillos",
           "e2": "Estimar π",
           "e2p": "Si los palillos miden lo mismo que la separación entre rayas, la probabilidad de cortar es 2/π. Así que π ≈ 2 · (palillos tirados) / (palillos que cortan). Calcula tu estimación y la de toda la clase juntando los datos.",
           "e2r": "Con 100 palillos sale típicamente entre 2,9 y 3,4; con los de toda la clase (unos 600–800), suele quedar a una o dos décimas de 3,14.",
           "b2": "Por qué sale π", "e3": "La geometría del palillo",
           "e3p": "Llama x a la distancia del centro del palillo a la raya más cercana (entre 0 y d/2) y θ al ángulo con las rayas (entre 0 y π). El palillo, de longitud l, corta si x ≤ (l/2) · sen θ. Dibuja los puntos (θ, x) posibles en un rectángulo y sombrea los que cortan. ¿Qué fracción del rectángulo queda sombreada?",
           "e3r": "El rectángulo mide π × d/2. La zona que corta está bajo la curva (l/2) sen θ y tiene área (l/2) · 2 = l, porque el área bajo sen θ entre 0 y π es 2. Probabilidad: l / (π d/2) = 2l/(πd); con l = d, 2/π ≈ 0,637.",
           "e4": "Cuánto se equivoca",
           "e4p": "Con la página, tira 100 agujas cinco veces y apunta las cinco estimaciones de π. Luego haz lo mismo con 1000. ¿Cuánto se separan, más o menos, de 3,14?",
           "e4r": "Con 100, unas 2 o 3 décimas; con 1000, menos de una. El error baja como 1/√N: para ganar una cifra decimal hace falta tirar 100 veces más agujas.",
           "b3": "Para pensar", "e5": "Un resultado demasiado bueno",
           "e5p": "En 1901, Mario Lazzarini dijo que había tirado 3408 agujas de longitud 5/6 de la separación y que 1808 cortaban. Calcula su estimación de π con π ≈ 2 · (l/d) · N / C. ¿Por qué es sospechoso?",
           "e5r": "2 · (5/6) · 3408 / 1808 = 355/113 = 3,1415929, correcto hasta la sexta cifra decimal. Con 3408 tiradas el error típico es de unas pocas centésimas: es casi imposible acertar tanto por azar. Parece que eligió cuándo parar para que saliera la fracción 355/113."},
    "ca": {"t": "L'agulla de Buffon", "niv": "3r d'ESO a batxillerat · una sessió · amb la pàgina projectada: alexreyes.es/ca/docencia/juegos/buffon/",
           "intro": "Material per grup: 20 escuradents iguals (o llumins sense cap) i un full gran amb ratlles paral·leles separades exactament el que fa un escuradent. Calculadora.",
           "b1": "L'experiment", "e1": "Llançar escuradents",
           "e1p": "Deixeu caure els 20 escuradents des d'uns 30 cm sobre el full, de qualsevol manera. Compteu quants en tallen una ratlla (els que només la toquen compten com que la tallen). Repetiu-ho 5 vegades.",
           "tir": "Tirada", "tot": "Total del grup", "talls": "Tallen una ratlla", "pal": "Escuradents",
           "e2": "Estimar π",
           "e2p": "Si els escuradents fan el mateix que la separació entre ratlles, la probabilitat de tallar és 2/π. Així doncs, π ≈ 2 · (escuradents llançats) / (escuradents que tallen). Calcula la teva estimació i la de tota la classe ajuntant les dades.",
           "e2r": "Amb 100 escuradents surt típicament entre 2,9 i 3,4; amb els de tota la classe (uns 600–800), sol quedar a una o dues dècimes de 3,14.",
           "b2": "Per què surt π", "e3": "La geometria de l'escuradent",
           "e3p": "Anomena x la distància del centre de l'escuradent a la ratlla més propera (entre 0 i d/2) i θ l'angle amb les ratlles (entre 0 i π). L'escuradent, de llargada l, talla si x ≤ (l/2) · sin θ. Dibuixa els punts (θ, x) possibles en un rectangle i ombreja els que tallen. Quina fracció del rectangle queda ombrejada?",
           "e3r": "El rectangle fa π × d/2. La zona que talla és sota la corba (l/2) sin θ i té àrea (l/2) · 2 = l, perquè l'àrea sota sin θ entre 0 i π és 2. Probabilitat: l / (π d/2) = 2l/(πd); amb l = d, 2/π ≈ 0,637.",
           "e4": "Quant s'equivoca",
           "e4p": "Amb la pàgina, llança 100 agulles cinc vegades i apunta les cinc estimacions de π. Després fes el mateix amb 1000. Quant se separen, més o menys, de 3,14?",
           "e4r": "Amb 100, unes 2 o 3 dècimes; amb 1000, menys d'una. L'error baixa com 1/√N: per guanyar una xifra decimal cal llançar 100 vegades més agulles.",
           "b3": "Per pensar", "e5": "Un resultat massa bo",
           "e5p": "El 1901, Mario Lazzarini va dir que havia llançat 3408 agulles de llargada 5/6 de la separació i que 1808 tallaven. Calcula la seva estimació de π amb π ≈ 2 · (l/d) · N / C. Per què és sospitós?",
           "e5r": "2 · (5/6) · 3408 / 1808 = 355/113 = 3,1415929, correcte fins a la sisena xifra decimal. Amb 3408 tirades l'error típic és d'unes quantes centèsimes: és gairebé impossible encertar tant per atzar. Sembla que va triar quan parar perquè sortís la fracció 355/113."},
    "en": {"t": "Buffon's needle", "niv": "3rd ESO to BTL · one lesson · with the page on the board: alexreyes.es/en/docencia/juegos/buffon/",
           "intro": "Materials per group: 20 identical toothpicks (or matches without heads) and a large sheet with parallel lines spaced exactly one toothpick apart. A calculator.",
           "b1": "The experiment", "e1": "Dropping toothpicks",
           "e1p": "Drop the 20 toothpicks onto the sheet from about 30 cm, any old how. Count how many cross a line (those that just touch one count as crossing). Repeat 5 times.",
           "tir": "Drop", "tot": "Group total", "talls": "Cross a line", "pal": "Toothpicks",
           "e2": "Estimating π",
           "e2p": "If the toothpicks are as long as the spacing between lines, the probability of crossing is 2/π. So π ≈ 2 · (toothpicks dropped) / (toothpicks crossing). Work out your estimate and the whole class's by pooling the data.",
           "e2r": "With 100 toothpicks you typically get between 2.9 and 3.4; with the whole class (some 600–800), it usually comes within one or two tenths of 3.14.",
           "b2": "Why π appears", "e3": "The geometry of the toothpick",
           "e3p": "Let x be the distance from the centre of the toothpick to the nearest line (between 0 and d/2) and θ its angle with the lines (between 0 and π). The toothpick, of length l, crosses if x ≤ (l/2) · sin θ. Draw the possible points (θ, x) in a rectangle and shade those that cross. What fraction of the rectangle is shaded?",
           "e3r": "The rectangle measures π × d/2. The crossing region lies under the curve (l/2) sin θ and has area (l/2) · 2 = l, because the area under sin θ from 0 to π is 2. Probability: l / (π d/2) = 2l/(πd); with l = d, 2/π ≈ 0.637.",
           "e4": "How far off it is",
           "e4p": "On the page, drop 100 needles five times and write down the five estimates of π. Then do the same with 1000. Roughly how far are they from 3.14?",
           "e4r": "With 100, about 2 or 3 tenths; with 1000, less than one. The error falls like 1/√N: to gain one decimal place you need 100 times as many needles.",
           "b3": "To think about", "e5": "A result that is too good",
           "e5p": "In 1901, Mario Lazzarini said he had dropped 3408 needles of length 5/6 of the spacing and that 1808 crossed. Work out his estimate of π with π ≈ 2 · (l/d) · N / C. Why is it suspicious?",
           "e5r": "2 · (5/6) · 3408 / 1808 = 355/113 = 3.1415929, correct to six decimal places. With 3408 drops the typical error is a few hundredths: it is almost impossible to be that close by chance. It looks as if he chose when to stop so as to get the fraction 355/113."},
}


def buffon(lang, sol):
    B = _B(); t = TX_BUFFON[lang]
    tir = taula([t["tir"], "1", "2", "3", "4", "5", t["tot"]], [[t["pal"], "20", "20", "20", "20", "20", "100"], [t["talls"], "", "", "", "", "", ""]])
    cos = [
        f'<p class="intro">{t["intro"]}</p>',
        f'<h2>{t["b1"]}</h2>',
        B.ex(1, t["e1"], f'<p>{t["e1p"]}</p>{tir}'),
        B.ex(2, t["e2"], f'<p>{t["e2p"]}</p>' + B.resp(sol, t["e2r"])),
        f'<h2>{t["b2"]}</h2>',
        B.ex(3, t["e3"], f'<p>{t["e3p"]}</p>' + B.resp(sol, t["e3r"], 5)),
        B.ex(4, t["e4"], f'<p>{t["e4p"]}</p>' + B.resp(sol, t["e4r"])),
        f'<h2>{t["b3"]}</h2>',
        B.ex(5, t["e5"], f'<p>{t["e5p"]}</p>' + B.resp(sol, t["e5r"], 3)),
    ]
    return t["t"], B.cap(lang, t["t"], t["niv"], sol) + "".join(cos)


# ─── Galton ─────────────────────────────────────────────────────────────────
TX_GALTON = {
    "es": {"t": "La máquina de Galton con monedas", "niv": "4.º de ESO y bachillerato · una sesión · con la página proyectada: alexreyes.es/docencia/juegos/galton/",
           "intro": "Material: una moneda por persona. Cada tanda de 10 lanzamientos es una bola que cae por 10 filas: cara es «derecha», cruz es «izquierda», y el número de caras es la casilla donde acaba.",
           "b1": "Las bolas de la clase", "e1": "Cinco bolas cada uno",
           "e1p": "Lanza la moneda 10 veces y cuenta las caras. Repite hasta tener 5 bolas. Después, juntad las bolas de toda la clase en la tabla.",
           "cas": "Casilla (caras)", "meves": "Mis bolas", "classe": "Clase", "teo": "Esperadas de 100",
           "b2": "Lo que dice la teoría", "e2": "Los caminos",
           "e2p": "Para acabar en la casilla k hay que sacar k caras en 10 lanzamientos, y hay C(10, k) caminos así, todos con probabilidad 1/2¹⁰ = 1/1024. Completa la fila de C(10, k) (es la fila 10 del triángulo de Pascal) y cuántas bolas de cada 100 deberían caer en cada casilla.",
           "comb": "C(10, k)",
           "e3": "Media y dispersión",
           "e3p": "La media es np y la desviación típica √(np(1 − p)). Calcúlalas para n = 10 y p = 1/2. ¿Qué porcentaje de las bolas debería caer entre media − desviación y media + desviación? Compáralo con vuestros datos.",
           "e3r": "Media 5 y desviación √2,5 ≈ 1,58. Entre 3,42 y 6,58 están las casillas 4, 5 y 6: (210 + 252 + 210)/1024 ≈ 65,6 % de las bolas.",
           "b3": "Para bachillerato", "e4": "La aproximación normal",
           "e4p": "Calcula P(X ≤ 3) exactamente con la tabla y después con la normal N(5; 1,58), con la corrección por continuidad: P(Z ≤ (3,5 − 5)/1,58). ¿Se parecen?",
           "e4r": "Exacta: (1 + 10 + 45 + 120)/1024 = 176/1024 ≈ 17,2 %. Normal: P(Z ≤ −0,95) ≈ 17,1 %. Con solo 10 filas ya casi coinciden.",
           "e5": "Una moneda trucada",
           "e5p": "Si la moneda saca cara con probabilidad 0,3, ¿dónde queda el centro de la campana? ¿Es simétrica? Compruébalo en la página con p = 0,30 y 10 filas.",
           "e5r": "Media 10 · 0,3 = 3 y varianza 10 · 0,3 · 0,7 = 2,1 (desviación 1,45). La campana se desplaza a la izquierda y queda algo torcida, con la cola más larga a la derecha."},
    "ca": {"t": "La màquina de Galton amb monedes", "niv": "4t d'ESO i batxillerat · una sessió · amb la pàgina projectada: alexreyes.es/ca/docencia/juegos/galton/",
           "intro": "Material: una moneda per persona. Cada tanda de 10 llançaments és una bola que cau per 10 files: cara és «dreta», creu és «esquerra», i el nombre de cares és la casella on acaba.",
           "b1": "Les boles de la classe", "e1": "Cinc boles cadascú",
           "e1p": "Llança la moneda 10 vegades i compta les cares. Repeteix fins a tenir 5 boles. Després, ajunteu les boles de tota la classe a la taula.",
           "cas": "Casella (cares)", "meves": "Les meves boles", "classe": "Classe", "teo": "Esperades de 100",
           "b2": "El que diu la teoria", "e2": "Els camins",
           "e2p": "Per acabar a la casella k cal treure k cares en 10 llançaments, i hi ha C(10, k) camins així, tots amb probabilitat 1/2¹⁰ = 1/1024. Completa la fila de C(10, k) (és la fila 10 del triangle de Pascal) i quantes boles de cada 100 haurien de caure a cada casella.",
           "comb": "C(10, k)",
           "e3": "Mitjana i dispersió",
           "e3p": "La mitjana és np i la desviació típica √(np(1 − p)). Calcula-les per a n = 10 i p = 1/2. Quin percentatge de les boles hauria de caure entre mitjana − desviació i mitjana + desviació? Compara-ho amb les vostres dades.",
           "e3r": "Mitjana 5 i desviació √2,5 ≈ 1,58. Entre 3,42 i 6,58 hi ha les caselles 4, 5 i 6: (210 + 252 + 210)/1024 ≈ 65,6 % de les boles.",
           "b3": "Per a batxillerat", "e4": "L'aproximació normal",
           "e4p": "Calcula P(X ≤ 3) exactament amb la taula i després amb la normal N(5; 1,58), amb la correcció per continuïtat: P(Z ≤ (3,5 − 5)/1,58). S'assemblen?",
           "e4r": "Exacta: (1 + 10 + 45 + 120)/1024 = 176/1024 ≈ 17,2 %. Normal: P(Z ≤ −0,95) ≈ 17,1 %. Amb només 10 files ja gairebé coincideixen.",
           "e5": "Una moneda trucada",
           "e5p": "Si la moneda treu cara amb probabilitat 0,3, on queda el centre de la campana? És simètrica? Comprova-ho a la pàgina amb p = 0,30 i 10 files.",
           "e5r": "Mitjana 10 · 0,3 = 3 i variància 10 · 0,3 · 0,7 = 2,1 (desviació 1,45). La campana es desplaça cap a l'esquerra i queda una mica torta, amb la cua més llarga a la dreta."},
    "en": {"t": "The Galton board with coins", "niv": "4th ESO and BTL · one lesson · with the page on the board: alexreyes.es/en/docencia/juegos/galton/",
           "intro": "Materials: one coin per person. Each set of 10 tosses is a ball falling through 10 rows: heads is «right», tails is «left», and the number of heads is the slot where it lands.",
           "b1": "The class's balls", "e1": "Five balls each",
           "e1p": "Toss the coin 10 times and count the heads. Repeat until you have 5 balls. Then pool the balls of the whole class in the table.",
           "cas": "Slot (heads)", "meves": "My balls", "classe": "Class", "teo": "Expected out of 100",
           "b2": "What the theory says", "e2": "The paths",
           "e2p": "To end up in slot k you need k heads in 10 tosses, and there are C(10, k) such paths, each with probability 1/2¹⁰ = 1/1024. Fill in the row of C(10, k) (it is row 10 of Pascal's triangle) and how many balls out of 100 should land in each slot.",
           "comb": "C(10, k)",
           "e3": "Mean and spread",
           "e3p": "The mean is np and the standard deviation √(np(1 − p)). Work them out for n = 10 and p = 1/2. What percentage of the balls should land between mean − deviation and mean + deviation? Compare it with your data.",
           "e3r": "Mean 5 and deviation √2.5 ≈ 1.58. Between 3.42 and 6.58 are slots 4, 5 and 6: (210 + 252 + 210)/1024 ≈ 65.6 % of the balls.",
           "b3": "For BTL", "e4": "The normal approximation",
           "e4p": "Work out P(X ≤ 3) exactly from the table and then with the normal N(5, 1.58), with the continuity correction: P(Z ≤ (3.5 − 5)/1.58). Are they close?",
           "e4r": "Exact: (1 + 10 + 45 + 120)/1024 = 176/1024 ≈ 17.2 %. Normal: P(Z ≤ −0.95) ≈ 17.1 %. With just 10 rows they almost agree.",
           "e5": "A biased coin",
           "e5p": "If the coin shows heads with probability 0.3, where is the centre of the bell? Is it symmetric? Check it on the page with p = 0.30 and 10 rows.",
           "e5r": "Mean 10 · 0.3 = 3 and variance 10 · 0.3 · 0.7 = 2.1 (deviation 1.45). The bell shifts to the left and is slightly lopsided, with the longer tail on the right."},
}


def galton(lang, sol):
    B = _B(); t = TX_GALTON[lang]; c = lambda v: B.cel(sol, v)
    ks = list(range(11))
    dades = taula([t["cas"]] + [str(k) for k in ks], [[t["meves"]] + [""] * 11, [t["classe"]] + [""] * 11])
    teo = taula([t["cas"]] + [str(k) for k in ks],
                [[t["comb"]] + [c(str(comb(10, k))) for k in ks], [t["teo"]] + [c(B.num(round(100 * comb(10, k) / 1024, 1), lang)) for k in ks]])
    cos = [
        f'<p class="intro">{t["intro"]}</p>',
        f'<h2>{t["b1"]}</h2>',
        B.ex(1, t["e1"], f'<p>{t["e1p"]}</p>{dades}'),
        f'<h2>{t["b2"]}</h2>',
        B.ex(2, t["e2"], f'<p>{t["e2p"]}</p>{teo}'),
        B.ex(3, t["e3"], f'<p>{t["e3p"]}</p>' + B.resp(sol, t["e3r"], 3)),
        f'<h2>{t["b3"]}</h2>',
        B.ex(4, t["e4"], f'<p>{t["e4p"]}</p>' + B.resp(sol, t["e4r"], 3)),
        B.ex(5, t["e5"], f'<p>{t["e5p"]}</p>' + B.resp(sol, t["e5r"], 2)),
    ]
    return t["t"], B.cap(lang, t["t"], t["niv"], sol) + "".join(cos)


# ─── Falsos positius ────────────────────────────────────────────────────────
TX_BAYES = {
    "es": {"t": "Falsos positivos", "niv": "4.º de ESO y bachillerato · una sesión · con la página proyectada: alexreyes.es/docencia/juegos/falsos-positivos/",
           "intro": "Una enfermedad la tiene el 2 % de la población. Una prueba la detecta en el 90 % de los enfermos (sensibilidad) y da negativo en el 95 % de los sanos (especificidad). Material: calculadora.",
           "b1": "Una población de 10 000 personas", "e1": "La tabla",
           "e1p": "Completa la tabla con el número de personas de cada tipo.",
           "pos": "Positivo", "neg": "Negativo", "tot": "Total", "mal": "Enfermos", "sa": "Sanos",
           "e2": "La pregunta importante",
           "e2p": "Antes de calcular, apunta qué crees: si das positivo, ¿qué probabilidad hay de que estés enfermo? Después calcúlala con la tabla.",
           "e2r": "De las 670 personas que dan positivo, solo 180 están enfermas: 180/670 ≈ 26,9 %. Casi tres de cada cuatro positivos son falsos, porque los sanos son muchísimos más.",
           "b2": "Cambiar la situación", "e3": "Una segunda prueba",
           "e3p": "A las 670 personas que han dado positivo se les hace otra prueba igual, independiente de la primera. ¿Cuántas darán positivo otra vez? ¿Qué probabilidad hay de estar enfermo si das positivo las dos veces?",
           "e3r": "De los 180 enfermos, 162 vuelven a dar positivo; de los 490 sanos, unos 24,5. P ≈ 162/186,5 ≈ 86,9 %. Repetir la prueba cambia mucho las cosas.",
           "e4": "En la consulta de un especialista",
           "e4p": "Entre las personas que llegan a la consulta con síntomas, la enfermedad la tiene el 10 %. Rehaz la tabla para 10 000 personas. ¿Qué probabilidad hay ahora de estar enfermo si das positivo?",
           "e4r": "1000 enfermos (900 positivos) y 9000 sanos (450 positivos): 900/1350 ≈ 66,7 %. La misma prueba vale mucho más donde la enfermedad es más frecuente.",
           "b3": "Para bachillerato", "e5": "El teorema de Bayes",
           "e5p": "Escribe P(enfermo | positivo) con la fórmula de Bayes y comprueba que da lo mismo que la tabla del ejercicio 1. Pruébalo en la página con los mismos valores.",
           "e5r": "P(E | +) = P(+ | E) P(E) / [P(+ | E) P(E) + P(+ | S) P(S)] = 0,9 · 0,02 / (0,9 · 0,02 + 0,05 · 0,98) = 0,018 / 0,067 ≈ 26,9 %."},
    "ca": {"t": "Falsos positius", "niv": "4t d'ESO i batxillerat · una sessió · amb la pàgina projectada: alexreyes.es/ca/docencia/juegos/falsos-positivos/",
           "intro": "Una malaltia la té el 2 % de la població. Una prova la detecta en el 90 % dels malalts (sensibilitat) i dona negatiu en el 95 % dels sans (especificitat). Material: calculadora.",
           "b1": "Una població de 10 000 persones", "e1": "La taula",
           "e1p": "Completa la taula amb el nombre de persones de cada tipus.",
           "pos": "Positiu", "neg": "Negatiu", "tot": "Total", "mal": "Malalts", "sa": "Sans",
           "e2": "La pregunta important",
           "e2p": "Abans de calcular, apunta què creus: si dones positiu, quina probabilitat hi ha que estiguis malalt? Després calcula-la amb la taula.",
           "e2r": "De les 670 persones que donen positiu, només 180 estan malaltes: 180/670 ≈ 26,9 %. Gairebé tres de cada quatre positius són falsos, perquè els sans són moltíssims més.",
           "b2": "Canviar la situació", "e3": "Una segona prova",
           "e3p": "A les 670 persones que han donat positiu se'ls fa una altra prova igual, independent de la primera. Quantes tornaran a donar positiu? Quina probabilitat hi ha d'estar malalt si dones positiu les dues vegades?",
           "e3r": "Dels 180 malalts, 162 tornen a donar positiu; dels 490 sans, uns 24,5. P ≈ 162/186,5 ≈ 86,9 %. Repetir la prova canvia molt les coses.",
           "e4": "A la consulta d'un especialista",
           "e4p": "Entre les persones que arriben a la consulta amb símptomes, la malaltia la té el 10 %. Refés la taula per a 10 000 persones. Quina probabilitat hi ha ara d'estar malalt si dones positiu?",
           "e4r": "1000 malalts (900 positius) i 9000 sans (450 positius): 900/1350 ≈ 66,7 %. La mateixa prova val molt més on la malaltia és més freqüent.",
           "b3": "Per a batxillerat", "e5": "El teorema de Bayes",
           "e5p": "Escriu P(malalt | positiu) amb la fórmula de Bayes i comprova que dona el mateix que la taula de l'exercici 1. Prova-ho a la pàgina amb els mateixos valors.",
           "e5r": "P(M | +) = P(+ | M) P(M) / [P(+ | M) P(M) + P(+ | S) P(S)] = 0,9 · 0,02 / (0,9 · 0,02 + 0,05 · 0,98) = 0,018 / 0,067 ≈ 26,9 %."},
    "en": {"t": "False positives", "niv": "4th ESO and BTL · one lesson · with the page on the board: alexreyes.es/en/docencia/juegos/falsos-positivos/",
           "intro": "A disease affects 2 % of the population. A test detects it in 90 % of those who have it (sensitivity) and is negative in 95 % of those who do not (specificity). Materials: a calculator.",
           "b1": "A population of 10,000 people", "e1": "The table",
           "e1p": "Fill in the table with the number of people of each kind.",
           "pos": "Positive", "neg": "Negative", "tot": "Total", "mal": "Ill", "sa": "Healthy",
           "e2": "The important question",
           "e2p": "Before calculating, write down what you think: if you test positive, what is the probability that you are ill? Then work it out from the table.",
           "e2r": "Of the 670 people who test positive, only 180 are ill: 180/670 ≈ 26.9 %. Almost three out of four positives are false, because there are far more healthy people.",
           "b2": "Changing the situation", "e3": "A second test",
           "e3p": "The 670 people who tested positive take another identical test, independent of the first. How many will test positive again? What is the probability of being ill if you test positive both times?",
           "e3r": "Of the 180 who are ill, 162 test positive again; of the 490 healthy ones, about 24.5. P ≈ 162/186.5 ≈ 86.9 %. Repeating the test changes things a lot.",
           "e4": "At a specialist's clinic",
           "e4p": "Among the people who come to the clinic with symptoms, 10 % have the disease. Redo the table for 10,000 people. What is the probability now of being ill if you test positive?",
           "e4r": "1000 ill (900 positive) and 9000 healthy (450 positive): 900/1350 ≈ 66.7 %. The same test is worth much more where the disease is more common.",
           "b3": "For BTL", "e5": "Bayes' theorem",
           "e5p": "Write P(ill | positive) with Bayes' formula and check that it gives the same as the table in exercise 1. Try it on the page with the same values.",
           "e5r": "P(I | +) = P(+ | I) P(I) / [P(+ | I) P(I) + P(+ | H) P(H)] = 0.9 · 0.02 / (0.9 · 0.02 + 0.05 · 0.98) = 0.018 / 0.067 ≈ 26.9 %."},
}


def bayes(lang, sol):
    B = _B(); t = TX_BAYES[lang]; c = lambda v: B.cel(sol, v)
    mil = lambda n: f"{n:,}".replace(",", "," if lang == "en" else "\u202f")
    tab = taula(["", t["pos"], t["neg"], t["tot"]],
                [[f'<b>{t["mal"]}</b>', c("180"), c("20"), c("200")],
                 [f'<b>{t["sa"]}</b>', c("490"), c("9310"), c("9800")],
                 [f'<b>{t["tot"]}</b>', c("670"), c("9330"), mil(10000)]])
    cos = [
        f'<p class="intro">{t["intro"]}</p>',
        f'<h2>{t["b1"]}</h2>',
        B.ex(1, t["e1"], f'<p>{t["e1p"]}</p>{tab}'),
        B.ex(2, t["e2"], f'<p>{t["e2p"]}</p>' + B.resp(sol, t["e2r"], 3)),
        f'<h2>{t["b2"]}</h2>',
        B.ex(3, t["e3"], f'<p>{t["e3p"]}</p>' + B.resp(sol, t["e3r"], 3)),
        B.ex(4, t["e4"], f'<p>{t["e4p"]}</p>' + B.resp(sol, t["e4r"], 4)),
        f'<h2>{t["b3"]}</h2>',
        B.ex(5, t["e5"], f'<p>{t["e5p"]}</p>' + B.resp(sol, t["e5r"], 3)),
    ]
    return t["t"], B.cap(lang, t["t"], t["niv"], sol) + "".join(cos)


PRACTIQUES = {"monty-hall": monty, "cumpleanos": aniversaris, "buffon": buffon, "galton": galton, "falsos-positivos": bayes}

CLASSE = {
    "monty-hall": {
        "es": "Una sesión de 3.º o 4.º de ESO: jugar por parejas con tres cartas, juntar los datos de la clase, contar los casos en una tabla y pensar qué cambia con diez puertas o con un presentador que no sabe dónde está el coche.",
        "ca": "Una sessió de 3r o 4t d'ESO: jugar per parelles amb tres cartes, ajuntar les dades de la classe, comptar els casos en una taula i pensar què canvia amb deu portes o amb un presentador que no sap on és el cotxe.",
        "en": "One lesson for 3rd or 4th ESO: play in pairs with three cards, pool the class's data, count the cases in a table and think about what changes with ten doors or with a host who does not know where the car is.",
    },
    "cumpleanos": {
        "es": "Una sesión de 4.º de ESO: predecir, calcular la probabilidad de que nadie coincida, contar parejas, compararlo con coincidir con uno mismo y comprobarlo en clase sin apuntar ningún dato personal.",
        "ca": "Una sessió de 4t d'ESO: predir, calcular la probabilitat que ningú no coincideixi, comptar parelles, comparar-ho amb coincidir amb un mateix i comprovar-ho a classe sense apuntar cap dada personal.",
        "en": "One lesson for 4th ESO: predict, work out the probability that nobody shares, count pairs, compare it with someone sharing your own birthday and check it in class without writing down any personal data.",
    },
    "buffon": {
        "es": "Una sesión de 3.º de ESO a bachillerato con palillos y una hoja rayada: tirar, estimar π con los datos de toda la clase, ver por qué sale π con un dibujo y descubrir un resultado histórico demasiado bueno para ser verdad.",
        "ca": "Una sessió de 3r d'ESO a batxillerat amb escuradents i un full ratllat: llançar, estimar π amb les dades de tota la classe, veure per què surt π amb un dibuix i descobrir un resultat històric massa bo per ser veritat.",
        "en": "One lesson from 3rd ESO to BTL with toothpicks and a lined sheet: drop them, estimate π with the whole class's data, see why π appears with a drawing and uncover a historical result too good to be true.",
    },
    "galton": {
        "es": "Una sesión de 4.º de ESO o bachillerato: cada alumno lanza monedas como si fuera una bola de la máquina, la clase dibuja su campana y se compara con la binomial, la media, la desviación y la aproximación normal.",
        "ca": "Una sessió de 4t d'ESO o batxillerat: cada alumne llança monedes com si fos una bola de la màquina, la classe dibuixa la seva campana i es compara amb la binomial, la mitjana, la desviació i l'aproximació normal.",
        "en": "One lesson for 4th ESO or BTL: each student tosses coins as if they were a ball in the machine, the class draws its own bell and compares it with the binomial, the mean, the standard deviation and the normal approximation.",
    },
    "falsos-positivos": {
        "es": "Una sesión de 4.º de ESO o bachillerato con una tabla de 10 000 personas: cuántos positivos son de verdad, qué pasa al repetir la prueba o al cambiar la frecuencia de la enfermedad y, en bachillerato, la fórmula de Bayes.",
        "ca": "Una sessió de 4t d'ESO o batxillerat amb una taula de 10 000 persones: quants positius són de debò, què passa en repetir la prova o en canviar la freqüència de la malaltia i, a batxillerat, la fórmula de Bayes.",
        "en": "One lesson for 4th ESO or BTL with a table of 10,000 people: how many positives are real, what happens when the test is repeated or the disease is more common and, in BTL, Bayes' formula.",
    },
}
