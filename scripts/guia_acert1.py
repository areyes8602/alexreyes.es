"""Guia comuna (jocs_guia.py) de la secció «Endevinalles», primera part: Königsberg,
Hanoi, el 15, el llop, les gerres, les vuit reines, el salt del cavall i les dotze monedes."""

GUIA = {
    "konigsberg": {
        "es": {
            "que": "Siete puentes, cuatro trozos de tierra y una pregunta de 1736: ¿se puede pasear cruzando cada puente una sola vez? La página tiene más dibujos para hacer «sin levantar el lápiz» y un modo para construir tus propios grafos.",
            "descobriras": "Que la respuesta no depende del dibujo sino de contar: cuántas líneas salen de cada punto. Así nació la teoría de grafos.",
            "mates": "Grafos: vértices, aristas y grado; números pares e impares; razonar por qué algo es imposible.",
            "nivell": "Desde 1.º de ESO · 10 minutos",
            "reptes": [
                ("Elige «La casa (sin levantar el lápiz)». Cuenta el grado de cada vértice antes de empezar. ¿Desde qué puntos se puede salir?",
                 "Las dos esquinas de abajo tienen grado 3 y el resto, grado par (4, 4 y 2). Hay que salir de una esquina de abajo y se acaba en la otra. Si sales de arriba, siempre te queda una línea suelta."),
                ("Elige «El cuadrado con diagonales». ¿Se puede? ¿Cuántas veces, como mínimo, tienes que levantar el lápiz?",
                 "No se puede: las cuatro esquinas tienen grado 3. Cada trazo continuo «arregla» como mucho dos vértices impares (el de salida y el de llegada), así que hacen falta 4 / 2 = 2 trazos: hay que levantar el lápiz una vez."),
                ("Vuelve a Königsberg y, con «Construir», añade un solo puente para que el paseo sea posible. ¿Hay más de una manera?",
                 "Sí: el puente nuevo tiene que unir dos de las cuatro tierras de grado impar. Esas dos pasan a ser pares y quedan exactamente dos impares, que son la salida y la llegada. Hay seis parejas posibles."),
            ],
            "vida": ["Un camión de la basura, una barredora o un repartidor que tiene que pasar por todas las calles de un barrio resuelve este problema: si hay cruces de grado impar, alguna calle se repite sí o sí, y el arte está en repetir las mínimas.",
                     "Los grafos están detrás de los mapas del móvil, de las redes sociales y de las redes eléctricas. Todo empezó con este paseo."],
        },
        "ca": {
            "que": "Set ponts, quatre trossos de terra i una pregunta de 1736: es pot passejar travessant cada pont una sola vegada? La pàgina té més dibuixos per fer «sense aixecar el llapis» i un mode per construir els teus propis grafs.",
            "descobriras": "Que la resposta no depèn del dibuix sinó de comptar: quantes línies surten de cada punt. Així va néixer la teoria de grafs.",
            "mates": "Grafs: vèrtexs, arestes i grau; nombres parells i senars; raonar per què una cosa és impossible.",
            "nivell": "Des de 1r d'ESO · 10 minuts",
            "reptes": [
                ("Tria «La casa (sense aixecar el llapis)». Compta el grau de cada vèrtex abans de començar. Des de quins punts es pot sortir?",
                 "Les dues cantonades de baix tenen grau 3 i la resta, grau parell (4, 4 i 2). Cal sortir d'una cantonada de baix i s'acaba a l'altra. Si surts de dalt, sempre et queda una línia solta."),
                ("Tria «El quadrat amb diagonals». Es pot? Quantes vegades, com a mínim, has d'aixecar el llapis?",
                 "No es pot: les quatre cantonades tenen grau 3. Cada traç continu «arregla» com a molt dos vèrtexs senars (el de sortida i el d'arribada), així que calen 4 / 2 = 2 traços: cal aixecar el llapis una vegada."),
                ("Torna a Königsberg i, amb «Construir», afegeix un sol pont perquè el passeig sigui possible. Hi ha més d'una manera?",
                 "Sí: el pont nou ha d'unir dues de les quatre terres de grau senar. Aquestes dues passen a ser parells i en queden exactament dues de senars, que són la sortida i l'arribada. Hi ha sis parelles possibles."),
            ],
            "vida": ["Un camió de les escombraries, una escombradora o un repartidor que ha de passar per tots els carrers d'un barri resol aquest problema: si hi ha cruïlles de grau senar, algun carrer es repeteix sí o sí, i l'art és repetir-ne els mínims.",
                     "Els grafs són darrere dels mapes del mòbil, de les xarxes socials i de les xarxes elèctriques. Tot va començar amb aquest passeig."],
        },
        "en": {
            "que": "Seven bridges, four pieces of land and a question from 1736: can you take a walk that crosses each bridge exactly once? The page has more drawings to do «without lifting the pencil» and a mode to build your own graphs.",
            "descobriras": "That the answer doesn't depend on the drawing but on counting: how many lines leave each point. That's how graph theory was born.",
            "mates": "Graphs: vertices, edges and degree; even and odd numbers; reasoning about why something is impossible.",
            "nivell": "From 1st ESO · 10 minutes",
            "reptes": [
                ("Choose «The house (without lifting the pencil)». Count the degree of each vertex before you start. Which points can you start from?",
                 "The two bottom corners have degree 3 and the rest have even degree (4, 4 and 2). You must start at one bottom corner and you finish at the other. If you start at the top, there's always one line left over."),
                ("Choose «The square with diagonals». Is it possible? At least how many times do you have to lift the pencil?",
                 "It isn't: all four corners have degree 3. Each continuous stroke «fixes» at most two odd vertices (where it starts and where it ends), so you need 4 / 2 = 2 strokes: you lift the pencil once."),
                ("Go back to Königsberg and use «Build» to add just one bridge so that the walk becomes possible. Is there more than one way?",
                 "Yes: the new bridge has to join two of the four pieces of land with odd degree. Those two become even and exactly two odd ones remain, which are the start and the finish. There are six possible pairs."),
            ],
            "vida": ["A rubbish truck, a street sweeper or a delivery driver who has to go along every street in a neighbourhood is solving this problem: if there are junctions of odd degree, some street must be repeated, and the skill is in repeating as few as possible.",
                     "Graphs are behind phone maps, social networks and power grids. It all began with this walk."],
        },
    },
    "hanoi": {
        "es": {
            "que": "Una torre de discos que hay que pasar de una varilla a otra moviendo un disco cada vez y sin poner nunca uno grande sobre uno pequeño.",
            "descobriras": "Qué es una receta recursiva: para resolver el problema grande, se resuelve el mismo problema con un disco menos. Y por qué el número de movimientos se dispara.",
            "mates": "Recursividad, potencias de 2, sucesiones definidas por recurrencia (M(n) = 2·M(n − 1) + 1).",
            "nivell": "Desde 1.º de ESO; la fórmula, desde 3.º · 10 minutos",
            "reptes": [
                ("Resuelve la torre de 3 discos en 7 movimientos y la de 4 en 15. ¿Qué haces justo antes de mover el disco grande?",
                 "Tienes que haber dejado todos los demás discos en la varilla del medio, ordenados. Mover el grande es el movimiento central: 3 + 1 + 3 = 7 y 7 + 1 + 7 = 15."),
                ("Con 4 discos, ¿cuántas veces se mueve el disco más pequeño? ¿Y el más grande?",
                 "El pequeño se mueve 8 veces y el grande, 1. Cada disco se mueve el doble de veces que el de debajo: 1, 2, 4 y 8, que suman 15 = 2⁴ − 1."),
                ("Prueba con 5 discos y con 6. ¿Adónde tiene que ir el disco pequeño en el primer movimiento?",
                 "Con un número impar de discos, el pequeño va directamente a la varilla de destino; con un número par, a la del medio. Si empiezas al revés, también se puede, pero con más movimientos de los necesarios."),
            ],
            "vida": ["La recursividad es una de las ideas centrales de la programación: muchos programas resuelven un problema llamándose a sí mismos con un caso más pequeño.",
                     "Las copias de seguridad por rotación (el método «torre de Hanói») usan el mismo patrón: la cinta del disco pequeño se usa a menudo y la del grande, muy de vez en cuando."],
        },
        "ca": {
            "que": "Una torre de discos que cal passar d'una vareta a una altra movent un disc cada vegada i sense posar mai un de gran sobre un de petit.",
            "descobriras": "Què és una recepta recursiva: per resoldre el problema gran, es resol el mateix problema amb un disc menys. I per què el nombre de moviments es dispara.",
            "mates": "Recursivitat, potències de 2, successions definides per recurrència (M(n) = 2·M(n − 1) + 1).",
            "nivell": "Des de 1r d'ESO; la fórmula, des de 3r · 10 minuts",
            "reptes": [
                ("Resol la torre de 3 discos en 7 moviments i la de 4 en 15. Què fas just abans de moure el disc gran?",
                 "Has d'haver deixat tots els altres discos a la vareta del mig, ordenats. Moure el gran és el moviment central: 3 + 1 + 3 = 7 i 7 + 1 + 7 = 15."),
                ("Amb 4 discos, quantes vegades es mou el disc més petit? I el més gran?",
                 "El petit es mou 8 vegades i el gran, 1. Cada disc es mou el doble de vegades que el de sota: 1, 2, 4 i 8, que sumen 15 = 2⁴ − 1."),
                ("Prova amb 5 discos i amb 6. On ha d'anar el disc petit en el primer moviment?",
                 "Amb un nombre senar de discos, el petit va directament a la vareta de destinació; amb un nombre parell, a la del mig. Si comences al revés, també es pot, però amb més moviments dels necessaris."),
            ],
            "vida": ["La recursivitat és una de les idees centrals de la programació: molts programes resolen un problema cridant-se a si mateixos amb un cas més petit.",
                     "Les còpies de seguretat per rotació (el mètode «torre de Hanoi») fan servir el mateix patró: la cinta del disc petit es fa servir sovint i la del gran, molt de tant en tant."],
        },
        "en": {
            "que": "A tower of discs that has to be moved from one peg to another, one disc at a time, never putting a larger disc on a smaller one.",
            "descobriras": "What a recursive recipe is: to solve the big problem, you solve the same problem with one disc fewer. And why the number of moves explodes.",
            "mates": "Recursion, powers of 2, sequences defined by a recurrence (M(n) = 2·M(n − 1) + 1).",
            "nivell": "From 1st ESO; the formula, from 3rd ESO · 10 minutes",
            "reptes": [
                ("Solve the 3-disc tower in 7 moves and the 4-disc tower in 15. What do you do just before moving the largest disc?",
                 "You must have put all the other discs on the middle peg, in order. Moving the largest disc is the middle move: 3 + 1 + 3 = 7 and 7 + 1 + 7 = 15."),
                ("With 4 discs, how many times does the smallest disc move? And the largest?",
                 "The smallest moves 8 times and the largest, once. Each disc moves twice as often as the one below it: 1, 2, 4 and 8, which add up to 15 = 2⁴ − 1."),
                ("Try 5 discs and 6 discs. Where must the smallest disc go on the first move?",
                 "With an odd number of discs, the smallest goes straight to the target peg; with an even number, to the middle one. Starting the other way also works, but takes more moves than necessary."),
            ],
            "vida": ["Recursion is one of the central ideas in programming: many programs solve a problem by calling themselves on a smaller case.",
                     "Rotating backups (the «Tower of Hanoi» scheme) follow the same pattern: the tape for the smallest disc is used often and the one for the largest, very rarely."],
        },
    },
    "puzzle-15": {
        "es": {
            "que": "Quince fichas numeradas en un marco de 4 × 4 con un hueco. Se deslizan hasta ordenarlas. También hay una versión de 3 × 3 y la posición imposible con la que Sam Loyd retó a medio mundo.",
            "descobriras": "Que hay posiciones imposibles y que se puede saber antes de mover una sola ficha, contando una paridad.",
            "mates": "Permutaciones, inversiones, paridad (par e impar), invariantes.",
            "nivell": "Desde 3.º de ESO; las ideas, para todos · 15 minutos",
            "reptes": [
                ("Abre «La trampa de Loyd» e intenta resolverla un par de minutos. Después lee por qué no se puede. ¿Qué tiene de especial esa posición?",
                 "Solo tiene el 14 y el 15 cambiados y el hueco en su sitio: es una sola transposición, una permutación impar, con el hueco a distancia 0. La suma de las dos paridades es impar y ningún movimiento la cambia."),
                ("En el 3 × 3, baraja y cuenta las inversiones (parejas de fichas en las que una mayor va antes que una menor, leyendo por filas e ignorando el hueco). ¿Cuándo tiene solución?",
                 "En un tablero de anchura impar, como el 3 × 3, tiene solución exactamente cuando el número de inversiones es par. Mover una ficha en horizontal no cambia el orden de lectura y en vertical la salta por encima de 2 fichas: la paridad de las inversiones no cambia nunca."),
                ("Si das la vuelta a todo el marco del 4 × 4 (el 1 abajo a la derecha y el 15 arriba), ¿se puede ordenar?",
                 "Leer al revés 15 fichas da 15·14/2 = 105 inversiones, un número impar. Con el hueco en la otra esquina, la cuenta de paridades completa (permutación de las 16 casillas más distancia del hueco) sale par: sí tiene solución. Compruébalo en la página: «Barajar» solo da posiciones con solución."),
            ],
            "vida": ["La idea de invariante, algo que ningún movimiento cambia, sirve para demostrar que una cosa es imposible sin probar todos los casos. Se usa en ajedrez, en el cubo de Rubik y en la física (la conservación de la energía es un invariante).",
                     "Los programas que resuelven el 15 en el mínimo de movimientos son el ejemplo clásico de búsqueda con heurística (A*), la misma técnica que usan los navegadores para encontrar rutas."],
        },
        "ca": {
            "que": "Quinze fitxes numerades en un marc de 4 × 4 amb un forat. Es fan lliscar fins a ordenar-les. També hi ha una versió de 3 × 3 i la posició impossible amb què Sam Loyd va desafiar mig món.",
            "descobriras": "Que hi ha posicions impossibles i que es pot saber abans de moure una sola fitxa, comptant una paritat.",
            "mates": "Permutacions, inversions, paritat (parell i senar), invariants.",
            "nivell": "Des de 3r d'ESO; les idees, per a tothom · 15 minuts",
            "reptes": [
                ("Obre «El parany de Loyd» i intenta resoldre'l un parell de minuts. Després llegeix per què no es pot. Què té d'especial aquesta posició?",
                 "Només té el 14 i el 15 canviats i el forat al seu lloc: és una sola transposició, una permutació senar, amb el forat a distància 0. La suma de les dues paritats és senar i cap moviment no la canvia."),
                ("Al 3 × 3, barreja i compta les inversions (parelles de fitxes en què una de més gran va abans que una de més petita, llegint per files i ignorant el forat). Quan té solució?",
                 "En un tauler d'amplada senar, com el 3 × 3, té solució exactament quan el nombre d'inversions és parell. Moure una fitxa en horitzontal no canvia l'ordre de lectura i en vertical la salta per sobre de 2 fitxes: la paritat de les inversions no canvia mai."),
                ("Si gires tot el marc del 4 × 4 (l'1 a baix a la dreta i el 15 a dalt), es pot ordenar?",
                 "Llegir al revés 15 fitxes dona 15·14/2 = 105 inversions, un nombre senar. Amb el forat a l'altra cantonada, el compte de paritats complet (permutació de les 16 caselles més distància del forat) surt parell: sí que té solució. Comprova-ho a la pàgina: «Barrejar» només dona posicions amb solució."),
            ],
            "vida": ["La idea d'invariant, una cosa que cap moviment no canvia, serveix per demostrar que una cosa és impossible sense provar tots els casos. Es fa servir als escacs, al cub de Rubik i a la física (la conservació de l'energia és un invariant).",
                     "Els programes que resolen el 15 amb el mínim de moviments són l'exemple clàssic de cerca amb heurística (A*), la mateixa tècnica que fan servir els navegadors per trobar rutes."],
        },
        "en": {
            "que": "Fifteen numbered tiles in a 4 × 4 frame with one gap. You slide them until they're in order. There's also a 3 × 3 version and the impossible position Sam Loyd used to challenge half the world.",
            "descobriras": "That some positions are impossible and that you can tell before moving a single tile, by counting a parity.",
            "mates": "Permutations, inversions, parity (odd and even), invariants.",
            "nivell": "From 3rd ESO; the ideas, for everyone · 15 minutes",
            "reptes": [
                ("Open «Loyd's trap» and try to solve it for a couple of minutes. Then read why it can't be done. What's special about that position?",
                 "Only 14 and 15 are swapped and the gap is in place: it's a single transposition, an odd permutation, with the gap at distance 0. The sum of the two parities is odd and no move changes it."),
                ("On the 3 × 3, shuffle and count the inversions (pairs of tiles where a larger one comes before a smaller one, reading row by row and ignoring the gap). When is it solvable?",
                 "On a board of odd width, like the 3 × 3, it's solvable exactly when the number of inversions is even. A horizontal move doesn't change the reading order and a vertical one jumps a tile over 2 others: the parity of the inversions never changes."),
                ("If you turn the whole 4 × 4 frame upside down (1 in the bottom right, 15 at the top), can it be solved?",
                 "Reading 15 tiles backwards gives 15·14/2 = 105 inversions, an odd number. With the gap in the opposite corner, the full parity count (permutation of the 16 squares plus distance of the gap) comes out even: it is solvable. Check it on the page: «Shuffle» only gives solvable positions."),
            ],
            "vida": ["The idea of an invariant, something no move changes, lets you prove that something is impossible without trying every case. It's used in chess, on the Rubik's cube and in physics (conservation of energy is an invariant).",
                     "Programs that solve the 15 puzzle in the fewest moves are the classic example of heuristic search (A*), the same technique sat-navs use to find routes."],
        },
    },
    "lobo-cabra-col": {
        "es": {
            "que": "Un barquero tiene que cruzar un río con un lobo, una cabra y una col, pero en la barca solo cabe uno de ellos. Si se quedan solos, el lobo se come a la cabra y la cabra se come la col.",
            "descobriras": "Que un acertijo se puede convertir en un mapa de estados y que resolverlo es buscar un camino en ese mapa.",
            "mates": "Estados y transiciones, grafos, camino más corto, contar casos (2⁴ = 16).",
            "nivell": "Para todos · 5 minutos",
            "reptes": [
                ("Resuélvelo en 7 viajes. ¿Qué tiene que pasar sí o sí en algún momento?",
                 "La cabra tiene que volver a la orilla de salida una vez. Es lo que no se le ocurre a casi nadie: para avanzar hay que deshacer un poco."),
                ("¿Por qué el primer viaje tiene que ser con la cabra?",
                 "Si el barquero se lleva el lobo, la cabra se come la col; si se lleva la col, el lobo se come la cabra; si va solo, pasan las dos cosas. Solo llevándose la cabra quedan dos que se toleran."),
                ("Imagina que en la barca caben el barquero y dos pasajeros. ¿Cuántos viajes hacen falta ahora?",
                 "Tres: primero el lobo y la col (la cabra se queda sola, sin peligro), el barquero vuelve solo y después cruza con la cabra. Cambiar una regla cambia todo el mapa de estados."),
            ],
            "vida": ["Así razona un programa de planificación: describe cada situación como un estado, qué acciones llevan de uno a otro y cuáles están prohibidas, y busca la secuencia más corta. Se usa en logística, en robótica y en videojuegos.",
                     "Los horarios de un instituto o los turnos de un hospital son el mismo tipo de problema: combinaciones que no pueden coincidir."],
        },
        "ca": {
            "que": "Un barquer ha de travessar un riu amb un llop, una cabra i una col, però a la barca només n'hi cap un. Si es queden sols, el llop es menja la cabra i la cabra es menja la col.",
            "descobriras": "Que una endevinalla es pot convertir en un mapa d'estats i que resoldre-la és buscar un camí en aquest mapa.",
            "mates": "Estats i transicions, grafs, camí més curt, comptar casos (2⁴ = 16).",
            "nivell": "Per a tothom · 5 minuts",
            "reptes": [
                ("Resol-la en 7 viatges. Què ha de passar sí o sí en algun moment?",
                 "La cabra ha de tornar a la riba de sortida una vegada. És el que no se li acut a gairebé ningú: per avançar cal desfer una mica."),
                ("Per què el primer viatge ha de ser amb la cabra?",
                 "Si el barquer s'emporta el llop, la cabra es menja la col; si s'emporta la col, el llop es menja la cabra; si va sol, passen totes dues coses. Només emportant-se la cabra en queden dos que es toleren."),
                ("Imagina que a la barca hi caben el barquer i dos passatgers. Quants viatges calen ara?",
                 "Tres: primer el llop i la col (la cabra es queda sola, sense perill), el barquer torna sol i després travessa amb la cabra. Canviar una regla canvia tot el mapa d'estats."),
            ],
            "vida": ["Així raona un programa de planificació: descriu cada situació com un estat, quines accions porten d'un a l'altre i quines estan prohibides, i busca la seqüència més curta. Es fa servir en logística, en robòtica i en videojocs.",
                     "Els horaris d'un institut o els torns d'un hospital són el mateix tipus de problema: combinacions que no poden coincidir."],
        },
        "en": {
            "que": "A ferryman has to cross a river with a wolf, a goat and a cabbage, but the boat only holds one of them. Left alone, the wolf eats the goat and the goat eats the cabbage.",
            "descobriras": "That a puzzle can be turned into a map of states and that solving it means finding a path through that map.",
            "mates": "States and transitions, graphs, shortest path, counting cases (2⁴ = 16).",
            "nivell": "For everyone · 5 minutes",
            "reptes": [
                ("Solve it in 7 crossings. What has to happen at some point, no matter what?",
                 "The goat has to go back to the starting bank once. That's what almost nobody thinks of: to move forward you have to undo a little."),
                ("Why does the first crossing have to be with the goat?",
                 "If the ferryman takes the wolf, the goat eats the cabbage; if he takes the cabbage, the wolf eats the goat; if he goes alone, both happen. Only by taking the goat are the two left behind safe together."),
                ("Imagine the boat holds the ferryman and two passengers. How many crossings are needed now?",
                 "Three: first the wolf and the cabbage (the goat stays alone, safely), the ferryman comes back alone and then crosses with the goat. Changing one rule changes the whole map of states."),
            ],
            "vida": ["This is how a planning program thinks: it describes each situation as a state, which actions lead from one to another and which are forbidden, and searches for the shortest sequence. It's used in logistics, robotics and video games.",
                     "School timetables and hospital rotas are the same kind of problem: combinations that must not coincide."],
        },
    },
    "jarras": {
        "es": {
            "que": "Dos jarras sin marcas, por ejemplo de 3 y 5 litros, un grifo y un desagüe. Llenando, vaciando y pasando agua de una a otra hay que conseguir una cantidad exacta.",
            "descobriras": "Qué cantidades se pueden medir y cuáles no, y que la respuesta la da el máximo común divisor.",
            "mates": "Máximo común divisor, combinaciones ax + by, identidad de Bézout, búsqueda del camino más corto.",
            "nivell": "Desde 1.º de ESO; Bézout, desde 4.º · 10 minutos",
            "reptes": [
                ("Haz el reto 3 · 5 → 4. ¿Cuántos pasos necesitas? ¿Es mejor empezar por la jarra pequeña o por la grande?",
                 "Empezando por la de 5: llenar B, B → A, vaciar A, B → A, llenar B, B → A; quedan 4 en B. Son 6 pasos. Empezando por la de 3 salen 8. «Solución más corta» lo confirma."),
                ("Prueba el reto 6 · 9 → 4. ¿Por qué no sale nunca?",
                 "Todo lo que se puede tener en una jarra es un múltiplo de 3, el m.c.d. de 6 y 9: llenar suma 6 o 9, vaciar los resta y pasar no cambia el total. 4 no es múltiplo de 3."),
                ("Para el reto 7 · 11 → 2, busca enteros x e y con 7x + 11y = 2 antes de tocar las jarras. ¿Qué te dicen x e y?",
                 "Por ejemplo, 7 · 5 − 11 · 3 = 2: llenar la de 7 cinco veces y vaciar la de 11 tres veces, echando siempre de la pequeña a la grande. También vale 11 · 4 − 7 · 6 = 2, al revés."),
            ],
            "vida": ["Es lo que hace quien cocina sin vaso medidor, o un farmacéutico con dos medidas: combinar recipientes conocidos. Y es el mismo cálculo que hay detrás de los engranajes y de los ciclos que se repiten.",
                     "La identidad de Bézout es una pieza de la criptografía RSA: sirve para calcular la clave privada."],
        },
        "ca": {
            "que": "Dues gerres sense marques, per exemple de 3 i 5 litres, una aixeta i un desguàs. Omplint, buidant i passant aigua d'una a l'altra cal aconseguir una quantitat exacta.",
            "descobriras": "Quines quantitats es poden mesurar i quines no, i que la resposta la dona el màxim comú divisor.",
            "mates": "Màxim comú divisor, combinacions ax + by, identitat de Bézout, cerca del camí més curt.",
            "nivell": "Des de 1r d'ESO; Bézout, des de 4t · 10 minuts",
            "reptes": [
                ("Fes el repte 3 · 5 → 4. Quants passos necessites? És millor començar per la gerra petita o per la gran?",
                 "Començant per la de 5: omplir B, B → A, buidar A, B → A, omplir B, B → A; en queden 4 a B. Són 6 passos. Començant per la de 3 en surten 8. «Solució més curta» ho confirma."),
                ("Prova el repte 6 · 9 → 4. Per què no surt mai?",
                 "Tot el que es pot tenir en una gerra és un múltiple de 3, el m.c.d. de 6 i 9: omplir suma 6 o 9, buidar els resta i passar no canvia el total. 4 no és múltiple de 3."),
                ("Per al repte 7 · 11 → 2, busca enters x i y amb 7x + 11y = 2 abans de tocar les gerres. Què et diuen x i y?",
                 "Per exemple, 7 · 5 − 11 · 3 = 2: omplir la de 7 cinc vegades i buidar la d'11 tres vegades, abocant sempre de la petita a la gran. També val 11 · 4 − 7 · 6 = 2, al revés."),
            ],
            "vida": ["És el que fa qui cuina sense got mesurador, o un farmacèutic amb dues mesures: combinar recipients coneguts. I és el mateix càlcul que hi ha darrere dels engranatges i dels cicles que es repeteixen.",
                     "La identitat de Bézout és una peça de la criptografia RSA: serveix per calcular la clau privada."],
        },
        "en": {
            "que": "Two unmarked jugs, say of 3 and 5 litres, a tap and a drain. By filling, emptying and pouring from one to the other you have to get an exact amount.",
            "descobriras": "Which amounts can be measured and which can't, and that the answer comes from the greatest common divisor.",
            "mates": "Greatest common divisor (GCD), combinations ax + by, Bézout's identity, shortest-path search.",
            "nivell": "From 1st ESO; Bézout, from 4th ESO · 10 minutes",
            "reptes": [
                ("Do the challenge 3 · 5 → 4. How many steps do you need? Is it better to start with the small jug or the large one?",
                 "Starting with the 5: fill B, B → A, empty A, B → A, fill B, B → A; 4 are left in B. That's 6 steps. Starting with the 3 takes 8. «Shortest solution» confirms it."),
                ("Try the challenge 6 · 9 → 4. Why does it never work?",
                 "Anything you can have in a jug is a multiple of 3, the GCD of 6 and 9: filling adds 6 or 9, emptying subtracts them and pouring doesn't change the total. 4 is not a multiple of 3."),
                ("For the challenge 7 · 11 → 2, find integers x and y with 7x + 11y = 2 before touching the jugs. What do x and y tell you?",
                 "For example, 7 · 5 − 11 · 3 = 2: fill the 7 five times and empty the 11 three times, always pouring from the small one into the large one. 11 · 4 − 7 · 6 = 2 works too, the other way round."),
            ],
            "vida": ["It's what you do when cooking without a measuring jug, or what a pharmacist does with two measures: combine known containers. And it's the same calculation behind gears and repeating cycles.",
                     "Bézout's identity is a piece of RSA cryptography: it's used to compute the private key."],
        },
    },
    "ocho-reinas": {
        "es": {
            "que": "Hay que poner ocho reinas en un tablero de ajedrez sin que ninguna ataque a otra: ni en la misma fila, ni en la misma columna, ni en la misma diagonal. Puedes jugar tú o ver cómo las busca un algoritmo.",
            "descobriras": "Cómo un ordenador resuelve un problema probando con orden: avanza mientras puede y, cuando se atasca, vuelve atrás (backtracking).",
            "mates": "Combinatoria, simetrías del cuadrado, algoritmos de búsqueda, razonar casos pequeños.",
            "nivell": "Desde 1.º de ESO; el algoritmo, desde 3.º · 15 minutos",
            "reptes": [
                ("En 4 × 4, encuentra una solución a mano. ¿Cuántas hay? ¿Qué relación tienen?",
                 "Hay 2, y una es el reflejo de la otra. En las dos, ninguna reina está en una esquina: una reina en la esquina deja muy pocas casillas libres."),
                ("Pon el algoritmo en 6 × 6 y míralo paso a paso. ¿Cuántas veces vuelve atrás antes de la primera solución?",
                 "Muchas: la mayoría de intentos se atascan en las últimas filas. En 6 × 6 solo hay 4 soluciones, menos que en 5 × 5 (10) o en 7 × 7 (40). El número de soluciones no crece de forma regular."),
                ("¿Por qué no hay solución en un tablero de 3 × 3?",
                 "Una reina en el centro ataca todas las casillas. Una en una esquina deja libres solo dos casillas, que se atacan entre ellas; una en el centro de un lado deja dos que también se atacan. Así que no caben ni dos reinas en filas distintas sin atacarse, y menos tres."),
            ],
            "vida": ["La vuelta atrás es como resuelven los ordenadores los sudokus, los horarios o la colocación de piezas en una fábrica: probar, comprobar y retroceder en cuanto algo no encaja.",
                     "Las n reinas son hoy un banco de pruebas para algoritmos: en 2021 se calculó cuántas soluciones hay, aproximadamente, para tableros enormes."],
        },
        "ca": {
            "que": "Cal posar vuit reines en un tauler d'escacs sense que cap n'ataqui una altra: ni a la mateixa fila, ni a la mateixa columna, ni a la mateixa diagonal. Pots jugar tu o veure com les busca un algorisme.",
            "descobriras": "Com un ordinador resol un problema provant amb ordre: avança mentre pot i, quan s'encalla, torna enrere (backtracking).",
            "mates": "Combinatòria, simetries del quadrat, algorismes de cerca, raonar casos petits.",
            "nivell": "Des de 1r d'ESO; l'algorisme, des de 3r · 15 minuts",
            "reptes": [
                ("En 4 × 4, troba una solució a mà. Quantes n'hi ha? Quina relació tenen?",
                 "N'hi ha 2, i una és el reflex de l'altra. En totes dues, cap reina no és en una cantonada: una reina a la cantonada deixa molt poques caselles lliures."),
                ("Posa l'algorisme en 6 × 6 i mira'l pas a pas. Quantes vegades torna enrere abans de la primera solució?",
                 "Moltes: la majoria d'intents s'encallen a les últimes files. En 6 × 6 només hi ha 4 solucions, menys que en 5 × 5 (10) o en 7 × 7 (40). El nombre de solucions no creix de manera regular."),
                ("Per què no hi ha solució en un tauler de 3 × 3?",
                 "Una reina al centre ataca totes les caselles. Una en una cantonada deixa lliures només dues caselles, que s'ataquen entre elles; una al centre d'un costat en deixa dues que també s'ataquen. Així que no hi caben ni dues reines en files diferents sense atacar-se, i menys tres."),
            ],
            "vida": ["La tornada enrere és com resolen els ordinadors els sudokus, els horaris o la col·locació de peces en una fàbrica: provar, comprovar i recular tan bon punt alguna cosa no encaixa.",
                     "Les n reines són avui un banc de proves per a algorismes: el 2021 es va calcular quantes solucions hi ha, aproximadament, per a taulers enormes."],
        },
        "en": {
            "que": "You have to place eight queens on a chessboard so that none attacks another: not in the same row, the same column or the same diagonal. You can play yourself or watch an algorithm search for them.",
            "descobriras": "How a computer solves a problem by trying things in order: it moves forward while it can and, when it gets stuck, goes back (backtracking).",
            "mates": "Combinatorics, symmetries of the square, search algorithms, reasoning about small cases.",
            "nivell": "From 1st ESO; the algorithm, from 3rd ESO · 15 minutes",
            "reptes": [
                ("On 4 × 4, find a solution by hand. How many are there? How are they related?",
                 "There are 2, and one is the mirror image of the other. In both, no queen is in a corner: a queen in a corner leaves very few free squares."),
                ("Run the algorithm on 6 × 6 step by step. How many times does it go back before the first solution?",
                 "Many: most attempts get stuck in the last rows. On 6 × 6 there are only 4 solutions, fewer than on 5 × 5 (10) or 7 × 7 (40). The number of solutions doesn't grow regularly."),
                ("Why is there no solution on a 3 × 3 board?",
                 "A queen in the centre attacks every square. One in a corner leaves only two free squares, which attack each other; one in the middle of a side leaves two that also attack each other. So not even two queens fit in different rows without attacking, let alone three."),
            ],
            "vida": ["Backtracking is how computers solve sudokus, timetables or the placement of parts in a factory: try, check and step back as soon as something doesn't fit.",
                     "The n queens problem is now a test bench for algorithms: in 2021 the approximate number of solutions for huge boards was worked out."],
        },
    },
    "salto-caballo": {
        "es": {
            "que": "Un caballo de ajedrez tiene que pasar por todas las casillas del tablero sin repetir ninguna. Eliges dónde empieza y vas saltando; si te atascas, hay pistas.",
            "descobriras": "Una regla sencilla y muy eficaz para no quedarse encerrado, y por qué el color de las casillas decide dónde se puede empezar.",
            "mates": "Grafos (caminos hamiltonianos), paridad y colores, estrategias voraces.",
            "nivell": "Desde 1.º de ESO · 15 minutos",
            "reptes": [
                ("En 5 × 5, intenta un recorrido completo desde una esquina sin pistas. Si no sale, activa las pistas de Warnsdorff. ¿Qué casillas te dejaban encerrado?",
                 "Casi siempre las esquinas y las casillas del borde, que tienen muy pocas salidas (una esquina, solo 2). Warnsdorff las visita pronto, antes de que se queden aisladas."),
                ("En 5 × 5, empieza en una casilla al lado de una esquina. ¿Puedes terminar? ¿Por qué?",
                 "No. El tablero tiene 13 casillas de un color (el de las esquinas) y 12 del otro, y el caballo cambia de color en cada salto. Un recorrido de 25 casillas empieza y acaba en el color de 13: las casillas de al lado de una esquina son del otro color."),
                ("En 8 × 8, empieza donde quieras y pulsa «Terminar con Warnsdorff». ¿Funciona siempre?",
                 "Casi siempre. La regla no es infalible: cuando dos casillas empatan, depende de cuál se elija, y hay casos en que se atasca. Aun así, en tableros de hasta unos 50 × 50 suele acabar sin volver atrás ni una vez."),
            ],
            "vida": ["Pasar por todos los puntos una sola vez es el problema de un brazo robot que suelda o taladra una placa, o de un dron que fotografía un campo: la ruta sin repeticiones ahorra tiempo.",
                     "La regla de Warnsdorff es un ejemplo de estrategia voraz: decidir lo mejor ahora sin mirar más allá. A veces basta y otras no."],
        },
        "ca": {
            "que": "Un cavall d'escacs ha de passar per totes les caselles del tauler sense repetir-ne cap. Tries on comença i vas saltant; si t'encalles, hi ha pistes.",
            "descobriras": "Una regla senzilla i molt eficaç per no quedar-se tancat, i per què el color de les caselles decideix on es pot començar.",
            "mates": "Grafs (camins hamiltonians), paritat i colors, estratègies voraces.",
            "nivell": "Des de 1r d'ESO · 15 minuts",
            "reptes": [
                ("En 5 × 5, intenta un recorregut complet des d'una cantonada sense pistes. Si no surt, activa les pistes de Warnsdorff. Quines caselles et deixaven tancat?",
                 "Gairebé sempre les cantonades i les caselles de la vora, que tenen molt poques sortides (una cantonada, només 2). Warnsdorff les visita aviat, abans que quedin aïllades."),
                ("En 5 × 5, comença en una casella al costat d'una cantonada. Pots acabar? Per què?",
                 "No. El tauler té 13 caselles d'un color (el de les cantonades) i 12 de l'altre, i el cavall canvia de color a cada salt. Un recorregut de 25 caselles comença i acaba al color de 13: les caselles del costat d'una cantonada són de l'altre color."),
                ("En 8 × 8, comença on vulguis i prem «Acabar amb Warnsdorff». Funciona sempre?",
                 "Gairebé sempre. La regla no és infal·lible: quan dues caselles empaten, depèn de quina es triï, i hi ha casos en què s'encalla. Tot i així, en taulers de fins a uns 50 × 50 sol acabar sense tornar enrere ni una vegada."),
            ],
            "vida": ["Passar per tots els punts una sola vegada és el problema d'un braç robot que solda o trepa una placa, o d'un dron que fotografia un camp: la ruta sense repeticions estalvia temps.",
                     "La regla de Warnsdorff és un exemple d'estratègia voraç: decidir el millor ara sense mirar més enllà. De vegades n'hi ha prou i d'altres no."],
        },
        "en": {
            "que": "A chess knight has to visit every square of the board without repeating any. You choose where it starts and keep jumping; if you get stuck, there are hints.",
            "descobriras": "A simple and very effective rule for not getting trapped, and why the colour of the squares decides where you can start.",
            "mates": "Graphs (Hamiltonian paths), parity and colours, greedy strategies.",
            "nivell": "From 1st ESO · 15 minutes",
            "reptes": [
                ("On 5 × 5, try a full tour from a corner without hints. If it doesn't work, turn on Warnsdorff's hints. Which squares were trapping you?",
                 "Almost always the corners and the edge squares, which have very few exits (a corner only has 2). Warnsdorff visits them early, before they get cut off."),
                ("On 5 × 5, start on a square next to a corner. Can you finish? Why?",
                 "No. The board has 13 squares of one colour (the corners' colour) and 12 of the other, and the knight changes colour on every jump. A 25-square tour starts and ends on the colour with 13: the squares next to a corner are the other colour."),
                ("On 8 × 8, start wherever you like and press «Finish with Warnsdorff». Does it always work?",
                 "Almost always. The rule isn't foolproof: when two squares tie, it depends on which one is chosen, and there are cases where it gets stuck. Even so, on boards up to about 50 × 50 it usually finishes without stepping back once."),
            ],
            "vida": ["Visiting every point exactly once is the problem of a robot arm welding or drilling a circuit board, or a drone photographing a field: a route without repeats saves time.",
                     "Warnsdorff's rule is an example of a greedy strategy: choose what's best now without looking further ahead. Sometimes it's enough and sometimes it isn't."],
        },
    },
    "doce-monedas": {
        "es": {
            "que": "Doce monedas iguales, una de ellas falsa, que pesa algo más o algo menos. Con una balanza de dos platos y solo tres pesadas hay que encontrarla y decir si pesa más o menos. La balanza de la página hace trampa: no decide cuál es la falsa hasta que tu estrategia la obliga.",
            "descobriras": "A contar posibilidades y a repartirlas: cada pesada tiene tres resultados y una buena pesada los aprovecha todos.",
            "mates": "Contar casos, potencias de 3, árboles de decisión, información.",
            "nivell": "Desde 3.º de ESO · 20 minutos",
            "reptes": [
                ("Empieza por «9 monedas · 2 pesadas (pesa más)». ¿Cuántas monedas pones en cada plato la primera vez?",
                 "Tres contra tres, y tres fuera. Cada resultado (izquierda, derecha o equilibrio) deja 3 sospechosas, y con otra pesada de una contra una se decide. 9 = 3 · 3: dos pesadas, tres resultados cada una."),
                ("En el problema de 12, si la primera pesada (1 2 3 4 contra 5 6 7 8) se equilibra, ¿cuántas posibilidades quedan? ¿Por qué caben en dos pesadas?",
                 "Quedan 8: las monedas 9, 10, 11 y 12, cada una pesando más o menos. Dos pesadas dan 3 · 3 = 9 resultados distintos, y 8 ≤ 9. Por eso hay que usar monedas que ya sabes que son buenas."),
                ("¿Se podrían resolver 13 monedas en tres pesadas? Piensa en la primera pesada.",
                 "No. Si pones k contra k y se equilibra, quedan 13 − 2k monedas, con 2(13 − 2k) posibilidades, que tienen que ser como mucho 9: hace falta k ≥ 3. Si se desequilibra quedan 2k, también como mucho 9: k ≤ 4. Con k = 3 o 4 el equilibrio deja 14 o 10 posibilidades, más de 9."),
            ],
            "vida": ["Cada pesada da como mucho una de tres respuestas, y con eso se mide la información. Es la misma cuenta que hay detrás de los códigos de barras, de las preguntas de un buen detective o de los torneos en los que hay que encontrar al mejor con pocas partidas.",
                     "En los laboratorios se mezclan muestras de varias personas para hacer menos análisis y encontrar la positiva con pocas pruebas: es la misma idea de repartir en grupos."],
        },
        "ca": {
            "que": "Dotze monedes iguals, una de falsa, que pesa una mica més o una mica menys. Amb una balança de dos plats i només tres pesades cal trobar-la i dir si pesa més o menys. La balança de la pàgina fa trampa: no decideix quina és la falsa fins que la teva estratègia l'obliga.",
            "descobriras": "A comptar possibilitats i a repartir-les: cada pesada té tres resultats i una bona pesada els aprofita tots.",
            "mates": "Comptar casos, potències de 3, arbres de decisió, informació.",
            "nivell": "Des de 3r d'ESO · 20 minuts",
            "reptes": [
                ("Comença per «9 monedes · 2 pesades (pesa més)». Quantes monedes poses a cada plat la primera vegada?",
                 "Tres contra tres, i tres fora. Cada resultat (esquerra, dreta o equilibri) deixa 3 sospitoses, i amb una altra pesada d'una contra una es decideix. 9 = 3 · 3: dues pesades, tres resultats cadascuna."),
                ("En el problema de 12, si la primera pesada (1 2 3 4 contra 5 6 7 8) s'equilibra, quantes possibilitats queden? Per què caben en dues pesades?",
                 "En queden 8: les monedes 9, 10, 11 i 12, cadascuna pesant més o menys. Dues pesades donen 3 · 3 = 9 resultats diferents, i 8 ≤ 9. Per això cal fer servir monedes que ja saps que són bones."),
                ("Es podrien resoldre 13 monedes en tres pesades? Pensa en la primera pesada.",
                 "No. Si poses k contra k i s'equilibra, queden 13 − 2k monedes, amb 2(13 − 2k) possibilitats, que han de ser com a molt 9: cal k ≥ 3. Si es desequilibra en queden 2k, també com a molt 9: k ≤ 4. Amb k = 3 o 4 l'equilibri deixa 14 o 10 possibilitats, més de 9."),
            ],
            "vida": ["Cada pesada dona com a molt una de tres respostes, i amb això es mesura la informació. És el mateix compte que hi ha darrere dels codis de barres, de les preguntes d'un bon detectiu o dels tornejos en què cal trobar el millor amb poques partides.",
                     "Als laboratoris es barregen mostres de diverses persones per fer menys anàlisis i trobar la positiva amb poques proves: és la mateixa idea de repartir en grups."],
        },
        "en": {
            "que": "Twelve identical coins, one of them fake, slightly heavier or slightly lighter. With a two-pan balance and only three weighings you have to find it and say whether it's heavier or lighter. The balance on this page cheats: it doesn't decide which coin is fake until your strategy forces it to.",
            "descobriras": "How to count possibilities and split them: each weighing has three outcomes and a good weighing uses all of them.",
            "mates": "Counting cases, powers of 3, decision trees, information.",
            "nivell": "From 3rd ESO · 20 minutes",
            "reptes": [
                ("Start with «9 coins · 2 weighings (heavier)». How many coins do you put on each pan the first time?",
                 "Three against three, with three left out. Each outcome (left, right or balance) leaves 3 suspects, and one more weighing of one against one decides. 9 = 3 · 3: two weighings, three outcomes each."),
                ("In the 12-coin problem, if the first weighing (1 2 3 4 against 5 6 7 8) balances, how many possibilities are left? Why do they fit into two weighings?",
                 "8 are left: coins 9, 10, 11 and 12, each either heavier or lighter. Two weighings give 3 · 3 = 9 different outcomes, and 8 ≤ 9. That's why you have to use coins you already know are genuine."),
                ("Could 13 coins be solved in three weighings? Think about the first weighing.",
                 "No. If you put k against k and it balances, 13 − 2k coins are left, with 2(13 − 2k) possibilities, which must be at most 9: you need k ≥ 3. If it tips, 2k are left, also at most 9: k ≤ 4. With k = 3 or 4 a balance leaves 14 or 10 possibilities, more than 9."),
            ],
            "vida": ["Each weighing gives at most one of three answers, and that's how information is measured. It's the same count behind barcodes, a good detective's questions or tournaments that have to find the best player with few games.",
                     "Laboratories pool samples from several people to run fewer tests and find the positive one with few tests: it's the same idea of splitting into groups."],
        },
    },
}

