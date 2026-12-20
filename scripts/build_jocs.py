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
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import jocs_guia  # noqa: E402  (la guia comuna de cada pàgina)
PREFIX = {"es": "", "ca": "/ca", "en": "/en"}
BASE = "https://alexreyes.es"
V = "202612201700"

T = {
    "es": {
        "inici": "Inicio", "doc": "Divulgación", "raco": "Juegos y curiosidades", "skip": "Saltar al contenido",
        "hub_desc": "Juegos de matemáticas para jugar en clase, con el proyector, o en casa, y curiosidades para pensar un rato.",
        "hub_p": "Juegos de matemáticas para jugar en clase, con el proyector, o en casa, y curiosidades para pensar un rato. Busca por tema o salta a una sección.",
        "jocs": "Juegos", "curios": "Curiosidades", "aviat": "próximamente",
        "curios_p": "Problemas curiosos, paradojas y números con historia.",
        "diana": "Cifras",
        "diana_sub": "juego de cálculo",
        "diana_desc": "Con seis números y las cuatro operaciones, llega al número objetivo o acércate lo máximo antes de que se acabe el tiempo.",
        "diana_p": "Sale un número objetivo, eliges los números por categorías y, con las cuatro operaciones, intentas llegar a él antes de que se acabe el tiempo.",
        "cats": [("Bajos", "1, 2, 3"), ("Medios", "4, 5, 6"), ("Altos", "7, 8, 9, 10"), ("Grandes", "25, 50, 75, 100"), ("Muy grandes", "150, 200, 250, 500")],
        "treu": "Sacar el objetivo",
        "nivell": "Nivel", "normal": "Normal", "dificil": "Difícil", "obj": "Objetivo", "tiempo": "Tiempo", "durada": "Tiempo por ronda", "so": "Sonido",
        "pantalla": "Pantalla completa", "nova": "Nueva partida",
        "desfes": "Deshacer", "millor": "Tu mejor número", "pausa": "Pausa", "acaba": "Ver la solución", "pista": "¿Se puede?",
        "regles": "Reglas",
        "regles_l": [
            "Primero sale el objetivo. Después eliges los números tocando las categorías: cada toque saca uno al azar. Cuando están todos, empieza el tiempo.",
            "Cada número se usa una sola vez. El resultado de cada operación pasa a ser un número más.",
            "Solo números naturales: nada de negativos ni de fracciones (la división tiene que ser exacta).",
            "Llegar al objetivo es una diana. Si además usas todos los números, es perfecto.",
            "Si nadie llega, gana quien se queda más cerca.",
            "Nivel difícil: siete números, una categoría más (150, 200, 250 y 500) y un objetivo del 1000 al 9999.",
            "En clase: el proyector enseña los números y el tiempo, cada uno lo intenta en su papel y, al acabar, se comparan los resultados con la mejor solución.",
        ],
        "como": "Cómo se juega en la pantalla",
        "como_p": "Cada operación va en una fila: arrastra o toca un número, un signo y otro número. Al completarla sale el resultado, que queda como un número más, y se abre otra fila. Toca una casilla para vaciarla; «Deshacer» quita la última operación.",
    },
    "ca": {
        "inici": "Inici", "doc": "Divulgació", "raco": "Jocs i curiositats", "skip": "Salta al contingut",
        "hub_desc": "Jocs de matemàtiques per jugar a classe, amb el projector, o a casa, i curiositats per pensar una estona.",
        "hub_p": "Jocs de matemàtiques per jugar a classe, amb el projector, o a casa, i curiositats per pensar una estona. Cerca per tema o salta a una secció.",
        "jocs": "Jocs", "curios": "Curiositats", "aviat": "aviat",
        "curios_p": "Problemes curiosos, paradoxes i nombres amb història.",
        "diana": "Xifres",
        "diana_sub": "joc de càlcul",
        "diana_desc": "Amb sis nombres i les quatre operacions, arriba al nombre objectiu o acosta-t'hi tant com puguis abans que s'acabi el temps.",
        "diana_p": "Surt un nombre objectiu, tries els nombres per categories i, amb les quatre operacions, intentes arribar-hi abans que s'acabi el temps.",
        "cats": [("Baixos", "1, 2, 3"), ("Mitjans", "4, 5, 6"), ("Alts", "7, 8, 9, 10"), ("Grans", "25, 50, 75, 100"), ("Molt grans", "150, 200, 250, 500")],
        "treu": "Treu l'objectiu",
        "nivell": "Nivell", "normal": "Normal", "dificil": "Difícil", "obj": "Objectiu", "tiempo": "Temps", "durada": "Temps per ronda", "so": "So",
        "pantalla": "Pantalla completa", "nova": "Partida nova",
        "desfes": "Desfés", "millor": "El teu millor nombre", "pausa": "Pausa", "acaba": "Mostra la solució", "pista": "S'hi pot arribar?",
        "regles": "Regles",
        "regles_l": [
            "Primer surt l'objectiu. Després tries els nombres tocant les categories: cada toc en treu un a l'atzar. Quan hi són tots, comença el temps.",
            "Cada nombre es fa servir un sol cop. El resultat de cada operació passa a ser un nombre més.",
            "Només nombres naturals: res de negatius ni de fraccions (la divisió ha de ser exacta).",
            "Arribar a l'objectiu és una diana. Si a més fas servir tots els nombres, és perfecte.",
            "Si no hi arriba ningú, guanya qui s'hi queda més a prop.",
            "Nivell difícil: set nombres, una categoria més (150, 200, 250 i 500) i un objectiu del 1000 al 9999.",
            "A classe: el projector ensenya els nombres i el temps, cadascú ho prova al seu paper i, en acabar, es comparen els resultats amb la millor solució.",
        ],
        "como": "Com es juga a la pantalla",
        "como_p": "Cada operació va en una fila: arrossega o toca un nombre, un signe i un altre nombre. En completar-la surt el resultat, que queda com un nombre més, i s'obre una altra fila. Toca una casella per buidar-la; «Desfés» treu l'última operació.",
    },
    "en": {
        "inici": "Home", "doc": "Outreach", "raco": "Games and curiosities", "skip": "Skip to content",
        "hub_desc": "Maths games to play in class, on the projector, or at home, and curiosities to think about for a while.",
        "hub_p": "Maths games to play in class, on the projector, or at home, and curiosities to think about for a while. Search by topic or jump to a section.",
        "jocs": "Games", "curios": "Curiosities", "aviat": "coming soon",
        "curios_p": "Curious problems, paradoxes and numbers with a story.",
        "diana": "Numbers",
        "diana_sub": "arithmetic game",
        "diana_desc": "With six numbers and the four operations, reach the target number or get as close as you can before time runs out.",
        "diana_p": "A target number comes out, you pick the numbers by category and, with the four operations, try to reach it before time runs out.",
        "cats": [("Low", "1, 2, 3"), ("Middle", "4, 5, 6"), ("High", "7, 8, 9, 10"), ("Big", "25, 50, 75, 100"), ("Very big", "150, 200, 250, 500")],
        "treu": "Draw the target",
        "nivell": "Level", "normal": "Normal", "dificil": "Hard", "obj": "Target", "tiempo": "Time", "durada": "Time per round", "so": "Sound",
        "pantalla": "Full screen", "nova": "New game",
        "desfes": "Undo", "millor": "Your best number", "pausa": "Pause", "acaba": "Show the solution", "pista": "Is it possible?",
        "regles": "Rules",
        "regles_l": [
            "First the target comes out. Then you pick the numbers by tapping the categories: each tap draws one at random. When they are all out, the clock starts.",
            "Each number can be used only once. The result of each operation becomes one more number.",
            "Whole numbers only: no negatives and no fractions (division must be exact).",
            "Reaching the target is a hit. If you also use every number, it's perfect.",
            "If nobody reaches it, whoever gets closest wins.",
            "Hard level: seven numbers, one more category (150, 200, 250 and 500) and a target from 1000 to 9999.",
            "In class: the projector shows the numbers and the time, everyone tries on paper and, at the end, the results are compared with the best solution.",
        ],
        "como": "How to play on screen",
        "como_p": "Each operation goes on a row: drag or tap a number, a sign and another number. When the row is full the result appears, becomes one more number, and a new row opens. Tap a box to empty it; “Undo” removes the last operation.",
    },
}
OG_LOCALE = {"es": "es_ES", "ca": "ca_ES", "en": "en_US"}

# ─── Els altres jocs i curiositats (l'Àlex, 16/12/2026): les tres portes
# (Monty Hall), la màquina de Galton i els ponts de Königsberg.
X = {
    "es": {
        "monty": "Las tres puertas", "monty_sub": "el problema de Monty Hall",
        "monty_desc": "Elige una puerta, el presentador abre otra con una cabra y decides si te quedas o cambias. ¿Qué estrategia gana más? Juega y simula miles de partidas.",
        "monty_p": "Detrás de una puerta hay un coche y detrás de las otras, cabras. Eliges una, el presentador (que sabe dónde está el coche) abre otra con una cabra y te deja cambiar. ¿Te quedas o cambias?",
        "portes": "Puertas", "queda_b": "Me quedo", "canvia_b": "Cambio", "altra": "Otra partida",
        "jo": "Tus partidas", "sim": "Simulación", "sim_p": "El ordenador juega muchas partidas a la vez, quedándose y cambiando, y dibuja cómo va la frecuencia de victorias de cada estrategia.",
        "simula": "Simular", "zero": "Poner a cero",
        "lleg_q": "quedarse", "lleg_c": "cambiar", "lleg_t": "las líneas discontinuas son la probabilidad teórica",
        "monty_per": "¿Por qué conviene cambiar?",
        "monty_per_l": [
            "Al principio aciertas el coche con probabilidad 1/3. Eso no cambia porque el presentador abra una puerta: él siempre puede abrir una con cabra.",
            "Si te quedas, ganas solo si habías acertado: 1/3. Si cambias, ganas justo cuando habías fallado: 2/3.",
            "Con más puertas se ve mejor: con 10, aciertas a la primera 1 de cada 10 veces y el presentador abre 8 cabras. Cambiar gana 9 de cada 10.",
            "En clase: que cada uno juegue diez partidas siempre con la misma estrategia y se junten los resultados de toda la clase antes de mirar la simulación.",
        ],
        "galton": "Máquina de Galton", "galton_sub": "de la binomial a la normal",
        "galton_desc": "Bolas que caen entre clavos y van a la izquierda o a la derecha: el histograma se acerca a la binomial y, con muchas filas, a la campana de Gauss.",
        "galton_p": "Cada bola choca con un clavo en cada fila y va a la derecha con probabilidad p. La casilla donde cae es el número de veces que ha ido a la derecha, una binomial B(n, p).",
        "files": "Filas", "veloc": "Velocidad", "binom": "Binomial", "normal": "Normal",
        "deixa": "Soltar", "cop": "de golpe", "buida": "Vaciar", "boles": "Bolas", "mitjana": "Media", "variancia": "Varianza",
        "galton_per": "Qué se ve",
        "galton_per_l": [
            "La casilla k (de 0 a n) recoge las bolas que han ido k veces a la derecha. Hay C(n, k) caminos que llegan a ella, por eso las del centro se llenan más: es el triángulo de Pascal.",
            "La probabilidad de caer en k es C(n, k)·pᵏ·(1−p)ⁿ⁻ᵏ: la línea verde, multiplicada por el número de bolas.",
            "La media se acerca a np y la varianza a np(1−p). Con muchas filas, la binomial se parece a la normal N(np, √(np(1−p))): la línea discontinua.",
            "Prueba p distinto de 0,5: la campana se desplaza y se vuelve asimétrica cuando hay pocas filas.",
        ],
        "kb": "Los puentes de Königsberg", "kb_sub": "grafos y caminos de Euler",
        "kb_desc": "¿Se puede pasear por Königsberg cruzando sus siete puentes una sola vez? Inténtalo en el mapa y en el grafo, y descubre la regla de Euler con más retos.",
        "kb_p": "En Königsberg había siete puentes que unían las dos orillas del río, una isla y otra porción de tierra. ¿Se puede dar un paseo que cruce cada puente exactamente una vez?",
        "repte": "Reto", "mapa": "Mapa", "graf": "Grafo", "graus": "Grados", "construeix": "Construir",
        "desfes": "Deshacer", "reinicia": "Volver a empezar", "pot": "¿Se puede? (Euler)",
        "reptes": [("konigsberg", "Los 7 puentes de Königsberg"), ("konigsberg8", "Königsberg con un puente más"), ("casa", "La casa (sin levantar el lápiz)"), ("estrella", "La estrella del pentágono"), ("quadrat", "El cuadrado con diagonales"), ("graella", "La cuadrícula"), ("buit", "Tu propio grafo")],
        "kb_per": "La idea de Euler",
        "kb_per_l": [
            "En 1736, Leonhard Euler se dio cuenta de que la forma del mapa no importa: solo qué tierras une cada puente. Cada tierra es un vértice y cada puente, una arista. Así nació la teoría de grafos.",
            "El grado de un vértice es el número de aristas que salen de él. Cada vez que pasas por un vértice entras y sales: gastas dos aristas.",
            "Por eso, en un grafo conexo, se puede recorrer cada arista una sola vez solo si hay 0 o 2 vértices de grado impar. Con 0 se acaba donde se empieza (circuito); con 2, se empieza en uno y se acaba en el otro.",
            "En Königsberg las cuatro tierras tienen grado impar (3, 3, 5 y 3): no se puede. Con «Construir» puedes añadir un puente y ver que con uno más ya sale.",
        ],
    },
    "ca": {
        "monty": "Les tres portes", "monty_sub": "el problema de Monty Hall",
        "monty_desc": "Tries una porta, el presentador n'obre una altra amb una cabra i decideixes si et quedes la teva o canvies. Quina estratègia guanya més? Juga i simula milers de partides.",
        "monty_p": "Darrere d'una porta hi ha un cotxe i darrere de les altres, cabres. En tries una, el presentador (que sap on és el cotxe) n'obre una altra amb una cabra i et deixa canviar. Et quedes la teva o canvies?",
        "portes": "Portes", "queda_b": "Em quedo la meva", "canvia_b": "Canvio", "altra": "Una altra partida",
        "jo": "Les teves partides", "sim": "Simulació", "sim_p": "L'ordinador juga moltes partides alhora, quedant-se la porta i canviant, i dibuixa com va la freqüència de victòries de cada estratègia.",
        "simula": "Simula", "zero": "Posa a zero",
        "lleg_q": "quedar-se", "lleg_c": "canviar", "lleg_t": "les línies discontínues són la probabilitat teòrica",
        "monty_per": "Per què convé canviar?",
        "monty_per_l": [
            "Al principi encertes el cotxe amb probabilitat 1/3. Això no canvia perquè el presentador obri una porta: ell sempre en pot obrir una amb cabra.",
            "Si et quedes la teva, només guanyes si havies encertat: 1/3. Si canvies, guanyes just quan havies fallat: 2/3.",
            "Amb més portes es veu millor: amb 10, encertes a la primera 1 de cada 10 vegades i el presentador obre 8 cabres. Canviar guanya 9 de cada 10.",
            "A classe: que cadascú jugui deu partides sempre amb la mateixa estratègia i s'ajuntin els resultats de tota la classe abans de mirar la simulació.",
        ],
        "galton": "Màquina de Galton", "galton_sub": "de la binomial a la normal",
        "galton_desc": "Boles que cauen entre claus i van a l'esquerra o a la dreta: l'histograma s'acosta a la binomial i, amb moltes files, a la campana de Gauss.",
        "galton_p": "Cada bola xoca amb un clau a cada fila i va a la dreta amb probabilitat p. La casella on cau és el nombre de vegades que ha anat a la dreta, una binomial B(n, p).",
        "files": "Files", "veloc": "Velocitat", "binom": "Binomial", "normal": "Normal",
        "deixa": "Deixa anar", "cop": "de cop", "buida": "Buida", "boles": "Boles", "mitjana": "Mitjana", "variancia": "Variància",
        "galton_per": "Què s'hi veu",
        "galton_per_l": [
            "La casella k (de 0 a n) recull les boles que han anat k vegades a la dreta. Hi arriben C(n, k) camins, per això les del centre s'omplen més: és el triangle de Pascal.",
            "La probabilitat de caure a k és C(n, k)·pᵏ·(1−p)ⁿ⁻ᵏ: la línia verda, multiplicada pel nombre de boles.",
            "La mitjana s'acosta a np i la variància a np(1−p). Amb moltes files, la binomial s'assembla a la normal N(np, √(np(1−p))): la línia discontínua.",
            "Prova una p diferent de 0,5: la campana es desplaça i es torna asimètrica quan hi ha poques files.",
        ],
        "kb": "Els ponts de Königsberg", "kb_sub": "grafs i camins d'Euler",
        "kb_desc": "Es pot passejar per Königsberg creuant els seus set ponts un sol cop? Prova-ho al mapa i al graf, i descobreix la regla d'Euler amb més reptes.",
        "kb_p": "A Königsberg hi havia set ponts que unien les dues ribes del riu, una illa i una altra porció de terra. Es pot fer un passeig que creui cada pont exactament un cop?",
        "repte": "Repte", "mapa": "Mapa", "graf": "Graf", "graus": "Graus", "construeix": "Construeix",
        "desfes": "Desfés", "reinicia": "Torna a començar", "pot": "Es pot? (Euler)",
        "reptes": [("konigsberg", "Els 7 ponts de Königsberg"), ("konigsberg8", "Königsberg amb un pont més"), ("casa", "La casa (sense aixecar el llapis)"), ("estrella", "L'estrella del pentàgon"), ("quadrat", "El quadrat amb diagonals"), ("graella", "La quadrícula"), ("buit", "El teu propi graf")],
        "kb_per": "La idea d'Euler",
        "kb_per_l": [
            "El 1736, Leonhard Euler es va adonar que la forma del mapa no importa: només quines terres uneix cada pont. Cada terra és un vèrtex i cada pont, una aresta. Així va néixer la teoria de grafs.",
            "El grau d'un vèrtex és el nombre d'arestes que en surten. Cada cop que passes per un vèrtex hi entres i en surts: gastes dues arestes.",
            "Per això, en un graf connex, només es pot recórrer cada aresta un sol cop si hi ha 0 o 2 vèrtexs de grau senar. Amb 0 s'acaba on es comença (circuit); amb 2, es comença en un i s'acaba a l'altre.",
            "A Königsberg les quatre terres tenen grau senar (3, 3, 5 i 3): no es pot. Amb «Construeix» pots afegir un pont i veure que amb un més ja surt.",
        ],
    },
    "en": {
        "monty": "The three doors", "monty_sub": "the Monty Hall problem",
        "monty_desc": "Pick a door, the host opens another one with a goat and you decide whether to stick or switch. Which strategy wins more often? Play and simulate thousands of games.",
        "monty_p": "Behind one door there is a car and behind the others, goats. You pick one, the host (who knows where the car is) opens another door with a goat and lets you switch. Do you stick or switch?",
        "portes": "Doors", "queda_b": "I'll stick", "canvia_b": "I'll switch", "altra": "Play again",
        "jo": "Your games", "sim": "Simulation", "sim_p": "The computer plays many games at once, sticking and switching, and plots how the winning frequency of each strategy evolves.",
        "simula": "Simulate", "zero": "Reset",
        "lleg_q": "stick", "lleg_c": "switch", "lleg_t": "the dashed lines are the theoretical probability",
        "monty_per": "Why is it better to switch?",
        "monty_per_l": [
            "At first you pick the car with probability 1/3. That does not change when the host opens a door: he can always open one with a goat.",
            "If you stick, you win only if you had picked right: 1/3. If you switch, you win exactly when you had picked wrong: 2/3.",
            "It is easier to see with more doors: with 10, you pick right first time 1 in 10 times and the host opens 8 goats. Switching wins 9 times in 10.",
            "In class: everyone plays ten games always with the same strategy, and the whole class pools the results before looking at the simulation.",
        ],
        "galton": "Galton board", "galton_sub": "from the binomial to the normal",
        "galton_desc": "Balls falling between pegs, going left or right: the histogram approaches the binomial and, with many rows, the bell curve.",
        "galton_p": "Each ball hits one peg in every row and goes right with probability p. The bin where it lands is the number of times it went right, a binomial B(n, p).",
        "files": "Rows", "veloc": "Speed", "binom": "Binomial", "normal": "Normal",
        "deixa": "Drop", "cop": "at once", "buida": "Clear", "boles": "Balls", "mitjana": "Mean", "variancia": "Variance",
        "galton_per": "What you see",
        "galton_per_l": [
            "Bin k (from 0 to n) collects the balls that went right k times. C(n, k) paths lead to it, which is why the middle bins fill up more: it is Pascal's triangle.",
            "The probability of landing in k is C(n, k)·pᵏ·(1−p)ⁿ⁻ᵏ: the green line, multiplied by the number of balls.",
            "The mean approaches np and the variance np(1−p). With many rows the binomial looks like the normal N(np, √(np(1−p))): the dashed line.",
            "Try p other than 0.5: the bell shifts and becomes lopsided when there are few rows.",
        ],
        "kb": "The bridges of Königsberg", "kb_sub": "graphs and Euler paths",
        "kb_desc": "Can you walk through Königsberg crossing each of its seven bridges exactly once? Try it on the map and on the graph, and discover Euler's rule with more challenges.",
        "kb_p": "Königsberg had seven bridges joining the two banks of the river, an island and another piece of land. Is there a walk that crosses every bridge exactly once?",
        "repte": "Challenge", "mapa": "Map", "graf": "Graph", "graus": "Degrees", "construeix": "Build",
        "desfes": "Undo", "reinicia": "Start again", "pot": "Can it be done? (Euler)",
        "reptes": [("konigsberg", "The 7 bridges of Königsberg"), ("konigsberg8", "Königsberg with one more bridge"), ("casa", "The house (without lifting the pencil)"), ("estrella", "The pentagon star"), ("quadrat", "The square with diagonals"), ("graella", "The grid"), ("buit", "Your own graph")],
        "kb_per": "Euler's idea",
        "kb_per_l": [
            "In 1736 Leonhard Euler realised that the shape of the map does not matter: only which pieces of land each bridge joins. Each piece of land is a vertex and each bridge an edge. That is how graph theory was born.",
            "The degree of a vertex is the number of edges leaving it. Every time you pass through a vertex you go in and out: you use up two edges.",
            "So, in a connected graph, you can travel along every edge exactly once only if there are 0 or 2 vertices of odd degree. With 0 you finish where you start (a circuit); with 2 you start at one and finish at the other.",
            "In Königsberg all four pieces of land have odd degree (3, 3, 5 and 3): it can't be done. With “Build” you can add a bridge and see that with one more it works.",
        ],
    },
}


def plec(titol, llista):
    lis = "\n".join(f"        <li>{x}</li>" for x in llista)
    return f"""
    <details class="dn-regles">
      <summary>{titol}</summary>
      <ul>
{lis}
      </ul>
    </details>
"""


def capcalera(lang, nom, intro):
    t = T[lang]
    return f"""
    <div class="page-header dn-cap">
      <span class="section-label">{t["raco"]}</span>
      <h1 style="margin:0.3rem 0 0.5rem">{nom}</h1>
      <p class="jc-intro">{intro}</p>
    </div>
"""


def migues(lang):
    t = T[lang]; p = PREFIX[lang]
    return [(t["inici"], f"{p}/"), (t["doc"], f"{p}/notas/"), (t["raco"], f"{p}/docencia/juegos/")]


def monty(lang):
    x = X[lang]
    portes = "".join(f'<button type="button" data-n="{n}">{n}</button>' for n in (3, 5, 10))
    sims = "".join(f'<button type="button" class="btn btn-secondary" data-sim="{n}">{x["simula"]} {n:,}</button>'.replace(",", "." if lang != "en" else ",") for n in (100, 1000, 10000))
    cos = capcalera(lang, x["monty"], x["monty_p"]) + f"""
    <div id="monty" class="jc-app mh" data-fase="tria">
      <div class="dn-eines">
        <span class="dn-camp">{x["portes"]}</span>
        <div class="dn-nivell" role="group" aria-label="{x["portes"]}">{portes}</div>
      </div>
      <p class="mh-msg" id="mh-msg" role="status"></p>
      <div class="mh-portes" id="mh-portes"></div>
      <div class="dn-accions">
        <button type="button" class="btn btn-secondary" id="mh-queda">{x["queda_b"]}</button>
        <button type="button" class="btn dn-primari" id="mh-canvia">{x["canvia_b"]}</button>
        <button type="button" class="btn dn-primari" id="mh-altra">{x["altra"]}</button>
      </div>

      <section class="mh-recompte">
        <div>
          <h2>{x["jo"]}</h2>
          <div id="mh-jo"></div>
          <button type="button" class="btn btn-secondary mh-zero" id="mh-zero-jo">{x["zero"]}</button>
        </div>
        <div>
          <h2>{x["sim"]}</h2>
          <p class="mh-nota">{x["sim_p"]}</p>
          <div class="dn-accions">{sims}</div>
          <div id="mh-sim"></div>
          <canvas class="mh-graf" id="mh-graf"></canvas>
          <p class="mh-llegenda"><span class="mh-l-c">{x["lleg_c"]}</span> <span class="mh-l-q">{x["lleg_q"]}</span> · {x["lleg_t"]}</p>
          <button type="button" class="btn btn-secondary mh-zero" id="mh-zero-sim">{x["zero"]}</button>
        </div>
      </section>
    </div>
""" + plec(x["monty_per"], x["monty_per_l"])
    return pagina(lang, "/docencia/juegos/monty-hall/", x["monty"], x["monty_desc"], migues(lang), cos,
                  extra_head=f'<script defer src="/assets/js/monty.js?v={V}"></script>\n')


def galton(lang):
    x = X[lang]
    cos = capcalera(lang, x["galton"], x["galton_p"]) + f"""
    <div id="galton" class="jc-app gl">
      <div class="dn-eines">
        <label class="dn-camp">{x["files"]} <input type="range" id="gl-n" min="3" max="16" step="1" value="10"> <b id="gl-n-val">10</b></label>
        <label class="dn-camp">p <input type="range" id="gl-p" min="0.05" max="0.95" step="0.05" value="0.5"> <b id="gl-p-val">0,50</b></label>
        <label class="dn-camp">{x["veloc"]} <select id="gl-veloc"><option value="0.5">½×</option><option value="1" selected>1×</option><option value="2">2×</option><option value="4">4×</option></select></label>
        <label class="dn-camp"><input type="checkbox" id="gl-binom" checked> <span class="gl-l-b">{x["binom"]}</span></label>
        <label class="dn-camp"><input type="checkbox" id="gl-normal"> <span class="gl-l-n">{x["normal"]}</span></label>
      </div>
      <canvas class="gl-canvas" id="gl-canvas"></canvas>
      <div class="dn-accions">
        <button type="button" class="btn dn-primari" data-deixa="1">{x["deixa"]} 1</button>
        <button type="button" class="btn btn-secondary" data-deixa="10">{x["deixa"]} 10</button>
        <button type="button" class="btn btn-secondary" data-deixa="100">{x["deixa"]} 100</button>
        <button type="button" class="btn btn-secondary" data-cop="1000">1000 {x["cop"]}</button>
        <button type="button" class="btn btn-secondary" id="gl-zero">{x["buida"]}</button>
      </div>
      <dl class="gl-dades">
        <div><dt>{x["boles"]}</dt><dd id="gl-total">0</dd></div>
        <div><dt>{x["mitjana"]}</dt><dd id="gl-mitjana">—</dd></div>
        <div><dt>{x["variancia"]}</dt><dd id="gl-var">—</dd></div>
      </dl>
    </div>
""" + plec(x["galton_per"], x["galton_per_l"])
    return pagina(lang, "/docencia/juegos/galton/", x["galton"], x["galton_desc"], migues(lang), cos,
                  extra_head=f'<script defer src="/assets/js/galton.js?v={V}"></script>\n')


def konigsberg(lang):
    x = X[lang]
    opts = "".join(f'<option value="{k}">{n}</option>' for k, n in x["reptes"])
    cos = capcalera(lang, x["kb"], x["kb_p"]) + f"""
    <div id="konigsberg" class="jc-app kb">
      <div class="dn-eines">
        <label class="dn-camp"><span class="dn-lab">{x["repte"]}</span> <select id="kb-repte" aria-label="{x["repte"]}">{opts}</select></label>
        <div class="dn-nivell" id="kb-vista" role="group"><button type="button" data-vista="mapa">{x["mapa"]}</button><button type="button" data-vista="graf">{x["graf"]}</button></div>
        <label class="dn-camp"><input type="checkbox" id="kb-graus"> {x["graus"]}</label>
        <button type="button" class="btn btn-secondary kb-constr" id="kb-construeix">{x["construeix"]}</button>
      </div>
      <p class="kb-msg" id="kb-msg" role="status"></p>
      <svg class="kb-svg" id="kb-svg" viewBox="0 0 600 400" role="img" aria-label="{x["kb"]}"></svg>
      <div class="dn-accions">
        <button type="button" class="btn btn-secondary" id="kb-desfes">{x["desfes"]}</button>
        <button type="button" class="btn btn-secondary" id="kb-reinicia">{x["reinicia"]}</button>
        <button type="button" class="btn dn-primari" id="kb-pot">{x["pot"]}</button>
      </div>
      <p class="kb-euler" id="kb-euler" role="status"></p>
    </div>
""" + plec(x["kb_per"], x["kb_per_l"])
    return pagina(lang, "/docencia/juegos/konigsberg/", x["kb"], x["kb_desc"], migues(lang), cos,
                  extra_head=f'<script defer src="/assets/js/konigsberg.js?v={V}"></script>\n')

# ─── La tercera tanda (l'Àlex, 16/12/2026, «hazlos todos»): Hanoi, Collatz,
# l'aniversari, Buffon, el joc del caos i el Nim.
Y = {
    "es": {
        "hanoi": "Las torres de Hanói", "hanoi_sub": "recursión y potencias de 2",
        "hanoi_desc": "Pasa la torre de discos a la última varilla moviendo uno cada vez y sin poner nunca uno grande sobre uno pequeño. ¿Lo haces en el mínimo de movimientos?",
        "hanoi_p": "Pasa toda la torre a la varilla de la derecha. Solo se mueve un disco cada vez, el de arriba, y nunca puede quedar sobre uno más pequeño.",
        "discos": "Discos", "mov": "Movimientos", "minim": "Mínimo", "resol": "Ver la solución", "nova": "Empezar de nuevo",
        "hanoi_per": "La idea", "hanoi_per_l": [
            "Para mover n discos: mueve los n − 1 de arriba a la varilla del medio, mueve el grande a la derecha y vuelve a poner los n − 1 encima. Es una receta recursiva.",
            "Si M(n) son los movimientos mínimos, M(n) = 2·M(n − 1) + 1 y M(1) = 1, así que M(n) = 2ⁿ − 1: 7 con 3 discos, 15 con 4, 255 con 8.",
            "Cuenta la leyenda que unos monjes mueven 64 discos de oro. A un movimiento por segundo, 2⁶⁴ − 1 segundos son unos 585 000 millones de años.",
            "Truco: el disco más pequeño se mueve uno sí y uno no, siempre en el mismo sentido.",
        ],
        "collatz": "La conjetura de Collatz", "collatz_sub": "3n + 1",
        "collatz_desc": "Si un número es par, divídelo entre 2; si es impar, multiplícalo por 3 y súmale 1. ¿Siempre se llega a 1? Mira la trayectoria de cualquier número y los récords.",
        "collatz_p": "Elige un número. Si es par, divídelo entre 2; si es impar, multiplícalo por 3 y súmale 1. Repite. La conjetura dice que siempre se acaba en 1, pero nadie lo ha demostrado.",
        "numero": "Número", "mira": "Ver", "atzar": "Al azar", "passos": "Tiempo de vuelo (pasos)", "altura": "Altura máxima", "log": "Escala logarítmica",
        "fins": "Todos los números hasta", "nuvol": "Tiempo de vuelo de cada número",
        "collatz_per": "Para saber más", "collatz_per_l": [
            "Lothar Collatz la propuso en 1937. Se ha comprobado con ordenador hasta números de más de veinte cifras, pero sigue sin demostrarse.",
            "El 27 tarda 111 pasos y sube hasta 9232 antes de bajar: por eso se habla de trayectorias de «granizo».",
            "En los puntos rojos, cada número que tarda más que todos los anteriores: los récords de tiempo de vuelo.",
        ],
        "collatz_notes": "En esta web hay notas sobre Collatz: ",
        "aniv": "La paradoja del cumpleaños", "aniv_sub": "probabilidad que engaña",
        "aniv_desc": "¿Cuántas personas hacen falta para que sea más probable que no que dos cumplan años el mismo día? Muchas menos de las que parece: 23.",
        "aniv_p": "En un grupo de n personas, ¿qué probabilidad hay de que dos cumplan años el mismo día? Con 23 ya pasa del 50 %, y con 50, del 97 %.",
        "persones": "Personas", "prob": "Probabilidad", "fes": "Hacer un grupo", "simula": "Simular",
        "classe": "Nuestra clase", "aniv_per": "Por qué son tan pocas", "aniv_per_l": [
            "Es más fácil calcular lo contrario: que todos cumplan en días distintos. El segundo tiene 364 de 365 días libres, el tercero 363… P(ninguna coincidencia) = 365·364·…·(365 − n + 1) / 365ⁿ.",
            "Lo que cuenta no son las personas sino las parejas: con 23 personas hay 23·22/2 = 253 parejas, y cada una puede coincidir.",
            "Se supone que todos los días son igual de probables y se olvida el 29 de febrero. En la realidad, los nacimientos no se reparten igual y la probabilidad aún es algo mayor.",
            "En clase: apuntad los cumpleaños de todos y comprobad si coincide alguno; con 25 o 30 alumnos es más probable que sí.",
        ],
        "buffon": "La aguja de Buffon", "buffon_sub": "π con agujas",
        "buffon_desc": "Tira agujas sobre un suelo de rayas paralelas: la proporción de las que tocan una raya permite estimar π.",
        "buffon_p": "Se tiran agujas al azar sobre un suelo con rayas paralelas. La probabilidad de que una aguja toque una raya depende de π, así que contándolas se puede estimar π.",
        "llarg": "Largo de la aguja (l/d)", "tira": "Tirar", "pluja": "Lluvia de agujas", "buida": "Vaciar",
        "agulles": "Agujas", "toquen": "Tocan una raya", "estimacio": "Estimación de π", "pteo": "Probabilidad teórica 2l/(πd)",
        "buffon_per": "De dónde sale", "buffon_per_l": [
            "Georges-Louis Leclerc, conde de Buffon, planteó el problema en 1733: agujas de largo l sobre rayas separadas d, con l ≤ d.",
            "La aguja toca una raya según la distancia de su centro a la raya más cercana y su ángulo. Integrando se obtiene P = 2l/(πd).",
            "Despejando, π ≈ 2l·N / (d·C), con N agujas tiradas y C que tocan. Converge despacio: el error baja como 1/√N.",
            "En rojo, las agujas que tocan una raya; en verde, las que no.",
        ],
        "caos": "El juego del caos", "caos_sub": "fractales al azar",
        "caos_desc": "Elige un vértice al azar, avanza la mitad del camino hacia él y marca el punto. Repítelo miles de veces y aparece el triángulo de Sierpinski.",
        "caos_p": "Desde un punto cualquiera, elige un vértice al azar y avanza una fracción r del camino hacia él. Marca el punto y repite. Con un triángulo y r = 1/2, el azar dibuja un fractal.",
        "costats": "Vértices", "r": "Fracción r", "norep": "No repetir el mismo vértice", "pas": "Un paso", "corre": "Dibujar sin parar", "punts": "Puntos",
        "caos_per": "Qué pasa", "caos_per_l": [
            "Con un triángulo y r = 1/2 sale el triángulo de Sierpinski: cada triángulo tiene tres copias de sí mismo a la mitad de tamaño.",
            "Con un cuadrado y r = 1/2 se llena todo el cuadrado, sin dibujo. Pero si no se puede repetir el mismo vértice dos veces seguidas, aparece otro fractal.",
            "Con el pentágono, r ≈ 0,618 (el número áureo menos 1), y con el hexágono, r ≈ 2/3, salen copos de polígonos.",
            "Puedes tocar el lienzo para elegir el punto de partida. Los primeros puntos no se dibujan: da igual dónde empieces.",
        ],
        "nim": "El Nim", "nim_sub": "la estrategia ganadora en binario",
        "nim_desc": "Por turnos, quita tantas fichas como quieras de un solo montón; quien se lleva la última gana. Juega contra el ordenador y descubre su secreto: la suma nim.",
        "nim_p": "Por turnos, cada jugador quita tantas fichas como quiera de un solo montón. Quien se lleva la última ficha gana. Toca una ficha para llevarte esa y las de su derecha.",
        "rival": "Rival", "facil": "Ordenador fácil", "dificil_o": "Ordenador experto", "huma": "Dos personas",
        "comenca": "Empieza", "tu": "Tú", "ordi": "Ordenador", "inici": "Montones",
        "inicis": [("1357", "1, 3, 5, 7"), ("345", "3, 4, 5"), ("atzar", "al azar")], "veure": "Ver la suma nim",
        "nim_per": "El secreto", "nim_per_l": [
            "Escribe cada montón en binario y suma las columnas sin llevar: cada columna da 1 si tiene un número impar de unos. Es la suma nim (el XOR).",
            "Si la suma nim es 0, cualquier jugada la deja distinta de 0. Si no es 0, siempre hay una jugada que la deja en 0.",
            "Por eso gana quien consigue dejar siempre la suma nim en 0: al final deja 0 fichas. El ordenador experto juega así.",
            "Con 1, 3, 5 y 7 la suma nim es 0: si empiezas tú contra el experto, pierdes. Prueba a empezar después.",
        ],
    },
    "ca": {
        "hanoi": "Les torres de Hanoi", "hanoi_sub": "recursió i potències de 2",
        "hanoi_desc": "Passa la torre de discos a l'última vareta movent-ne un cada cop i sense posar-ne mai un de gran sobre un de petit. Ho fas en el mínim de moviments?",
        "hanoi_p": "Passa tota la torre a la vareta de la dreta. Només es mou un disc cada cop, el de dalt, i mai no pot quedar sobre un de més petit.",
        "discos": "Discos", "mov": "Moviments", "minim": "Mínim", "resol": "Mostra la solució", "nova": "Torna a començar",
        "hanoi_per": "La idea", "hanoi_per_l": [
            "Per moure n discos: mou els n − 1 de dalt a la vareta del mig, mou el gran a la dreta i torna a posar els n − 1 a sobre. És una recepta recursiva.",
            "Si M(n) són els moviments mínims, M(n) = 2·M(n − 1) + 1 i M(1) = 1, així que M(n) = 2ⁿ − 1: 7 amb 3 discos, 15 amb 4, 255 amb 8.",
            "Diu la llegenda que uns monjos mouen 64 discos d'or. A un moviment per segon, 2⁶⁴ − 1 segons són uns 585.000 milions d'anys.",
            "Truc: el disc més petit es mou un cop sí i un cop no, sempre en el mateix sentit.",
        ],
        "collatz": "La conjectura de Collatz", "collatz_sub": "3n + 1",
        "collatz_desc": "Si un nombre és parell, divideix-lo entre 2; si és senar, multiplica'l per 3 i suma-hi 1. S'arriba sempre a 1? Mira la trajectòria de qualsevol nombre i els rècords.",
        "collatz_p": "Tria un nombre. Si és parell, divideix-lo entre 2; si és senar, multiplica'l per 3 i suma-hi 1. Repeteix. La conjectura diu que sempre s'acaba a 1, però ningú no ho ha demostrat.",
        "numero": "Nombre", "mira": "Mira", "atzar": "A l'atzar", "passos": "Temps de vol (passos)", "altura": "Altura màxima", "log": "Escala logarítmica",
        "fins": "Tots els nombres fins a", "nuvol": "Temps de vol de cada nombre",
        "collatz_per": "Per saber-ne més", "collatz_per_l": [
            "Lothar Collatz la va proposar el 1937. S'ha comprovat amb ordinador fins a nombres de més de vint xifres, però encara no s'ha demostrat.",
            "El 27 triga 111 passos i puja fins a 9232 abans de baixar: per això es parla de trajectòries de «calamarsa».",
            "Als punts vermells, cada nombre que triga més que tots els anteriors: els rècords de temps de vol.",
        ],
        "collatz_notes": "En aquesta web hi ha notes sobre Collatz: ",
        "aniv": "La paradoxa de l'aniversari", "aniv_sub": "probabilitat que enganya",
        "aniv_desc": "Quantes persones calen perquè sigui més probable que sí que no que dues facin anys el mateix dia? Moltes menys de les que sembla: 23.",
        "aniv_p": "En un grup de n persones, quina probabilitat hi ha que dues facin anys el mateix dia? Amb 23 ja passa del 50 %, i amb 50, del 97 %.",
        "persones": "Persones", "prob": "Probabilitat", "fes": "Fes un grup", "simula": "Simula",
        "classe": "La nostra classe", "aniv_per": "Per què en són tan poques", "aniv_per_l": [
            "És més fàcil calcular el contrari: que tothom faci anys en dies diferents. El segon té 364 de 365 dies lliures, el tercer 363… P(cap coincidència) = 365·364·…·(365 − n + 1) / 365ⁿ.",
            "El que compta no són les persones sinó les parelles: amb 23 persones hi ha 23·22/2 = 253 parelles, i cadascuna pot coincidir.",
            "Se suposa que tots els dies són igual de probables i s'oblida el 29 de febrer. A la realitat, els naixements no es reparteixen igual i la probabilitat encara és una mica més gran.",
            "A classe: apunteu els aniversaris de tothom i mireu si en coincideix algun; amb 25 o 30 alumnes és més probable que sí.",
        ],
        "buffon": "L'agulla de Buffon", "buffon_sub": "π amb agulles",
        "buffon_desc": "Llança agulles sobre un terra de ratlles paral·leles: la proporció de les que toquen una ratlla permet estimar π.",
        "buffon_p": "Es llancen agulles a l'atzar sobre un terra amb ratlles paral·leles. La probabilitat que una agulla toqui una ratlla depèn de π, així que comptant-les es pot estimar π.",
        "llarg": "Llargada de l'agulla (l/d)", "tira": "Llança", "pluja": "Pluja d'agulles", "buida": "Buida",
        "agulles": "Agulles", "toquen": "Toquen una ratlla", "estimacio": "Estimació de π", "pteo": "Probabilitat teòrica 2l/(πd)",
        "buffon_per": "D'on surt", "buffon_per_l": [
            "Georges-Louis Leclerc, comte de Buffon, va plantejar el problema el 1733: agulles de llargada l sobre ratlles separades d, amb l ≤ d.",
            "L'agulla toca una ratlla segons la distància del seu centre a la ratlla més propera i el seu angle. Integrant s'obté P = 2l/(πd).",
            "Aïllant, π ≈ 2l·N / (d·C), amb N agulles llançades i C que toquen. Convergeix a poc a poc: l'error baixa com 1/√N.",
            "En vermell, les agulles que toquen una ratlla; en verd, les que no.",
        ],
        "caos": "El joc del caos", "caos_sub": "fractals a l'atzar",
        "caos_desc": "Tria un vèrtex a l'atzar, avança la meitat del camí cap a ell i marca el punt. Repeteix-ho milers de vegades i apareix el triangle de Sierpinski.",
        "caos_p": "Des d'un punt qualsevol, tria un vèrtex a l'atzar i avança una fracció r del camí cap a ell. Marca el punt i repeteix. Amb un triangle i r = 1/2, l'atzar dibuixa un fractal.",
        "costats": "Vèrtexs", "r": "Fracció r", "norep": "No repetir el mateix vèrtex", "pas": "Un pas", "corre": "Dibuixa sense parar", "punts": "Punts",
        "caos_per": "Què passa", "caos_per_l": [
            "Amb un triangle i r = 1/2 surt el triangle de Sierpinski: cada triangle té tres còpies de si mateix a la meitat de mida.",
            "Amb un quadrat i r = 1/2 s'omple tot el quadrat, sense dibuix. Però si no es pot repetir el mateix vèrtex dos cops seguits, apareix un altre fractal.",
            "Amb el pentàgon, r ≈ 0,618 (el nombre auri menys 1), i amb l'hexàgon, r ≈ 2/3, surten flocs de polígons.",
            "Pots tocar el llenç per triar el punt de partida. Els primers punts no es dibuixen: tant és on comencis.",
        ],
        "nim": "El Nim", "nim_sub": "l'estratègia guanyadora en binari",
        "nim_desc": "Per torns, treu tantes fitxes com vulguis d'un sol munt; qui s'emporta l'última guanya. Juga contra l'ordinador i descobreix el seu secret: la suma nim.",
        "nim_p": "Per torns, cada jugador treu tantes fitxes com vulgui d'un sol munt. Qui s'emporta l'última fitxa guanya. Toca una fitxa per emportar-te aquesta i les de la dreta.",
        "rival": "Rival", "facil": "Ordinador fàcil", "dificil_o": "Ordinador expert", "huma": "Dues persones",
        "comenca": "Comença", "tu": "Tu", "ordi": "Ordinador", "inici": "Munts",
        "inicis": [("1357", "1, 3, 5, 7"), ("345", "3, 4, 5"), ("atzar", "a l'atzar")], "veure": "Mostra la suma nim",
        "nim_per": "El secret", "nim_per_l": [
            "Escriu cada munt en binari i suma les columnes sense portar-ne: cada columna dona 1 si té un nombre senar d'uns. És la suma nim (el XOR).",
            "Si la suma nim és 0, qualsevol jugada la deixa diferent de 0. Si no és 0, sempre hi ha una jugada que la deixa a 0.",
            "Per això guanya qui aconsegueix deixar sempre la suma nim a 0: al final deixa 0 fitxes. L'ordinador expert juga així.",
            "Amb 1, 3, 5 i 7 la suma nim és 0: si comences tu contra l'expert, perds. Prova de començar després.",
        ],
    },
    "en": {
        "hanoi": "The towers of Hanoi", "hanoi_sub": "recursion and powers of 2",
        "hanoi_desc": "Move the tower of discs to the last rod one disc at a time, never putting a big disc on a smaller one. Can you do it in the minimum number of moves?",
        "hanoi_p": "Move the whole tower to the right-hand rod. Only one disc moves at a time, the top one, and it can never sit on a smaller disc.",
        "discos": "Discs", "mov": "Moves", "minim": "Minimum", "resol": "Show the solution", "nova": "Start again",
        "hanoi_per": "The idea", "hanoi_per_l": [
            "To move n discs: move the top n − 1 to the middle rod, move the big one to the right and put the n − 1 back on top. It is a recursive recipe.",
            "If M(n) is the minimum number of moves, M(n) = 2·M(n − 1) + 1 and M(1) = 1, so M(n) = 2ⁿ − 1: 7 with 3 discs, 15 with 4, 255 with 8.",
            "Legend says some monks are moving 64 golden discs. At one move per second, 2⁶⁴ − 1 seconds is about 585 billion years.",
            "Tip: the smallest disc moves every other turn, always in the same direction.",
        ],
        "collatz": "The Collatz conjecture", "collatz_sub": "3n + 1",
        "collatz_desc": "If a number is even, halve it; if it is odd, multiply by 3 and add 1. Do you always reach 1? See the path of any number and the records.",
        "collatz_p": "Pick a number. If it is even, halve it; if it is odd, multiply it by 3 and add 1. Repeat. The conjecture says you always end at 1, but nobody has proved it.",
        "numero": "Number", "mira": "Show", "atzar": "Random", "passos": "Flight time (steps)", "altura": "Highest point", "log": "Log scale",
        "fins": "All numbers up to", "nuvol": "Flight time of each number",
        "collatz_per": "To find out more", "collatz_per_l": [
            "Lothar Collatz proposed it in 1937. It has been checked by computer for numbers with more than twenty digits, but it is still unproven.",
            "27 takes 111 steps and climbs to 9232 before coming down: that is why people talk about “hailstone” sequences.",
            "The red dots are the numbers that take longer than every number before them: the flight-time records.",
        ],
        "collatz_notes": "This site has notes on Collatz: ",
        "aniv": "The birthday paradox", "aniv_sub": "probability that fools you",
        "aniv_desc": "How many people do you need for it to be more likely than not that two share a birthday? Far fewer than it seems: 23.",
        "aniv_p": "In a group of n people, what is the probability that two share a birthday? With 23 it is already over 50 %, and with 50, over 97 %.",
        "persones": "People", "prob": "Probability", "fes": "Make a group", "simula": "Simulate",
        "classe": "Our class", "aniv_per": "Why so few", "aniv_per_l": [
            "It is easier to work out the opposite: that everyone has a different birthday. The second person has 364 of 365 free days, the third 363… P(no match) = 365·364·…·(365 − n + 1) / 365ⁿ.",
            "What counts is not people but pairs: with 23 people there are 23·22/2 = 253 pairs, and any of them could match.",
            "We assume every day is equally likely and ignore 29 February. In reality births are not spread evenly, and the probability is a little higher still.",
            "In class: write down everyone's birthday and check for a match; with 25 or 30 students it is more likely than not.",
        ],
        "buffon": "Buffon's needle", "buffon_sub": "π with needles",
        "buffon_desc": "Drop needles on a floor of parallel lines: the share of needles that touch a line lets you estimate π.",
        "buffon_p": "Needles are dropped at random on a floor with parallel lines. The probability that a needle touches a line depends on π, so counting them gives an estimate of π.",
        "llarg": "Needle length (l/d)", "tira": "Drop", "pluja": "Needle rain", "buida": "Clear",
        "agulles": "Needles", "toquen": "Touch a line", "estimacio": "Estimate of π", "pteo": "Theoretical probability 2l/(πd)",
        "buffon_per": "Where it comes from", "buffon_per_l": [
            "Georges-Louis Leclerc, Count of Buffon, posed the problem in 1733: needles of length l on lines a distance d apart, with l ≤ d.",
            "Whether a needle touches a line depends on the distance from its centre to the nearest line and on its angle. Integrating gives P = 2l/(πd).",
            "Rearranging, π ≈ 2l·N / (d·C), with N needles dropped and C touching. It converges slowly: the error shrinks like 1/√N.",
            "Red needles touch a line; green ones do not.",
        ],
        "caos": "The chaos game", "caos_sub": "random fractals",
        "caos_desc": "Pick a vertex at random, move halfway towards it and mark the point. Repeat thousands of times and the Sierpinski triangle appears.",
        "caos_p": "From any point, pick a vertex at random and move a fraction r of the way towards it. Mark the point and repeat. With a triangle and r = 1/2, chance draws a fractal.",
        "costats": "Vertices", "r": "Fraction r", "norep": "Never repeat the same vertex", "pas": "One step", "corre": "Draw non-stop", "punts": "Points",
        "caos_per": "What happens", "caos_per_l": [
            "With a triangle and r = 1/2 you get the Sierpinski triangle: each triangle contains three half-size copies of itself.",
            "With a square and r = 1/2 the whole square fills up with no pattern. But if the same vertex cannot be chosen twice in a row, another fractal appears.",
            "With the pentagon, r ≈ 0.618 (the golden ratio minus 1), and with the hexagon, r ≈ 2/3, you get polygon snowflakes.",
            "You can tap the canvas to choose the starting point. The first few points are not drawn: it does not matter where you start.",
        ],
        "nim": "Nim", "nim_sub": "the winning strategy in binary",
        "nim_desc": "Take turns removing as many counters as you like from a single heap; whoever takes the last one wins. Play the computer and discover its secret: the nim sum.",
        "nim_p": "Players take turns removing as many counters as they like from a single heap. Whoever takes the last counter wins. Tap a counter to take it and everything to its right.",
        "rival": "Opponent", "facil": "Easy computer", "dificil_o": "Expert computer", "huma": "Two people",
        "comenca": "First move", "tu": "You", "ordi": "Computer", "inici": "Heaps",
        "inicis": [("1357", "1, 3, 5, 7"), ("345", "3, 4, 5"), ("atzar", "random")], "veure": "Show the nim sum",
        "nim_per": "The secret", "nim_per_l": [
            "Write each heap in binary and add the columns without carrying: each column gives 1 if it has an odd number of ones. That is the nim sum (XOR).",
            "If the nim sum is 0, every move makes it non-zero. If it is not 0, there is always a move that makes it 0.",
            "So whoever can always leave a nim sum of 0 wins: in the end they leave 0 counters. The expert computer plays like that.",
            "With 1, 3, 5 and 7 the nim sum is 0: if you move first against the expert, you lose. Try letting it start.",
        ],
    },
}


def seg(ident, items, aria):
    return f'<div class="dn-nivell" role="group" aria-label="{aria}">' + "".join(f'<button type="button" {ident}="{v}">{t}</button>' for v, t in items) + '</div>'


def hanoi(lang):
    y = Y[lang]
    cos = capcalera(lang, y["hanoi"], y["hanoi_p"]) + f"""
    <div id="hanoi" class="jc-app hn">
      <div class="dn-eines">
        <span class="dn-camp">{y["discos"]}</span>
        {seg("data-n", [(n, n) for n in range(3, 9)], y["discos"])}
        <span class="dn-espai"></span>
        <button type="button" class="btn btn-secondary" id="hn-nova">{y["nova"]}</button>
        <button type="button" class="btn btn-secondary" id="hn-resol">{y["resol"]}</button>
      </div>
      <p class="hn-msg" id="hn-msg" role="status"></p>
      <div class="hn-torres" id="hn-torres"></div>
      <dl class="gl-dades"><div><dt>{y["mov"]}</dt><dd id="hn-mov">0</dd></div><div><dt>{y["minim"]} (2ⁿ − 1)</dt><dd id="hn-min">15</dd></div></dl>
    </div>
""" + plec(y["hanoi_per"], y["hanoi_per_l"])
    return pagina(lang, "/docencia/juegos/hanoi/", y["hanoi"], y["hanoi_desc"], migues(lang), cos,
                  extra_head=f'<script defer src="/assets/js/hanoi.js?v={V}"></script>\n')


def collatz(lang):
    y = Y[lang]; p = PREFIX[lang]
    notes = {"es": ("El anillo de Collatz", "Fibonacci y Collatz"), "ca": ("L'anell de Collatz", "Fibonacci i Collatz"), "en": ("The Collatz ring", "Fibonacci and Collatz")}[lang]
    llista = y["collatz_per_l"] + [y["collatz_notes"] + f'<a href="{p}/notas/anillo-de-collatz/">{notes[0]}</a> · <a href="{p}/notas/fibonacci-collatz/">{notes[1]}</a>.']
    cos = capcalera(lang, y["collatz"], y["collatz_p"]) + f"""
    <div id="collatz" class="jc-app cz">
      <div class="dn-eines">
        <label class="dn-camp">{y["numero"]} <input type="text" inputmode="numeric" id="cz-n" value="27" class="cz-input"></label>
        <button type="button" class="btn dn-primari" id="cz-mira">{y["mira"]}</button>
        <button type="button" class="btn btn-secondary" id="cz-ant" aria-label="n − 1">−1</button>
        <button type="button" class="btn btn-secondary" id="cz-seg" aria-label="n + 1">+1</button>
        <button type="button" class="btn btn-secondary" id="cz-atzar">{y["atzar"]}</button>
        <label class="dn-camp"><input type="checkbox" id="cz-log"> {y["log"]}</label>
      </div>
      <p class="kb-msg" id="cz-msg" role="status"></p>
      <dl class="gl-dades"><div><dt>{y["passos"]}</dt><dd id="cz-passos">—</dd></div><div><dt>{y["altura"]}</dt><dd id="cz-max">—</dd></div></dl>
      <canvas class="cz-graf" id="cz-traj"></canvas>
      <div class="cz-seq" id="cz-seq"></div>
      <section class="cz-tots">
        <div class="dn-eines">
          <h2>{y["nuvol"]}</h2>
          <label class="dn-camp">{y["fins"]} <select id="cz-fins"><option value="100">100</option><option value="1000" selected>1000</option><option value="10000">10 000</option><option value="100000">100 000</option></select></label>
        </div>
        <div class="cz-tots-in">
          <canvas class="cz-graf" id="cz-nuvol"></canvas>
          <table class="mh-taula cz-recs" id="cz-recs"></table>
        </div>
      </section>
    </div>
""" + plec(y["collatz_per"], llista)
    return pagina(lang, "/docencia/juegos/collatz/", y["collatz"], y["collatz_desc"], migues(lang), cos,
                  extra_head=f'<script defer src="/assets/js/collatz.js?v={V}"></script>\n')


def aniversari(lang):
    y = Y[lang]
    sims = "".join(f'<button type="button" class="btn btn-secondary" data-sim="{n}">{y["simula"]} {n}</button>' for n in (100, 1000))
    cos = capcalera(lang, y["aniv"], y["aniv_p"]) + f"""
    <div id="aniversari" class="jc-app an">
      <div class="dn-eines">
        <label class="dn-camp">{y["persones"]} <input type="range" id="an-n" min="2" max="80" value="23"> <b id="an-n-val">23</b></label>
        <span class="dn-camp">{y["classe"]}:</span>
        {seg("data-posa", [(n, n) for n in (10, 23, 25, 30, 50)], y["classe"])}
      </div>
      <dl class="gl-dades"><div><dt>{y["prob"]}</dt><dd id="an-p">—</dd></div></dl>
      <canvas class="cz-graf an-corba" id="an-corba"></canvas>
      <div class="dn-accions">
        <button type="button" class="btn dn-primari" id="an-fes">{y["fes"]}</button>
        {sims}
      </div>
      <p class="an-msg" id="an-grup-msg" role="status"></p>
      <div class="an-cal" id="an-cal"></div>
      <p class="an-sim" id="an-sim"></p>
    </div>
""" + plec(y["aniv_per"], y["aniv_per_l"])
    return pagina(lang, "/docencia/juegos/cumpleanos/", y["aniv"], y["aniv_desc"], migues(lang), cos,
                  extra_head=f'<script defer src="/assets/js/aniversari.js?v={V}"></script>\n')


def buffon(lang):
    y = Y[lang]
    tires = "".join(f'<button type="button" class="btn {"dn-primari" if n == 1 else "btn-secondary"}" data-n="{n}">{y["tira"]} {n}</button>' for n in (1, 10, 100, 1000))
    cos = capcalera(lang, y["buffon"], y["buffon_p"]) + f"""
    <div id="buffon" class="jc-app bf">
      <div class="dn-eines">
        <label class="dn-camp">{y["llarg"]} <input type="range" id="bf-r" min="0.2" max="1" step="0.05" value="1"> <b id="bf-r-val">1,00</b></label>
      </div>
      <canvas class="bf-canvas" id="bf-canvas"></canvas>
      <div class="dn-accions">{tires}
        <button type="button" class="btn btn-secondary" id="bf-pluja">{y["pluja"]}</button>
        <button type="button" class="btn btn-secondary" id="bf-zero">{y["buida"]}</button>
      </div>
      <dl class="gl-dades">
        <div><dt>{y["agulles"]}</dt><dd id="bf-N">0</dd></div>
        <div><dt>{y["toquen"]}</dt><dd id="bf-C">0</dd></div>
        <div><dt>{y["estimacio"]}</dt><dd><span id="bf-pi">—</span> <span id="bf-err"></span></dd></div>
        <div><dt>{y["pteo"]}</dt><dd id="bf-p">—</dd></div>
      </dl>
    </div>
""" + plec(y["buffon_per"], y["buffon_per_l"])
    return pagina(lang, "/docencia/juegos/buffon/", y["buffon"], y["buffon_desc"], migues(lang), cos,
                  extra_head=f'<script defer src="/assets/js/buffon.js?v={V}"></script>\n')


def caos(lang):
    y = Y[lang]
    cos = capcalera(lang, y["caos"], y["caos_p"]) + f"""
    <div id="caos" class="jc-app cs">
      <div class="dn-eines">
        <span class="dn-camp">{y["costats"]}</span>
        {seg("data-k", [(k, k) for k in (3, 4, 5, 6)], y["costats"])}
        <label class="dn-camp">{y["r"]} <input type="range" id="cs-r" min="0.3" max="0.75" step="0.001" value="0.5"> <b id="cs-r-val">0,50</b></label>
        <label class="dn-camp"><input type="checkbox" id="cs-norep"> {y["norep"]}</label>
      </div>
      <div class="cs-llenc"><canvas class="cs-canvas" id="cs-canvas"></canvas><svg class="cs-capa" id="cs-capa"></svg></div>
      <div class="dn-accions">
        <button type="button" class="btn dn-primari" id="cs-pas">{y["pas"]}</button>
        <button type="button" class="btn btn-secondary" data-molts="100">+100</button>
        <button type="button" class="btn btn-secondary" data-molts="10000">+10 000</button>
        <button type="button" class="btn btn-secondary" id="cs-corre">{y["corre"]}</button>
        <button type="button" class="btn btn-secondary" id="cs-zero">{X[lang]["zero"]}</button>
      </div>
      <dl class="gl-dades"><div><dt>{y["punts"]}</dt><dd id="cs-n">0</dd></div></dl>
    </div>
""" + plec(y["caos_per"], y["caos_per_l"])
    return pagina(lang, "/docencia/juegos/caos/", y["caos"], y["caos_desc"], migues(lang), cos,
                  extra_head=f'<script defer src="/assets/js/caos.js?v={V}"></script>\n')


def nim(lang):
    y = Y[lang]
    opts = "".join(f'<option value="{k}">{t}</option>' for k, t in y["inicis"])
    cos = capcalera(lang, y["nim"], y["nim_p"]) + f"""
    <div id="nim" class="jc-app nm">
      <div class="dn-eines">
        {seg("data-rival", [("facil", y["facil"]), ("dificil", y["dificil_o"]), ("huma", y["huma"])], y["rival"])}
        <span class="dn-camp">{y["comenca"]}</span>
        {seg("data-comenca", [(0, y["tu"]), (1, y["ordi"])], y["comenca"])}
        <label class="dn-camp">{y["inici"]} <select id="nm-inici">{opts}</select></label>
        <span class="dn-espai"></span>
        <button type="button" class="btn btn-secondary" id="nm-nova">{X[lang]["altra"]}</button>
      </div>
      <p class="nm-msg" id="nm-msg" role="status"></p>
      <div class="nm-munts" id="nm-munts"></div>
      <label class="dn-camp nm-veure"><input type="checkbox" id="nm-veure"> {y["veure"]}</label>
      <div class="nm-binari" id="nm-binari" hidden></div>
    </div>
""" + plec(y["nim_per"], y["nim_per_l"])
    return pagina(lang, "/docencia/juegos/nim/", y["nim"], y["nim_desc"], migues(lang), cos,
                  extra_head=f'<script defer src="/assets/js/nim.js?v={V}"></script>\n')


Z = {
    "es": {
        "sec": "Cálculo mental y ecuaciones",
        "f24": "Haz 24", "f24_sub": "cuatro números, cuatro operaciones",
        "f24_desc": "Cuatro números, una vez cada uno, y las cuatro operaciones para llegar a 24. En los niveles altos hay que pasar por fracciones.",
        "f24_p": "Combina los cuatro números, una vez cada uno, hasta llegar al objetivo. Toca un número, un signo y otro número.",
        "obj": "Objetivo", "facil": "Fácil", "normal": "Normal", "dificil": "Difícil", "nivell": "Nivel",
        "desfes": "Deshacer", "altra": "Otra mano", "pista": "Pista", "sol": "Ver una solución",
        "f24_per": "Cómo se juega", "f24_per_l": [
            "Cada fila es una operación: número, signo, número. El resultado pasa a ser un número más y los dos usados desaparecen.",
            "Se acaba cuando solo queda un número. Si es el objetivo, mano resuelta.",
            "Fácil: siempre hay un camino solo con números naturales. Normal: puede hacer falta pasar por fracciones o negativos. Difícil: solo se puede con fracciones o negativos (por ejemplo, 1, 5, 5, 5).",
            "Todas las manos tienen solución: el ordenador la ha buscado antes de dártelas.",
        ],
        "cr": "Contrarreloj", "cr_sub": "cálculo mental contra el tiempo",
        "cr_desc": "Tablas, sumas y restas, potencias, porcentajes o fracciones: tantas como puedas en el tiempo que elijas. Cada modo guarda su récord.",
        "cr_p": "Responde tantas como puedas. Cuando la respuesta es correcta, pasa sola a la siguiente.",
        "modes": [("taules", "Tablas"), ("sumes", "Sumas y restas"), ("mescla", "Mezcla"), ("potencies", "Potencias"), ("percent", "Porcentajes"), ("fraccions", "Fracciones")],
        "durada": "Tiempo", "comenca": "Empezar", "para": "Parar", "encerts": "Aciertos", "rec": "Récord", "esb": "Borrar",
        "cr_per": "Cómo se juega", "cr_per_l": [
            "Escribe con el teclado de la pantalla o el del ordenador. No hace falta pulsar Intro: si es correcta, pasa sola.",
            "Intro con una respuesta mal cuenta como fallo y borra lo escrito.",
            "El récord se guarda en este navegador, para cada modo y cada tiempo.",
        ],
        "cd": "Cadena", "cd_sub": "operaciones seguidas, de memoria",
        "cd_desc": "Sale un número y, una tras otra, unas cuantas operaciones. No se puede escribir nada hasta el final: ¿cuánto da?",
        "cd_p": "Sale un número y luego operaciones, una tras otra. Hazlas de cabeza y escribe el resultado al final.",
        "llarg": "Operaciones", "ritme": "Ritmo", "juga": "Empezar", "comprova": "Comprobar", "mostra": "Ver el resultado", "resultat": "Resultado",
        "cd_per": "Niveles", "cd_per_l": [
            "Fácil: sumas y restas. Normal: también multiplicar, dividir, la mitad y el doble. Difícil: además el triple, al cuadrado y entre 10.",
            "Todos los resultados intermedios son números naturales hasta 200.",
            "Para jugar en clase: proyéctalo con un ritmo lento y que cada uno escriba el resultado en su cuaderno.",
        ],
        "es": "Estimación", "es_sub": "aproximar en pocos segundos",
        "es_desc": "Diez operaciones y pocos segundos para cada una: no da tiempo a hacerlas, hay que estimar. Cuanto más cerca, más puntos.",
        "es_p": "Escribe una aproximación antes de que se acabe el tiempo. Cuanto más cerca, más puntos.",
        "segons": "Segundos", "ronda": "Ronda", "punts": "Puntos", "envia": "Enviar", "seguent": "Siguiente",
        "es_per": "Puntuación", "es_per_l": [
            "A menos del 2 % del resultado: 10 puntos. A menos del 5 %: 7. A menos del 10 %: 4. A menos del 20 %: 1.",
            "Truco: redondea cada número a una o dos cifras significativas y opera con eso. 47 × 83 ≈ 50 × 80 = 4000 (el exacto es 3901).",
        ],
        "pr": "Pirámide de números", "pr_sub": "sumas y ecuaciones",
        "pr_desc": "Cada ladrillo es la suma de los dos de abajo. Faltan algunos: complétala. En el nivel difícil hace falta una ecuación.",
        "pr_p": "Cada ladrillo es la suma de los dos que tiene debajo. Escribe los que faltan.",
        "pisos": "Pisos", "comprova_pr": "Comprobar", "nova": "Otra", "sol_pr": "Ver la solución",
        "pr_per": "La idea", "pr_per_l": [
            "Si conoces dos ladrillos vecinos, conoces el de encima (suma). Si conoces uno y el de encima, conoces el otro (resta).",
            "En el nivel difícil no basta con sumar y restar: llama x a un ladrillo, escribe los demás en función de x y plantea una ecuación.",
            "Con una base de n números, el de arriba es la base multiplicada por una fila del triángulo de Pascal: con 4, a + 3b + 3c + d.",
        ],
        "eq": "Ecuaciones con balanza y cerillas", "eq_sub": "resolver ecuaciones de primer grado",
        "eq_desc": "Una ecuación es una balanza equilibrada o dos mesas con cajas de cerillas y cerillas sueltas. Quita lo mismo de los dos lados hasta saber qué hay en cada caja.",
        "eq_p": "Quita lo mismo de los dos lados hasta que quede una x sola. Toca una pieza para quitarla.",
        "vista": "Vista", "balanca": "Balanza", "cerilles": "Cajas de cerillas",
        "treu_u": "−1 de cada lado", "treu_x": "−x de cada lado", "rep": "Repartir", "propia": "Tu ecuación", "posa": "Poner",
        "passos": "Pasos",
        "eq_per": "La idea", "eq_per_l": [
            "Si los dos platos pesan lo mismo y quitas lo mismo de cada uno, siguen pesando lo mismo. Eso es lo que permite pasar de 3x + 2 = x + 10 a 2x = 8.",
            "Con las cerillas: cada caja tiene el mismo número de cerillas, que no sabemos. Quitar una caja o una cerilla de cada mesa no cambia que las dos tengan las mismas.",
            "Cuando en un lado solo quedan x y en el otro solo unidades, se reparte: 2x = 8 quiere decir que dos cajas tienen 8 cerillas, 4 en cada una.",
            "Fácil: x + b = c o ax = c. Normal: ax + b = c. Difícil: x en los dos lados. Puedes escribir tu propia ecuación (con números naturales).",
        ],
    },
    "ca": {
        "sec": "Càlcul mental i equacions",
        "f24": "Fes 24", "f24_sub": "quatre nombres, quatre operacions",
        "f24_desc": "Quatre nombres, un cop cadascun, i les quatre operacions per arribar a 24. Als nivells alts cal passar per fraccions.",
        "f24_p": "Combina els quatre nombres, un cop cadascun, fins a arribar a l'objectiu. Toca un nombre, un signe i un altre nombre.",
        "obj": "Objectiu", "facil": "Fàcil", "normal": "Normal", "dificil": "Difícil", "nivell": "Nivell",
        "desfes": "Desfés", "altra": "Una altra mà", "pista": "Pista", "sol": "Mostra una solució",
        "f24_per": "Com es juga", "f24_per_l": [
            "Cada fila és una operació: nombre, signe, nombre. El resultat passa a ser un nombre més i els dos que s'han fet servir desapareixen.",
            "S'acaba quan només queda un nombre. Si és l'objectiu, mà resolta.",
            "Fàcil: sempre hi ha un camí només amb nombres naturals. Normal: pot caldre passar per fraccions o negatius. Difícil: només es pot amb fraccions o negatius (per exemple, 1, 5, 5, 5).",
            "Totes les mans tenen solució: l'ordinador l'ha buscada abans de donar-te-les.",
        ],
        "cr": "Contrarellotge", "cr_sub": "càlcul mental contra el temps",
        "cr_desc": "Taules, sumes i restes, potències, percentatges o fraccions: tantes com puguis en el temps que triïs. Cada mode guarda el seu rècord.",
        "cr_p": "Respon-ne tantes com puguis. Quan la resposta és bona, passa sola a la següent.",
        "modes": [("taules", "Taules"), ("sumes", "Sumes i restes"), ("mescla", "Barreja"), ("potencies", "Potències"), ("percent", "Percentatges"), ("fraccions", "Fraccions")],
        "durada": "Temps", "comenca": "Comença", "para": "Para", "encerts": "Encerts", "rec": "Rècord", "esb": "Esborra",
        "cr_per": "Com es juga", "cr_per_l": [
            "Escriu amb el teclat de la pantalla o el de l'ordinador. No cal prémer Retorn: si és bona, passa sola.",
            "Retorn amb una resposta dolenta compta com a errada i esborra el que has escrit.",
            "El rècord es guarda en aquest navegador, per a cada mode i cada temps.",
        ],
        "cd": "Cadena", "cd_sub": "operacions seguides, de memòria",
        "cd_desc": "Surt un nombre i, una darrere l'altra, unes quantes operacions. No es pot escriure res fins al final: quant dona?",
        "cd_p": "Surt un nombre i després operacions, una darrere l'altra. Fes-les de cap i escriu el resultat al final.",
        "llarg": "Operacions", "ritme": "Ritme", "juga": "Comença", "comprova": "Comprova", "mostra": "Mostra el resultat", "resultat": "Resultat",
        "cd_per": "Nivells", "cd_per_l": [
            "Fàcil: sumes i restes. Normal: també multiplicar, dividir, la meitat i el doble. Difícil: a més el triple, al quadrat i entre 10.",
            "Tots els resultats intermedis són nombres naturals fins a 200.",
            "Per jugar a classe: projecta-ho amb un ritme lent i que cadascú escrigui el resultat a la llibreta.",
        ],
        "es": "Estimació", "es_sub": "aproximar en pocs segons",
        "es_desc": "Deu operacions i pocs segons per a cadascuna: no hi ha temps de fer-les, cal estimar. Com més a prop, més punts.",
        "es_p": "Escriu una aproximació abans que s'acabi el temps. Com més a prop, més punts.",
        "segons": "Segons", "ronda": "Ronda", "punts": "Punts", "envia": "Envia", "seguent": "Següent",
        "es_per": "Puntuació", "es_per_l": [
            "A menys del 2 % del resultat: 10 punts. A menys del 5 %: 7. A menys del 10 %: 4. A menys del 20 %: 1.",
            "Truc: arrodoneix cada nombre a una o dues xifres significatives i opera amb això. 47 × 83 ≈ 50 × 80 = 4000 (l'exacte és 3901).",
        ],
        "pr": "Piràmide de nombres", "pr_sub": "sumes i equacions",
        "pr_desc": "Cada maó és la suma dels dos de sota. En falten alguns: completa-la. Al nivell difícil cal una equació.",
        "pr_p": "Cada maó és la suma dels dos que té a sota. Escriu els que falten.",
        "pisos": "Pisos", "comprova_pr": "Comprova", "nova": "Una altra", "sol_pr": "Mostra la solució",
        "pr_per": "La idea", "pr_per_l": [
            "Si coneixes dos maons veïns, coneixes el de sobre (suma). Si en coneixes un i el de sobre, coneixes l'altre (resta).",
            "Al nivell difícil no n'hi ha prou de sumar i restar: anomena x un maó, escriu els altres en funció de x i planteja una equació.",
            "Amb una base de n nombres, el de dalt és la base multiplicada per una fila del triangle de Pascal: amb 4, a + 3b + 3c + d.",
        ],
        "eq": "Equacions amb balança i llumins", "eq_sub": "resoldre equacions de primer grau",
        "eq_desc": "Una equació és una balança equilibrada o dues taules amb capses de llumins i llumins solts. Treu el mateix dels dos costats fins a saber què hi ha a cada capsa.",
        "eq_p": "Treu el mateix dels dos costats fins que quedi una x sola. Toca una peça per treure-la.",
        "vista": "Vista", "balanca": "Balança", "cerilles": "Capses de llumins",
        "treu_u": "−1 de cada costat", "treu_x": "−x de cada costat", "rep": "Reparteix", "propia": "La teva equació", "posa": "Posa",
        "passos": "Passos",
        "eq_per": "La idea", "eq_per_l": [
            "Si els dos plats pesen el mateix i en treus el mateix de cadascun, continuen pesant el mateix. Això és el que permet passar de 3x + 2 = x + 10 a 2x = 8.",
            "Amb els llumins: cada capsa té el mateix nombre de llumins, que no sabem. Treure una capsa o un llumí de cada taula no canvia que totes dues en tinguin els mateixos.",
            "Quan a un costat només queden x i a l'altre només unitats, es reparteix: 2x = 8 vol dir que dues capses tenen 8 llumins, 4 a cadascuna.",
            "Fàcil: x + b = c o ax = c. Normal: ax + b = c. Difícil: x als dos costats. Pots escriure la teva equació (amb nombres naturals).",
        ],
    },
    "en": {
        "sec": "Mental maths and equations",
        "f24": "Make 24", "f24_sub": "four numbers, four operations",
        "f24_desc": "Four numbers, once each, and the four operations to make 24. On the harder levels you have to go through fractions.",
        "f24_p": "Combine the four numbers, once each, to reach the target. Tap a number, a sign and another number.",
        "obj": "Target", "facil": "Easy", "normal": "Normal", "dificil": "Hard", "nivell": "Level",
        "desfes": "Undo", "altra": "New hand", "pista": "Hint", "sol": "Show a solution",
        "f24_per": "How to play", "f24_per_l": [
            "Each row is one operation: number, sign, number. The result becomes a new number and the two you used disappear.",
            "It ends when only one number is left. If it is the target, the hand is solved.",
            "Easy: there is always a way with whole numbers only. Normal: you may need fractions or negatives along the way. Hard: it can only be done with fractions or negatives (for example 1, 5, 5, 5).",
            "Every hand has a solution: the computer found one before dealing it.",
        ],
        "cr": "Against the clock", "cr_sub": "mental arithmetic against time",
        "cr_desc": "Times tables, adding and subtracting, powers, percentages or fractions: as many as you can in the time you choose. Each mode keeps its record.",
        "cr_p": "Answer as many as you can. When the answer is right, the next one comes up by itself.",
        "modes": [("taules", "Tables"), ("sumes", "Add and subtract"), ("mescla", "Mixed"), ("potencies", "Powers"), ("percent", "Percentages"), ("fraccions", "Fractions")],
        "durada": "Time", "comenca": "Start", "para": "Stop", "encerts": "Correct", "rec": "Record", "esb": "Delete",
        "cr_per": "How to play", "cr_per_l": [
            "Type on the on-screen keypad or on your keyboard. No need to press Enter: if it is right, it moves on.",
            "Enter with a wrong answer counts as a mistake and clears what you typed.",
            "The record is kept in this browser, for each mode and each time.",
        ],
        "cd": "Chain", "cd_sub": "operations in a row, in your head",
        "cd_desc": "A number appears and then, one after another, a few operations. You cannot write anything until the end: what do you get?",
        "cd_p": "A number appears and then operations, one after another. Do them in your head and type the result at the end.",
        "llarg": "Operations", "ritme": "Pace", "juga": "Start", "comprova": "Check", "mostra": "Show the result", "resultat": "Result",
        "cd_per": "Levels", "cd_per_l": [
            "Easy: adding and subtracting. Normal: also multiplying, dividing, half and double. Hard: also treble, squared and divided by 10.",
            "Every intermediate result is a whole number up to 200.",
            "For class: project it at a slow pace and have everyone write the result in their notebook.",
        ],
        "es": "Estimation", "es_sub": "approximate in a few seconds",
        "es_desc": "Ten calculations and a few seconds for each: no time to work them out, so estimate. The closer you are, the more points.",
        "es_p": "Type an estimate before the time runs out. The closer you are, the more points.",
        "segons": "Seconds", "ronda": "Round", "punts": "Points", "envia": "Send", "seguent": "Next",
        "es_per": "Scoring", "es_per_l": [
            "Within 2% of the answer: 10 points. Within 5%: 7. Within 10%: 4. Within 20%: 1.",
            "Tip: round each number to one or two significant figures and work with that. 47 × 83 ≈ 50 × 80 = 4000 (the exact answer is 3901).",
        ],
        "pr": "Number pyramid", "pr_sub": "sums and equations",
        "pr_desc": "Each brick is the sum of the two below it. Some are missing: fill them in. On the hard level you need an equation.",
        "pr_p": "Each brick is the sum of the two bricks below it. Fill in the missing ones.",
        "pisos": "Rows", "comprova_pr": "Check", "nova": "New one", "sol_pr": "Show the solution",
        "pr_per": "The idea", "pr_per_l": [
            "If you know two neighbouring bricks, you know the one above (add). If you know one and the one above, you know the other (subtract).",
            "On the hard level adding and subtracting is not enough: call one brick x, write the others in terms of x and set up an equation.",
            "With a base of n numbers, the top is the base times a row of Pascal's triangle: with 4, a + 3b + 3c + d.",
        ],
        "eq": "Equations with scales and matches", "eq_sub": "solving linear equations",
        "eq_desc": "An equation is a balanced scale, or two tables with matchboxes and loose matches. Take the same from both sides until you know what is in each box.",
        "eq_p": "Take the same from both sides until x is on its own. Tap a piece to take it away.",
        "vista": "View", "balanca": "Scales", "cerilles": "Matchboxes",
        "treu_u": "−1 from each side", "treu_x": "−x from each side", "rep": "Share out", "propia": "Your equation", "posa": "Set",
        "passos": "Steps",
        "eq_per": "The idea", "eq_per_l": [
            "If both pans weigh the same and you take the same from each, they still weigh the same. That is what takes you from 3x + 2 = x + 10 to 2x = 8.",
            "With matches: every box holds the same number of matches, which we do not know. Taking a box or a match from each table does not change the fact that both have the same.",
            "When one side has only x and the other only units, share out: 2x = 8 means two boxes hold 8 matches, 4 in each.",
            "Easy: x + b = c or ax = c. Normal: ax + b = c. Hard: x on both sides. You can type your own equation (with whole numbers).",
        ],
    },
}


def fes24(lang):
    z = Z[lang]
    signes = "".join(f'<button type="button" class="dn-sg" data-sg="{o}" aria-label="{o}">{o}</button>' for o in ("+", "−", "×", "÷"))
    cos = capcalera(lang, z["f24"], z["f24_p"]) + f"""
    <div id="fes24" class="jc-app f24">
      <div class="dn-eines">
        {seg("data-nivell", [("facil", z["facil"]), ("normal", z["normal"]), ("dificil", z["dificil"])], z["nivell"])}
        <span class="dn-camp">{z["obj"]}</span>
        {seg("data-obj", [(10, 10), (24, 24), (36, 36)], z["obj"])}
      </div>
      <div class="f24-cap">
        <span class="f24-obj" id="f24-obj" aria-live="polite">24</span>
        <p class="f24-enunciat" id="f24-enunciat"></p>
        <span class="f24-marc"><span id="f24-fetes"></span> · <span id="f24-temps">0 s</span></span>
      </div>
      <div class="dn-fitxes" id="f24-fitxes"></div>
      <div class="dn-sgs" role="group">{signes}</div>
      <ol class="dn-files" id="f24-files"></ol>
      <p class="dn-avis" id="f24-avis" role="status"></p>
      <div class="dn-accions">
        <button type="button" class="btn btn-secondary" id="f24-desfes">{z["desfes"]}</button>
        <button type="button" class="btn btn-secondary" id="f24-pista">{z["pista"]}</button>
        <button type="button" class="btn btn-secondary" id="f24-sol">{z["sol"]}</button>
        <button type="button" class="btn dn-primari" id="f24-nova">{z["altra"]}</button>
      </div>
      <div class="f24-ajuda" id="f24-ajuda" role="status"></div>
    </div>
""" + plec(z["f24_per"], z["f24_per_l"])
    return pagina(lang, "/docencia/juegos/haz-24/", z["f24"], z["f24_desc"], migues(lang), cos,
                  extra_head=f'<script defer src="/assets/js/fes24.js?v={V}"></script>\n')


def contrarrellotge(lang):
    z = Z[lang]
    tecles = "".join(f'<button type="button" data-k="{k}">{k}</button>' for k in "789456123")
    tecles += f'<button type="button" data-k="esb" aria-label="{z["esb"]}">⌫</button><button type="button" data-k="0">0</button><button type="button" data-k="ok" class="cr-ok" aria-label="OK">↵</button>'
    cos = capcalera(lang, z["cr"], z["cr_p"]) + f"""
    <div id="contrarellotge" class="jc-app cr" data-fase="inici">
      <div class="dn-eines cr-modes">
        {seg("data-mode", z["modes"], z["nivell"])}
      </div>
      <div class="dn-eines">
        <span class="dn-camp">{z["durada"]}</span>
        {seg("data-durada", [(30, "30 s"), (60, "1 min"), (120, "2 min")], z["durada"])}
        <span class="dn-espai"></span>
        <button type="button" class="btn dn-primari" id="cr-comenca">{z["comenca"]}</button>
        <button type="button" class="btn btn-secondary" id="cr-para" hidden>{z["para"]}</button>
      </div>
      <div class="cr-escena">
        <div class="cr-temps"><span class="cr-seg" id="cr-seg">60</span><span class="dn-barra"><span class="dn-barra-in" id="cr-barra"></span></span></div>
        <p class="cr-q" id="cr-q" aria-live="polite"></p>
        <p class="cr-entrada" id="cr-entrada" aria-live="polite"> </p>
        <div class="cr-teclat" role="group">{tecles}</div>
      </div>
      <dl class="gl-dades"><div><dt>{z["encerts"]}</dt><dd id="cr-encerts">0</dd></div><div><dt>{z["rec"]}</dt><dd id="cr-rec">0</dd></div></dl>
      <p class="kb-msg ok" id="cr-nou" role="status"></p>
      <ul class="cr-ultims" id="cr-ultims"></ul>
    </div>
""" + plec(z["cr_per"], z["cr_per_l"])
    return pagina(lang, "/docencia/juegos/contrarreloj/", z["cr"], z["cr_desc"], migues(lang), cos,
                  extra_head=f'<script defer src="/assets/js/contrarellotge.js?v={V}"></script>\n')


def cadena(lang):
    z = Z[lang]
    cos = capcalera(lang, z["cd"], z["cd_p"]) + f"""
    <div id="cadena" class="jc-app cd" data-fase="inici">
      <div class="dn-eines">
        {seg("data-nivell", [("facil", z["facil"]), ("normal", z["normal"]), ("dificil", z["dificil"])], z["nivell"])}
        <label class="dn-camp">{z["llarg"]} <input type="range" id="cd-llarg" min="3" max="15" value="8"> <span id="cd-llarg-val">8</span></label>
        <label class="dn-camp">{z["ritme"]} <input type="range" id="cd-ritme" min="1" max="6" step="0.5" value="2.5"> <span id="cd-ritme-val">2,5 s</span></label>
        <span class="dn-espai"></span>
        <button type="button" class="btn dn-primari" id="cd-juga">{z["juga"]}</button>
      </div>
      <div class="cd-escena">
        <span class="cd-comptador" id="cd-comptador"></span>
        <div class="cd-gran" id="cd-gran" aria-live="polite"></div>
      </div>
      <div class="cd-resposta">
        <label class="dn-camp">{z["resultat"]} <input type="text" inputmode="numeric" id="cd-entrada" class="cz-input" autocomplete="off"></label>
        <button type="button" class="btn dn-primari" id="cd-comprova">{z["comprova"]}</button>
        <button type="button" class="btn btn-secondary" id="cd-mostra">{z["mostra"]}</button>
      </div>
      <p class="kb-msg" id="cd-msg" role="status"></p>
      <ol class="cd-passos" id="cd-passos"></ol>
    </div>
""" + plec(z["cd_per"], z["cd_per_l"])
    return pagina(lang, "/docencia/juegos/cadena/", z["cd"], z["cd_desc"], migues(lang), cos,
                  extra_head=f'<script defer src="/assets/js/cadena.js?v={V}"></script>\n')


def estimacio(lang):
    z = Z[lang]
    cos = capcalera(lang, z["es"], z["es_p"]) + f"""
    <div id="estimacio" class="jc-app es" data-fase="inici">
      <div class="dn-eines">
        {seg("data-nivell", [("facil", z["facil"]), ("normal", z["normal"]), ("dificil", z["dificil"])], z["nivell"])}
        <span class="dn-camp">{z["segons"]}</span>
        {seg("data-segons", [(5, 5), (8, 8), (12, 12)], z["segons"])}
        <span class="dn-espai"></span>
        <button type="button" class="btn dn-primari" id="es-comenca">{z["comenca"]}</button>
      </div>
      <div class="cr-escena">
        <div class="es-cap"><span id="es-ronda"></span><span class="cr-seg" id="es-seg"></span></div>
        <p class="cr-q" id="es-q" aria-live="polite"></p>
        <div class="cd-resposta">
          <label class="dn-camp">≈ <input type="text" inputmode="decimal" id="es-entrada" class="cz-input" autocomplete="off"></label>
          <button type="button" class="btn dn-primari" id="es-envia" hidden>{z["envia"]}</button>
          <button type="button" class="btn dn-primari" id="es-seguent" hidden>{z["seguent"]}</button>
        </div>
        <p class="es-res" id="es-res" role="status"></p>
      </div>
      <dl class="gl-dades"><div><dt>{z["punts"]}</dt><dd id="es-punts">0</dd></div></dl>
      <p class="kb-msg ok" id="es-fi" role="status"></p>
      <ul class="cr-ultims" id="es-hist"></ul>
    </div>
""" + plec(z["es_per"], z["es_per_l"])
    return pagina(lang, "/docencia/juegos/estimacion/", z["es"], z["es_desc"], migues(lang), cos,
                  extra_head=f'<script defer src="/assets/js/estimacio.js?v={V}"></script>\n')


def piramide(lang):
    z = Z[lang]
    cos = capcalera(lang, z["pr"], z["pr_p"]) + f"""
    <div id="piramide" class="jc-app pr">
      <div class="dn-eines">
        {seg("data-nivell", [("facil", z["facil"]), ("normal", z["normal"]), ("dificil", z["dificil"])], z["nivell"])}
        <span class="dn-camp">{z["pisos"]}</span>
        {seg("data-n", [(3, 3), (4, 4), (5, 5)], z["pisos"])}
      </div>
      <div class="pr-pir" id="pr-pir"></div>
      <p class="kb-msg" id="pr-msg" role="status"></p>
      <div class="dn-accions">
        <button type="button" class="btn dn-primari" id="pr-comprova">{z["comprova_pr"]}</button>
        <button type="button" class="btn btn-secondary" id="pr-sol">{z["sol_pr"]}</button>
        <button type="button" class="btn btn-secondary" id="pr-nova">{z["nova"]}</button>
      </div>
    </div>
""" + plec(z["pr_per"], z["pr_per_l"])
    return pagina(lang, "/docencia/juegos/piramide/", z["pr"], z["pr_desc"], migues(lang), cos,
                  extra_head=f'<script defer src="/assets/js/piramide.js?v={V}"></script>\n')


def equacions(lang):
    z = Z[lang]
    cos = capcalera(lang, z["eq"], z["eq_p"]) + f"""
    <div id="equacions" class="jc-app eq" data-vista="balanca">
      <div class="dn-eines">
        {seg("data-vista", [("balanca", z["balanca"]), ("cerilles", z["cerilles"])], z["vista"])}
        {seg("data-nivell", [("facil", z["facil"]), ("normal", z["normal"]), ("dificil", z["dificil"])], z["nivell"])}
        <span class="dn-espai"></span>
        <button type="button" class="btn btn-secondary" id="eq-nova">{Z[lang]["nova"]}</button>
      </div>
      <p class="eq-eq" id="eq-eq" aria-live="polite"></p>
      <div class="eq-escena" id="eq-escena"></div>
      <p class="kb-msg" id="eq-msg" role="status"></p>
      <div class="dn-accions">
        <button type="button" class="btn btn-secondary" id="eq-x">{z["treu_x"]}</button>
        <button type="button" class="btn btn-secondary" id="eq-u">{z["treu_u"]}</button>
        <button type="button" class="btn dn-primari" id="eq-rep">{z["rep"]}</button>
        <button type="button" class="btn btn-secondary" id="eq-desfes">{z["desfes"]}</button>
      </div>
      <details class="eq-pas-plec" open><summary>{z["passos"]}</summary><ol class="eq-passos" id="eq-passos"></ol></details>
      <div class="dn-eines eq-propia">
        <label class="dn-camp">{z["propia"]} <input type="text" id="eq-propia" class="cz-input" placeholder="3x + 2 = x + 10" autocomplete="off" spellcheck="false"></label>
        <button type="button" class="btn btn-secondary" id="eq-posa">{z["posa"]}</button>
      </div>
    </div>
""" + plec(z["eq_per"], z["eq_per_l"])
    return pagina(lang, "/docencia/juegos/ecuaciones/", z["eq"], z["eq_desc"], migues(lang), cos,
                  extra_head=f'<script defer src="/assets/js/equacions.js?v={V}"></script>\n')


# ─── Cinquena tanda (l'Àlex, 16/12/2026): quatre colors, Möbius, vida, fractals,
# criptografia, tessel·lacions, dilema del presoner, Simpson i tres joguines de física.
W = {
    "es": {
        "fis": "Juguetes de física",
        "qc": "Cuatro colores", "qc_sub": "colorear un mapa sin que dos vecinos coincidan",
        "qc_desc": "Pinta un mapa de modo que dos regiones vecinas nunca tengan el mismo color. Con cuatro siempre basta; con tres, a veces no.",
        "qc_p": "Pinta cada región tocándola, sin que dos vecinas tengan el mismo color. Las fronteras en conflicto se ven en rojo.",
        "regions": "Regiones", "nou": "Otro mapa", "roda": "La rueda", "buida": "Borrar colores", "quatre": "Resolver con 4", "tres": "¿Basta con 3?", "pinzell": "Color", "esborra": "Borrar",
        "qc_per": "El teorema", "qc_per_l": [
            "En 1852 Francis Guthrie, coloreando un mapa de los condados de Inglaterra, sospechó que cuatro colores bastaban para cualquier mapa. Dos regiones que solo se tocan en un punto no cuentan como vecinas.",
            "Que cinco bastan se demostró en 1890 (Heawood) con un argumento corto. El de cuatro costó más de un siglo.",
            "Kenneth Appel y Wolfgang Haken lo demostraron en 1976 reduciendo el problema a casi 2000 configuraciones que comprobó un ordenador: fue la primera gran demostración hecha con ordenador y mucha gente la discutió.",
            "Robertson, Sanders, Seymour y Thomas la simplificaron en 1997, y en 2005 Georges Gonthier la verificó entera con el asistente de demostraciones Coq.",
            "Tres no siempre bastan: en «La rueda», una región rodeada por un anillo de cinco ya obliga a usar cuatro.",
        ],
        "mb": "La banda de Möbius", "mb_sub": "una superficie con una sola cara",
        "mb_desc": "Una tira con media vuelta tiene una sola cara y un solo borde. Píntala y córtala por la mitad o a un tercio: lo que sale sorprende.",
        "mb_p": "Elige cuántas medias vueltas lleva la tira. Arrastra para girarla, píntala por una cara o córtala.",
        "mitges": "Medias vueltas", "pinta": "Pintar una cara", "tall": "Cortar", "cap": "Sin cortar", "mig": "Por la mitad", "terc": "A un tercio",
        "mb_per": "Para hacerla en clase", "mb_per_l": [
            "La describieron August Möbius y Johann Listing, por separado, en 1858.",
            "Con una tira de papel: une los extremos dando media vuelta a uno. Pasa el dedo por el centro sin levantarlo y vuelves al principio habiendo recorrido «las dos caras».",
            "Cortando por la mitad no se parte en dos: sale una sola banda, el doble de larga y con dos vueltas enteras.",
            "Cortando a un tercio del borde salen dos bandas enlazadas: una de Möbius y otra el doble de larga.",
            "Con dos medias vueltas hay dos caras; con tres, otra vez una, y cortarla por la mitad da una banda anudada.",
        ],
        "vd": "El juego de la vida", "vd_sub": "cuatro reglas, comportamiento infinito",
        "vd_desc": "Células que nacen y mueren según cuántas vecinas tienen. De cuatro reglas salen planeadores, cañones y patrones que tardan mil generaciones en calmarse.",
        "vd_p": "Dibuja células tocando la cuadrícula o elige una figura, y dale a «Jugar».",
        "juga": "Jugar / Pausa", "pas": "Un paso", "netejar": "Vaciar", "figura": "Figura", "vel": "Velocidad", "gen": "Generación", "pob": "Células vivas", "tor": "Bordes unidos",
        "figs": [("planador", "Planeador"), ("nau", "Nave"), ("pulsar", "Púlsar"), ("canó", "Cañón"), ("rpento", "R-pentominó"), ("acorn", "Bellota"), ("atzar", "Al azar")],
        "vd_per": "Las reglas", "vd_per_l": [
            "Cada casilla está viva o muerta y tiene ocho vecinas.",
            "Una célula viva con 2 o 3 vecinas vivas sobrevive; si no, muere (de soledad o de superpoblación).",
            "Una casilla muerta con exactamente 3 vecinas vivas nace.",
            "Lo inventó John Conway en 1970 y lo dio a conocer Martin Gardner en Scientific American. El cañón de planeadores (Bill Gosper, 1970) fue el primer patrón que crece sin límite.",
            "El R-pentominó, de solo 5 células, tarda 1103 generaciones en estabilizarse. Con estas reglas se puede construir un ordenador: el juego es Turing-completo.",
            "Con «Bordes unidos», lo que sale por un lado entra por el contrario (como en un donut).",
        ],
        "fr": "Fractales", "fr_sub": "Koch, Sierpinski y Mandelbrot",
        "fr_desc": "Figuras que se repiten dentro de sí mismas: un copo de perímetro infinito y área finita, un triángulo de área cero y el conjunto de Mandelbrot.",
        "fr_p": "Elige un fractal y sube las iteraciones. En Mandelbrot, toca para acercarte.",
        "koch": "Copo de Koch", "sierp": "Triángulo de Sierpinski", "mandel": "Mandelbrot", "iter": "Iteraciones", "allunya": "Alejar", "reinicia": "Volver al inicio",
        "fr_per": "Qué tienen de raro", "fr_per_l": [
            "Copo de Koch (Helge von Koch, 1904): en cada paso, cada lado se convierte en cuatro de un tercio. El perímetro se multiplica por 4/3 cada vez y crece sin límite, pero el área no pasa de 8/5 de la del triángulo inicial.",
            "Triángulo de Sierpinski (Wacław Sierpiński, 1915): se quita el triángulo central y se repite en los tres que quedan. Cada paso deja 3/4 del área: al final, el área es cero.",
            "La dimensión fractal mide cómo crece el tamaño al ampliar: si al multiplicar por 3 la escala salen 4 copias, la dimensión es log 4 / log 3 ≈ 1,26. Ni una línea (1) ni una superficie (2).",
            "Conjunto de Mandelbrot: los números complejos c para los que z → z² + c, empezando en 0, no se escapa al infinito. Los colores indican cuánto tarda en escaparse. El borde es infinitamente complicado a cualquier aumento.",
        ],
        "cp": "Criptografía", "cp_sub": "el cifrado César y cómo romperlo",
        "cp_desc": "Cifra un mensaje desplazando el alfabeto y luego descifra uno secreto sin saber la clave, contando cuántas veces sale cada letra.",
        "cp_p": "Arriba, cifra o descifra con la clave que elijas. Abajo, descubre la clave de un mensaje secreto.",
        "cesar": "Cifrado César", "text": "Texto", "clau": "Clave", "xifra": "Cifrar", "desxifra": "Descifrar", "sortida": "Resultado",
        "repte": "Un mensaje secreto", "prova": "Prueba una clave", "freq_msg": "Letras del mensaje", "freq_idi": "Letras del castellano", "nou_msg": "Otro mensaje", "auto": "Pista: buscar por frecuencias",
        "text0": "Ven al aula de matemáticas a las nueve",
        "cp_per": "Cómo funciona", "cp_per_l": [
            "Según Suetonio, Julio César cambiaba cada letra por la que va tres posiciones después en el alfabeto. Con clave k, cada letra avanza k posiciones; para descifrar, retrocede k.",
            "Solo hay 26 claves posibles: se pueden probar todas. Pero hay un truco mejor: en castellano la letra más frecuente es la E, seguida de la A.",
            "Contar las letras de un mensaje cifrado y compararlo con las del idioma se llama análisis de frecuencias. Lo describió el matemático árabe Al-Kindi en el siglo IX.",
            "Antes de cifrar se quitan las tildes (la ñ pasa a ser n), porque el alfabeto tiene 26 letras. Los espacios y los signos no cambian.",
        ],
        "ts": "Teselaciones", "ts_sub": "mosaicos al estilo de Escher",
        "ts_desc": "Deforma el borde de una baldosa: lo que quitas de un lado aparece en el lado opuesto, y el plano se sigue llenando sin huecos.",
        "ts_p": "Arrastra los puntos del borde de la baldosa del centro. El lado opuesto se deforma igual y el mosaico se sigue cerrando.",
        "quadrat": "Cuadrado", "hexagon": "Hexágono", "atzar": "Al azar", "recta": "Bordes rectos", "nets": "Ocultar los puntos", "forma": "Forma",
        "ts_per": "La idea", "ts_per_l": [
            "Solo hay tres polígonos regulares que llenan el plano solos: el triángulo, el cuadrado y el hexágono (sus ángulos dividen 360°).",
            "Si una baldosa se repite solo por traslaciones, cada lado debe encajar con su opuesto. Por eso, lo que se le quita a un lado hay que añadírselo al de enfrente.",
            "M. C. Escher usó esta idea (y giros y simetrías) para convertir baldosas en pájaros, peces y lagartos.",
            "Con el cuadrado hay dos parejas de lados opuestos; con el hexágono, tres.",
        ],
        "dp": "El dilema del prisionero", "dp_sub": "cooperar o traicionar",
        "dp_desc": "Si los dos cooperan, ganan; si uno traiciona, gana más. ¿Qué conviene cuando se juega muchas veces? Juega contra estrategias y móntales un torneo.",
        "dp_p": "En cada ronda eliges cooperar o traicionar sin saber qué hará el otro. Después, enfrenta todas las estrategias entre sí.",
        "coopera": "Cooperar", "traeix": "Traicionar", "rival": "Rival", "rondes": "Rondas", "nova": "Otra partida",
        "jugar": "Juega tú", "torneig": "Torneo", "fes_torneig": "Hacer el torneo", "soroll": "Con un 5 % de errores", "evol": "Evolución", "fes_evol": "Ver la evolución", "tria": "Estrategias",
        "dp_per": "Las reglas y la historia", "dp_per_l": [
            "Puntos de cada ronda: si los dos cooperan, 3 cada uno; si los dos traicionan, 1; si uno traiciona y el otro coopera, 5 para el que traiciona y 0 para el otro.",
            "En una sola ronda, traicionar siempre da más, hagas lo que hagas el otro. Pero si los dos piensan así, sacan 1 en lugar de 3: ese es el dilema.",
            "Lo plantearon Merrill Flood y Melvin Dresher en 1950 y Albert Tucker le puso la historia de los prisioneros.",
            "En 1980 Robert Axelrod organizó torneos entre programas. Ganó «Ojo por ojo» (Anatol Rapoport): cooperar la primera vez y luego copiar lo que hizo el otro.",
            "En el torneo de aquí, cada estrategia juega 200 rondas contra todas (incluida ella misma). En la evolución, las que sacan más puntos tienen más descendencia en la generación siguiente.",
        ],
        "sm": "La paradoja de Simpson", "sm_sub": "gana en cada grupo y pierde en el total",
        "sm_desc": "Un tratamiento es mejor en los casos leves y en los graves, pero peor en el total. No es un error de cuentas: pasa con datos reales.",
        "sm_p": "Compara las dos opciones en cada grupo y en el total. En el ejemplo propio puedes cambiar los números.",
        "ex": "Ejemplo", "rinyo": "Cálculos renales", "bat": "Béisbol", "propi": "El tuyo",
        "sm_per": "Por qué pasa", "sm_per_l": [
            "El total no es la media de los dos porcentajes: cada grupo pesa según cuántos casos tiene.",
            "En los cálculos renales, el tratamiento A se usó sobre todo en los casos difíciles (cálculos grandes), donde el éxito es menor en cualquier tratamiento. Por eso su total sale peor aunque sea mejor en cada grupo.",
            "Moraleja: antes de comparar totales, hay que mirar si hay una variable escondida (aquí, el tamaño del cálculo) que reparte los casos de forma desigual.",
            "Lleva el nombre de Edward Simpson, que lo describió en 1951, aunque Udny Yule ya lo había notado en 1903.",
        ],
        "rb": "El rattleback", "rb_sub": "la piedra celta que solo gira hacia un lado",
        "rb_desc": "Una pieza curva que gira bien en un sentido; en el otro se pone a cabecear y da media vuelta sola. Y si le das un golpecito en una punta, empieza a girar.",
        "rb_p": "Hazlo girar hacia un lado o hacia el otro, o dale un golpecito. Arrastra para mirarlo desde otro lado.",
        "tipus": "Modelo", "celta": "Celta", "tortuga": "Corto y ancho", "doble": "De los dos lados", "horari": "Girar ↻", "antihorari": "Girar ↺", "toc": "Golpe en una punta", "costat": "Golpe de lado", "atura": "Parar",
        "rb_per": "Cómo lo hace", "rb_per_l": [
            "La parte de abajo es como medio huevo alargado. La clave está en que la masa está un poco torcida respecto de esa forma: los ejes en los que la masa está repartida no coinciden con los de la curvatura.",
            "Al girar en el sentido «malo», esa torsión convierte el giro en cabeceo (se balancea de punta a punta). El cabeceo, a su vez, empuja el giro hacia el otro lado. Al revés no pasa: en el sentido «bueno» el cabeceo se apaga.",
            "No se crea energía: el giro pasa a balanceo y el balanceo vuelve a ser giro. El rozamiento con la mesa es imprescindible (rueda sin deslizar).",
            "Se llama piedra celta porque los arqueólogos notaron el efecto en hachas de piedra antiguas. Se vende con muchos nombres (rattleback, celt, «Russian rattleback»…), siempre con la misma idea.",
            "La gráfica muestra el giro (arriba, sentido horario) y el balanceo. «De los dos lados» es un diseño que cambia de sentido varias veces.",
            "La simulación resuelve las ecuaciones de un sólido que rueda sin deslizar, con un poco de rozamiento del aire.",
        ],
        "tt": "La peonza que se da la vuelta", "tt_sub": "tippe top",
        "tt_desc": "Una peonza en forma de bola con un palito. La lanzas con el palito hacia arriba y, al cabo de unos segundos, se da la vuelta sola y gira sobre el palito.",
        "tt_p": "Elige la velocidad de giro y lánzala. Fíjate en la altura del centro de masas (el punto negro).",
        "w": "Velocidad de giro", "llanca": "Lanzar", "sense": "Sin rozamiento",
        "tt_per": "Por qué se da la vuelta", "tt_per_l": [
            "El centro de masas (el punto negro) está un poco por debajo del centro de la bola. Al darse la vuelta, sube: gana energía potencial.",
            "Esa energía sale del giro: el rozamiento de la bola al deslizar sobre la mesa frena la rotación y, a la vez, hace inclinarse la peonza cada vez más.",
            "Sin rozamiento no pasa (pruébalo con la casilla). Y si gira demasiado despacio, tampoco: no le da tiempo.",
            "Hay una foto famosa de Niels Bohr y Wolfgang Pauli mirando una con mucha atención.",
            "La simulación resuelve las ecuaciones de una bola rígida con el centro de masas desplazado y rozamiento de deslizamiento con la mesa.",
        ],
        "lv": "El levitrón", "lv_sub": "una peonza que flota sobre un imán",
        "lv_desc": "Una peonza imantada flota sobre una base imantada, pero solo si pesa lo justo y gira dentro de una ventana de velocidades. Ajusta el peso con arandelas.",
        "lv_p": "Elige cuántas arandelas lleva y a qué velocidad gira, y suéltala. Si no flota, el mensaje dice por qué.",
        "pes": "Peso", "gir": "Giro", "solta": "Soltar",
        "lv_per": "Cómo flota", "lv_per_l": [
            "Con imanes quietos no se puede flotar de forma estable: lo demostró Samuel Earnshaw en 1842. Sin girar, la peonza se da la vuelta y se pega a la base.",
            "Girando, la peonza se comporta como un giroscopio: no se da la vuelta y su imán sigue la dirección del campo. Así la fuerza magnética la empuja hacia arriba.",
            "Solo hay una franja estrecha de alturas (en verde) donde está sujeta a la vez hacia arriba y hacia los lados. Por eso el peso tiene que ser justo: con más peso cae, con menos se va por un lado.",
            "La gráfica de abajo es la energía potencial a lo largo del eje: la peonza se queda en el fondo del valle, si lo hay.",
            "El aire la va frenando y, cuando baja del giro mínimo, cae. Lo inventó Roy Harrigan (patente de 1983); Michael Berry explicó la física en 1996.",
            "El campo de la base se calcula como el de un imán en forma de anillo. Las cifras (alturas, ventana de giro) son de la simulación, no de un juguete concreto.",
        ],
    },
    "ca": {
        "fis": "Joguines de física",
        "qc": "Quatre colors", "qc_sub": "pintar un mapa sense que dos veïns coincideixin",
        "qc_desc": "Pinta un mapa de manera que dues regions veïnes no tinguin mai el mateix color. Amb quatre sempre n'hi ha prou; amb tres, de vegades no.",
        "qc_p": "Pinta cada regió tocant-la, sense que dues veïnes tinguin el mateix color. Les fronteres en conflicte es veuen en vermell.",
        "regions": "Regions", "nou": "Un altre mapa", "roda": "La roda", "buida": "Esborra els colors", "quatre": "Resol amb 4", "tres": "N'hi ha prou amb 3?", "pinzell": "Color", "esborra": "Esborra",
        "qc_per": "El teorema", "qc_per_l": [
            "El 1852 Francis Guthrie, pintant un mapa dels comtats d'Anglaterra, va sospitar que quatre colors n'hi havia prou per a qualsevol mapa. Dues regions que només es toquen en un punt no compten com a veïnes.",
            "Que n'hi ha prou amb cinc es va demostrar el 1890 (Heawood) amb un argument curt. El de quatre va costar més d'un segle.",
            "Kenneth Appel i Wolfgang Haken ho van demostrar el 1976 reduint el problema a gairebé 2000 configuracions que va comprovar un ordinador: va ser la primera gran demostració feta amb ordinador i molta gent la va discutir.",
            "Robertson, Sanders, Seymour i Thomas la van simplificar el 1997, i el 2005 Georges Gonthier la va verificar sencera amb l'assistent de demostracions Coq.",
            "Tres no sempre n'hi ha prou: a «La roda», una regió envoltada per un anell de cinc ja obliga a fer-ne servir quatre.",
        ],
        "mb": "La banda de Möbius", "mb_sub": "una superfície amb una sola cara",
        "mb_desc": "Una tira amb mitja volta té una sola cara i una sola vora. Pinta-la i talla-la pel mig o a un terç: el que en surt sorprèn.",
        "mb_p": "Tria quantes mitges voltes porta la tira. Arrossega per girar-la, pinta-la per una cara o talla-la.",
        "mitges": "Mitges voltes", "pinta": "Pinta una cara", "tall": "Talla", "cap": "Sense tallar", "mig": "Pel mig", "terc": "A un terç",
        "mb_per": "Per fer-la a classe", "mb_per_l": [
            "La van descriure August Möbius i Johann Listing, per separat, el 1858.",
            "Amb una tira de paper: uneix-ne els extrems fent mitja volta a un. Passa el dit pel centre sense aixecar-lo i tornes al principi havent recorregut «les dues cares».",
            "Tallant-la pel mig no es parteix en dues: en surt una sola banda, el doble de llarga i amb dues voltes senceres.",
            "Tallant-la a un terç de la vora en surten dues bandes enllaçades: una de Möbius i una altra el doble de llarga.",
            "Amb dues mitges voltes hi ha dues cares; amb tres, una altra vegada una, i tallar-la pel mig dona una banda nuada.",
        ],
        "vd": "El joc de la vida", "vd_sub": "quatre regles, comportament infinit",
        "vd_desc": "Cèl·lules que neixen i moren segons quantes veïnes tenen. De quatre regles en surten planadors, canons i patrons que triguen mil generacions a calmar-se.",
        "vd_p": "Dibuixa cèl·lules tocant la quadrícula o tria una figura, i prem «Juga».",
        "juga": "Juga / Pausa", "pas": "Un pas", "netejar": "Buida", "figura": "Figura", "vel": "Velocitat", "gen": "Generació", "pob": "Cèl·lules vives", "tor": "Vores unides",
        "figs": [("planador", "Planador"), ("nau", "Nau"), ("pulsar", "Púlsar"), ("canó", "Canó"), ("rpento", "R-pentominó"), ("acorn", "Gla"), ("atzar", "A l'atzar")],
        "vd_per": "Les regles", "vd_per_l": [
            "Cada casella és viva o morta i té vuit veïnes.",
            "Una cèl·lula viva amb 2 o 3 veïnes vives sobreviu; si no, mor (de solitud o de superpoblació).",
            "Una casella morta amb exactament 3 veïnes vives neix.",
            "El va inventar John Conway el 1970 i el va donar a conèixer Martin Gardner a Scientific American. El canó de planadors (Bill Gosper, 1970) va ser el primer patró que creix sense límit.",
            "L'R-pentominó, de només 5 cèl·lules, triga 1103 generacions a estabilitzar-se. Amb aquestes regles es pot construir un ordinador: el joc és Turing-complet.",
            "Amb «Vores unides», el que surt per un costat entra pel contrari (com en un dònut).",
        ],
        "fr": "Fractals", "fr_sub": "Koch, Sierpinski i Mandelbrot",
        "fr_desc": "Figures que es repeteixen dins de si mateixes: un floc de perímetre infinit i àrea finita, un triangle d'àrea zero i el conjunt de Mandelbrot.",
        "fr_p": "Tria un fractal i puja les iteracions. A Mandelbrot, toca per apropar-t'hi.",
        "koch": "Floc de Koch", "sierp": "Triangle de Sierpinski", "mandel": "Mandelbrot", "iter": "Iteracions", "allunya": "Allunya", "reinicia": "Torna a l'inici",
        "fr_per": "Què tenen d'estrany", "fr_per_l": [
            "Floc de Koch (Helge von Koch, 1904): a cada pas, cada costat es converteix en quatre d'un terç. El perímetre es multiplica per 4/3 cada vegada i creix sense límit, però l'àrea no passa de 8/5 de la del triangle inicial.",
            "Triangle de Sierpinski (Wacław Sierpiński, 1915): es treu el triangle central i es repeteix als tres que queden. Cada pas deixa 3/4 de l'àrea: al final, l'àrea és zero.",
            "La dimensió fractal mesura com creix la mida en ampliar: si en multiplicar per 3 l'escala en surten 4 còpies, la dimensió és log 4 / log 3 ≈ 1,26. Ni una línia (1) ni una superfície (2).",
            "Conjunt de Mandelbrot: els nombres complexos c per als quals z → z² + c, començant a 0, no s'escapa a l'infinit. Els colors indiquen quant triga a escapar-se. La vora és infinitament complicada a qualsevol augment.",
        ],
        "cp": "Criptografia", "cp_sub": "el xifratge de Cèsar i com trencar-lo",
        "cp_desc": "Xifra un missatge desplaçant l'alfabet i després desxifra'n un de secret sense saber-ne la clau, comptant quantes vegades hi surt cada lletra.",
        "cp_p": "A dalt, xifra o desxifra amb la clau que triïs. A baix, descobreix la clau d'un missatge secret.",
        "cesar": "Xifratge de Cèsar", "text": "Text", "clau": "Clau", "xifra": "Xifra", "desxifra": "Desxifra", "sortida": "Resultat",
        "repte": "Un missatge secret", "prova": "Prova una clau", "freq_msg": "Lletres del missatge", "freq_idi": "Lletres del català", "nou_msg": "Un altre missatge", "auto": "Pista: busca per freqüències",
        "text0": "Vine a l'aula de matemàtiques a les nou",
        "cp_per": "Com funciona", "cp_per_l": [
            "Segons Suetoni, Juli Cèsar canviava cada lletra per la que va tres posicions després a l'alfabet. Amb clau k, cada lletra avança k posicions; per desxifrar, retrocedeix k.",
            "Només hi ha 26 claus possibles: es poden provar totes. Però hi ha un truc millor: en català la lletra més freqüent és la E, seguida de la A.",
            "Comptar les lletres d'un missatge xifrat i comparar-ho amb les de l'idioma es diu anàlisi de freqüències. El va descriure el matemàtic àrab Al-Kindí al segle IX.",
            "Abans de xifrar es treuen els accents (la ç passa a ser c), perquè l'alfabet té 26 lletres. Els espais i els signes no canvien.",
        ],
        "ts": "Tessel·lacions", "ts_sub": "mosaics a l'estil d'Escher",
        "ts_desc": "Deforma la vora d'una rajola: el que treus d'un costat apareix al costat oposat, i el pla es continua omplint sense forats.",
        "ts_p": "Arrossega els punts de la vora de la rajola del centre. El costat oposat es deforma igual i el mosaic continua tancant.",
        "quadrat": "Quadrat", "hexagon": "Hexàgon", "atzar": "A l'atzar", "recta": "Vores rectes", "nets": "Amaga els punts", "forma": "Forma",
        "ts_per": "La idea", "ts_per_l": [
            "Només hi ha tres polígons regulars que omplen el pla tot sols: el triangle, el quadrat i l'hexàgon (els seus angles divideixen 360°).",
            "Si una rajola es repeteix només per translacions, cada costat ha d'encaixar amb l'oposat. Per això, el que es treu d'un costat s'ha d'afegir al del davant.",
            "M. C. Escher va fer servir aquesta idea (i girs i simetries) per convertir rajoles en ocells, peixos i sargantanes.",
            "Amb el quadrat hi ha dues parelles de costats oposats; amb l'hexàgon, tres.",
        ],
        "dp": "El dilema del presoner", "dp_sub": "cooperar o trair",
        "dp_desc": "Si tots dos cooperen, guanyen; si un traeix, guanya més. Què convé quan es juga moltes vegades? Juga contra estratègies i munta'ls un torneig.",
        "dp_p": "A cada ronda tries cooperar o trair sense saber què farà l'altre. Després, enfronta totes les estratègies entre si.",
        "coopera": "Coopera", "traeix": "Traeix", "rival": "Rival", "rondes": "Rondes", "nova": "Una altra partida",
        "jugar": "Juga tu", "torneig": "Torneig", "fes_torneig": "Fes el torneig", "soroll": "Amb un 5 % d'errors", "evol": "Evolució", "fes_evol": "Mira l'evolució", "tria": "Estratègies",
        "dp_per": "Les regles i la història", "dp_per_l": [
            "Punts de cada ronda: si tots dos cooperen, 3 cadascú; si tots dos traeixen, 1; si un traeix i l'altre coopera, 5 per al que traeix i 0 per a l'altre.",
            "En una sola ronda, trair sempre dona més, facis el que facis l'altre. Però si tots dos pensen així, treuen 1 en lloc de 3: aquest és el dilema.",
            "El van plantejar Merrill Flood i Melvin Dresher el 1950 i Albert Tucker li va posar la història dels presoners.",
            "El 1980 Robert Axelrod va organitzar tornejos entre programes. Va guanyar «Ull per ull» (Anatol Rapoport): cooperar la primera vegada i després copiar el que ha fet l'altre.",
            "Al torneig d'aquí, cada estratègia juga 200 rondes contra totes (també contra ella mateixa). A l'evolució, les que treuen més punts tenen més descendència a la generació següent.",
        ],
        "sm": "La paradoxa de Simpson", "sm_sub": "guanya a cada grup i perd en el total",
        "sm_desc": "Un tractament és millor en els casos lleus i en els greus, però pitjor en el total. No és un error de comptes: passa amb dades reals.",
        "sm_p": "Compara les dues opcions a cada grup i en el total. A l'exemple propi pots canviar els nombres.",
        "ex": "Exemple", "rinyo": "Càlculs renals", "bat": "Beisbol", "propi": "El teu",
        "sm_per": "Per què passa", "sm_per_l": [
            "El total no és la mitjana dels dos percentatges: cada grup pesa segons quants casos té.",
            "Als càlculs renals, el tractament A es va fer servir sobretot en els casos difícils (càlculs grans), on l'èxit és menor amb qualsevol tractament. Per això el seu total surt pitjor encara que sigui millor a cada grup.",
            "Moralitat: abans de comparar totals, cal mirar si hi ha una variable amagada (aquí, la mida del càlcul) que reparteix els casos de manera desigual.",
            "Porta el nom d'Edward Simpson, que la va descriure el 1951, tot i que Udny Yule ja l'havia notada el 1903.",
        ],
        "rb": "El rattleback", "rb_sub": "la pedra celta que només gira cap a un costat",
        "rb_desc": "Una peça corba que gira bé en un sentit; en l'altre es posa a capcinejar i fa mitja volta tota sola. I si li dones un copet a una punta, comença a girar.",
        "rb_p": "Fes-lo girar cap a un costat o cap a l'altre, o dona-li un copet. Arrossega per mirar-lo des d'un altre costat.",
        "tipus": "Model", "celta": "Celta", "tortuga": "Curt i ample", "doble": "Dels dos costats", "horari": "Gira ↻", "antihorari": "Gira ↺", "toc": "Cop a una punta", "costat": "Cop de costat", "atura": "Atura",
        "rb_per": "Com ho fa", "rb_per_l": [
            "La part de sota és com mig ou allargat. La clau és que la massa està una mica torta respecte d'aquesta forma: els eixos en què la massa està repartida no coincideixen amb els de la curvatura.",
            "En girar en el sentit «dolent», aquesta torsió converteix el gir en capcineig (es balanceja de punta a punta). El capcineig, al seu torn, empeny el gir cap a l'altre costat. Al revés no passa: en el sentit «bo» el capcineig s'apaga.",
            "No es crea energia: el gir passa a balanceig i el balanceig torna a ser gir. El fregament amb la taula és imprescindible (rodola sense lliscar).",
            "Es diu pedra celta perquè els arqueòlegs van notar l'efecte en destrals de pedra antigues. Es ven amb molts noms (rattleback, celt, «Russian rattleback»…), sempre amb la mateixa idea.",
            "La gràfica mostra el gir (amunt, sentit horari) i el balanceig. «Dels dos costats» és un disseny que canvia de sentit diverses vegades.",
            "La simulació resol les equacions d'un sòlid que rodola sense lliscar, amb una mica de fregament de l'aire.",
        ],
        "tt": "La baldufa que es capgira", "tt_sub": "tippe top",
        "tt_desc": "Una baldufa en forma de bola amb un pal. La llances amb el pal cap amunt i, al cap d'uns segons, es capgira tota sola i gira sobre el pal.",
        "tt_p": "Tria la velocitat de gir i llança-la. Fixa't en l'alçada del centre de masses (el punt negre).",
        "w": "Velocitat de gir", "llanca": "Llança", "sense": "Sense fregament",
        "tt_per": "Per què es capgira", "tt_per_l": [
            "El centre de masses (el punt negre) és una mica per sota del centre de la bola. En capgirar-se, puja: guanya energia potencial.",
            "Aquesta energia surt del gir: el fregament de la bola en lliscar sobre la taula frena la rotació i, alhora, fa inclinar la baldufa cada vegada més.",
            "Sense fregament no passa (prova-ho amb la casella). I si gira massa a poc a poc, tampoc: no té temps.",
            "Hi ha una foto famosa de Niels Bohr i Wolfgang Pauli mirant-ne una amb molta atenció.",
            "La simulació resol les equacions d'una bola rígida amb el centre de masses desplaçat i fregament de lliscament amb la taula.",
        ],
        "lv": "El levitró", "lv_sub": "una baldufa que sura sobre un imant",
        "lv_desc": "Una baldufa imantada sura sobre una base imantada, però només si pesa el just i gira dins d'una finestra de velocitats. Ajusta'n el pes amb volanderes.",
        "lv_p": "Tria quantes volanderes porta i a quina velocitat gira, i deixa-la anar. Si no sura, el missatge diu per què.",
        "pes": "Pes", "gir": "Gir", "solta": "Deixa-la anar",
        "lv_per": "Com sura", "lv_per_l": [
            "Amb imants quiets no es pot surar de manera estable: ho va demostrar Samuel Earnshaw el 1842. Sense girar, la baldufa es capgira i s'enganxa a la base.",
            "Girant, la baldufa es comporta com un giroscopi: no es capgira i el seu imant segueix la direcció del camp. Així la força magnètica l'empeny cap amunt.",
            "Només hi ha una franja estreta d'alçades (en verd) on està subjecta alhora cap amunt i cap als costats. Per això el pes ha de ser just: amb més pes cau, amb menys se'n va per un costat.",
            "La gràfica de sota és l'energia potencial al llarg de l'eix: la baldufa es queda al fons de la vall, si n'hi ha.",
            "L'aire la va frenant i, quan baixa del gir mínim, cau. El va inventar Roy Harrigan (patent del 1983); Michael Berry en va explicar la física el 1996.",
            "El camp de la base es calcula com el d'un imant en forma d'anell. Les xifres (alçades, finestra de gir) són de la simulació, no d'una joguina concreta.",
        ],
    },
    "en": {
        "fis": "Physics toys",
        "qc": "Four colours", "qc_sub": "colour a map so no neighbours match",
        "qc_desc": "Colour a map so that two neighbouring regions never share a colour. Four are always enough; three sometimes are not.",
        "qc_p": "Tap a region to colour it, without two neighbours sharing a colour. Conflicting borders show in red.",
        "regions": "Regions", "nou": "New map", "roda": "The wheel", "buida": "Clear colours", "quatre": "Solve with 4", "tres": "Are 3 enough?", "pinzell": "Colour", "esborra": "Erase",
        "qc_per": "The theorem", "qc_per_l": [
            "In 1852 Francis Guthrie, colouring a map of the counties of England, suspected that four colours were enough for any map. Two regions that only touch at a point do not count as neighbours.",
            "That five are enough was proved in 1890 (Heawood) with a short argument. Four took more than a century.",
            "Kenneth Appel and Wolfgang Haken proved it in 1976 by reducing the problem to almost 2000 configurations checked by a computer: it was the first major computer-assisted proof, and many people disputed it.",
            "Robertson, Sanders, Seymour and Thomas simplified it in 1997, and in 2005 Georges Gonthier verified the whole proof with the Coq proof assistant.",
            "Three are not always enough: in «The wheel», a region surrounded by a ring of five already forces four.",
        ],
        "mb": "The Möbius strip", "mb_sub": "a surface with only one side",
        "mb_desc": "A strip with a half twist has only one side and one edge. Paint it and cut it down the middle or a third of the way in: the result is surprising.",
        "mb_p": "Choose how many half twists the strip has. Drag to turn it, paint one side or cut it.",
        "mitges": "Half twists", "pinta": "Paint one side", "tall": "Cut", "cap": "Uncut", "mig": "Down the middle", "terc": "At one third",
        "mb_per": "To make one in class", "mb_per_l": [
            "August Möbius and Johann Listing described it independently in 1858.",
            "With a strip of paper: join the ends after giving one a half twist. Run your finger along the middle without lifting it and you come back to the start having covered «both sides».",
            "Cut down the middle, it does not fall into two: you get a single band, twice as long, with two full twists.",
            "Cut a third of the way from the edge, you get two linked bands: a Möbius strip and another twice as long.",
            "With two half twists there are two sides; with three, one again, and cutting it down the middle gives a knotted band.",
        ],
        "vd": "The Game of Life", "vd_sub": "four rules, endless behaviour",
        "vd_desc": "Cells that are born and die depending on how many neighbours they have. Four rules give gliders, guns and patterns that take a thousand generations to settle.",
        "vd_p": "Draw cells by tapping the grid or choose a pattern, and press «Play».",
        "juga": "Play / Pause", "pas": "One step", "netejar": "Clear", "figura": "Pattern", "vel": "Speed", "gen": "Generation", "pob": "Live cells", "tor": "Wrap edges",
        "figs": [("planador", "Glider"), ("nau", "Spaceship"), ("pulsar", "Pulsar"), ("canó", "Glider gun"), ("rpento", "R-pentomino"), ("acorn", "Acorn"), ("atzar", "Random")],
        "vd_per": "The rules", "vd_per_l": [
            "Each square is alive or dead and has eight neighbours.",
            "A live cell with 2 or 3 live neighbours survives; otherwise it dies (of loneliness or overcrowding).",
            "A dead square with exactly 3 live neighbours comes to life.",
            "John Conway invented it in 1970 and Martin Gardner made it famous in Scientific American. The glider gun (Bill Gosper, 1970) was the first pattern found that grows without limit.",
            "The R-pentomino, only 5 cells, takes 1103 generations to settle. With these rules you can build a computer: the game is Turing complete.",
            "With «Wrap edges», whatever leaves on one side comes back on the opposite one (as on a doughnut).",
        ],
        "fr": "Fractals", "fr_sub": "Koch, Sierpinski and Mandelbrot",
        "fr_desc": "Shapes that repeat inside themselves: a snowflake with infinite perimeter and finite area, a triangle with zero area, and the Mandelbrot set.",
        "fr_p": "Choose a fractal and raise the iterations. In Mandelbrot, tap to zoom in.",
        "koch": "Koch snowflake", "sierp": "Sierpinski triangle", "mandel": "Mandelbrot", "iter": "Iterations", "allunya": "Zoom out", "reinicia": "Back to start",
        "fr_per": "What is strange about them", "fr_per_l": [
            "Koch snowflake (Helge von Koch, 1904): at each step every side becomes four sides a third as long. The perimeter is multiplied by 4/3 each time and grows without limit, but the area never exceeds 8/5 of the starting triangle.",
            "Sierpinski triangle (Wacław Sierpiński, 1915): remove the middle triangle and repeat on the three that remain. Each step keeps 3/4 of the area: in the end the area is zero.",
            "Fractal dimension measures how size grows when you scale up: if tripling the scale gives 4 copies, the dimension is log 4 / log 3 ≈ 1.26. Neither a line (1) nor a surface (2).",
            "The Mandelbrot set: the complex numbers c for which z → z² + c, starting from 0, does not escape to infinity. The colours show how quickly it escapes. The boundary is infinitely intricate at any zoom.",
        ],
        "cp": "Cryptography", "cp_sub": "the Caesar cipher and how to break it",
        "cp_desc": "Encrypt a message by shifting the alphabet, then crack a secret one without the key, by counting how often each letter appears.",
        "cp_p": "At the top, encrypt or decrypt with the key you choose. Below, find the key of a secret message.",
        "cesar": "Caesar cipher", "text": "Text", "clau": "Key", "xifra": "Encrypt", "desxifra": "Decrypt", "sortida": "Result",
        "repte": "A secret message", "prova": "Try a key", "freq_msg": "Letters in the message", "freq_idi": "Letters in English", "nou_msg": "New message", "auto": "Hint: search by frequencies",
        "text0": "Come to the maths classroom at nine",
        "cp_per": "How it works", "cp_per_l": [
            "According to Suetonius, Julius Caesar replaced each letter with the one three places later in the alphabet. With key k, each letter moves forward k places; to decrypt, move back k.",
            "There are only 26 possible keys, so you can try them all. But there is a better trick: in English the most common letter is E, followed by T.",
            "Counting the letters of an encrypted message and comparing them with those of the language is called frequency analysis. The Arab mathematician Al-Kindi described it in the 9th century.",
            "Accents are removed before encrypting, because the alphabet has 26 letters. Spaces and punctuation do not change.",
        ],
        "ts": "Tessellations", "ts_sub": "Escher-style tilings",
        "ts_desc": "Reshape the edge of a tile: whatever you take from one side appears on the opposite side, and the plane still fills with no gaps.",
        "ts_p": "Drag the points on the edge of the central tile. The opposite side changes in the same way and the tiling still fits.",
        "quadrat": "Square", "hexagon": "Hexagon", "atzar": "Random", "recta": "Straight edges", "nets": "Hide the points", "forma": "Shape",
        "ts_per": "The idea", "ts_per_l": [
            "Only three regular polygons fill the plane on their own: the triangle, the square and the hexagon (their angles divide 360°).",
            "If a tile repeats only by translations, each side must fit its opposite. So whatever you remove from one side must be added to the side facing it.",
            "M. C. Escher used this idea (plus rotations and reflections) to turn tiles into birds, fish and lizards.",
            "The square has two pairs of opposite sides; the hexagon has three.",
        ],
        "dp": "The prisoner's dilemma", "dp_sub": "cooperate or defect",
        "dp_desc": "If both cooperate, both win; if one defects, they win more. What pays when you play many times? Play against strategies and run a tournament.",
        "dp_p": "Each round you choose to cooperate or defect without knowing what the other will do. Then pit all the strategies against each other.",
        "coopera": "Cooperate", "traeix": "Defect", "rival": "Opponent", "rondes": "Rounds", "nova": "New game",
        "jugar": "You play", "torneig": "Tournament", "fes_torneig": "Run the tournament", "soroll": "With 5 % mistakes", "evol": "Evolution", "fes_evol": "Show the evolution", "tria": "Strategies",
        "dp_per": "Rules and history", "dp_per_l": [
            "Points per round: if both cooperate, 3 each; if both defect, 1 each; if one defects and the other cooperates, 5 for the defector and 0 for the other.",
            "In a single round, defecting always pays more, whatever the other does. But if both think that way, they get 1 instead of 3: that is the dilemma.",
            "Merrill Flood and Melvin Dresher posed it in 1950, and Albert Tucker gave it the story of the prisoners.",
            "In 1980 Robert Axelrod ran tournaments between computer programs. «Tit for tat» (Anatol Rapoport) won: cooperate first, then copy what the other did.",
            "In the tournament here, each strategy plays 200 rounds against all the others (including itself). In the evolution, those that score more have more offspring in the next generation.",
        ],
        "sm": "Simpson's paradox", "sm_sub": "wins in every group, loses overall",
        "sm_desc": "A treatment is better for mild cases and for severe ones, yet worse overall. It is not an arithmetic mistake: it happens with real data.",
        "sm_p": "Compare the two options in each group and overall. In your own example you can change the numbers.",
        "ex": "Example", "rinyo": "Kidney stones", "bat": "Baseball", "propi": "Your own",
        "sm_per": "Why it happens", "sm_per_l": [
            "The total is not the average of the two percentages: each group counts according to how many cases it has.",
            "With the kidney stones, treatment A was used mostly on the hard cases (large stones), where any treatment succeeds less often. So its total comes out worse even though it is better in each group.",
            "Moral: before comparing totals, check whether a hidden variable (here, the size of the stone) splits the cases unevenly.",
            "It is named after Edward Simpson, who described it in 1951, although Udny Yule had already noticed it in 1903.",
        ],
        "rb": "The rattleback", "rb_sub": "the celt that only spins one way",
        "rb_desc": "A curved piece that spins happily one way; the other way it starts to rock and reverses on its own. And if you tap one end, it starts to spin.",
        "rb_p": "Spin it one way or the other, or give it a tap. Drag to look at it from another side.",
        "tipus": "Model", "celta": "Celt", "tortuga": "Short and wide", "doble": "Both ways", "horari": "Spin ↻", "antihorari": "Spin ↺", "toc": "Tap one end", "costat": "Tap the side", "atura": "Stop",
        "rb_per": "How it works", "rb_per_l": [
            "The underside is like half an elongated egg. The key is that the mass is slightly skewed relative to that shape: the axes of the mass distribution do not line up with the axes of the curvature.",
            "Spinning the «wrong» way, that skew turns spin into pitching (rocking end to end). The pitching in turn pushes the spin the other way. The reverse does not happen: spinning the «right» way, the pitching dies out.",
            "No energy is created: spin turns into rocking and rocking back into spin. Friction with the table is essential (it rolls without slipping).",
            "It is called a celt because archaeologists noticed the effect in ancient stone axes. It is sold under many names (rattleback, celt, «Russian rattleback»…), always with the same idea.",
            "The graph shows the spin (up means clockwise) and the rocking. «Both ways» is a design that reverses several times.",
            "The simulation solves the equations of a rigid body rolling without slipping, with a little air drag.",
        ],
        "tt": "The tippe top", "tt_sub": "a top that turns itself over",
        "tt_desc": "A ball-shaped top with a stem. You spin it stem up and, after a few seconds, it turns itself over and spins on its stem.",
        "tt_p": "Choose the spin speed and launch it. Watch the height of the centre of mass (the black dot).",
        "w": "Spin speed", "llanca": "Launch", "sense": "No friction",
        "tt_per": "Why it flips", "tt_per_l": [
            "The centre of mass (the black dot) is slightly below the centre of the ball. As it flips, it rises: it gains potential energy.",
            "That energy comes from the spin: friction as the ball slides on the table slows the rotation and, at the same time, tilts the top more and more.",
            "Without friction it does not happen (try the checkbox). Nor if it spins too slowly: there is not enough time.",
            "There is a famous photo of Niels Bohr and Wolfgang Pauli watching one very closely.",
            "The simulation solves the equations of a rigid ball with an offset centre of mass and sliding friction on the table.",
        ],
        "lv": "The levitron", "lv_sub": "a top that floats over a magnet",
        "lv_desc": "A magnetised top floats above a magnetised base, but only if its weight is just right and it spins within a window of speeds. Adjust the weight with washers.",
        "lv_p": "Choose how many washers it carries and how fast it spins, then release it. If it does not float, the message says why.",
        "pes": "Weight", "gir": "Spin", "solta": "Release",
        "lv_per": "How it floats", "lv_per_l": [
            "Static magnets cannot hold anything in stable levitation: Samuel Earnshaw proved it in 1842. Without spinning, the top flips over and sticks to the base.",
            "Spinning, the top behaves like a gyroscope: it does not flip, and its magnet follows the direction of the field. So the magnetic force pushes it up.",
            "There is only a narrow band of heights (in green) where it is held both vertically and sideways. That is why the weight must be just right: heavier and it falls, lighter and it slides off to one side.",
            "The graph below is the potential energy along the axis: the top sits at the bottom of the valley, if there is one.",
            "The air slows it down and, once it drops below the minimum spin, it falls. Roy Harrigan invented it (patented in 1983); Michael Berry explained the physics in 1996.",
            "The field of the base is computed as that of a ring-shaped magnet. The numbers (heights, spin window) come from the simulation, not from any particular toy.",
        ],
    },
}


def _pag(lang, slug, k, cos, js):
    w = W[lang]
    return pagina(lang, f"/docencia/juegos/{slug}/", w[k], w[k + "_desc"], migues(lang), cos,
                  extra_head=f'<script defer src="/assets/js/{js}.js?v={V}"></script>\n')


def quatre_colors(lang):
    w = W[lang]
    pinz = "".join(f'<button type="button" class="qc-pz" data-pinzell="{i}" aria-label="{w["pinzell"]} {i + 1}"><i style="background:{c}"></i></button>'
                   for i, c in enumerate(("#f4a261", "#2a9d8f", "#e9c46a", "#8ecae6")))
    cos = capcalera(lang, w["qc"], w["qc_p"]) + f"""
    <div id="quatre-colors" class="jc-app qc">
      <div class="dn-eines">
        <span class="dn-camp">{w["pinzell"]}</span>
        <div class="dn-nivell" role="group" aria-label="{w["pinzell"]}">{pinz}<button type="button" data-pinzell="-1">{w["esborra"]}</button></div>
        <span class="dn-camp">{w["regions"]}</span>
        {seg("data-n", [(8, 8), (16, 16), (30, 30)], w["regions"])}
      </div>
      <canvas class="jc-cv" id="qc-mapa"></canvas>
      <p class="qc-estat" id="qc-estat" aria-live="polite"></p>
      <p class="kb-msg" id="qc-msg" role="status"></p>
      <div class="dn-accions">
        <button type="button" class="btn dn-primari" id="qc-tres">{w["tres"]}</button>
        <button type="button" class="btn btn-secondary" id="qc-quatre">{w["quatre"]}</button>
        <button type="button" class="btn btn-secondary" id="qc-buida">{w["buida"]}</button>
        <button type="button" class="btn btn-secondary" id="qc-nou">{w["nou"]}</button>
        <button type="button" class="btn btn-secondary" id="qc-roda">{w["roda"]}</button>
      </div>
    </div>
""" + plec(w["qc_per"], w["qc_per_l"])
    return _pag(lang, "cuatro-colores", "qc", cos, "quatre-colors")


def mobius(lang):
    w = W[lang]
    cos = capcalera(lang, w["mb"], w["mb_p"]) + f"""
    <div id="mobius" class="jc-app mb">
      <div class="dn-eines">
        <span class="dn-camp">{w["mitges"]}</span>
        {seg("data-k", [(k, k) for k in (0, 1, 2, 3)], w["mitges"])}
        <span class="dn-camp">{w["tall"]}</span>
        {seg("data-tall", [("cap", w["cap"]), ("mig", w["mig"]), ("terc", w["terc"])], w["tall"])}
      </div>
      <canvas class="jc-cv jc-mou" id="mb-cv"></canvas>
      <p class="qc-estat" id="mb-dades" aria-live="polite"></p>
      <p class="kb-msg" id="mb-msg" role="status"></p>
      <div class="dn-accions"><button type="button" class="btn dn-primari" id="mb-pinta">{w["pinta"]}</button></div>
    </div>
""" + plec(w["mb_per"], w["mb_per_l"])
    return _pag(lang, "mobius", "mb", cos, "mobius")


def vida(lang):
    w = W[lang]
    figs = "".join(f'<button type="button" data-fig="{k}">{n}</button>' for k, n in w["figs"])
    cos = capcalera(lang, w["vd"], w["vd_p"]) + f"""
    <div id="vida" class="jc-app vd">
      <div class="dn-eines">
        <span class="dn-camp">{w["figura"]}</span>
        <div class="dn-nivell vd-figs" role="group" aria-label="{w["figura"]}">{figs}</div>
      </div>
      <canvas class="jc-cv jc-mou" id="vd-cv"></canvas>
      <div class="dn-accions">
        <button type="button" class="btn dn-primari" id="vd-juga">{w["juga"]}</button>
        <button type="button" class="btn btn-secondary" id="vd-pas">{w["pas"]}</button>
        <button type="button" class="btn btn-secondary" id="vd-buida">{w["netejar"]}</button>
        <label class="dn-camp">{w["vel"]} <input type="range" id="vd-vel" min="1" max="30" value="8"> <b id="vd-vel-val">8</b></label>
        <label class="dn-camp"><input type="checkbox" id="vd-tor" checked> {w["tor"]}</label>
      </div>
      <dl class="gl-dades"><div><dt>{w["gen"]}</dt><dd id="vd-gen">0</dd></div><div><dt>{w["pob"]}</dt><dd id="vd-pob">0</dd></div></dl>
    </div>
""" + plec(w["vd_per"], w["vd_per_l"])
    return _pag(lang, "vida", "vd", cos, "vida")


def fractals(lang):
    w = W[lang]
    cos = capcalera(lang, w["fr"], w["fr_p"]) + f"""
    <div id="fractals" class="jc-app fr" data-tab="koch">
      <div class="dn-eines">
        {seg("data-tab", [("koch", w["koch"]), ("sierp", w["sierp"]), ("mandel", w["mandel"])], w["fr"])}
        <label class="dn-camp fr-iter">{w["iter"]} <input type="range" id="fr-n" min="0" max="6" value="3"> <b id="fr-n-val">3</b></label>
      </div>
      <canvas class="jc-cv" id="fr-cv"></canvas>
      <p class="qc-estat" id="fr-hint"></p>
      <div class="dn-accions fr-mandel">
        <button type="button" class="btn btn-secondary" id="fr-allunya">{w["allunya"]}</button>
        <button type="button" class="btn btn-secondary" id="fr-reinicia">{w["reinicia"]}</button>
      </div>
      <dl class="gl-dades" id="fr-dades"></dl>
    </div>
""" + plec(w["fr_per"], w["fr_per_l"])
    return _pag(lang, "fractales", "fr", cos, "fractals")


def cripto(lang):
    w = W[lang]
    cos = capcalera(lang, w["cp"], w["cp_p"]) + f"""
    <div id="cripto" class="jc-app cp">
      <h2 class="jc-h2">{w["cesar"]}</h2>
      <label class="cp-lab" for="cp-text">{w["text"]}</label>
      <textarea id="cp-text" class="cp-text" rows="2" spellcheck="false">{w["text0"]}</textarea>
      <div class="dn-eines">
        <select id="cp-mode" aria-label="{w["xifra"]} / {w["desxifra"]}"><option value="xif">{w["xifra"]}</option><option value="des">{w["desxifra"]}</option></select>
        <label class="dn-camp">{w["clau"]} <input type="range" id="cp-k" min="0" max="25" value="3"> <b id="cp-k-val">3</b></label>
      </div>
      <div class="cp-abc" id="cp-abc" aria-hidden="true"></div>
      <p class="cp-lab">{w["sortida"]}</p>
      <p class="cp-sortida" id="cp-sortida" aria-live="polite"></p>
      <h2 class="jc-h2">{w["repte"]}</h2>
      <p class="cp-secret" id="cp-secret" aria-live="polite"></p>
      <div class="dn-eines">
        <label class="dn-camp">{w["prova"]} <input type="range" id="cp-prova" min="0" max="25" value="0"> <b id="cp-prova-val"></b></label>
      </div>
      <p class="kb-msg" id="cp-msg" role="status"></p>
      <div class="cp-freqs">
        <div><p class="cp-lab">{w["freq_msg"]}</p><div class="cp-f" id="cp-f-msg"></div></div>
        <div><p class="cp-lab">{w["freq_idi"]}</p><div class="cp-f" id="cp-f-idi"></div></div>
      </div>
      <p class="qc-estat" id="cp-ajuda"></p>
      <div class="dn-accions">
        <button type="button" class="btn btn-secondary" id="cp-auto">{w["auto"]}</button>
        <button type="button" class="btn btn-secondary" id="cp-nou">{w["nou_msg"]}</button>
      </div>
    </div>
""" + plec(w["cp_per"], w["cp_per_l"])
    return _pag(lang, "criptografia", "cp", cos, "cripto")


def tesseles(lang):
    w = W[lang]
    cos = capcalera(lang, w["ts"], w["ts_p"]) + f"""
    <div id="tesseles" class="jc-app ts">
      <div class="dn-eines">
        {seg("data-forma", [("quadrat", w["quadrat"]), ("hexagon", w["hexagon"])], w["forma"])}
        <label class="dn-camp"><input type="checkbox" id="ts-nets"> {w["nets"]}</label>
      </div>
      <canvas class="jc-cv jc-mou" id="ts-cv"></canvas>
      <div class="dn-accions">
        <button type="button" class="btn dn-primari" id="ts-atzar">{w["atzar"]}</button>
        <button type="button" class="btn btn-secondary" id="ts-recta">{w["recta"]}</button>
      </div>
    </div>
""" + plec(w["ts_per"], w["ts_per_l"])
    return _pag(lang, "teselaciones", "ts", cos, "tesseles")


def presoner(lang):
    w = W[lang]
    cos = capcalera(lang, w["dp"], w["dp_p"]) + f"""
    <div id="presoner" class="jc-app pr-d">
      <h2 class="jc-h2">{w["jugar"]}</h2>
      <div class="dn-eines">
        <span class="dn-camp">{w["rondes"]}</span>
        {seg("data-n", [(5, 5), (10, 10), (20, 20)], w["rondes"])}
        <span class="dn-espai"></span>
        <button type="button" class="btn btn-secondary" id="pr-nova">{w["nova"]}</button>
      </div>
      <p class="kb-msg" id="pr-ronda" role="status"></p>
      <div class="dn-accions">
        <button type="button" class="btn dn-primari" id="pr-c">{w["coopera"]}</button>
        <button type="button" class="btn btn-secondary" id="pr-d">{w["traeix"]}</button>
      </div>
      <div class="pr-hist-w"><table class="pr-hist" id="pr-hist"></table></div>
      <dl class="gl-dades" id="pr-punts"></dl>
      <h2 class="jc-h2">{w["torneig"]}</h2>
      <p class="cp-lab">{w["tria"]}</p>
      <div class="pr-tria" id="pr-tria"></div>
      <div class="dn-accions">
        <button type="button" class="btn dn-primari" id="pr-torneig">{w["fes_torneig"]}</button>
        <button type="button" class="btn btn-secondary" id="pr-evol">{w["fes_evol"]}</button>
        <label class="dn-camp"><input type="checkbox" id="pr-soroll"> {w["soroll"]}</label>
      </div>
      <div class="pr-hist-w"><table class="pr-taula" id="pr-taula"></table></div>
      <canvas class="jc-cv pr-evo" id="pr-evo"></canvas>
      <div class="pr-llegenda" id="pr-llegenda"></div>
    </div>
""" + plec(w["dp_per"], w["dp_per_l"])
    return _pag(lang, "dilema-prisionero", "dp", cos, "presoner")


def simpson(lang):
    w = W[lang]
    cos = capcalera(lang, w["sm"], w["sm_p"]) + f"""
    <div id="simpson" class="jc-app sm">
      <div class="dn-eines">
        {seg("data-ex", [("rinyo", w["rinyo"]), ("bat", w["bat"]), ("propi", w["propi"])], w["ex"])}
      </div>
      <div class="pr-hist-w"><table class="sm-taula" id="sm-taula"></table></div>
      <div class="sm-barres" id="sm-barres"></div>
      <div class="sm-ll" id="sm-ll"></div>
      <p class="kb-msg" id="sm-msg" role="status"></p>
      <p class="qc-estat" id="sm-font"></p>
    </div>
""" + plec(w["sm_per"], w["sm_per_l"])
    return _pag(lang, "simpson", "sm", cos, "simpson")


def rattleback(lang):
    w = W[lang]
    cos = capcalera(lang, w["rb"], w["rb_p"]) + f"""
    <div id="rattleback" class="jc-app rb">
      <div class="dn-eines">
        {seg("data-tipus", [("celta", w["celta"]), ("tortuga", w["tortuga"]), ("doble", w["doble"])], w["tipus"])}
      </div>
      <canvas class="jc-cv jc-mou" id="rb-cv" width="900" height="420"></canvas>
      <p class="qc-estat" id="rb-estat" aria-live="polite"></p>
      <p class="kb-msg ok" id="rb-msg" role="status"></p>
      <div class="dn-accions">
        <button type="button" class="btn dn-primari" id="rb-horari">{w["horari"]}</button>
        <button type="button" class="btn dn-primari" id="rb-antihorari">{w["antihorari"]}</button>
        <button type="button" class="btn btn-secondary" id="rb-toc">{w["toc"]}</button>
        <button type="button" class="btn btn-secondary" id="rb-costat">{w["costat"]}</button>
        <button type="button" class="btn btn-secondary" id="rb-atura">{w["atura"]}</button>
      </div>
      <canvas class="jc-cv jc-graf" id="rb-gr" width="900" height="220"></canvas>
    </div>
""" + plec(w["rb_per"], w["rb_per_l"])
    return _pag(lang, "rattleback", "rb", cos, "rattleback")


def tippe_top(lang):
    w = W[lang]
    cos = capcalera(lang, w["tt"], w["tt_p"]) + f"""
    <div id="tippe-top" class="jc-app tt">
      <div class="dn-eines">
        <label class="dn-camp">{w["w"]} <input type="range" id="tt-w" min="30" max="200" step="5" value="150"> <b id="tt-w-val"></b></label>
        <label class="dn-camp"><input type="checkbox" id="tt-sense"> {w["sense"]}</label>
        <span class="dn-espai"></span>
        <button type="button" class="btn dn-primari" id="tt-llanca">{w["llanca"]}</button>
      </div>
      <canvas class="jc-cv" id="tt-cv" width="900" height="380"></canvas>
      <p class="kb-msg" id="tt-msg" role="status"></p>
      <dl class="gl-dades" id="tt-dades"></dl>
      <canvas class="jc-cv jc-graf" id="tt-gr" width="900" height="220"></canvas>
    </div>
""" + plec(w["tt_per"], w["tt_per_l"])
    return _pag(lang, "tippe-top", "tt", cos, "tippe-top")


def levitro(lang):
    w = W[lang]
    cos = capcalera(lang, w["lv"], w["lv_p"]) + f"""
    <div id="levitron" class="jc-app lv">
      <div class="dn-eines">
        <label class="dn-camp">{w["pes"]} <input type="range" id="lv-pes" min="0" max="10" value="5"> <b id="lv-pes-val"></b></label>
        <label class="dn-camp">{w["gir"]} <input type="range" id="lv-gir" min="5" max="50" value="30"> <b id="lv-gir-val"></b></label>
        <span class="dn-espai"></span>
        <button type="button" class="btn dn-primari" id="lv-solta">{w["solta"]}</button>
      </div>
      <canvas class="jc-cv" id="lv-cv" width="900" height="480"></canvas>
      <p class="kb-msg" id="lv-msg" role="status"></p>
      <dl class="gl-dades" id="lv-dades"></dl>
      <canvas class="jc-cv jc-graf" id="lv-gr" width="900" height="220"></canvas>
    </div>
""" + plec(w["lv_per"], w["lv_per_l"])
    return _pag(lang, "levitron", "lv", cos, "levitro")


NOUS = (("cuatro-colores", quatre_colors), ("mobius", mobius), ("vida", vida), ("fractales", fractals),
        ("criptografia", cripto), ("teselaciones", tesseles), ("dilema-prisionero", presoner), ("simpson", simpson),
        ("rattleback", rattleback), ("tippe-top", tippe_top), ("levitron", levitro))



# ─── Sisena tanda (l'Àlex, 16/12/2026): geometria i formes (Reuleaux, rodes quadrades,
# braquistòcrona, sòlids platònics, hipercub, Lissajous, Penrose, superfícies mínimes, catenària).
V6 = {
    "es": {
        "geo": "Geometría y formas",
        "ru": "El triángulo de Reuleaux", "ru_sub": "ruedas que no son redondas",
        "ru_desc": "Una figura que no es un círculo pero tiene siempre la misma anchura: rueda bajo una tabla sin que suba ni baje y hace agujeros casi cuadrados.",
        "ru_p": "Elige una figura y mírala rodar bajo una tabla o girar dentro de un cuadrado.",
        "figura": "Figura", "tri": "Triángulo", "pent": "Pentágono", "hept": "Heptágono", "cercle": "Círculo", "vista": "Vista", "rodar": "Rodar", "broca": "Taladro", "pausa": "Pausa",
        "ru_per": "Qué tiene de especial", "ru_per_l": [
            "Se dibuja con tres arcos: cada uno tiene el centro en un vértice del triángulo equilátero y pasa por los otros dos. La distancia entre dos rectas paralelas que lo tocan es siempre la misma: el lado del triángulo.",
            "Por eso una tabla apoyada sobre rodillos así no sube ni baja, aunque el centro de cada rodillo sí lo hace (la línea naranja).",
            "Teorema de Barbier (1860): toda figura de anchura constante w tiene perímetro π·w, como el círculo. De todas ellas, el triángulo de Reuleaux es la de menor área y el círculo la de mayor.",
            "Girando dentro de un cuadrado, lo toca siempre por los cuatro lados: con una broca así se taladran agujeros casi cuadrados (cubren alrededor del 98,8 % del cuadrado, con las esquinas un poco redondeadas).",
            "Lleva el nombre del ingeniero Franz Reuleaux (siglo XIX). Las monedas británicas de 20 y 50 peniques son heptágonos de Reuleaux: así las máquinas las miden bien en cualquier posición.",
        ],
        "rq": "Ruedas cuadradas", "rq_sub": "y un camino a medida",
        "rq_desc": "Una rueda cuadrada rueda tan suave como una redonda si el camino está hecho de arcos de catenaria invertidos. El eje no sube ni baja.",
        "rq_p": "Elige cuántos lados tiene la rueda. Quita el camino para ver qué pasaría sobre un suelo plano.",
        "costats": "Lados", "cami": "Con el camino adecuado",
        "rq_per": "Cómo funciona", "rq_per_l": [
            "Cada tramo del camino es un trozo de catenaria cabeza abajo, y = −cosh x (con la rueda de radio interior 1). Cada tramo mide exactamente lo mismo que un lado de la rueda.",
            "Al rodar sin deslizar, el punto de la rueda que toca el camino está siempre justo debajo del eje, a la altura que hace falta para que el eje quede plano (la línea discontinua).",
            "Funciona con cuadrados, pentágonos, hexágonos… y para cada uno hace falta un camino distinto. Con un triángulo no: las esquinas chocarían con el camino.",
            "Hay bicicletas y triciclos de ruedas cuadradas de verdad, por ejemplo en algunos museos de matemáticas.",
        ],
        "bq": "La braquistócrona", "bq_sub": "el camino más rápido no es el más corto",
        "bq_desc": "Carrera de bolas de A a B: por una recta, por un arco y por una cicloide. Gana la cicloide. Y además, desde cualquier altura, tarda lo mismo en llegar al fondo.",
        "bq_p": "Pulsa «Carrera» y mira quién llega antes a B. También puedes dibujar tu curva y competir.",
        "cursa": "Carrera", "tauto": "Tautócrona", "corre": "Salida", "dib": "Dibujar mi curva",
        "bq_per": "La historia", "bq_per_l": [
            "En 1696 Johann Bernoulli retó a los matemáticos de Europa: ¿por qué curva baja más rápido una bola de A a B, solo por la gravedad? Lo resolvieron él mismo, su hermano Jakob, Newton, Leibniz y L'Hôpital.",
            "La respuesta es la cicloide, la curva que dibuja un punto de una rueda que gira (aquí, cabeza abajo). La recta es el camino más corto pero no el más rápido: la cicloide baja muy deprisa al principio y gana velocidad pronto.",
            "Una curva que sube por encima de A no llega nunca: sin rozamiento, una bola no puede subir más alto de donde salió.",
            "Tautócrona: en una cicloide, una bola tarda lo mismo en llegar al fondo salga de donde salga, π·√(a/g). Christiaan Huygens lo usó en el siglo XVII para hacer relojes de péndulo más exactos.",
            "La animación va a cámara lenta ×2. Los tiempos son los reales para una cicloide de radio a = 1 m.",
        ],
        "pl": "Los sólidos platónicos", "pl_sub": "por qué solo hay cinco",
        "pl_desc": "Tetraedro, cubo, octaedro, dodecaedro e icosaedro: los únicos sólidos con todas las caras iguales y regulares. Gíralos, mira su dual y descubre por qué no hay un sexto.",
        "pl_p": "Elige un sólido y arrástralo para girarlo. Abajo, junta polígonos alrededor de un vértice.",
        "dual": "Ver el dual", "poligon": "Polígono", "quants": "Cuántos en el vértice", "vertex": "¿Cuántos caben en un vértice?",
        "pl_per": "Por qué solo cinco", "pl_per_l": [
            "En cada vértice se juntan al menos tres caras, y la suma de sus ángulos tiene que ser menor que 360°; si no, quedan planas o no caben.",
            "Triángulos (60°): 3, 4 o 5 por vértice (tetraedro, octaedro, icosaedro); 6 ya suman 360°. Cuadrados (90°): solo 3 (cubo). Pentágonos (108°): solo 3 (dodecaedro). Hexágonos (120°): 3 ya suman 360°.",
            "Euclides lo demostró en el último libro de los Elementos. Platón los asoció a los elementos (fuego, tierra, aire, agua y el cosmos) y Kepler intentó explicar las órbitas de los planetas encajándolos uno dentro de otro.",
            "Siempre se cumple V − A + C = 2 (Euler, 1758).",
            "El dual se obtiene poniendo un vértice en el centro de cada cara: el cubo y el octaedro son duales, igual que el dodecaedro y el icosaedro; el tetraedro es dual de sí mismo.",
        ],
        "hc": "El hipercubo", "hc_sub": "un cubo de cuatro dimensiones",
        "hc_desc": "Un punto que se mueve da un segmento; un segmento, un cuadrado; un cuadrado, un cubo; un cubo, un teseracto. Mira su sombra girar en la cuarta dimensión.",
        "hc_p": "Elige la dimensión. Arrastra para girar y mira cómo gira el teseracto en la cuarta dimensión.",
        "dim": "Dimensión", "gir4": "Girar en la 4.ª dimensión",
        "hc_per": "Cómo se construye", "hc_per_l": [
            "Para pasar de una dimensión a la siguiente se duplica la figura y se unen los vértices correspondientes. Por eso el número de vértices se duplica: 1, 2, 4, 8, 16.",
            "Cada color es una dirección: el teseracto tiene cuatro direcciones perpendiculares entre sí, y las aristas de cada color son paralelas.",
            "Lo que se ve es una sombra en perspectiva, como la foto de un cubo es una sombra en 2D. Al girar en un plano que incluye la cuarta dimensión, el cubo de dentro pasa a ser el de fuera.",
            "Las caras de dimensión k de un hipercubo de dimensión n son C(n, k)·2ⁿ⁻ᵏ. El nombre «teseracto» lo inventó Charles Howard Hinton en 1888, y Dalí pintó un hipercubo desplegado en Corpus Hypercubus (1954).",
        ],
        "lj": "Lissajous y espirógrafo", "lj_sub": "dibujar con círculos",
        "lj_desc": "Dos movimientos circulares a la vez dibujan curvas preciosas. Se cierran o no según una fracción, y el máximo común divisor dice cuándo.",
        "lj_p": "Mueve los controles y mira cómo se dibuja la curva. En el espirógrafo, cada dibujo nuevo va encima del anterior.",
        "lis": "Lissajous", "esp": "Espirógrafo", "fase": "Desfase", "anell": "Dientes del anillo", "roda": "Dientes de la rueda", "llapis": "Posición del lápiz", "esborra": "Borrar",
        "lj_per": "Qué hay detrás", "lj_per_l": [
            "Lissajous: x = sin(a·t + δ), y = sin(b·t). Si a y b son enteros, la curva se cierra; la forma depende solo de a : b simplificada. Es lo que se ve en un osciloscopio al juntar dos señales.",
            "Las estudió Jules Lissajous en 1857, con espejos pegados a diapasones y un rayo de luz.",
            "Espirógrafo: una rueda de r dientes gira dentro de un anillo de R dientes. El dibujo tiene R / mcd(R, r) puntas y se cierra después de r / mcd(R, r) vueltas de la rueda.",
            "Por eso, si R y r son primos entre sí, salen muchísimas puntas y tarda mucho en cerrarse.",
            "La curva se llama hipotrocoide. El juguete lo creó el ingeniero Denys Fisher en 1965.",
        ],
        "pn": "El mosaico de Penrose", "pn_sub": "llena el plano sin repetirse nunca",
        "pn_desc": "Dos rombos, uno grueso y uno fino, cubren el plano entero sin repetir nunca el mismo dibujo. Y la proporción entre ellos es el número áureo.",
        "pn_p": "Sube las iteraciones: cada triángulo se divide en otros más pequeños y el mosaico se hace más fino.",
        "iter": "Iteraciones", "trimostra": "Ver los triángulos",
        "pn_per": "Qué tiene de especial", "pn_per_l": [
            "Un mosaico normal se repite: si lo desplazas, coincide consigo mismo. Este no, nunca, por mucho que lo desplaces; pero cualquier trozo vuelve a aparecer en otros sitios.",
            "Roger Penrose lo encontró en 1974. Aquí se construye partiendo cada rombo en dos triángulos (de Robinson) y dividiéndolos una y otra vez.",
            "La proporción de rombos gruesos y finos se acerca a φ ≈ 1,618, el número áureo, que aparece también en los ángulos (36° y 72°).",
            "En 1982 Dan Shechtman encontró cristales con esta simetría de orden cinco, los cuasicristales, y ganó el Nobel de Química en 2011.",
            "En 2023, David Smith, un aficionado, encontró «el sombrero»: una sola pieza que llena el plano sin repetirse nunca. Lo demostró con Myers, Kaplan y Goodman-Strauss.",
        ],
        "sf": "Pompas de jabón", "sf_sub": "superficies mínimas y el camino más corto",
        "sf_desc": "Una pompa de jabón siempre busca la menor área posible. Así une ciudades con el camino más corto (con ángulos de 120°) y entre dos aros forma una catenoide.",
        "sf_p": "Gira armazones de alambre con su película de jabón. Después, acerca dos pompas hasta que se junten y mira la pared que comparten. Después, une pueblos con una película de jabón y estira una pompa entre dos aros hasta que se rompa.",
        "marcs": "Armazones", "mtetra": "Tetraedro", "mcub": "Cubo", "mprisma": "Prisma", "pompes": "Pompas", "mida2": "Tamaño de la segunda", "separa": "Separarlas", "steiner": "El camino más corto", "aros": "Entre dos aros", "pobles": "Pueblos",
        "sf_cl": "Para hacerlo en clase", "sf_cl_l": [
            "Agua, un buen chorro de lavavajillas y un poco de glicerina. Con alambre o pajitas se hacen armazones: al sacarlos del agua jabonosa, la película elige sola la superficie de área mínima.",
            "Dos placas de metacrilato separadas por unos palillos clavados (los pueblos): al sumergirlas, la película dibuja el árbol de Steiner con sus ángulos de 120°.",
            "Con el armazón de un tetraedro, seis triángulos se juntan en el centro; con el de un cubo, aparece un cuadradito en medio. Las películas siempre se encuentran de tres en tres a 120°, y las aristas, de cuatro en cuatro a unos 109,5° (leyes de Plateau).",
            'Para verlo de verdad: <a class="rec-video" href="https://www.youtube.com/watch?v=b9VPMeEHvo0" target="_blank" rel="noopener">Geometria amb bombolles de sabó</a>, un taller de Anton Aubanell (vídeo, en catalán).',
        ],
        "sf_per": "Por qué pasa", "sf_per_l": [
            "En los armazones, las películas se juntan siempre de tres en tres a 120° (las líneas de colores del dibujo), y esas líneas, de cuatro en cuatro a unos 109,5°. Son las leyes de Plateau. El dibujo usa caras planas; en la realidad algunas se curvan un poco, como los lados del cuadradito del cubo.",
            "La película de jabón tiene tensión superficial: tira hasta quedarse con la menor área posible, como una goma elástica. Por eso una pompa suelta es una esfera: de todas las formas que encierran el mismo aire, es la de menos superficie.",
            "Cuando dos pompas se juntan, comparten una pared y las tres películas se encuentran a 120°. Si son iguales, la pared es plana; si no, se curva hacia la grande, porque la pequeña tiene más presión dentro.",
            "Entre dos placas con clavos (los pueblos), la película dibuja el camino más corto que los une, y puede necesitar puntos nuevos (de Steiner) donde se juntan tres caminos a 120°. El camino gris solo une pueblos con pueblos y es más largo.",
            "Para cuatro pueblos en un cuadrado de lado 1, el camino más corto mide 1 + √3 ≈ 2,73, menos que las dos diagonales (2,83) y que tres lados (3).",
            "Entre dos aros se forma una catenoide, la superficie que se obtiene al hacer girar una catenaria. Si la separación pasa de unas 1,33 veces el radio, ya no hay catenoide posible y la pompa se rompe en dos discos.",
            "Joseph Plateau estudió estas reglas en el siglo XIX. El arquitecto Frei Otto usó maquetas con películas de jabón para diseñar cubiertas como la del estadio olímpico de Múnich.",
        ],
        "ct": "La catenaria", "ct_sub": "la curva de una cadena colgada",
        "ct_desc": "Una cadena colgada no forma una parábola, sino una catenaria. Cabeza abajo es el arco más estable posible, y Gaudí lo usó para diseñar sus edificios.",
        "ct_p": "Arrastra los extremos y cambia la longitud de la cadena. Compárala con una parábola o dale la vuelta.",
        "llarg": "Longitud", "par": "Comparar con una parábola", "inv": "Cabeza abajo (arco)",
        "ct_per": "La curva", "ct_per_l": [
            "Su ecuación es y = a·cosh(x/a), con cosh x = (eˣ + e⁻ˣ)/2. Galileo pensaba que era una parábola; se parecen mucho cuando cuelga poco, pero no son iguales (mira la separación con la cadena larga).",
            "La encontraron en 1691 Leibniz, Huygens y Johann Bernoulli, respondiendo a un reto de Jakob Bernoulli.",
            "Cabeza abajo, un arco con forma de catenaria solo trabaja a compresión: el peso va siguiendo la curva y no tiende a abrirse. Robert Hooke ya lo dijo en el siglo XVII.",
            "Gaudí colgaba cadenas y saquitos de perdigones para diseñar la cripta de la Colonia Güell y miraba la maqueta en un espejo, cabeza abajo.",
            "Un puente colgante es distinto: el cable aguanta un tablero que pesa lo mismo a cada metro de horizontal, y entonces sí forma una parábola.",
        ],
    },
    "ca": {
        "geo": "Geometria i formes",
        "ru": "El triangle de Reuleaux", "ru_sub": "rodes que no són rodones",
        "ru_desc": "Una figura que no és un cercle però sempre té la mateixa amplada: roda sota una taula sense que pugi ni baixi i fa forats gairebé quadrats.",
        "ru_p": "Tria una figura i mira-la rodar sota una taula o girar dins d'un quadrat.",
        "figura": "Figura", "tri": "Triangle", "pent": "Pentàgon", "hept": "Heptàgon", "cercle": "Cercle", "vista": "Vista", "rodar": "Rodar", "broca": "Trepant", "pausa": "Pausa",
        "ru_per": "Què té d'especial", "ru_per_l": [
            "Es dibuixa amb tres arcs: cadascun té el centre en un vèrtex del triangle equilàter i passa pels altres dos. La distància entre dues rectes paral·leles que el toquen és sempre la mateixa: el costat del triangle.",
            "Per això una taula recolzada sobre corrons així no puja ni baixa, encara que el centre de cada corró sí que ho fa (la línia taronja).",
            "Teorema de Barbier (1860): tota figura d'amplada constant w té perímetre π·w, com el cercle. De totes, el triangle de Reuleaux és la d'àrea més petita i el cercle la de més gran.",
            "Girant dins d'un quadrat, el toca sempre pels quatre costats: amb una broca així es fan forats gairebé quadrats (cobreixen al voltant del 98,8 % del quadrat, amb les cantonades una mica arrodonides).",
            "Porta el nom de l'enginyer Franz Reuleaux (segle XIX). Les monedes britàniques de 20 i 50 penics són heptàgons de Reuleaux: així les màquines les mesuren bé en qualsevol posició.",
        ],
        "rq": "Rodes quadrades", "rq_sub": "i un camí a mida",
        "rq_desc": "Una roda quadrada roda tan suau com una de rodona si el camí està fet d'arcs de catenària invertits. L'eix no puja ni baixa.",
        "rq_p": "Tria quants costats té la roda. Treu el camí per veure què passaria sobre un terra pla.",
        "costats": "Costats", "cami": "Amb el camí adequat",
        "rq_per": "Com funciona", "rq_per_l": [
            "Cada tram del camí és un tros de catenària de cap per avall, y = −cosh x (amb la roda de radi interior 1). Cada tram fa exactament el mateix que un costat de la roda.",
            "En rodar sense lliscar, el punt de la roda que toca el camí és sempre just a sota de l'eix, a l'alçada que cal perquè l'eix quedi pla (la línia discontínua).",
            "Funciona amb quadrats, pentàgons, hexàgons… i per a cadascun cal un camí diferent. Amb un triangle no: les cantonades xocarien amb el camí.",
            "Hi ha bicicletes i tricicles de rodes quadrades de debò, per exemple en alguns museus de matemàtiques.",
        ],
        "bq": "La braquistòcrona", "bq_sub": "el camí més ràpid no és el més curt",
        "bq_desc": "Cursa de boles d'A a B: per una recta, per un arc i per una cicloide. Guanya la cicloide. I a més, des de qualsevol alçada, triga el mateix a arribar al fons.",
        "bq_p": "Prem «Cursa» i mira qui arriba abans a B. També pots dibuixar la teva corba i competir.",
        "cursa": "Cursa", "tauto": "Tautòcrona", "corre": "Sortida", "dib": "Dibuixa la meva corba",
        "bq_per": "La història", "bq_per_l": [
            "El 1696 Johann Bernoulli va reptar els matemàtics d'Europa: per quina corba baixa més de pressa una bola d'A a B, només per la gravetat? El van resoldre ell mateix, el seu germà Jakob, Newton, Leibniz i L'Hôpital.",
            "La resposta és la cicloide, la corba que dibuixa un punt d'una roda que gira (aquí, de cap per avall). La recta és el camí més curt però no el més ràpid: la cicloide baixa molt de pressa al principi i guanya velocitat aviat.",
            "Una corba que puja per sobre d'A no hi arriba mai: sense fregament, una bola no pot pujar més amunt d'on ha sortit.",
            "Tautòcrona: en una cicloide, una bola triga el mateix a arribar al fons surti d'on surti, π·√(a/g). Christiaan Huygens ho va fer servir al segle XVII per fer rellotges de pèndol més exactes.",
            "L'animació va a càmera lenta ×2. Els temps són els reals per a una cicloide de radi a = 1 m.",
        ],
        "pl": "Els sòlids platònics", "pl_sub": "per què només n'hi ha cinc",
        "pl_desc": "Tetraedre, cub, octaedre, dodecaedre i icosaedre: els únics sòlids amb totes les cares iguals i regulars. Gira'ls, mira'n el dual i descobreix per què no n'hi ha un sisè.",
        "pl_p": "Tria un sòlid i arrossega'l per girar-lo. A sota, ajunta polígons al voltant d'un vèrtex.",
        "dual": "Mostra el dual", "poligon": "Polígon", "quants": "Quants al vèrtex", "vertex": "Quants en caben en un vèrtex?",
        "pl_per": "Per què només cinc", "pl_per_l": [
            "A cada vèrtex s'hi ajunten almenys tres cares, i la suma dels seus angles ha de ser més petita que 360°; si no, queden planes o no hi caben.",
            "Triangles (60°): 3, 4 o 5 per vèrtex (tetraedre, octaedre, icosaedre); 6 ja sumen 360°. Quadrats (90°): només 3 (cub). Pentàgons (108°): només 3 (dodecaedre). Hexàgons (120°): 3 ja sumen 360°.",
            "Euclides ho va demostrar a l'últim llibre dels Elements. Plató els va associar als elements (foc, terra, aire, aigua i el cosmos) i Kepler va intentar explicar les òrbites dels planetes encaixant-los l'un dins de l'altre.",
            "Sempre es compleix V − A + C = 2 (Euler, 1758).",
            "El dual s'obté posant un vèrtex al centre de cada cara: el cub i l'octaedre són duals, igual que el dodecaedre i l'icosaedre; el tetraedre és dual de si mateix.",
        ],
        "hc": "L'hipercub", "hc_sub": "un cub de quatre dimensions",
        "hc_desc": "Un punt que es mou dona un segment; un segment, un quadrat; un quadrat, un cub; un cub, un tesseracte. Mira'n l'ombra girar en la quarta dimensió.",
        "hc_p": "Tria la dimensió. Arrossega per girar i mira com gira el tesseracte en la quarta dimensió.",
        "dim": "Dimensió", "gir4": "Gira en la 4a dimensió",
        "hc_per": "Com es construeix", "hc_per_l": [
            "Per passar d'una dimensió a la següent es duplica la figura i s'uneixen els vèrtexs corresponents. Per això el nombre de vèrtexs es duplica: 1, 2, 4, 8, 16.",
            "Cada color és una direcció: el tesseracte té quatre direccions perpendiculars entre si, i les arestes de cada color són paral·leles.",
            "El que es veu és una ombra en perspectiva, com la foto d'un cub és una ombra en 2D. En girar en un pla que inclou la quarta dimensió, el cub de dins passa a ser el de fora.",
            "Les cares de dimensió k d'un hipercub de dimensió n són C(n, k)·2ⁿ⁻ᵏ. El nom «tesseracte» el va inventar Charles Howard Hinton el 1888, i Dalí va pintar un hipercub desplegat a Corpus Hypercubus (1954).",
        ],
        "lj": "Lissajous i espirògraf", "lj_sub": "dibuixar amb cercles",
        "lj_desc": "Dos moviments circulars alhora dibuixen corbes precioses. Es tanquen o no segons una fracció, i el màxim comú divisor diu quan.",
        "lj_p": "Mou els controls i mira com es dibuixa la corba. A l'espirògraf, cada dibuix nou va damunt de l'anterior.",
        "lis": "Lissajous", "esp": "Espirògraf", "fase": "Desfasament", "anell": "Dents de l'anell", "roda": "Dents de la roda", "llapis": 'Posició del llapis', "esborra": "Esborra",
        "lj_per": "Què hi ha al darrere", "lj_per_l": [
            "Lissajous: x = sin(a·t + δ), y = sin(b·t). Si a i b són enters, la corba es tanca; la forma només depèn de a : b simplificada. És el que es veu en un oscil·loscopi en ajuntar dos senyals.",
            "Les va estudiar Jules Lissajous el 1857, amb miralls enganxats a diapasons i un raig de llum.",
            "Espirògraf: una roda de r dents gira dins d'un anell de R dents. El dibuix té R / mcd(R, r) puntes i es tanca després de r / mcd(R, r) voltes de la roda.",
            "Per això, si R i r són primers entre si, en surten moltíssimes puntes i triga molt a tancar-se.",
            "La corba es diu hipotrocoide. La joguina la va crear l'enginyer Denys Fisher el 1965.",
        ],
        "pn": "El mosaic de Penrose", "pn_sub": "omple el pla sense repetir-se mai",
        "pn_desc": "Dos rombes, un de gruixut i un de prim, cobreixen tot el pla sense repetir mai el mateix dibuix. I la proporció entre ells és el nombre d'or.",
        "pn_p": "Puja les iteracions: cada triangle es divideix en d'altres de més petits i el mosaic es fa més fi.",
        "iter": "Iteracions", "trimostra": "Mostra els triangles",
        "pn_per": "Què té d'especial", "pn_per_l": [
            "Un mosaic normal es repeteix: si el desplaces, coincideix amb si mateix. Aquest no, mai, per molt que el desplacis; però qualsevol tros torna a aparèixer en altres llocs.",
            "Roger Penrose el va trobar el 1974. Aquí es construeix partint cada rombe en dos triangles (de Robinson) i dividint-los una vegada i una altra.",
            "La proporció de rombes gruixuts i prims s'acosta a φ ≈ 1,618, el nombre d'or, que també apareix als angles (36° i 72°).",
            "El 1982 Dan Shechtman va trobar cristalls amb aquesta simetria d'ordre cinc, els quasicristalls, i va guanyar el Nobel de Química el 2011.",
            "El 2023, David Smith, un aficionat, va trobar «el barret»: una sola peça que omple el pla sense repetir-se mai. Ho va demostrar amb Myers, Kaplan i Goodman-Strauss.",
        ],
        "sf": "Bombolles de sabó", "sf_sub": "superfícies mínimes i el camí més curt",
        "sf_desc": "Una bombolla de sabó sempre busca l'àrea més petita possible. Així uneix ciutats amb el camí més curt (amb angles de 120°) i entre dos anells forma una catenoide.",
        "sf_p": "Gira armadures de filferro amb la seva pel·lícula de sabó. Després, acosta dues bombolles fins que s'ajuntin i mira la paret que comparteixen. Després, uneix pobles amb una pel·lícula de sabó i estira una bombolla entre dos anells fins que es trenqui.",
        "marcs": "Armadures", "mtetra": "Tetraedre", "mcub": "Cub", "mprisma": "Prisma", "pompes": "Bombolles", "mida2": "Mida de la segona", "separa": "Separa-les", "steiner": "El camí més curt", "aros": "Entre dos anells", "pobles": "Pobles",
        "sf_cl": "Per fer-ho a classe", "sf_cl_l": [
            "Aigua, un bon raig de rentaplats i una mica de glicerina. Amb filferro o canyetes es fan armadures: en treure-les de l'aigua sabonosa, la pel·lícula tria sola la superfície d'àrea mínima.",
            "Dues plaques de metacrilat separades per uns bastonets clavats (els pobles): en submergir-les, la pel·lícula dibuixa l'arbre de Steiner amb els seus angles de 120°.",
            "Amb l'armadura d'un tetraedre, sis triangles s'ajunten al centre; amb la d'un cub, apareix un quadradet al mig. Les pel·lícules sempre es troben de tres en tres a 120°, i les arestes, de quatre en quatre a uns 109,5° (lleis de Plateau).",
            'Per veure-ho de debò: <a class="rec-video" href="https://www.youtube.com/watch?v=b9VPMeEHvo0" target="_blank" rel="noopener">Geometria amb bombolles de sabó</a>, un taller de l\'Anton Aubanell (vídeo, en català).',
        ],
        "sf_per": "Per què passa", "sf_per_l": [
            "A les armadures, les pel·lícules s'ajunten sempre de tres en tres a 120° (les línies de colors del dibuix), i aquestes línies, de quatre en quatre a uns 109,5°. Són les lleis de Plateau. El dibuix fa servir cares planes; a la realitat algunes es corben una mica, com els costats del quadradet del cub.",
            "La pel·lícula de sabó té tensió superficial: estira fins a quedar-se amb l'àrea més petita possible, com una goma elàstica. Per això una bombolla solta és una esfera: de totes les formes que tanquen el mateix aire, és la de menys superfície.",
            "Quan dues bombolles s'ajunten, comparteixen una paret i les tres pel·lícules es troben a 120°. Si són iguals, la paret és plana; si no, es corba cap a la gran, perquè la petita té més pressió a dins.",
            "Entre dues plaques amb claus (els pobles), la pel·lícula dibuixa el camí més curt que els uneix, i pot necessitar punts nous (de Steiner) on s'ajunten tres camins a 120°. El camí gris només uneix pobles amb pobles i és més llarg.",
            "Per a quatre pobles en un quadrat de costat 1, el camí més curt fa 1 + √3 ≈ 2,73, menys que les dues diagonals (2,83) i que tres costats (3).",
            "Entre dos anells es forma una catenoide, la superfície que s'obté fent girar una catenària. Si la separació passa d'unes 1,33 vegades el radi, ja no hi ha catenoide possible i la bombolla es trenca en dos discos.",
            "Joseph Plateau va estudiar aquestes regles al segle XIX. L'arquitecte Frei Otto va fer servir maquetes amb pel·lícules de sabó per dissenyar cobertes com la de l'estadi olímpic de Munic.",
        ],
        "ct": "La catenària", "ct_sub": "la corba d'una cadena penjada",
        "ct_desc": "Una cadena penjada no forma una paràbola, sinó una catenària. De cap per avall és l'arc més estable possible, i Gaudí la va fer servir per dissenyar els seus edificis.",
        "ct_p": "Arrossega els extrems i canvia la longitud de la cadena. Compara-la amb una paràbola o gira-la.",
        "llarg": "Longitud", "par": "Compara amb una paràbola", "inv": "De cap per avall (arc)",
        "ct_per": "La corba", "ct_per_l": [
            "La seva equació és y = a·cosh(x/a), amb cosh x = (eˣ + e⁻ˣ)/2. Galileu pensava que era una paràbola; s'assemblen molt quan penja poc, però no són iguals (mira la separació amb la cadena llarga).",
            "La van trobar el 1691 Leibniz, Huygens i Johann Bernoulli, responent a un repte de Jakob Bernoulli.",
            "De cap per avall, un arc amb forma de catenària només treballa a compressió: el pes segueix la corba i no tendeix a obrir-se. Robert Hooke ja ho va dir al segle XVII.",
            "Gaudí penjava cadenes i saquets de perdigons per dissenyar la cripta de la Colònia Güell i mirava la maqueta en un mirall, de cap per avall.",
            "Un pont penjant és diferent: el cable aguanta un tauler que pesa el mateix a cada metre d'horitzontal, i aleshores sí que forma una paràbola.",
        ],
    },
    "en": {
        "geo": "Geometry and shapes",
        "ru": "The Reuleaux triangle", "ru_sub": "wheels that are not round",
        "ru_desc": "A shape that is not a circle yet always has the same width: it rolls under a plank without lifting it and drills almost square holes.",
        "ru_p": "Choose a shape and watch it roll under a plank or turn inside a square.",
        "figura": "Shape", "tri": "Triangle", "pent": "Pentagon", "hept": "Heptagon", "cercle": "Circle", "vista": "View", "rodar": "Roll", "broca": "Drill", "pausa": "Pause",
        "ru_per": "What is special about it", "ru_per_l": [
            "It is drawn with three arcs: each is centred on a vertex of an equilateral triangle and passes through the other two. The distance between two parallel lines touching it is always the same: the side of the triangle.",
            "That is why a plank resting on such rollers neither rises nor falls, although the centre of each roller does (the orange line).",
            "Barbier's theorem (1860): every shape of constant width w has perimeter π·w, like the circle. Of them all, the Reuleaux triangle has the least area and the circle the most.",
            "Turning inside a square, it always touches all four sides: a drill bit like this cuts almost square holes (about 98.8% of the square, with slightly rounded corners).",
            "It is named after the engineer Franz Reuleaux (19th century). The British 20p and 50p coins are Reuleaux heptagons, so machines measure them correctly in any position.",
        ],
        "rq": "Square wheels", "rq_sub": "and a road made to measure",
        "rq_desc": "A square wheel rolls as smoothly as a round one if the road is made of upside-down catenary arcs. The axle neither rises nor falls.",
        "rq_p": "Choose how many sides the wheel has. Remove the road to see what would happen on flat ground.",
        "costats": "Sides", "cami": "With the right road",
        "rq_per": "How it works", "rq_per_l": [
            "Each piece of road is an upside-down catenary, y = −cosh x (for a wheel with inner radius 1). Each piece is exactly as long as one side of the wheel.",
            "Rolling without slipping, the point of the wheel touching the road is always right below the axle, at just the height that keeps the axle level (the dashed line).",
            "It works with squares, pentagons, hexagons… each needing its own road. Not with a triangle: its corners would hit the road.",
            "There are real square-wheeled bicycles and tricycles, for example in some maths museums.",
        ],
        "bq": "The brachistochrone", "bq_sub": "the fastest path is not the shortest",
        "bq_desc": "A ball race from A to B: along a straight line, an arc and a cycloid. The cycloid wins. And from any height, it takes the same time to reach the bottom.",
        "bq_p": "Press «Race» and see who reaches B first. You can also draw your own curve and compete.",
        "cursa": "Race", "tauto": "Tautochrone", "corre": "Go", "dib": "Draw my curve",
        "bq_per": "The story", "bq_per_l": [
            "In 1696 Johann Bernoulli challenged Europe's mathematicians: along which curve does a ball roll fastest from A to B under gravity alone? He solved it, and so did his brother Jakob, Newton, Leibniz and L'Hôpital.",
            "The answer is the cycloid, the curve traced by a point on a rolling wheel (here upside down). The straight line is the shortest path but not the fastest: the cycloid drops steeply at first and gains speed early.",
            "A curve that rises above A never arrives: without friction, a ball cannot climb higher than where it started.",
            "Tautochrone: on a cycloid a ball takes the same time to reach the bottom wherever it starts, π·√(a/g). Christiaan Huygens used this in the 17th century to build more accurate pendulum clocks.",
            "The animation runs in slow motion ×2. The times are the real ones for a cycloid of radius a = 1 m.",
        ],
        "pl": "The Platonic solids", "pl_sub": "why there are only five",
        "pl_desc": "Tetrahedron, cube, octahedron, dodecahedron and icosahedron: the only solids whose faces are all the same regular polygon. Turn them, see their duals and find out why there is no sixth.",
        "pl_p": "Choose a solid and drag to turn it. Below, fit polygons around a vertex.",
        "dual": "Show the dual", "poligon": "Polygon", "quants": "How many at the vertex", "vertex": "How many fit at a vertex?",
        "pl_per": "Why only five", "pl_per_l": [
            "At least three faces meet at each vertex, and their angles must add up to less than 360°; otherwise they lie flat or do not fit.",
            "Triangles (60°): 3, 4 or 5 per vertex (tetrahedron, octahedron, icosahedron); 6 already make 360°. Squares (90°): only 3 (cube). Pentagons (108°): only 3 (dodecahedron). Hexagons (120°): 3 already make 360°.",
            "Euclid proved it in the last book of the Elements. Plato linked them to the elements (fire, earth, air, water and the cosmos), and Kepler tried to explain the planets' orbits by nesting them inside each other.",
            "V − E + F = 2 always holds (Euler, 1758).",
            "The dual has a vertex at the centre of each face: the cube and the octahedron are duals, as are the dodecahedron and the icosahedron; the tetrahedron is its own dual.",
        ],
        "hc": "The hypercube", "hc_sub": "a cube in four dimensions",
        "hc_desc": "A moving point makes a segment; a segment, a square; a square, a cube; a cube, a tesseract. Watch its shadow turn in the fourth dimension.",
        "hc_p": "Choose the dimension. Drag to turn it and watch the tesseract rotate in the fourth dimension.",
        "dim": "Dimension", "gir4": "Rotate in the 4th dimension",
        "hc_per": "How it is built", "hc_per_l": [
            "To go up one dimension, copy the shape and join the matching vertices. That is why the number of vertices doubles: 1, 2, 4, 8, 16.",
            "Each colour is a direction: the tesseract has four mutually perpendicular directions, and edges of the same colour are parallel.",
            "What you see is a perspective shadow, just as a photo of a cube is a 2D shadow. Rotating in a plane that includes the fourth dimension, the inner cube becomes the outer one.",
            "An n-dimensional hypercube has C(n, k)·2ⁿ⁻ᵏ faces of dimension k. Charles Howard Hinton coined the word «tesseract» in 1888, and Dalí painted an unfolded hypercube in Corpus Hypercubus (1954).",
        ],
        "lj": "Lissajous and Spirograph", "lj_sub": "drawing with circles",
        "lj_desc": "Two circular motions at once draw beautiful curves. Whether they close depends on a fraction, and the greatest common divisor says when.",
        "lj_p": "Move the controls and watch the curve being drawn. In the spirograph, each new drawing goes on top of the last one.",
        "lis": "Lissajous", "esp": "Spirograph", "fase": "Phase shift", "anell": "Teeth on the ring", "roda": "Teeth on the wheel", "llapis": "Pen position", "esborra": "Clear",
        "lj_per": "What is behind it", "lj_per_l": [
            "Lissajous: x = sin(a·t + δ), y = sin(b·t). If a and b are whole numbers the curve closes; its shape depends only on a : b in lowest terms. It is what an oscilloscope shows when it combines two signals.",
            "Jules Lissajous studied them in 1857, with mirrors attached to tuning forks and a beam of light.",
            "Spirograph: a wheel with r teeth turns inside a ring with R teeth. The drawing has R / gcd(R, r) points and closes after r / gcd(R, r) turns of the wheel.",
            "So if R and r are coprime, you get a great many points and it takes a long time to close.",
            "The curve is called a hypotrochoid. The engineer Denys Fisher created the toy in 1965.",
        ],
        "pn": "Penrose tiling", "pn_sub": "fills the plane and never repeats",
        "pn_desc": "Two rhombs, a thick one and a thin one, cover the whole plane without ever repeating the same pattern. And the ratio between them is the golden ratio.",
        "pn_p": "Raise the iterations: each triangle splits into smaller ones and the tiling gets finer.",
        "iter": "Iterations", "trimostra": "Show the triangles",
        "pn_per": "What is special about it", "pn_per_l": [
            "An ordinary tiling repeats: shift it and it matches itself. This one never does, however far you shift it; yet any patch appears again elsewhere.",
            "Roger Penrose found it in 1974. Here it is built by splitting each rhomb into two (Robinson) triangles and subdividing them again and again.",
            "The ratio of thick to thin rhombs approaches φ ≈ 1.618, the golden ratio, which also appears in the angles (36° and 72°).",
            "In 1982 Dan Shechtman found crystals with this five-fold symmetry, quasicrystals, and won the 2011 Nobel Prize in Chemistry.",
            "In 2023 David Smith, an amateur, found «the hat»: a single tile that fills the plane without ever repeating. He proved it with Myers, Kaplan and Goodman-Strauss.",
        ],
        "sf": "Soap films", "sf_sub": "minimal surfaces and the shortest path",
        "sf_desc": "A soap film always seeks the least possible area. That is how it joins towns with the shortest network (with 120° angles) and forms a catenoid between two rings.",
        "sf_p": "Turn wire frames with their soap film. Then push two bubbles together until they join and look at the wall they share. Then join towns with a soap film and stretch a film between two rings until it breaks.",
        "marcs": "Frames", "mtetra": "Tetrahedron", "mcub": "Cube", "mprisma": "Prism", "pompes": "Bubbles", "mida2": "Size of the second", "separa": "Pull apart", "steiner": "The shortest path", "aros": "Between two rings", "pobles": "Towns",
        "sf_cl": "Try it in class", "sf_cl_l": [
            "Water, a good squirt of washing-up liquid and a little glycerine. Make frames from wire or straws: when you lift them out of the soapy water, the film picks the surface of least area by itself.",
            "Two acrylic plates held apart by a few pegs (the towns): dip them and the film draws the Steiner tree with its 120° angles.",
            "With a tetrahedron frame, six triangles meet in the centre; with a cube frame, a small square appears in the middle. Films always meet in threes at 120°, and the edges meet in fours at about 109.5° (Plateau's laws).",
            'To see it for real: <a class="rec-video" href="https://www.youtube.com/watch?v=b9VPMeEHvo0" target="_blank" rel="noopener">Geometria amb bombolles de sabó</a>, a workshop by Anton Aubanell (video, in Catalan).',
        ],
        "sf_per": "Why it happens", "sf_per_l": [
            "On the frames, the films always meet three at a time at 120° (the coloured lines in the drawing), and those lines meet four at a time at about 109.5°. These are Plateau's laws. The drawing uses flat faces; in reality some curve a little, like the sides of the cube's small square.",
            "A soap film has surface tension: it pulls until it has the least possible area, like a rubber band. That is why a free bubble is a sphere: of all the shapes holding the same air, it has the least surface.",
            "When two bubbles join, they share a wall and the three films meet at 120°. If they are equal, the wall is flat; if not, it bulges into the bigger one, because the smaller one has more pressure inside.",
            "Between two plates with pins (the towns), the film draws the shortest network joining them, and it may need new points (Steiner points) where three paths meet at 120°. The grey network joins only towns to towns and is longer.",
            "For four towns on a square of side 1, the shortest network is 1 + √3 ≈ 2.73, less than the two diagonals (2.83) and three sides (3).",
            "Between two rings a catenoid forms, the surface you get by spinning a catenary. Once the gap exceeds about 1.33 times the radius no catenoid is possible, and the film breaks into two discs.",
            "Joseph Plateau studied these rules in the 19th century. The architect Frei Otto used soap-film models to design roofs such as the Munich Olympic Stadium's.",
        ],
        "ct": "The catenary", "ct_sub": "the curve of a hanging chain",
        "ct_desc": "A hanging chain does not form a parabola but a catenary. Turned upside down it is the most stable arch, and Gaudí used it to design his buildings.",
        "ct_p": "Drag the ends and change the length of the chain. Compare it with a parabola or turn it upside down.",
        "llarg": "Length", "par": "Compare with a parabola", "inv": "Upside down (arch)",
        "ct_per": "The curve", "ct_per_l": [
            "Its equation is y = a·cosh(x/a), with cosh x = (eˣ + e⁻ˣ)/2. Galileo thought it was a parabola; they look alike when it hangs only a little, but they are not the same (look at the gap with a long chain).",
            "Leibniz, Huygens and Johann Bernoulli found it in 1691, answering a challenge from Jakob Bernoulli.",
            "Upside down, a catenary arch works only in compression: the weight follows the curve and the arch does not tend to spread. Robert Hooke said so in the 17th century.",
            "Gaudí hung chains and little bags of shot to design the crypt of the Colònia Güell, and looked at the model upside down in a mirror.",
            "A suspension bridge is different: its cable carries a deck that weighs the same per metre of horizontal, and then it does form a parabola.",
        ],
    },
}


def _pagv(lang, slug, k, cos, js):
    v = V6[lang]
    return pagina(lang, f"/docencia/juegos/{slug}/", v[k], v[k + "_desc"], migues(lang), cos,
                  extra_head=f'<script defer src="/assets/js/{js}.js?v={V}"></script>\n')


def reuleaux(lang):
    v = V6[lang]
    cos = capcalera(lang, v["ru"], v["ru_p"]) + f"""
    <div id="reuleaux" class="jc-app ru">
      <div class="dn-eines">
        {seg("data-n", [(3, v["tri"]), (5, v["pent"]), (7, v["hept"]), (0, v["cercle"])], v["figura"])}
        {seg("data-vista", [("rodar", v["rodar"]), ("broca", v["broca"])], v["vista"])}
        <span class="dn-espai"></span>
        <button type="button" class="btn btn-secondary" id="ru-pausa">{v["pausa"]}</button>
      </div>
      <canvas class="jc-cv" id="ru-cv"></canvas>
      <dl class="gl-dades" id="ru-dades"></dl>
    </div>
""" + plec(v["ru_per"], v["ru_per_l"])
    return _pagv(lang, "reuleaux", "ru", cos, "reuleaux")


def rodes(lang):
    v = V6[lang]
    cos = capcalera(lang, v["rq"], v["rq_p"]) + f"""
    <div id="rodes" class="jc-app rq">
      <div class="dn-eines">
        <span class="dn-camp">{v["costats"]}</span>
        {seg("data-n", [(4, 4), (5, 5), (6, 6)], v["costats"])}
        <label class="dn-camp"><input type="checkbox" id="rq-cami" checked> {v["cami"]}</label>
        <span class="dn-espai"></span>
        <button type="button" class="btn btn-secondary" id="rq-pausa">{V6[lang]["pausa"]}</button>
      </div>
      <canvas class="jc-cv" id="rq-cv"></canvas>
      <p class="kb-msg ko" id="rq-msg" role="status"></p>
      <dl class="gl-dades" id="rq-dades"></dl>
    </div>
""" + plec(v["rq_per"], v["rq_per_l"])
    return _pagv(lang, "ruedas-cuadradas", "rq", cos, "rodes")


def braquistocrona(lang):
    v = V6[lang]
    cos = capcalera(lang, v["bq"], v["bq_p"]) + f"""
    <div id="braquistocrona" class="jc-app bq">
      <div class="dn-eines">
        {seg("data-mode", [("cursa", v["cursa"]), ("tauto", v["tauto"])], v["bq"])}
        <span class="dn-espai"></span>
        <button type="button" class="btn btn-secondary" id="bq-dibuixa">{v["dib"]}</button>
        <button type="button" class="btn dn-primari" id="bq-corre">{v["corre"]}</button>
      </div>
      <canvas class="jc-cv jc-mou" id="bq-cv"></canvas>
      <p class="qc-estat" id="bq-lenta"></p>
      <p class="kb-msg" id="bq-msg" role="status"></p>
      <div class="pr-hist-w"><table class="pr-taula" id="bq-temps"></table></div>
    </div>
""" + plec(v["bq_per"], v["bq_per_l"])
    return _pagv(lang, "braquistocrona", "bq", cos, "braquistocrona")


def platonics(lang):
    v = V6[lang]
    noms = {"es": ["Tetraedro", "Cubo", "Octaedro", "Dodecaedro", "Icosaedro"], "ca": ["Tetraedre", "Cub", "Octaedre", "Dodecaedre", "Icosaedre"], "en": ["Tetrahedron", "Cube", "Octahedron", "Dodecahedron", "Icosahedron"]}[lang]
    cos = capcalera(lang, v["pl"], v["pl_p"]) + f"""
    <div id="platonics" class="jc-app pl">
      <div class="dn-eines">
        {seg("data-s", list(zip(("tetra", "cub", "octa", "dodeca", "icosa"), noms)), v["pl"])}
        <span class="dn-espai"></span>
        <button type="button" class="btn btn-secondary" id="pl-dual">{v["dual"]}</button>
      </div>
      <canvas class="jc-cv jc-mou" id="pl-cv"></canvas>
      <dl class="gl-dades" id="pl-dades"></dl>
      <h2 class="jc-h2">{v["vertex"]}</h2>
      <div class="dn-eines">
        <span class="dn-camp">{v["poligon"]}</span>
        {seg("data-vn", [(3, "△"), (4, "□"), (5, "⬠"), (6, "⬡")], v["poligon"])}
        <label class="dn-camp">{v["quants"]} <input type="range" id="pl-vk" min="1" max="6" value="3"> <b id="pl-vk-val">3</b></label>
      </div>
      <canvas class="jc-cv" id="pl-vx"></canvas>
      <p class="kb-msg" id="pl-vmsg" role="status"></p>
    </div>
""" + plec(v["pl_per"], v["pl_per_l"])
    return _pagv(lang, "solidos-platonicos", "pl", cos, "platonics")


def hipercub(lang):
    v = V6[lang]
    cos = capcalera(lang, v["hc"], v["hc_p"]) + f"""
    <div id="hipercub" class="jc-app hc">
      <div class="dn-eines">
        <span class="dn-camp">{v["dim"]}</span>
        {seg("data-d", [(1, 1), (2, 2), (3, 3), (4, 4)], v["dim"])}
        <label class="dn-camp"><input type="checkbox" id="hc-4d" checked> {v["gir4"]}</label>
      </div>
      <canvas class="jc-cv jc-mou" id="hc-cv"></canvas>
      <div class="pr-hist-w"><table class="pr-taula hc-taula" id="hc-taula"></table></div>
    </div>
""" + plec(v["hc_per"], v["hc_per_l"])
    return _pagv(lang, "hipercubo", "hc", cos, "hipercub")


def lissajous(lang):
    v = V6[lang]
    rg = lambda i, lab, mn, mx, val, st=1: f'<label class="dn-camp">{lab} <input type="range" id="{i}" min="{mn}" max="{mx}" step="{st}" value="{val}"> <b id="{i}-val"></b></label>'
    cos = capcalera(lang, v["lj"], v["lj_p"]) + f"""
    <div id="lissajous" class="jc-app lj" data-tab="lis">
      <div class="dn-eines">
        {seg("data-tab", [("lis", v["lis"]), ("esp", v["esp"])], v["lj"])}
        <span class="dn-espai"></span>
        <button type="button" class="btn btn-secondary" id="lj-esborra">{v["esborra"]}</button>
      </div>
      <div class="dn-eines lj-lis">{rg("lj-a", "a", 1, 9, 3)}{rg("lj-b", "b", 1, 9, 2)}{rg("lj-f", v["fase"], 0, 180, 90, 5)}</div>
      <div class="dn-eines lj-esp">{rg("es-R", v["anell"], 40, 144, 96, 4)}{rg("es-r", v["roda"], 12, 90, 35)}{rg("es-d", v["llapis"], 10, 100, 70, 5)}</div>
      <canvas class="jc-cv" id="lj-cv"></canvas>
      <dl class="gl-dades" id="lj-dades"></dl>
    </div>
""" + plec(v["lj_per"], v["lj_per_l"])
    return _pagv(lang, "lissajous", "lj", cos, "lissajous")


def penrose(lang):
    v = V6[lang]
    cos = capcalera(lang, v["pn"], v["pn_p"]) + f"""
    <div id="penrose" class="jc-app pn">
      <div class="dn-eines">
        <label class="dn-camp">{v["iter"]} <input type="range" id="pn-n" min="0" max="8" value="5"> <b id="pn-n-val">5</b></label>
        <label class="dn-camp"><input type="checkbox" id="pn-tri"> {v["trimostra"]}</label>
      </div>
      <canvas class="jc-cv" id="pn-cv"></canvas>
      <dl class="gl-dades" id="pn-dades"></dl>
    </div>
""" + plec(v["pn_per"], v["pn_per_l"])
    return _pagv(lang, "penrose", "pn", cos, "penrose")


def superficies(lang):
    v = V6[lang]
    cos = capcalera(lang, v["sf"], v["sf_p"]) + f"""
    <div id="superficies" class="jc-app sf" data-tab="marcs">
      <div class="dn-eines">
        {seg("data-tab", [("marcs", v["marcs"]), ("pompes", v["pompes"]), ("steiner", v["steiner"]), ("aros", v["aros"])], v["sf"])}
        <span class="sf-mc">{seg("data-m", [("tetra", v["mtetra"]), ("cub", v["mcub"]), ("prisma", v["mprisma"])], v["marcs"])}</span>
        <span class="sf-st dn-camp">{v["pobles"]}</span>
        <span class="sf-st">{seg("data-n", [(3, 3), (4, 4)], v["pobles"])}</span>
        <label class="dn-camp sf-pm">{v["mida2"]} <input type="range" id="sf-r" min="40" max="100" value="70"></label>
        <button type="button" class="btn btn-secondary sf-pm" id="sf-separa">{v["separa"]}</button>
        <label class="dn-camp sf-ar">{v["aros"]} <input type="range" id="sf-h" min="10" max="140" value="80"> <b id="sf-h-val"></b></label>
      </div>
      <canvas class="jc-cv jc-mou" id="sf-cv"></canvas>
      <p class="kb-msg" id="sf-msg" role="status"></p>
      <dl class="gl-dades" id="sf-dades"></dl>
    </div>
""" + plec(v["sf_per"], v["sf_per_l"]) + plec(v["sf_cl"], v["sf_cl_l"])
    return _pagv(lang, "superficies-minimas", "sf", cos, "steiner")


def catenaria(lang):
    v = V6[lang]
    cos = capcalera(lang, v["ct"], v["ct_p"]) + f"""
    <div id="catenaria" class="jc-app ct">
      <div class="dn-eines">
        <label class="dn-camp">{v["llarg"]} <input type="range" id="ct-l" min="105" max="200" value="150"> <b id="ct-l-val"></b></label>
        <label class="dn-camp"><input type="checkbox" id="ct-par"> {v["par"]}</label>
        <label class="dn-camp"><input type="checkbox" id="ct-inv"> {v["inv"]}</label>
      </div>
      <canvas class="jc-cv jc-mou" id="ct-cv"></canvas>
      <dl class="gl-dades" id="ct-dades"></dl>
    </div>
""" + plec(v["ct_per"], v["ct_per_l"])
    return _pagv(lang, "catenaria", "ct", cos, "catenaria")


NOUS6 = (("reuleaux", reuleaux), ("ruedas-cuadradas", rodes), ("braquistocrona", braquistocrona), ("solidos-platonicos", platonics),
         ("hipercubo", hipercub), ("lissajous", lissajous), ("penrose", penrose), ("superficies-minimas", superficies), ("catenaria", catenaria))



# ─── Tanda 2 (l'Àlex, 16/12/2026: «sigue con tanda 2»): teoremes que es veuen.
V7 = {
    "es": {
        "teo": "Grandes teoremas",
        "pt": "El teorema de Pitágoras", "pt_sub": "cuatro demostraciones que se mueven",
        "pt_desc": "a² + b² = c², visto de cuatro formas: un puzle de triángulos, la demostración de Euclides, la silla de Bhaskara y el trapecio de un presidente.",
        "pt_p": "Elige una demostración y pulsa «Animar». Con «Forma» cambias el triángulo.",
        "puzzle": "Puzle", "euclides": "Euclides", "bhaskara": "Bhaskara", "garfield": "Garfield", "forma": "Forma", "pas": "Paso", "anima": "Animar",
        "pt_per": "Un poco de historia", "pt_per_l": [
            "Los babilonios ya conocían ternas como 3, 4, 5 hace casi 4000 años, mucho antes que Pitágoras (siglo VI a. C.). La primera demostración escrita que se conserva es la de los Elementos de Euclides (libro I, proposición 47).",
            "El puzle de los cuatro triángulos aparece en textos chinos antiguos. Bhaskara II (India, siglo XII) dibujó la suya y, según se cuenta, solo escribió debajo: «¡Mira!».",
            "James A. Garfield publicó la del trapecio en 1876, cinco años antes de ser presidente de Estados Unidos.",
            "En 1927 Elisha Loomis reunió 367 demostraciones distintas en un libro. Hoy se conocen muchas más.",
            "Funciona al revés: si a² + b² = c², el triángulo es rectángulo. Así marcaban ángulos rectos con una cuerda de 12 nudos (3 + 4 + 5).",
        ],
        "pm": "Hay infinitos números primos", "pm_sub": "Euclides, la criba y la espiral de Ulam",
        "pm_desc": "Multiplica los primos que conoces, suma 1 y siempre aparece uno nuevo. Además, la criba de Eratóstenes animada y la misteriosa espiral de Ulam.",
        "pm_p": "Elige una vista. En «Euclides», añade primos a la lista y mira qué sale.",
        "eu": "Euclides", "criba": "Criba", "ulam": "Espiral de Ulam", "llista": "Primos que tienes", "prod": "Producto + 1", "torna": "Empezar con el 2",
        "fins": "Hasta", "mida": "Tamaño", "euler41": "Empezar en 41 (n² + n + 41)",
        "pm_per": "Por qué funciona", "pm_per_l": [
            "Euclides (Elementos, libro IX, proposición 20): si los primos fueran solo p₁, p₂, …, pₖ, el número N = p₁·p₂·…·pₖ + 1 no se podría dividir por ninguno, porque siempre sobra 1. Así que N es primo o tiene un factor primo que no estaba en la lista.",
            "Ojo: N no siempre es primo. 2·3·5·7·11·13 + 1 = 30031 = 59 · 509. Pero 59 y 509 son primos nuevos, que es lo que importa.",
            "La criba de Eratóstenes (siglo III a. C.): se tachan los múltiplos de cada primo. Basta con llegar a √n, porque un número compuesto siempre tiene un factor menor o igual que su raíz.",
            "Stanislaw Ulam (1963), aburrido en una reunión, escribió los números en espiral y marcó los primos: salen muchas diagonales. Nadie sabe explicarlo del todo.",
            "Euler encontró que n² + n + 41 da primos para n = 0, 1, …, 39. Empezando la espiral en 41, esos primos caen en una sola diagonal.",
        ],
        "fe": "La fórmula de Euler", "fe_sub": "V − A + C = 2",
        "fe_desc": "En cualquier poliedro sin agujeros, vértices menos aristas más caras da 2. Córtale puntas y el número no cambia. En un toro, da 0.",
        "fe_p": "Elige un poliedro y toca un vértice para cortar esa punta. Arrastra para girarlo.",
        "cub": "Cubo", "tetra": "Tetraedro", "octa": "Octaedro", "prisma": "Prisma", "tor": "Toro", "talla": "Cortar una punta al azar", "reinicia": "Empezar de nuevo",
        "fe_per": "Qué hay detrás", "fe_per_l": [
            "Leonhard Euler la publicó en 1758. Vale para todos los poliedros convexos y, en general, para los que no tienen agujeros.",
            "Al cortar una punta donde se juntan k aristas, aparecen k − 1 vértices nuevos, k aristas nuevas y 1 cara nueva: (k − 1) − k + 1 = 0. El total no cambia.",
            "Si el poliedro tiene un agujero, como un donut, V − A + C = 0. Con g agujeros, 2 − 2g. Es la característica de Euler, el primer invariante topológico: no cambia al estirar o deformar.",
            "Con esta fórmula se demuestra que solo hay cinco sólidos platónicos y que un balón de fútbol clásico tiene exactamente 12 pentágonos.",
        ],
        "pk": "El teorema de Pick", "pk_sub": "área contando puntos",
        "pk_desc": "El área de un polígono dibujado sobre una trama de puntos se calcula contando: I + B/2 − 1. Dibuja la forma que quieras y compruébalo.",
        "pk_p": "Arrastra los vértices sobre la trama y compara las dos cuentas.",
        "altra": "Otra forma",
        "pk_per": "La fórmula", "pk_per_l": [
            "Georg Pick la publicó en 1899: si un polígono tiene los vértices en puntos de una trama, su área es A = I + B/2 − 1, con I los puntos de dentro y B los del borde.",
            "El área se comprueba con la fórmula del cordón de zapato: se multiplican las coordenadas en cruz y se divide entre 2.",
            "Solo vale para polígonos simples (sin lados que se crucen) y sin agujeros. Con un agujero, hay que sumar 1.",
            "En el espacio no hay nada parecido: hay tetraedros con vértices en una trama 3D, sin puntos dentro ni en las aristas, y con el volumen tan grande como se quiera (tetraedros de Reeve).",
        ],
        "nm": "Napoleón y Morley", "nm_sub": "triángulos equiláteros que salen de cualquiera",
        "nm_desc": "Sobre cualquier triángulo aparecen triángulos equiláteros escondidos: uniendo los centros de tres equiláteros, o cortando sus ángulos en tres.",
        "nm_p": "Arrastra los vértices A, B y C. El triángulo azul siempre es equilátero.",
        "nap": "Napoleón", "mor": "Morley", "dins": "Equiláteros hacia dentro",
        "nm_per": "Los dos teoremas", "nm_per_l": [
            "Napoleón: se dibuja un triángulo equilátero sobre cada lado. Sus tres centros forman otro triángulo equilátero. Si se dibujan hacia dentro, también.",
            "Se atribuye a Napoleón Bonaparte, que era aficionado a la geometría, pero no hay pruebas de que lo descubriera él.",
            "Morley (1899): se parte cada ángulo en tres partes iguales. Los trisectores vecinos se cortan en tres puntos que siempre forman un triángulo equilátero. Se conoce como «el milagro de Morley».",
            "Es sorprendente que nadie lo viera antes: los griegos ya sabían trazar bisectrices, pero dividir un ángulo en tres con regla y compás es imposible en general.",
        ],
        "re": "La recta de Euler", "re_sub": "y la circunferencia de los nueve puntos",
        "re_desc": "El circuncentro, el baricentro y el ortocentro de cualquier triángulo están siempre en una recta. Y nueve puntos notables están siempre en una circunferencia.",
        "re_p": "Arrastra los vértices y mira cómo O, G y H no se salen nunca de la recta roja.",
        "alt": "Alturas", "med": "Medianas", "mtz": "Mediatrices", "cerc": "Circunscrita", "nou": "Nueve puntos",
        "re_per": "Qué se ve", "re_per_l": [
            "O es el circuncentro (corte de las mediatrices), G el baricentro (de las medianas) y H el ortocentro (de las alturas). Euler demostró en 1765 que están alineados y que HG es siempre el doble de GO.",
            "La circunferencia de los nueve puntos pasa por los puntos medios de los lados, por los pies de las alturas y por los puntos medios entre cada vértice y H.",
            "Su centro N está justo en medio de O y H, y su radio es la mitad del de la circunscrita.",
            "Feuerbach (1822) demostró que además toca a la circunferencia inscrita y a las tres exinscritas.",
        ],
        "ga": "La galería de arte", "ga_sub": "¿cuántos vigilantes hacen falta?",
        "ga_desc": "Un museo con n paredes siempre se puede vigilar con ⌊n/3⌋ vigilantes. Colócalos tú y descubre la demostración de los tres colores.",
        "ga_p": "Toca dentro del museo para poner un vigilante. Lo amarillo es lo que ven.",
        "pinta": "Peine", "ela": "Sala en L", "museu": "Museo", "fisk": "Demostración de Fisk", "treu": "Quitar vigilantes",
        "ga_per": "El teorema", "ga_per_l": [
            "Victor Klee lo preguntó en 1973 y Václav Chvátal lo demostró en 1975: para un museo de n paredes, ⌊n/3⌋ vigilantes siempre bastan, y a veces hacen falta todos (como en el peine).",
            "Steve Fisk encontró en 1978 una demostración de pocas líneas: se divide el museo en triángulos con diagonales, se pintan los vértices con tres colores de modo que cada triángulo tenga uno de cada, y se ponen los vigilantes en el color que menos sale.",
            "Cada triángulo tiene un vértice de cada color, así que cada triángulo tiene un vigilante en una esquina y lo ve entero. Y el color que menos sale tiene como mucho n/3 vértices.",
            "Con salas de ángulos rectos basta con ⌊n/4⌋.",
        ],
        "ss": "Sumas sin palabras", "ss_sub": "fórmulas que se ven en un dibujo",
        "ss_desc": "Los impares forman cuadrados, dos escaleras forman un rectángulo, los cubos llenan un cuadrado y las mitades llenan la unidad.",
        "ss_p": "Elige una suma, mueve n o pulsa «Animar».",
        "senars": "Impares", "tri": "1 + 2 + … + n", "cubs": "Cubos", "geo": "Mitades",
        "ss_per": "Las fórmulas", "ss_per_l": [
            "1 + 3 + 5 + … + (2n − 1) = n². Ya lo sabían los pitagóricos con piedrecitas.",
            "1 + 2 + … + n = n(n + 1)/2. Se cuenta que Gauss, de niño, sumó del 1 al 100 en un momento: 50 parejas que suman 101, 5050.",
            "1³ + 2³ + … + n³ = (1 + 2 + … + n)². Nicómaco de Gerasa (siglo I) ya lo conocía.",
            "1/2 + 1/4 + 1/8 + … = 1. Es la paradoja de Zenón: Aquiles nunca alcanza la tortuga… aunque la alcanza, porque infinitos trozos pueden sumar una cantidad finita.",
        ],
        "hh": "El hotel de Hilbert", "hh_sub": "y la diagonal de Cantor",
        "hh_desc": "Un hotel infinito y lleno donde siempre cabe alguien más, incluso infinitos autobuses. Y un número que no está en ninguna lista: hay infinitos más grandes que otros.",
        "hh_p": "Haz llegar huéspedes al hotel lleno. En «Diagonal de Cantor», construye un número que no está en la lista.",
        "hotel": "Hotel de Hilbert", "cantor": "Diagonal de Cantor", "u": "Llega un huésped", "bus": "Llega un autobús infinito", "busos": "Llegan infinitos autobuses",
        "cpas": "Siguiente cifra", "cnova": "Otra lista",
        "hh_per": "Infinitos de distintos tamaños", "hh_per_l": [
            "David Hilbert usó el hotel en una conferencia de 1924 para explicar que con el infinito no valen las reglas de siempre: «lleno» no significa «no cabe nadie más».",
            "Los números naturales, los pares y las fracciones son «igual de infinitos»: se pueden emparejar uno a uno con las habitaciones. Se dice que son numerables.",
            "Georg Cantor demostró en 1891 que los números decimales entre 0 y 1 no lo son: dada cualquier lista, el número de la diagonal cambiada no está en ella. Hay más decimales que naturales.",
            "Se usan solo el 4 y el 5 para no caer en la trampa de 0,4999… = 0,5000…, que son el mismo número escrito de dos formas.",
        ],
    },
    "ca": {
        "teo": "Grans teoremes",
        "pt": "El teorema de Pitàgores", "pt_sub": "quatre demostracions que es mouen",
        "pt_desc": "a² + b² = c², vist de quatre maneres: un trencaclosques de triangles, la demostració d'Euclides, la cadira de Bhaskara i el trapezi d'un president.",
        "pt_p": "Tria una demostració i prem «Anima». Amb «Forma» canvies el triangle.",
        "puzzle": "Trencaclosques", "euclides": "Euclides", "bhaskara": "Bhaskara", "garfield": "Garfield", "forma": "Forma", "pas": "Pas", "anima": "Anima",
        "pt_per": "Una mica d'història", "pt_per_l": [
            "Els babilonis ja coneixien ternes com 3, 4, 5 fa gairebé 4000 anys, molt abans de Pitàgores (segle VI aC). La primera demostració escrita que es conserva és la dels Elements d'Euclides (llibre I, proposició 47).",
            "El trencaclosques dels quatre triangles apareix en textos xinesos antics. Bhaskara II (Índia, segle XII) en va dibuixar la seva i, segons s'explica, només hi va escriure a sota: «Mira!».",
            "James A. Garfield va publicar la del trapezi el 1876, cinc anys abans de ser president dels Estats Units.",
            "El 1927 Elisha Loomis va reunir 367 demostracions diferents en un llibre. Avui se'n coneixen moltes més.",
            "Funciona al revés: si a² + b² = c², el triangle és rectangle. Així marcaven angles rectes amb una corda de 12 nusos (3 + 4 + 5).",
        ],
        "pm": "Hi ha infinits nombres primers", "pm_sub": "Euclides, el garbell i l'espiral d'Ulam",
        "pm_desc": "Multiplica els primers que coneixes, suma'n 1 i sempre n'apareix un de nou. A més, el garbell d'Eratòstenes animat i la misteriosa espiral d'Ulam.",
        "pm_p": "Tria una vista. A «Euclides», afegeix primers a la llista i mira què en surt.",
        "eu": "Euclides", "criba": "Garbell", "ulam": "Espiral d'Ulam", "llista": "Primers que tens", "prod": "Producte + 1", "torna": "Començar amb el 2",
        "fins": "Fins a", "mida": "Mida", "euler41": "Començar a 41 (n² + n + 41)",
        "pm_per": "Per què funciona", "pm_per_l": [
            "Euclides (Elements, llibre IX, proposició 20): si els primers fossin només p₁, p₂, …, pₖ, el nombre N = p₁·p₂·…·pₖ + 1 no es podria dividir per cap, perquè sempre en sobra 1. Així que N és primer o té un factor primer que no era a la llista.",
            "Compte: N no sempre és primer. 2·3·5·7·11·13 + 1 = 30031 = 59 · 509. Però 59 i 509 són primers nous, que és el que importa.",
            "El garbell d'Eratòstenes (segle III aC): es ratllen els múltiples de cada primer. N'hi ha prou d'arribar a √n, perquè un nombre compost sempre té un factor menor o igual que la seva arrel.",
            "Stanislaw Ulam (1963), avorrit en una reunió, va escriure els nombres en espiral i va marcar els primers: en surten moltes diagonals. Ningú no sap explicar-ho del tot.",
            "Euler va trobar que n² + n + 41 dona primers per a n = 0, 1, …, 39. Començant l'espiral a 41, aquests primers cauen en una sola diagonal.",
        ],
        "fe": "La fórmula d'Euler", "fe_sub": "V − A + C = 2",
        "fe_desc": "En qualsevol poliedre sense forats, vèrtexs menys arestes més cares dona 2. Talla-li puntes i el nombre no canvia. En un tor, dona 0.",
        "fe_p": "Tria un poliedre i toca un vèrtex per tallar aquella punta. Arrossega per girar-lo.",
        "cub": "Cub", "tetra": "Tetraedre", "octa": "Octaedre", "prisma": "Prisma", "tor": "Tor", "talla": "Tallar una punta a l'atzar", "reinicia": "Tornar a començar",
        "fe_per": "Què hi ha al darrere", "fe_per_l": [
            "Leonhard Euler la va publicar el 1758. Val per a tots els poliedres convexos i, en general, per als que no tenen forats.",
            "En tallar una punta on s'ajunten k arestes, apareixen k − 1 vèrtexs nous, k arestes noves i 1 cara nova: (k − 1) − k + 1 = 0. El total no canvia.",
            "Si el poliedre té un forat, com un dònut, V − A + C = 0. Amb g forats, 2 − 2g. És la característica d'Euler, el primer invariant topològic: no canvia en estirar o deformar.",
            "Amb aquesta fórmula es demostra que només hi ha cinc sòlids platònics i que una pilota de futbol clàssica té exactament 12 pentàgons.",
        ],
        "pk": "El teorema de Pick", "pk_sub": "àrea comptant punts",
        "pk_desc": "L'àrea d'un polígon dibuixat sobre una trama de punts es calcula comptant: I + B/2 − 1. Dibuixa la forma que vulguis i comprova-ho.",
        "pk_p": "Arrossega els vèrtexs sobre la trama i compara els dos comptes.",
        "altra": "Una altra forma",
        "pk_per": "La fórmula", "pk_per_l": [
            "Georg Pick la va publicar el 1899: si un polígon té els vèrtexs en punts d'una trama, la seva àrea és A = I + B/2 − 1, amb I els punts de dins i B els de la vora.",
            "L'àrea es comprova amb la fórmula del cordó de sabata: es multipliquen les coordenades en creu i es divideix entre 2.",
            "Només val per a polígons simples (sense costats que es creuin) i sense forats. Amb un forat, cal sumar-hi 1.",
            "A l'espai no hi ha res de semblant: hi ha tetraedres amb vèrtexs en una trama 3D, sense punts a dins ni a les arestes, i amb el volum tan gran com es vulgui (tetraedres de Reeve).",
        ],
        "nm": "Napoleó i Morley", "nm_sub": "triangles equilàters que surten de qualsevol",
        "nm_desc": "Sobre qualsevol triangle apareixen triangles equilàters amagats: unint els centres de tres equilàters, o tallant-ne els angles en tres.",
        "nm_p": "Arrossega els vèrtexs A, B i C. El triangle blau sempre és equilàter.",
        "nap": "Napoleó", "mor": "Morley", "dins": "Equilàters cap a dins",
        "nm_per": "Els dos teoremes", "nm_per_l": [
            "Napoleó: es dibuixa un triangle equilàter sobre cada costat. Els seus tres centres formen un altre triangle equilàter. Si es dibuixen cap a dins, també.",
            "S'atribueix a Napoleó Bonaparte, que era afeccionat a la geometria, però no hi ha proves que el descobrís ell.",
            "Morley (1899): es parteix cada angle en tres parts iguals. Els trisectors veïns es tallen en tres punts que sempre formen un triangle equilàter. Es coneix com «el miracle de Morley».",
            "Sorprèn que ningú no ho veiés abans: els grecs ja sabien traçar bisectrius, però dividir un angle en tres amb regle i compàs és impossible en general.",
        ],
        "re": "La recta d'Euler", "re_sub": "i la circumferència dels nou punts",
        "re_desc": "El circumcentre, el baricentre i l'ortocentre de qualsevol triangle sempre són en una recta. I nou punts notables sempre són en una circumferència.",
        "re_p": "Arrossega els vèrtexs i mira com O, G i H no surten mai de la recta vermella.",
        "alt": "Altures", "med": "Mitjanes", "mtz": "Mediatrius", "cerc": "Circumscrita", "nou": "Nou punts",
        "re_per": "Què s'hi veu", "re_per_l": [
            "O és el circumcentre (on es tallen les mediatrius), G el baricentre (les mitjanes) i H l'ortocentre (les altures). Euler va demostrar el 1765 que estan alineats i que HG és sempre el doble de GO.",
            "La circumferència dels nou punts passa pels punts mitjans dels costats, pels peus de les altures i pels punts mitjans entre cada vèrtex i H.",
            "El seu centre N és just al mig d'O i H, i el seu radi és la meitat del de la circumscrita.",
            "Feuerbach (1822) va demostrar que, a més, toca la circumferència inscrita i les tres exinscrites.",
        ],
        "ga": "La galeria d'art", "ga_sub": "quants vigilants calen?",
        "ga_desc": "Un museu amb n parets sempre es pot vigilar amb ⌊n/3⌋ vigilants. Col·loca'ls tu i descobreix la demostració dels tres colors.",
        "ga_p": "Toca dins del museu per posar-hi un vigilant. El groc és el que veuen.",
        "pinta": "Pinta", "ela": "Sala en L", "museu": "Museu", "fisk": "Demostració de Fisk", "treu": "Treure vigilants",
        "ga_per": "El teorema", "ga_per_l": [
            "Victor Klee ho va preguntar el 1973 i Václav Chvátal ho va demostrar el 1975: per a un museu de n parets, ⌊n/3⌋ vigilants sempre n'hi ha prou, i de vegades calen tots (com a la pinta).",
            "Steve Fisk va trobar el 1978 una demostració de poques línies: es divideix el museu en triangles amb diagonals, es pinten els vèrtexs amb tres colors de manera que cada triangle en tingui un de cada, i es posen els vigilants al color que menys surt.",
            "Cada triangle té un vèrtex de cada color, així que cada triangle té un vigilant en un vèrtex i el veu sencer. I el color que menys surt té com a molt n/3 vèrtexs.",
            "Amb sales d'angles rectes n'hi ha prou amb ⌊n/4⌋.",
        ],
        "ss": "Sumes sense paraules", "ss_sub": "fórmules que es veuen en un dibuix",
        "ss_desc": "Els senars formen quadrats, dues escales formen un rectangle, els cubs omplen un quadrat i les meitats omplen la unitat.",
        "ss_p": "Tria una suma, mou n o prem «Anima».",
        "senars": "Senars", "tri": "1 + 2 + … + n", "cubs": "Cubs", "geo": "Meitats",
        "ss_per": "Les fórmules", "ss_per_l": [
            "1 + 3 + 5 + … + (2n − 1) = n². Ja ho sabien els pitagòrics amb pedretes.",
            "1 + 2 + … + n = n(n + 1)/2. S'explica que Gauss, de petit, va sumar de l'1 al 100 en un moment: 50 parelles que sumen 101, 5050.",
            "1³ + 2³ + … + n³ = (1 + 2 + … + n)². Nicòmac de Gerasa (segle I) ja ho coneixia.",
            "1/2 + 1/4 + 1/8 + … = 1. És la paradoxa de Zenó: Aquil·les no atrapa mai la tortuga… tot i que l'atrapa, perquè infinits trossos poden sumar una quantitat finita.",
        ],
        "hh": "L'hotel de Hilbert", "hh_sub": "i la diagonal de Cantor",
        "hh_desc": "Un hotel infinit i ple on sempre hi cap algú més, fins i tot infinits autobusos. I un nombre que no és a cap llista: hi ha infinits més grans que d'altres.",
        "hh_p": "Fes arribar hostes a l'hotel ple. A «Diagonal de Cantor», construeix un nombre que no és a la llista.",
        "hotel": "Hotel de Hilbert", "cantor": "Diagonal de Cantor", "u": "Arriba un hoste", "bus": "Arriba un autobús infinit", "busos": "Arriben infinits autobusos",
        "cpas": "Xifra següent", "cnova": "Una altra llista",
        "hh_per": "Infinits de mides diferents", "hh_per_l": [
            "David Hilbert va fer servir l'hotel en una conferència del 1924 per explicar que amb l'infinit no valen les regles de sempre: «ple» no vol dir «no hi cap ningú més».",
            "Els nombres naturals, els parells i les fraccions són «igual d'infinits»: es poden aparellar un a un amb les habitacions. Es diu que són numerables.",
            "Georg Cantor va demostrar el 1891 que els nombres decimals entre 0 i 1 no ho són: donada qualsevol llista, el nombre de la diagonal canviada no hi és. Hi ha més decimals que naturals.",
            "Es fan servir només el 4 i el 5 per no caure en el parany de 0,4999… = 0,5000…, que són el mateix nombre escrit de dues maneres.",
        ],
    },
    "en": {
        "teo": "Great theorems",
        "pt": "Pythagoras' theorem", "pt_sub": "four proofs that move",
        "pt_desc": "a² + b² = c², seen four ways: a puzzle of triangles, Euclid's proof, Bhaskara's chair and a president's trapezoid.",
        "pt_p": "Pick a proof and press “Animate”. Use “Shape” to change the triangle.",
        "puzzle": "Puzzle", "euclides": "Euclid", "bhaskara": "Bhaskara", "garfield": "Garfield", "forma": "Shape", "pas": "Step", "anima": "Animate",
        "pt_per": "A bit of history", "pt_per_l": [
            "The Babylonians knew triples such as 3, 4, 5 almost 4000 years ago, long before Pythagoras (6th century BC). The oldest written proof we have is in Euclid's Elements (book I, proposition 47).",
            "The four-triangle puzzle appears in ancient Chinese texts. Bhaskara II (India, 12th century) drew his own and, so the story goes, wrote only one word under it: “Behold!”.",
            "James A. Garfield published the trapezoid proof in 1876, five years before he became President of the United States.",
            "In 1927 Elisha Loomis collected 367 different proofs in one book. Many more are known today.",
            "It works backwards too: if a² + b² = c², the triangle has a right angle. That is how right angles were marked with a rope of 12 knots (3 + 4 + 5).",
        ],
        "pm": "There are infinitely many primes", "pm_sub": "Euclid, the sieve and Ulam's spiral",
        "pm_desc": "Multiply the primes you know, add 1, and a new one always turns up. Plus the sieve of Eratosthenes in motion and the mysterious Ulam spiral.",
        "pm_p": "Pick a view. In “Euclid”, add primes to the list and see what comes out.",
        "eu": "Euclid", "criba": "Sieve", "ulam": "Ulam spiral", "llista": "Primes you have", "prod": "Product + 1", "torna": "Start with 2",
        "fins": "Up to", "mida": "Size", "euler41": "Start at 41 (n² + n + 41)",
        "pm_per": "Why it works", "pm_per_l": [
            "Euclid (Elements, book IX, proposition 20): if the only primes were p₁, p₂, …, pₖ, the number N = p₁·p₂·…·pₖ + 1 could not be divided by any of them, because there is always 1 left over. So N is prime or has a prime factor that was not on the list.",
            "Careful: N is not always prime. 2·3·5·7·11·13 + 1 = 30031 = 59 · 509. But 59 and 509 are new primes, and that is what matters.",
            "The sieve of Eratosthenes (3rd century BC): cross out the multiples of each prime. Going up to √n is enough, because a composite number always has a factor no bigger than its square root.",
            "Stanislaw Ulam (1963), bored in a meeting, wrote the numbers in a spiral and marked the primes: lots of diagonals appear. Nobody can fully explain why.",
            "Euler found that n² + n + 41 gives primes for n = 0, 1, …, 39. If the spiral starts at 41, those primes fall on a single diagonal.",
        ],
        "fe": "Euler's formula", "fe_sub": "V − E + F = 2",
        "fe_desc": "On any polyhedron without holes, vertices minus edges plus faces is 2. Cut corners off and the number stays put. On a torus, it is 0.",
        "fe_p": "Pick a polyhedron and tap a vertex to cut off that corner. Drag to turn it.",
        "cub": "Cube", "tetra": "Tetrahedron", "octa": "Octahedron", "prisma": "Prism", "tor": "Torus", "talla": "Cut a random corner", "reinicia": "Start again",
        "fe_per": "What is behind it", "fe_per_l": [
            "Leonhard Euler published it in 1758. It holds for every convex polyhedron and, more generally, for those without holes.",
            "Cutting off a corner where k edges meet adds k − 1 vertices, k edges and 1 face: (k − 1) − k + 1 = 0. The total does not change.",
            "If the polyhedron has a hole, like a doughnut, V − E + F = 0. With g holes, 2 − 2g. This is the Euler characteristic, the first topological invariant: stretching or bending does not change it.",
            "This formula proves that there are only five Platonic solids and that a classic football has exactly 12 pentagons.",
        ],
        "pk": "Pick's theorem", "pk_sub": "area by counting dots",
        "pk_desc": "The area of a polygon drawn on a grid of dots can be found by counting: I + B/2 − 1. Draw any shape you like and check it.",
        "pk_p": "Drag the vertices on the grid and compare the two counts.",
        "altra": "Another shape",
        "pk_per": "The formula", "pk_per_l": [
            "Georg Pick published it in 1899: if a polygon has its vertices on grid points, its area is A = I + B/2 − 1, where I counts the points inside and B those on the boundary.",
            "The area is checked with the shoelace formula: multiply the coordinates crosswise and divide by 2.",
            "It only works for simple polygons (no crossing sides) without holes. With one hole, add 1.",
            "Nothing like it exists in space: there are tetrahedra with vertices on a 3D grid, no grid points inside or on the edges, and volume as large as you like (Reeve tetrahedra).",
        ],
        "nm": "Napoleon and Morley", "nm_sub": "equilateral triangles hidden in any triangle",
        "nm_desc": "Any triangle hides equilateral triangles: join the centres of three equilateral ones, or cut its angles into three.",
        "nm_p": "Drag the vertices A, B and C. The blue triangle is always equilateral.",
        "nap": "Napoleon", "mor": "Morley", "dins": "Equilaterals inwards",
        "nm_per": "The two theorems", "nm_per_l": [
            "Napoleon: draw an equilateral triangle on each side. Their three centres make another equilateral triangle. Drawn inwards, they do too.",
            "It is credited to Napoleon Bonaparte, who liked geometry, but there is no evidence that he discovered it.",
            "Morley (1899): split each angle into three equal parts. Neighbouring trisectors meet in three points that always form an equilateral triangle. It is known as “Morley's miracle”.",
            "It is surprising nobody saw it earlier: the Greeks could draw angle bisectors, but trisecting an angle with straightedge and compass is impossible in general.",
        ],
        "re": "The Euler line", "re_sub": "and the nine-point circle",
        "re_desc": "The circumcentre, centroid and orthocentre of any triangle always lie on a line. And nine special points always lie on a circle.",
        "re_p": "Drag the vertices and watch O, G and H never leave the red line.",
        "alt": "Altitudes", "med": "Medians", "mtz": "Perpendicular bisectors", "cerc": "Circumcircle", "nou": "Nine points",
        "re_per": "What you see", "re_per_l": [
            "O is the circumcentre (where the perpendicular bisectors meet), G the centroid (the medians) and H the orthocentre (the altitudes). Euler proved in 1765 that they are collinear and that HG is always twice GO.",
            "The nine-point circle passes through the midpoints of the sides, the feet of the altitudes and the midpoints between each vertex and H.",
            "Its centre N is exactly halfway between O and H, and its radius is half that of the circumcircle.",
            "Feuerbach (1822) proved that it also touches the incircle and the three excircles.",
        ],
        "ga": "The art gallery", "ga_sub": "how many guards are needed?",
        "ga_desc": "A museum with n walls can always be watched by ⌊n/3⌋ guards. Place them yourself and discover the three-colour proof.",
        "ga_p": "Tap inside the museum to place a guard. The yellow area is what they see.",
        "pinta": "Comb", "ela": "L-shaped room", "museu": "Museum", "fisk": "Fisk's proof", "treu": "Remove guards",
        "ga_per": "The theorem", "ga_per_l": [
            "Victor Klee asked the question in 1973 and Václav Chvátal proved it in 1975: for a museum with n walls, ⌊n/3⌋ guards are always enough, and sometimes all of them are needed (as in the comb).",
            "In 1978 Steve Fisk found a proof a few lines long: split the museum into triangles with diagonals, colour the vertices with three colours so that every triangle has one of each, and put guards on the least used colour.",
            "Every triangle has a vertex of each colour, so every triangle has a guard at a corner who sees all of it. And the least used colour has at most n/3 vertices.",
            "For rooms with right angles only, ⌊n/4⌋ guards are enough.",
        ],
        "ss": "Proofs without words", "ss_sub": "formulas you can see in a picture",
        "ss_desc": "Odd numbers make squares, two staircases make a rectangle, cubes fill a square and halves fill the whole.",
        "ss_p": "Pick a sum, move n or press “Animate”.",
        "senars": "Odd numbers", "tri": "1 + 2 + … + n", "cubs": "Cubes", "geo": "Halves",
        "ss_per": "The formulas", "ss_per_l": [
            "1 + 3 + 5 + … + (2n − 1) = n². The Pythagoreans already knew it with pebbles.",
            "1 + 2 + … + n = n(n + 1)/2. The story goes that young Gauss added 1 to 100 in no time: 50 pairs adding up to 101, 5050.",
            "1³ + 2³ + … + n³ = (1 + 2 + … + n)². Nicomachus of Gerasa (1st century) already knew it.",
            "1/2 + 1/4 + 1/8 + … = 1. This is Zeno's paradox: Achilles never catches the tortoise… except that he does, because infinitely many pieces can add up to a finite amount.",
        ],
        "hh": "Hilbert's hotel", "hh_sub": "and Cantor's diagonal",
        "hh_desc": "An infinite, full hotel where there is always room for one more, even for infinitely many buses. And a number that is on no list: some infinities are bigger than others.",
        "hh_p": "Bring guests to the full hotel. In “Cantor's diagonal”, build a number that is not on the list.",
        "hotel": "Hilbert's hotel", "cantor": "Cantor's diagonal", "u": "One guest arrives", "bus": "An infinite bus arrives", "busos": "Infinitely many buses arrive",
        "cpas": "Next digit", "cnova": "Another list",
        "hh_per": "Infinities of different sizes", "hh_per_l": [
            "David Hilbert used the hotel in a 1924 lecture to show that the usual rules fail with infinity: “full” does not mean “no room for anyone else”.",
            "The natural numbers, the even numbers and the fractions are “equally infinite”: they can be paired one to one with the rooms. They are called countable.",
            "Georg Cantor proved in 1891 that the decimals between 0 and 1 are not: for any list, the number made from the changed diagonal is not on it. There are more decimals than natural numbers.",
            "Only 4 and 5 are used to avoid the trap of 0.4999… = 0.5000…, which are the same number written in two ways.",
        ],
    },
}


def _pag7(lang, slug, k, cos, js):
    v = V7[lang]
    return pagina(lang, f"/docencia/juegos/{slug}/", v[k], v[k + "_desc"], migues(lang), cos,
                  extra_head=f'<script defer src="/assets/js/{js}.js?v={V}"></script>\n')


def pitagoras(lang):
    v = V7[lang]
    cos = capcalera(lang, v["pt"], v["pt_p"]) + f"""
    <div id="pitagoras" class="jc-app pt">
      <div class="dn-eines">
        {seg("data-d", [("puzzle", v["puzzle"]), ("euclides", v["euclides"]), ("bhaskara", v["bhaskara"]), ("garfield", v["garfield"])], v["pt"])}
        <span class="dn-espai"></span>
        <button type="button" class="btn dn-primari" id="pt-juga">{v["anima"]}</button>
      </div>
      <div class="dn-eines">
        <label class="dn-camp">{v["forma"]} <input type="range" id="pt-f" min="22" max="68" value="37"></label>
        <label class="dn-camp">{v["pas"]} <input type="range" id="pt-t" min="0" max="1000" value="0"></label>
      </div>
      <canvas class="jc-cv" id="pt-cv"></canvas>
      <p class="kb-msg" id="pt-msg" role="status"></p>
      <dl class="gl-dades" id="pt-dades"></dl>
    </div>
""" + plec(v["pt_per"], v["pt_per_l"])
    return _pag7(lang, "pitagoras", "pt", cos, "pitagoras")


def primers(lang):
    v = V7[lang]
    cos = capcalera(lang, v["pm"], v["pm_p"]) + f"""
    <div id="primers" class="jc-app pm" data-tab="eu">
      <div class="dn-eines">
        {seg("data-tab", [("eu", v["eu"]), ("cr", v["criba"]), ("ul", v["ulam"])], v["pm"])}
      </div>
      <div class="pm-eu">
        <dl class="gl-dades pm-gran"><div><dt>{v["llista"]}</dt><dd id="pm-llista"></dd></div><div><dt>{v["prod"]}</dt><dd id="pm-prod"></dd></div></dl>
        <p class="kb-msg" id="pm-eu-msg" role="status"></p>
        <div class="dn-accions">
          <button type="button" class="btn dn-primari" id="pm-afegeix"></button>
          <button type="button" class="btn btn-secondary" id="pm-reinicia">{v["torna"]}</button>
        </div>
        <p class="qc-estat" id="pm-fi"></p>
      </div>
      <div class="pm-cr">
        <div class="dn-eines">
          <span class="dn-camp">{v["fins"]}</span>
          {seg("data-n", [(100, 100), (200, 200), (400, 400)], v["fins"])}
          <span class="dn-espai"></span>
          <button type="button" class="btn btn-secondary" id="pm-pas">{V7[lang]["pas"]}</button>
          <button type="button" class="btn dn-primari" id="pm-juga">{V7[lang]["anima"]}</button>
        </div>
        <div class="pm-graella" id="pm-graella"></div>
        <p class="kb-msg" id="pm-cr-msg" role="status"></p>
      </div>
      <div class="pm-ul">
        <div class="dn-eines">
          <label class="dn-camp">{v["mida"]} <input type="range" id="pm-mida" min="21" max="301" step="2" value="151"> <b id="pm-mida-val"></b></label>
          <label class="dn-camp"><input type="checkbox" id="pm-euler"> {v["euler41"]}</label>
        </div>
        <canvas class="jc-cv pm-ulam" id="pm-cv"></canvas>
        <dl class="gl-dades" id="pm-dades"></dl>
      </div>
    </div>
""" + plec(v["pm_per"], v["pm_per_l"])
    return _pag7(lang, "infinitos-primos", "pm", cos, "primers")


def formula_euler(lang):
    v = V7[lang]
    cos = capcalera(lang, v["fe"], v["fe_p"]) + f"""
    <div id="formula-euler" class="jc-app fe">
      <div class="dn-eines">
        {seg("data-s", [(k, v[k]) for k in ("cub", "tetra", "octa", "prisma", "tor")], v["fe"])}
        <span class="dn-espai"></span>
        <button type="button" class="btn btn-secondary" id="fe-reinicia">{v["reinicia"]}</button>
        <button type="button" class="btn dn-primari" id="fe-atzar">{v["talla"]}</button>
      </div>
      <canvas class="jc-cv jc-mou" id="fe-cv"></canvas>
      <p class="kb-msg" id="fe-msg" role="status"></p>
      <dl class="gl-dades" id="fe-dades"></dl>
    </div>
""" + plec(v["fe_per"], v["fe_per_l"])
    return _pag7(lang, "formula-euler", "fe", cos, "euler")


def pick(lang):
    v = V7[lang]
    cos = capcalera(lang, v["pk"], v["pk_p"]) + f"""
    <div id="pick" class="jc-app pk">
      <div class="dn-eines">
        <p class="qc-estat" id="pk-ajuda"></p>
        <span class="dn-espai"></span>
        <button type="button" class="btn btn-secondary" id="pk-altra">{v["altra"]}</button>
      </div>
      <canvas class="jc-cv jc-mou" id="pk-cv"></canvas>
      <p class="kb-msg" id="pk-msg" role="status"></p>
      <dl class="gl-dades" id="pk-dades"></dl>
    </div>
""" + plec(v["pk_per"], v["pk_per_l"])
    return _pag7(lang, "teorema-pick", "pk", cos, "pick")


def napoleo(lang):
    v = V7[lang]
    cos = capcalera(lang, v["nm"], v["nm_p"]) + f"""
    <div id="napoleon-morley" class="jc-app nm" data-tab="nap">
      <div class="dn-eines">
        {seg("data-tab", [("nap", v["nap"]), ("mor", v["mor"])], v["nm"])}
        <label class="dn-camp nm-nap"><input type="checkbox" id="nm-dins"> {v["dins"]}</label>
      </div>
      <canvas class="jc-cv jc-mou" id="tr-cv"></canvas>
      <p class="kb-msg ok" id="tr-msg" role="status"></p>
      <dl class="gl-dades" id="tr-dades"></dl>
    </div>
""" + plec(v["nm_per"], v["nm_per_l"])
    return _pag7(lang, "napoleon-morley", "nm", cos, "triangles")


def recta_euler(lang):
    v = V7[lang]
    caselles = "".join(f'<label class="dn-camp"><input type="checkbox" id="re-{k}"{" checked" if k in ("alt", "nou") else ""}> {v[k]}</label>' for k in ("alt", "med", "mtz", "cerc", "nou"))
    cos = capcalera(lang, v["re"], v["re_p"]) + f"""
    <div id="recta-euler" class="jc-app re">
      <div class="dn-eines">{caselles}</div>
      <canvas class="jc-cv jc-mou" id="tr-cv"></canvas>
      <p class="kb-msg ok" id="tr-msg" role="status"></p>
      <dl class="gl-dades" id="tr-dades"></dl>
    </div>
""" + plec(v["re_per"], v["re_per_l"])
    return _pag7(lang, "recta-euler", "re", cos, "triangles")


def galeria(lang):
    v = V7[lang]
    cos = capcalera(lang, v["ga"], v["ga_p"]) + f"""
    <div id="galeria" class="jc-app ga">
      <div class="dn-eines">
        {seg("data-m", [("pinta", v["pinta"]), ("ela", v["ela"]), ("museu", v["museu"])], v["ga"])}
        <span class="dn-espai"></span>
        <button type="button" class="btn btn-secondary" id="ga-esborra">{v["treu"]}</button>
        <button type="button" class="btn btn-secondary" id="ga-fisk">{v["fisk"]}</button>
      </div>
      <canvas class="jc-cv jc-mou" id="ga-cv"></canvas>
      <p class="kb-msg" id="ga-msg" role="status"></p>
      <dl class="gl-dades" id="ga-dades"></dl>
    </div>
""" + plec(v["ga_per"], v["ga_per_l"])
    return _pag7(lang, "galeria-arte", "ga", cos, "galeria")


def sumes(lang):
    v = V7[lang]
    cos = capcalera(lang, v["ss"], v["ss_p"]) + f"""
    <div id="sumes" class="jc-app ss" data-tab="senars">
      <div class="dn-eines">
        {seg("data-tab", [(k, v[k]) for k in ("senars", "tri", "cubs", "geo")], v["ss"])}
        <label class="dn-camp">n <input type="range" id="ss-n" min="1" max="10" value="5"> <b id="ss-n-val"></b></label>
        <span class="dn-espai"></span>
        <button type="button" class="btn dn-primari" id="ss-juga">{v["anima"] if "anima" in v else V7[lang]["anima"]}</button>
      </div>
      <canvas class="jc-cv" id="ss-cv"></canvas>
      <p class="kb-msg" id="ss-msg" role="status"></p>
      <dl class="gl-dades pm-gran" id="ss-dades"></dl>
    </div>
""" + plec(v["ss_per"], v["ss_per_l"])
    return _pag7(lang, "sumas-sin-palabras", "ss", cos, "sumes")


def hilbert(lang):
    v = V7[lang]
    cos = capcalera(lang, v["hh"], v["hh_p"]) + f"""
    <div id="hilbert" class="jc-app hh" data-tab="hotel">
      <div class="dn-eines">
        {seg("data-tab", [("hotel", v["hotel"]), ("cantor", v["cantor"])], v["hh"])}
      </div>
      <div class="hh-ho">
        <div class="dn-accions">
          <button type="button" class="btn dn-primari" id="hh-u">{v["u"]}</button>
          <button type="button" class="btn btn-secondary" id="hh-bus">{v["bus"]}</button>
          <button type="button" class="btn btn-secondary" id="hh-busos">{v["busos"]}</button>
          <button type="button" class="btn btn-secondary" id="hh-reinicia">{V7[lang]["reinicia"]}</button>
        </div>
        <canvas class="jc-cv" id="hh-cv"></canvas>
        <p class="kb-msg" id="hh-msg" role="status"></p>
      </div>
      <div class="hh-cn">
        <div class="dn-accions">
          <button type="button" class="btn dn-primari" id="cn-pas">{v["cpas"]}</button>
          <button type="button" class="btn btn-secondary" id="cn-nova">{v["cnova"]}</button>
        </div>
        <div class="pr-hist-w"><table class="pr-taula cn-taula" id="cn-taula"></table></div>
        <p class="kb-msg" id="cn-msg" role="status"></p>
      </div>
    </div>
""" + plec(v["hh_per"], v["hh_per_l"])
    return _pag7(lang, "hotel-hilbert", "hh", cos, "hilbert")


NOUS7 = (("pitagoras", pitagoras), ("infinitos-primos", primers), ("formula-euler", formula_euler), ("teorema-pick", pick),
         ("napoleon-morley", napoleo), ("recta-euler", recta_euler), ("galeria-arte", galeria), ("sumas-sin-palabras", sumes), ("hotel-hilbert", hilbert))


V8 = {
    "es": {
        "sec": "Acertijos",
        "qz": "El puzle del 15", "qz_sub": "fichas que se deslizan y una paridad que no cambia",
        "qz_desc": "Ordena las fichas deslizándolas. La mitad de las posiciones no tienen solución, y una cuenta de paridad lo dice antes de empezar.",
        "qz_p": "Desliza las fichas hasta ordenarlas. Mira la paridad: dice si se puede antes de intentarlo.",
        "barreja": "Barajar", "loyd": "La trampa de Loyd",
        "qz_per": "Por qué la mitad no se puede", "qz_per_l": [
            "Cada movimiento intercambia el hueco con una ficha: cambia la paridad de la permutación (par ↔ impar) y, a la vez, la distancia del hueco a su esquina sube o baja 1. La suma de las dos paridades nunca cambia.",
            "En la posición ordenada las dos son pares. Si en una posición la suma es impar, no hay manera de llegar al orden. Por eso con el 14 y el 15 cambiados es imposible: es una sola permutación de dos fichas, con el hueco en su sitio.",
            "W. W. Johnson y W. E. Story lo demostraron en 1879. Las posiciones con solución son exactamente la mitad: 16!/2, unos 10,5 billones.",
            "El puzle causó furor en 1880. Sam Loyd aseguró haberlo inventado (no es cierto: lo ideó Noyes Chapman) y ofreció un premio por resolver la posición del 14 y el 15, sabiendo que nadie lo cobraría.",
            "Hoy se sabe que cualquier posición con solución se resuelve en 80 movimientos o menos. En el de 3 × 3 hay 181 440 posiciones con solución y ninguna necesita más de 31.",
        ],
        "rc": "El lobo, la cabra y la col", "rc_sub": "cruzar el río y el grafo de estados",
        "rc_desc": "Un barquero tiene que cruzar con un lobo, una cabra y una col, y solo cabe una cosa en la barca. Debajo, todos los estados posibles como un grafo.",
        "rc_p": "Pasa a los tres a la otra orilla sin dejar solos al lobo con la cabra ni a la cabra con la col.",
        "creua": "Cruzar", "desfes": "Deshacer", "reinicia": "Empezar de nuevo", "solucio": "Ver la solución",
        "rc_per": "El acertijo y su grafo", "rc_per_l": [
            "Aparece en un libro de problemas para estudiantes que se atribuye a Alcuino de York, hacia el año 800. Tiene más de 1200 años.",
            "Cada estado dice en qué orilla está cada uno: 2⁴ = 16 posibilidades. Seis son peligrosas (el barquero no está y alguien se come a alguien), así que quedan 10.",
            "Unimos dos estados si un viaje lleva de uno a otro. El acertijo es buscar un camino en ese grafo, y el más corto tiene 7 viajes.",
            "Hay exactamente dos soluciones de 7 viajes: en el tercer viaje se puede llevar el lobo o la col. La clave está en que la cabra tiene que volver atrás una vez.",
        ],
        "gr": "Las jarras de agua", "gr_sub": "medir litros con el máximo común divisor",
        "gr_desc": "Con una jarra de 3 litros y otra de 5, sin marcas, ¿cómo se miden 4? Llena, vacía y trasvasa. Y descubre cuándo es imposible.",
        "gr_p": "Elige un reto y consigue la cantidad exacta en una de las dos jarras.",
        "oa": "Llenar A", "ob": "Llenar B", "va": "Vaciar A", "vb": "Vaciar B", "ab": "A → B", "ba": "B → A", "gsol": "Solución más corta",
        "gr_per": "Qué cantidades se pueden medir", "gr_per_l": [
            "Todo lo que se puede tener en una jarra es de la forma ax + by, con x e y enteros (positivos o negativos): llenar suma, vaciar resta.",
            "La identidad de Bézout dice que los números de esa forma son exactamente los múltiplos del máximo común divisor de a y b. Con 6 y 9 (m.c.d. 3), nunca saldrán 4 litros.",
            "Si el m.c.d. es 1, se puede medir cualquier cantidad entera hasta la jarra grande. Un truco que siempre funciona: llenar la pequeña, echarla en la grande y, cuando la grande se llena, vaciarla.",
            "La solución más corta se busca como en un mapa: desde (0, 0), se prueban todos los estados a un paso, luego a dos… El primero que tiene la cantidad buscada es el más cercano.",
            "Niccolò Tartaglia ya planteó en el siglo XVI repartir 8 litros en dos partes iguales con jarras de 5 y 3.",
        ],
        "rn": "Las ocho reinas", "rn_sub": "colocar sin atacarse y la vuelta atrás",
        "rn_desc": "Pon ocho reinas en un tablero de ajedrez sin que ninguna ataque a otra. Hay 92 maneras. Y mira cómo las encuentra un ordenador probando y volviendo atrás.",
        "rn_p": "Coloca las reinas o mira cómo las busca el algoritmo, paso a paso.",
        "juga": "Jugar", "busca": "Vuelta atrás", "pas": "Paso", "anima": "Animar", "vel": "Velocidad", "buida": "Vaciar el tablero",
        "rn_per": "El problema", "rn_per_l": [
            "Lo propuso el ajedrecista Max Bezzel en 1848. En 1850 Franz Nauck dio las 92 soluciones, y también se interesó Gauss.",
            "Si no se cuentan como distintas las que son giros o reflejos de otra, quedan 12 soluciones esencialmente diferentes.",
            "La vuelta atrás (backtracking) pone una reina por fila. Si en una fila no cabe en ninguna columna, vuelve a la fila anterior y mueve esa reina. Es la idea con la que se resuelven los sudokus por ordenador.",
            "Con n reinas en un tablero n × n hay solución para todo n menos 2 y 3. Para n = 4 hay 2; para n = 6, solo 4; para n = 7, 40.",
        ],
        "cv": "El salto del caballo", "cv_sub": "recorrer todo el tablero y la regla de Warnsdorff",
        "cv_desc": "Haz que el caballo de ajedrez pase por todas las casillas una sola vez. Si te atascas, la regla de Warnsdorff lo termina por ti.",
        "cv_p": "Elige dónde empieza el caballo y salta casilla a casilla sin repetir ninguna.",
        "pistes": "Pistas de Warnsdorff", "warns": "Terminar con Warnsdorff",
        "cv_per": "Recorridos y la regla", "cv_per_l": [
            "Es uno de los problemas más antiguos del ajedrez: aparece en textos árabes y de la India de hace más de mil años. Euler lo estudió en 1759.",
            "La regla de H. C. von Warnsdorff (1823): salta siempre a la casilla desde la que hay menos saltos posibles. Las casillas difíciles se visitan pronto y no se quedan aisladas. Las pistas muestran ese número en cada casilla.",
            "El caballo cambia de color en cada salto. En un tablero impar, como el de 5 × 5, hay una casilla más de un color, así que hay que empezar en ese color y el recorrido no puede ser cerrado.",
            "En el tablero de 8 × 8 hay unos 13 billones de recorridos cerrados (Brendan McKay los contó en 1997).",
        ],
        "mn": "Las doce monedas", "mn_sub": "encontrar la falsa con tres pesadas",
        "mn_desc": "Una de doce monedas es falsa: pesa más o pesa menos. Con tres pesadas en una balanza de dos platos, descubre cuál es y cómo pesa.",
        "mn_p": "Pon monedas en los platos y pesa. Cuidado: la balanza no decide la moneda falsa hasta el final, así que solo vale una estrategia segura.",
        "m12": "12 monedas · 3 pesadas", "m9": "9 monedas · 2 pesadas (pesa más)", "pesa": "Pesar", "treu": "Bajar las monedas", "veure": "Ver cuántas posibilidades quedan", "pmes": "Pesa más", "pmenys": "Pesa menos",
        "mn_per": "Una estrategia", "mn_per_l": [
            "Hay 24 posibilidades (12 monedas × pesa más o menos) y cada pesada tiene 3 resultados: con 3 pesadas, 3 · 3 · 3 = 27 casos. Apenas llega, así que cada pesada tiene que repartir las posibilidades en tres grupos casi iguales.",
            "Primera: 1 2 3 4 contra 5 6 7 8. Si se equilibran, la falsa está entre 9 y 12 (8 posibilidades). Si no, está entre 1 y 8 y ya sabes hacia dónde se inclinaría (también 8).",
            "Si se equilibraron: 9 10 11 contra 1 2 3 (buenas). Si vuelven a equilibrarse, es la 12 y la última pesada dice si pesa más o menos. Si no, está entre 9, 10 y 11 y ya sabes si pesa más o menos: se pesa 9 contra 10.",
            "Si bajó la izquierda: 1 2 5 contra 3 6 9. Cada resultado deja 3 casos o menos, y la tercera pesada los separa. Pruébalo con la balanza.",
            "Con n pesadas se pueden resolver hasta (3ⁿ − 3)/2 monedas: 12 con 3 pesadas y 39 con 4 (Freeman Dyson, 1946).",
        ],
        "cs": "Las tres casas", "cs_sub": "unir sin cruzar: imposible en el plano, posible en un toro",
        "cs_desc": "Une cada una de tres casas con el agua, la luz y el gas sin que se cruce ninguna línea. En el papel no se puede. En un donut, sí.",
        "cs_p": "Dibuja las nueve conexiones sin cruces. Primero en el plano, después en el toro.",
        "pla": "Plano", "tor": "Toro", "cdesfes": "Borrar la última", "esborra": "Borrar todo", "csol": "Ver una solución",
        "cs_per": "Por qué no se puede en el plano", "cs_per_l": [
            "Es el grafo K₃,₃: dos grupos de tres puntos y cada punto de un grupo unido a los tres del otro. Henry Dudeney lo popularizó como acertijo a principios del siglo XX.",
            "Si se pudiera dibujar en el plano, la fórmula de Euler (V − A + C = 2) daría 6 − 9 + C = 2, o sea, C = 5 regiones.",
            "Pero cada región tiene al menos 4 lados, porque un camino cerrado tiene que alternar casas y suministros. Cada línea separa dos regiones, así que 2 · 9 ≥ 4 · 5, es decir, 18 ≥ 20. Falso: no se puede.",
            "Kazimierz Kuratowski demostró en 1930 que un grafo se puede dibujar sin cruces en el plano si y solo si no contiene, en el fondo, ni K₃,₃ ni K₅.",
            "En un toro la fórmula es V − A + C = 0 y la cuenta ya no lo impide: sobre una taza con asa se puede.",
        ],
        "cr": "Cerillas", "cr_sub": "mueve una o dos y arregla la igualdad",
        "cr_desc": "Una operación hecha con cerillas, como los números de un reloj digital, que es falsa. Mueve una cerilla, o dos, para que sea cierta.",
        "cr_p": "Toca una cerilla para cogerla y un hueco para dejarla.",
        "k1": "Mover 1", "k2": "Mover 2", "nou": "Otra", "torna": "Volver a empezar", "rsol": "Ver la solución",
        "cr_per": "Cómo se hacen", "cr_per_l": [
            "Cada cifra tiene 7 huecos, como en un reloj digital. Una cerilla puede pasar de un hueco a otro de la misma cifra (el 6 se convierte en 0 o en 9) o a otra cifra o al signo (el + se convierte en −).",
            "Los retos se fabrican solos: se parte de una igualdad cierta, se mueven cerillas al azar hasta tener una falsa en la que todo se lee bien, y se comprueba que no se arregla con menos movimientos.",
            "Puede haber más de una solución: cualquiera que deje la igualdad cierta vale.",
            "Un buen truco: cuenta cuántas cerillas tiene cada número. El 1 tiene 2, el 7 tiene 3, el 4 tiene 4, el 2, el 3 y el 5 tienen 5, el 0, el 6 y el 9 tienen 6 y el 8 tiene 7.",
        ],
        "mg": "Cuadrados mágicos", "mg_sub": "el 15 del Lo Shu, el 34 de Durero y el 33 de la Sagrada Família",
        "mg_desc": "Coloca del 1 al 9 para que todo sume 15, construye cuadrados grandes con el método siamés y busca las sumas escondidas de los cuadrados de Durero y de la Sagrada Família.",
        "mg_p": "Elige un cuadrado. En el de 3 × 3, rellénalo tú.",
        "lo": "3 × 3", "si": "Método siamés", "du": "Durero", "sf": "Sagrada Família", "mbuida": "Vaciar", "ant": "Anterior", "seg": "Siguiente grupo",
        "mg_per": "Un poco de historia", "mg_per_l": [
            "Según la leyenda china, el cuadrado de 3 × 3 (Lo Shu) apareció dibujado en el caparazón de una tortuga que salió del río Luo. Es el único de 3 × 3, salvo giros y simetrías: el 5 siempre en el centro.",
            "La constante de un cuadrado n × n con los números del 1 al n² es n(n² + 1)/2: 15, 34, 65, 111…",
            "El método siamés lo trajo a Europa Simon de La Loubère en 1693, de un viaje a Siam (la actual Tailandia). Funciona para cualquier n impar.",
            "Hay 880 cuadrados mágicos de 4 × 4 (Bernard Frénicle de Bessy, 1693). El de Durero suma 34 de muchísimas maneras, y en la fila de abajo se lee 1514, el año del grabado.",
            "El de Subirachs no es «normal»: repite números para que la constante sea 33. Hay 310 grupos de casillas de cualquier tamaño que suman 33.",
        ],
        "pd": "El cuadrado que falta", "pd_sub": "las piezas son las mismas, pero aparece un hueco",
        "pd_desc": "Cuatro piezas forman un triángulo. Se recolocan y sobra un cuadradito. ¿De dónde sale? Y un cuadrado de 64 que se convierte en un rectángulo de 65.",
        "pd_p": "Pulsa «Cambiar las piezas» y busca dónde está el truco.",
        "cu": "Triángulo de Curry", "fi": "64 = 65", "canvia": "Cambiar las piezas", "recta": "Dibujar la recta de verdad",
        "pd_per": "Dónde está el truco", "pd_per_l": [
            "Ninguna de las dos figuras es un triángulo: los dos triángulos de colores tienen pendientes 3/8 y 2/5, muy parecidas pero distintas. La «hipotenusa» es una línea quebrada que no se ve a simple vista.",
            "Entre las dos posiciones hay un paralelogramo finísimo de área 1: justo el cuadradito que «desaparece».",
            "Paul Curry, un mago aficionado de Nueva York, lo presentó en 1953.",
            "El de 64 = 65 usa números de Fibonacci (3, 5, 8, 13…). La identidad de Cassini dice que el cuadrado de uno se diferencia en 1 del producto de sus vecinos. Por eso funciona con 5, 8 y 13, y con cualquier trío seguido.",
        ],
    },
    "ca": {
        "sec": "Enigmes",
        "qz": "El trencaclosques del 15", "qz_sub": "fitxes que llisquen i una paritat que no canvia",
        "qz_desc": "Ordena les fitxes fent-les lliscar. La meitat de les posicions no tenen solució, i un compte de paritat ho diu abans de començar.",
        "qz_p": "Fes lliscar les fitxes fins a ordenar-les. Mira la paritat: diu si es pot abans d'intentar-ho.",
        "barreja": "Barreja", "loyd": "El parany de Loyd",
        "qz_per": "Per què la meitat no es pot", "qz_per_l": [
            "Cada moviment intercanvia el forat amb una fitxa: canvia la paritat de la permutació (parell ↔ senar) i, alhora, la distància del forat a la seva cantonada puja o baixa 1. La suma de les dues paritats no canvia mai.",
            "A la posició ordenada totes dues són parelles. Si en una posició la suma és senar, no hi ha manera d'arribar a l'ordre. Per això amb el 14 i el 15 canviats és impossible: és una sola permutació de dues fitxes, amb el forat al seu lloc.",
            "W. W. Johnson i W. E. Story ho van demostrar el 1879. Les posicions amb solució són exactament la meitat: 16!/2, uns 10,5 bilions.",
            "El trencaclosques va fer furor el 1880. Sam Loyd va assegurar que l'havia inventat (no és cert: el va idear Noyes Chapman) i va oferir un premi per resoldre la posició del 14 i el 15, sabent que ningú no el cobraria.",
            "Avui se sap que qualsevol posició amb solució es resol en 80 moviments o menys. En el de 3 × 3 hi ha 181.440 posicions amb solució i cap no en necessita més de 31.",
        ],
        "rc": "El llop, la cabra i la col", "rc_sub": "creuar el riu i el graf d'estats",
        "rc_desc": "Un barquer ha de creuar amb un llop, una cabra i una col, i a la barca només hi cap una cosa. A sota, tots els estats possibles com un graf.",
        "rc_p": "Passa'ls tots tres a l'altra riba sense deixar sols el llop amb la cabra ni la cabra amb la col.",
        "creua": "Creua", "desfes": "Desfés", "reinicia": "Torna a començar", "solucio": "Mostra la solució",
        "rc_per": "L'enigma i el seu graf", "rc_per_l": [
            "Apareix en un llibre de problemes per a estudiants que s'atribueix a Alcuí de York, cap a l'any 800. Té més de 1.200 anys.",
            "Cada estat diu a quina riba és cadascú: 2⁴ = 16 possibilitats. Sis són perilloses (el barquer no hi és i algú es menja algú), així que en queden 10.",
            "Unim dos estats si un viatge porta de l'un a l'altre. L'enigma és buscar un camí en aquest graf, i el més curt té 7 viatges.",
            "Hi ha exactament dues solucions de 7 viatges: al tercer viatge es pot portar el llop o la col. La clau és que la cabra ha de tornar enrere una vegada.",
        ],
        "gr": "Les gerres d'aigua", "gr_sub": "mesurar litres amb el màxim comú divisor",
        "gr_desc": "Amb una gerra de 3 litres i una altra de 5, sense marques, com es mesuren 4 litres? Omple, buida i aboca. I descobreix quan és impossible.",
        "gr_p": "Tria un repte i aconsegueix la quantitat exacta en una de les dues gerres.",
        "oa": "Omple A", "ob": "Omple B", "va": "Buida A", "vb": "Buida B", "ab": "A → B", "ba": "B → A", "gsol": "Solució més curta",
        "gr_per": "Quines quantitats es poden mesurar", "gr_per_l": [
            "Tot el que es pot tenir en una gerra és de la forma ax + by, amb x i y enters (positius o negatius): omplir suma, buidar resta.",
            "La identitat de Bézout diu que els nombres d'aquesta forma són exactament els múltiples del màxim comú divisor de a i b. Amb 6 i 9 (m.c.d. 3), mai no en sortiran 4 litres.",
            "Si el m.c.d. és 1, es pot mesurar qualsevol quantitat entera fins a la gerra gran. Un truc que sempre funciona: omplir la petita, abocar-la a la gran i, quan la gran és plena, buidar-la.",
            "La solució més curta es busca com en un mapa: des de (0, 0), es proven tots els estats a un pas, després a dos… El primer que té la quantitat buscada és el més proper.",
            "Niccolò Tartaglia ja va plantejar al segle XVI repartir 8 litres en dues parts iguals amb gerres de 5 i 3.",
        ],
        "rn": "Les vuit reines", "rn_sub": "col·locar-les sense atacar-se i la tornada enrere",
        "rn_desc": "Posa vuit reines en un tauler d'escacs sense que cap n'ataqui una altra. Hi ha 92 maneres. I mira com les troba un ordinador provant i tornant enrere.",
        "rn_p": "Col·loca les reines o mira com les busca l'algorisme, pas a pas.",
        "juga": "Juga", "busca": "Tornada enrere", "pas": "Pas", "anima": "Anima", "vel": "Velocitat", "buida": "Buida el tauler",
        "rn_per": "El problema", "rn_per_l": [
            "El va proposar l'escaquista Max Bezzel el 1848. El 1850 Franz Nauck en va donar les 92 solucions, i també s'hi va interessar Gauss.",
            "Si no es compten com a diferents les que són girs o reflexos d'una altra, queden 12 solucions essencialment diferents.",
            "La tornada enrere (backtracking) posa una reina per fila. Si en una fila no cap a cap columna, torna a la fila anterior i mou aquella reina. És la idea amb què es resolen els sudokus per ordinador.",
            "Amb n reines en un tauler n × n hi ha solució per a tot n menys 2 i 3. Per a n = 4 n'hi ha 2; per a n = 6, només 4; per a n = 7, 40.",
        ],
        "cv": "El salt del cavall", "cv_sub": "recórrer tot el tauler i la regla de Warnsdorff",
        "cv_desc": "Fes que el cavall d'escacs passi per totes les caselles una sola vegada. Si t'encalles, la regla de Warnsdorff l'acaba per tu.",
        "cv_p": "Tria on comença el cavall i salta de casella en casella sense repetir-ne cap.",
        "pistes": "Pistes de Warnsdorff", "warns": "Acaba amb Warnsdorff",
        "cv_per": "Recorreguts i la regla", "cv_per_l": [
            "És un dels problemes més antics dels escacs: apareix en textos àrabs i de l'Índia de fa més de mil anys. Euler el va estudiar el 1759.",
            "La regla de H. C. von Warnsdorff (1823): salta sempre a la casella des de la qual hi ha menys salts possibles. Les caselles difícils es visiten aviat i no queden aïllades. Les pistes mostren aquest nombre a cada casella.",
            "El cavall canvia de color a cada salt. En un tauler senar, com el de 5 × 5, hi ha una casella més d'un color, així que cal començar en aquest color i el recorregut no pot ser tancat.",
            "Al tauler de 8 × 8 hi ha uns 13 bilions de recorreguts tancats (Brendan McKay els va comptar el 1997).",
        ],
        "mn": "Les dotze monedes", "mn_sub": "trobar la falsa amb tres pesades",
        "mn_desc": "Una de dotze monedes és falsa: pesa més o pesa menys. Amb tres pesades en una balança de dos plats, descobreix quina és i com pesa.",
        "mn_p": "Posa monedes als plats i pesa. Compte: la balança no decideix la moneda falsa fins al final, així que només val una estratègia segura.",
        "m12": "12 monedes · 3 pesades", "m9": "9 monedes · 2 pesades (pesa més)", "pesa": "Pesa", "treu": "Baixa les monedes", "veure": "Mostra quantes possibilitats queden", "pmes": "Pesa més", "pmenys": "Pesa menys",
        "mn_per": "Una estratègia", "mn_per_l": [
            "Hi ha 24 possibilitats (12 monedes × pesa més o menys) i cada pesada té 3 resultats: amb 3 pesades, 3 · 3 · 3 = 27 casos. Just hi arriba, així que cada pesada ha de repartir les possibilitats en tres grups gairebé iguals.",
            "Primera: 1 2 3 4 contra 5 6 7 8. Si s'equilibren, la falsa és entre la 9 i la 12 (8 possibilitats). Si no, és entre l'1 i la 8 i ja saps cap on s'inclinaria (també 8).",
            "Si s'han equilibrat: 9 10 11 contra 1 2 3 (bones). Si es tornen a equilibrar, és la 12 i l'última pesada diu si pesa més o menys. Si no, és entre la 9, la 10 i l'11 i ja saps si pesa més o menys: es pesa la 9 contra la 10.",
            "Si ha baixat l'esquerra: 1 2 5 contra 3 6 9. Cada resultat deixa 3 casos o menys, i la tercera pesada els separa. Prova-ho amb la balança.",
            "Amb n pesades es poden resoldre fins a (3ⁿ − 3)/2 monedes: 12 amb 3 pesades i 39 amb 4 (Freeman Dyson, 1946).",
        ],
        "cs": "Les tres cases", "cs_sub": "unir sense creuar: impossible al pla, possible en un tor",
        "cs_desc": "Uneix cadascuna de tres cases amb l'aigua, la llum i el gas sense que es creui cap línia. Al paper no es pot. En un dònut, sí.",
        "cs_p": "Dibuixa les nou connexions sense creuaments. Primer al pla, després al tor.",
        "pla": "Pla", "tor": "Tor", "cdesfes": "Esborra l'última", "esborra": "Esborra-ho tot", "csol": "Mostra una solució",
        "cs_per": "Per què no es pot al pla", "cs_per_l": [
            "És el graf K₃,₃: dos grups de tres punts i cada punt d'un grup unit als tres de l'altre. Henry Dudeney el va popularitzar com a enigma a principis del segle XX.",
            "Si es pogués dibuixar al pla, la fórmula d'Euler (V − A + C = 2) donaria 6 − 9 + C = 2, és a dir, C = 5 regions.",
            "Però cada regió té almenys 4 costats, perquè un camí tancat ha d'alternar cases i subministraments. Cada línia separa dues regions, així que 2 · 9 ≥ 4 · 5, és a dir, 18 ≥ 20. Fals: no es pot.",
            "Kazimierz Kuratowski va demostrar el 1930 que un graf es pot dibuixar sense creuaments al pla si i només si no conté, en el fons, ni K₃,₃ ni K₅.",
            "En un tor la fórmula és V − A + C = 0 i el compte ja no ho impedeix: sobre una tassa amb nansa es pot fer.",
        ],
        "cr": "Llumins", "cr_sub": "mou-ne un o dos i arregla la igualtat",
        "cr_desc": "Una operació feta amb llumins, com els números d'un rellotge digital, que és falsa. Mou un llumí, o dos, perquè sigui certa.",
        "cr_p": "Toca un llumí per agafar-lo i un forat per deixar-lo.",
        "k1": "Mou-ne 1", "k2": "Mou-ne 2", "nou": "Una altra", "torna": "Torna a començar", "rsol": "Mostra la solució",
        "cr_per": "Com es fan", "cr_per_l": [
            "Cada xifra té 7 forats, com en un rellotge digital. Un llumí pot passar d'un forat a un altre de la mateixa xifra (el 6 es converteix en 0 o en 9) o a una altra xifra o al signe (el + es converteix en −).",
            "Els reptes es fabriquen sols: es parteix d'una igualtat certa, es mouen llumins a l'atzar fins a tenir-ne una de falsa en què tot es llegeix bé, i es comprova que no s'arregla amb menys moviments.",
            "Hi pot haver més d'una solució: qualsevol que deixi la igualtat certa val.",
            "Un bon truc: compta quants llumins té cada número. L'1 en té 2, el 7 en té 3, el 4 en té 4, el 2, el 3 i el 5 en tenen 5, el 0, el 6 i el 9 en tenen 6 i el 8 en té 7.",
        ],
        "mg": "Quadrats màgics", "mg_sub": "el 15 del Lo Shu, el 34 de Dürer i el 33 de la Sagrada Família",
        "mg_desc": "Col·loca de l'1 al 9 perquè tot sumi 15, construeix quadrats grans amb el mètode siamès i busca les sumes amagades dels quadrats de Dürer i de la Sagrada Família.",
        "mg_p": "Tria un quadrat. El de 3 × 3, omple'l tu.",
        "lo": "3 × 3", "si": "Mètode siamès", "du": "Dürer", "sf": "Sagrada Família", "mbuida": "Buida", "ant": "Anterior", "seg": "Grup següent",
        "mg_per": "Una mica d'història", "mg_per_l": [
            "Segons la llegenda xinesa, el quadrat de 3 × 3 (Lo Shu) va aparèixer dibuixat a la closca d'una tortuga que va sortir del riu Luo. És l'únic de 3 × 3, llevat de girs i simetries: el 5 sempre al centre.",
            "La constant d'un quadrat n × n amb els nombres de l'1 al n² és n(n² + 1)/2: 15, 34, 65, 111…",
            "El mètode siamès el va portar a Europa Simon de La Loubère el 1693, d'un viatge a Siam (l'actual Tailàndia). Funciona per a qualsevol n senar.",
            "Hi ha 880 quadrats màgics de 4 × 4 (Bernard Frénicle de Bessy, 1693). El de Dürer suma 34 de moltíssimes maneres, i a la fila de baix s'hi llegeix 1514, l'any del gravat.",
            "El de Subirachs no és «normal»: repeteix nombres perquè la constant sigui 33. Hi ha 310 grups de caselles de qualsevol mida que sumen 33.",
        ],
        "pd": "El quadrat que falta", "pd_sub": "les peces són les mateixes, però apareix un forat",
        "pd_desc": "Quatre peces formen un triangle. Es recol·loquen i sobra un quadradet. D'on surt? I un quadrat de 64 que es converteix en un rectangle de 65.",
        "pd_p": "Prem «Canvia les peces» i busca on és el truc.",
        "cu": "Triangle de Curry", "fi": "64 = 65", "canvia": "Canvia les peces", "recta": "Dibuixa la recta de veritat",
        "pd_per": "On és el truc", "pd_per_l": [
            "Cap de les dues figures no és un triangle: els dos triangles de colors tenen pendents 3/8 i 2/5, molt semblants però diferents. La «hipotenusa» és una línia trencada que no es veu a primer cop d'ull.",
            "Entre les dues posicions hi ha un paral·lelogram finíssim d'àrea 1: just el quadradet que «desapareix».",
            "Paul Curry, un mag afeccionat de Nova York, el va presentar el 1953.",
            "El de 64 = 65 fa servir nombres de Fibonacci (3, 5, 8, 13…). La identitat de Cassini diu que el quadrat d'un es diferencia en 1 del producte dels seus veïns. Per això funciona amb 5, 8 i 13, i amb qualsevol trio seguit.",
        ],
    },
    "en": {
        "sec": "Puzzles",
        "qz": "The 15 puzzle", "qz_sub": "sliding tiles and a parity that never changes",
        "qz_desc": "Put the tiles in order by sliding them. Half of all positions cannot be solved, and a parity count tells you before you start.",
        "qz_p": "Slide the tiles until they are in order. Watch the parity: it tells you whether it can be done before you try.",
        "barreja": "Shuffle", "loyd": "Loyd's trap",
        "qz_per": "Why half cannot be solved", "qz_per_l": [
            "Each move swaps the gap with a tile: it changes the parity of the permutation (even ↔ odd) and, at the same time, the distance from the gap to its corner goes up or down by 1. The sum of the two parities never changes.",
            "In the solved position both are even. If the sum is odd in a position, there is no way to reach the solved one. That is why swapping 14 and 15 makes it impossible: it is a single swap of two tiles, with the gap in place.",
            "W. W. Johnson and W. E. Story proved it in 1879. Exactly half the positions are solvable: 16!/2, about 10.5 trillion.",
            "The puzzle was a craze in 1880. Sam Loyd claimed he had invented it (he had not: Noyes Chapman did) and offered a prize for solving the 14–15 position, knowing nobody would ever claim it.",
            "Today we know that any solvable position can be solved in 80 moves or fewer. The 3 × 3 version has 181,440 solvable positions and none needs more than 31.",
        ],
        "rc": "The wolf, the goat and the cabbage", "rc_sub": "crossing the river and the graph of states",
        "rc_desc": "A boatman must cross with a wolf, a goat and a cabbage, and the boat holds only one of them. Below, every possible state as a graph.",
        "rc_p": "Get all three to the other bank without leaving the wolf alone with the goat or the goat alone with the cabbage.",
        "creua": "Cross", "desfes": "Undo", "reinicia": "Start again", "solucio": "Show the solution",
        "rc_per": "The puzzle and its graph", "rc_per_l": [
            "It appears in a book of problems for students attributed to Alcuin of York, around the year 800. It is more than 1,200 years old.",
            "Each state says which bank everyone is on: 2⁴ = 16 possibilities. Six are dangerous (the boatman is away and someone eats someone), so 10 remain.",
            "Two states are joined if one crossing takes you from one to the other. The puzzle is to find a path in that graph, and the shortest one has 7 crossings.",
            "There are exactly two solutions with 7 crossings: on the third trip you can take the wolf or the cabbage. The key is that the goat has to go back once.",
        ],
        "gr": "The water jugs", "gr_sub": "measuring litres with the greatest common divisor",
        "gr_desc": "With a 3-litre jug and a 5-litre jug, with no marks, how do you measure 4 litres? Fill, empty and pour. And find out when it is impossible.",
        "gr_p": "Choose a challenge and get the exact amount in one of the two jugs.",
        "oa": "Fill A", "ob": "Fill B", "va": "Empty A", "vb": "Empty B", "ab": "A → B", "ba": "B → A", "gsol": "Shortest solution",
        "gr_per": "Which amounts can be measured", "gr_per_l": [
            "Anything you can have in a jug has the form ax + by, with x and y whole numbers (positive or negative): filling adds, emptying subtracts.",
            "Bézout's identity says that the numbers of that form are exactly the multiples of the greatest common divisor of a and b. With 6 and 9 (gcd 3), you will never get 4 litres.",
            "If the gcd is 1, any whole amount up to the big jug can be measured. A trick that always works: fill the small one, pour it into the big one and, when the big one is full, empty it.",
            "The shortest solution is found as on a map: from (0, 0), every state one step away is tried, then two steps… The first one with the target amount is the nearest.",
            "Niccolò Tartaglia already posed in the 16th century how to split 8 litres into two equal parts with jugs of 5 and 3.",
        ],
        "rn": "The eight queens", "rn_sub": "placing them without attacks, and backtracking",
        "rn_desc": "Place eight queens on a chessboard so that none attacks another. There are 92 ways. And watch how a computer finds them by trying and going back.",
        "rn_p": "Place the queens yourself or watch the algorithm search for them, step by step.",
        "juga": "Play", "busca": "Backtracking", "pas": "Step", "anima": "Animate", "vel": "Speed", "buida": "Clear the board",
        "rn_per": "The problem", "rn_per_l": [
            "The chess composer Max Bezzel posed it in 1848. In 1850 Franz Nauck gave all 92 solutions, and Gauss was interested too.",
            "If solutions that are rotations or reflections of another are not counted as different, 12 essentially different ones remain.",
            "Backtracking places one queen per row. If a row has no free column, it goes back to the previous row and moves that queen. It is the same idea computers use to solve sudokus.",
            "With n queens on an n × n board there is a solution for every n except 2 and 3. For n = 4 there are 2; for n = 6, only 4; for n = 7, 40.",
        ],
        "cv": "The knight's tour", "cv_sub": "covering the whole board, and Warnsdorff's rule",
        "cv_desc": "Make the chess knight visit every square exactly once. If you get stuck, Warnsdorff's rule finishes it for you.",
        "cv_p": "Choose where the knight starts and jump from square to square without repeating any.",
        "pistes": "Warnsdorff hints", "warns": "Finish with Warnsdorff",
        "cv_per": "Tours and the rule", "cv_per_l": [
            "It is one of the oldest chess problems: it appears in Arabic and Indian texts more than a thousand years old. Euler studied it in 1759.",
            "H. C. von Warnsdorff's rule (1823): always jump to the square with the fewest onward jumps. The awkward squares are visited early and are not left stranded. The hints show that number on each square.",
            "The knight changes colour on every jump. On an odd board, like the 5 × 5, one colour has one more square, so you must start on that colour and the tour cannot be closed.",
            "On the 8 × 8 board there are about 13 trillion closed tours (Brendan McKay counted them in 1997).",
        ],
        "mn": "The twelve coins", "mn_sub": "finding the fake with three weighings",
        "mn_desc": "One of twelve coins is fake: it is heavier or lighter. With three weighings on a two-pan balance, find out which one it is and how it weighs.",
        "mn_p": "Put coins on the pans and weigh. Careful: the balance does not decide which coin is fake until the end, so only a sure-fire strategy works.",
        "m12": "12 coins · 3 weighings", "m9": "9 coins · 2 weighings (heavier)", "pesa": "Weigh", "treu": "Take the coins off", "veure": "Show how many possibilities are left", "pmes": "Heavier", "pmenys": "Lighter",
        "mn_per": "A strategy", "mn_per_l": [
            "There are 24 possibilities (12 coins × heavier or lighter) and each weighing has 3 outcomes: with 3 weighings, 3 · 3 · 3 = 27 cases. That is only just enough, so each weighing must split the possibilities into three nearly equal groups.",
            "First: 1 2 3 4 against 5 6 7 8. If they balance, the fake is among 9 to 12 (8 possibilities). If not, it is among 1 to 8 and you know which way it would tip (also 8).",
            "If they balanced: 9 10 11 against 1 2 3 (genuine). If they balance again, it is 12 and the last weighing tells you whether it is heavier or lighter. If not, it is among 9, 10 and 11 and you know whether it is heavier or lighter: weigh 9 against 10.",
            "If the left side went down: 1 2 5 against 3 6 9. Each outcome leaves 3 cases or fewer, and the third weighing separates them. Try it on the balance.",
            "With n weighings you can solve up to (3ⁿ − 3)/2 coins: 12 with 3 weighings and 39 with 4 (Freeman Dyson, 1946).",
        ],
        "cs": "The three utilities", "cs_sub": "joining without crossings: impossible on the plane, possible on a torus",
        "cs_desc": "Connect each of three houses to water, power and gas without any lines crossing. On paper it cannot be done. On a doughnut, it can.",
        "cs_p": "Draw the nine connections with no crossings. First on the plane, then on the torus.",
        "pla": "Plane", "tor": "Torus", "cdesfes": "Delete the last", "esborra": "Delete all", "csol": "Show a solution",
        "cs_per": "Why it cannot be done on the plane", "cs_per_l": [
            "It is the graph K₃,₃: two groups of three points, with every point in one group joined to all three in the other. Henry Dudeney made it popular as a puzzle in the early 20th century.",
            "If it could be drawn on the plane, Euler's formula (V − E + F = 2) would give 6 − 9 + F = 2, so F = 5 regions.",
            "But every region has at least 4 sides, because a closed path must alternate houses and utilities. Each line borders two regions, so 2 · 9 ≥ 4 · 5, that is, 18 ≥ 20. False: it cannot be done.",
            "Kazimierz Kuratowski proved in 1930 that a graph can be drawn on the plane without crossings if and only if it does not contain, deep down, either K₃,₃ or K₅.",
            "On a torus the formula is V − E + F = 0 and the count no longer forbids it: it can be done on a mug with a handle.",
        ],
        "cr": "Matchsticks", "cr_sub": "move one or two and fix the equation",
        "cr_desc": "A sum made of matchsticks, like the digits on a digital clock, that is false. Move one match, or two, to make it true.",
        "cr_p": "Tap a match to pick it up and a gap to put it down.",
        "k1": "Move 1", "k2": "Move 2", "nou": "Another", "torna": "Start again", "rsol": "Show the solution",
        "cr_per": "How they are made", "cr_per_l": [
            "Each digit has 7 slots, as on a digital clock. A match can go from one slot to another in the same digit (6 turns into 0 or 9), to another digit or to the sign (+ turns into −).",
            "The challenges make themselves: starting from a true equation, matches are moved at random until there is a false one where everything can still be read, and it is checked that it cannot be fixed with fewer moves.",
            "There may be more than one solution: any that makes the equation true counts.",
            "A good trick: count how many matches each digit has. 1 has 2, 7 has 3, 4 has 4, 2, 3 and 5 have 5, 0, 6 and 9 have 6 and 8 has 7.",
        ],
        "mg": "Magic squares", "mg_sub": "the 15 of the Lo Shu, Dürer's 34 and the Sagrada Família's 33",
        "mg_desc": "Place 1 to 9 so that everything adds up to 15, build large squares with the Siamese method and find the hidden sums in Dürer's square and the Sagrada Família's.",
        "mg_p": "Choose a square. Fill in the 3 × 3 one yourself.",
        "lo": "3 × 3", "si": "Siamese method", "du": "Dürer", "sf": "Sagrada Família", "mbuida": "Clear", "ant": "Previous", "seg": "Next group",
        "mg_per": "A little history", "mg_per_l": [
            "According to Chinese legend, the 3 × 3 square (Lo Shu) appeared drawn on the shell of a turtle that came out of the river Luo. It is the only 3 × 3 one, apart from rotations and reflections: 5 is always in the middle.",
            "The constant of an n × n square with the numbers 1 to n² is n(n² + 1)/2: 15, 34, 65, 111…",
            "Simon de La Loubère brought the Siamese method to Europe in 1693, from a journey to Siam (now Thailand). It works for any odd n.",
            "There are 880 magic squares of order 4 (Bernard Frénicle de Bessy, 1693). Dürer's adds up to 34 in a great many ways, and the bottom row reads 1514, the year of the engraving.",
            "Subirachs's is not a “normal” one: it repeats numbers so that the constant is 33. There are 310 groups of squares of any size that add up to 33.",
        ],
        "pd": "The missing square", "pd_sub": "the same pieces, but a hole appears",
        "pd_desc": "Four pieces make a triangle. They are rearranged and one little square is left over. Where does it come from? And a square of 64 that turns into a rectangle of 65.",
        "pd_p": "Press “Switch the pieces” and look for the trick.",
        "cu": "Curry's triangle", "fi": "64 = 65", "canvia": "Switch the pieces", "recta": "Draw the true straight line",
        "pd_per": "Where the trick is", "pd_per_l": [
            "Neither figure is a triangle: the two coloured triangles have slopes 3/8 and 2/5, very close but not equal. The “hypotenuse” is a bent line that the eye does not notice.",
            "Between the two positions there is a very thin parallelogram of area 1: exactly the little square that “disappears”.",
            "Paul Curry, an amateur magician from New York, presented it in 1953.",
            "The 64 = 65 one uses Fibonacci numbers (3, 5, 8, 13…). Cassini's identity says that the square of one differs by 1 from the product of its neighbours. That is why it works with 5, 8 and 13, and with any three in a row.",
        ],
    },
}


def _pag8(lang, slug, k, cos, js):
    v = V8[lang]
    return pagina(lang, f"/docencia/juegos/{slug}/", v[k], v[k + "_desc"], migues(lang), cos,
                  extra_head=f'<script defer src="/assets/js/{js}.js?v={V}"></script>\n')


def quinze(lang):
    v = V8[lang]
    cos = capcalera(lang, v["qz"], v["qz_p"]) + f"""
    <div id="quinze" class="jc-app qz">
      <div class="dn-eines">
        {seg("data-n", [(3, "3 × 3"), (4, "4 × 4")], v["qz"])}
        <span class="dn-espai"></span>
        <button type="button" class="btn btn-secondary" id="qz-loyd">{v["loyd"]}</button>
        <button type="button" class="btn dn-primari" id="qz-barreja">{v["barreja"]}</button>
      </div>
      <canvas class="jc-cv qz-cv" id="qz-cv"></canvas>
      <p class="kb-msg" id="qz-msg" role="status"></p>
      <dl class="gl-dades" id="qz-dades"></dl>
    </div>
""" + plec(v["qz_per"], v["qz_per_l"])
    return _pag8(lang, "puzzle-15", "qz", cos, "quinze")


def riu(lang):
    v = V8[lang]
    cos = capcalera(lang, v["rc"], v["rc_p"]) + f"""
    <div id="riu" class="jc-app rc">
      <div class="rc-escena">
        <div class="rc-riba" id="rc-e"></div>
        <div class="rc-riu"><div class="rc-barca" id="rc-barca"></div></div>
        <div class="rc-riba" id="rc-d"></div>
      </div>
      <div class="dn-accions">
        <button type="button" class="btn dn-primari" id="rc-creua">{v["creua"]}</button>
        <button type="button" class="btn btn-secondary" id="rc-desfes">{v["desfes"]}</button>
        <button type="button" class="btn btn-secondary" id="rc-reinicia">{v["reinicia"]}</button>
        <button type="button" class="btn btn-secondary" id="rc-solucio">{v["solucio"]}</button>
      </div>
      <p class="kb-msg" id="rc-msg" role="status"></p>
      <dl class="gl-dades" id="rc-dades"></dl>
      <p class="qc-estat" id="rc-graf-t"></p>
      <canvas class="jc-cv" id="rc-cv"></canvas>
    </div>
""" + plec(v["rc_per"], v["rc_per_l"])
    return _pag8(lang, "lobo-cabra-col", "rc", cos, "riu")


def gerres(lang):
    v = V8[lang]
    reptes = [(i, f"{a} · {b} → {t}") for i, (a, b, t) in enumerate(((3, 5, 4), (5, 7, 6), (4, 9, 6), (7, 11, 2), (6, 9, 4)))]
    ops = "".join(f'<button type="button" class="btn btn-secondary" data-op="{o}">{v[k]}</button>' for o, k in (("oa", "oa"), ("ob", "ob"), ("ba", "va"), ("bb", "vb"), ("ab", "ab"), ("ba2", "ba")))
    cos = capcalera(lang, v["gr"], v["gr_p"]) + f"""
    <div id="gerres" class="jc-app gr">
      <div class="dn-eines">
        {seg("data-r", reptes, v["gr"])}
      </div>
      <canvas class="jc-cv" id="gr-cv"></canvas>
      <div class="dn-accions gr-ops">{ops}</div>
      <div class="dn-accions">
        <button type="button" class="btn btn-secondary" id="gr-reinicia">{v["reinicia"]}</button>
        <button type="button" class="btn dn-primari" id="gr-sol">{v["gsol"]}</button>
      </div>
      <p class="kb-msg" id="gr-msg" role="status"></p>
      <dl class="gl-dades" id="gr-dades"></dl>
    </div>
""" + plec(v["gr_per"], v["gr_per_l"])
    return _pag8(lang, "jarras", "gr", cos, "gerres")


def reines(lang):
    v = V8[lang]
    cos = capcalera(lang, v["rn"], v["rn_p"]) + f"""
    <div id="reines" class="jc-app rn" data-tab="juga">
      <div class="dn-eines">
        {seg("data-tab", [("juga", v["juga"]), ("busca", v["busca"])], v["rn"])}
        {seg("data-n", [(n, f"{n} × {n}") for n in (4, 5, 6, 7, 8)], v["rn"])}
      </div>
      <div class="dn-eines rn-bt">
        <label class="dn-camp">{v["vel"]} <input type="range" id="rn-vel" min="1" max="5" value="3"></label>
        <span class="dn-espai"></span>
        <button type="button" class="btn btn-secondary" id="rn-pas">{v["pas"]}</button>
        <button type="button" class="btn dn-primari" id="rn-juga">{v["anima"]}</button>
      </div>
      <canvas class="jc-cv rn-cv" id="rn-cv"></canvas>
      <p class="kb-msg" id="rn-msg" role="status"></p>
      <dl class="gl-dades" id="rn-dades"></dl>
      <div class="dn-accions"><button type="button" class="btn btn-secondary" id="rn-buida">{v["buida"]}</button></div>
    </div>
""" + plec(v["rn_per"], v["rn_per_l"])
    return _pag8(lang, "ocho-reinas", "rn", cos, "reines")


def cavall(lang):
    v = V8[lang]
    cos = capcalera(lang, v["cv"], v["cv_p"]) + f"""
    <div id="cavall" class="jc-app cvl">
      <div class="dn-eines">
        {seg("data-n", [(n, f"{n} × {n}") for n in (5, 6, 7, 8)], v["cv"])}
        <label class="dn-camp"><input type="checkbox" id="cv-pistes"> {v["pistes"]}</label>
      </div>
      <canvas class="jc-cv rn-cv" id="cv-cv"></canvas>
      <p class="kb-msg" id="cv-msg" role="status"></p>
      <dl class="gl-dades" id="cv-dades"></dl>
      <div class="dn-accions">
        <button type="button" class="btn btn-secondary" id="cv-desfes">{v["desfes"]}</button>
        <button type="button" class="btn btn-secondary" id="cv-reinicia">{v["reinicia"]}</button>
        <button type="button" class="btn dn-primari" id="cv-warns">{v["warns"]}</button>
      </div>
    </div>
""" + plec(v["cv_per"], v["cv_per_l"])
    return _pag8(lang, "salto-caballo", "cv", cos, "cavall")


def monedes(lang):
    v = V8[lang]
    cos = capcalera(lang, v["mn"], v["mn_p"]) + f"""
    <div id="monedes" class="jc-app mn">
      <div class="dn-eines">
        {seg("data-m", [(12, v["m12"]), (9, v["m9"])], v["mn"])}
        <label class="dn-camp"><input type="checkbox" id="mn-veure"> {v["veure"]}</label>
      </div>
      <canvas class="jc-cv" id="mn-cv"></canvas>
      <div class="mn-monedes" id="mn-monedes"></div>
      <div class="dn-accions">
        <button type="button" class="btn dn-primari" id="mn-pesa">{v["pesa"]}</button>
        <button type="button" class="btn btn-secondary" id="mn-treu">{v["treu"]}</button>
        <button type="button" class="btn btn-secondary" id="mn-reinicia">{v["reinicia"]}</button>
      </div>
      <div class="dn-accions" id="mn-signe" hidden>
        <button type="button" class="btn dn-primari" id="mn-mes">{v["pmes"]}</button>
        <button type="button" class="btn dn-primari" id="mn-menys">{v["pmenys"]}</button>
      </div>
      <p class="kb-msg" id="mn-msg" role="status"></p>
      <dl class="gl-dades" id="mn-dades"></dl>
      <ol class="mn-hist" id="mn-hist"></ol>
    </div>
""" + plec(v["mn_per"], v["mn_per_l"])
    return _pag8(lang, "doce-monedas", "mn", cos, "monedes")


def cases(lang):
    v = V8[lang]
    cos = capcalera(lang, v["cs"], v["cs_p"]) + f"""
    <div id="cases" class="jc-app cs" data-tab="pla">
      <div class="dn-eines">
        {seg("data-tab", [("pla", v["pla"]), ("tor", v["tor"])], v["cs"])}
        <span class="dn-espai"></span>
        <button type="button" class="btn btn-secondary" id="cs-desfes">{v["cdesfes"]}</button>
        <button type="button" class="btn btn-secondary" id="cs-esborra">{v["esborra"]}</button>
        <button type="button" class="btn dn-primari" id="cs-sol">{v["csol"]}</button>
      </div>
      <canvas class="jc-cv jc-mou" id="cs-cv"></canvas>
      <p class="kb-msg" id="cs-msg" role="status"></p>
      <dl class="gl-dades" id="cs-dades"></dl>
    </div>
""" + plec(v["cs_per"], v["cs_per_l"])
    return _pag8(lang, "tres-casas", "cs", cos, "cases")


def cerilles(lang):
    v = V8[lang]
    cos = capcalera(lang, v["cr"], v["cr_p"]) + f"""
    <div id="cerilles" class="jc-app crl">
      <div class="dn-eines">
        {seg("data-k", [(1, v["k1"]), (2, v["k2"])], v["cr"])}
        <span class="dn-espai"></span>
        <button type="button" class="btn dn-primari" id="cr-nou">{v["nou"]}</button>
      </div>
      <canvas class="jc-cv" id="cr-cv"></canvas>
      <p class="kb-msg" id="cr-msg" role="status"></p>
      <dl class="gl-dades" id="cr-dades"></dl>
      <div class="dn-accions">
        <button type="button" class="btn btn-secondary" id="cr-reinicia">{v["torna"]}</button>
        <button type="button" class="btn btn-secondary" id="cr-sol">{v["rsol"]}</button>
      </div>
    </div>
""" + plec(v["cr_per"], v["cr_per_l"])
    return _pag8(lang, "cerillas", "cr", cos, "cerilles")


def magics(lang):
    v = V8[lang]
    tecles = "".join(f'<button type="button" data-v="{n}">{n}</button>' for n in range(1, 10)) + '<button type="button" data-v="0">×</button>'
    cos = capcalera(lang, v["mg"], v["mg_p"]) + f"""
    <div id="magics" class="jc-app mg" data-tab="lo">
      <div class="dn-eines">
        {seg("data-tab", [(k, v[k]) for k in ("lo", "si", "du", "sf")], v["mg"])}
      </div>
      <div class="mg-lo-v">
        <div class="mg-g" id="mg-lo"></div>
        <div class="mg-teclat" id="mg-teclat">{tecles}</div>
        <div class="mg-sumes" id="mg-sumes"></div>
        <p class="kb-msg" id="mg-msg" role="status"></p>
        <div class="dn-accions"><button type="button" class="btn btn-secondary" id="mg-buida">{v["mbuida"]}</button></div>
      </div>
      <div class="mg-si-v">
        <div class="dn-eines">
          {seg("data-n", [(n, f"{n} × {n}") for n in (3, 5, 7)], v["si"])}
          <span class="dn-espai"></span>
          <button type="button" class="btn btn-secondary" id="mg-si-pas">{V8[lang]["pas"]}</button>
          <button type="button" class="btn dn-primari" id="mg-si-juga">{V8[lang]["anima"]}</button>
        </div>
        <div class="mg-g" id="mg-si"></div>
        <p class="kb-msg" id="mg-si-msg" role="status"></p>
        <dl class="gl-dades" id="mg-si-dades"></dl>
      </div>
      <div class="mg-q-v">
        <p class="qc-estat" id="mg-q-txt"></p>
        <div class="mg-g" id="mg-q"></div>
        <p class="kb-msg ok" id="mg-q-msg" role="status"></p>
        <div class="dn-accions">
          <button type="button" class="btn btn-secondary" id="mg-q-ant">{v["ant"]}</button>
          <button type="button" class="btn dn-primari" id="mg-q-seg">{v["seg"]}</button>
        </div>
        <dl class="gl-dades" id="mg-q-dades"></dl>
      </div>
    </div>
""" + plec(v["mg_per"], v["mg_per_l"])
    return _pag8(lang, "cuadrados-magicos", "mg", cos, "magics")


def perdut(lang):
    v = V8[lang]
    cos = capcalera(lang, v["pd"], v["pd_p"]) + f"""
    <div id="perdut" class="jc-app pd" data-tab="cu">
      <div class="dn-eines">
        {seg("data-tab", [("cu", v["cu"]), ("fi", v["fi"])], v["pd"])}
        <span class="pd-f">{seg("data-f", [(5, "2 · 3 · 5"), (8, "3 · 5 · 8"), (13, "5 · 8 · 13")], v["fi"])}</span>
      </div>
      <div class="dn-eines">
        <label class="dn-camp"><input type="checkbox" id="pd-recta"> {v["recta"]}</label>
        <span class="dn-espai"></span>
        <button type="button" class="btn dn-primari" id="pd-canvia">{v["canvia"]}</button>
      </div>
      <canvas class="jc-cv" id="pd-cv"></canvas>
      <p class="kb-msg" id="pd-msg" role="status"></p>
      <dl class="gl-dades" id="pd-dades"></dl>
    </div>
""" + plec(v["pd_per"], v["pd_per_l"])
    return _pag8(lang, "cuadrado-perdido", "pd", cos, "perdut")


NOUS8 = (("puzzle-15", quinze), ("lobo-cabra-col", riu), ("jarras", gerres), ("ocho-reinas", reines), ("salto-caballo", cavall),
         ("doce-monedas", monedes), ("tres-casas", cases), ("cerillas", cerilles), ("cuadrados-magicos", magics), ("cuadrado-perdido", perdut))



# ─── Tanda 4 del catàleg, «Números y azar» (l'Àlex, 16/12/2026: «Subelo y sigue»).
V9 = {
    "es": {
        "sec": "Números y azar",
        "pi": "π de muchas maneras", "pi_sub": "puntos al azar, polígonos y series",
        "pi_desc": "Tres caminos hacia π: lanzar puntos al azar en un cuadrado, encerrar el círculo entre polígonos como Arquímedes y sumar series infinitas.",
        "pi_p": "Lanza puntos al azar, aumenta los lados de los polígonos o suma términos de una serie, y mira cuántas cifras de π consigues.",
        "mc": "Al azar", "arq": "Arquímedes", "ser": "Series", "pluja": "Lluvia de puntos", "buida": "Vaciar", "costats": "Lados", "termes": "Términos",
        "pi_per": "Tres maneras de atrapar π", "pi_per_l": [
            "Al azar: la probabilidad de que un punto del cuadrado caiga dentro del cuarto de círculo es su área, π/4. Es un método de Montecarlo: el error baja como 1/√N, así que es muy lento.",
            "Arquímedes, en el siglo III a. C., dibujó polígonos de 96 lados por dentro y por fuera del círculo y obtuvo 3 + 10/71 < π < 3 + 1/7, es decir, 3,1408 < π < 3,1429.",
            "La serie π/4 = 1 − 1/3 + 1/5 − 1/7 + … lleva el nombre de Leibniz, pero en la India ya la conocían Madhava y su escuela, en Kerala, siglos antes. Es bonita y lentísima.",
            "John Wallis encontró en 1655 un producto infinito: π/2 = (2·2)/(1·3) · (4·4)/(3·5) · (6·6)/(5·7) · … La serie de Nilakantha (siglo XV), 3 + 4/(2·3·4) − 4/(4·5·6) + …, va mucho más deprisa.",
        ],
        "au": "El número áureo", "au_sub": "girasoles, Fibonacci y φ",
        "au_desc": "Coloca semillas girando siempre el mismo ángulo: con 137,5° sale un girasol perfecto. Y los rectángulos de Fibonacci, cuyos cocientes se acercan a φ ≈ 1,618.",
        "au_p": "Cambia el ángulo entre semillas y mira cuándo se llena el girasol. En la otra pestaña, junta cuadrados de Fibonacci y dibuja su espiral.",
        "gs": "Girasol", "fi": "Fibonacci", "angle": "Ángulo", "aureo": "Áureo", "quad": "Cuadrados", "quoc": "Cociente",
        "au_per": "Por qué 137,5°", "au_per_l": [
            "El número áureo es φ = (1 + √5)/2 ≈ 1,618. Si cada semilla gira 1/φ de vuelta respecto a la anterior (o, lo que es lo mismo, 360° · (1 − 1/φ) ≈ 137,508°), nunca se alinean.",
            "Con un ángulo que es una fracción sencilla de vuelta, como 2/5 (144°) o 3/8 (135°), las semillas forman rayos rectos y dejan huecos. φ es el número «más irracional»: su fracción continua es 1 + 1/(1 + 1/(1 + …)) y es el que peor se aproxima con fracciones.",
            "Por eso en un girasol se cuentan espirales en dos sentidos, y suelen ser dos números de Fibonacci seguidos: 34 y 55, o 55 y 89. El modelo del dibujo (radio proporcional a √n) es el de Helmut Vogel, de 1979.",
            "En la sucesión de Fibonacci (1, 1, 2, 3, 5, 8, 13…) cada número es la suma de los dos anteriores, y el cociente entre dos seguidos se acerca a φ: 13/8 = 1,625; 21/13 ≈ 1,615.",
            "Ojo con los mitos: muchas de las apariciones que se atribuyen a φ (en el Partenón, en la Mona Lisa o en el cuerpo humano) no aguantan una medición cuidadosa.",
        ],
        "pc": "El triángulo de Pascal", "pc_sub": "caminos, Sierpinski y Fibonacci escondidos",
        "pc_desc": "Cada número es la suma de los dos de encima. Coloréalo según el resto al dividir y aparece el triángulo de Sierpinski; suma sus diagonales y salen los números de Fibonacci.",
        "pc_p": "Toca un número para ver los caminos que llegan a él. Colorea según el resto al dividir entre 2, 3, 5 o 7, o busca a Fibonacci en las diagonales.",
        "files": "Filas", "color": "Colorear por el resto", "cap": "Nada", "pfib": "Diagonales de Fibonacci",
        "pc_per": "Lo que esconde", "pc_per_l": [
            "El número de la fila n y la posición k es el número combinatorio C(n, k): las maneras de elegir k cosas entre n, y también los caminos que bajan desde arriba hasta él.",
            "La fila n suma 2ⁿ, y los números de la fila n son los coeficientes de (a + b)ⁿ: por ejemplo, (a + b)³ = a³ + 3a²b + 3ab² + b³.",
            "Si se pintan los números impares, aparece el triángulo de Sierpinski, un fractal. Con otros restos salen dibujos parecidos con más agujeros.",
            "Las diagonales poco inclinadas suman los números de Fibonacci: 1, 1, 2, 3, 5, 8, 13…",
            "En China se conoce como triángulo de Yang Hui (siglo XIII) y en Irán, de Jayam. Blaise Pascal le dedicó un tratado en 1654, publicado en 1665.",
        ],
        "kp": "La constante de Kaprekar", "kp_sub": "el número 6174 al que siempre se llega",
        "kp_desc": "Ordena las cifras de un número de mayor a menor y de menor a mayor y réstalos. Repite. Con cuatro cifras siempre acabas en 6174, en siete pasos como mucho.",
        "kp_p": "Escribe un número de cuatro cifras (que no sean todas iguales) y mira cómo llega a 6174.",
        "xifres": "Cifras", "atzar": "Al azar",
        "kp_per": "La curiosidad", "kp_per_l": [
            "La encontró D. R. Kaprekar, un profesor de matemáticas de la India, en 1949.",
            "Los ceros cuentan: de 1000 sale 1000 − 0001 = 0999, luego 9990 − 0999 = 8991, y sigue hasta 6174.",
            "Con cuatro cifras, ningún número necesita más de 7 pasos. Con tres cifras pasa lo mismo con 495, en 6 pasos como mucho.",
            "Con 2 o 5 cifras no hay ningún número fijo: el proceso cae en ciclos. Con 6 cifras hay dos, 549945 y 631764.",
        ],
        "tr": "Trucos con cifras", "tr_sub": "1089, las cartas que adivinan y 142857",
        "tr_desc": "Tres trucos de magia que son matemáticas: el 1089 que siempre sale, unas cartas que adivinan un número del 1 al 63 y el número 142857, que gira al multiplicarlo.",
        "tr_p": "Prueba los tres trucos y después abre la explicación.",
        "mil": "1089", "car": "Las cartas", "rot": "142857", "n3": "Tu número", "revela": "Adivinar", "torna": "Otra vez", "mult": "Multiplicar por",
        "tr_per": "Cómo funcionan", "tr_per_l": [
            "1089: si el número es abc con a > c, al restar cba queda 99 · (a − c), que siempre es 198, 297, 396, 495, 594, 693, 792 u 891. Todos cumplen que el número más su vuelta da 1089.",
            "Las cartas: cada carta tiene los números que usan una potencia de 2 (1, 2, 4, 8, 16, 32) al escribirlos en binario. Sumando el primer número de cada carta elegida, sale el tuyo. El 45 está en las cartas del 32, el 8, el 4 y el 1.",
            "142857 es el periodo de 1/7 = 0,142857142857… Al multiplicarlo por 2, 3, 4, 5 o 6 salen las mismas cifras rotadas, porque 2/7, 3/7… tienen el mismo periodo empezando en otro sitio. Por 7 da 999999.",
        ],
        "gn": "Números enormes", "gn_sub": "el ajedrez y los granos de trigo, y hasta el gúgol",
        "gn_desc": "Un grano de trigo en la primera casilla, dos en la segunda, cuatro en la tercera… Al llegar a la 64 no hay trigo en el mundo para pagarlo. Y una escalera de números enormes.",
        "gn_p": "Llena el tablero doblando los granos en cada casilla, o toca una casilla. Debajo, una escalera de números grandes.",
        "omple": "Llenar", "escala": "Escalera de números grandes",
        "gn_per": "Crecer doblando", "gn_per_l": [
            "La leyenda dice que el inventor del ajedrez pidió como premio un grano en la primera casilla y el doble en cada una de las siguientes. En total son 2⁶⁴ − 1 = 18 446 744 073 709 551 615 granos.",
            "Doblar 10 veces multiplica por 1024: más o menos por mil. Por eso 2⁶⁴ ≈ 16 · 10¹⁸.",
            "El gúgol (10¹⁰⁰) lo bautizó un niño de nueve años, sobrino del matemático Edward Kasner. Es mayor que el número de átomos del universo observable, unos 10⁸⁰.",
            "Hay 52! ≈ 8 · 10⁶⁷ maneras de ordenar una baraja de póquer: casi seguro que la que tienes en la mano después de barajar bien no ha existido nunca.",
            "Claude Shannon estimó en 10¹²⁰ el número de partidas de ajedrez distintas.",
        ],
        "bf": "La ley de Benford", "bf_sub": "por qué tantos números empiezan por 1",
        "bf_desc": "En muchas listas de números, casi un 30 % empiezan por 1 y menos de un 5 % por 9. Compruébalo con potencias de 2, Fibonacci, factoriales o tus propios números.",
        "bf_p": "Elige una lista de números y compara su primera cifra con la ley de Benford (los puntos rojos).",
        "p2": "Potencias de 2", "bfib": "Fibonacci", "fact": "Factoriales", "prod": "Productos al azar", "unif": "Al azar (1–999)", "tu": "Los tuyos",
        "tu_ph": "Pega aquí tus números: precios, poblaciones, distancias…", "quants": "Cuántos",
        "bf_per": "La ley", "bf_per_l": [
            "La probabilidad de que la primera cifra sea d es log₁₀(1 + 1/d): un 30,1 % para el 1, un 17,6 % para el 2… y un 4,6 % para el 9.",
            "Simon Newcomb se dio cuenta en 1881 de que las primeras páginas de las tablas de logaritmos estaban más gastadas. Frank Benford lo comprobó en 1938 con más de 20 000 números de listas muy distintas.",
            "Se cumple en datos que abarcan varios órdenes de magnitud y crecen multiplicando: poblaciones, precios, superficies de ríos. Si cambias de unidades (de euros a dólares), sigue cumpliéndose.",
            "No se cumple con números que están en un rango estrecho (alturas de personas, notas de un examen) ni con números asignados (teléfonos, códigos postales).",
            "En auditoría se usa para detectar cifras inventadas: las personas que se inventan números suelen repartir la primera cifra demasiado igual. Es una pista, no una prueba.",
        ],
        "by": "Falsos positivos", "by_sub": "el teorema de Bayes con mil personas",
        "by_desc": "Una prueba acierta el 90 % de las veces y das positivo. ¿Qué probabilidad hay de que estés enfermo? Con una enfermedad rara, mucho menos de lo que parece.",
        "by_p": "Cambia cuánta gente está enferma y lo buena que es la prueba. Cada punto es una persona de mil.",
        "prev": "Enfermos en la población", "sens": "Sensibilidad (detecta a los enfermos)", "espec": "Especificidad (descarta a los sanos)",
        "repeteix": "Repetir la prueba a los positivos", "reinicia": "Empezar de nuevo", "nomes": "Mirar solo los positivos",
        "by_per": "Por qué pasa", "by_per_l": [
            "Con 1000 personas y un 1 % de enfermos, hay 10 enfermos y 990 sanos. Una prueba con un 90 % de sensibilidad detecta 9 de los 10; con un 95 % de especificidad, se equivoca con un 5 % de los sanos: unos 50 falsos positivos.",
            "De los 59 positivos, solo 9 están enfermos: un 15 %. Lo que manda es lo rara que es la enfermedad, no solo lo buena que es la prueba. Es un error tan común que tiene nombre: falacia de la tasa base.",
            "El teorema de Bayes lo resume: P(enfermo | positivo) = P(positivo | enfermo) · P(enfermo) / P(positivo). Lo publicaron en 1763, después de la muerte de Thomas Bayes.",
            "Repetir la prueba a los positivos ayuda mucho, siempre que los errores de la segunda prueba no dependan de los de la primera: los positivos ya son un grupo con muchos más enfermos.",
            "Contar personas, en vez de multiplicar porcentajes, hace el problema mucho más fácil de entender. Es lo que hace el dibujo.",
        ],
        "ef": "Los dados de Efron", "ef_sub": "cuatro dados en los que siempre hay uno mejor",
        "ef_desc": "A gana a B, B gana a C, C gana a D… y D gana a A, cada uno 2 de cada 3 veces. Elige tu dado y deja que el ordenador elija después: siempre tendrá uno mejor.",
        "ef_p": "Elige tu dado. El ordenador elige el suyo sabiendo el tuyo, y tiráis los dos: gana el número más alto.",
        "tira": "Tirar", "tira10": "10 tiradas", "tira1000": "1000 tiradas",
        "ef_per": "Ganar no es transitivo", "ef_per_l": [
            "Los inventó el estadístico Bradley Efron, de Stanford, en los años sesenta, y Martin Gardner los dio a conocer en 1970.",
            "A (4, 4, 4, 4, 0, 0) gana a B (todo treses) cuando saca 4: 2 de cada 3 veces. B gana a C (6, 6, 2, 2, 2, 2) cuando C saca 2: también 2/3. C gana a D (5, 5, 5, 1, 1, 1) 2/3 de las veces, y D gana a A, otra vez 2/3.",
            "Es como piedra, papel o tijera, pero con dados: «ser mejor que» no es transitivo cuando hay azar. Quien elige segundo siempre puede ganar a la larga.",
            "La tabla da todas las parejas: cada número cuenta cuántas de las 36 combinaciones gana el dado de la fila.",
        ],
        "cm": "Llenar el álbum de cromos", "cm_sub": "por qué los últimos cuestan tanto",
        "cm_desc": "¿Cuántos cromos hay que comprar para llenar un álbum de 50? Unos 225 de media, y casi la mitad se van en los últimos. Compra sobres o simula mil álbumes.",
        "cm_p": "Compra sobres de 5 cromos hasta llenar el álbum, o simula mil álbumes de golpe y mira cuánto cuesta cada uno.",
        "mida": "Cromos del álbum", "sobre": "Comprar un sobre", "cmple": "Llenar solo", "cnou": "Álbum nuevo", "csim": "Simular 1000 álbumes",
        "cm_per": "Las cuentas", "cm_per_l": [
            "Con n cromos distintos y todos igual de probables, cuando ya tienes k, cada cromo nuevo cuesta de media n/(n − k) compras. El primero sale a la primera; el último cuesta n.",
            "Sumando, hacen falta de media n · (1 + 1/2 + 1/3 + … + 1/n) cromos, que es más o menos n · (ln n + 0,577). Para 50 cromos son unos 225; para 500, unos 3400.",
            "La mitad del álbum se llena enseguida: con 50 cromos, los primeros 25 cuestan unos 34 cromos y los 25 últimos, unos 191.",
            "Este cálculo supone que todos los cromos salen igual de a menudo y que no se intercambian. Intercambiar repetidos con amigos lo abarata muchísimo.",
        ],
        "sc": "El problema de la secretaria", "sc_sub": "decidir sin volver atrás y la regla del 37 %",
        "sc_desc": "Ves los candidatos uno a uno y tienes que decidir en el momento, sin volver atrás. La mejor estrategia: dejar pasar el 37 % y quedarse con el primero que supere a todos.",
        "sc_p": "Juega: los candidatos llegan uno a uno y solo sabes si el que ves es mejor o peor que los anteriores. O mira qué estrategia funciona mejor.",
        "joc": "Jugar", "est": "Estrategia", "cands": "Candidatos", "contracta": "Contratar", "seg": "Siguiente", "nova": "Nueva partida", "salta": "Dejar pasar", "sim": "Simular 5000 veces",
        "sc_per": "La regla del 37 %", "sc_per_l": [
            "Martin Gardner lo popularizó en 1960. Las reglas: n candidatos en orden al azar, solo se sabe cómo es cada uno comparado con los anteriores, y hay que aceptar o rechazar en el momento.",
            "Estrategia: dejar pasar los r primeros sin elegir a ninguno, solo para mirar, y después quedarse con el primero que sea mejor que todos los vistos.",
            "La probabilidad de acertar es mayor cuando r es más o menos n/e, el 37 % de los candidatos, y entonces se acierta un 37 % de las veces (1/e ≈ 0,368). Lo sorprendente es que no baja aunque haya mil o un millón de candidatos.",
            "Si pasan demasiado pocos, no tienes con qué comparar; si pasan demasiados, lo más probable es que el mejor ya se haya ido.",
        ],
        "dh": "Cómo se reparten los escaños", "dh_sub": "D'Hondt, Sainte-Laguë y la paradoja de Condorcet",
        "dh_desc": "Los mismos votos pueden dar repartos distintos según el método. Compara D'Hondt con Sainte-Laguë y los restos mayores, con umbral. Y descubre cómo una votación puede hacer un ciclo.",
        "dh_p": "Cambia los votos de cinco partidos inventados, los escaños y el umbral, y compara los métodos. En la otra pestaña, ordena tres opciones y busca al ganador.",
        "rep": "Repartir escaños", "cond": "Condorcet", "escons": "Escaños", "llindar": "Umbral", "cap_u": "Sin umbral", "pre": "Ejemplos",
        "pa": "Uno grande", "pb": "Dos empatados", "pcc": "Muy desigual", "cic": "Ciclo", "tres": "Ganadores distintos", "clar": "Ganador claro",
        "dh_per": "Los métodos", "dh_per_l": [
            "D'Hondt (Victor D'Hondt, 1878, y antes Thomas Jefferson, 1792) divide los votos de cada partido entre 1, 2, 3… y reparte los escaños a los cocientes más grandes. Favorece un poco a los partidos grandes.",
            "En España se usa para el Congreso, provincia a provincia, con un umbral del 3 % de los votos de cada provincia. El reparto por provincias hace que el resultado sea menos proporcional que en el dibujo.",
            "Sainte-Laguë (André Sainte-Laguë, 1910) divide entre 1, 3, 5, 7… y es más proporcional. Se usa, por ejemplo, para el Bundestag alemán.",
            "Los restos mayores (Hamilton) dan a cada partido la parte entera de lo que le toca y reparten lo que falta a los decimales más grandes. Tiene la paradoja de Alabama (1880): al aumentar los escaños, un partido puede perder uno.",
            "Michel Balinski y Peyton Young demostraron que ningún método evita a la vez todas las paradojas y respeta siempre la parte que toca a cada uno.",
            "Condorcet (1785): aunque cada votante ordene las opciones sin contradicciones, la mayoría puede preferir X a Y, Y a Z y Z a X. Kenneth Arrow demostró en 1951 que ningún sistema para tres o más opciones cumple todas las condiciones razonables a la vez.",
        ],
    },
    "ca": {
        "sec": "Nombres i atzar",
        "pi": "π de moltes maneres", "pi_sub": "punts a l'atzar, polígons i sèries",
        "pi_desc": "Tres camins cap a π: llançar punts a l'atzar en un quadrat, tancar el cercle entre polígons com Arquimedes i sumar sèries infinites.",
        "pi_p": "Llança punts a l'atzar, augmenta els costats dels polígons o suma termes d'una sèrie, i mira quantes xifres de π aconsegueixes.",
        "mc": "A l'atzar", "arq": "Arquimedes", "ser": "Sèries", "pluja": "Pluja de punts", "buida": "Buida", "costats": "Costats", "termes": "Termes",
        "pi_per": "Tres maneres d'atrapar π", "pi_per_l": [
            "A l'atzar: la probabilitat que un punt del quadrat caigui dins del quart de cercle és la seva àrea, π/4. És un mètode de Montecarlo: l'error baixa com 1/√N, així que és molt lent.",
            "Arquimedes, al segle III aC, va dibuixar polígons de 96 costats per dins i per fora del cercle i va obtenir 3 + 10/71 < π < 3 + 1/7, és a dir, 3,1408 < π < 3,1429.",
            "La sèrie π/4 = 1 − 1/3 + 1/5 − 1/7 + … porta el nom de Leibniz, però a l'Índia ja la coneixien Madhava i la seva escola, a Kerala, segles abans. És bonica i lentíssima.",
            "John Wallis va trobar el 1655 un producte infinit: π/2 = (2·2)/(1·3) · (4·4)/(3·5) · (6·6)/(5·7) · … La sèrie de Nilakantha (segle XV), 3 + 4/(2·3·4) − 4/(4·5·6) + …, va molt més de pressa.",
        ],
        "au": "El nombre auri", "au_sub": "gira-sols, Fibonacci i φ",
        "au_desc": "Col·loca llavors girant sempre el mateix angle: amb 137,5° surt un gira-sol perfecte. I els rectangles de Fibonacci, els quocients dels quals s'acosten a φ ≈ 1,618.",
        "au_p": "Canvia l'angle entre llavors i mira quan s'omple el gira-sol. A l'altra pestanya, ajunta quadrats de Fibonacci i dibuixa'n l'espiral.",
        "gs": "Gira-sol", "fi": "Fibonacci", "angle": "Angle", "aureo": "Auri", "quad": "Quadrats", "quoc": "Quocient",
        "au_per": "Per què 137,5°", "au_per_l": [
            "El nombre auri és φ = (1 + √5)/2 ≈ 1,618. Si cada llavor gira 1/φ de volta respecte de l'anterior (o, el que és el mateix, 360° · (1 − 1/φ) ≈ 137,508°), no s'alineen mai.",
            "Amb un angle que és una fracció senzilla de volta, com 2/5 (144°) o 3/8 (135°), les llavors formen raigs rectes i deixen forats. φ és el nombre «més irracional»: la seva fracció contínua és 1 + 1/(1 + 1/(1 + …)) i és el que pitjor s'aproxima amb fraccions.",
            "Per això en un gira-sol es compten espirals en dos sentits, i solen ser dos nombres de Fibonacci seguits: 34 i 55, o 55 i 89. El model del dibuix (radi proporcional a √n) és el de Helmut Vogel, del 1979.",
            "A la successió de Fibonacci (1, 1, 2, 3, 5, 8, 13…) cada nombre és la suma dels dos anteriors, i el quocient entre dos de seguits s'acosta a φ: 13/8 = 1,625; 21/13 ≈ 1,615.",
            "Compte amb els mites: moltes de les aparicions que s'atribueixen a φ (al Partenó, a la Gioconda o al cos humà) no aguanten una mesura acurada.",
        ],
        "pc": "El triangle de Pascal", "pc_sub": "camins, Sierpinski i Fibonacci amagats",
        "pc_desc": "Cada nombre és la suma dels dos de sobre. Pinta'l segons el residu en dividir i apareix el triangle de Sierpinski; suma'n les diagonals i surten els nombres de Fibonacci.",
        "pc_p": "Toca un nombre per veure els camins que hi arriben. Pinta segons el residu en dividir entre 2, 3, 5 o 7, o busca Fibonacci a les diagonals.",
        "files": "Files", "color": "Pinta pel residu", "cap": "Res", "pfib": "Diagonals de Fibonacci",
        "pc_per": "El que amaga", "pc_per_l": [
            "El nombre de la fila n i la posició k és el nombre combinatori C(n, k): les maneres de triar k coses entre n, i també els camins que baixen des de dalt fins a ell.",
            "La fila n suma 2ⁿ, i els nombres de la fila n són els coeficients de (a + b)ⁿ: per exemple, (a + b)³ = a³ + 3a²b + 3ab² + b³.",
            "Si es pinten els nombres senars, apareix el triangle de Sierpinski, un fractal. Amb altres residus surten dibuixos semblants amb més forats.",
            "Les diagonals poc inclinades sumen els nombres de Fibonacci: 1, 1, 2, 3, 5, 8, 13…",
            "A la Xina es coneix com a triangle de Yang Hui (segle XIII) i a l'Iran, de Khayyam. Blaise Pascal li va dedicar un tractat el 1654, publicat el 1665.",
        ],
        "kp": "La constant de Kaprekar", "kp_sub": "el nombre 6174 al qual sempre s'arriba",
        "kp_desc": "Ordena les xifres d'un nombre de més gran a més petita i de més petita a més gran i resta'ls. Repeteix. Amb quatre xifres sempre acabes a 6174, en set passos com a molt.",
        "kp_p": "Escriu un nombre de quatre xifres (que no siguin totes iguals) i mira com arriba a 6174.",
        "xifres": "Xifres", "atzar": "A l'atzar",
        "kp_per": "La curiositat", "kp_per_l": [
            "La va trobar D. R. Kaprekar, un professor de matemàtiques de l'Índia, el 1949.",
            "Els zeros compten: de 1000 surt 1000 − 0001 = 0999, després 9990 − 0999 = 8991, i continua fins a 6174.",
            "Amb quatre xifres, cap nombre no necessita més de 7 passos. Amb tres xifres passa el mateix amb 495, en 6 passos com a molt.",
            "Amb 2 o 5 xifres no hi ha cap nombre fix: el procés cau en cicles. Amb 6 xifres n'hi ha dos, 549945 i 631764.",
        ],
        "tr": "Trucs amb xifres", "tr_sub": "1089, les cartes que endevinen i 142857",
        "tr_desc": "Tres trucs de màgia que són matemàtiques: el 1089 que sempre surt, unes cartes que endevinen un nombre de l'1 al 63 i el nombre 142857, que gira en multiplicar-lo.",
        "tr_p": "Prova els tres trucs i després obre l'explicació.",
        "mil": "1089", "car": "Les cartes", "rot": "142857", "n3": "El teu nombre", "revela": "Endevina", "torna": "Una altra vegada", "mult": "Multiplica per",
        "tr_per": "Com funcionen", "tr_per_l": [
            "1089: si el nombre és abc amb a > c, en restar-li cba queda 99 · (a − c), que sempre és 198, 297, 396, 495, 594, 693, 792 o 891. Tots compleixen que el nombre més la seva volta dona 1089.",
            "Les cartes: cada carta té els nombres que fan servir una potència de 2 (1, 2, 4, 8, 16, 32) quan s'escriuen en binari. Sumant el primer nombre de cada carta triada, surt el teu. El 45 és a les cartes del 32, el 8, el 4 i l'1.",
            "142857 és el període d'1/7 = 0,142857142857… En multiplicar-lo per 2, 3, 4, 5 o 6 surten les mateixes xifres rotades, perquè 2/7, 3/7… tenen el mateix període començant en un altre lloc. Per 7 dona 999999.",
        ],
        "gn": "Nombres enormes", "gn_sub": "els escacs i els grans de blat, i fins al googol",
        "gn_desc": "Un gra de blat a la primera casella, dos a la segona, quatre a la tercera… En arribar a la 64 no hi ha blat al món per pagar-ho. I una escala de nombres enormes.",
        "gn_p": "Omple el tauler doblant els grans a cada casella, o toca una casella. A sota, una escala de nombres grans.",
        "omple": "Omple", "escala": "Escala de nombres grans",
        "gn_per": "Créixer doblant", "gn_per_l": [
            "La llegenda diu que l'inventor dels escacs va demanar com a premi un gra a la primera casella i el doble a cadascuna de les següents. En total són 2⁶⁴ − 1 = 18 446 744 073 709 551 615 grans.",
            "Doblar 10 vegades multiplica per 1024: més o menys per mil. Per això 2⁶⁴ ≈ 16 · 10¹⁸.",
            "El googol (10¹⁰⁰) el va batejar un nen de nou anys, nebot del matemàtic Edward Kasner. És més gran que el nombre d'àtoms de l'univers observable, uns 10⁸⁰.",
            "Hi ha 52! ≈ 8 · 10⁶⁷ maneres d'ordenar una baralla de pòquer: gairebé segur que la que tens a la mà després de remenar bé no ha existit mai.",
            "Claude Shannon va estimar en 10¹²⁰ el nombre de partides d'escacs diferents.",
        ],
        "bf": "La llei de Benford", "bf_sub": "per què tants nombres comencen per 1",
        "bf_desc": "En moltes llistes de nombres, gairebé un 30 % comencen per 1 i menys d'un 5 % per 9. Comprova-ho amb potències de 2, Fibonacci, factorials o els teus propis nombres.",
        "bf_p": "Tria una llista de nombres i compara'n la primera xifra amb la llei de Benford (els punts vermells).",
        "p2": "Potències de 2", "bfib": "Fibonacci", "fact": "Factorials", "prod": "Productes a l'atzar", "unif": "A l'atzar (1–999)", "tu": "Els teus",
        "tu_ph": "Enganxa aquí els teus nombres: preus, poblacions, distàncies…", "quants": "Quants",
        "bf_per": "La llei", "bf_per_l": [
            "La probabilitat que la primera xifra sigui d és log₁₀(1 + 1/d): un 30,1 % per a l'1, un 17,6 % per al 2… i un 4,6 % per al 9.",
            "Simon Newcomb es va adonar el 1881 que les primeres pàgines de les taules de logaritmes estaven més gastades. Frank Benford ho va comprovar el 1938 amb més de 20 000 nombres de llistes molt diferents.",
            "Es compleix en dades que abasten diversos ordres de magnitud i creixen multiplicant: poblacions, preus, superfícies de rius. Si canvies d'unitats (d'euros a dòlars), es continua complint.",
            "No es compleix amb nombres que estan en un rang estret (alçades de persones, notes d'un examen) ni amb nombres assignats (telèfons, codis postals).",
            "En auditoria s'utilitza per detectar xifres inventades: les persones que s'inventen nombres solen repartir la primera xifra massa igual. És una pista, no una prova.",
        ],
        "by": "Falsos positius", "by_sub": "el teorema de Bayes amb mil persones",
        "by_desc": "Una prova encerta el 90 % de les vegades i dones positiu. Quina probabilitat hi ha que estiguis malalt? Amb una malaltia rara, molta menys del que sembla.",
        "by_p": "Canvia quanta gent està malalta i com de bona és la prova. Cada punt és una persona de mil.",
        "prev": "Malalts a la població", "sens": "Sensibilitat (detecta els malalts)", "espec": "Especificitat (descarta els sans)",
        "repeteix": "Repeteix la prova als positius", "reinicia": "Torna a començar", "nomes": "Mira només els positius",
        "by_per": "Per què passa", "by_per_l": [
            "Amb 1000 persones i un 1 % de malalts, hi ha 10 malalts i 990 sans. Una prova amb un 90 % de sensibilitat en detecta 9 de 10; amb un 95 % d'especificitat, s'equivoca amb un 5 % dels sans: uns 50 falsos positius.",
            "Dels 59 positius, només 9 estan malalts: un 15 %. El que mana és com de rara és la malaltia, no només com de bona és la prova. És un error tan comú que té nom: fal·làcia de la taxa base.",
            "El teorema de Bayes ho resumeix: P(malalt | positiu) = P(positiu | malalt) · P(malalt) / P(positiu). Es va publicar el 1763, després de la mort de Thomas Bayes.",
            "Repetir la prova als positius ajuda molt, sempre que els errors de la segona prova no depenguin dels de la primera: els positius ja són un grup amb molts més malalts.",
            "Comptar persones, en comptes de multiplicar percentatges, fa el problema molt més fàcil d'entendre. És el que fa el dibuix.",
        ],
        "ef": "Els daus d'Efron", "ef_sub": "quatre daus en què sempre n'hi ha un de millor",
        "ef_desc": "A guanya B, B guanya C, C guanya D… i D guanya A, cadascun 2 de cada 3 vegades. Tria el teu dau i deixa que l'ordinador triï després: sempre en tindrà un de millor.",
        "ef_p": "Tria el teu dau. L'ordinador tria el seu sabent el teu, i tireu tots dos: guanya el nombre més alt.",
        "tira": "Tira", "tira10": "10 tirades", "tira1000": "1000 tirades",
        "ef_per": "Guanyar no és transitiu", "ef_per_l": [
            "Els va inventar l'estadístic Bradley Efron, de Stanford, als anys seixanta, i Martin Gardner els va donar a conèixer el 1970.",
            "A (4, 4, 4, 4, 0, 0) guanya B (tot tresos) quan treu 4: 2 de cada 3 vegades. B guanya C (6, 6, 2, 2, 2, 2) quan C treu 2: també 2/3. C guanya D (5, 5, 5, 1, 1, 1) 2/3 de les vegades, i D guanya A, un altre cop 2/3.",
            "És com pedra, paper o tisora, però amb daus: «ser millor que» no és transitiu quan hi ha atzar. Qui tria segon sempre pot guanyar a la llarga.",
            "La taula dona totes les parelles: cada nombre compta quantes de les 36 combinacions guanya el dau de la fila.",
        ],
        "cm": "Omplir l'àlbum de cromos", "cm_sub": "per què els últims costen tant",
        "cm_desc": "Quants cromos cal comprar per omplir un àlbum de 50? Uns 225 de mitjana, i gairebé la meitat se'n van en els últims. Compra sobres o simula mil àlbums.",
        "cm_p": "Compra sobres de 5 cromos fins a omplir l'àlbum, o simula mil àlbums de cop i mira quant costa cadascun.",
        "mida": "Cromos de l'àlbum", "sobre": "Compra un sobre", "cmple": "Omple sol", "cnou": "Àlbum nou", "csim": "Simula 1000 àlbums",
        "cm_per": "Els comptes", "cm_per_l": [
            "Amb n cromos diferents i tots igual de probables, quan ja en tens k, cada cromo nou costa de mitjana n/(n − k) compres. El primer surt a la primera; l'últim en costa n.",
            "Sumant, calen de mitjana n · (1 + 1/2 + 1/3 + … + 1/n) cromos, que és més o menys n · (ln n + 0,577). Per a 50 cromos són uns 225; per a 500, uns 3400.",
            "La meitat de l'àlbum s'omple de seguida: amb 50 cromos, els primers 25 costen uns 34 cromos i els 25 últims, uns 191.",
            "Aquest càlcul suposa que tots els cromos surten igual de sovint i que no se n'intercanvien. Intercanviar repetits amb amics ho abarateix moltíssim.",
        ],
        "sc": "El problema de la secretària", "sc_sub": "decidir sense tornar enrere i la regla del 37 %",
        "sc_desc": "Veus els candidats d'un en un i has de decidir en el moment, sense tornar enrere. La millor estratègia: deixar passar el 37 % i quedar-se el primer que superi tots els altres.",
        "sc_p": "Juga: els candidats arriben d'un en un i només saps si el que veus és millor o pitjor que els anteriors. O mira quina estratègia funciona millor.",
        "joc": "Juga", "est": "Estratègia", "cands": "Candidats", "contracta": "Contracta", "seg": "Següent", "nova": "Partida nova", "salta": "Deixar passar", "sim": "Simula 5000 vegades",
        "sc_per": "La regla del 37 %", "sc_per_l": [
            "Martin Gardner el va popularitzar el 1960. Les regles: n candidats en ordre a l'atzar, només se sap com és cadascun comparat amb els anteriors, i cal acceptar o rebutjar en el moment.",
            "Estratègia: deixar passar els r primers sense triar-ne cap, només per mirar, i després quedar-se el primer que sigui millor que tots els vistos.",
            "La probabilitat d'encertar és més gran quan r és més o menys n/e, el 37 % dels candidats, i llavors s'encerta un 37 % de les vegades (1/e ≈ 0,368). El sorprenent és que no baixa encara que hi hagi mil o un milió de candidats.",
            "Si en passen massa pocs, no tens amb què comparar; si en passen massa, el més probable és que el millor ja hagi marxat.",
        ],
        "dh": "Com es reparteixen els escons", "dh_sub": "D'Hondt, Sainte-Laguë i la paradoxa de Condorcet",
        "dh_desc": "Els mateixos vots poden donar repartiments diferents segons el mètode. Compara D'Hondt amb Sainte-Laguë i les restes més grans, amb llindar. I descobreix com una votació pot fer un cicle.",
        "dh_p": "Canvia els vots de cinc partits inventats, els escons i el llindar, i compara els mètodes. A l'altra pestanya, ordena tres opcions i busca el guanyador.",
        "rep": "Repartir escons", "cond": "Condorcet", "escons": "Escons", "llindar": "Llindar", "cap_u": "Sense llindar", "pre": "Exemples",
        "pa": "Un de gran", "pb": "Dos empatats", "pcc": "Molt desigual", "cic": "Cicle", "tres": "Guanyadors diferents", "clar": "Guanyador clar",
        "dh_per": "Els mètodes", "dh_per_l": [
            "D'Hondt (Victor D'Hondt, 1878, i abans Thomas Jefferson, 1792) divideix els vots de cada partit entre 1, 2, 3… i reparteix els escons als quocients més grans. Afavoreix una mica els partits grans.",
            "A Espanya s'utilitza per al Congrés, província a província, amb un llindar del 3 % dels vots de cada província. El repartiment per províncies fa que el resultat sigui menys proporcional que al dibuix.",
            "Sainte-Laguë (André Sainte-Laguë, 1910) divideix entre 1, 3, 5, 7… i és més proporcional. S'utilitza, per exemple, per al Bundestag alemany.",
            "Les restes més grans (Hamilton) donen a cada partit la part entera del que li toca i reparteixen el que falta als decimals més grans. Té la paradoxa d'Alabama (1880): en augmentar els escons, un partit en pot perdre un.",
            "Michel Balinski i Peyton Young van demostrar que cap mètode no evita alhora totes les paradoxes i respecta sempre la part que toca a cadascú.",
            "Condorcet (1785): encara que cada votant ordeni les opcions sense contradiccions, la majoria pot preferir X a Y, Y a Z i Z a X. Kenneth Arrow va demostrar el 1951 que cap sistema per a tres opcions o més no compleix totes les condicions raonables alhora.",
        ],
    },
    "en": {
        "sec": "Numbers and chance",
        "pi": "π in many ways", "pi_sub": "random points, polygons and series",
        "pi_desc": "Three roads to π: throw random points into a square, trap the circle between polygons like Archimedes, and add up infinite series.",
        "pi_p": "Throw random points, add sides to the polygons or sum terms of a series, and see how many digits of π you get.",
        "mc": "At random", "arq": "Archimedes", "ser": "Series", "pluja": "Rain of points", "buida": "Clear", "costats": "Sides", "termes": "Terms",
        "pi_per": "Three ways to catch π", "pi_per_l": [
            "At random: the chance that a point in the square lands inside the quarter circle is its area, π/4. It is a Monte Carlo method: the error shrinks like 1/√N, so it is very slow.",
            "Archimedes, in the 3rd century BC, drew 96-sided polygons inside and outside the circle and found 3 + 10/71 < π < 3 + 1/7, that is, 3.1408 < π < 3.1429.",
            "The series π/4 = 1 − 1/3 + 1/5 − 1/7 + … is named after Leibniz, but in India Madhava and his school, in Kerala, knew it centuries earlier. It is beautiful and painfully slow.",
            "John Wallis found an infinite product in 1655: π/2 = (2·2)/(1·3) · (4·4)/(3·5) · (6·6)/(5·7) · … The Nilakantha series (15th century), 3 + 4/(2·3·4) − 4/(4·5·6) + …, is much faster.",
        ],
        "au": "The golden ratio", "au_sub": "sunflowers, Fibonacci and φ",
        "au_desc": "Place seeds turning by the same angle each time: with 137.5° you get a perfect sunflower. And the Fibonacci rectangles, whose ratios approach φ ≈ 1.618.",
        "au_p": "Change the angle between seeds and see when the sunflower fills up. In the other tab, join Fibonacci squares and draw their spiral.",
        "gs": "Sunflower", "fi": "Fibonacci", "angle": "Angle", "aureo": "Golden", "quad": "Squares", "quoc": "Ratio",
        "au_per": "Why 137.5°", "au_per_l": [
            "The golden ratio is φ = (1 + √5)/2 ≈ 1.618. If each seed turns 1/φ of a turn from the previous one (or, the same thing, 360° · (1 − 1/φ) ≈ 137.508°), they never line up.",
            "With an angle that is a simple fraction of a turn, like 2/5 (144°) or 3/8 (135°), the seeds form straight rays and leave gaps. φ is the “most irrational” number: its continued fraction is 1 + 1/(1 + 1/(1 + …)) and it is the hardest to approximate with fractions.",
            "That is why a sunflower shows spirals in two directions, usually two consecutive Fibonacci numbers: 34 and 55, or 55 and 89. The model in the drawing (radius proportional to √n) is Helmut Vogel's, from 1979.",
            "In the Fibonacci sequence (1, 1, 2, 3, 5, 8, 13…) each number is the sum of the two before, and the ratio of consecutive ones approaches φ: 13/8 = 1.625; 21/13 ≈ 1.615.",
            "Beware of myths: many of the appearances credited to φ (in the Parthenon, the Mona Lisa or the human body) do not survive careful measurement.",
        ],
        "pc": "Pascal's triangle", "pc_sub": "paths, Sierpinski and hidden Fibonacci",
        "pc_desc": "Each number is the sum of the two above it. Colour it by the remainder on division and the Sierpinski triangle appears; add up its diagonals and the Fibonacci numbers come out.",
        "pc_p": "Tap a number to see the paths that reach it. Colour by the remainder on division by 2, 3, 5 or 7, or look for Fibonacci in the diagonals.",
        "files": "Rows", "color": "Colour by remainder", "cap": "None", "pfib": "Fibonacci diagonals",
        "pc_per": "What it hides", "pc_per_l": [
            "The number in row n and position k is the binomial coefficient C(n, k): the ways to choose k things out of n, and also the paths that go down from the top to it.",
            "Row n adds up to 2ⁿ, and the numbers in row n are the coefficients of (a + b)ⁿ: for example, (a + b)³ = a³ + 3a²b + 3ab² + b³.",
            "If you colour the odd numbers, the Sierpinski triangle appears, a fractal. Other remainders give similar pictures with more holes.",
            "The shallow diagonals add up to the Fibonacci numbers: 1, 1, 2, 3, 5, 8, 13…",
            "In China it is known as Yang Hui's triangle (13th century) and in Iran as Khayyam's. Blaise Pascal wrote a treatise on it in 1654, published in 1665.",
        ],
        "kp": "Kaprekar's constant", "kp_sub": "the number 6174 you always reach",
        "kp_desc": "Sort the digits of a number from largest to smallest and from smallest to largest, and subtract. Repeat. With four digits you always end at 6174, in seven steps at most.",
        "kp_p": "Type a four-digit number (not all digits equal) and watch it reach 6174.",
        "xifres": "Digits", "atzar": "Random",
        "kp_per": "The curiosity", "kp_per_l": [
            "It was found by D. R. Kaprekar, a mathematics teacher in India, in 1949.",
            "Zeros count: 1000 gives 1000 − 0001 = 0999, then 9990 − 0999 = 8991, and on to 6174.",
            "With four digits, no number needs more than 7 steps. With three digits the same happens with 495, in at most 6 steps.",
            "With 2 or 5 digits there is no fixed number: the process falls into cycles. With 6 digits there are two, 549945 and 631764.",
        ],
        "tr": "Number tricks", "tr_sub": "1089, the mind-reading cards and 142857",
        "tr_desc": "Three magic tricks that are really mathematics: the 1089 that always appears, cards that guess a number from 1 to 63, and the number 142857, which rotates when you multiply it.",
        "tr_p": "Try the three tricks, then open the explanation.",
        "mil": "1089", "car": "The cards", "rot": "142857", "n3": "Your number", "revela": "Guess", "torna": "Again", "mult": "Multiply by",
        "tr_per": "How they work", "tr_per_l": [
            "1089: if the number is abc with a > c, subtracting cba leaves 99 · (a − c), which is always 198, 297, 396, 495, 594, 693, 792 or 891. Each of them plus its reverse gives 1089.",
            "The cards: each card holds the numbers that use one power of 2 (1, 2, 4, 8, 16, 32) when written in binary. Adding the first number on each chosen card gives yours. 45 is on the cards for 32, 8, 4 and 1.",
            "142857 is the repeating block of 1/7 = 0.142857142857… Multiplying it by 2, 3, 4, 5 or 6 gives the same digits rotated, because 2/7, 3/7… have the same block starting elsewhere. Times 7 gives 999999.",
        ],
        "gn": "Huge numbers", "gn_sub": "the chessboard and the grains of wheat, up to the googol",
        "gn_desc": "One grain of wheat on the first square, two on the second, four on the third… By square 64 there is not enough wheat in the world to pay. And a ladder of huge numbers.",
        "gn_p": "Fill the board doubling the grains on each square, or tap a square. Below, a ladder of big numbers.",
        "omple": "Fill", "escala": "Ladder of big numbers",
        "gn_per": "Growing by doubling", "gn_per_l": [
            "The legend says the inventor of chess asked for one grain on the first square and twice as many on each next one. In total that is 2⁶⁴ − 1 = 18,446,744,073,709,551,615 grains.",
            "Doubling 10 times multiplies by 1024: roughly by a thousand. That is why 2⁶⁴ ≈ 16 · 10¹⁸.",
            "The googol (10¹⁰⁰) was named by a nine-year-old boy, nephew of the mathematician Edward Kasner. It is larger than the number of atoms in the observable universe, about 10⁸⁰.",
            "There are 52! ≈ 8 · 10⁶⁷ ways to order a deck of cards: almost certainly the one in your hands after a good shuffle has never existed before.",
            "Claude Shannon estimated the number of different chess games at 10¹²⁰.",
        ],
        "bf": "Benford's law", "bf_sub": "why so many numbers start with 1",
        "bf_desc": "In many lists of numbers, almost 30% start with 1 and fewer than 5% with 9. Check it with powers of 2, Fibonacci, factorials or your own numbers.",
        "bf_p": "Choose a list of numbers and compare its first digits with Benford's law (the red dots).",
        "p2": "Powers of 2", "bfib": "Fibonacci", "fact": "Factorials", "prod": "Random products", "unif": "Random (1–999)", "tu": "Yours",
        "tu_ph": "Paste your numbers here: prices, populations, distances…", "quants": "How many",
        "bf_per": "The law", "bf_per_l": [
            "The chance that the first digit is d is log₁₀(1 + 1/d): 30.1% for 1, 17.6% for 2… and 4.6% for 9.",
            "Simon Newcomb noticed in 1881 that the first pages of logarithm tables were more worn. Frank Benford checked it in 1938 with more than 20,000 numbers from very different lists.",
            "It holds for data that spread over several orders of magnitude and grow by multiplying: populations, prices, river areas. If you change units (euros to dollars), it still holds.",
            "It fails for numbers in a narrow range (people's heights, exam marks) and for assigned numbers (phone numbers, postcodes).",
            "Auditors use it to spot made-up figures: people who invent numbers tend to spread the first digit too evenly. It is a clue, not a proof.",
        ],
        "by": "False positives", "by_sub": "Bayes' theorem with a thousand people",
        "by_desc": "A test is right 90% of the time and you test positive. What is the chance you are ill? With a rare disease, much lower than it seems.",
        "by_p": "Change how many people are ill and how good the test is. Each dot is one person out of a thousand.",
        "prev": "Ill in the population", "sens": "Sensitivity (catches the ill)", "espec": "Specificity (clears the healthy)",
        "repeteix": "Repeat the test on the positives", "reinicia": "Start again", "nomes": "Show only the positives",
        "by_per": "Why it happens", "by_per_l": [
            "With 1000 people and 1% ill, there are 10 ill and 990 healthy. A test with 90% sensitivity catches 9 of the 10; with 95% specificity, it is wrong for 5% of the healthy: about 50 false positives.",
            "Of the 59 positives, only 9 are ill: 15%. What matters is how rare the disease is, not just how good the test is. The mistake is so common it has a name: the base rate fallacy.",
            "Bayes' theorem sums it up: P(ill | positive) = P(positive | ill) · P(ill) / P(positive). It was published in 1763, after Thomas Bayes's death.",
            "Repeating the test on the positives helps a lot, as long as the second test's errors do not depend on the first's: the positives are already a group with many more ill people.",
            "Counting people, instead of multiplying percentages, makes the problem much easier to understand. That is what the drawing does.",
        ],
        "ef": "Efron's dice", "ef_sub": "four dice where there is always a better one",
        "ef_desc": "A beats B, B beats C, C beats D… and D beats A, each 2 times out of 3. Choose your die and let the computer choose after you: it will always have a better one.",
        "ef_p": "Choose your die. The computer chooses its own knowing yours, and you both roll: the higher number wins.",
        "tira": "Roll", "tira10": "10 rolls", "tira1000": "1000 rolls",
        "ef_per": "Winning is not transitive", "ef_per_l": [
            "They were invented by the statistician Bradley Efron, of Stanford, in the 1960s, and Martin Gardner made them known in 1970.",
            "A (4, 4, 4, 4, 0, 0) beats B (all threes) when it rolls 4: 2 times out of 3. B beats C (6, 6, 2, 2, 2, 2) when C rolls 2: also 2/3. C beats D (5, 5, 5, 1, 1, 1) 2/3 of the time, and D beats A, 2/3 again.",
            "It is like rock, paper, scissors, but with dice: “better than” is not transitive when chance is involved. Whoever chooses second can always win in the long run.",
            "The table gives every pair: each number counts how many of the 36 combinations the row die wins.",
        ],
        "cm": "Filling the sticker album", "cm_sub": "why the last ones cost so much",
        "cm_desc": "How many stickers must you buy to fill an album of 50? About 225 on average, and almost half go on the last few. Buy packs or simulate a thousand albums.",
        "cm_p": "Buy packs of 5 stickers until the album is full, or simulate a thousand albums at once and see what each one costs.",
        "mida": "Stickers in the album", "sobre": "Buy a pack", "cmple": "Fill by itself", "cnou": "New album", "csim": "Simulate 1000 albums",
        "cm_per": "The sums", "cm_per_l": [
            "With n different stickers, all equally likely, once you have k each new one costs on average n/(n − k) purchases. The first comes straight away; the last costs n.",
            "Adding up, you need on average n · (1 + 1/2 + 1/3 + … + 1/n) stickers, roughly n · (ln n + 0.577). For 50 stickers that is about 225; for 500, about 3400.",
            "Half the album fills quickly: with 50 stickers, the first 25 cost about 34 stickers and the last 25 about 191.",
            "This assumes every sticker comes up equally often and nobody swaps. Swapping duplicates with friends makes it far cheaper.",
        ],
        "sc": "The secretary problem", "sc_sub": "deciding with no going back and the 37% rule",
        "sc_desc": "You see the candidates one by one and must decide on the spot, with no going back. The best strategy: let 37% go by and take the first one better than all of them.",
        "sc_p": "Play: candidates arrive one at a time and you only know whether the one in front of you is better or worse than those before. Or see which strategy works best.",
        "joc": "Play", "est": "Strategy", "cands": "Candidates", "contracta": "Hire", "seg": "Next", "nova": "New game", "salta": "Let pass", "sim": "Simulate 5000 times",
        "sc_per": "The 37% rule", "sc_per_l": [
            "Martin Gardner popularised it in 1960. The rules: n candidates in random order, you only know how each compares with those before, and you must accept or reject on the spot.",
            "Strategy: let the first r go by without choosing any, just to look, and then take the first one better than all those seen.",
            "The chance of success is highest when r is about n/e, 37% of the candidates, and then you succeed 37% of the time (1/e ≈ 0.368). The surprise is that it does not drop even with a thousand or a million candidates.",
            "If too few go by, you have nothing to compare with; if too many, the best one has most likely already gone.",
        ],
        "dh": "How seats are shared out", "dh_sub": "D'Hondt, Sainte-Laguë and Condorcet's paradox",
        "dh_desc": "The same votes can give different results depending on the method. Compare D'Hondt with Sainte-Laguë and largest remainder, with a threshold. And see how a vote can go round in a cycle.",
        "dh_p": "Change the votes of five made-up parties, the seats and the threshold, and compare the methods. In the other tab, rank three options and look for the winner.",
        "rep": "Share out seats", "cond": "Condorcet", "escons": "Seats", "llindar": "Threshold", "cap_u": "None", "pre": "Examples",
        "pa": "One big party", "pb": "Two tied", "pcc": "Very uneven", "cic": "Cycle", "tres": "Different winners", "clar": "Clear winner",
        "dh_per": "The methods", "dh_per_l": [
            "D'Hondt (Victor D'Hondt, 1878, and before him Thomas Jefferson, 1792) divides each party's votes by 1, 2, 3… and gives the seats to the largest quotients. It slightly favours big parties.",
            "Spain uses it for its Congress, province by province, with a threshold of 3% of each province's votes. Sharing out by province makes the result less proportional than in the drawing.",
            "Sainte-Laguë (André Sainte-Laguë, 1910) divides by 1, 3, 5, 7… and is more proportional. It is used, for example, for the German Bundestag.",
            "Largest remainder (Hamilton) gives each party the whole part of its share and hands out the rest to the largest decimals. It has the Alabama paradox (1880): adding seats can make a party lose one.",
            "Michel Balinski and Peyton Young proved that no method avoids every paradox and always respects each party's share at the same time.",
            "Condorcet (1785): even if each voter ranks the options consistently, the majority can prefer X to Y, Y to Z and Z to X. Kenneth Arrow proved in 1951 that no system for three or more options meets every reasonable condition at once.",
        ],
    },
}


def _pag9(lang, slug, k, cos, js):
    v = V9[lang]
    return pagina(lang, f"/docencia/juegos/{slug}/", v[k], v[k + "_desc"], migues(lang), cos,
                  extra_head=f'<script defer src="/assets/js/{js}.js?v={V}"></script>\n')


def _rang(lab, ident, mn, mx, val, pas=1, cls="", out=True):
    o = f' <b id="{ident}-val"></b>' if out else ""
    c = f' {cls}' if cls else ""
    return f'<label class="dn-camp{c}">{lab} <input type="range" id="{ident}" min="{mn}" max="{mx}" step="{pas}" value="{val}">{o}</label>'


def pi_pag(lang):
    v = V9[lang]
    cos = capcalera(lang, v["pi"], v["pi_p"]) + f"""
    <div id="pi" class="jc-app pi" data-tab="mc">
      <div class="dn-eines">
        {seg("data-tab", [("mc", v["mc"]), ("arq", v["arq"]), ("ser", v["ser"])], v["pi"])}
      </div>
      <div class="dn-eines" data-sols="mc">
        {seg("data-k", [(10, "+10"), (100, "+100"), (1000, "+1000")], v["mc"])}
        <span class="dn-espai"></span>
        <button type="button" class="btn dn-primari" id="pi-pluja">{v["pluja"]}</button>
        <button type="button" class="btn btn-secondary" id="pi-buida">{v["buida"]}</button>
      </div>
      <div class="dn-eines" data-sols="arq">{_rang(v["costats"], "pi-n", 0, 6, 0, out=False)}</div>
      <div class="dn-eines" data-sols="ser">
        {seg("data-s", [("leibniz", "Leibniz"), ("wallis", "Wallis"), ("nila", "Nilakantha")], v["ser"])}
        {_rang(v["termes"], "pi-t", 2, 200, 20, out=False)} <b id="pi-t-val"></b>
      </div>
      <canvas class="jc-cv" id="pi-cv"></canvas>
      <p class="kb-msg" id="pi-msg" role="status"></p>
      <dl class="gl-dades" id="pi-dades"></dl>
    </div>
""" + plec(v["pi_per"], v["pi_per_l"])
    return _pag9(lang, "pi", "pi", cos, "pi")


def auri_pag(lang):
    v = V9[lang]
    cos = capcalera(lang, v["au"], v["au_p"]) + f"""
    <div id="auri" class="jc-app au" data-tab="gs">
      <div class="dn-eines">
        {seg("data-tab", [("gs", v["gs"]), ("fi", v["fi"])], v["au"])}
      </div>
      <div class="dn-eines" data-sols="gs">
        {seg("data-a", [("aur", v["aureo"]), ("135", "135°"), ("137", "137°"), ("138", "138°"), ("144", "144°")], v["angle"])}
        {_rang(v["angle"], "au-a", 130000, 145000, 137508)}
      </div>
      <div class="dn-eines" data-sols="fi">{_rang(v["quad"], "au-k", 2, 12, 8, out=False)}</div>
      <canvas class="jc-cv" id="au-cv"></canvas>
      <p class="kb-msg" id="au-msg" role="status"></p>
      <dl class="gl-dades" id="au-dades"></dl>
      <table class="au-taula" data-sols="fi"><thead><tr><th>{v["quoc"]}</th><th></th></tr></thead><tbody id="au-taula"></tbody></table>
    </div>
""" + plec(v["au_per"], v["au_per_l"])
    return _pag9(lang, "numero-aureo", "au", cos, "auri")


def pascal_pag(lang):
    v = V9[lang]
    cos = capcalera(lang, v["pc"], v["pc_p"]) + f"""
    <div id="pascal" class="jc-app pc">
      <div class="dn-eines">
        <span class="dn-camp">{v["files"]}</span>{seg("data-n", [(8, 8), (16, 16), (32, 32), (64, 64)], v["files"])}
      </div>
      <div class="dn-eines">
        <span class="dn-camp">{v["color"]}</span>{seg("data-m", [(0, v["cap"]), (2, 2), (3, 3), (5, 5), (7, 7)], v["color"])}
        <span class="dn-espai"></span>
        <button type="button" class="btn btn-secondary" id="pc-fib">{v["pfib"]}</button>
      </div>
      <canvas class="jc-cv jc-mou" id="pc-cv"></canvas>
      <p class="kb-msg" id="pc-msg" role="status"></p>
      <dl class="gl-dades" id="pc-dades"></dl>
    </div>
""" + plec(v["pc_per"], v["pc_per_l"])
    return _pag9(lang, "triangulo-pascal", "pc", cos, "pascal")


def kaprekar_pag(lang):
    v = V9[lang]
    cos = capcalera(lang, v["kp"], v["kp_p"]) + f"""
    <div id="kaprekar" class="jc-app kp">
      <div class="dn-eines">
        <span class="dn-camp">{v["xifres"]}</span>{seg("data-d", [(4, 4), (3, 3)], v["xifres"])}
        <input class="kp-n" id="kp-n" type="text" inputmode="numeric" maxlength="4" autocomplete="off" aria-label="{v["kp"]}">
        <button type="button" class="btn btn-secondary" id="kp-atzar">{v["atzar"]}</button>
      </div>
      <ol class="kp-passos" id="kp-passos"></ol>
      <p class="kb-msg" id="kp-msg" role="status"></p>
      <p class="qc-estat" id="kp-hist-t"></p>
      <div class="kp-hist" id="kp-hist"></div>
    </div>
""" + plec(v["kp_per"], v["kp_per_l"])
    return _pag9(lang, "kaprekar", "kp", cos, "kaprekar")


def trucs_pag(lang):
    v = V9[lang]
    cos = capcalera(lang, v["tr"], v["tr_p"]) + f"""
    <div id="trucs" class="jc-app tr" data-tab="mil">
      <div class="dn-eines">
        {seg("data-tab", [("mil", v["mil"]), ("car", v["car"]), ("rot", v["rot"])], v["tr"])}
      </div>
      <div data-sols="mil">
        <div class="dn-eines"><label class="dn-camp">{v["n3"]} <input class="kp-n" id="tr-n" type="text" inputmode="numeric" maxlength="3" autocomplete="off"></label></div>
        <ol class="kp-passos" id="tr-passos"></ol>
      </div>
      <div data-sols="car">
        <div class="tr-cartes" id="tr-cartes"></div>
        <div class="dn-accions">
          <button type="button" class="btn dn-primari" id="tr-revela">{v["revela"]}</button>
          <button type="button" class="btn btn-secondary" id="tr-torna">{v["torna"]}</button>
        </div>
      </div>
      <div data-sols="rot">
        <div class="dn-eines">{_rang(v["mult"], "tr-k", 1, 7, 2)}</div>
        <div class="tr-cicle" id="tr-cicle"></div>
      </div>
      <p class="kb-msg" id="tr-msg" role="status"></p>
    </div>
""" + plec(v["tr_per"], v["tr_per_l"])
    return _pag9(lang, "trucos-cifras", "tr", cos, "trucs")


def grans_pag(lang):
    v = V9[lang]
    cos = capcalera(lang, v["gn"], v["gn_p"]) + f"""
    <div id="grans" class="jc-app gn">
      <div class="dn-eines"><span class="dn-espai"></span><button type="button" class="btn dn-primari" id="gn-omple">{v["omple"]}</button></div>
      <canvas class="jc-cv jc-mou gn-cv" id="gn-cv"></canvas>
      <p class="kb-msg" id="gn-msg" role="status"></p>
      <dl class="gl-dades" id="gn-dades"></dl>
      <h2 class="gn-t">{v["escala"]}</h2>
      <ol class="gn-escala" id="gn-escala"></ol>
    </div>
""" + plec(v["gn_per"], v["gn_per_l"])
    return _pag9(lang, "numeros-grandes", "gn", cos, "grans")


def benford_pag(lang):
    v = V9[lang]
    cos = capcalera(lang, v["bf"], v["bf_p"]) + f"""
    <div id="benford" class="jc-app bf">
      <div class="dn-eines">
        {seg("data-l", [("p2", v["p2"]), ("fib", v["bfib"]), ("fact", v["fact"]), ("prod", v["prod"]), ("unif", v["unif"]), ("tu", v["tu"])], v["bf"])}
      </div>
      <div class="dn-eines bf-n"><span class="dn-camp">{v["quants"]}</span>{seg("data-n", [(100, 100), (1000, 1000), (10000, "10 000" if lang != "en" else "10,000")], v["quants"])}</div>
      <textarea class="bf-tu" id="bf-tu" rows="3" placeholder="{v["tu_ph"]}" aria-label="{v["tu"]}"></textarea>
      <canvas class="jc-cv" id="bf-cv"></canvas>
      <p class="kb-msg" id="bf-msg" role="status"></p>
      <dl class="gl-dades" id="bf-dades"></dl>
    </div>
""" + plec(v["bf_per"], v["bf_per_l"])
    return _pag9(lang, "benford", "bf", cos, "benford")


def bayes_pag(lang):
    v = V9[lang]
    cos = capcalera(lang, v["by"], v["by_p"]) + f"""
    <div id="bayes" class="jc-app by">
      <div class="by-ctl">
        {_rang(v["prev"], "by-p", 0, 9, 3, out=False)} <b id="by-p-val"></b>
        {_rang(v["sens"], "by-s", 50, 100, 90, out=False)} <b id="by-s-val"></b>
        {_rang(v["espec"], "by-e", 500, 999, 950, out=False)} <b id="by-e-val"></b>
      </div>
      <canvas class="jc-cv" id="by-cv"></canvas>
      <div class="dn-eines">
        <label class="dn-camp"><input type="checkbox" id="by-pos"> {v["nomes"]}</label>
        <span class="dn-espai"></span>
        <button type="button" class="btn dn-primari" id="by-repeteix">{v["repeteix"]}</button>
        <button type="button" class="btn btn-secondary" id="by-torna">{v["reinicia"]}</button>
      </div>
      <p class="kb-msg" id="by-msg" role="status"></p>
      <dl class="gl-dades" id="by-dades"></dl>
    </div>
""" + plec(v["by_per"], v["by_per_l"])
    return _pag9(lang, "falsos-positivos", "by", cos, "bayes")


def efron_pag(lang):
    v = V9[lang]
    daus = "".join(f'<button type="button" class="ef-tria" data-dau="{d}" aria-label="{d}"></button>' for d in "ABCD")
    cos = capcalera(lang, v["ef"], v["ef_p"]) + f"""
    <div id="efron" class="jc-app ef">
      <div class="ef-daus" role="group" aria-label="{v["ef"]}">{daus}</div>
      <p class="kb-msg" id="ef-msg" role="status"></p>
      <div id="ef-joc" hidden>
        <div class="ef-mesa"><div id="ef-cara-tu"></div><div id="ef-cara-jo"></div></div>
        <div class="dn-accions">
          <button type="button" class="btn dn-primari" data-t="1">{v["tira"]}</button>
          <button type="button" class="btn btn-secondary" data-t="10">{v["tira10"]}</button>
          <button type="button" class="btn btn-secondary" data-t="1000">{v["tira1000"]}</button>
        </div>
        <dl class="gl-dades" id="ef-dades"></dl>
      </div>
      <table class="ef-taula" id="ef-taula"></table>
    </div>
""" + plec(v["ef_per"], v["ef_per_l"])
    return _pag9(lang, "dados-efron", "ef", cos, "efron")


def cromos_pag(lang):
    v = V9[lang]
    cos = capcalera(lang, v["cm"], v["cm_p"]) + f"""
    <div id="cromos" class="jc-app cm">
      <div class="dn-eines">
        <span class="dn-camp">{v["mida"]}</span>{seg("data-n", [(10, 10), (50, 50), (200, 200), (500, 500)], v["mida"])}
      </div>
      <div class="cm-album" id="cm-album"></div>
      <div class="dn-accions">
        <button type="button" class="btn dn-primari" id="cm-sobre">{v["sobre"]}</button>
        <button type="button" class="btn btn-secondary" id="cm-omple">{v["cmple"]}</button>
        <button type="button" class="btn btn-secondary" id="cm-nou">{v["cnou"]}</button>
        <button type="button" class="btn btn-secondary" id="cm-sim">{v["csim"]}</button>
      </div>
      <p class="kb-msg" id="cm-msg" role="status"></p>
      <dl class="gl-dades" id="cm-dades"></dl>
      <div id="cm-hist-w" hidden>
        <p class="qc-estat" id="cm-hist-t"></p>
        <canvas class="jc-cv" id="cm-cv"></canvas>
        <dl class="gl-dades" id="cm-hist-d"></dl>
      </div>
    </div>
""" + plec(v["cm_per"], v["cm_per_l"])
    return _pag9(lang, "cromos", "cm", cos, "cromos")


def secretaria_pag(lang):
    v = V9[lang]
    cos = capcalera(lang, v["sc"], v["sc_p"]) + f"""
    <div id="secretaria" class="jc-app sc" data-tab="joc">
      <div class="dn-eines">
        {seg("data-tab", [("joc", v["joc"]), ("est", v["est"])], v["sc"])}
      </div>
      <div data-sols="joc">
        <div class="dn-eines"><span class="dn-camp">{v["cands"]}</span>{seg("data-n", [(10, 10), (20, 20), (40, 40)], v["cands"])}</div>
        <p class="qc-estat" id="sc-cand"></p>
        <div class="sc-fila" id="sc-fila"></div>
        <p class="kb-msg" id="sc-msg" role="status"></p>
        <div class="dn-accions">
          <button type="button" class="btn dn-primari" id="sc-tria">{v["contracta"]}</button>
          <button type="button" class="btn btn-secondary" id="sc-seg">{v["seg"]}</button>
          <button type="button" class="btn btn-secondary" id="sc-nova">{v["nova"]}</button>
        </div>
        <dl class="gl-dades" id="sc-dades"></dl>
      </div>
      <div data-sols="est">
        <div class="dn-eines">
          {_rang(v["cands"], "sc-n", 5, 100, 20, out=False)} <b id="sc-n-val"></b>
          {_rang(v["salta"], "sc-r", 0, 19, 7, out=False)} <b id="sc-r-val"></b>
          <span class="dn-espai"></span>
          <button type="button" class="btn dn-primari" id="sc-sim">{v["sim"]}</button>
        </div>
        <canvas class="jc-cv" id="sc-cv"></canvas>
        <p class="kb-msg ok" id="sc-e-msg" role="status"></p>
        <dl class="gl-dades" id="sc-e-dades"></dl>
      </div>
    </div>
""" + plec(v["sc_per"], v["sc_per_l"])
    return _pag9(lang, "secretaria", "sc", cos, "secretaria")


def dhondt_pag(lang):
    v = V9[lang]
    cos = capcalera(lang, v["dh"], v["dh_p"]) + f"""
    <div id="dhondt" class="jc-app dh" data-tab="rep">
      <div class="dn-eines">
        {seg("data-tab", [("rep", v["rep"]), ("cond", v["cond"])], v["dh"])}
      </div>
      <div data-sols="rep">
        <div class="dn-eines"><span class="dn-camp">{v["pre"]}</span>{seg("data-pre", [("a", v["pa"]), ("b", v["pb"]), ("c", v["pcc"])], v["pre"])}</div>
        <div class="dh-vots" id="dh-vots"></div>
        <div class="dn-eines">
          {_rang(v["escons"], "dh-e", 1, 40, 7, out=False)} <b id="dh-e-val"></b>
          <span class="dn-camp">{v["llindar"]}</span>{seg("data-u", [(0, v["cap_u"]), (3, "3 %"), (5, "5 %")], v["llindar"])}
        </div>
        <div class="dh-taula-w"><table class="dh-res" id="dh-res"></table></div>
        <p class="kb-msg" id="dh-msg" role="status"></p>
        <div class="dh-taula-w"><table class="dh-q" id="dh-q"></table></div>
      </div>
      <div data-sols="cond">
        <div class="dn-eines"><span class="dn-camp">{v["pre"]}</span>{seg("data-cpre", [("cicle", v["cic"]), ("tres", v["tres"]), ("clar", v["clar"])], v["pre"])}</div>
        <table class="dh-g" id="dh-g"></table>
        <div id="dh-c"></div>
        <p class="kb-msg" id="dh-c-msg" role="status"></p>
      </div>
    </div>
""" + plec(v["dh_per"], v["dh_per_l"])
    return _pag9(lang, "votaciones", "dh", cos, "dhondt")


NOUS9 = (("pi", pi_pag), ("numero-aureo", auri_pag), ("triangulo-pascal", pascal_pag), ("kaprekar", kaprekar_pag),
         ("trucos-cifras", trucs_pag), ("numeros-grandes", grans_pag), ("benford", benford_pag), ("falsos-positivos", bayes_pag),
         ("dados-efron", efron_pag), ("cromos", cromos_pag), ("secretaria", secretaria_pag), ("votaciones", dhondt_pag))
FITXES9 = (("pi", "pi"), ("numero-aureo", "au"), ("triangulo-pascal", "pc"), ("kaprekar", "kp"), ("trucos-cifras", "tr"), ("numeros-grandes", "gn"),
           ("benford", "bf"), ("falsos-positivos", "by"), ("dados-efron", "ef"), ("cromos", "cm"), ("secretaria", "sc"), ("votaciones", "dh"))



# ─── Tanda 5 del catàleg, «Física i matemàtica d'avui» (l'Àlex, 16/12/2026: «sigue con la siguiente tanda»).
V10 = {
    "es": {
        "sec": "Física y matemática de hoy",
        "juga": "Empezar", "atura": "Parar", "reinicia": "Empezar de nuevo",
        "pdb": "El péndulo doble", "pdb_sub": "caos: dos casi iguales que se separan",
        "pdb_desc": "Dos péndulos dobles que empiezan con una milésima de grado de diferencia. A los pocos segundos ya no se parecen en nada: es el caos determinista.",
        "pdb_p": "Arrastra la bola de abajo para elegir la posición inicial y suelta los dos péndulos a la vez.",
        "solta": "Soltar", "dif": "Diferencia inicial",
        "pdb_per": "Por qué es caótico", "pdb_per_l": [
            "No hay nada al azar: las ecuaciones deciden exactamente lo que pasará. Pero una diferencia minúscula al principio crece muy deprisa, y a la larga es imposible predecir el movimiento.",
            "Es la sensibilidad a las condiciones iniciales. Edward Lorenz la descubrió en 1963 con un modelo del tiempo atmosférico, y de una charla suya de 1972 viene el nombre de «efecto mariposa».",
            "Las ecuaciones del péndulo doble no tienen una fórmula que las resuelva: aquí se calculan paso a paso (método de Runge-Kutta, 400 pasos por segundo).",
            "Con ángulos pequeños el péndulo doble es casi regular, como dos péndulos acoplados. El caos aparece cuando se suelta desde arriba.",
        ],
        "ol": "La ola de péndulos", "ol_sub": "quince péndulos que dibujan serpientes y ondas",
        "ol_desc": "Quince péndulos de longitudes elegidas con cuidado: forman una serpiente, ondas, dos filas que se cruzan… y a los 60 segundos vuelven a estar alineados.",
        "ol_p": "Ponlos en marcha y mira qué figuras forman. Puedes verlos desde arriba o de lado, ir más deprisa o mover el tiempo a mano.",
        "dalt": "Desde arriba", "costat": "De lado", "temps": "Tiempo", "vel": "Velocidad",
        "ol_per": "Cómo está hecho", "ol_per_l": [
            "En 60 segundos, el primer péndulo hace 51 oscilaciones, el segundo 52… y el último 65. Como el periodo de un péndulo es T = 2π√(L/g), cada longitud se calcula con L = g · (T/2π)².",
            "A los 30 s, los péndulos pares han hecho medio ciclo más o menos que los impares: quedan en dos filas. A los 20 s, en tres grupos. A los 60 s todos han hecho un número entero de oscilaciones y vuelven a estar alineados.",
            "Las ondas que se ven no viajan de verdad: cada péndulo va a lo suyo. Es un efecto de las fases, como el muaré o las ruedas de los coches que en las películas parecen girar hacia atrás.",
            "Es un montaje clásico de demostración en las facultades de física. En el real, el rozamiento hace que las figuras se vayan apagando.",
        ],
        "dz": "El efecto Dzhanibékov", "dz_sub": "girar alrededor del eje intermedio",
        "dz_desc": "Un libro que gira solo en el espacio. Alrededor de su eje largo o del corto gira tranquilo; alrededor del intermedio, de vez en cuando da media vuelta sin que nadie lo toque.",
        "dz_p": "Elige el eje alrededor del que empieza a girar el libro y mira si se mantiene.",
        "llarg": "Eje largo", "mig": "Eje intermedio", "curt": "Eje corto",
        "dz_per": "La raqueta de tenis", "dz_per_l": [
            "En 1985, en la estación espacial Saliut 7, el cosmonauta Vladímir Dzhanibékov vio que una tuerca de mariposa que salía girando daba la vuelta cada pocos segundos.",
            "Se llama también teorema de la raqueta de tenis: lanza una raqueta girando con la cara hacia arriba y, casi siempre, da además media vuelta.",
            "Todo objeto tiene tres ejes principales con tres momentos de inercia. El giro alrededor del de mayor momento y del de menor es estable; alrededor del intermedio, una perturbación pequeña crece y el objeto se voltea.",
            "Lo explican las ecuaciones de Euler del sólido rígido, del siglo XVIII. Si el objeto pierde energía, como le pasó al satélite Explorer 1 en 1958, solo queda estable el eje de mayor momento.",
        ],
        "bl": "Billares matemáticos", "bl_sub": "rebotes en un rectángulo, una elipse y un estadio",
        "bl_desc": "Una bola que rebota sin rozamiento. En una mesa elíptica, si pasa por un foco vuelve siempre a pasar por el otro; en forma de estadio, el movimiento es caótico.",
        "bl_p": "Arrastra desde un punto de la mesa para lanzar la bola. Cambia de mesa y de número de rebotes.",
        "rect": "Rectángulo", "elip": "Elipse", "est": "Estadio", "rebots": "Rebotes", "focus": "Desde un foco", "atzar": "Al azar", "doble": "Dos tiros casi iguales",
        "bl_per": "Lo que pasa en cada mesa", "bl_per_l": [
            "Al rebotar, el ángulo de salida es igual al de llegada. En el rectángulo se puede «desdoblar» la mesa: en vez de rebotar, la bola sigue recta por copias reflejadas de la mesa.",
            "En la elipse, la recta que une un punto con los dos focos forma ángulos iguales con el borde. Por eso un tiro que pasa por un foco rebota hacia el otro.",
            "Si no pasa por un foco, la trayectoria queda encerrada por una curva con los mismos focos (una elipse o una hipérbola más pequeña), que se llama cáustica.",
            "El estadio (dos semicírculos unidos por segmentos) es caótico: Leonid Bunimovich lo demostró en 1979. Dos tiros casi iguales se separan enseguida.",
        ],
        "es": "Espejos y luz", "es_sub": "parábolas, elipses y la curva de la taza de café",
        "es_desc": "Rayos de luz que se reflejan en un espejo parabólico (todos al foco), en una elipse (de un foco al otro) y dentro de una taza, donde dibujan una curva brillante.",
        "es_p": "Inclina la luz sobre la parábola, mueve el foco de luz dentro de la elipse o cambia de dónde llega la luz a la taza.",
        "par": "Parábola", "telip": "Elipse", "tassa": "Taza", "ang": "Inclinación", "raigs": "Rayos", "posfocus": "Poner en el foco", "lpar": "Luz paralela", "lvora": "Luz en el borde",
        "es_per": "Por qué se juntan", "es_per_l": [
            "En un espejo, el rayo sale con el mismo ángulo con que llega. Cada curva tiene una propiedad que hace que muchos rayos acaben en el mismo sitio.",
            "La parábola refleja todos los rayos paralelos a su eje hacia el foco. Funciona también al revés: una luz en el foco sale en un haz paralelo, como en los faros.",
            "La elipse refleja los rayos que salen de un foco hacia el otro, y como todos recorren la misma distancia, llegan a la vez: por eso funciona también con el sonido.",
            "En un círculo los rayos no se juntan en un punto, sino que se acumulan en una curva, una cáustica (del griego «que quema»). Con luz paralela es una nefroide; con la luz en el borde, una cardioide.",
        ],
        "vl": "La pila de bloques", "vl_sub": "sobresalir de la mesa tanto como quieras",
        "vl_desc": "Apila bloques iguales en el borde de una mesa para que el de arriba sobresalga lo máximo. Con cuatro ya queda entero fuera, y con más se puede llegar tan lejos como se quiera.",
        "vl_p": "Arrastra los bloques hacia la derecha sin que la pila se caiga. Los puntos marcan el centro de gravedad de los bloques de encima.",
        "blocs": "Bloques", "opt": "Pila óptima", "recte": "Apilar recto",
        "vl_per": "La serie armónica", "vl_per_l": [
            "Una pila aguanta si, en cada nivel, el centro de gravedad de todos los bloques de encima queda sobre el bloque de debajo, y el de toda la pila sobre la mesa.",
            "La mejor pila con un bloque por nivel sobresale 1/2 + 1/4 + 1/6 + … + 1/(2n) = Hₙ/2, la mitad de la serie armónica.",
            "Con 4 bloques sobresale 25/24, más de un bloque entero. Con 31, más de dos bloques. Y como la serie armónica no tiene límite (Nicolás de Oresme lo demostró en el siglo XIV), se puede llegar tan lejos como se quiera… con muchísimos bloques.",
            "Si se permite poner varios bloques en un mismo nivel, se llega bastante más lejos: Mike Paterson y Uri Zwick lo estudiaron en 2006.",
        ],
        "ke": "Órbitas y leyes de Kepler", "ke_sub": "lanzar planetas y barrer áreas iguales",
        "ke_desc": "Lanza un planeta alrededor del Sol y mira su órbita: una elipse con el Sol en un foco, que barre áreas iguales en tiempos iguales.",
        "ke_p": "Arrastra desde un punto para lanzar el planeta con esa velocidad, o elige una órbita de ejemplo.",
        "circ": "Circular", "kelip": "Elíptica", "exc": "Muy alargada", "escapa": "Escapa",
        "ke_per": "Las tres leyes", "ke_per_l": [
            "Johannes Kepler las dedujo de las observaciones de Tycho Brahe: las dos primeras en 1609 y la tercera en 1619.",
            "Primera: las órbitas son elipses con el Sol en un foco. Segunda: la línea del Sol al planeta barre áreas iguales en tiempos iguales, así que el planeta va más deprisa cerca del Sol.",
            "Tercera: el cuadrado del periodo es proporcional al cubo del semieje mayor, T² / a³ = constante. En las unidades de la simulación, esa constante es 4π².",
            "Isaac Newton demostró en 1687 que las tres salen de una sola ley de la gravedad, que disminuye con el cuadrado de la distancia. Es lo que calcula la simulación, paso a paso.",
            "Si el planeta va demasiado deprisa, no vuelve: su camino es una hipérbola.",
        ],
        "so": "El problema del sofá", "so_sub": "el sofá más grande que gira una esquina",
        "so_desc": "¿Cuál es el sofá de mayor área que puede girar la esquina de un pasillo de anchura 1? Mira pasar el cuadrado, el semicírculo y el sofá de Hammersley.",
        "so_p": "Elige un sofá y llévalo por el pasillo, con el botón o moviendo la barra.",
        "squad": "Cuadrado", "ssemi": "Semicírculo", "sham": "Hammersley", "pos": "Posición",
        "so_per": "Un problema de 1966", "so_per_l": [
            "Lo propuso Leo Moser en 1966: un pasillo de anchura 1 con un giro en ángulo recto, y un sofá rígido que hay que pasar sin levantarlo.",
            "John Hammersley encontró en 1968 un sofá de área π/2 + 2/π ≈ 2,2074, con un agujero semicircular para la esquina. Joseph Gerver encontró en 1992 uno algo mayor, de área ≈ 2,2195.",
            "Se sabía que el mejor no podía pasar de 2,37 (Kallus y Romik, 2018). En 2024, Jineon Baek presentó una demostración, de más de cien páginas, de que el sofá de Gerver es el mayor posible.",
            "Es un buen ejemplo de pregunta fácil de entender que tardó casi 60 años en tener respuesta.",
        ],
        "rs": "RSA con números pequeños", "rs_sub": "la clave pública y por qué cuesta romperla",
        "rs_desc": "Elige dos primos, construye una clave pública y una privada, cifra un mensaje letra a letra y descubre por qué romperlo es lo mismo que factorizar.",
        "rs_p": "Elige los primos p y q y escribe un mensaje. Después intenta romper la clave factorizando n.",
        "pq": "Primos", "missatge": "Mensaje", "num": "Letras como números (espacio = 0, A = 1…)", "xifrat": "Cifrado", "desxifrat": "Descifrado",
        "trenca": "Romper la clave", "factoritza": "Factorizar", "gran": "Probar con uno más grande",
        "rs_per": "Cómo funciona", "rs_per_l": [
            "Se multiplican dos primos, n = p · q, y se elige e sin divisores comunes con φ(n) = (p − 1)(q − 1). La clave privada d cumple e · d ≡ 1 (mod φ(n)).",
            "Para cifrar un número m se calcula c = mᵉ mod n; para descifrar, m = cᵈ mod n. Funciona por el teorema de Euler. Cualquiera puede cifrar con (n, e), pero solo quien tiene d puede descifrar.",
            "Para calcular d hace falta φ(n), y para eso hay que saber p y q. Multiplicar es fácil; factorizar un número de más de 600 cifras, como los que se usan hoy, no lo sabe hacer nadie en un tiempo razonable.",
            "Lo publicaron Ron Rivest, Adi Shamir y Leonard Adleman en 1977. Clifford Cocks había tenido la misma idea en 1973 en el servicio de inteligencia británico, pero fue secreto hasta 1997.",
            "Un ordenador cuántico lo bastante grande podría factorizar deprisa con el algoritmo de Peter Shor (1994). Por eso ya se preparan otros sistemas.",
        ],
        "dc": "Dígitos de control", "dc_sub": "la letra del DNI, el ISBN y el IBAN",
        "dc_desc": "La letra del DNI, el último dígito de un ISBN y los dos del IBAN sirven para detectar errores al copiar un número. Cambia una cifra y mira si se detecta.",
        "dc_p": "Escribe un número o usa uno de ejemplo, y estropéalo cambiando una cifra o intercambiando dos seguidas.",
        "dni": "DNI", "isbn": "ISBN", "iban": "IBAN", "nou": "Otro ejemplo", "canvi": "Cambiar una cifra", "gira": "Intercambiar dos seguidas",
        "dc_per": "Cómo detectan errores", "dc_per_l": [
            "DNI: la letra es el resto de dividir el número entre 23, traducido con la tabla TRWAGMYFPDXBNJZSQVHLCKE. Como 23 es primo, detecta cualquier cifra cambiada.",
            "ISBN-13: las cifras se suman con pesos 1, 3, 1, 3… y la última hace que el total sea múltiplo de 10. Detecta cualquier cifra cambiada, pero no un intercambio de dos cifras seguidas que se diferencien en 5. El ISBN antiguo, de 10 cifras, usaba el resto entre 11 y detectaba los dos errores (por eso a veces acababa en X, que vale 10).",
            "IBAN: se pasan las cuatro primeras posiciones al final, las letras se cambian por números (A = 10, B = 11…) y el resto al dividir entre 97 tiene que ser 1. Detecta cualquier cifra cambiada y cualquier intercambio de dos seguidas.",
            "Los códigos QR van más allá: con los códigos de Reed-Solomon no solo detectan errores, también los corrigen. En el nivel más alto se lee aunque falte casi un 30 %.",
            "Los números de ejemplo de esta página son inventados.",
        ],
        "vj": "El viajante de comercio", "vj_sub": "la ruta más corta y por qué cuesta tanto",
        "vj_desc": "Pon ciudades en un mapa y busca la ruta más corta que pasa por todas y vuelve al principio. Con 10 ciudades hay 181 440 rutas; con 20, más de 60 000 billones.",
        "vj_p": "Toca el mapa para poner ciudades y compara el vecino más cercano, la mejora deshaciendo cruces y la mejor ruta posible.",
        "vei": "Vecino más cercano", "vopt": "Deshacer cruces", "forca": "La mejor (probarlas todas)", "vatzar": "Ciudades al azar", "buida": "Borrar",
        "vj_per": "Un problema difícil", "vj_per_l": [
            "Con n ciudades hay (n − 1)!/2 rutas distintas. Probarlas todas se vuelve imposible enseguida: con 20 ciudades son unos 6 · 10¹⁶.",
            "No se conoce ningún método rápido que encuentre siempre la mejor ruta. Es un problema NP-difícil, y saber si existe ese método es la pregunta «P frente a NP», uno de los siete problemas del milenio, con un millón de dólares de premio.",
            "En la práctica se usan aproximaciones: el vecino más cercano y luego mejoras como el 2-opt, que deshace los cruces (una ruta óptima nunca se cruza).",
            "Con métodos muy refinados se han resuelto exactamente casos enormes: en 2006, uno de 85 900 ciudades con el programa Concorde.",
        ],
        "xn": "Una red neuronal mínima", "xn_sub": "cómo aprende a separar puntos",
        "xn_desc": "Una red neuronal pequeña aprende a separar puntos de dos colores ajustando sus pesos con el descenso del gradiente. Una sola neurona solo sabe hacer rectas.",
        "xn_p": "Elige unos datos y el tamaño de la red, y pulsa «Entrenar». El color de fondo es lo que la red cree en cada zona.",
        "drecta": "Recta", "dcercle": "Círculo", "dxor": "XOR", "neur": "Neuronas ocultas", "una": "Ninguna (1 neurona)", "entrena": "Entrenar", "color": "Color", "c1": "Naranja", "c0": "Verde",
        "xn_per": "Lo que hace la red", "xn_per_l": [
            "Cada neurona hace una suma con pesos de lo que recibe y la pasa por una función que la aplana. La última da un número entre 0 y 1: la confianza en que el punto sea naranja.",
            "Entrenar es mover los pesos poco a poco en la dirección en que más baja el error (el descenso del gradiente). Las derivadas se calculan hacia atrás, capa a capa: es la retropropagación, popularizada en 1986.",
            "Una sola neurona (el perceptrón de Frank Rosenblatt, 1958) solo separa con una recta. Marvin Minsky y Seymour Papert hicieron ver en 1969 que no puede con el XOR. Con una capa oculta, la frontera ya se puede curvar.",
            "Los modelos de inteligencia artificial actuales hacen esto mismo con miles de millones de pesos y muchísimos datos.",
        ],
    },
    "ca": {
        "sec": "Física i matemàtica d'avui",
        "juga": "Comença", "atura": "Atura", "reinicia": "Torna a començar",
        "pdb": "El pèndol doble", "pdb_sub": "caos: dos de gairebé iguals que se separen",
        "pdb_desc": "Dos pèndols dobles que comencen amb una mil·lèsima de grau de diferència. Al cap de pocs segons ja no s'assemblen gens: és el caos determinista.",
        "pdb_p": "Arrossega la bola de baix per triar la posició inicial i deixa anar els dos pèndols alhora.",
        "solta": "Deixa anar", "dif": "Diferència inicial",
        "pdb_per": "Per què és caòtic", "pdb_per_l": [
            "No hi ha res a l'atzar: les equacions decideixen exactament què passarà. Però una diferència minúscula al principi creix molt de pressa, i a la llarga és impossible predir el moviment.",
            "És la sensibilitat a les condicions inicials. Edward Lorenz la va descobrir el 1963 amb un model del temps atmosfèric, i d'una xerrada seva del 1972 ve el nom d'«efecte papallona».",
            "Les equacions del pèndol doble no tenen una fórmula que les resolgui: aquí es calculen pas a pas (mètode de Runge-Kutta, 400 passos per segon).",
            "Amb angles petits el pèndol doble és gairebé regular, com dos pèndols acoblats. El caos apareix quan es deixa anar des de dalt.",
        ],
        "ol": "L'ona de pèndols", "ol_sub": "quinze pèndols que dibuixen serps i ones",
        "ol_desc": "Quinze pèndols de llargades triades amb cura: formen una serp, ones, dues files que es creuen… i als 60 segons tornen a estar alineats.",
        "ol_p": "Posa'ls en marxa i mira quines figures formen. Els pots veure des de dalt o de costat, anar més de pressa o moure el temps a mà.",
        "dalt": "Des de dalt", "costat": "De costat", "temps": "Temps", "vel": "Velocitat",
        "ol_per": "Com està fet", "ol_per_l": [
            "En 60 segons, el primer pèndol fa 51 oscil·lacions, el segon 52… i l'últim 65. Com que el període d'un pèndol és T = 2π√(L/g), cada llargada es calcula amb L = g · (T/2π)².",
            "Als 30 s, els pèndols parells han fet mig cicle més o menys que els senars: queden en dues files. Als 20 s, en tres grups. Als 60 s tots han fet un nombre enter d'oscil·lacions i tornen a estar alineats.",
            "Les ones que es veuen no viatgen de debò: cada pèndol va a la seva. És un efecte de les fases, com el moaré o les rodes dels cotxes que a les pel·lícules semblen girar enrere.",
            "És un muntatge clàssic de demostració a les facultats de física. En el real, el fregament fa que les figures es vagin apagant.",
        ],
        "dz": "L'efecte Djanibékov", "dz_sub": "girar al voltant de l'eix intermedi",
        "dz_desc": "Un llibre que gira sol a l'espai. Al voltant del seu eix llarg o del curt gira tranquil; al voltant de l'intermedi, de tant en tant fa mitja volta sense que ningú el toqui.",
        "dz_p": "Tria l'eix al voltant del qual comença a girar el llibre i mira si es manté.",
        "llarg": "Eix llarg", "mig": "Eix intermedi", "curt": "Eix curt",
        "dz_per": "La raqueta de tennis", "dz_per_l": [
            "El 1985, a l'estació espacial Saliut 7, el cosmonauta Vladímir Djanibékov va veure que una femella de papallona que sortia girant feia la volta cada pocs segons.",
            "També se'n diu teorema de la raqueta de tennis: llança una raqueta girant amb la cara cap amunt i, gairebé sempre, fa a més mitja volta.",
            "Tot objecte té tres eixos principals amb tres moments d'inèrcia. El gir al voltant del de moment més gran i del més petit és estable; al voltant de l'intermedi, una pertorbació petita creix i l'objecte es tomba.",
            "Ho expliquen les equacions d'Euler del sòlid rígid, del segle XVIII. Si l'objecte perd energia, com li va passar al satèl·lit Explorer 1 el 1958, només queda estable l'eix de moment més gran.",
        ],
        "bl": "Billars matemàtics", "bl_sub": "rebots en un rectangle, una el·lipse i un estadi",
        "bl_desc": "Una bola que rebota sense fregament. En una taula el·líptica, si passa per un focus torna sempre a passar per l'altre; en forma d'estadi, el moviment és caòtic.",
        "bl_p": "Arrossega des d'un punt de la taula per llançar la bola. Canvia de taula i de nombre de rebots.",
        "rect": "Rectangle", "elip": "El·lipse", "est": "Estadi", "rebots": "Rebots", "focus": "Des d'un focus", "atzar": "A l'atzar", "doble": "Dos tirs gairebé iguals",
        "bl_per": "El que passa a cada taula", "bl_per_l": [
            "En rebotar, l'angle de sortida és igual al d'arribada. Al rectangle es pot «desplegar» la taula: en comptes de rebotar, la bola segueix recta per còpies reflectides de la taula.",
            "A l'el·lipse, les rectes que uneixen un punt amb els dos focus formen angles iguals amb la vora. Per això un tir que passa per un focus rebota cap a l'altre.",
            "Si no passa per un focus, la trajectòria queda tancada per una corba amb els mateixos focus (una el·lipse o una hipèrbola més petita), que s'anomena càustica.",
            "L'estadi (dos semicercles units per segments) és caòtic: Leonid Bunimóvitx ho va demostrar el 1979. Dos tirs gairebé iguals se separen de seguida.",
        ],
        "es": "Miralls i llum", "es_sub": "paràboles, el·lipses i la corba de la tassa de cafè",
        "es_desc": "Raigs de llum que es reflecteixen en un mirall parabòlic (tots al focus), en una el·lipse (d'un focus a l'altre) i dins d'una tassa, on dibuixen una corba brillant.",
        "es_p": "Inclina la llum sobre la paràbola, mou el focus de llum dins de l'el·lipse o canvia d'on arriba la llum a la tassa.",
        "par": "Paràbola", "telip": "El·lipse", "tassa": "Tassa", "ang": "Inclinació", "raigs": "Raigs", "posfocus": "Posa-la al focus", "lpar": "Llum paral·lela", "lvora": "Llum a la vora",
        "es_per": "Per què s'ajunten", "es_per_l": [
            "En un mirall, el raig surt amb el mateix angle amb què arriba. Cada corba té una propietat que fa que molts raigs acabin al mateix lloc.",
            "La paràbola reflecteix tots els raigs paral·lels al seu eix cap al focus. Funciona també a l'inrevés: una llum al focus surt en un feix paral·lel, com als fars.",
            "L'el·lipse reflecteix els raigs que surten d'un focus cap a l'altre, i com que tots recorren la mateixa distància, hi arriben alhora: per això funciona també amb el so.",
            "En un cercle els raigs no s'ajunten en un punt, sinó que s'acumulen en una corba, una càustica (del grec «que crema»). Amb llum paral·lela és una nefroide; amb la llum a la vora, una cardioide.",
        ],
        "vl": "La pila de blocs", "vl_sub": "sobresortir de la taula tant com vulguis",
        "vl_desc": "Apila blocs iguals a la vora d'una taula perquè el de dalt sobresurti al màxim. Amb quatre ja queda sencer fora, i amb més es pot arribar tan lluny com es vulgui.",
        "vl_p": "Arrossega els blocs cap a la dreta sense que la pila caigui. Els punts marquen el centre de gravetat dels blocs de sobre.",
        "blocs": "Blocs", "opt": "Pila òptima", "recte": "Apila recte",
        "vl_per": "La sèrie harmònica", "vl_per_l": [
            "Una pila aguanta si, a cada nivell, el centre de gravetat de tots els blocs de sobre queda damunt del bloc de sota, i el de tota la pila damunt de la taula.",
            "La millor pila amb un bloc per nivell sobresurt 1/2 + 1/4 + 1/6 + … + 1/(2n) = Hₙ/2, la meitat de la sèrie harmònica.",
            "Amb 4 blocs sobresurt 25/24, més d'un bloc sencer. Amb 31, més de dos blocs. I com que la sèrie harmònica no té límit (Nicolau d'Oresme ho va demostrar al segle XIV), es pot arribar tan lluny com es vulgui… amb moltíssims blocs.",
            "Si es permet posar diversos blocs en un mateix nivell, s'arriba força més lluny: Mike Paterson i Uri Zwick ho van estudiar el 2006.",
        ],
        "ke": "Òrbites i lleis de Kepler", "ke_sub": "llançar planetes i escombrar àrees iguals",
        "ke_desc": "Llança un planeta al voltant del Sol i mira'n l'òrbita: una el·lipse amb el Sol en un focus, que escombra àrees iguals en temps iguals.",
        "ke_p": "Arrossega des d'un punt per llançar el planeta amb aquella velocitat, o tria una òrbita d'exemple.",
        "circ": "Circular", "kelip": "El·líptica", "exc": "Molt allargada", "escapa": "S'escapa",
        "ke_per": "Les tres lleis", "ke_per_l": [
            "Johannes Kepler les va deduir de les observacions de Tycho Brahe: les dues primeres el 1609 i la tercera el 1619.",
            "Primera: les òrbites són el·lipses amb el Sol en un focus. Segona: la línia del Sol al planeta escombra àrees iguals en temps iguals, així que el planeta va més de pressa a prop del Sol.",
            "Tercera: el quadrat del període és proporcional al cub del semieix major, T² / a³ = constant. En les unitats de la simulació, aquesta constant és 4π².",
            "Isaac Newton va demostrar el 1687 que totes tres surten d'una sola llei de la gravetat, que disminueix amb el quadrat de la distància. És el que calcula la simulació, pas a pas.",
            "Si el planeta va massa de pressa, no torna: el seu camí és una hipèrbola.",
        ],
        "so": "El problema del sofà", "so_sub": "el sofà més gran que gira una cantonada",
        "so_desc": "Quin és el sofà d'àrea més gran que pot girar la cantonada d'un passadís d'amplada 1? Mira passar el quadrat, el semicercle i el sofà de Hammersley.",
        "so_p": "Tria un sofà i porta'l pel passadís, amb el botó o movent la barra.",
        "squad": "Quadrat", "ssemi": "Semicercle", "sham": "Hammersley", "pos": "Posició",
        "so_per": "Un problema del 1966", "so_per_l": [
            "El va proposar Leo Moser el 1966: un passadís d'amplada 1 amb un gir en angle recte, i un sofà rígid que s'ha de passar sense aixecar-lo.",
            "John Hammersley va trobar el 1968 un sofà d'àrea π/2 + 2/π ≈ 2,2074, amb un forat semicircular per a la cantonada. Joseph Gerver en va trobar el 1992 un de més gran, d'àrea ≈ 2,2195.",
            "Se sabia que el millor no podia passar de 2,37 (Kallus i Romik, 2018). El 2024, Jineon Baek va presentar una demostració, de més de cent pàgines, que el sofà de Gerver és el més gran possible.",
            "És un bon exemple de pregunta fàcil d'entendre que va trigar gairebé 60 anys a tenir resposta.",
        ],
        "rs": "RSA amb nombres petits", "rs_sub": "la clau pública i per què costa trencar-la",
        "rs_desc": "Tria dos primers, construeix una clau pública i una de privada, xifra un missatge lletra a lletra i descobreix per què trencar-lo és el mateix que factoritzar.",
        "rs_p": "Tria els primers p i q i escriu un missatge. Després intenta trencar la clau factoritzant n.",
        "pq": "Primers", "missatge": "Missatge", "num": "Lletres com a nombres (espai = 0, A = 1…)", "xifrat": "Xifrat", "desxifrat": "Desxifrat",
        "trenca": "Trencar la clau", "factoritza": "Factoritza", "gran": "Prova amb un de més gran",
        "rs_per": "Com funciona", "rs_per_l": [
            "Es multipliquen dos primers, n = p · q, i es tria e sense divisors comuns amb φ(n) = (p − 1)(q − 1). La clau privada d compleix e · d ≡ 1 (mod φ(n)).",
            "Per xifrar un nombre m es calcula c = mᵉ mod n; per desxifrar, m = cᵈ mod n. Funciona pel teorema d'Euler. Qualsevol pot xifrar amb (n, e), però només qui té d pot desxifrar.",
            "Per calcular d cal φ(n), i per això cal saber p i q. Multiplicar és fàcil; factoritzar un nombre de més de 600 xifres, com els que es fan servir avui, no ho sap fer ningú en un temps raonable.",
            "El van publicar Ron Rivest, Adi Shamir i Leonard Adleman el 1977. Clifford Cocks havia tingut la mateixa idea el 1973 al servei d'intel·ligència britànic, però va ser secret fins al 1997.",
            "Un ordinador quàntic prou gran podria factoritzar de pressa amb l'algorisme de Peter Shor (1994). Per això ja es preparen altres sistemes.",
        ],
        "dc": "Dígits de control", "dc_sub": "la lletra del DNI, l'ISBN i l'IBAN",
        "dc_desc": "La lletra del DNI, l'últim dígit d'un ISBN i els dos de l'IBAN serveixen per detectar errors en copiar un número. Canvia una xifra i mira si es detecta.",
        "dc_p": "Escriu un número o fes-ne servir un d'exemple, i espatlla'l canviant una xifra o intercanviant-ne dues de seguides.",
        "dni": "DNI", "isbn": "ISBN", "iban": "IBAN", "nou": "Un altre exemple", "canvi": "Canvia una xifra", "gira": "Intercanvia'n dues de seguides",
        "dc_per": "Com detecten errors", "dc_per_l": [
            "DNI: la lletra és el residu de dividir el número entre 23, traduït amb la taula TRWAGMYFPDXBNJZSQVHLCKE. Com que 23 és primer, detecta qualsevol xifra canviada.",
            "ISBN-13: les xifres se sumen amb pesos 1, 3, 1, 3… i l'última fa que el total sigui múltiple de 10. Detecta qualsevol xifra canviada, però no un intercanvi de dues xifres seguides que es diferenciïn en 5. L'ISBN antic, de 10 xifres, feia servir el residu entre 11 i detectava tots dos errors (per això de vegades acabava en X, que val 10).",
            "IBAN: es passen les quatre primeres posicions al final, les lletres es canvien per nombres (A = 10, B = 11…) i el residu en dividir entre 97 ha de ser 1. Detecta qualsevol xifra canviada i qualsevol intercanvi de dues de seguides.",
            "Els codis QR van més enllà: amb els codis de Reed-Solomon no només detecten errors, també els corregeixen. Al nivell més alt es llegeix encara que en falti gairebé un 30 %.",
            "Els números d'exemple d'aquesta pàgina són inventats.",
        ],
        "vj": "El viatjant de comerç", "vj_sub": "la ruta més curta i per què costa tant",
        "vj_desc": "Posa ciutats en un mapa i busca la ruta més curta que passa per totes i torna al principi. Amb 10 ciutats hi ha 181 440 rutes; amb 20, més de 60 000 bilions.",
        "vj_p": "Toca el mapa per posar ciutats i compara el veí més proper, la millora desfent encreuaments i la millor ruta possible.",
        "vei": "Veí més proper", "vopt": "Desfés encreuaments", "forca": "La millor (provar-les totes)", "vatzar": "Ciutats a l'atzar", "buida": "Esborra",
        "vj_per": "Un problema difícil", "vj_per_l": [
            "Amb n ciutats hi ha (n − 1)!/2 rutes diferents. Provar-les totes es torna impossible de seguida: amb 20 ciutats en són unes 6 · 10¹⁶.",
            "No es coneix cap mètode ràpid que trobi sempre la millor ruta. És un problema NP-difícil, i saber si existeix aquest mètode és la pregunta «P contra NP», un dels set problemes del mil·lenni, amb un milió de dòlars de premi.",
            "A la pràctica es fan servir aproximacions: el veí més proper i després millores com el 2-opt, que desfà els encreuaments (una ruta òptima no es creua mai).",
            "Amb mètodes molt refinats s'han resolt exactament casos enormes: el 2006, un de 85 900 ciutats amb el programa Concorde.",
        ],
        "xn": "Una xarxa neuronal mínima", "xn_sub": "com aprèn a separar punts",
        "xn_desc": "Una xarxa neuronal petita aprèn a separar punts de dos colors ajustant els seus pesos amb el descens del gradient. Una sola neurona només sap fer rectes.",
        "xn_p": "Tria unes dades i la mida de la xarxa, i prem «Entrena». El color de fons és el que la xarxa creu a cada zona.",
        "drecta": "Recta", "dcercle": "Cercle", "dxor": "XOR", "neur": "Neurones amagades", "una": "Cap (1 neurona)", "entrena": "Entrena", "color": "Color", "c1": "Taronja", "c0": "Verd",
        "xn_per": "El que fa la xarxa", "xn_per_l": [
            "Cada neurona fa una suma amb pesos del que rep i la passa per una funció que l'aplana. L'última dona un nombre entre 0 i 1: la confiança que el punt sigui taronja.",
            "Entrenar és moure els pesos a poc a poc en la direcció en què més baixa l'error (el descens del gradient). Les derivades es calculen cap enrere, capa a capa: és la retropropagació, popularitzada el 1986.",
            "Una sola neurona (el perceptró de Frank Rosenblatt, 1958) només separa amb una recta. Marvin Minsky i Seymour Papert van fer veure el 1969 que no pot amb la XOR. Amb una capa amagada, la frontera ja es pot corbar.",
            "Els models d'intel·ligència artificial actuals fan això mateix amb milers de milions de pesos i moltíssimes dades.",
        ],
    },
    "en": {
        "sec": "Physics and today's mathematics",
        "juga": "Start", "atura": "Stop", "reinicia": "Start again",
        "pdb": "The double pendulum", "pdb_sub": "chaos: two almost equal ones drift apart",
        "pdb_desc": "Two double pendulums that start a thousandth of a degree apart. After a few seconds they look nothing alike: this is deterministic chaos.",
        "pdb_p": "Drag the lower bob to choose the starting position and release both pendulums at once.",
        "solta": "Release", "dif": "Starting difference",
        "pdb_per": "Why it is chaotic", "pdb_per_l": [
            "Nothing is random: the equations decide exactly what will happen. But a tiny difference at the start grows very fast, and in the long run the motion cannot be predicted.",
            "This is sensitivity to initial conditions. Edward Lorenz discovered it in 1963 with a weather model, and a talk of his in 1972 gave it the name “butterfly effect”.",
            "The double pendulum's equations have no formula that solves them: here they are computed step by step (Runge–Kutta method, 400 steps per second).",
            "With small angles the double pendulum is almost regular, like two coupled pendulums. Chaos appears when it is released from high up.",
        ],
        "ol": "The pendulum wave", "ol_sub": "fifteen pendulums drawing snakes and waves",
        "ol_desc": "Fifteen pendulums with carefully chosen lengths: they form a snake, waves, two crossing rows… and after 60 seconds they line up again.",
        "ol_p": "Set them going and watch the patterns. You can view them from above or from the side, speed them up, or move time by hand.",
        "dalt": "From above", "costat": "From the side", "temps": "Time", "vel": "Speed",
        "ol_per": "How it is built", "ol_per_l": [
            "In 60 seconds, the first pendulum swings 51 times, the second 52… and the last 65. Since a pendulum's period is T = 2π√(L/g), each length is worked out with L = g · (T/2π)².",
            "At 30 s, the even pendulums have done half a cycle more or less than the odd ones: they form two rows. At 20 s, three groups. At 60 s every pendulum has done a whole number of swings and they line up again.",
            "The waves you see do not really travel: each pendulum goes its own way. It is an effect of the phases, like moiré patterns or car wheels that seem to turn backwards in films.",
            "It is a classic demonstration in physics departments. In the real one, friction makes the patterns fade out.",
        ],
        "dz": "The Dzhanibekov effect", "dz_sub": "spinning about the intermediate axis",
        "dz_desc": "A book spinning freely in space. About its long or short axis it spins calmly; about the intermediate one, every so often it turns half over with nobody touching it.",
        "dz_p": "Choose the axis the book starts spinning about and see whether it stays that way.",
        "llarg": "Long axis", "mig": "Intermediate axis", "curt": "Short axis",
        "dz_per": "The tennis racket", "dz_per_l": [
            "In 1985, on the Salyut 7 space station, cosmonaut Vladimir Dzhanibekov saw that a wing nut spinning off its bolt flipped over every few seconds.",
            "It is also called the tennis racket theorem: toss a racket spinning with its face up and it nearly always turns half over as well.",
            "Every object has three principal axes with three moments of inertia. Spin about the axis with the largest or smallest moment is stable; about the intermediate one, a small wobble grows and the object flips.",
            "Euler's rigid-body equations, from the 18th century, explain it. If the object loses energy, as happened to the Explorer 1 satellite in 1958, only the axis with the largest moment stays stable.",
        ],
        "bl": "Mathematical billiards", "bl_sub": "bouncing in a rectangle, an ellipse and a stadium",
        "bl_desc": "A ball bouncing with no friction. On an elliptical table, if it passes through one focus it always passes through the other; on a stadium-shaped table, the motion is chaotic.",
        "bl_p": "Drag from a point on the table to shoot the ball. Change the table and the number of bounces.",
        "rect": "Rectangle", "elip": "Ellipse", "est": "Stadium", "rebots": "Bounces", "focus": "From a focus", "atzar": "Random", "doble": "Two almost equal shots",
        "bl_per": "What happens on each table", "bl_per_l": [
            "On a bounce, the outgoing angle equals the incoming one. In the rectangle you can “unfold” the table: instead of bouncing, the ball goes straight on through mirrored copies of the table.",
            "In the ellipse, the lines from a point to the two foci make equal angles with the edge. That is why a shot through one focus bounces towards the other.",
            "If it misses the foci, the path stays inside a curve with the same foci (a smaller ellipse or a hyperbola), called a caustic.",
            "The stadium (two semicircles joined by straight segments) is chaotic: Leonid Bunimovich proved it in 1979. Two almost equal shots soon drift apart.",
        ],
        "es": "Mirrors and light", "es_sub": "parabolas, ellipses and the coffee-cup curve",
        "es_desc": "Light rays reflecting in a parabolic mirror (all to the focus), in an ellipse (from one focus to the other) and inside a cup, where they draw a bright curve.",
        "es_p": "Tilt the light over the parabola, move the light source inside the ellipse, or change where the light enters the cup.",
        "par": "Parabola", "telip": "Ellipse", "tassa": "Cup", "ang": "Tilt", "raigs": "Rays", "posfocus": "Put it at the focus", "lpar": "Parallel light", "lvora": "Light on the rim",
        "es_per": "Why they meet", "es_per_l": [
            "In a mirror, a ray leaves at the same angle it arrives. Each curve has a property that sends many rays to the same place.",
            "The parabola reflects every ray parallel to its axis towards the focus. It also works the other way: a light at the focus leaves as a parallel beam, as in headlights.",
            "The ellipse reflects rays from one focus to the other, and since they all travel the same distance, they arrive together: that is why it works for sound too.",
            "In a circle the rays do not meet at one point; they pile up along a curve, a caustic (from the Greek for “burning”). With parallel light it is a nephroid; with the light on the rim, a cardioid.",
        ],
        "vl": "The block stack", "vl_sub": "overhang the table as far as you like",
        "vl_desc": "Stack identical blocks on the edge of a table so the top one sticks out as far as possible. With four it is already entirely beyond the edge, and with more you can go as far as you like.",
        "vl_p": "Drag the blocks to the right without the stack falling. The dots mark the centre of mass of the blocks above.",
        "blocs": "Blocks", "opt": "Best stack", "recte": "Stack straight",
        "vl_per": "The harmonic series", "vl_per_l": [
            "A stack stands if, at every level, the centre of mass of all the blocks above lies over the block below, and that of the whole stack lies over the table.",
            "The best stack with one block per level overhangs 1/2 + 1/4 + 1/6 + … + 1/(2n) = Hₙ/2, half the harmonic series.",
            "With 4 blocks it overhangs 25/24, more than a whole block. With 31, more than two blocks. And since the harmonic series has no limit (Nicole Oresme proved it in the 14th century), you can go as far as you like… with a huge number of blocks.",
            "If several blocks may share a level, you can go much further: Mike Paterson and Uri Zwick studied this in 2006.",
        ],
        "ke": "Orbits and Kepler's laws", "ke_sub": "launching planets and sweeping equal areas",
        "ke_desc": "Launch a planet around the Sun and watch its orbit: an ellipse with the Sun at one focus, sweeping equal areas in equal times.",
        "ke_p": "Drag from a point to launch the planet with that velocity, or choose an example orbit.",
        "circ": "Circular", "kelip": "Elliptical", "exc": "Very elongated", "escapa": "Escapes",
        "ke_per": "The three laws", "ke_per_l": [
            "Johannes Kepler worked them out from Tycho Brahe's observations: the first two in 1609 and the third in 1619.",
            "First: orbits are ellipses with the Sun at one focus. Second: the line from the Sun to the planet sweeps equal areas in equal times, so the planet moves faster near the Sun.",
            "Third: the square of the period is proportional to the cube of the semi-major axis, T² / a³ = constant. In the simulation's units, that constant is 4π².",
            "Isaac Newton showed in 1687 that all three follow from a single law of gravity that weakens with the square of the distance. That is what the simulation computes, step by step.",
            "If the planet is too fast, it does not come back: its path is a hyperbola.",
        ],
        "so": "The moving sofa problem", "so_sub": "the largest sofa that turns a corner",
        "so_desc": "What is the largest-area sofa that can turn the corner of a hallway of width 1? Watch the square, the semicircle and Hammersley's sofa go through.",
        "so_p": "Choose a sofa and move it along the hallway, with the button or by dragging the slider.",
        "squad": "Square", "ssemi": "Semicircle", "sham": "Hammersley", "pos": "Position",
        "so_per": "A problem from 1966", "so_per_l": [
            "Leo Moser posed it in 1966: a hallway of width 1 with a right-angled turn, and a rigid sofa that must get through without being lifted.",
            "John Hammersley found a sofa of area π/2 + 2/π ≈ 2.2074 in 1968, with a semicircular hole for the corner. Joseph Gerver found a slightly larger one in 1992, of area ≈ 2.2195.",
            "It was known that the best could not exceed 2.37 (Kallus and Romik, 2018). In 2024, Jineon Baek presented a proof, over a hundred pages long, that Gerver's sofa is the largest possible.",
            "It is a good example of a question that is easy to understand and took almost 60 years to answer.",
        ],
        "rs": "RSA with small numbers", "rs_sub": "the public key and why it is hard to break",
        "rs_desc": "Choose two primes, build a public and a private key, encrypt a message letter by letter, and see why breaking it is the same as factorising.",
        "rs_p": "Choose the primes p and q and type a message. Then try to break the key by factorising n.",
        "pq": "Primes", "missatge": "Message", "num": "Letters as numbers (space = 0, A = 1…)", "xifrat": "Encrypted", "desxifrat": "Decrypted",
        "trenca": "Breaking the key", "factoritza": "Factorise", "gran": "Try a bigger one",
        "rs_per": "How it works", "rs_per_l": [
            "Multiply two primes, n = p · q, and choose e with no common divisor with φ(n) = (p − 1)(q − 1). The private key d satisfies e · d ≡ 1 (mod φ(n)).",
            "To encrypt a number m, compute c = mᵉ mod n; to decrypt, m = cᵈ mod n. It works by Euler's theorem. Anyone can encrypt with (n, e), but only whoever holds d can decrypt.",
            "Finding d needs φ(n), and that needs p and q. Multiplying is easy; factorising a number of more than 600 digits, like those used today, is something nobody knows how to do in a reasonable time.",
            "Ron Rivest, Adi Shamir and Leonard Adleman published it in 1977. Clifford Cocks had the same idea in 1973 in British intelligence, but it stayed secret until 1997.",
            "A large enough quantum computer could factorise quickly with Peter Shor's algorithm (1994). That is why other systems are already being prepared.",
        ],
        "dc": "Check digits", "dc_sub": "the Spanish ID letter, the ISBN and the IBAN",
        "dc_desc": "The letter of a Spanish ID card (DNI), the last digit of an ISBN and the two in an IBAN are there to catch mistakes when copying a number. Change a digit and see if it is caught.",
        "dc_p": "Type a number or use an example, and spoil it by changing a digit or swapping two neighbouring ones.",
        "dni": "DNI", "isbn": "ISBN", "iban": "IBAN", "nou": "Another example", "canvi": "Change a digit", "gira": "Swap two neighbours",
        "dc_per": "How they catch errors", "dc_per_l": [
            "DNI: the letter is the remainder of the number divided by 23, read from the table TRWAGMYFPDXBNJZSQVHLCKE. Since 23 is prime, it catches any changed digit.",
            "ISBN-13: the digits are added with weights 1, 3, 1, 3… and the last one makes the total a multiple of 10. It catches any changed digit, but not a swap of two neighbouring digits that differ by 5. The old 10-digit ISBN used the remainder on division by 11 and caught both errors (which is why it sometimes ended in X, worth 10).",
            "IBAN: the first four characters move to the end, letters become numbers (A = 10, B = 11…) and the remainder on division by 97 must be 1. It catches any changed digit and any swap of two neighbours.",
            "QR codes go further: with Reed–Solomon codes they do not just detect errors, they correct them. At the highest level a code can be read with almost 30% missing.",
            "The example numbers on this page are made up.",
        ],
        "vj": "The travelling salesman", "vj_sub": "the shortest route and why it is so hard",
        "vj_desc": "Place cities on a map and look for the shortest route that visits them all and returns to the start. With 10 cities there are 181,440 routes; with 20, over 60 quadrillion.",
        "vj_p": "Tap the map to place cities and compare nearest neighbour, improving by undoing crossings, and the best possible route.",
        "vei": "Nearest neighbour", "vopt": "Undo crossings", "forca": "The best (try them all)", "vatzar": "Random cities", "buida": "Clear",
        "vj_per": "A hard problem", "vj_per_l": [
            "With n cities there are (n − 1)!/2 different routes. Trying them all soon becomes impossible: with 20 cities there are about 6 · 10¹⁶.",
            "No fast method is known that always finds the best route. The problem is NP-hard, and whether such a method exists is the “P versus NP” question, one of the seven Millennium Prize Problems, with a million-dollar prize.",
            "In practice people use approximations: nearest neighbour and then improvements such as 2-opt, which undoes crossings (an optimal route never crosses itself).",
            "With very refined methods, huge cases have been solved exactly: in 2006, one with 85,900 cities using the Concorde program.",
        ],
        "xn": "A tiny neural network", "xn_sub": "how it learns to separate points",
        "xn_desc": "A small neural network learns to separate points of two colours by adjusting its weights with gradient descent. A single neuron can only draw straight lines.",
        "xn_p": "Choose some data and the size of the network, and press “Train”. The background colour is what the network believes in each region.",
        "drecta": "Line", "dcercle": "Circle", "dxor": "XOR", "neur": "Hidden neurons", "una": "None (1 neuron)", "entrena": "Train", "color": "Colour", "c1": "Orange", "c0": "Green",
        "xn_per": "What the network does", "xn_per_l": [
            "Each neuron takes a weighted sum of its inputs and passes it through a squashing function. The last one gives a number between 0 and 1: its confidence that the point is orange.",
            "Training means nudging the weights in the direction that lowers the error most (gradient descent). The derivatives are computed backwards, layer by layer: backpropagation, popularised in 1986.",
            "A single neuron (Frank Rosenblatt's perceptron, 1958) can only separate with a straight line. Marvin Minsky and Seymour Papert pointed out in 1969 that it cannot do XOR. With a hidden layer, the boundary can bend.",
            "Today's artificial intelligence models do the same thing with billions of weights and vast amounts of data.",
        ],
    },
}


def _pag10(lang, slug, k, cos, js):
    v = V10[lang]
    return pagina(lang, f"/docencia/juegos/{slug}/", v[k], v[k + "_desc"], migues(lang), cos,
                  extra_head=f'<script defer src="/assets/js/{js}.js?v={V}"></script>\n')


def _final(pre, extra=""):
    return f"""      <canvas class="jc-cv{extra}" id="{pre}-cv"></canvas>
      <p class="kb-msg" id="{pre}-msg" role="status"></p>
      <dl class="gl-dades" id="{pre}-dades"></dl>"""


def _jb(v, ident, primari=True):
    c = "btn dn-primari" if primari else "btn btn-secondary"
    return f'<button type="button" class="{c}" id="{ident}" data-juga="{v["juga"]}" data-atura="{v["atura"]}">{v["juga"]}</button>'


def doble_pag(lang):
    v = V10[lang]
    dec = "," if lang != "en" else "."
    cos = capcalera(lang, v["pdb"], v["pdb_p"]) + f"""
    <div id="doble" class="jc-app pdb">
      <div class="dn-eines">
        <span class="dn-camp">{v["dif"]}</span>{seg("data-e", [("0.001", f"0{dec}001°"), ("0.01", f"0{dec}01°"), ("0.1", f"0{dec}1°")], v["dif"])}
        <span class="dn-espai"></span>
        <button type="button" class="btn dn-primari" id="pd2-solta">{v["solta"]}</button>
        <button type="button" class="btn btn-secondary" id="pd2-reinicia">{v["reinicia"]}</button>
      </div>
{_final("pd2", " jc-mou")}
    </div>
""" + plec(v["pdb_per"], v["pdb_per_l"])
    return _pag10(lang, "pendulo-doble", "pdb", cos, "doble")


def ola_pag(lang):
    v = V10[lang]
    cos = capcalera(lang, v["ol"], v["ol_p"]) + f"""
    <div id="ola" class="jc-app ol">
      <div class="dn-eines">
        {seg("data-vista", [("dalt", v["dalt"]), ("costat", v["costat"])], v["ol"])}
        <span class="dn-camp">{v["vel"]}</span>{seg("data-v", [(1, "1×"), (2, "2×"), (4, "4×")], v["vel"])}
        <span class="dn-espai"></span>
        {_jb(v, "ol-play")}
        <button type="button" class="btn btn-secondary" id="ol-zero">{v["reinicia"]}</button>
      </div>
      <div class="dn-eines">{_rang(v["temps"], "ol-t", 0, 600, 0)}</div>
{_final("ol")}
    </div>
""" + plec(v["ol_per"], v["ol_per_l"])
    return _pag10(lang, "ola-pendulos", "ol", cos, "ola")


def dzhani_pag(lang):
    v = V10[lang]
    cos = capcalera(lang, v["dz"], v["dz_p"]) + f"""
    <div id="dzhani" class="jc-app dz">
      <div class="dn-eines">
        {seg("data-eix", [(0, v["llarg"]), (1, v["mig"]), (2, v["curt"])], v["dz"])}
        <span class="dn-espai"></span>
        {_jb(v, "dz-play")}
        <button type="button" class="btn btn-secondary" id="dz-reinicia">{v["reinicia"]}</button>
      </div>
      <canvas class="jc-cv" id="dz-cv"></canvas>
      <p class="qc-estat" id="dz-llegenda"></p>
      <canvas class="jc-cv dz-graf" id="dz-graf"></canvas>
      <p class="kb-msg" id="dz-msg" role="status"></p>
      <dl class="gl-dades" id="dz-dades"></dl>
    </div>
""" + plec(v["dz_per"], v["dz_per_l"])
    return _pag10(lang, "efecto-dzhanibekov", "dz", cos, "dzhani")


def billar_pag(lang):
    v = V10[lang]
    cos = capcalera(lang, v["bl"], v["bl_p"]) + f"""
    <div id="billar" class="jc-app bl">
      <div class="dn-eines">
        {seg("data-f", [("rect", v["rect"]), ("elip", v["elip"]), ("est", v["est"])], v["bl"])}
        <span class="dn-espai"></span>
        <button type="button" class="btn btn-secondary" id="bl-focus">{v["focus"]}</button>
        <button type="button" class="btn btn-secondary" id="bl-atzar">{v["atzar"]}</button>
      </div>
      <div class="dn-eines">
        {_rang(v["rebots"], "bl-k", 5, 500, 60)}
        <label class="dn-camp"><input type="checkbox" id="bl-doble"> {v["doble"]}</label>
      </div>
{_final("bl", " jc-mou")}
    </div>
""" + plec(v["bl_per"], v["bl_per_l"])
    return _pag10(lang, "billares", "bl", cos, "billar")


def espills_pag(lang):
    v = V10[lang]
    cos = capcalera(lang, v["es"], v["es_p"]) + f"""
    <div id="espills" class="jc-app es" data-tab="par">
      <div class="dn-eines">
        {seg("data-tab", [("par", v["par"]), ("elip", v["telip"]), ("tassa", v["tassa"])], v["es"])}
      </div>
      <div class="dn-eines">
        <span data-sols="par">{_rang(v["ang"], "es-ang", -30, 30, 0)}</span>
        <button type="button" class="btn btn-secondary" id="es-focus" data-sols="elip">{v["posfocus"]}</button>
        <span data-sols="tassa">{seg("data-llum", [("par", v["lpar"]), ("vora", v["lvora"])], v["tassa"])}</span>
        {_rang(v["raigs"], "es-n", 10, 120, 60)}
      </div>
      <canvas class="jc-cv jc-mou" id="es-cv"></canvas>
      <p class="kb-msg" id="es-msg" role="status"></p>
    </div>
""" + plec(v["es_per"], v["es_per_l"])
    return _pag10(lang, "espejos", "es", cos, "espills")


def voladis_pag(lang):
    v = V10[lang]
    cos = capcalera(lang, v["vl"], v["vl_p"]) + f"""
    <div id="voladis" class="jc-app vl">
      <div class="dn-eines">
        <span class="dn-camp">{v["blocs"]}</span>{seg("data-n", [(2, 2), (3, 3), (4, 4), (6, 6), (8, 8), (12, 12)], v["blocs"])}
        <span class="dn-espai"></span>
        <button type="button" class="btn dn-primari" id="vl-opt">{v["opt"]}</button>
        <button type="button" class="btn btn-secondary" id="vl-recte">{v["recte"]}</button>
      </div>
{_final("vl", " jc-mou")}
    </div>
""" + plec(v["vl_per"], v["vl_per_l"])
    return _pag10(lang, "voladizo", "vl", cos, "voladis")


def kepler_pag(lang):
    v = V10[lang]
    cos = capcalera(lang, v["ke"], v["ke_p"]) + f"""
    <div id="kepler" class="jc-app ke">
      <div class="dn-eines">
        {seg("data-pre", [("circ", v["circ"]), ("elip", v["kelip"]), ("exc", v["exc"]), ("esc", v["escapa"])], v["ke"])}
      </div>
{_final("kp2", " jc-mou")}
    </div>
""" + plec(v["ke_per"], v["ke_per_l"])
    return _pag10(lang, "orbitas-kepler", "ke", cos, "kepler")


def sofa_pag(lang):
    v = V10[lang]
    cos = capcalera(lang, v["so"], v["so_p"]) + f"""
    <div id="sofa" class="jc-app so">
      <div class="dn-eines">
        {seg("data-s", [("quad", v["squad"]), ("semi", v["ssemi"]), ("ham", v["sham"])], v["so"])}
        <span class="dn-espai"></span>
        {_jb(v, "so-play")}
      </div>
      <div class="dn-eines">{_rang(v["pos"], "so-u", 0, 300, 0, out=False)}</div>
{_final("so")}
    </div>
""" + plec(v["so_per"], v["so_per_l"])
    return _pag10(lang, "problema-sofa", "so", cos, "sofa")


def rsa_pag(lang):
    v = V10[lang]
    cos = capcalera(lang, v["rs"], v["rs_p"]) + f"""
    <div id="rsa" class="jc-app rs">
      <div class="dn-eines">
        <span class="dn-camp">{v["pq"]}</span>
        <label class="dn-camp">p <select id="rs-p"></select></label>
        <label class="dn-camp">q <select id="rs-q"></select></label>
        <button type="button" class="btn btn-secondary" id="rs-atzar">{V9[lang]["atzar"]}</button>
      </div>
      <dl class="gl-dades" id="rs-dades"></dl>
      <p class="kb-msg" id="rs-msg" role="status"></p>
      <label class="rs-camp"><span>{v["missatge"]}</span><input type="text" id="rs-txt" value="HOLA" maxlength="40" autocomplete="off"></label>
      <dl class="rs-fil">
        <dt>{v["num"]}</dt><dd id="rs-num"></dd>
        <dt>{v["xifrat"]}</dt><dd id="rs-xif"></dd>
        <dt>{v["desxifrat"]}</dt><dd id="rs-desx"></dd>
      </dl>
      <h2 class="gn-t">{v["trenca"]}</h2>
      <div class="dn-eines">
        <input class="kp-n rs-n" id="rs-n" type="text" inputmode="numeric" autocomplete="off" aria-label="n">
        <button type="button" class="btn dn-primari" id="rs-trenca">{v["factoritza"]}</button>
        <button type="button" class="btn btn-secondary" id="rs-gran">{v["gran"]}</button>
      </div>
      <p class="kb-msg" id="rs-f-msg" role="status"></p>
    </div>
""" + plec(v["rs_per"], v["rs_per_l"])
    return _pag10(lang, "rsa", "rs", cos, "rsa")


def control_pag(lang):
    v = V10[lang]
    cos = capcalera(lang, v["dc"], v["dc_p"]) + f"""
    <div id="control" class="jc-app dc" data-tab="dni">
      <div class="dn-eines">
        {seg("data-tab", [("dni", v["dni"]), ("isbn", v["isbn"]), ("iban", v["iban"])], v["dc"])}
      </div>
      <div class="dn-eines">
        <input class="kp-n dc-in" id="dc-in" type="text" autocomplete="off" spellcheck="false" aria-label="{v["dc"]}">
      </div>
      <div class="dn-accions">
        <button type="button" class="btn btn-secondary" id="dc-nou">{v["nou"]}</button>
        <button type="button" class="btn dn-primari" id="dc-canvi">{v["canvi"]}</button>
        <button type="button" class="btn btn-secondary" id="dc-gira">{v["gira"]}</button>
      </div>
      <ol class="kp-passos dc-passos" id="dc-passos"></ol>
      <div class="dc-taula" id="dc-taula" data-sols="dni"></div>
      <p class="kb-msg" id="dc-msg" role="status"></p>
    </div>
""" + plec(v["dc_per"], v["dc_per_l"])
    return _pag10(lang, "digitos-control", "dc", cos, "control")


def viatjant_pag(lang):
    v = V10[lang]
    cos = capcalera(lang, v["vj"], v["vj_p"]) + f"""
    <div id="viatjant" class="jc-app vj">
      <div class="dn-accions">
        <button type="button" class="btn btn-secondary" id="vj-vei">{v["vei"]}</button>
        <button type="button" class="btn btn-secondary" id="vj-opt">{v["vopt"]}</button>
        <button type="button" class="btn dn-primari" id="vj-forca">{v["forca"]}</button>
        <span class="dn-espai"></span>
        <button type="button" class="btn btn-secondary" id="vj-atzar">{v["vatzar"]}</button>
        <button type="button" class="btn btn-secondary" id="vj-buida">{v["buida"]}</button>
      </div>
{_final("vj", " jc-mou")}
    </div>
""" + plec(v["vj_per"], v["vj_per_l"])
    return _pag10(lang, "viajante", "vj", cos, "viatjant")


def xarxa_pag(lang):
    v = V10[lang]
    cos = capcalera(lang, v["xn"], v["xn_p"]) + f"""
    <div id="xarxa" class="jc-app xn">
      <div class="dn-eines">
        {seg("data-d", [("recta", v["drecta"]), ("cercle", v["dcercle"]), ("xor", v["dxor"])], v["xn"])}
        <span class="dn-camp">{v["neur"]}</span>{seg("data-h", [(0, v["una"]), (2, 2), (4, 4), (8, 8)], v["neur"])}
      </div>
      <div class="dn-eines">
        <span class="dn-camp">{v["color"]}</span>{seg("data-c", [(1, v["c1"]), (0, v["c0"])], v["color"])}
        <span class="dn-espai"></span>
        <button type="button" class="btn dn-primari" id="xn-play" data-juga="{v["entrena"]}" data-atura="{v["atura"]}">{v["entrena"]}</button>
        <button type="button" class="btn btn-secondary" id="xn-reinicia">{v["reinicia"]}</button>
      </div>
{_final("xn", " jc-mou")}
    </div>
""" + plec(v["xn_per"], v["xn_per_l"])
    return _pag10(lang, "red-neuronal", "xn", cos, "xarxa")


NOUS10 = (("pendulo-doble", doble_pag), ("ola-pendulos", ola_pag), ("efecto-dzhanibekov", dzhani_pag), ("billares", billar_pag),
          ("espejos", espills_pag), ("voladizo", voladis_pag), ("orbitas-kepler", kepler_pag), ("problema-sofa", sofa_pag),
          ("rsa", rsa_pag), ("digitos-control", control_pag), ("viajante", viatjant_pag), ("red-neuronal", xarxa_pag))
FITXES10 = (("pendulo-doble", "pdb"), ("ola-pendulos", "ol"), ("efecto-dzhanibekov", "dz"), ("billares", "bl"), ("espejos", "es"), ("voladizo", "vl"),
            ("orbitas-kepler", "ke"), ("problema-sofa", "so"), ("rsa", "rs"), ("digitos-control", "dc"), ("viajante", "vj"), ("red-neuronal", "xn"))


# ─── Últims enigmes del catàleg (l'Àlex, 16/12/2026: «hazlo todo y lo acabamos»).
V11 = {
    "es": {
        "cs": "El código secreto", "cs_sub": "adivinar un código con pistas",
        "cs_desc": "Un código de cuatro cifras del 1 al 6. Cada intento te dice cuántas están en su sitio y cuántas están pero en otro. ¿Cuántos intentos necesitas?",
        "cs_p": "Adivina el código. Puedes ver cuántos códigos siguen siendo posibles después de cada pista, o dejar que el ordenador termine la partida.",
        "cifres": "Cifras", "veure_q": "Ver cuántos códigos quedan", "prova": "Probar", "esborra": "Borrar", "ordinador": "Que lo resuelva el ordenador", "nou_codi": "Nuevo código",
        "cs_per": "Cuántas preguntas hacen falta", "cs_per_l": [
            "Con cuatro cifras del 1 al 6 hay 6⁴ = 1.296 códigos. Cada pista divide los códigos posibles en grupos, y se trata de elegir el intento que deja el grupo más pequeño en el peor caso.",
            "En 1977 Donald Knuth demostró con esa idea (minimax) que siempre bastan 5 intentos, empezando por 1122. El ordenador de esta página juega así.",
            "Es un juego de lápiz y papel muy antiguo, «toros y vacas» o «muertos y heridos», que en los años setenta se convirtió en juego de mesa con fichas de colores.",
            "Lo que se practica es el razonamiento por casos: cada pista elimina posibilidades, y el número de códigos que quedan mide cuánta información ha dado.",
        ],
        "bt": "Los sombreros", "bt_sub": "una fila, dos colores y la paridad",
        "bt_desc": "Diez personas en fila con sombreros blancos o negros. Cada una ve los de delante, no el suyo, y tiene que adivinar su color. Con una buena estrategia se salvan nueve seguro.",
        "bt_p": "Desde el final de la fila, cada persona dice un color en voz alta. Compara decirlo al azar con la estrategia de la paridad.",
        "persones": "Personas", "estrategia": "Estrategia", "e_atzar": "Al azar", "e_par": "Paridad", "veure_b": "Ver todos los sombreros", "seguent": "Siguiente", "tots_parlen": "Que hablen todos", "nova_fila": "Nueva fila", "simula": "Probar 10.000 filas",
        "bt_per": "Por qué funciona la paridad", "bt_per_l": [
            "La última de la fila cuenta los sombreros negros que ve. Si son pares dice «blanco» y si son impares, «negro». Ella no sabe el suyo, pero da una señal a todas las demás.",
            "La siguiente ve los mismos sombreros menos el suyo. Si la paridad que ve no coincide con la que se anunció, su sombrero es negro; si coincide, blanco.",
            "Cada una lleva la cuenta de lo que han dicho las de detrás. Así, todas menos la primera aciertan siempre: con 10 personas se salvan al menos 9, y con 100, al menos 99.",
            "Con más colores funciona igual: se suman los colores numerados (0, 1, 2…) y se usa el resto de dividir entre el número de colores, la aritmética modular.",
        ],
        "mt": "Mentirosos y veraces", "mt_sub": "dos puertas, dos guardianes, una pregunta",
        "mt_desc": "Dos puertas, una buena y una mala, y dos guardianes: uno siempre dice la verdad y el otro siempre miente. Solo puedes hacer una pregunta. Y en la isla, ¿quién miente?",
        "mt_p": "En las puertas, elige a quién preguntas y qué. En la isla, decide quién dice la verdad y quién miente para que todas las frases cuadren.",
        "portes": "Las dos puertas", "illa": "La isla", "pregunta_a": "Preguntar a", "guardia": "Guardián", "porta_e": "Puerta izquierda", "porta_d": "Puerta derecha", "obre": "Abrir", "nova_ronda": "Otra ronda", "enigma": "Enigma", "comprova": "Comprobar",
        "mt_per": "Cómo se piensa", "mt_per_l": [
            "Preguntar directamente «¿es esta la buena?» no sirve: no sabes si te habla el veraz o el mentiroso.",
            "La pregunta «¿qué me diría tu compañero?» pasa la respuesta por los dos guardianes, uno que la deja igual y otro que la invierte. Sale siempre al revés de la verdad: abre la otra puerta.",
            "«Si te preguntara si es la buena, ¿me dirías que sí?» hace que el mentiroso mienta sobre su propia mentira, y la respuesta sale siempre verdadera.",
            "En la isla se razona por casos: si A dice la verdad, su frase es cierta; si miente, es falsa. Un caso que lleva a una contradicción queda descartado. Raymond Smullyan hizo famosos estos acertijos en ¿Cómo se llama este libro? (1978).",
        ],
        "zb": "El acertijo de Einstein", "zb_sub": "una tabla y unas pistas",
        "zb_desc": "Casas en fila, cada una con un color, una persona, una mascota… y unas cuantas pistas. Con lógica pura se puede saber quién vive en cada casa.",
        "zb_p": "Rellena la tabla con las pistas. Las casas están en fila, numeradas de izquierda a derecha. Cada reto es nuevo y tiene una única solución.",
        "nivell": "Nivel", "facil": "3 casas", "mitja": "4 casas", "dificil": "5 casas", "pista_b": "Pista", "nou_repte": "Otro reto", "pistes": "Pistas",
        "zb_per": "De dónde viene", "zb_per_l": [
            "Se suele decir que lo inventó Albert Einstein y que solo el 2 % de la gente sabe resolverlo, pero no hay ninguna prueba de ninguna de las dos cosas. La versión más conocida, la de la cebra, se publicó en la revista Life International en 1962.",
            "El truco es ir anotando lo que es seguro y lo que es imposible. Una pista como «A vive justo a la izquierda de B» deja fuera la última casa para A y la primera para B.",
            "Cada reto de esta página se genera al momento: se elige una solución al azar y se añaden pistas hasta que la solución es única, y después se quitan las que sobran.",
        ],
        "cb": "El cubo mágico", "cb_sub": "girar caras y contar posiciones",
        "cb_desc": "El cubo de 3×3 (o de 2×2) que se gira cara a cara. Tiene más de 43 trillones de posiciones, y desde cualquiera bastan 20 giros para resolverlo.",
        "cb_p": "Gira las caras, mézclalo y prueba a resolverlo. Abajo puedes escribir una secuencia de giros y ver cuántas veces hay que repetirla para volver al inicio.",
        "mida": "Tamaño", "barreja": "Mezclar", "desfes": "Deshacer", "reinicia": "Empezar de nuevo", "seq": "Secuencia", "ordre_b": "¿Cuántas repeticiones?", "aplica": "Aplicar una vez", "ordre_t": "Repetir una secuencia",
        "cb_per": "La matemática del cubo", "cb_per_l": [
            "Lo inventó Ernő Rubik en Budapest en 1974. El de 3×3 tiene 43.252.003.274.489.856.000 posiciones; el de 2×2, 3.674.160.",
            "En 2010, Tomas Rokicki, Herbert Kociemba, Morley Davidson y John Dethridge demostraron, con muchísimas horas de ordenador, que cualquier posición se resuelve en 20 giros como máximo: es el «número de Dios». En el de 2×2 es 11.",
            "Los giros forman un grupo: cada secuencia, repetida bastantes veces, vuelve al inicio. «R U» necesita 105 repeticiones, y «R U R′ U′», solo 6.",
            "Notación: U arriba, D abajo, R derecha, L izquierda, F delante y B detrás. Una letra sola gira esa cara en el sentido de las agujas del reloj, mirándola de frente; con ′, al revés.",
        ],
    },
    "ca": {
        "cs": "El codi secret", "cs_sub": "endevinar un codi amb pistes",
        "cs_desc": "Un codi de quatre xifres de l'1 al 6. Cada intent et diu quantes són al seu lloc i quantes hi són però en un altre. Quants intents necessites?",
        "cs_p": "Endevina el codi. Pots veure quants codis continuen sent possibles després de cada pista, o deixar que l'ordinador acabi la partida.",
        "cifres": "Xifres", "veure_q": "Veure quants codis queden", "prova": "Provar", "esborra": "Esborrar", "ordinador": "Que el resolgui l'ordinador", "nou_codi": "Codi nou",
        "cs_per": "Quantes preguntes calen", "cs_per_l": [
            "Amb quatre xifres de l'1 al 6 hi ha 6⁴ = 1.296 codis. Cada pista reparteix els codis possibles en grups, i es tracta de triar l'intent que deixa el grup més petit en el pitjor cas.",
            "El 1977 Donald Knuth va demostrar amb aquesta idea (minimax) que sempre n'hi ha prou amb 5 intents, començant per 1122. L'ordinador d'aquesta pàgina juga així.",
            "És un joc de llapis i paper molt antic, «toros i vaques», que als anys setanta es va convertir en joc de taula amb fitxes de colors.",
            "El que es practica és el raonament per casos: cada pista elimina possibilitats, i el nombre de codis que queden mesura quanta informació ha donat.",
        ],
        "bt": "Els barrets", "bt_sub": "una fila, dos colors i la paritat",
        "bt_desc": "Deu persones en fila amb barrets blancs o negres. Cadascuna veu els de davant, no el seu, i n'ha d'endevinar el color. Amb una bona estratègia se'n salven nou segur.",
        "bt_p": "Des del final de la fila, cada persona diu un color en veu alta. Compara dir-lo a l'atzar amb l'estratègia de la paritat.",
        "persones": "Persones", "estrategia": "Estratègia", "e_atzar": "A l'atzar", "e_par": "Paritat", "veure_b": "Veure tots els barrets", "seguent": "Següent", "tots_parlen": "Que parlin tots", "nova_fila": "Fila nova", "simula": "Provar 10.000 files",
        "bt_per": "Per què funciona la paritat", "bt_per_l": [
            "L'última de la fila compta els barrets negres que veu. Si són parells diu «blanc» i si són senars, «negre». Ella no sap el seu, però dona un senyal a totes les altres.",
            "La següent veu els mateixos barrets menys el seu. Si la paritat que veu no coincideix amb la que s'ha anunciat, el seu barret és negre; si coincideix, blanc.",
            "Cadascuna porta el compte del que han dit les de darrere. Així, totes menys la primera encerten sempre: amb 10 persones se'n salven almenys 9, i amb 100, almenys 99.",
            "Amb més colors funciona igual: se sumen els colors numerats (0, 1, 2…) i es fa servir el residu de dividir pel nombre de colors, l'aritmètica modular.",
        ],
        "mt": "Mentiders i veraços", "mt_sub": "dues portes, dos guardians, una pregunta",
        "mt_desc": "Dues portes, una de bona i una de dolenta, i dos guardians: un sempre diu la veritat i l'altre sempre menteix. Només pots fer una pregunta. I a l'illa, qui menteix?",
        "mt_p": "A les portes, tria a qui preguntes i què. A l'illa, decideix qui diu la veritat i qui menteix perquè totes les frases quadrin.",
        "portes": "Les dues portes", "illa": "L'illa", "pregunta_a": "Preguntar a", "guardia": "Guardià", "porta_e": "Porta esquerra", "porta_d": "Porta dreta", "obre": "Obrir", "nova_ronda": "Una altra ronda", "enigma": "Enigma", "comprova": "Comprovar",
        "mt_per": "Com es pensa", "mt_per_l": [
            "Preguntar directament «és aquesta la bona?» no serveix: no saps si et parla el veraç o el mentider.",
            "La pregunta «què em diria el teu company?» fa passar la resposta pels dos guardians, un que la deixa igual i un altre que la inverteix. Surt sempre al revés de la veritat: obre l'altra porta.",
            "«Si et preguntés si és la bona, em diries que sí?» fa que el mentider menteixi sobre la seva pròpia mentida, i la resposta surt sempre certa.",
            "A l'illa es raona per casos: si A diu la veritat, la seva frase és certa; si menteix, és falsa. Un cas que porta a una contradicció queda descartat. Raymond Smullyan va fer famosos aquests enigmes a What Is the Name of This Book? (1978).",
        ],
        "zb": "L'enigma d'Einstein", "zb_sub": "una taula i unes pistes",
        "zb_desc": "Cases en fila, cadascuna amb un color, una persona, una mascota… i unes quantes pistes. Amb lògica pura es pot saber qui viu a cada casa.",
        "zb_p": "Omple la taula amb les pistes. Les cases estan en fila, numerades d'esquerra a dreta. Cada repte és nou i té una única solució.",
        "nivell": "Nivell", "facil": "3 cases", "mitja": "4 cases", "dificil": "5 cases", "pista_b": "Pista", "nou_repte": "Un altre repte", "pistes": "Pistes",
        "zb_per": "D'on ve", "zb_per_l": [
            "Se sol dir que el va inventar Albert Einstein i que només el 2 % de la gent el sap resoldre, però no hi ha cap prova de cap de les dues coses. La versió més coneguda, la de la zebra, es va publicar a la revista Life International el 1962.",
            "El truc és anar anotant el que és segur i el que és impossible. Una pista com «A viu just a l'esquerra de B» deixa fora l'última casa per a A i la primera per a B.",
            "Cada repte d'aquesta pàgina es genera al moment: es tria una solució a l'atzar i s'hi afegeixen pistes fins que la solució és única, i després es treuen les que sobren.",
        ],
        "cb": "El cub màgic", "cb_sub": "girar cares i comptar posicions",
        "cb_desc": "El cub de 3×3 (o de 2×2) que es gira cara a cara. Té més de 43 trilions de posicions, i des de qualsevol n'hi ha prou amb 20 girs per resoldre'l.",
        "cb_p": "Gira les cares, barreja'l i prova de resoldre'l. A sota pots escriure una seqüència de girs i veure quantes vegades s'ha de repetir per tornar a l'inici.",
        "mida": "Mida", "barreja": "Barrejar", "desfes": "Desfer", "reinicia": "Tornar a començar", "seq": "Seqüència", "ordre_b": "Quantes repeticions?", "aplica": "Aplicar un cop", "ordre_t": "Repetir una seqüència",
        "cb_per": "La matemàtica del cub", "cb_per_l": [
            "El va inventar Ernő Rubik a Budapest el 1974. El de 3×3 té 43.252.003.274.489.856.000 posicions; el de 2×2, 3.674.160.",
            "El 2010, Tomas Rokicki, Herbert Kociemba, Morley Davidson i John Dethridge van demostrar, amb moltíssimes hores d'ordinador, que qualsevol posició es resol en 20 girs com a màxim: és el «nombre de Déu». En el de 2×2 és 11.",
            "Els girs formen un grup: cada seqüència, repetida prou vegades, torna a l'inici. «R U» necessita 105 repeticions, i «R U R′ U′», només 6.",
            "Notació: U a dalt, D a baix, R dreta, L esquerra, F davant i B darrere. Una lletra sola gira aquella cara en el sentit de les agulles del rellotge, mirant-la de cara; amb ′, al revés.",
        ],
    },
    "en": {
        "cs": "The secret code", "cs_sub": "guessing a code from clues",
        "cs_desc": "A four-digit code with digits from 1 to 6. Each guess tells you how many are in the right place and how many are in the code but elsewhere. How many guesses do you need?",
        "cs_p": "Crack the code. You can see how many codes are still possible after each clue, or let the computer finish the game.",
        "cifres": "Digits", "veure_q": "Show how many codes are left", "prova": "Try", "esborra": "Delete", "ordinador": "Let the computer solve it", "nou_codi": "New code",
        "cs_per": "How many questions are needed", "cs_per_l": [
            "With four digits from 1 to 6 there are 6⁴ = 1,296 codes. Each clue splits the possible codes into groups, and the aim is to choose the guess that leaves the smallest group in the worst case.",
            "In 1977 Donald Knuth used that idea (minimax) to prove that 5 guesses are always enough, starting with 1122. The computer on this page plays that way.",
            "It is a very old pencil-and-paper game, “bulls and cows”, which in the 1970s became a board game with coloured pegs.",
            "What you practise is reasoning by cases: each clue rules out possibilities, and the number of codes left measures how much information it gave.",
        ],
        "bt": "The hats", "bt_sub": "a line, two colours and parity",
        "bt_desc": "Ten people in a line wearing white or black hats. Each one sees the hats in front, not their own, and must guess its colour. With a good strategy, nine are always saved.",
        "bt_p": "From the back of the line, each person says a colour out loud. Compare guessing at random with the parity strategy.",
        "persones": "People", "estrategia": "Strategy", "e_atzar": "Random", "e_par": "Parity", "veure_b": "Show all the hats", "seguent": "Next", "tots_parlen": "Everyone speaks", "nova_fila": "New line", "simula": "Try 10,000 lines",
        "bt_per": "Why parity works", "bt_per_l": [
            "The last person in the line counts the black hats they see. If the number is even they say “white”, and if it is odd, “black”. They do not know their own hat, but they give a signal to everyone else.",
            "The next person sees the same hats except their own. If the parity they see does not match the one announced, their hat is black; if it matches, white.",
            "Each one keeps track of what the people behind have said. So everyone except the first is always right: with 10 people at least 9 are saved, and with 100, at least 99.",
            "With more colours it works the same way: number the colours (0, 1, 2…), add them up and use the remainder after dividing by the number of colours, modular arithmetic.",
        ],
        "mt": "Liars and truth-tellers", "mt_sub": "two doors, two guards, one question",
        "mt_desc": "Two doors, one good and one bad, and two guards: one always tells the truth and the other always lies. You may ask one question. And on the island, who is lying?",
        "mt_p": "At the doors, choose whom you ask and what. On the island, decide who tells the truth and who lies so that every sentence fits.",
        "portes": "The two doors", "illa": "The island", "pregunta_a": "Ask", "guardia": "Guard", "porta_e": "Left door", "porta_d": "Right door", "obre": "Open", "nova_ronda": "Another round", "enigma": "Puzzle", "comprova": "Check",
        "mt_per": "How to think about it", "mt_per_l": [
            "Asking directly “is this the good one?” does not help: you do not know whether the truth-teller or the liar is answering.",
            "The question “what would your partner say?” sends the answer through both guards, one who keeps it and one who flips it. It always comes out the opposite of the truth: open the other door.",
            "“If I asked you whether it is the good one, would you say yes?” makes the liar lie about their own lie, and the answer always comes out true.",
            "On the island you reason by cases: if A tells the truth, their sentence is true; if A lies, it is false. A case that leads to a contradiction is ruled out. Raymond Smullyan made these puzzles famous in What Is the Name of This Book? (1978).",
        ],
        "zb": "Einstein's riddle", "zb_sub": "a table and some clues",
        "zb_desc": "Houses in a row, each with a colour, a person, a pet… and a handful of clues. With pure logic you can work out who lives in each house.",
        "zb_p": "Fill in the table using the clues. The houses are in a row, numbered from left to right. Each puzzle is new and has exactly one solution.",
        "nivell": "Level", "facil": "3 houses", "mitja": "4 houses", "dificil": "5 houses", "pista_b": "Hint", "nou_repte": "Another puzzle", "pistes": "Clues",
        "zb_per": "Where it comes from", "zb_per_l": [
            "It is often said that Albert Einstein invented it and that only 2% of people can solve it, but there is no evidence for either claim. The best-known version, the zebra puzzle, was published in Life International magazine in 1962.",
            "The trick is to keep note of what is certain and what is impossible. A clue such as “A lives immediately to the left of B” rules out the last house for A and the first for B.",
            "Every puzzle on this page is generated on the spot: a random solution is chosen, clues are added until the solution is unique, and then the unnecessary ones are removed.",
        ],
        "cb": "The magic cube", "cb_sub": "turning faces and counting positions",
        "cb_desc": "The 3×3 (or 2×2) cube that turns face by face. It has more than 43 quintillion positions, and from any of them 20 turns are enough to solve it.",
        "cb_p": "Turn the faces, scramble it and try to solve it. Below you can type a sequence of turns and see how many times it must be repeated to get back to the start.",
        "mida": "Size", "barreja": "Scramble", "desfes": "Undo", "reinicia": "Start again", "seq": "Sequence", "ordre_b": "How many repetitions?", "aplica": "Apply once", "ordre_t": "Repeating a sequence",
        "cb_per": "The mathematics of the cube", "cb_per_l": [
            "Ernő Rubik invented it in Budapest in 1974. The 3×3 has 43,252,003,274,489,856,000 positions; the 2×2, 3,674,160.",
            "In 2010, Tomas Rokicki, Herbert Kociemba, Morley Davidson and John Dethridge proved, with a huge amount of computer time, that any position can be solved in at most 20 turns: “God's number”. For the 2×2 it is 11.",
            "The turns form a group: any sequence, repeated enough times, returns to the start. “R U” needs 105 repetitions, and “R U R′ U′” only 6.",
            "Notation: U up, D down, R right, L left, F front and B back. A single letter turns that face clockwise as you look at it; with ′, the other way.",
        ],
    },
}


def _pag11(lang, slug, k, cos, js):
    v = V11[lang]
    return pagina(lang, f"/docencia/juegos/{slug}/", v[k], v[k + "_desc"], migues(lang), cos,
                  extra_head=f'<script defer src="/assets/js/{js}.js?v={V}"></script>\n')


def codi_pag(lang):
    v = V11[lang]
    pad = "".join(f'<button type="button" data-d="{d}" class="cs-b cs-{d}" aria-label="{d}">{d}</button>' for d in range(1, 7))
    cos = capcalera(lang, v["cs"], v["cs_p"]) + f"""
    <div id="codi" class="jc-app cs">
      <div class="dn-eines">
        <span class="dn-camp">{v["cifres"]}</span>{seg("data-n", [("3", "3"), ("4", "4")], v["cifres"])}
        <label class="dn-camp"><input type="checkbox" id="cs-veure"> {v["veure_q"]}</label>
      </div>
      <div class="cs-joc">
        <div class="cs-actual" id="cs-actual" aria-live="polite"></div>
        <div class="cs-pad">{pad}<button type="button" class="btn btn-secondary" id="cs-esborra">{v["esborra"]}</button></div>
        <div class="dn-accions">
          <button type="button" class="btn dn-primari" id="cs-prova">{v["prova"]}</button>
          <button type="button" class="btn btn-secondary" id="cs-ordinador">{v["ordinador"]}</button>
          <button type="button" class="btn btn-secondary" id="cs-nou">{v["nou_codi"]}</button>
        </div>
      </div>
      <p class="kb-msg" id="cs-msg" role="status"></p>
      <p class="cs-quants" id="cs-quants"></p>
      <ol class="cs-files" id="cs-files"></ol>
    </div>
""" + plec(v["cs_per"], v["cs_per_l"])
    return _pag11(lang, "codigo-secreto", "cs", cos, "codi")


def barrets_pag(lang):
    v = V11[lang]
    cos = capcalera(lang, v["bt"], v["bt_p"]) + f"""
    <div id="barrets" class="jc-app bt">
      <div class="dn-eines">
        <span class="dn-camp">{v["persones"]}</span>{seg("data-n", [("5", "5"), ("10", "10"), ("20", "20")], v["persones"])}
        <span class="dn-camp">{v["estrategia"]}</span>{seg("data-e", [("atzar", v["e_atzar"]), ("par", v["e_par"])], v["estrategia"])}
        <label class="dn-camp"><input type="checkbox" id="bt-veure"> {v["veure_b"]}</label>
      </div>
      <ol class="bt-fila" id="bt-fila"></ol>
      <div class="dn-accions">
        <button type="button" class="btn dn-primari" id="bt-seg">{v["seguent"]}</button>
        <button type="button" class="btn btn-secondary" id="bt-tots">{v["tots_parlen"]}</button>
        <button type="button" class="btn btn-secondary" id="bt-nova">{v["nova_fila"]}</button>
        <button type="button" class="btn btn-secondary" id="bt-sim">{v["simula"]}</button>
      </div>
      <p class="kb-msg" id="bt-msg" role="status"></p>
      <dl class="gl-dades" id="bt-dades"></dl>
    </div>
""" + plec(v["bt_per"], v["bt_per_l"])
    return _pag11(lang, "sombreros", "bt", cos, "barrets")


def mentiders_pag(lang):
    v = V11[lang]
    guard = lambda g, porta, nom: f"""<div class="mt-lloc"><span class="mt-guardia" aria-hidden="true"><svg viewBox="0 0 40 52"><circle cx="20" cy="11" r="8"/><path d="M5 50c0-12 6-22 15-22s15 10 15 22"/></svg></span><b>{v["guardia"]} {g}</b>
          <button type="button" class="mt-porta" data-porta="{porta}"><span class="mt-full"></span><span>{v["obre"]}: {nom}</span></button></div>"""
    enig = seg("data-k", [(str(i), str(i + 1)) for i in range(6)], v["enigma"])
    cos = capcalera(lang, v["mt"], v["mt_p"]) + f"""
    <div id="mentiders" class="jc-app mt" data-tab="portes">
      <div class="dn-eines">{seg("data-tab", [("portes", v["portes"]), ("illa", v["illa"])], v["mt"])}</div>
      <div data-sols="portes">
        <div class="mt-escena">
          {guard("A", 0, v["porta_e"])}
          {guard("B", 1, v["porta_d"])}
        </div>
        <div class="dn-eines"><span class="dn-camp">{v["pregunta_a"]}</span>{seg("data-g", [("0", f'{v["guardia"]} A'), ("1", f'{v["guardia"]} B')], v["pregunta_a"])}</div>
        <div class="mt-preg" id="mt-preg"></div>
        <p class="mt-resp" id="mt-resp" aria-live="polite"></p>
        <p class="kb-msg" id="mt-msg" role="status"></p>
        <div class="dn-accions"><button type="button" class="btn btn-secondary" id="mt-nova">{v["nova_ronda"]}</button></div>
      </div>
      <div data-sols="illa">
        <div class="dn-eines"><span class="dn-camp">{v["enigma"]}</span>{enig}</div>
        <ul class="mt-frases" id="mt-frases"></ul>
        <div class="mt-tria" id="mt-tria"></div>
        <div class="dn-accions"><button type="button" class="btn dn-primari" id="mt-comprova">{v["comprova"]}</button></div>
        <p class="kb-msg" id="mt-i-msg" role="status"></p>
      </div>
    </div>
""" + plec(v["mt_per"], v["mt_per_l"])
    return _pag11(lang, "mentirosos", "mt", cos, "mentiders")


def zebra_pag(lang):
    v = V11[lang]
    cos = capcalera(lang, v["zb"], v["zb_p"]) + f"""
    <div id="zebra" class="jc-app zb">
      <div class="dn-eines">
        <span class="dn-camp">{v["nivell"]}</span>{seg("data-n", [("3", v["facil"]), ("4", v["mitja"]), ("5", v["dificil"])], v["nivell"])}
      </div>
      <div class="zb-cos">
        <div class="zb-marc"><table class="zb-taula" id="zb-taula"></table></div>
        <div class="zb-col"><h2 class="gn-t">{v["pistes"]}</h2><ol class="zb-pistes" id="zb-pistes"></ol></div>
      </div>
      <div class="dn-accions">
        <button type="button" class="btn dn-primari" id="zb-comprova">{v["comprova"]}</button>
        <button type="button" class="btn btn-secondary" id="zb-pista">{v["pista_b"]}</button>
        <button type="button" class="btn btn-secondary" id="zb-nou">{v["nou_repte"]}</button>
      </div>
      <p class="kb-msg" id="zb-msg" role="status"></p>
    </div>
""" + plec(v["zb_per"], v["zb_per_l"])
    return _pag11(lang, "einstein", "zb", cos, "zebra")


def cub_pag(lang):
    v = V11[lang]
    botons = "".join(f'<button type="button" data-m="{c}{p}">{c}{"′" if p else ""}</button>' for c in "UDLRFB" for p in ("", "'"))
    cos = capcalera(lang, v["cb"], v["cb_p"]) + f"""
    <div id="cub" class="jc-app cb">
      <div class="dn-eines">
        <span class="dn-camp">{v["mida"]}</span>{seg("data-n", [("2", "2×2"), ("3", "3×3")], v["mida"])}
        <span class="dn-espai"></span>
        <button type="button" class="btn dn-primari" id="cb-barreja">{v["barreja"]}</button>
        <button type="button" class="btn btn-secondary" id="cb-desfes">{v["desfes"]}</button>
        <button type="button" class="btn btn-secondary" id="cb-reinicia">{v["reinicia"]}</button>
      </div>
      <canvas class="jc-cv jc-mou cb-cv" id="cb-cv"></canvas>
      <div class="cb-girs" role="group" aria-label="{v["cb"]}">{botons}</div>
      <p class="kb-msg" id="cb-msg" role="status"></p>
      <dl class="gl-dades" id="cb-dades"></dl>
      <h2 class="gn-t">{v["ordre_t"]}</h2>
      <div class="dn-eines">
        <label class="dn-camp">{v["seq"]} <input class="kp-n cb-seq" id="cb-seq" type="text" value="R U" autocomplete="off" spellcheck="false"></label>
        <button type="button" class="btn dn-primari" id="cb-ordre">{v["ordre_b"]}</button>
        <button type="button" class="btn btn-secondary" id="cb-aplica">{v["aplica"]}</button>
      </div>
      <p class="kb-msg" id="cb-o-msg" role="status"></p>
    </div>
""" + plec(v["cb_per"], v["cb_per_l"])
    return _pag11(lang, "cubo", "cb", cos, "cub")


NOUS11 = (("codigo-secreto", codi_pag), ("sombreros", barrets_pag), ("mentirosos", mentiders_pag), ("einstein", zebra_pag), ("cubo", cub_pag))
FITXES11 = (("codigo-secreto", "cs"), ("sombreros", "bt"), ("mentirosos", "mt"), ("einstein", "zb"), ("cubo", "cb"))


# ─── Tres objectes de l'Àlex (17/12/2026): el picot que baixa per la barra, el con de
# les còniques i l'elefant que camina rampa avall. Simulacions pròpies (picot.js,
# conica.js, elefant.js).
V12 = {
    "es": {
        "pc": "El pájaro carpintero", "pc_sub": "baja por la barra picoteando",
        "pc_desc": "Un pájaro de madera con un muelle y un anillo que baila alrededor de una barra. Lo sueltas arriba y baja a golpes de pico, sin motor: es una oscilación que se alimenta sola.",
        "pc_p": "Súbelo y suéltalo. Cambia la holgura del anillo y la dureza del muelle y mira cómo cambian el ritmo y la velocidad de bajada.",
        "joc": "Holgura del anillo", "molla": "Muelle", "puja": "Subirlo y soltarlo", "pausa": "Pausa", "so": "Sonido",
        "pc_per": "Cómo lo hace", "pc_per_l": [
            "El agujero del anillo es un poco más ancho que la barra. Cuando el pájaro se balancea hacia fuera o hacia dentro, el anillo se inclina y se queda atascado: rozamiento estático.",
            "Cuando el balanceo vuelve a pasar por el centro, el anillo se endereza, queda suelto y cae un trocito hasta que el pájaro se aleja otra vez del centro y lo vuelve a atascar.",
            "En cada frenazo, parte de la energía de la caída pasa al balanceo, y por eso no se para: la gravedad alimenta la oscilación. Es una oscilación autoexcitada de tipo «se pega y resbala», la misma familia que el chirrido de una puerta o el arco de un violín.",
            "El pico golpea la barra en cada vaivén: es el toc-toc. Con muy poca holgura el anillo no llega a soltarse y se queda quieto; con mucha, apenas frena.",
            "Friedrich Pfeiffer lo estudió en los años ochenta como ejemplo de máquina con choques y rozamiento, y desde entonces es un problema clásico de la mecánica no lineal.",
            "La simulación es un modelo simplificado por fases (anillo atascado o suelto, golpe de pico), con valores parecidos a los de un juguete de unos 40 cm.",
        ],
        "cn": "El cono de Apolonio", "cn_sub": "circunferencia, elipse, parábola e hipérbola",
        "cn_desc": "El cono doble de Apolonio, dos conos unidos por el vértice, cortado por un plano. Según cómo esté inclinado el corte, sale una circunferencia, una elipse, una parábola o una hipérbola, que corta las dos hojas del cono.",
        "cn_p": "Inclina el plano o elige una cónica. Separa las piezas para ver bien el corte y arrastra para girarlo. A la derecha está el corte de frente, con sus focos.",
        "inc": "Inclinación", "alt": "Altura del corte", "sep": "Separar las piezas", "dand": "Esferas de Dandelin", "tipus": ["Circunferencia", "Elipse", "Parábola", "Hipérbola"],
        "cn_per": "Por qué salen cuatro curvas", "cn_per_l": [
            "Lo que decide es comparar la inclinación del plano con la de la generatriz (el lado del cono). Plano horizontal: circunferencia. Menos inclinado que la generatriz: elipse. Igual de inclinado: parábola. Más: hipérbola.",
            "La excentricidad mide lo mismo con un número: 0 en la circunferencia, entre 0 y 1 en la elipse, exactamente 1 en la parábola y más de 1 en la hipérbola.",
            "Las esferas de Dandelin (1822) tocan a la vez el cono y el plano. Los puntos donde tocan el plano son los focos. Por eso, en la elipse, la suma de distancias de un punto a los dos focos no cambia; en la hipérbola no cambia la diferencia.",
            "Apolonio de Perga les puso nombre hace unos 2.200 años. Kepler descubrió que los planetas giran en elipses, una pelota lanzada describe una parábola y la luz de una lámpara con pantalla dibuja hipérbolas en la pared.",
            "La hipérbola es la única cónica que corta las dos hojas del cono, la de abajo y la de arriba: por eso tiene dos ramas. Un cono de madera tiene una sola hoja y solo enseña una de las ramas.",
        ],
        "ef": "El caminante de la rampa",
        "ef_sub": "pies curvos y una pata suelta",
        "ef_desc": "Un juguete de madera (el elefante, aunque puede ser cualquier figura) baja un plano inclinado paso a paso, sin motor ni cuerda. Una pata va fija al cuerpo y la otra cuelga suelta, y los pies son curvos y ruedan.",
        "ef_p": "Un elefante de madera baja solo una rampa de 5 cm de alto y 35 cm de largo. Tiene un pie detrás del otro: el de delante va fijo al cuerpo y el de detrás cuelga de un eje y se balancea suelto. Las dos suelas son trozos de un mismo arco, con un solo centro de curvatura (la cruz azul).",
        "pend": "Pendiente",
        "rad": "Radio de los pies",
        "hcm": "Altura del centro de masas",
        "pes": "Peso de la pata suelta",
        "solta": "Soltarlo",
        "empeny": "Empujoncito",
        "diag": "Diagrama según la pendiente",
        "ef_per": "Cómo anda",
        "ef_per_l": [
            "Los dos pies van uno detrás del otro. El de delante es una pieza con el cuerpo. El de detrás cuelga de un eje que está dentro del cuerpo, casi en su centro de masas (el punto negro) y un poco por detrás del corte entre los dos pies.",
            "Las dos suelas son las dos mitades de un mismo arco de circunferencia. Cuando los pies se tocan forman una sola suela curva, con un solo centro de curvatura (la cruz azul), que no es el centro del disco: el radio de las suelas es de unos 8,6 cm y el del disco, de 5 cm.",
            "Como el centro de masas está por debajo del centro de curvatura, el juguete es un tentetieso: si se inclina, la gravedad lo devuelve. Por eso se mece adelante y atrás sin volcar.",
            "El paso. 1) Con los pies juntos, rueda hacia atrás como un solo arco: el apoyo pasa del pie de delante al de detrás. 2) Al llegar a la zona final del pie de detrás, este frena, pero el cuerpo sigue girando hacia atrás sobre el eje por inercia: los pies se separan hasta el tope (tic) y el de delante queda en el aire, un centímetro más abajo en la rampa. 3) El tentetieso vuelve hacia delante con los pies separados y el pie de delante aterriza más abajo. 4) El de detrás deja de tocar; como está suelto, la gravedad lo lleva contra el de delante (tac). Y vuelta a empezar.",
            "Solo avanza en el tramo en que los pies están separados: cada paso gana lo que se abre el hueco entre ellos y un pequeño resbalón. El resto es vaivén, que va y vuelve.",
            "El pie suelto no puede pasar por delante del fijo, porque choca con él, y hacia atrás tiene un tope. Se mueve solo por la gravedad, por los empujones del cuerpo en el eje y por los choques. La trompa hace de seguro: si se inclinara demasiado hacia delante, su punta tocaría la rampa y lo devolvería atrás. Andando normal, no toca nunca.",
            "Cada paso dura unos 0,9 segundos, con dos golpes de madera, y baja un poco el centro de masas: esa energía repone la que se pierde en los choques y con el roce. Las medidas tienen que encajar con la pendiente: anda entre unos 6° y 10°; con menos se queda meciéndose y con más se queda apoyado delante.",
            "La simulación es un modelo propio, de perfil: cada punto de las suelas que toca la rampa hace de muelle con roce. Sigue la descripción del pato andador de Christian Ucke (2012) y el modelo de Leine, Glocker y Van Campen (2003). Las medidas (pies de 3,4 cm, separación máxima de 1 cm, disco de 10 cm) salen del juguete; el peso de cada pieza es estimado.",
        ],
    },
    "ca": {
        "pc": "El picot", "pc_sub": "baixa per la barra picant",
        "pc_desc": "Un ocell de fusta amb una molla i un anell que balla al voltant d'una barra. El deixes anar a dalt i baixa a cops de bec, sense motor: és una oscil·lació que s'alimenta sola.",
        "pc_p": "Puja'l i deixa'l anar. Canvia el joc de l'anell i la duresa de la molla i mira com canvien el ritme i la velocitat de baixada.",
        "joc": "Joc de l'anell", "molla": "Molla", "puja": "Pujar-lo i deixar-lo anar", "pausa": "Pausa", "so": "So",
        "pc_per": "Com ho fa", "pc_per_l": [
            "El forat de l'anell és una mica més ample que la barra. Quan l'ocell es balanceja cap enfora o cap endins, l'anell s'inclina i s'encalla: fregament estàtic.",
            "Quan el balanceig torna a passar pel mig, l'anell es redreça, queda lliure i cau un tros fins que l'ocell s'allunya un altre cop del mig i el torna a encallar.",
            "A cada frenada, part de l'energia de la caiguda passa al balanceig, i per això no s'atura: la gravetat alimenta l'oscil·lació. És una oscil·lació autoexcitada del tipus «s'enganxa i rellisca», la mateixa família que el grinyol d'una porta o l'arc d'un violí.",
            "El bec pica la barra a cada anada i tornada: és el toc-toc. Amb molt poc joc l'anell no s'arriba a deixar anar i es queda quiet; amb molt, gairebé no frena.",
            "Friedrich Pfeiffer el va estudiar als anys vuitanta com a exemple de màquina amb xocs i fregament, i des de llavors és un problema clàssic de la mecànica no lineal.",
            "La simulació és un model simplificat per fases (anell encallat o lliure, cop de bec), amb valors semblants als d'una joguina d'uns 40 cm.",
        ],
        "cn": "El con d'Apol·loni", "cn_sub": "circumferència, el·lipse, paràbola i hipèrbola",
        "cn_desc": "El con doble d'Apol·loni, dos cons units pel vèrtex, tallat per un pla. Segons com estigui inclinat el tall, surt una circumferència, una el·lipse, una paràbola o una hipèrbola, que talla les dues fulles del con.",
        "cn_p": "Inclina el pla o tria una cònica. Separa les peces per veure bé el tall i arrossega per girar-lo. A la dreta hi ha el tall de cara, amb els focus.",
        "inc": "Inclinació", "alt": "Alçada del tall", "sep": "Separar les peces", "dand": "Esferes de Dandelin", "tipus": ["Circumferència", "El·lipse", "Paràbola", "Hipèrbola"],
        "cn_per": "Per què surten quatre corbes", "cn_per_l": [
            "El que decideix és comparar la inclinació del pla amb la de la generatriu (el costat del con). Pla horitzontal: circumferència. Menys inclinat que la generatriu: el·lipse. Igual d'inclinat: paràbola. Més: hipèrbola.",
            "L'excentricitat mesura el mateix amb un nombre: 0 a la circumferència, entre 0 i 1 a l'el·lipse, exactament 1 a la paràbola i més d'1 a la hipèrbola.",
            "Les esferes de Dandelin (1822) toquen alhora el con i el pla. Els punts on toquen el pla són els focus. Per això, a l'el·lipse, la suma de distàncies d'un punt als dos focus no canvia; a la hipèrbola no canvia la diferència.",
            "Apol·loni de Perge els va posar nom fa uns 2.200 anys. Kepler va descobrir que els planetes giren en el·lipses, una pilota llançada descriu una paràbola i la llum d'un llum amb pantalla dibuixa hipèrboles a la paret.",
            "La hipèrbola és l'única cònica que talla les dues fulles del con, la de baix i la de dalt: per això té dues branques. Un con de fusta només té una fulla i només n'ensenya una de les branques.",
        ],
        "ef": "El caminant de la rampa",
        "ef_sub": "peus corbats i una pota solta",
        "ef_desc": "Una joguina de fusta (l'elefant, però pot ser qualsevol figura) baixa un pla inclinat pas a pas, sense motor ni corda. Una pota va fixa al cos i l'altra penja solta, i els peus són corbats i rodolen.",
        "ef_p": "Un elefant de fusta baixa tot sol una rampa de 5 cm d'alt i 35 cm de llarg. Té un peu darrere de l'altre: el de davant va fix al cos i el de darrere penja d'un eix i es balanceja solt. Les dues soles són trossos d'un mateix arc, amb un sol centre de curvatura (la creu blava).",
        "pend": "Pendent",
        "rad": "Radi dels peus",
        "hcm": "Altura del centre de masses",
        "pes": "Pes de la pota solta",
        "solta": "Deixar-lo anar",
        "empeny": "Empenteta",
        "diag": "Diagrama segons el pendent",
        "ef_per": "Com camina",
        "ef_per_l": [
            "Els dos peus van l'un darrere de l'altre. El de davant és una peça amb el cos. El de darrere penja d'un eix que és dins del cos, gairebé al seu centre de masses (el punt negre) i una mica per darrere del tall entre els dos peus.",
            "Les dues soles són les dues meitats d'un mateix arc de circumferència. Quan els peus es toquen formen una sola sola corbada, amb un sol centre de curvatura (la creu blava), que no és el centre del disc: el radi de les soles és d'uns 8,6 cm i el del disc, de 5 cm.",
            "Com que el centre de masses és per sota del centre de curvatura, la joguina és un saltamartí: si s'inclina, la gravetat la torna. Per això es gronxa endavant i enrere sense bolcar.",
            "El pas. 1) Amb els peus junts, roda enrere com un sol arc: el suport passa del peu de davant al de darrere. 2) En arribar a la zona final del peu de darrere, aquest frena, però el cos continua girant enrere sobre l'eix per inèrcia: els peus se separen fins al topall (tic) i el de davant queda a l'aire, un centímetre més avall a la rampa. 3) El saltamartí torna endavant amb els peus separats i el peu de davant aterra més avall. 4) El de darrere deixa de tocar; com que és solt, la gravetat el porta contra el de davant (tac). I tornem-hi.",
            "Només avança en el tram en què els peus estan separats: cada pas guanya el que s'obre el forat entre ells i una petita relliscada. La resta és vaivé, que va i torna.",
            "El peu solt no pot passar per davant del fix, perquè hi xoca, i enrere té un topall. Es mou només per la gravetat, per les empentes del cos a l'eix i pels xocs. La trompa fa d'assegurança: si s'inclinés massa endavant, la punta tocaria la rampa i el tornaria enrere. Caminant normal, no toca mai.",
            "Cada pas dura uns 0,9 segons, amb dos cops de fusta, i baixa una mica el centre de masses: aquesta energia reposa la que es perd en els xocs i amb el fregament. Les mides han d'encaixar amb el pendent: camina entre uns 6° i 10°; amb menys es queda gronxant-se i amb més es queda recolzat al davant.",
            "La simulació és un model propi, de perfil: cada punt de les soles que toca la rampa fa de molla amb fregament. Segueix la descripció de l'ànec caminador de Christian Ucke (2012) i el model de Leine, Glocker i Van Campen (2003). Les mides (peus de 3,4 cm, separació màxima d'1 cm, disc de 10 cm) surten de la joguina; el pes de cada peça és estimat.",
        ],
    },
    "en": {
        "pc": "The woodpecker", "pc_sub": "it pecks its way down the pole",
        "pc_desc": "A wooden bird with a spring and a sleeve that wobbles round a pole. Let it go at the top and it pecks its way down, with no motor: an oscillation that feeds itself.",
        "pc_p": "Lift it up and let it go. Change the play in the sleeve and the stiffness of the spring and watch the rhythm and the speed change.",
        "joc": "Play in the sleeve", "molla": "Spring", "puja": "Lift it and let go", "pausa": "Pause", "so": "Sound",
        "pc_per": "How it works", "pc_per_l": [
            "The hole in the sleeve is slightly wider than the pole. When the bird rocks outwards or inwards, the sleeve tilts and jams: static friction.",
            "When the rocking passes back through the middle, the sleeve straightens, comes loose and drops a little until the bird swings away from the middle again and jams it.",
            "At every jam, part of the energy of the fall goes into the rocking, so it never stops: gravity feeds the oscillation. It is a self-excited stick-slip oscillation, the same family as a creaking door or a violin bow.",
            "The beak hits the pole on every swing: that is the tap-tap. With very little play the sleeve never comes loose and it stays put; with a lot, it hardly brakes.",
            "Friedrich Pfeiffer studied it in the 1980s as an example of a machine with impacts and friction, and it has been a classic problem in nonlinear mechanics ever since.",
            "The simulation is a simplified model in phases (sleeve jammed or loose, beak strike), with values similar to a toy about 40 cm tall.",
        ],
        "cn": "Apollonius' cone", "cn_sub": "circle, ellipse, parabola and hyperbola",
        "cn_desc": "Apollonius' double cone, two cones joined at the tip, cut by a plane. Depending on how the cut is tilted you get a circle, an ellipse, a parabola or a hyperbola, which cuts both halves of the cone.",
        "cn_p": "Tilt the plane or choose a conic. Pull the pieces apart to see the cut and drag to turn it. On the right is the cut face on, with its foci.",
        "inc": "Tilt", "alt": "Height of the cut", "sep": "Pull the pieces apart", "dand": "Dandelin spheres", "tipus": ["Circle", "Ellipse", "Parabola", "Hyperbola"],
        "cn_per": "Why four curves", "cn_per_l": [
            "What decides is how the tilt of the plane compares with the tilt of the slant side of the cone. Horizontal plane: circle. Less steep than the slant side: ellipse. Just as steep: parabola. Steeper: hyperbola.",
            "The eccentricity measures the same thing with a number: 0 for the circle, between 0 and 1 for the ellipse, exactly 1 for the parabola and more than 1 for the hyperbola.",
            "Dandelin spheres (1822) touch both the cone and the plane. The points where they touch the plane are the foci. That is why, on an ellipse, the sum of the distances from a point to the two foci stays the same; on a hyperbola the difference does.",
            "Apollonius of Perga named them about 2,200 years ago. Kepler found that the planets move in ellipses, a thrown ball follows a parabola and a lampshade casts hyperbolas on the wall.",
            "The hyperbola is the only conic that cuts both halves of the cone, the lower and the upper one: that is why it has two branches. A wooden cone has only one half and shows just one branch.",
        ],
        "ef": "The ramp walker",
        "ef_sub": "curved feet and a loose leg",
        "ef_desc": "A wooden toy (the elephant, though it could be any figure) walks down a slope step by step, with no motor or spring. One leg is fixed to the body and the other hangs loose, and the feet are curved and roll.",
        "ef_p": "A wooden elephant walks down a ramp 5 cm high and 35 cm long all by itself. One foot is behind the other: the front one is fixed to the body and the back one hangs from an axle and swings freely. Both soles are pieces of the same arc, with a single centre of curvature (the blue cross).",
        "pend": "Slope",
        "rad": "Radius of the feet",
        "hcm": "Height of the centre of mass",
        "pes": "Weight of the loose leg",
        "solta": "Let it go",
        "empeny": "Little push",
        "diag": "Diagram against the slope",
        "ef_per": "How it walks",
        "ef_per_l": [
            "The two feet go one behind the other. The front one is part of the body. The rear one hangs from an axle inside the body, almost at its centre of mass (the black dot) and slightly behind the split between the two feet.",
            "The two soles are the two halves of a single circular arc. When the feet touch they form one curved sole, with a single centre of curvature (the blue cross), which is not the centre of the disc: the soles have a radius of about 8.6 cm and the disc, 5 cm.",
            "Since the centre of mass lies below the centre of curvature, the toy is a roly-poly: if it tilts, gravity brings it back. That is why it rocks back and forth without tipping over.",
            "The step. 1) With the feet together, it rolls backwards as a single arc: the support moves from the front foot to the rear one. 2) On reaching the end zone of the rear foot, that foot slows down, but the body keeps turning backwards about the axle by inertia: the feet separate up to the stop (tick) and the front one is left in the air, one centimetre further down the ramp. 3) The roly-poly comes forward again with the feet apart and the front foot lands further down. 4) The rear foot stops touching; being loose, gravity swings it against the front one (tock). And so on.",
            "It only advances while the feet are apart: each step gains the gap that opens between them plus a small slip. The rest is rocking, which goes and comes back.",
            "The loose foot cannot get ahead of the fixed one, because it hits it, and it has a stop behind. It is moved only by gravity, by the pushes of the body at the axle and by the collisions. The trunk is a safety catch: if it tilted too far forward, its tip would touch the ramp and send it back. In normal walking it never touches.",
            "Each step lasts about 0.9 seconds, with two knocks of wood, and lowers the centre of mass a little: that energy replaces what is lost in the collisions and through friction. The measurements have to match the slope: it walks between about 6° and 10°; with less it just rocks and with more it stays leaning forward.",
            "The simulation is a model of our own, in profile: each point of the soles that touches the ramp acts as a spring with friction. It follows the description of the walking duck by Christian Ucke (2012) and the model by Leine, Glocker and Van Campen (2003). The measurements (3.4 cm feet, 1 cm maximum gap, 10 cm disc) come from the toy; the weight of each piece is an estimate.",
        ],
    },
}


def _pag12(lang, slug, k, cos, js):
    v = V12[lang]
    return pagina(lang, f"/docencia/juegos/{slug}/", v[k], v[k + "_desc"], migues(lang), cos,
                  extra_head=f'<script defer src="/assets/js/{js}.js?v={V}"></script>\n')


def picot_pag(lang):
    v = V12[lang]
    cos = capcalera(lang, v["pc"], v["pc_p"]) + f"""
    <div id="picot" class="jc-app pk">
      <div class="dn-eines">
        <label class="dn-camp">{v["joc"]} <input type="range" id="pk-joc" min="1" max="10" value="4"> <b id="pk-joc-val"></b></label>
        <label class="dn-camp">{v["molla"]} <input type="range" id="pk-molla" min="3" max="8" step="0.5" value="5"> <b id="pk-molla-val"></b></label>
        <label class="dn-camp"><input type="checkbox" id="pk-so"> {v["so"]}</label>
      </div>
      <canvas class="jc-cv" id="pk-cv" width="900" height="460"></canvas>
      <p class="kb-msg" id="pk-msg" role="status"></p>
      <div class="dn-accions">
        <button type="button" class="btn dn-primari" id="pk-puja">{v["puja"]}</button>
        <button type="button" class="btn btn-secondary" id="pk-pausa">{v["pausa"]}</button>
      </div>
      <dl class="gl-dades" id="pk-dades"></dl>
      <canvas class="jc-cv jc-graf" id="pk-gr" width="900" height="220"></canvas>
    </div>
""" + plec(v["pc_per"], v["pc_per_l"])
    return _pag12(lang, "pajaro-carpintero", "pc", cos, "picot")


def coniques_pag(lang):
    v = V12[lang]
    cos = capcalera(lang, v["cn"], v["cn_p"]) + f"""
    <div id="coniques" class="jc-app cn">
      <div class="dn-eines">
        {seg("data-tipus", list(enumerate(v["tipus"])), v["cn"])}
      </div>
      <div class="dn-eines">
        <label class="dn-camp">{v["inc"]} <input type="range" id="cn-b" min="0" max="88" step="0.5" value="38"> <b id="cn-b-val"></b></label>
        <label class="dn-camp">{v["alt"]} <input type="range" id="cn-z" min="0.2" max="3" step="0.01" value="1"></label>
        <label class="dn-camp">{v["sep"]} <input type="range" id="cn-sep" min="0" max="60" value="22"></label>
        <label class="dn-camp"><input type="checkbox" id="cn-dand"> {v["dand"]}</label>
      </div>
      <canvas class="jc-cv jc-mou" id="cn-cv" width="900" height="480"></canvas>
      <p class="kb-msg ok" id="cn-msg" role="status"></p>
      <dl class="gl-dades" id="cn-dades"></dl>
    </div>
""" + plec(v["cn_per"], v["cn_per_l"])
    return _pag12(lang, "secciones-conicas", "cn", cos, "conica")


def elefant_pag(lang):
    v = V12[lang]
    cos = capcalera(lang, v["ef"], v["ef_p"]) + f"""
    <div id="elefant" class="jc-app ef">
      <canvas class="jc-cv" id="el-cv" width="900" height="640"></canvas>
      <p class="kb-msg" id="el-msg" role="status"></p>
      <div class="dn-accions">
        <button type="button" class="btn dn-primari" id="el-solta">{v["solta"]}</button>
      </div>
      <dl class="gl-dades" id="el-dades"></dl>
      <canvas class="jc-cv jc-graf" id="el-gr" width="900" height="200"></canvas>
    </div>
""" + plec(v["ef_per"], v["ef_per_l"])
    return _pag12(lang, "elefante-rampa", "ef", cos, "elefant")


NOUS12 = (("pajaro-carpintero", picot_pag), ("secciones-conicas", coniques_pag), ("elefante-rampa", elefant_pag))
FITXES12 = (("pajaro-carpintero", "pc"), ("secciones-conicas", "cn"), ("elefante-rampa", "ef"))


# ─── Les targetes del racó (l'Àlex, 16/12/2026: «cambiar la vista a cards»).
# Una sola llista per al hub i per al full de /docencia/ (build_docencia_index.py
# la importa). Cada joc porta una icona de línia pròpia.
ICONES_JOCS = {
    "cifras": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.2"/>',
    "haz-24": '<rect x="3" y="3" width="8" height="8" rx="1.5"/><rect x="13" y="3" width="8" height="8" rx="1.5"/><rect x="3" y="13" width="8" height="8" rx="1.5"/><rect x="13" y="13" width="8" height="8" rx="1.5"/>',
    "contrarreloj": '<circle cx="12" cy="13.5" r="7.5"/><path d="M12 13.5V9.5M10 2.5h4M18.5 6.5l1.5-1.5"/>',
    "cadena": '<rect x="2.5" y="8.5" width="10" height="7" rx="3.5"/><rect x="11.5" y="8.5" width="10" height="7" rx="3.5"/>',
    "estimacion": '<path d="M4 9.5c2.5-2.5 5.5 2.5 8 0s5.5 2.5 8 0M4 15.5c2.5-2.5 5.5 2.5 8 0s5.5 2.5 8 0"/>',
    "piramide": '<rect x="9" y="3" width="6" height="5" rx="1"/><rect x="6" y="9.5" width="6" height="5" rx="1"/><rect x="12" y="9.5" width="6" height="5" rx="1"/><rect x="3" y="16" width="6" height="5" rx="1"/><rect x="9" y="16" width="6" height="5" rx="1"/><rect x="15" y="16" width="6" height="5" rx="1"/>',
    "ecuaciones": '<path d="M12 3v17M7 20h10M4 6h16"/><path d="M4 6l-2.5 6h5zM20 6l-2.5 6h5z"/>',
    "konigsberg": '<circle cx="5" cy="6" r="2"/><circle cx="19" cy="6" r="2"/><circle cx="5" cy="18" r="2"/><circle cx="19" cy="18" r="2"/><path d="M7 6h10M5 8v8M19 8v8M7 18h10M6.5 7.5l11 9"/>',
    "hanoi": '<path d="M2 20h20M5 20V7M12 20V7M19 20V7"/><rect x="2.5" y="16.5" width="5" height="2" rx="1"/><rect x="3.2" y="13.5" width="3.6" height="2" rx="1"/><rect x="10" y="16.5" width="4" height="2" rx="1"/>',
    "nim": '<path d="M5 4v6M9 4v6M13 4v6M7 14v6M11 14v6M15 14v6M19 14v6"/>',
    "monty-hall": '<rect x="2" y="5" width="5.5" height="15" rx="1"/><rect x="9.25" y="5" width="5.5" height="15" rx="1"/><rect x="16.5" y="5" width="5.5" height="15" rx="1"/><path d="M6 13h.01M13.25 13h.01M20.5 13h.01"/>',
    "galton": '<path d="M12 3h.01M9.5 6h.01M14.5 6h.01M7 9h.01M12 9h.01M17 9h.01"/><path d="M3 21h18M5 21v-2M8.5 21v-5M12 21v-8M15.5 21v-5M19 21v-2"/>',
    "cumpleanos": '<rect x="4" y="12" width="16" height="8" rx="1.5"/><path d="M4 16c2 1.5 4-1.5 6 0s4-1.5 6 0 3 1 4 0M8 12V9M12 12V9M16 12V9M8 6.5v.01M12 6.5v.01M16 6.5v.01"/>',
    "buffon": '<path d="M2 6h20M2 12h20M2 18h20M5 15l6-7M13 20l4-11M15 9l6 4"/>',
    "caos": '<path d="M12 3l9 17H3z"/><path d="M7.5 11.5h9M12 20l-4.5-8.5M12 20l4.5-8.5"/>',
    "collatz": '<path d="M3 18l3-9 3 4 3-9 3 7 3-3 3 10"/><circle cx="21" cy="18" r="1.2"/>',
    "cuatro-colores": '<path d="M3 4h8v8H3zM11 4h10v6H11zM3 12h6v8H3zM9 12h12v8H9z"/><path d="M11 10v2"/>',
    "mobius": '<path d="M3 12c0-4 4-6 9 0s9 4 9 0-4-6-9 0-9 4-9 0z"/>',
    "vida": '<rect x="3" y="3" width="18" height="18" rx="1.5"/><path d="M9 3v18M15 3v18M3 9h18M3 15h18"/><path d="M10.5 4.5h3v3h-3zM16.5 10.5h3v3h-3zM4.5 16.5h3v3h-3zM10.5 16.5h3v3h-3zM16.5 16.5h3v3h-3z" fill="currentColor" stroke="none"/>',
    "fractales": '<path d="M12 3l9 16H3z"/><path d="M7.5 11h9M12 19l-4.5-8M12 19l4.5-8"/>',
    "criptografia": '<rect x="5" y="11" width="14" height="10" rx="1.5"/><path d="M8 11V7.5a4 4 0 0 1 8 0V11M12 15v2"/>',
    "teselaciones": '<path d="M12 2.5l4.5 2.6v5.2L12 12.9l-4.5-2.6V5.1zM7.5 10.3v5.2L3 18.1M16.5 10.3v5.2l4.5 2.6M7.5 15.5L12 18.1l4.5-2.6M12 18.1v3.4"/>',
    "dilema-prisionero": '<circle cx="7" cy="7" r="3"/><circle cx="17" cy="7" r="3"/><path d="M2 20c0-3 2.2-5.5 5-5.5s5 2.5 5 5.5M12 20c0-3 2.2-5.5 5-5.5s5 2.5 5 5.5"/>',
    "simpson": '<path d="M3 21h18M5 21v-9M8 21v-6M13 21v-12M16 21v-8"/><path d="M4 7l5 3 5-6 6 4"/>',
    "rattleback": '<path d="M2.5 13c2-3.5 17-3.5 19 0-2 4-17 4-19 0z"/><path d="M8 6a6 3 0 0 1 8 0M16 6l-.5-1.8M16 6l-1.9.3"/>',
    "tippe-top": '<circle cx="12" cy="14" r="6.5"/><path d="M12 7.5V3M8 9.5h8"/>',
    "reuleaux": '<path d="M12 3.5L19.4 16.3A8.5 8.5 0 0 1 4.6 16.3zM12 3.5A8.5 8.5 0 0 1 19.4 16.3M19.4 16.3A8.5 8.5 0 0 1 4.6 16.3M4.6 16.3A8.5 8.5 0 0 1 12 3.5"/>',
    "ruedas-cuadradas": '<rect x="7" y="3" width="10" height="10" rx="0.5"/><path d="M2 20c2.5-3 5.5-3 7.5 0s5-3 7.5 0 3.5-2 5 0"/><circle cx="12" cy="8" r="1"/>',
    "braquistocrona": '<path d="M3 4c1 9 6 14 18 15"/><path d="M3 4l18 15" stroke-dasharray="2 2"/><circle cx="3" cy="4" r="1.3"/><circle cx="21" cy="19" r="1.3"/>',
    "solidos-platonicos": '<path d="M12 2.5l8.5 5v9L12 21.5l-8.5-5v-9z"/><path d="M12 2.5v9.5M3.5 7.5L12 12l8.5-4.5M12 12v9.5"/>',
    "hipercubo": '<rect x="3" y="3" width="13" height="13"/><rect x="8" y="8" width="13" height="13"/><path d="M3 3l5 5M16 3l5 5M3 16l5 5M16 16l5 5"/>',
    "lissajous": '<path d="M12 12c3-6 7-8 8-6s-2 7-8 6-9 1-8 6 5 0 8-6z"/>',
    "penrose": '<path d="M12 3l3 4.5-3 4.5-3-4.5zM12 12l5.5-1 2 5.5-5.5 1zM12 12l-5.5-1-2 5.5 5.5 1zM12 12l2 5.5-2 3.5-2-3.5z"/>',
    "superficies-minimas": '<circle cx="5" cy="6" r="2"/><circle cx="19" cy="6" r="2"/><circle cx="5" cy="18" r="2"/><circle cx="19" cy="18" r="2"/><path d="M6.5 7.3L9.5 12 6.5 16.7M17.5 7.3L14.5 12l3 4.7M9.5 12h5"/>',
    "catenaria": '<path d="M3 5c3 15 15 15 18 0"/><circle cx="3" cy="5" r="1.3"/><circle cx="21" cy="5" r="1.3"/>',
    "pitagoras": '<path d="M5 19V9l8 10z"/><path d="M5 9H1v-.01M5 19h8"/><rect x="5" y="19" width="8" height="2.5" rx="0"/><path d="M5 9l8 10M13 19l6-5-8-5"/>',
    "infinitos-primos": '<path d="M7 12c0-2.5 2-4 3.5-4S14 12 12 12s3.5 4 5 4 3.5-1.5 3.5-4-2-4-3.5-4-2 1.5-5 4-3 4-5 4S3 14.5 3 12s2-4 3.5-4"/>',
    "formula-euler": '<path d="M12 3l8 5v8l-8 5-8-5V8z"/><path d="M4 8l8 5 8-5M12 13v8"/><circle cx="12" cy="3" r="1.2" fill="currentColor"/>',
    "teorema-pick": '<path d="M4 4h.01M10 4h.01M16 4h.01M4 10h.01M16 10h.01M22 10h.01M4 16h.01M10 16h.01M22 16h.01M4 22h.01M16 22h.01"/><path d="M10 4l12 6-6 12-12-6z"/>',
    "napoleon-morley": '<path d="M4 19L10 6l10 13z"/><path d="M10 13l3.5 2.5-4 .5z"/>',
    "recta-euler": '<path d="M5 20L9 4l11 16z"/><path d="M2 21L22 3" stroke-dasharray="2 2"/><circle cx="11" cy="13" r="1.3"/>',
    "galeria-arte": '<path d="M3 20V8l4 4V4l5 6 3-6 3 7 3-3v12z"/><circle cx="12" cy="15" r="1.4" fill="currentColor"/>',
    "sumas-sin-palabras": '<rect x="3" y="3" width="4" height="4"/><path d="M3 7v4h8V3H7M3 11v4h12V3h-4M3 15v6h18V3h-6"/>',
    "hotel-hilbert": '<rect x="4" y="3" width="16" height="18" rx="1"/><path d="M8 7h2M14 7h2M8 11h2M14 11h2M8 15h2M14 15h2M11 21v-3h2v3"/>',
    "puzzle-15": '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M9 3v18M15 3v18M3 9h18M3 15h18"/><path d="M15.8 15.8h4.4v4.4h-4.4z" fill="currentColor" stroke="none" opacity=".25"/>',
    "lobo-cabra-col": '<path d="M2 17c2 1.5 4 1.5 6 0s4-1.5 6 0 4 1.5 6 0 2-.5 2-.5"/><path d="M6 13h12l-2 3H8z"/><path d="M12 13V6l4 3h-4"/>',
    "jarras": '<path d="M4 6h6v14H4zM13 3h7v17h-7z"/><path d="M4 14h6M13 12h7"/>',
    "ocho-reinas": '<path d="M5 18l-1.5-9 4.5 4 4-7 4 7 4.5-4L19 18z"/><path d="M5 21h14"/>',
    "salto-caballo": '<path d="M7 21h11v-2c0-4-2-6-2-9l1.5-3L14 5l-2-2-1 3C8 7 6 10 6 13l3 .5 2-1.5-2 4-2 3z"/>',
    "doce-monedas": '<path d="M12 4v15M7 20h10M4 7h16"/><path d="M4 7l-2.5 6h5zM20 7l-2.5 6h5z"/><circle cx="4" cy="11" r="1"/><circle cx="20" cy="11" r="1"/>',
    "tres-casas": '<path d="M2 7l3-3 3 3v3H2zM9 7l3-3 3 3v3H9zM16 7l3-3 3 3v3h-6z"/><circle cx="5" cy="19" r="2"/><circle cx="12" cy="19" r="2"/><circle cx="19" cy="19" r="2"/><path d="M5 10v7M12 10l-6 7.5M19 10l-6.5 7.5"/>',
    "cerillas": '<path d="M5 4v7M5 13v7M5 4h6M11 4v7M5 12h6M14 12h6M17 9v6"/><circle cx="5" cy="4" r="1.2" fill="currentColor"/><circle cx="11" cy="4" r="1.2" fill="currentColor"/>',
    "cuadrados-magicos": '<rect x="3" y="3" width="18" height="18" rx="1.5"/><path d="M9 3v18M15 3v18M3 9h18M3 15h18M3 3l18 18"/>',
    "cuadrado-perdido": '<path d="M2 20h20L2 9z"/><path d="M13 20v-4h4v4" stroke-dasharray="1.5 1.5"/>',
    "pi": '<circle cx="12" cy="12" r="9"/><path d="M7 9h10M10 9v8M14 9v6.5c0 1 .6 1.5 1.5 1.5"/>',
    "numero-aureo": '<rect x="2.5" y="5" width="19" height="14" rx="1"/><path d="M14.5 5v14M14.5 12h7M18 12v7"/><path d="M14.5 19A9 9 0 0 1 5.5 10a5 5 0 0 1 9-5"/>',
    "triangulo-pascal": '<path d="M12 3.5h.01M9.5 8h.01M14.5 8h.01M7 12.5h.01M12 12.5h.01M17 12.5h.01M4.5 17h.01M9.5 17h.01M14.5 17h.01M19.5 17h.01"/><path d="M12 2l10 18H2z"/>',
    "kaprekar": '<path d="M4 7h7M4 12h7M4 17h7M15 7l5 5-5 5"/>',
    "trucos-cifras": '<path d="M4 19L14 9M14 9l2-4 1 3 3 1-4 2z"/><path d="M5 5h.01M9 3h.01M19 15h.01M21 19h.01"/>',
    "numeros-grandes": '<rect x="3" y="3" width="18" height="18" rx="1"/><path d="M3 12h18M12 3v18"/><path d="M5 19.5h.01M8 18v3M15 14v5M19 4v8" />',
    "benford": '<path d="M3 21h18M5 21V6M9 21v-8M13 21v-10.5M17 21v-12M5 21v0"/><path d="M5 6l4 7 4-2.5 4-1.5"/>',
    "falsos-positivos": '<circle cx="6" cy="6" r="2"/><circle cx="12" cy="6" r="2"/><circle cx="18" cy="6" r="2"/><circle cx="6" cy="12" r="2"/><circle cx="12" cy="12" r="2" fill="currentColor"/><circle cx="18" cy="12" r="2"/><circle cx="6" cy="18" r="2"/><circle cx="12" cy="18" r="2"/><circle cx="18" cy="18" r="2"/>',
    "dados-efron": '<rect x="2.5" y="8" width="10" height="10" rx="2"/><rect x="12" y="3" width="9.5" height="9.5" rx="2"/><path d="M6 11.5h.01M9 14.5h.01M15 6h.01M18.5 9.5h.01M16.8 7.8h.01"/>',
    "cromos": '<rect x="3" y="4" width="18" height="16" rx="1.5"/><path d="M9 4v16M15 4v16M3 12h18"/><path d="M10.5 13.5h3v5h-3z" fill="currentColor" stroke="none" opacity=".3"/>',
    "secretaria": '<circle cx="5" cy="9" r="2"/><circle cx="12" cy="9" r="2"/><circle cx="19" cy="9" r="2"/><path d="M2 18c0-2.5 1.4-4 3-4s3 1.5 3 4M9 18c0-2.5 1.4-4 3-4s3 1.5 3 4M16 18c0-2.5 1.4-4 3-4s3 1.5 3 4"/><path d="M17 3.5l2 2 3-3"/>',
    "votaciones": '<rect x="4" y="11" width="16" height="10" rx="1"/><path d="M8 11V4h8v7M10 7h4M8 15h8"/>',
    "pendulo-doble": '<path d="M12 3v.01M12 3l-4 7 7 5"/><circle cx="12" cy="3" r="1.2"/><circle cx="8" cy="10" r="2"/><circle cx="15" cy="15" r="2"/><path d="M4 20c3-2 6 1 9-1s5-2 7 0" stroke-dasharray="2 2"/>',
    "ola-pendulos": '<path d="M2 3h20M4 3v9M7 3v12M10 3v14M13 3v13M16 3v10M19 3v7"/><circle cx="4" cy="13" r="1.3"/><circle cx="7" cy="16" r="1.3"/><circle cx="10" cy="18" r="1.3"/><circle cx="13" cy="17" r="1.3"/><circle cx="16" cy="14" r="1.3"/><circle cx="19" cy="11" r="1.3"/>',
    "efecto-dzhanibekov": '<rect x="5" y="8" width="14" height="8" rx="1" transform="rotate(-20 12 12)"/><path d="M12 2v3M12 19v3"/><path d="M16 4a6 3 0 0 1 2 2"/>',
    "billares": '<rect x="2.5" y="5" width="19" height="14" rx="2"/><path d="M5 16l5-8 5 8 4-6"/><circle cx="5" cy="16" r="1.3" fill="currentColor"/>',
    "espejos": '<path d="M3 20a12 12 0 0 1 18 0"/><path d="M6 3v13M12 3v8M18 3v13M6 16l6-5M18 16l-6-5"/><circle cx="12" cy="11" r="1.2" fill="currentColor"/>',
    "voladizo": '<path d="M2 21h10v-3"/><rect x="5" y="15" width="9" height="3"/><rect x="7.5" y="12" width="9" height="3"/><rect x="9.5" y="9" width="9" height="3"/><rect x="11" y="6" width="9" height="3"/>',
    "orbitas-kepler": '<ellipse cx="12" cy="12" rx="10" ry="6"/><circle cx="8" cy="12" r="2" fill="currentColor"/><circle cx="20.5" cy="9" r="1.3"/><path d="M8 12l12.5-3"/>',
    "problema-sofa": '<path d="M2 20h18V3M2 14h12V3"/><path d="M8 18.5c0-2.5 2-4.5 4.5-4.5M6 18.5h4"/>',
    "rsa": '<circle cx="8" cy="12" r="4"/><path d="M12 12h10M18 12v3M21 12v2"/>',
    "digitos-control": '<rect x="2.5" y="6" width="19" height="12" rx="2"/><path d="M6 10v4M9 10v4M12 10v4M15 10v4"/><path d="M17.5 12.5l1.2 1.2 2-2.5"/>',
    "viajante": '<circle cx="5" cy="6" r="2"/><circle cx="18" cy="4" r="2"/><circle cx="20" cy="15" r="2"/><circle cx="9" cy="19" r="2"/><circle cx="12" cy="11" r="2"/><path d="M7 6.5l9-2M18.5 6l1.2 7M18.3 16.3l-7.5 2.2M8 17.3l3-4.6M10.5 9.5L6.5 7.5"/>',
    "red-neuronal": '<circle cx="4" cy="8" r="2"/><circle cx="4" cy="16" r="2"/><circle cx="12" cy="5" r="2"/><circle cx="12" cy="12" r="2"/><circle cx="12" cy="19" r="2"/><circle cx="20" cy="12" r="2"/><path d="M6 8l4-3M6 8l4 4M6 8l4 11M6 16l4-11M6 16l4-4M6 16l4 3M14 5l4 7M14 12h4M14 19l4-7"/>',
    "codigo-secreto": '<circle cx="5" cy="8" r="2"/><circle cx="10" cy="8" r="2"/><circle cx="15" cy="8" r="2"/><circle cx="20" cy="8" r="2"/><path d="M4 15h16"/><circle cx="6" cy="18" r="1" fill="currentColor"/><circle cx="10" cy="18" r="1"/>',
    "sombreros": '<path d="M3 15h8M5 15l1.5-6h3L11 15"/><path d="M13 15h8M15 15l1.5-6h3L21 15" fill="currentColor"/><circle cx="7" cy="18.5" r="2"/><circle cx="17" cy="18.5" r="2"/>',
    "mentirosos": '<rect x="3" y="4" width="7" height="16" rx="1"/><rect x="14" y="4" width="7" height="16" rx="1"/><circle cx="8" cy="12" r=".8" fill="currentColor"/><circle cx="16" cy="12" r=".8" fill="currentColor"/>',
    "einstein": '<rect x="3" y="4" width="18" height="16" rx="1.5"/><path d="M3 9.3h18M3 14.6h18M9 4v16M15 4v16"/><path d="M10.5 11.5l1.3 1.3 2-2.5"/>',
    "pajaro-carpintero": '<path d="M17 3v18M14 9l3 1"/><ellipse cx="10.5" cy="13" rx="3" ry="5" transform="rotate(-20 10.5 13)"/><circle cx="11.5" cy="7.5" r="2.2"/><path d="M13.5 7l3-0.5"/>',
    "secciones-conicas": '<path d="M12 2.5L4.5 20M12 2.5L19.5 20"/><ellipse cx="12" cy="20" rx="7.5" ry="1.8"/><path d="M6 15.5c3-1.8 8-3.2 12-3"/>',
    "elefante-rampa": '<path d="M2.5 20.5L21.5 15"/><circle cx="11" cy="9" r="5.5"/><path d="M9 14.5l-1.5 4.5M13 14.5l2 3.5M16 9.5c1.5 1 1.6 3 1 4.5"/>',
    "cubo": '<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z"/><path d="M4 7.5L12 12l8-4.5M12 12v9"/><path d="M6.7 9l8 4.5M9.3 4.5l8 4.5M4 12l8 4.5M8 19l0-9"/>',
    "levitron": '<rect x="3" y="18" width="18" height="3" rx="1"/><path d="M6 10.5h12l-1.5 2h-9zM12 10.5V7M12 12.5v1.5"/><path d="M8 15.5h.01M12 15.5h.01M16 15.5h.01"/>',
}


# Les set seccions del rincón (catàleg, 16/12/26). Cada secció: (clau del títol, slugs en ordre).
SECCIONS = [
    ("calc", ["cifras", "haz-24", "contrarreloj", "cadena", "estimacion", "piramide", "ecuaciones"]),
    ("acert", ["konigsberg", "hanoi", "puzzle-15", "lobo-cabra-col", "jarras", "ocho-reinas", "salto-caballo", "doce-monedas",
               "tres-casas", "cerillas", "cuadrados-magicos", "cuadrado-perdido", "viajante", "sombreros", "mentirosos", "einstein", "cubo"]),
    ("estr", ["codigo-secreto", "nim", "cuatro-colores", "dilema-prisionero", "monty-hall", "dados-efron", "secretaria"]),
    ("geo", ["reuleaux", "ruedas-cuadradas", "braquistocrona", "solidos-platonicos", "hipercubo", "lissajous", "penrose",
             "superficies-minimas", "catenaria", "secciones-conicas", "mobius", "fractales", "caos", "teselaciones", "vida", "problema-sofa"]),
    ("teo", ["pitagoras", "infinitos-primos", "formula-euler", "teorema-pick", "napoleon-morley", "recta-euler", "galeria-arte",
             "sumas-sin-palabras", "hotel-hilbert"]),
    ("num", ["pi", "numero-aureo", "triangulo-pascal", "kaprekar", "trucos-cifras", "numeros-grandes", "collatz", "benford",
             "cumpleanos", "galton", "buffon", "falsos-positivos", "simpson", "cromos", "votaciones", "criptografia", "rsa",
             "digitos-control", "red-neuronal"]),
    ("fis", ["rattleback", "tippe-top", "levitron", "pendulo-doble", "ola-pendulos", "efecto-dzhanibekov", "billares", "espejos",
             "voladizo", "orbitas-kepler", "pajaro-carpintero", "elefante-rampa"]),
]
# El nivell de cada pàgina: el curs a partir del qual s'entén («tots», ESO o batxillerat).
NIVELLS = {"pajaro-carpintero": "tots", "elefante-rampa": "tots", "secciones-conicas": "eso", "cifras": "tots", "haz-24": "tots", "contrarreloj": "tots", "cadena": "tots", "estimacion": "tots", "piramide": "tots", "konigsberg": "tots", "hanoi": "tots", "puzzle-15": "tots", "lobo-cabra-col": "tots", "jarras": "tots", "cerillas": "tots", "cuadrados-magicos": "tots", "cubo": "tots", "codigo-secreto": "tots", "nim": "tots", "cuatro-colores": "tots", "mobius": "tots", "teselaciones": "tots", "vida": "tots", "kaprekar": "tots", "trucos-cifras": "tots", "collatz": "tots", "rattleback": "tots", "tippe-top": "tots", "ecuaciones": "eso", "ocho-reinas": "eso", "salto-caballo": "eso", "doce-monedas": "eso", "tres-casas": "eso", "cuadrado-perdido": "eso", "viajante": "eso", "mentirosos": "eso", "einstein": "eso", "dilema-prisionero": "eso", "monty-hall": "eso", "dados-efron": "eso", "reuleaux": "eso", "solidos-platonicos": "eso", "hipercubo": "eso", "penrose": "eso", "superficies-minimas": "eso", "fractales": "eso", "caos": "eso", "pitagoras": "eso", "infinitos-primos": "eso", "formula-euler": "eso", "teorema-pick": "eso", "napoleon-morley": "eso", "recta-euler": "eso", "galeria-arte": "eso", "sumas-sin-palabras": "eso", "pi": "eso", "numero-aureo": "eso", "triangulo-pascal": "eso", "numeros-grandes": "eso", "cumpleanos": "eso", "votaciones": "eso", "criptografia": "eso", "digitos-control": "eso", "levitron": "eso", "ola-pendulos": "eso", "billares": "eso", "espejos": "eso", "sombreros": "btl", "secretaria": "btl", "ruedas-cuadradas": "btl", "braquistocrona": "btl", "lissajous": "btl", "catenaria": "btl", "problema-sofa": "btl", "hotel-hilbert": "btl", "benford": "btl", "galton": "btl", "buffon": "btl", "falsos-positivos": "btl", "simpson": "btl", "cromos": "btl", "rsa": "btl", "red-neuronal": "btl", "pendulo-doble": "btl", "efecto-dzhanibekov": "btl", "voladizo": "btl", "orbitas-kepler": "btl"}
NOMS_SECCIONS = {
    "es": {"niv": "Nivel", "niv_tot": "Cualquier nivel", "tots": "Para todos", "eso": "ESO", "btl": "Bachillerato", "calc": "Cálculo mental y ecuaciones", "acert": "Acertijos", "estr": "Juegos de estrategia", "geo": "Geometría y formas",
           "teo": "Grandes teoremas", "num": "Números y azar", "fis": "Física",
           "cerca": "Buscar un juego o una curiosidad", "cerca_ph": "Buscar: primos, péndulo, probabilidad…", "cap": "No hay nada con esas palabras."},
    "ca": {"niv": "Nivell", "niv_tot": "Qualsevol nivell", "tots": "Per a tothom", "eso": "ESO", "btl": "Batxillerat", "calc": "Càlcul mental i equacions", "acert": "Enigmes", "estr": "Jocs d'estratègia", "geo": "Geometria i formes",
           "teo": "Grans teoremes", "num": "Nombres i atzar", "fis": "Física",
           "cerca": "Cercar un joc o una curiositat", "cerca_ph": "Cerca: primers, pèndol, probabilitat…", "cap": "No hi ha res amb aquestes paraules."},
    "en": {"niv": "Level", "niv_tot": "Any level", "tots": "For everyone", "eso": "Secondary", "btl": "Sixth form", "calc": "Mental maths and equations", "acert": "Puzzles", "estr": "Strategy games", "geo": "Geometry and shapes",
           "teo": "Great theorems", "num": "Numbers and chance", "fis": "Physics",
           "cerca": "Search for a game or a curiosity", "cerca_ph": "Search: primes, pendulum, probability…", "cap": "Nothing matches those words."},
}


def _totes(lang):
    """Totes les fitxes per slug: {slug: (nom, sub, desc)}."""
    t, x, y, z, w, v6, v7, v8, v9, v10 = T[lang], X[lang], Y[lang], Z[lang], W[lang], V6[lang], V7[lang], V8[lang], V9[lang], V10[lang]
    e = lambda d, k: (d[k], d[k + "_sub"], d[k + "_desc"])
    f = {"cifras": (t["diana"], t["diana_sub"], t["diana_desc"])}
    for d, parells in (
        (z, (("haz-24", "f24"), ("contrarreloj", "cr"), ("cadena", "cd"), ("estimacion", "es"), ("piramide", "pr"), ("ecuaciones", "eq"))),
        (x, (("konigsberg", "kb"), ("monty-hall", "monty"), ("galton", "galton"))),
        (y, (("hanoi", "hanoi"), ("nim", "nim"), ("cumpleanos", "aniv"), ("buffon", "buffon"), ("caos", "caos"), ("collatz", "collatz"))),
        (w, (("cuatro-colores", "qc"), ("criptografia", "cp"), ("dilema-prisionero", "dp"), ("vida", "vd"), ("simpson", "sm"),
             ("mobius", "mb"), ("fractales", "fr"), ("teselaciones", "ts"), ("rattleback", "rb"), ("tippe-top", "tt"), ("levitron", "lv"))),
        (v6, (("reuleaux", "ru"), ("ruedas-cuadradas", "rq"), ("braquistocrona", "bq"), ("solidos-platonicos", "pl"), ("hipercubo", "hc"),
              ("lissajous", "lj"), ("penrose", "pn"), ("superficies-minimas", "sf"), ("catenaria", "ct"))),
        (v7, (("pitagoras", "pt"), ("infinitos-primos", "pm"), ("formula-euler", "fe"), ("teorema-pick", "pk"), ("napoleon-morley", "nm"),
              ("recta-euler", "re"), ("galeria-arte", "ga"), ("sumas-sin-palabras", "ss"), ("hotel-hilbert", "hh"))),
        (v8, (("puzzle-15", "qz"), ("lobo-cabra-col", "rc"), ("jarras", "gr"), ("ocho-reinas", "rn"), ("salto-caballo", "cv"),
              ("doce-monedas", "mn"), ("tres-casas", "cs"), ("cerillas", "cr"), ("cuadrados-magicos", "mg"), ("cuadrado-perdido", "pd"))),
        (v9, FITXES9), (v10, FITXES10), (V11[lang], FITXES11), (V12[lang], FITXES12)):
        for sl, k in parells:
            f[sl] = e(d, k)
    return f


def fitxes(lang):
    """[(títol de la secció, [(slug, nom, sub, desc)])], en les set seccions."""
    f, n = _totes(lang), NOMS_SECCIONS[lang]
    usats = [sl for _, sls in SECCIONS for sl in sls]
    assert sorted(usats) == sorted(f) and len(usats) == len(set(usats)), "cada pàgina ha d'anar a una sola secció"
    assert sorted(NIVELLS) == sorted(f), "cada pàgina ha de tenir el seu nivell a NIVELLS"
    return [(n[k], [(sl, *f[sl]) for sl in sls]) for k, sls in SECCIONS]


FITXA_AULA = {"es": "Práctica de aula", "ca": "Pràctica d'aula", "en": "Classroom worksheet"}


def fitxa_aula(lang, slug):
    """La marca de les pàgines que porten pràctica d'aula en PDF (Àlex, 20/12/2026: que es vegi a la targeta)."""
    if slug not in jocs_guia.CLASSE:
        return ""
    return (f'<span class="jc-fitxa"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/>'
            f'<path d="M14 3v5h5M9 13h6M9 17h4"/></svg>{FITXA_AULA[lang]}</span>')


def targetes(lang, nivell="h2"):
    p = PREFIX[lang]
    out = []
    for (clau, _), (titol, items) in zip(SECCIONS, fitxes(lang)):
        cards = "".join(
            f'<a class="jc-card" href="{p}/docencia/juegos/{s}/" data-niv="{NIVELLS[s]}">'
            f'<svg class="jc-ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONES_JOCS[s]}</svg>'
            f'<span class="jc-nom">{nom}</span><span class="jc-sub">{sub}</span><span class="jc-desc">{desc}</span><span class="jc-niv">{NOMS_SECCIONS[lang][NIVELLS[s]]}{fitxa_aula(lang, s)}</span></a>'
            for s, nom, sub, desc in items)
        out.append(f'<section class="jc-seccio" id="sec-{clau}"><{nivell}>{titol} <span class="jc-n">{len(items)}</span></{nivell}><div class="jc-cards">{cards}</div></section>')
    return "\n".join(out)


def xrom(lang):
    """La barra i el peu de la /docencia/ de l'idioma, tal com són."""
    s = (REPO / PREFIX[lang].lstrip("/") / "docencia/index.html").read_text(encoding="utf-8")
    nav = re.search(r"<nav>.*?</nav>", s, re.S).group(0)
    # Els jocs són de Divulgació (l'Àlex, 16/12/2026): la barra marca
    # Divulgació i no Docència, encara que les adreces siguin /docencia/juegos/.
    nav = nav.replace(' class="nav-active">', '>', 1)
    nav, n = re.subn(r'(<a href="[^"]*/notas/")>', r'\1 class="nav-active">', nav, count=1)
    assert n == 1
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
    cos = jocs_guia.aplica(lang, path, cos)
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
    t = T[lang]; p = PREFIX[lang]; x = X[lang]; y = Y[lang]; z = Z[lang]
    ns = NOMS_SECCIONS[lang]
    index = "".join(f'<a href="#sec-{k}">{ns[k]}</a>' for k, _ in SECCIONS)
    nivs = "".join(f'<button type="button" data-niv="{k}"{' class="on" aria-pressed="true"' if k == "" else ""}>{ns[k] if k else ns["niv_tot"]}</button>' for k in ("", "tots", "eso", "btl"))
    cos = f"""
    <div class="page-header">
      <span class="section-label">{t["doc"]}</span>
      <h1 style="margin:0.3rem 0 0.8rem">{t["raco"]}</h1>
      <p style="font-size:1rem;color:var(--text-soft)">{t["hub_p"]}</p>
    </div>

    <div class="jc-filtre">
      <label class="sr-only" for="jc-cerca">{ns["cerca"]}</label>
      <input type="search" id="jc-cerca" placeholder="{ns["cerca_ph"]}" autocomplete="off">
      <div class="dn-nivell jc-nivs" role="group" aria-label="{ns["niv"]}">{nivs}</div>
      <div class="jc-index" role="navigation" aria-label="{t["raco"]}">{index}</div>
    </div>
    <p class="kb-msg" id="jc-cap" hidden>{ns["cap"]}</p>

    {targetes(lang)}
"""
    return pagina(lang, "/docencia/juegos/", t["raco"], t["hub_desc"],
                  [(t["inici"], f"{p}/"), (t["doc"], f"{p}/notas/")], cos,
                  extra_head=f'<script defer src="/assets/js/jocs-hub.js?v={V}"></script>\n')


def diana(lang):
    t = T[lang]; p = PREFIX[lang]
    cats = "".join(
        f'<button type="button" class="dn-cat" data-cat="{i}"><span>{nom}</span><small>{rang}</small></button>'
        for i, (nom, rang) in enumerate(t["cats"]))
    signes = "".join(f'<button type="button" class="dn-sg" data-sg="{o}" aria-label="{o}">{o}</button>' for o in ("+", "−", "×", "÷"))
    regles = "\n".join(f"        <li>{r}</li>" for r in t["regles_l"])
    cos = f"""
    <div class="page-header dn-cap">
      <span class="section-label">{t["raco"]}</span>
      <h1 style="margin:0.3rem 0 0.5rem">{t["diana"]}</h1>
      <p class="dn-intro">{t["diana_p"]}</p>
    </div>

    <div id="diana" class="dn" data-fase="inici">
      <div class="dn-eines">
        <div class="dn-nivell" role="group" aria-label="{t["nivell"]}"><button type="button" data-nivell="normal">{t["normal"]}</button><button type="button" data-nivell="dificil">{t["dificil"]}</button></div>
        <label class="dn-camp"><span class="dn-lab">{t["durada"]}</span> <select id="dn-durada" aria-label="{t["durada"]}"></select></label>
        <label class="dn-camp dn-camp-so"><input type="checkbox" id="dn-so"> {t["so"]}</label>
        <span class="dn-espai"></span>
        <button type="button" class="btn btn-secondary dn-nomes-gran" id="dn-pantalla">{t["pantalla"]}</button>
        <button type="button" class="btn btn-secondary" id="dn-nova">{t["nova"]}</button>
      </div>

      <div class="dn-escena">
        <div class="dn-obj-bloc">
          <span class="dn-et">{t["obj"]}</span>
          <span class="dn-obj" id="dn-obj" aria-live="polite">?</span>
          <button type="button" class="btn dn-primari" id="dn-treu">{t["treu"]}</button>
        </div>
        <div class="dn-temps">
          <span class="dn-et">{t["tiempo"]}</span>
          <span class="dn-seg" id="dn-seg">45</span>
          <span class="dn-barra"><span class="dn-barra-in" id="dn-barra-in"></span></span>
        </div>
      </div>

      <div class="dn-tria">
        <p class="dn-tria-txt" id="dn-tria-txt" role="status"></p>
        <div class="dn-cats">{cats}</div>
      </div>

      <div class="dn-fitxes" id="dn-fitxes"></div>

      <div class="dn-joc">
        <div class="dn-sgs" role="group">{signes}</div>
        <ol class="dn-files" id="dn-files"></ol>
        <p class="dn-avis" id="dn-avis" role="status"></p>
        <p class="dn-millor-l"><span class="dn-et">{t["millor"]}</span> <span class="dn-millor" id="dn-millor">—</span></p>
        <div class="dn-accions">
          <button type="button" class="btn btn-secondary" id="dn-desfes">{t["desfes"]}</button>
          <button type="button" class="btn btn-secondary" id="dn-pista">{t["pista"]}</button>
          <button type="button" class="btn btn-secondary" id="dn-pausa">{t["pausa"]}</button>
          <button type="button" class="btn dn-primari" id="dn-acaba">{t["acaba"]}</button>
        </div>
        <p class="dn-pista-txt" id="dn-pista-txt" role="status"></p>
      </div>

      <div class="dn-sol" id="dn-sol" hidden></div>
    </div>

    <details class="dn-regles">
      <summary>{t["regles"]}</summary>
      <ul>
{regles}
      </ul>
      <h3>{t["como"]}</h3>
      <p>{t["como_p"]}</p>
    </details>
"""
    titol = t["diana"]
    return pagina(lang, "/docencia/juegos/cifras/", titol, t["diana_desc"],
                  [(t["inici"], f"{p}/"), (t["doc"], f"{p}/notas/"), (t["raco"], f"{p}/docencia/juegos/")], cos,
                  extra_head=f'<script defer src="/assets/js/diana.js?v={V}"></script>\n')

# ─── La portada de Divulgació (/notas/), en format arxiu (l'Àlex, 16/12/2026):
# a l'esquerra «Notes» i, sota «Jocs i curiositats», les set seccions; a la
# dreta, el full triat. El full de les notes és HTML fix de notas/index.html
# (el filtre, de build_notas_filter.py); aquest script escriu l'índex (entre
# DV:NAV) i els fulls de les seccions (entre JOCS), amb les seves targetes.
# El comportament, a assets/js/divulgacio.js.
DIVULGA = {
    "es": {"t": "Juegos y curiosidades", "notes": "Notas", "nav": "Secciones de Divulgación", "back": "‹ Todo",
           "tots": lambda n: f"Ver los {n} juegos en una sola página, con buscador"},
    "ca": {"t": "Jocs i curiositats", "notes": "Notes", "nav": "Seccions de Divulgació", "back": "‹ Tot",
           "tots": lambda n: f"Veure els {n} jocs en una sola pàgina, amb cercador"},
    "en": {"t": "Games and curiosities", "notes": "Notes", "nav": "Outreach sections", "back": "‹ All",
           "tots": lambda n: f"See all {n} games on one page, with search"},
}
# Una frase per secció, per al full.
DESC_SECCIONS = {
    "es": {"calc": "Juegos para entrenar el cálculo mental y para entender qué es resolver una ecuación.",
           "acert": "Acertijos clásicos y modernos: se pueden resolver a mano y aquí se pueden comprobar.",
           "estr": "Juegos contra el ordenador o entre dos en los que hay una estrategia ganadora o una que es la mejor.",
           "geo": "Formas con propiedades sorprendentes, curvas óptimas, dimensiones de más y patrones que no se repiten.",
           "teo": "Algunos de los teoremas más bonitos, con demostraciones que se ven y se tocan.",
           "num": "Números con historia, probabilidad que engaña a la intuición y matemáticas detrás de la vida diaria.",
           "fis": "Juguetes y fenómenos físicos simulados con sus ecuaciones de verdad."},
    "ca": {"calc": "Jocs per entrenar el càlcul mental i per entendre què és resoldre una equació.",
           "acert": "Enigmes clàssics i moderns: es poden resoldre a mà i aquí es poden comprovar.",
           "estr": "Jocs contra l'ordinador o entre dos en què hi ha una estratègia guanyadora o una que és la millor.",
           "geo": "Formes amb propietats sorprenents, corbes òptimes, dimensions de més i patrons que no es repeteixen.",
           "teo": "Alguns dels teoremes més bonics, amb demostracions que es veuen i es toquen.",
           "num": "Nombres amb història, probabilitat que enganya la intuïció i matemàtiques darrere la vida de cada dia.",
           "fis": "Joguines i fenòmens físics simulats amb les seves equacions de veritat."},
    "en": {"calc": "Games to train mental arithmetic and to understand what solving an equation means.",
           "acert": "Classic and modern puzzles: you can solve them by hand and check them here.",
           "estr": "Games against the computer or for two players, with a winning strategy or a best one.",
           "geo": "Shapes with surprising properties, optimal curves, extra dimensions and patterns that never repeat.",
           "teo": "Some of the most beautiful theorems, with proofs you can see and touch.",
           "num": "Numbers with a story, probability that fools intuition and the maths behind everyday life.",
           "fis": "Physical toys and phenomena, simulated with their real equations."},
}
# La icona de cada secció: la d'un dels seus jocs.
ICONA_SECCIO = {"calc": "cifras", "acert": "puzzle-15", "estr": "nim", "geo": "reuleaux", "teo": "pitagoras", "num": "pi", "fis": "pendulo-doble"}
ICONA_NOTES = '<path d="M4 20h4L19 9a2.8 2.8 0 0 0-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>'


def _ic(cos):
    return ('<svg class="arx-ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{cos}</svg>')


def divulgacio_nav(lang, n_notes):
    """L'índex de l'arxiu de Divulgació. Sense JS, cada entrada porta a un lloc de veritat."""
    p, d, ns = PREFIX[lang], DIVULGA[lang], NOMS_SECCIONS[lang]
    out = [f'      <div class="arx-l sense-num" id="arx-l" role="navigation" aria-label="{d["nav"]}">',
           f'        <a class="arx-i" href="#notas" data-id="notas"><span class="arx-it">{_ic(ICONA_NOTES)}<span class="arx-tt">{d["notes"]}</span><span class="arx-n">{n_notes}</span></span></a>',
           f'        <p class="arx-g">{d["t"]}</p>']
    for k, sls in SECCIONS:
        out.append(f'        <a class="arx-i" href="{p}/docencia/juegos/#sec-{k}" data-id="{k}"><span class="arx-it">{_ic(ICONES_JOCS[ICONA_SECCIO[k]])}'
                   f'<span class="arx-tt">{ns[k]}</span><span class="arx-n">{len(sls)}</span></span></a>')
    out.append('      </div>')
    return "\n".join(out) + "\n"


def divulgacio_fulls(lang):
    """Els fulls de les set seccions: el títol, una frase i les targetes."""
    p, d, ns = PREFIX[lang], DIVULGA[lang], NOMS_SECCIONS[lang]
    n = sum(len(sls) for _, sls in SECCIONS)
    out = []
    for (k, _), (titol, items) in zip(SECCIONS, fitxes(lang)):
        cards = "".join(
            f'<a class="jc-card" href="{p}/docencia/juegos/{s}/" data-niv="{NIVELLS[s]}">'
            f'<svg class="jc-ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONES_JOCS[s]}</svg>'
            f'<span class="jc-nom">{nom}</span><span class="jc-sub">{sub}</span><span class="jc-desc">{desc}</span><span class="jc-niv">{ns[NIVELLS[s]]}{fitxa_aula(lang, s)}</span></a>'
            for s, nom, sub, desc in items)
        out.append(
            f'        <div class="arx-pag dv-pan" id="dv-{k}" data-id="{k}" hidden>\n'
            f'          <button class="arx-torna" type="button">{d["back"]}</button>\n'
            f'          <span class="section-label">{d["t"]}</span>\n'
            f'          <div class="arx-cap"><h2>{titol}</h2><span class="arx-capn">{len(items)}</span></div>\n'
            f'          <p class="arx-desc">{DESC_SECCIONS[lang][k]}</p>\n'
            f'          <div class="jc-full"><div class="jc-cards">{cards}</div></div>\n'
            f'          <p class="dv-tots"><a href="{p}/docencia/juegos/#sec-{k}">{d["tots"](n)}</a></p>\n'
            f'        </div>')
    return "\n".join(out) + "\n"


def posa_a_divulgacio(lang):
    f = REPO / PREFIX[lang].lstrip("/") / "notas/index.html"
    s = f.read_text(encoding="utf-8")
    n_notes = s.count('<div class="flt-item"')
    for marca, cos in (("DV:NAV", divulgacio_nav(lang, n_notes)), ("JOCS", divulgacio_fulls(lang))):
        a, b = f"<!-- {marca}:START -->\n", f"<!-- {marca}:END -->"
        assert s.count(a) == 1 and s.count(b) == 1, marca
        i, j = s.index(a) + len(a), s.index(b)
        s = s[:i] + cos + "    " + s[j:]
    s = re.sub(r'/assets/css/jocs\.css\?v=\d+', f'/assets/css/jocs.css?v={V}', s)
    s = re.sub(r'/assets/js/divulgacio\.js\?v=\d+', f'/assets/js/divulgacio.js?v={V}', s)
    f.write_text(s, encoding="utf-8")


def main():
    for lang in ("es", "ca", "en"):
        base = REPO / PREFIX[lang].lstrip("/") / "docencia/juegos"
        (base / "cifras").mkdir(parents=True, exist_ok=True)
        (base / "index.html").write_text(hub(lang), encoding="utf-8")
        (base / "cifras/index.html").write_text(diana(lang), encoding="utf-8")
        for slug, fn in (("monty-hall", monty), ("galton", galton), ("konigsberg", konigsberg), ("hanoi", hanoi), ("collatz", collatz), ("cumpleanos", aniversari), ("buffon", buffon), ("caos", caos), ("nim", nim), ("haz-24", fes24), ("contrarreloj", contrarrellotge), ("cadena", cadena), ("estimacion", estimacio), ("piramide", piramide), ("ecuaciones", equacions)) + NOUS + NOUS6 + NOUS7 + NOUS8 + NOUS9 + NOUS10 + NOUS11 + NOUS12:
            (base / slug).mkdir(parents=True, exist_ok=True)
            (base / slug / "index.html").write_text(fn(lang), encoding="utf-8")
        posa_a_divulgacio(lang)
        print(f"  ✓ {base.relative_to(REPO)}/ (hub i cifras)")


if __name__ == "__main__":
    main()
