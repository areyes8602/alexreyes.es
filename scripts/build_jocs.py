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
V = "202612170915"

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
}


def fitxes(lang):
    """[(títol de la secció, [(slug, nom, sub, desc)])]."""
    t, x, y, z = T[lang], X[lang], Y[lang], Z[lang]
    e = lambda d, k: (d[k], d[k + "_sub"], d[k + "_desc"])
    return [
        (z["sec"], [("cifras", t["diana"], t["diana_sub"], t["diana_desc"])] + [(s, *e(z, k)) for s, k in (
            ("haz-24", "f24"), ("contrarreloj", "cr"), ("cadena", "cd"), ("estimacion", "es"), ("piramide", "pr"), ("ecuaciones", "eq"))]),
        (t["jocs"], [("konigsberg", *e(x, "kb")), ("hanoi", *e(y, "hanoi")), ("nim", *e(y, "nim"))]),
        (t["curios"], [("monty-hall", *e(x, "monty")), ("galton", *e(x, "galton")), ("cumpleanos", *e(y, "aniv")),
                       ("buffon", *e(y, "buffon")), ("caos", *e(y, "caos")), ("collatz", *e(y, "collatz"))]),
    ]


def targetes(lang, nivell="h2"):
    p = PREFIX[lang]
    out = []
    for titol, items in fitxes(lang):
        cards = "".join(
            f'<a class="jc-card" href="{p}/docencia/juegos/{s}/">'
            f'<svg class="jc-ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONES_JOCS[s]}</svg>'
            f'<span class="jc-nom">{nom}</span><span class="jc-sub">{sub}</span><span class="jc-desc">{desc}</span></a>'
            for s, nom, sub, desc in items)
        out.append(f'<section class="jc-seccio"><{nivell}>{titol}</{nivell}><div class="jc-cards">{cards}</div></section>')
    return "\n".join(out)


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
    t = T[lang]; p = PREFIX[lang]; x = X[lang]; y = Y[lang]; z = Z[lang]
    cos = f"""
    <div class="page-header">
      <span class="section-label">{t["doc"]}</span>
      <h1 style="margin:0.3rem 0 0.8rem">{t["raco"]}</h1>
      <p style="font-size:1rem;color:var(--text-soft)">{t["hub_p"]}</p>
    </div>

    {targetes(lang)}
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
        for slug, fn in (("monty-hall", monty), ("galton", galton), ("konigsberg", konigsberg), ("hanoi", hanoi), ("collatz", collatz), ("cumpleanos", aniversari), ("buffon", buffon), ("caos", caos), ("nim", nim), ("haz-24", fes24), ("contrarreloj", contrarrellotge), ("cadena", cadena), ("estimacion", estimacio), ("piramide", piramide), ("ecuaciones", equacions)):
            (base / slug).mkdir(parents=True, exist_ok=True)
            (base / slug / "index.html").write_text(fn(lang), encoding="utf-8")
        print(f"  ✓ {base.relative_to(REPO)}/ (hub i cifras)")


if __name__ == "__main__":
    main()