FONS = {
    "konigsberg": {
        "es": r"""
      <h3>El teorema de Euler</h3>
      <p>Un <em>grafo</em> es un conjunto de vértices unidos por aristas. El <em>grado</em> \(d(v)\) de un vértice es el número de aristas que salen de él. Un <em>camino euleriano</em> recorre cada arista exactamente una vez.</p>
      <p><strong>Teorema.</strong> Un grafo conexo tiene un camino euleriano si y solo si tiene 0 o 2 vértices de grado impar. Con 0 es un circuito (acaba donde empieza); con 2, empieza en uno y acaba en el otro.</p>
      <h3>Por qué es necesario</h3>
      <p>Si un vértice no es ni la salida ni la llegada, cada vez que el camino pasa por él usa dos aristas: una para entrar y otra para salir. Su grado es par. Solo la salida y la llegada pueden tener grado impar.</p>
      <h3>Por qué es suficiente</h3>
      <p>Si todos los grados son pares, sal de cualquier vértice y anda sin repetir aristas: solo te puedes quedar atascado en la salida, porque en cualquier otro vértice, si has entrado, queda una arista para salir. Si quedan aristas sin usar, alguna toca el circuito; empieza allí otro circuito y «empálmalo» en el primero. Se repite hasta usarlas todas (algoritmo de Hierholzer). Con dos vértices impares, se añade una arista ficticia entre ellos, se hace el circuito y se quita.</p>
      <h3>Una consecuencia: el lema de las manos</h3>
      <p>Cada arista suma 1 al grado de sus dos extremos, así que \[\sum_v d(v) = 2\,|A|.\] La suma es par, y por tanto el número de vértices de grado impar siempre es par. Por eso nunca hay exactamente un vértice impar.</p>
      <p>En Königsberg los grados son 5, 3, 3 y 3: cuatro impares. Hacen falta al menos 4/2 = 2 paseos, o un puente más.</p>
""",
        "ca": r"""
      <h3>El teorema d'Euler</h3>
      <p>Un <em>graf</em> és un conjunt de vèrtexs units per arestes. El <em>grau</em> \(d(v)\) d'un vèrtex és el nombre d'arestes que en surten. Un <em>camí eulerià</em> recorre cada aresta exactament una vegada.</p>
      <p><strong>Teorema.</strong> Un graf connex té un camí eulerià si i només si té 0 o 2 vèrtexs de grau senar. Amb 0 és un circuit (acaba on comença); amb 2, comença en un i acaba a l'altre.</p>
      <h3>Per què és necessari</h3>
      <p>Si un vèrtex no és ni la sortida ni l'arribada, cada vegada que el camí hi passa fa servir dues arestes: una per entrar i una altra per sortir. El seu grau és parell. Només la sortida i l'arribada poden tenir grau senar.</p>
      <h3>Per què és suficient</h3>
      <p>Si tots els graus són parells, surt de qualsevol vèrtex i camina sense repetir arestes: només et pots quedar encallat a la sortida, perquè a qualsevol altre vèrtex, si hi has entrat, queda una aresta per sortir. Si queden arestes sense fer servir, alguna toca el circuit; comença-hi un altre circuit i «empalma'l» al primer. Es repeteix fins a fer-les servir totes (algorisme de Hierholzer). Amb dos vèrtexs senars, s'afegeix una aresta fictícia entre ells, es fa el circuit i es treu.</p>
      <h3>Una conseqüència: el lema de les encaixades de mans</h3>
      <p>Cada aresta suma 1 al grau dels seus dos extrems, així que \[\sum_v d(v) = 2\,|A|.\] La suma és parella, i per tant el nombre de vèrtexs de grau senar sempre és parell. Per això mai no hi ha exactament un vèrtex senar.</p>
      <p>A Königsberg els graus són 5, 3, 3 i 3: quatre de senars. Calen almenys 4/2 = 2 passejos, o un pont més.</p>
""",
        "en": r"""
      <h3>Euler's theorem</h3>
      <p>A <em>graph</em> is a set of vertices joined by edges. The <em>degree</em> \(d(v)\) of a vertex is the number of edges leaving it. An <em>Eulerian path</em> uses every edge exactly once.</p>
      <p><strong>Theorem.</strong> A connected graph has an Eulerian path if and only if it has 0 or 2 vertices of odd degree. With 0 it is a circuit (it ends where it starts); with 2, it starts at one and ends at the other.</p>
      <h3>Why it is necessary</h3>
      <p>If a vertex is neither the start nor the end, each time the path passes through it uses two edges: one in and one out. Its degree is even. Only the start and the end can have odd degree.</p>
      <h3>Why it is sufficient</h3>
      <p>If every degree is even, start anywhere and walk without repeating edges: you can only get stuck at the start, because at any other vertex, if you came in, there's an edge left to go out. If some edges are unused, one of them touches the circuit; start another circuit there and «splice» it into the first. Repeat until all are used (Hierholzer's algorithm). With two odd vertices, add a fake edge between them, make the circuit and remove it.</p>
      <h3>A consequence: the handshake lemma</h3>
      <p>Each edge adds 1 to the degree of both its ends, so \[\sum_v d(v) = 2\,|E|.\] The sum is even, so the number of odd-degree vertices is always even. That's why there is never exactly one odd vertex.</p>
      <p>In Königsberg the degrees are 5, 3, 3 and 3: four odd ones. You need at least 4/2 = 2 walks, or one more bridge.</p>
""",
    },
    "hanoi": {
        "es": r"""
      <h3>La recurrencia</h3>
      <p>Sea \(M(n)\) el número mínimo de movimientos para \(n\) discos. Para mover el disco grande, los otros \(n-1\) tienen que estar todos en la tercera varilla; después hay que volver a ponerlos encima. Por tanto \[M(n) = 2\,M(n-1) + 1,\qquad M(1)=1.\]</p>
      <h3>La fórmula cerrada</h3>
      <p>Sumando 1 a los dos lados: \(M(n)+1 = 2\,\big(M(n-1)+1\big)\). La sucesión \(M(n)+1\) se duplica en cada paso y empieza en 2, así que \(M(n)+1 = 2^n\) y \[M(n) = 2^n - 1.\] También se puede demostrar por inducción: si \(M(n-1)=2^{n-1}-1\), entonces \(M(n) = 2(2^{n-1}-1)+1 = 2^n-1\).</p>
      <h3>Por qué es el mínimo</h3>
      <p>El disco grande se tiene que mover al menos una vez, y en ese momento los \(n-1\) restantes están en una sola varilla: eso ha costado al menos \(M(n-1)\) movimientos antes y cuesta otros \(M(n-1)\) después. No hay atajo.</p>
      <h3>Cuántas veces se mueve cada disco</h3>
      <p>El disco \(k\) (contando desde el más grande, \(k=1\)) se mueve \(2^{k-1}\) veces: \[1 + 2 + 4 + \dots + 2^{n-1} = 2^n - 1.\] Con 64 discos son \(2^{64}-1 \approx 1{,}8\cdot 10^{19}\) movimientos: a uno por segundo, unos 585 000 millones de años.</p>
      <h3>Hanói y el sistema binario</h3>
      <p>Si numeras los movimientos 1, 2, 3…, en el movimiento \(m\) se mueve el disco que corresponde a la última cifra 1 de \(m\) en binario: el pequeño en los impares, el segundo en los que acaban en 10, etc. Resolver la torre es contar en binario.</p>
""",
        "ca": r"""
      <h3>La recurrència</h3>
      <p>Sigui \(M(n)\) el nombre mínim de moviments per a \(n\) discos. Per moure el disc gran, els altres \(n-1\) han de ser tots a la tercera vareta; després cal tornar-los a posar a sobre. Per tant \[M(n) = 2\,M(n-1) + 1,\qquad M(1)=1.\]</p>
      <h3>La fórmula tancada</h3>
      <p>Sumant 1 als dos costats: \(M(n)+1 = 2\,\big(M(n-1)+1\big)\). La successió \(M(n)+1\) es duplica a cada pas i comença en 2, així que \(M(n)+1 = 2^n\) i \[M(n) = 2^n - 1.\] També es pot demostrar per inducció: si \(M(n-1)=2^{n-1}-1\), aleshores \(M(n) = 2(2^{n-1}-1)+1 = 2^n-1\).</p>
      <h3>Per què és el mínim</h3>
      <p>El disc gran s'ha de moure almenys una vegada, i en aquell moment els \(n-1\) restants són en una sola vareta: això ha costat almenys \(M(n-1)\) moviments abans i en costa uns altres \(M(n-1)\) després. No hi ha drecera.</p>
      <h3>Quantes vegades es mou cada disc</h3>
      <p>El disc \(k\) (comptant des del més gran, \(k=1\)) es mou \(2^{k-1}\) vegades: \[1 + 2 + 4 + \dots + 2^{n-1} = 2^n - 1.\] Amb 64 discos són \(2^{64}-1 \approx 1{,}8\cdot 10^{19}\) moviments: a un per segon, uns 585 000 milions d'anys.</p>
      <h3>Hanoi i el sistema binari</h3>
      <p>Si numeres els moviments 1, 2, 3…, en el moviment \(m\) es mou el disc que correspon a l'última xifra 1 de \(m\) en binari: el petit en els senars, el segon en els que acaben en 10, etc. Resoldre la torre és comptar en binari.</p>
""",
        "en": r"""
      <h3>The recurrence</h3>
      <p>Let \(M(n)\) be the minimum number of moves for \(n\) discs. To move the largest disc, the other \(n-1\) must all be on the third peg; afterwards they have to be put back on top. So \[M(n) = 2\,M(n-1) + 1,\qquad M(1)=1.\]</p>
      <h3>The closed formula</h3>
      <p>Adding 1 to both sides: \(M(n)+1 = 2\,\big(M(n-1)+1\big)\). The sequence \(M(n)+1\) doubles at each step and starts at 2, so \(M(n)+1 = 2^n\) and \[M(n) = 2^n - 1.\] It can also be proved by induction: if \(M(n-1)=2^{n-1}-1\), then \(M(n) = 2(2^{n-1}-1)+1 = 2^n-1\).</p>
      <h3>Why it is the minimum</h3>
      <p>The largest disc must move at least once, and at that moment the other \(n-1\) are on a single peg: that took at least \(M(n-1)\) moves before and takes another \(M(n-1)\) after. There's no shortcut.</p>
      <h3>How often each disc moves</h3>
      <p>Disc \(k\) (counting from the largest, \(k=1\)) moves \(2^{k-1}\) times: \[1 + 2 + 4 + \dots + 2^{n-1} = 2^n - 1.\] With 64 discs that is \(2^{64}-1 \approx 1.8\cdot 10^{19}\) moves: at one per second, about 585 billion years.</p>
      <h3>Hanoi and binary</h3>
      <p>If you number the moves 1, 2, 3…, on move \(m\) the disc that moves is the one matching the last 1 digit of \(m\) in binary: the smallest on odd moves, the second on those ending in 10, and so on. Solving the tower is counting in binary.</p>
""",
    },
    "puzzle-15": {
        "es": r"""
      <h3>Permutaciones y paridad</h3>
      <p>Piensa en el hueco como una ficha más, la 16. Cada posición es una permutación de las 16 casillas. Toda permutación se puede escribir como una sucesión de intercambios de dos elementos (transposiciones), y aunque hay muchas maneras, el número de intercambios es siempre par o siempre impar: es la <em>paridad</em> de la permutación.</p>
      <h3>El invariante</h3>
      <p>Cada movimiento intercambia el hueco con una ficha vecina: es una transposición y cambia la paridad de la permutación. A la vez, el hueco se mueve una casilla, así que su distancia \(d\) (en pasos horizontales y verticales) a la esquina de abajo a la derecha sube o baja 1 y también cambia de paridad. La cantidad \[\text{paridad}(\sigma) + d \pmod 2\] no cambia nunca. En la posición ordenada vale \(0 + 0 = 0\).</p>
      <h3>Loyd y la posición 14-15</h3>
      <p>Con el 14 y el 15 cambiados y el hueco en su sitio, la permutación es una sola transposición (impar) y \(d=0\): la suma vale 1. No se puede llegar al orden. Johnson y Story (1879) demostraron además lo contrario: toda posición con suma 0 tiene solución. Por eso las posiciones resolubles son exactamente la mitad, \(16!/2 \approx 1{,}05\cdot 10^{13}\).</p>
      <h3>La regla práctica de las inversiones</h3>
      <p>Una <em>inversión</em> es una pareja de fichas en orden equivocado al leer por filas (sin el hueco). En un tablero de anchura impar (3 × 3), un movimiento vertical salta una ficha por encima de otras 2: las inversiones cambian en 0 o ±2 y su paridad no cambia. Se resuelve si y solo si hay un número par de inversiones. En el de 4 × 4, el salto es por encima de 3 fichas y la paridad cambia; hay que sumarle la fila del hueco.</p>
""",
        "ca": r"""
      <h3>Permutacions i paritat</h3>
      <p>Pensa en el forat com una fitxa més, la 16. Cada posició és una permutació de les 16 caselles. Tota permutació es pot escriure com una successió d'intercanvis de dos elements (transposicions), i encara que hi ha moltes maneres, el nombre d'intercanvis és sempre parell o sempre senar: és la <em>paritat</em> de la permutació.</p>
      <h3>L'invariant</h3>
      <p>Cada moviment intercanvia el forat amb una fitxa veïna: és una transposició i canvia la paritat de la permutació. Alhora, el forat es mou una casella, així que la seva distància \(d\) (en passos horitzontals i verticals) a la cantonada de baix a la dreta puja o baixa 1 i també canvia de paritat. La quantitat \[\text{paritat}(\sigma) + d \pmod 2\] no canvia mai. A la posició ordenada val \(0 + 0 = 0\).</p>
      <h3>Loyd i la posició 14-15</h3>
      <p>Amb el 14 i el 15 canviats i el forat al seu lloc, la permutació és una sola transposició (senar) i \(d=0\): la suma val 1. No es pot arribar a l'ordre. Johnson i Story (1879) van demostrar a més el contrari: tota posició amb suma 0 té solució. Per això les posicions resolubles són exactament la meitat, \(16!/2 \approx 1{,}05\cdot 10^{13}\).</p>
      <h3>La regla pràctica de les inversions</h3>
      <p>Una <em>inversió</em> és una parella de fitxes en ordre equivocat en llegir per files (sense el forat). En un tauler d'amplada senar (3 × 3), un moviment vertical salta una fitxa per sobre de 2 més: les inversions canvien en 0 o ±2 i la seva paritat no canvia. Es resol si i només si hi ha un nombre parell d'inversions. Al de 4 × 4, el salt és per sobre de 3 fitxes i la paritat canvia; cal sumar-hi la fila del forat.</p>
""",
        "en": r"""
      <h3>Permutations and parity</h3>
      <p>Think of the gap as one more tile, number 16. Each position is a permutation of the 16 squares. Every permutation can be written as a sequence of swaps of two elements (transpositions), and although there are many ways, the number of swaps is always even or always odd: that's the <em>parity</em> of the permutation.</p>
      <h3>The invariant</h3>
      <p>Each move swaps the gap with a neighbouring tile: it's a transposition and changes the parity of the permutation. At the same time the gap moves one square, so its distance \(d\) (in horizontal and vertical steps) to the bottom-right corner goes up or down by 1 and also changes parity. The quantity \[\text{parity}(\sigma) + d \pmod 2\] never changes. In the solved position it is \(0 + 0 = 0\).</p>
      <h3>Loyd and the 14-15 position</h3>
      <p>With 14 and 15 swapped and the gap in place, the permutation is a single transposition (odd) and \(d=0\): the sum is 1. The solved position can't be reached. Johnson and Story (1879) also proved the converse: every position with sum 0 is solvable. That's why exactly half the positions are solvable, \(16!/2 \approx 1.05\cdot 10^{13}\).</p>
      <h3>The practical inversion rule</h3>
      <p>An <em>inversion</em> is a pair of tiles in the wrong order when reading row by row (without the gap). On a board of odd width (3 × 3), a vertical move jumps a tile over 2 others: inversions change by 0 or ±2 and their parity doesn't change. It's solvable if and only if the number of inversions is even. On the 4 × 4 the jump is over 3 tiles and the parity changes; you have to add the row of the gap.</p>
""",
    },
    "lobo-cabra-col": {
        "es": r"""
      <h3>El espacio de estados</h3>
      <p>Un estado dice en qué orilla está cada uno de los cuatro (barquero, lobo, cabra, col): \(2^4 = 16\) estados. Son peligrosos los que dejan sin barquero al lobo con la cabra o a la cabra con la col: 3 en cada orilla, 6 en total. Quedan 10 estados válidos.</p>
      <h3>El grafo</h3>
      <p>Dos estados se unen si un viaje del barquero (solo o con un pasajero que está en su orilla) lleva de uno al otro. El acertijo es encontrar un camino desde «todos en la izquierda» hasta «todos en la derecha». Buscando en anchura (primero todos los estados a un viaje, luego a dos…) se encuentra el más corto: 7 viajes. Hay exactamente dos caminos de 7, simétricos: en el tercer viaje se puede llevar el lobo o la col.</p>
      <h3>Por qué la cabra tiene que volver</h3>
      <p>La cabra no puede estar sola con nadie sin el barquero. Cuando el barquero lleva el segundo pasajero a la orilla derecha, allí ya está la cabra; si se va, se comen. La única salida es llevarse la cabra de vuelta: sin ese paso atrás no hay solución.</p>
      <p>Este acertijo aparece en las <em>Propositiones ad acuendos iuvenes</em>, atribuidas a Alcuino de York (hacia el año 800), uno de los libros de problemas más antiguos de Europa.</p>
""",
        "ca": r"""
      <h3>L'espai d'estats</h3>
      <p>Un estat diu a quina riba és cadascun dels quatre (barquer, llop, cabra, col): \(2^4 = 16\) estats. Són perillosos els que deixen sense barquer el llop amb la cabra o la cabra amb la col: 3 a cada riba, 6 en total. En queden 10 de vàlids.</p>
      <h3>El graf</h3>
      <p>Dos estats s'uneixen si un viatge del barquer (sol o amb un passatger que és a la seva riba) porta d'un a l'altre. L'endevinalla és trobar un camí des de «tots a l'esquerra» fins a «tots a la dreta». Buscant en amplada (primer tots els estats a un viatge, després a dos…) es troba el més curt: 7 viatges. N'hi ha exactament dos de 7, simètrics: en el tercer viatge es pot portar el llop o la col.</p>
      <h3>Per què la cabra ha de tornar</h3>
      <p>La cabra no pot estar sola amb ningú sense el barquer. Quan el barquer porta el segon passatger a la riba dreta, allà ja hi ha la cabra; si se'n va, es mengen. L'única sortida és emportar-se la cabra de tornada: sense aquest pas enrere no hi ha solució.</p>
      <p>Aquesta endevinalla apareix a les <em>Propositiones ad acuendos iuvenes</em>, atribuïdes a Alcuí de York (cap a l'any 800), un dels llibres de problemes més antics d'Europa.</p>
""",
        "en": r"""
      <h3>The state space</h3>
      <p>A state says which bank each of the four (ferryman, wolf, goat, cabbage) is on: \(2^4 = 16\) states. The dangerous ones leave the wolf with the goat, or the goat with the cabbage, without the ferryman: 3 on each bank, 6 in all. That leaves 10 valid states.</p>
      <h3>The graph</h3>
      <p>Two states are joined if one crossing by the ferryman (alone or with a passenger on his bank) leads from one to the other. The puzzle is to find a path from «everyone on the left» to «everyone on the right». A breadth-first search (first every state one crossing away, then two…) finds the shortest: 7 crossings. There are exactly two paths of 7, mirror images: on the third crossing you can take either the wolf or the cabbage.</p>
      <h3>Why the goat must go back</h3>
      <p>The goat can't be left alone with anyone without the ferryman. When the ferryman takes the second passenger to the right bank, the goat is already there; if he leaves, someone gets eaten. The only way out is to take the goat back: without that step back there's no solution.</p>
      <p>The puzzle appears in the <em>Propositiones ad acuendos iuvenes</em>, attributed to Alcuin of York (around the year 800), one of the oldest problem books in Europe.</p>
""",
    },
    "jarras": {
        "es": r"""
      <h3>Lo que se puede medir</h3>
      <p>Con jarras de \(a\) y \(b\) litros, el agua total que hay en las dos cambia solo al llenar (suma \(a\) o \(b\)) o al vaciar (resta lo que había, que a su vez se obtuvo así). Por tanto cualquier cantidad que aparezca es de la forma \[ax + by,\qquad x, y \in \mathbb{Z}.\] Si \(d = \mathrm{mcd}(a,b)\), \(d\) divide a \(ax+by\): solo se pueden medir múltiplos de \(d\).</p>
      <h3>La identidad de Bézout</h3>
      <p>Al revés también es cierto: existen enteros \(x, y\) con \(ax + by = d\). Se encuentran con el algoritmo de Euclides hacia atrás. Por ejemplo, con 7 y 11: \(11 = 7 + 4\), \(7 = 4 + 3\), \(4 = 3 + 1\), y deshaciendo, \(1 = 2\cdot 11 - 3\cdot 7\). Multiplicando por \(c\) se obtiene cualquier múltiplo de \(d\).</p>
      <h3>Una estrategia que siempre funciona</h3>
      <p>Si \(\mathrm{mcd}(a,b)=1\) y \(a&lt;b\): llena la pequeña, échala en la grande y, cada vez que la grande se llene, vacíala. Los restos que quedan en la grande son \(a, 2a, 3a, \dots \pmod b\), y como \(a\) y \(b\) no tienen factores comunes, recorren todos los valores de 0 a \(b-1\). En algún momento aparece la cantidad buscada.</p>
      <h3>El camino más corto</h3>
      <p>Cada estado es una pareja \((A, B)\) de contenidos; hay como mucho \((a+1)(b+1)\). Desde \((0,0)\) se prueban las seis acciones, después las seis de cada estado nuevo, etc. (búsqueda en anchura). El primer estado que contiene la cantidad está a la mínima distancia. Es lo que hace el botón «Solución más corta».</p>
""",
        "ca": r"""
      <h3>El que es pot mesurar</h3>
      <p>Amb gerres de \(a\) i \(b\) litres, l'aigua total que hi ha a les dues només canvia en omplir (suma \(a\) o \(b\)) o en buidar (resta el que hi havia, que al seu torn s'havia obtingut així). Per tant qualsevol quantitat que aparegui és de la forma \[ax + by,\qquad x, y \in \mathbb{Z}.\] Si \(d = \mathrm{mcd}(a,b)\), \(d\) divideix \(ax+by\): només es poden mesurar múltiples de \(d\).</p>
      <h3>La identitat de Bézout</h3>
      <p>Al revés també és cert: existeixen enters \(x, y\) amb \(ax + by = d\). Es troben amb l'algorisme d'Euclides cap enrere. Per exemple, amb 7 i 11: \(11 = 7 + 4\), \(7 = 4 + 3\), \(4 = 3 + 1\), i desfent, \(1 = 2\cdot 11 - 3\cdot 7\). Multiplicant per \(c\) s'obté qualsevol múltiple de \(d\).</p>
      <h3>Una estratègia que sempre funciona</h3>
      <p>Si \(\mathrm{mcd}(a,b)=1\) i \(a&lt;b\): omple la petita, aboca-la a la gran i, cada vegada que la gran s'ompli, buida-la. Els residus que queden a la gran són \(a, 2a, 3a, \dots \pmod b\), i com que \(a\) i \(b\) no tenen factors comuns, recorren tots els valors de 0 a \(b-1\). En algun moment apareix la quantitat buscada.</p>
      <h3>El camí més curt</h3>
      <p>Cada estat és una parella \((A, B)\) de continguts; n'hi ha com a molt \((a+1)(b+1)\). Des de \((0,0)\) es proven les sis accions, després les sis de cada estat nou, etc. (cerca en amplada). El primer estat que conté la quantitat és a la distància mínima. És el que fa el botó «Solució més curta».</p>
""",
        "en": r"""
      <h3>What can be measured</h3>
      <p>With jugs of \(a\) and \(b\) litres, the total water in both changes only when you fill (adding \(a\) or \(b\)) or empty (subtracting what was there, which was itself obtained the same way). So any amount that appears has the form \[ax + by,\qquad x, y \in \mathbb{Z}.\] If \(d = \gcd(a,b)\), \(d\) divides \(ax+by\): only multiples of \(d\) can be measured.</p>
      <h3>Bézout's identity</h3>
      <p>The converse is also true: there are integers \(x, y\) with \(ax + by = d\). They're found by running Euclid's algorithm backwards. For example, with 7 and 11: \(11 = 7 + 4\), \(7 = 4 + 3\), \(4 = 3 + 1\), and unwinding, \(1 = 2\cdot 11 - 3\cdot 7\). Multiplying by \(c\) gives any multiple of \(d\).</p>
      <h3>A strategy that always works</h3>
      <p>If \(\gcd(a,b)=1\) and \(a&lt;b\): fill the small jug, pour it into the large one and, each time the large one is full, empty it. The amounts left in the large jug are \(a, 2a, 3a, \dots \pmod b\), and since \(a\) and \(b\) have no common factor, they run through every value from 0 to \(b-1\). At some point the target appears.</p>
      <h3>The shortest path</h3>
      <p>Each state is a pair \((A, B)\) of contents; there are at most \((a+1)(b+1)\). From \((0,0)\) you try the six actions, then the six from each new state, and so on (breadth-first search). The first state that contains the target is at the minimum distance. That's what the «Shortest solution» button does.</p>
""",
    },
    "ocho-reinas": {
        "es": r"""
      <h3>Cuántas posiciones hay que mirar</h3>
      <p>Colocar 8 reinas en 64 casillas sin más da \(\binom{64}{8} \approx 4{,}4\cdot 10^9\) posiciones. Si ya se pone una por fila, quedan \(8^8 \approx 1{,}7\cdot 10^7\); y si además cada una en una columna distinta, \(8! = 40\,320\) permutaciones. Solo hay que comprobar las diagonales.</p>
      <h3>La condición de las diagonales</h3>
      <p>Si la reina de la fila \(i\) está en la columna \(c_i\), dos reinas \(i \ne j\) se atacan en diagonal cuando \[|c_i - c_j| = |i - j|.\] Las casillas de una misma diagonal tienen igual \(i - c\) (en un sentido) o igual \(i + c\) (en el otro).</p>
      <h3>La vuelta atrás</h3>
      <p>El algoritmo pone una reina en la fila 1, después busca la primera columna libre en la fila 2, y así sucesivamente. Si en una fila no cabe en ninguna columna, vuelve a la anterior y mueve esa reina a la siguiente columna válida. En lugar de mirar 40 320 permutaciones, poda todas las ramas que fallan pronto: en 8 × 8 encuentra la primera solución tras unos cientos de pasos.</p>
      <h3>Soluciones y simetrías</h3>
      <p>El cuadrado tiene 8 simetrías (4 giros y 4 reflejos). Las 92 soluciones de 8 × 8 forman 12 familias: 11 de 8 soluciones y una de solo 4, porque esa solución queda igual al girarla media vuelta. \(11\cdot 8 + 4 = 92\).</p>
      <p>Número de soluciones según \(n\): 1, 0, 0, 2, 10, 4, 40, 92, 352, 724… No se conoce ninguna fórmula; en 2021 Michael Simkin demostró que crece aproximadamente como \((0{,}143\,n)^n\).</p>
""",
        "ca": r"""
      <h3>Quantes posicions cal mirar</h3>
      <p>Col·locar 8 reines en 64 caselles sense més dona \(\binom{64}{8} \approx 4{,}4\cdot 10^9\) posicions. Si ja se'n posa una per fila, en queden \(8^8 \approx 1{,}7\cdot 10^7\); i si a més cadascuna en una columna diferent, \(8! = 40\,320\) permutacions. Només cal comprovar les diagonals.</p>
      <h3>La condició de les diagonals</h3>
      <p>Si la reina de la fila \(i\) és a la columna \(c_i\), dues reines \(i \ne j\) s'ataquen en diagonal quan \[|c_i - c_j| = |i - j|.\] Les caselles d'una mateixa diagonal tenen igual \(i - c\) (en un sentit) o igual \(i + c\) (en l'altre).</p>
      <h3>La tornada enrere</h3>
      <p>L'algorisme posa una reina a la fila 1, després busca la primera columna lliure a la fila 2, i així successivament. Si en una fila no hi cap en cap columna, torna a l'anterior i mou aquella reina a la columna vàlida següent. En lloc de mirar 40 320 permutacions, poda totes les branques que fallen aviat: en 8 × 8 troba la primera solució després d'uns quants centenars de passos.</p>
      <h3>Solucions i simetries</h3>
      <p>El quadrat té 8 simetries (4 girs i 4 reflexos). Les 92 solucions de 8 × 8 formen 12 famílies: 11 de 8 solucions i una de només 4, perquè aquella solució queda igual en girar-la mitja volta. \(11\cdot 8 + 4 = 92\).</p>
      <p>Nombre de solucions segons \(n\): 1, 0, 0, 2, 10, 4, 40, 92, 352, 724… No se'n coneix cap fórmula; el 2021 Michael Simkin va demostrar que creix aproximadament com \((0{,}143\,n)^n\).</p>
""",
        "en": r"""
      <h3>How many positions to check</h3>
      <p>Placing 8 queens on 64 squares with no rules gives \(\binom{64}{8} \approx 4.4\cdot 10^9\) positions. With one per row, \(8^8 \approx 1.7\cdot 10^7\) are left; and with each in a different column too, \(8! = 40\,320\) permutations. Only the diagonals need checking.</p>
      <h3>The diagonal condition</h3>
      <p>If the queen in row \(i\) is in column \(c_i\), two queens \(i \ne j\) attack each other diagonally when \[|c_i - c_j| = |i - j|.\] Squares on the same diagonal share the value of \(i - c\) (one direction) or \(i + c\) (the other).</p>
      <h3>Backtracking</h3>
      <p>The algorithm places a queen in row 1, then finds the first free column in row 2, and so on. If a row has no valid column, it goes back to the previous row and moves that queen to its next valid column. Instead of checking 40 320 permutations, it prunes every branch that fails early: on 8 × 8 it finds the first solution after a few hundred steps.</p>
      <h3>Solutions and symmetries</h3>
      <p>The square has 8 symmetries (4 rotations and 4 reflections). The 92 solutions on 8 × 8 form 12 families: 11 with 8 solutions and one with only 4, because that solution stays the same under a half turn. \(11\cdot 8 + 4 = 92\).</p>
      <p>Number of solutions by \(n\): 1, 0, 0, 2, 10, 4, 40, 92, 352, 724… No formula is known; in 2021 Michael Simkin proved that it grows roughly like \((0.143\,n)^n\).</p>
""",
    },
    "salto-caballo": {
        "es": r"""
      <h3>El grafo del caballo</h3>
      <p>Cada casilla es un vértice y dos casillas se unen si el caballo salta de una a otra. Un recorrido completo es un <em>camino hamiltoniano</em>: pasa por todos los vértices una vez. Si además el último salto vuelve a la primera casilla, es un <em>ciclo</em> (recorrido cerrado). A diferencia de los caminos de Euler, no hay ninguna regla sencilla para saber si un grafo tiene un camino hamiltoniano.</p>
      <h3>El argumento de los colores</h3>
      <p>Un salto de caballo cambia la fila en 1 y la columna en 2, o al revés: la suma fila + columna cambia en un número impar, así que el caballo siempre cambia de color. En un recorrido las casillas alternan de color. En un tablero de \(n\times n\) con \(n\) impar hay \(\frac{n^2+1}{2}\) casillas de un color y \(\frac{n^2-1}{2}\) del otro: el recorrido empieza y acaba en el color mayoritario y no puede ser cerrado (un ciclo tiene tantas de cada color).</p>
      <h3>La regla de Warnsdorff</h3>
      <p>En cada paso, salta a la casilla libre desde la que quedan menos saltos libres. Las casillas con pocas salidas (esquinas y bordes) se visitan en cuanto se puede, antes de que se queden sin ninguna. Es una heurística: no está garantizado que funcione, pero en tableros normales casi siempre lo hace y en tiempo proporcional al número de casillas.</p>
      <h3>Cuándo hay recorrido cerrado</h3>
      <p>Allen Schwenk demostró en 1991 que un tablero \(m\times n\) con \(m\le n\) tiene recorrido cerrado salvo si: \(m\) y \(n\) son los dos impares; o \(m\in\{1,2,4\}\); o \(m=3\) y \(n\in\{4,6,8\}\). El 8 × 8 tiene 26 534 728 821 064 recorridos cerrados dirigidos (McKay, 1997).</p>
""",
        "ca": r"""
      <h3>El graf del cavall</h3>
      <p>Cada casella és un vèrtex i dues caselles s'uneixen si el cavall salta de l'una a l'altra. Un recorregut complet és un <em>camí hamiltonià</em>: passa per tots els vèrtexs una vegada. Si a més l'últim salt torna a la primera casella, és un <em>cicle</em> (recorregut tancat). A diferència dels camins d'Euler, no hi ha cap regla senzilla per saber si un graf té un camí hamiltonià.</p>
      <h3>L'argument dels colors</h3>
      <p>Un salt de cavall canvia la fila en 1 i la columna en 2, o al revés: la suma fila + columna canvia en un nombre senar, així que el cavall sempre canvia de color. En un recorregut les caselles alternen de color. En un tauler de \(n\times n\) amb \(n\) senar hi ha \(\frac{n^2+1}{2}\) caselles d'un color i \(\frac{n^2-1}{2}\) de l'altre: el recorregut comença i acaba al color majoritari i no pot ser tancat (un cicle en té tantes de cada color).</p>
      <h3>La regla de Warnsdorff</h3>
      <p>A cada pas, salta a la casella lliure des de la qual queden menys salts lliures. Les caselles amb poques sortides (cantonades i vores) es visiten tan bon punt es pot, abans que se'n quedin sense cap. És una heurística: no està garantit que funcioni, però en taulers normals gairebé sempre ho fa i en un temps proporcional al nombre de caselles.</p>
      <h3>Quan hi ha recorregut tancat</h3>
      <p>Allen Schwenk va demostrar el 1991 que un tauler \(m\times n\) amb \(m\le n\) té recorregut tancat llevat que: \(m\) i \(n\) siguin tots dos senars; o \(m\in\{1,2,4\}\); o \(m=3\) i \(n\in\{4,6,8\}\). El 8 × 8 té 26 534 728 821 064 recorreguts tancats dirigits (McKay, 1997).</p>
""",
        "en": r"""
      <h3>The knight's graph</h3>
      <p>Each square is a vertex and two squares are joined if the knight can jump from one to the other. A full tour is a <em>Hamiltonian path</em>: it visits every vertex once. If the last jump also returns to the first square, it's a <em>cycle</em> (closed tour). Unlike Euler paths, there's no simple rule for telling whether a graph has a Hamiltonian path.</p>
      <h3>The colour argument</h3>
      <p>A knight's jump changes the row by 1 and the column by 2, or the other way round: row + column changes by an odd number, so the knight always changes colour. Along a tour the squares alternate colours. On an \(n\times n\) board with \(n\) odd there are \(\frac{n^2+1}{2}\) squares of one colour and \(\frac{n^2-1}{2}\) of the other: the tour starts and ends on the majority colour and can't be closed (a cycle has as many of each colour).</p>
      <h3>Warnsdorff's rule</h3>
      <p>At each step, jump to the free square from which the fewest free jumps remain. Squares with few exits (corners and edges) are visited as soon as possible, before they run out. It's a heuristic: it isn't guaranteed to work, but on normal boards it almost always does, in time proportional to the number of squares.</p>
      <h3>When is there a closed tour?</h3>
      <p>Allen Schwenk proved in 1991 that an \(m\times n\) board with \(m\le n\) has a closed tour unless: \(m\) and \(n\) are both odd; or \(m\in\{1,2,4\}\); or \(m=3\) and \(n\in\{4,6,8\}\). The 8 × 8 board has 26 534 728 821 064 directed closed tours (McKay, 1997).</p>
""",
    },
    "doce-monedas": {
        "es": r"""
      <h3>La cota de información</h3>
      <p>Con \(m\) monedas hay \(2m\) posibilidades (cuál es la falsa y si pesa más o menos). Cada pesada tiene 3 resultados, así que \(n\) pesadas distinguen como mucho \(3^n\) casos: hace falta \(2m \le 3^n\). Para \(n = 3\), \(2m\le 27\), es decir, \(m\le 13\).</p>
      <h3>Por qué 13 no se puede (sin moneda de referencia)</h3>
      <p>En la primera pesada se pone \(k\) contra \(k\). Si se desequilibra quedan \(2k\) posibilidades; si se equilibra, \(2(13-2k)\). Las dos tienen que ser \(\le 3^2 = 9\): \(k\le 4\) y \(k\ge 3\). Con \(k=3\) el equilibrio deja 14; con \(k=4\), 10. Ninguna cabe. Hay un detalle más fino: si todas se equilibran, nunca se sabe si la falsa pesa más o menos, y eso se pierde un caso de los 27 en cada nivel. Con cuidado sale la fórmula de Dyson (1946): \[m_{\max} = \frac{3^n - 3}{2},\] 3 con 2 pesadas, 12 con 3, 39 con 4.</p>
      <h3>La estrategia como árbol</h3>
      <p>Cada pesada reparte las posibilidades que quedan en tres grupos, uno por resultado, de tamaños lo más parecidos posible. En la primera pesada (1 2 3 4 contra 5 6 7 8) quedan 8, 8 y 8. Si baja la izquierda, las sospechosas son «1, 2, 3 o 4 más pesada, o 5, 6, 7 u 8 más ligera». La segunda pesada, 1 2 5 contra 3 6 9, mezcla monedas de los dos platos y añade una buena (la 9) para que los tres resultados dejen 3, 3 y 2.</p>
      <h3>La balanza que hace trampa</h3>
      <p>La balanza de la página es un <em>adversario</em>: después de cada pesada elige el resultado que deja más posibilidades vivas. Así no se puede tener suerte; solo gana una estrategia que funcione en el peor caso, que es lo que pide el problema.</p>
""",
        "ca": r"""
      <h3>La fita d'informació</h3>
      <p>Amb \(m\) monedes hi ha \(2m\) possibilitats (quina és la falsa i si pesa més o menys). Cada pesada té 3 resultats, així que \(n\) pesades distingeixen com a molt \(3^n\) casos: cal \(2m \le 3^n\). Per a \(n = 3\), \(2m\le 27\), és a dir, \(m\le 13\).</p>
      <h3>Per què 13 no es pot (sense moneda de referència)</h3>
      <p>A la primera pesada es posa \(k\) contra \(k\). Si es desequilibra queden \(2k\) possibilitats; si s'equilibra, \(2(13-2k)\). Totes dues han de ser \(\le 3^2 = 9\): \(k\le 4\) i \(k\ge 3\). Amb \(k=3\) l'equilibri en deixa 14; amb \(k=4\), 10. Cap no hi cap. Hi ha un detall més fi: si totes s'equilibren, mai no se sap si la falsa pesa més o menys, i això fa perdre un cas dels 27 a cada nivell. Amb compte en surt la fórmula de Dyson (1946): \[m_{\max} = \frac{3^n - 3}{2},\] 3 amb 2 pesades, 12 amb 3, 39 amb 4.</p>
      <h3>L'estratègia com a arbre</h3>
      <p>Cada pesada reparteix les possibilitats que queden en tres grups, un per resultat, de mides tan semblants com es pugui. A la primera pesada (1 2 3 4 contra 5 6 7 8) en queden 8, 8 i 8. Si baixa l'esquerra, les sospitoses són «1, 2, 3 o 4 més pesada, o 5, 6, 7 o 8 més lleugera». La segona pesada, 1 2 5 contra 3 6 9, barreja monedes dels dos plats i n'afegeix una de bona (la 9) perquè els tres resultats en deixin 3, 3 i 2.</p>
      <h3>La balança que fa trampa</h3>
      <p>La balança de la pàgina és un <em>adversari</em>: després de cada pesada tria el resultat que deixa més possibilitats vives. Així no es pot tenir sort; només guanya una estratègia que funcioni en el pitjor cas, que és el que demana el problema.</p>
""",
        "en": r"""
      <h3>The information bound</h3>
      <p>With \(m\) coins there are \(2m\) possibilities (which coin is fake and whether it's heavier or lighter). Each weighing has 3 outcomes, so \(n\) weighings can tell apart at most \(3^n\) cases: you need \(2m \le 3^n\). For \(n = 3\), \(2m\le 27\), that is, \(m\le 13\).</p>
      <h3>Why 13 is impossible (without a reference coin)</h3>
      <p>In the first weighing you put \(k\) against \(k\). If it tips, \(2k\) possibilities are left; if it balances, \(2(13-2k)\). Both must be \(\le 3^2 = 9\): \(k\le 4\) and \(k\ge 3\). With \(k=3\) a balance leaves 14; with \(k=4\), 10. Neither fits. There's a finer point: if every weighing balances, you never learn whether the fake is heavier or lighter, which wastes one of the 27 cases at each level. Done carefully, this gives Dyson's formula (1946): \[m_{\max} = \frac{3^n - 3}{2},\] 3 with 2 weighings, 12 with 3, 39 with 4.</p>
      <h3>The strategy as a tree</h3>
      <p>Each weighing splits the remaining possibilities into three groups, one per outcome, as equal in size as possible. The first weighing (1 2 3 4 against 5 6 7 8) leaves 8, 8 and 8. If the left side goes down, the suspects are «1, 2, 3 or 4 heavier, or 5, 6, 7 or 8 lighter». The second weighing, 1 2 5 against 3 6 9, mixes coins from both pans and adds a genuine one (9) so that the three outcomes leave 3, 3 and 2.</p>
      <h3>The cheating balance</h3>
      <p>The balance on this page is an <em>adversary</em>: after each weighing it chooses the outcome that keeps the most possibilities alive. So you can't get lucky; only a strategy that works in the worst case wins, which is what the problem asks for.</p>
""",
    },
}

