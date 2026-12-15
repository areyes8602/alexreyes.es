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
V = "202612161300"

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
        "inici": "Inici", "doc": "Docència", "raco": "Jocs i curiositats", "skip": "Salta al contingut",
        "hub_desc": "Jocs de matemàtiques per jugar a classe, amb el projector, o a casa, i curiositats per pensar una estona.",
        "hub_p": "Jocs de matemàtiques per jugar a classe, amb el projector, o a casa. I, a poc a poc, curiositats per pensar una estona.",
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
        "inici": "Home", "doc": "Teaching", "raco": "Games and curiosities", "skip": "Skip to content",
        "hub_desc": "Maths games to play in class, on the projector, or at home, and curiosities to think about for a while.",
        "hub_p": "Maths games to play in class, on the projector, or at home. And, little by little, curiosities to think about for a while.",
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
    return [(t["inici"], f"{p}/"), (t["doc"], f"{p}/docencia/"), (t["raco"], f"{p}/docencia/juegos/")]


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
    t = T[lang]; p = PREFIX[lang]; x = X[lang]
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
        <li><a href="{p}/docencia/juegos/konigsberg/"><span class="jc-nom">{x["kb"]}</span><span class="jc-sub">{x["kb_sub"]}</span></a><p>{x["kb_desc"]}</p></li>
      </ul>
    </section>

    <section class="jc-seccio">
      <h2>{t["curios"]}</h2>
      <ul class="jc-llista">
        <li><a href="{p}/docencia/juegos/monty-hall/"><span class="jc-nom">{x["monty"]}</span><span class="jc-sub">{x["monty_sub"]}</span></a><p>{x["monty_desc"]}</p></li>
        <li><a href="{p}/docencia/juegos/galton/"><span class="jc-nom">{x["galton"]}</span><span class="jc-sub">{x["galton_sub"]}</span></a><p>{x["galton_desc"]}</p></li>
      </ul>
    </section>
"""
    return pagina(lang, "/docencia/juegos/", t["raco"], t["hub_desc"],
                  [(t["inici"], f"{p}/"), (t["doc"], f"{p}/docencia/")], cos)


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
                  [(t["inici"], f"{p}/"), (t["doc"], f"{p}/docencia/"), (t["raco"], f"{p}/docencia/juegos/")], cos,
                  extra_head=f'<script defer src="/assets/js/diana.js?v={V}"></script>\n')

def main():
    for lang in ("es", "ca", "en"):
        base = REPO / PREFIX[lang].lstrip("/") / "docencia/juegos"
        (base / "cifras").mkdir(parents=True, exist_ok=True)
        (base / "index.html").write_text(hub(lang), encoding="utf-8")
        (base / "cifras/index.html").write_text(diana(lang), encoding="utf-8")
        for slug, fn in (("monty-hall", monty), ("galton", galton), ("konigsberg", konigsberg)):
            (base / slug).mkdir(parents=True, exist_ok=True)
            (base / slug / "index.html").write_text(fn(lang), encoding="utf-8")
        print(f"  ✓ {base.relative_to(REPO)}/ (hub i cifras)")


if __name__ == "__main__":
    main()