MES = {
    "konigsberg": [
        ("Problema de los puentes de Königsberg (Wikipedia)", "https://es.wikipedia.org/wiki/Problema_de_los_puentes_de_K%C3%B6nigsberg", "es"),
        ("Els set ponts de Königsberg (Viquipèdia)", "https://ca.wikipedia.org/wiki/Els_set_ponts_de_K%C3%B6nigsberg", "ca"),
        ("Camí eulerià (Viquipèdia)", "https://ca.wikipedia.org/wiki/Cam%C3%AD_euleri%C3%A0", "ca"),
        ("Seven Bridges of Königsberg (Wikipedia)", "https://en.wikipedia.org/wiki/Seven_Bridges_of_K%C3%B6nigsberg", "en"),
    ],
    "hanoi": [
        ("Torres de Hanói (Wikipedia)", "https://es.wikipedia.org/wiki/Torres_de_Han%C3%B3i", "es"),
        ("Torres de Hanoi (Viquipèdia)", "https://ca.wikipedia.org/wiki/Torres_de_Hanoi", "ca"),
        ("Recursivitat (Viquipèdia)", "https://ca.wikipedia.org/wiki/Recursivitat", "ca"),
        ("Tower of Hanoi (Wikipedia)", "https://en.wikipedia.org/wiki/Tower_of_Hanoi", "en"),
    ],
    "puzzle-15": [
        ("Juego del 15 (Wikipedia)", "https://es.wikipedia.org/wiki/Juego_del_15", "es"),
        ("Joc del 15 (Viquipèdia)", "https://ca.wikipedia.org/wiki/Joc_del_15", "ca"),
        ("15 puzzle (Wikipedia)", "https://en.wikipedia.org/wiki/15_puzzle", "en"),
    ],
    "lobo-cabra-col": [
        ("Acertijo del lobo, la cabra y la col (Wikipedia)", "https://es.wikipedia.org/wiki/Acertijo_del_lobo,_la_cabra_y_la_col", "es"),
        ("Alcuí de York (Viquipèdia)", "https://ca.wikipedia.org/wiki/Alcu%C3%AD_de_York", "ca"),
        ("Wolf, goat and cabbage problem (Wikipedia)", "https://en.wikipedia.org/wiki/Wolf,_goat_and_cabbage_problem", "en"),
    ],
    "jarras": [
        ("Identidad de Bézout (Wikipedia)", "https://es.wikipedia.org/wiki/Identidad_de_B%C3%A9zout", "es"),
        ("Identitat de Bézout (Viquipèdia)", "https://ca.wikipedia.org/wiki/Identitat_de_B%C3%A9zout", "ca"),
        ("Water pouring puzzle (Wikipedia)", "https://en.wikipedia.org/wiki/Water_pouring_puzzle", "en"),
    ],
    "ocho-reinas": [
        ("Problema de las ocho reinas (Wikipedia)", "https://es.wikipedia.org/wiki/Problema_de_las_ocho_reinas", "es"),
        ("Vuit reines (Viquipèdia)", "https://ca.wikipedia.org/wiki/Vuit_reines", "ca"),
        ("Eight queens puzzle (Wikipedia)", "https://en.wikipedia.org/wiki/Eight_queens_puzzle", "en"),
    ],
    "salto-caballo": [
        ("Problema del caballo (Wikipedia)", "https://es.wikipedia.org/wiki/Problema_del_caballo", "es"),
        ("Problema de la ruta del cavall (Viquipèdia)", "https://ca.wikipedia.org/wiki/Problema_de_la_ruta_del_cavall", "ca"),
        ("Knight's tour (Wikipedia)", "https://en.wikipedia.org/wiki/Knight%27s_tour", "en"),
    ],
    "doce-monedas": [
        ("Problema de las doce monedas (Wikipedia)", "https://es.wikipedia.org/wiki/Problema_de_las_doce_monedas", "es"),
        ("Problema de les dotze monedes (Viquipèdia)", "https://ca.wikipedia.org/wiki/Problema_de_les_dotze_monedes", "ca"),
        ("Balance puzzle (Wikipedia)", "https://en.wikipedia.org/wiki/Balance_puzzle", "en"),
    ],
}

CLASSE = {}
