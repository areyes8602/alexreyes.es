"""Guia comuna (jocs_guia.py) de la secció «Endevinalles», segona part: les tres cases,
els llumins, els quadrats màgics, el quadrat perdut, el viatjant, els barrets,
els mentiders, l'endevinalla d'Einstein i el cub."""

GUIA = {
    "tres-casas": {
        "es": {
            "que": "Tres casas y tres suministros (agua, luz y gas). Hay que unir cada casa con los tres sin que se crucen las líneas. Primero en una hoja plana; después en un toro, la superficie de un donut.",
            "descobriras": "Que hay dibujos imposibles en el plano y que se puede demostrar contando caras, vértices y aristas. Y que en otra superficie la respuesta cambia.",
            "mates": "Grafos planos, la fórmula de Euler V − A + C = 2, desigualdades, topología.",
            "nivell": "Desde 2.º de ESO; la demostración, desde 4.º · 15 minutos",
            "reptes": [
                ("En el plano, intenta las nueve conexiones. ¿Cuántas consigues como máximo sin cruzar?",
                 "Ocho. La novena siempre queda encerrada: la casa que falta está dentro de una región cuyo borde no toca el suministro que le falta. Se puede llegar a 8 de muchas maneras, nunca a 9."),
                ("Pasa al toro. Usa los bordes del rectángulo, que se pegan con el lado de enfrente. ¿Cuántas líneas tienen que atravesar un borde?",
                 "Basta con una. En el toro el dibujo de 8 líneas del plano se completa haciendo que la novena salga por un lado y entre por el de enfrente, como en un videojuego en el que se sale por la derecha y se aparece por la izquierda."),
                ("Cinco puntos, todos unidos con todos (10 líneas). ¿Se puede en el plano? Usa la misma cuenta que la página.",
                 "No. Con V = 5 y A = 10, Euler daría C = 7. Cada región tiene al menos 3 lados y cada línea separa dos regiones: 2 · 10 ≥ 3 · 7, es decir, 20 ≥ 21. Falso. Es K₅, el otro grafo del teorema de Kuratowski."),
            ],
            "vida": ["Un circuito electrónico se imprime en capas porque muchos esquemas no son planos: donde hay un K₃,₃ escondido, hace falta un puente o una capa más. Diseñar los chips es, en parte, resolver este acertijo.",
                     "El mismo tipo de cuenta (vértices, aristas y caras) sirve para los poliedros, los balones de fútbol y los mapas de un país dividido en provincias."],
        },
        "ca": {
            "que": "Tres cases i tres subministraments (aigua, llum i gas). Cal unir cada casa amb els tres sense que les línies es creuin. Primer en un full pla; després en un tor, la superfície d'un dònut.",
            "descobriras": "Que hi ha dibuixos impossibles en el pla i que es pot demostrar comptant cares, vèrtexs i arestes. I que en una altra superfície la resposta canvia.",
            "mates": "Grafs plans, la fórmula d'Euler V − A + C = 2, desigualtats, topologia.",
            "nivell": "Des de 2n d'ESO; la demostració, des de 4t · 15 minuts",
            "reptes": [
                ("En el pla, intenta les nou connexions. Quantes n'aconsegueixes com a màxim sense creuar?",
                 "Vuit. La novena sempre queda tancada: la casa que falta és dins d'una regió la vora de la qual no toca el subministrament que li falta. Es pot arribar a 8 de moltes maneres, mai a 9."),
                ("Passa al tor. Fes servir les vores del rectangle, que s'enganxen amb el costat del davant. Quantes línies han de travessar una vora?",
                 "N'hi ha prou amb una. Al tor el dibuix de 8 línies del pla es completa fent que la novena surti per un costat i entri pel del davant, com en un videojoc en què se surt per la dreta i s'apareix per l'esquerra."),
                ("Cinc punts, tots units amb tots (10 línies). Es pot en el pla? Fes servir el mateix compte que la pàgina.",
                 "No. Amb V = 5 i A = 10, Euler donaria C = 7. Cada regió té almenys 3 costats i cada línia separa dues regions: 2 · 10 ≥ 3 · 7, és a dir, 20 ≥ 21. Fals. És K₅, l'altre graf del teorema de Kuratowski."),
            ],
            "vida": ["Un circuit electrònic s'imprimeix en capes perquè molts esquemes no són plans: on hi ha un K₃,₃ amagat, cal un pont o una capa més. Dissenyar els xips és, en part, resoldre aquesta endevinalla.",
                     "El mateix tipus de compte (vèrtexs, arestes i cares) serveix per als poliedres, les pilotes de futbol i els mapes d'un país dividit en comarques."],
        },
        "en": {
            "que": "Three houses and three utilities (water, electricity and gas). You have to join each house to all three without the lines crossing. First on a flat sheet; then on a torus, the surface of a doughnut.",
            "descobriras": "That some drawings are impossible on the plane and that you can prove it by counting faces, vertices and edges. And that on another surface the answer changes.",
            "mates": "Planar graphs, Euler's formula V − E + F = 2, inequalities, topology.",
            "nivell": "From 2nd ESO; the proof, from 4th ESO · 15 minutes",
            "reptes": [
                ("On the plane, try all nine connections. What's the most you can manage without crossing?",
                 "Eight. The ninth is always trapped: the missing house is inside a region whose boundary doesn't touch the utility it still needs. You can reach 8 in many ways, never 9."),
                ("Switch to the torus. Use the edges of the rectangle, which are glued to the opposite side. How many lines have to cross an edge?",
                 "One is enough. On the torus, the plane's 8-line drawing is completed by letting the ninth line leave through one side and come back in through the opposite one, like a video game where you exit on the right and reappear on the left."),
                ("Five points, each joined to all the others (10 lines). Is it possible on the plane? Use the same count as the page.",
                 "No. With V = 5 and E = 10, Euler would give F = 7. Each region has at least 3 sides and each line separates two regions: 2 · 10 ≥ 3 · 7, that is, 20 ≥ 21. False. It's K₅, the other graph in Kuratowski's theorem."),
            ],
            "vida": ["Circuit boards are printed in layers because many circuits aren't planar: wherever a hidden K₃,₃ appears, you need a bridge or an extra layer. Designing chips is, in part, solving this puzzle.",
                     "The same kind of count (vertices, edges and faces) works for polyhedra, footballs and maps of a country divided into regions."],
        },
    },
    "cerillas": {
        "es": {
            "que": "Una igualdad escrita con cerillas, como las cifras de un reloj digital, que es falsa. Hay que mover una o dos cerillas para que sea cierta. Cada reto se genera al momento.",
            "descobriras": "Que las cifras de siete segmentos se transforman unas en otras con reglas fijas, y que contar cerillas ayuda a descartar caminos.",
            "mates": "Operaciones con naturales, igualdades, invariantes (el número total de cerillas no cambia).",
            "nivell": "Para todos · 5 minutos",
            "reptes": [
                ("En «Mover 1», resuelve tres retos. Antes de mover nada, cuenta las cerillas de cada lado del igual. ¿Te sirve para saber de dónde hay que quitar?",
                 "Sí. Mover una cerilla no cambia el total, pero sí el reparto. Si el lado izquierdo da más de lo que dice el derecho, suele haber que quitar en la izquierda (un 9 que pasa a 5, un + que pasa a −) y poner en la derecha."),
                ("¿Qué cifras se pueden convertir en otra moviendo una sola cerilla dentro de la propia cifra?",
                 "El 6, el 9 y el 0 se convierten entre sí (6 → 0, 6 → 9, 0 → 9…), el 2 en 3 y el 3 en 5 (y al revés). Son las que tienen el mismo número de cerillas: 6 en el primer grupo y 5 en el segundo."),
                ("En «Mover 2», busca una solución distinta de la que da «Ver la solución». ¿Es igual de válida?",
                 "Sí: la página da una solución, pero cualquiera que deje una igualdad cierta y bien escrita vale. A menudo hay dos o tres. Buscarlas todas es un buen ejercicio de cálculo mental."),
            ],
            "vida": ["Los relojes, los ascensores y las calculadoras sencillas usan pantallas de siete segmentos. Con solo siete luces se escriben las diez cifras y unas cuantas letras.",
                     "Mirar un problema por lo que no cambia (aquí, el total de cerillas) es una de las herramientas más potentes de las matemáticas."],
        },
        "ca": {
            "que": "Una igualtat escrita amb llumins, com les xifres d'un rellotge digital, que és falsa. Cal moure un o dos llumins perquè sigui certa. Cada repte es genera al moment.",
            "descobriras": "Que les xifres de set segments es transformen les unes en les altres amb regles fixes, i que comptar llumins ajuda a descartar camins.",
            "mates": "Operacions amb naturals, igualtats, invariants (el nombre total de llumins no canvia).",
            "nivell": "Per a tothom · 5 minuts",
            "reptes": [
                ("A «Moure'n 1», resol tres reptes. Abans de moure res, compta els llumins de cada costat de l'igual. Et serveix per saber d'on cal treure'n?",
                 "Sí. Moure un llumí no canvia el total, però sí el repartiment. Si el costat esquerre dona més del que diu el dret, sol caldre treure'n a l'esquerra (un 9 que passa a 5, un + que passa a −) i posar-ne a la dreta."),
                ("Quines xifres es poden convertir en una altra movent un sol llumí dins de la mateixa xifra?",
                 "El 6, el 9 i el 0 es converteixen entre ells (6 → 0, 6 → 9, 0 → 9…), el 2 en 3 i el 3 en 5 (i al revés). Són les que tenen el mateix nombre de llumins: 6 en el primer grup i 5 en el segon."),
                ("A «Moure'n 2», busca una solució diferent de la que dona «Veure la solució». És igual de vàlida?",
                 "Sí: la pàgina dona una solució, però qualsevol que deixi una igualtat certa i ben escrita val. Sovint n'hi ha dues o tres. Buscar-les totes és un bon exercici de càlcul mental."),
            ],
            "vida": ["Els rellotges, els ascensors i les calculadores senzilles fan servir pantalles de set segments. Amb només set llums s'escriuen les deu xifres i unes quantes lletres.",
                     "Mirar un problema pel que no canvia (aquí, el total de llumins) és una de les eines més potents de les matemàtiques."],
        },
        "en": {
            "que": "An equation written in matchsticks, like the digits on a digital clock, that is false. You have to move one or two matches to make it true. Each challenge is generated on the spot.",
            "descobriras": "That seven-segment digits turn into one another following fixed rules, and that counting matches helps you rule out options.",
            "mates": "Operations with whole numbers, equations, invariants (the total number of matches doesn't change).",
            "nivell": "For everyone · 5 minutes",
            "reptes": [
                ("In «Move 1», solve three challenges. Before moving anything, count the matches on each side of the equals sign. Does it tell you where to take one from?",
                 "Yes. Moving a match doesn't change the total, but it changes how it's shared out. If the left side is worth more than the right side says, you usually take from the left (a 9 becoming 5, a + becoming −) and add to the right."),
                ("Which digits can become another digit by moving a single match within the digit itself?",
                 "6, 9 and 0 turn into each other (6 → 0, 6 → 9, 0 → 9…), and 2 into 3 and 3 into 5 (and back). They're the ones with the same number of matches: 6 in the first group and 5 in the second."),
                ("In «Move 2», find a solution different from the one «See the solution» gives. Is it just as valid?",
                 "Yes: the page gives one solution, but any that leaves a true, properly written equation counts. There are often two or three. Finding them all is good mental arithmetic practice."),
            ],
            "vida": ["Clocks, lifts and simple calculators use seven-segment displays. With just seven lights you can write all ten digits and a few letters.",
                     "Looking at a problem through what doesn't change (here, the total number of matches) is one of the most powerful tools in mathematics."],
        },
    },
    "cuadrados-magicos": {
        "es": {
            "que": "Cuadrados de números en los que todas las filas, columnas y diagonales suman lo mismo. Puedes rellenar el de 3 × 3, ver cómo se construye uno de cualquier tamaño impar y mirar los de Durero y la Sagrada Família.",
            "descobriras": "Por qué la suma mágica es la que es, por qué el 5 va en el centro y un método que funciona para cualquier tamaño impar.",
            "mates": "Sumas de números consecutivos, ecuaciones, simetrías, aritmética modular (el método siamés).",
            "nivell": "Desde 1.º de ESO; las demostraciones, desde 3.º · 15 minutos",
            "reptes": [
                ("Rellena el de 3 × 3 con los números del 1 al 9. Antes, calcula cuánto tiene que sumar cada fila.",
                 "Los nueve números suman 45 y hay tres filas que no comparten números: cada una suma 45 / 3 = 15. El 5 va en el centro y los pares en las esquinas."),
                ("Mira el método siamés en 5 × 5. ¿Qué número acaba en el centro? ¿Y cuánto suma cada fila?",
                 "En el centro queda el 13, el número del medio de 1 a 25, igual que el 5 en el de 3 × 3. Cada fila suma 5 · 26 / 2 = 65."),
                ("En el de Durero, encuentra cuatro grupos de cuatro casillas que sumen 34 y que no sean filas, columnas ni diagonales.",
                 "Las cuatro esquinas (16 + 13 + 4 + 1), los cuatro del centro (10 + 11 + 6 + 7) y cada uno de los cuatro cuadrados de 2 × 2 de las esquinas (por ejemplo 16 + 3 + 5 + 10). Hay muchos más."),
            ],
            "vida": ["El cuadrado de la fachada de la Pasión de la Sagrada Família, obra de Josep Maria Subirachs, suma 33, la edad que la tradición atribuye a Jesús al morir. Se puede ir a verlo.",
                     "Los sudokus son primos de los cuadrados mágicos, y la misma idea de repartir valores para que todo cuadre se usa al diseñar experimentos (los «cuadrados latinos»)."],
        },
        "ca": {
            "que": "Quadrats de nombres en què totes les files, columnes i diagonals sumen el mateix. Pots omplir el de 3 × 3, veure com se'n construeix un de qualsevol mida senar i mirar els de Dürer i de la Sagrada Família.",
            "descobriras": "Per què la suma màgica és la que és, per què el 5 va al centre i un mètode que funciona per a qualsevol mida senar.",
            "mates": "Sumes de nombres consecutius, equacions, simetries, aritmètica modular (el mètode siamès).",
            "nivell": "Des de 1r d'ESO; les demostracions, des de 3r · 15 minuts",
            "reptes": [
                ("Omple el de 3 × 3 amb els nombres de l'1 al 9. Abans, calcula quant ha de sumar cada fila.",
                 "Els nou nombres sumen 45 i hi ha tres files que no comparteixen nombres: cadascuna suma 45 / 3 = 15. El 5 va al centre i els parells a les cantonades."),
                ("Mira el mètode siamès en 5 × 5. Quin nombre acaba al centre? I quant suma cada fila?",
                 "Al centre hi queda el 13, el nombre del mig de l'1 al 25, igual que el 5 al de 3 × 3. Cada fila suma 5 · 26 / 2 = 65."),
                ("Al de Dürer, troba quatre grups de quatre caselles que sumin 34 i que no siguin files, columnes ni diagonals.",
                 "Les quatre cantonades (16 + 13 + 4 + 1), les quatre del centre (10 + 11 + 6 + 7) i cadascun dels quatre quadrats de 2 × 2 de les cantonades (per exemple 16 + 3 + 5 + 10). N'hi ha molts més."),
            ],
            "vida": ["El quadrat de la façana de la Passió de la Sagrada Família, obra de Josep Maria Subirachs, suma 33, l'edat que la tradició atribueix a Jesús en morir. Es pot anar a veure.",
                     "Els sudokus són cosins dels quadrats màgics, i la mateixa idea de repartir valors perquè tot quadri es fa servir per dissenyar experiments (els «quadrats llatins»)."],
        },
        "en": {
            "que": "Squares of numbers in which every row, column and diagonal adds up to the same total. You can fill in the 3 × 3, watch one of any odd size being built and look at Dürer's and the Sagrada Família's.",
            "descobriras": "Why the magic sum is what it is, why 5 goes in the centre and a method that works for any odd size.",
            "mates": "Sums of consecutive numbers, equations, symmetries, modular arithmetic (the Siamese method).",
            "nivell": "From 1st ESO; the proofs, from 3rd ESO · 15 minutes",
            "reptes": [
                ("Fill in the 3 × 3 with the numbers 1 to 9. First, work out what each row must add up to.",
                 "The nine numbers add up to 45 and there are three rows that share no numbers: each adds up to 45 / 3 = 15. 5 goes in the centre and the even numbers in the corners."),
                ("Watch the Siamese method on 5 × 5. Which number ends up in the centre? And what does each row add up to?",
                 "13 ends up in the centre, the middle number from 1 to 25, just like 5 in the 3 × 3. Each row adds up to 5 · 26 / 2 = 65."),
                ("In Dürer's square, find four groups of four squares that add up to 34 and aren't rows, columns or diagonals.",
                 "The four corners (16 + 13 + 4 + 1), the four in the middle (10 + 11 + 6 + 7) and each of the four 2 × 2 corner blocks (for example 16 + 3 + 5 + 10). There are many more."),
            ],
            "vida": ["The square on the Passion façade of the Sagrada Família, by Josep Maria Subirachs, adds up to 33, the age tradition gives Jesus at his death. You can go and see it.",
                     "Sudokus are cousins of magic squares, and the same idea of arranging values so everything balances is used to design experiments (Latin squares)."],
        },
    },
    "cuadrado-perdido": {
        "es": {
            "que": "Dos triángulos hechos con las mismas piezas, pero a uno le falta un cuadradito. O un cuadrado de 64 casillas que, reordenado, parece un rectángulo de 65. ¿Dónde está el truco?",
            "descobriras": "Que la vista engaña con las pendientes, y una relación sorprendente entre los números de Fibonacci.",
            "mates": "Pendiente de una recta, áreas de triángulos y rectángulos, proporcionalidad, sucesión de Fibonacci.",
            "nivell": "Desde 2.º de ESO; Cassini, desde 4.º · 10 minutos",
            "reptes": [
                ("En el triángulo de Curry, calcula la pendiente de cada uno de los dos triángulos de colores. ¿Son iguales?",
                 "El rojo sube 3 en 8 (3/8 = 0,375) y el azul, 2 en 5 (2/5 = 0,4). Si las dos «hipotenusas» fueran una sola recta, tendrían la misma pendiente. No la tienen: la figura no es un triángulo."),
                ("Elige «64 = 65». Calcula el área del cuadrado y la del rectángulo. ¿Qué pasa con la casilla de más?",
                 "8 · 8 = 64 y 13 · 5 = 65. Las piezas no encajan del todo en la diagonal del rectángulo: queda un paralelogramo larguísimo y finísimo de área 1, que el ojo no ve. Pulsa «Dibujar la recta de verdad»."),
                ("Prueba con los tríos 2 · 3 · 5 y 5 · 8 · 13. Calcula el cuadrado del número del medio y el producto de los otros dos. ¿Qué observas?",
                 "3² = 9 y 2 · 5 = 10; 8² = 64 y 5 · 13 = 65. Siempre se diferencian en 1, una vez por arriba y otra por abajo. Es la identidad de Cassini, y por eso el truco funciona con cualquier trío seguido de Fibonacci."),
            ],
            "vida": ["Es un truco de magia de verdad: Paul Curry lo presentó en 1953 y se sigue usando. Recortarlo en cartulina es una actividad muy buena para clase.",
                     "Fiarse de un dibujo sin comprobarlo puede llevar a errores serios: por eso en matemáticas una figura ayuda a pensar, pero no demuestra."],
        },
        "ca": {
            "que": "Dos triangles fets amb les mateixes peces, però a un li falta un quadradet. O un quadrat de 64 caselles que, reordenat, sembla un rectangle de 65. On és el truc?",
            "descobriras": "Que la vista enganya amb els pendents, i una relació sorprenent entre els nombres de Fibonacci.",
            "mates": "Pendent d'una recta, àrees de triangles i rectangles, proporcionalitat, successió de Fibonacci.",
            "nivell": "Des de 2n d'ESO; Cassini, des de 4t · 10 minuts",
            "reptes": [
                ("Al triangle de Curry, calcula el pendent de cadascun dels dos triangles de colors. Són iguals?",
                 "El vermell puja 3 en 8 (3/8 = 0,375) i el blau, 2 en 5 (2/5 = 0,4). Si les dues «hipotenuses» fossin una sola recta, tindrien el mateix pendent. No el tenen: la figura no és un triangle."),
                ("Tria «64 = 65». Calcula l'àrea del quadrat i la del rectangle. Què passa amb la casella de més?",
                 "8 · 8 = 64 i 13 · 5 = 65. Les peces no encaixen del tot a la diagonal del rectangle: hi queda un paral·lelogram llarguíssim i primíssim d'àrea 1, que l'ull no veu. Prem «Dibuixar la recta de veritat»."),
                ("Prova amb els trios 2 · 3 · 5 i 5 · 8 · 13. Calcula el quadrat del nombre del mig i el producte dels altres dos. Què observes?",
                 "3² = 9 i 2 · 5 = 10; 8² = 64 i 5 · 13 = 65. Sempre es diferencien en 1, un cop per dalt i un altre per baix. És la identitat de Cassini, i per això el truc funciona amb qualsevol trio seguit de Fibonacci."),
            ],
            "vida": ["És un truc de màgia de debò: Paul Curry el va presentar el 1953 i encara es fa servir. Retallar-lo en cartolina és una activitat molt bona per a classe.",
                     "Refiar-se d'un dibuix sense comprovar-lo pot portar a errors seriosos: per això en matemàtiques una figura ajuda a pensar, però no demostra."],
        },
        "en": {
            "que": "Two triangles made from the same pieces, but one is missing a small square. Or a square of 64 cells that, rearranged, looks like a 65-cell rectangle. Where's the trick?",
            "descobriras": "That your eyes are fooled by slopes, and a surprising relation between the Fibonacci numbers.",
            "mates": "Slope of a line, areas of triangles and rectangles, proportionality, the Fibonacci sequence.",
            "nivell": "From 2nd ESO; Cassini, from 4th ESO · 10 minutes",
            "reptes": [
                ("In Curry's triangle, work out the slope of each of the two coloured triangles. Are they equal?",
                 "The red one rises 3 over 8 (3/8 = 0.375) and the blue one, 2 over 5 (2/5 = 0.4). If the two «hypotenuses» were one straight line, they'd have the same slope. They don't: the figure isn't a triangle."),
                ("Choose «64 = 65». Work out the area of the square and of the rectangle. What happens to the extra cell?",
                 "8 · 8 = 64 and 13 · 5 = 65. The pieces don't quite fit along the rectangle's diagonal: there's a very long, very thin parallelogram of area 1 that the eye can't see. Press «Draw the real line»."),
                ("Try the triples 2 · 3 · 5 and 5 · 8 · 13. Work out the square of the middle number and the product of the other two. What do you notice?",
                 "3² = 9 and 2 · 5 = 10; 8² = 64 and 5 · 13 = 65. They always differ by 1, once above and once below. That's Cassini's identity, and it's why the trick works with any three consecutive Fibonacci numbers."),
            ],
            "vida": ["It's a real magic trick: Paul Curry presented it in 1953 and it's still performed. Cutting it out of card is a very good classroom activity.",
                     "Trusting a drawing without checking it can lead to serious mistakes: that's why in mathematics a figure helps you think, but doesn't prove anything."],
        },
    },
    "viajante": {
        "es": {
            "que": "Un viajante tiene que visitar varias ciudades y volver a casa recorriendo la menor distancia posible. Pones las ciudades en el mapa y comparas tres métodos: ir siempre a la más cercana, deshacer cruces y probar todas las rutas.",
            "descobriras": "Por qué un problema tan fácil de explicar es tan difícil de resolver, y cómo se consiguen buenas rutas sin probarlas todas.",
            "mates": "Combinatoria (factoriales), distancias, algoritmos aproximados, crecimiento exponencial.",
            "nivell": "Desde 3.º de ESO · 15 minutos",
            "reptes": [
                ("Pon 8 ciudades al azar y compara la ruta del vecino más cercano con la mejor. ¿Cuánto más larga es?",
                 "Suele ser entre un 10 % y un 25 % más larga. El vecino más cercano empieza bien, pero al final le quedan ciudades lejanas y tiene que dar vueltas largas para recogerlas."),
                ("Dibuja una ruta que se cruce y aplica «Deshacer cruces». ¿Por qué una ruta con un cruce nunca es la mejor?",
                 "Si dos tramos AB y CD se cruzan, cambiarlos por AC y BD (o AD y BC) da una ruta más corta: en los dos triángulos que se forman, un lado es más corto que la suma de los otros dos (desigualdad triangular)."),
                ("¿Cuántas rutas distintas hay con 10 ciudades? ¿Y con 20? ¿Por qué el botón de probarlas todas solo deja pocas ciudades?",
                 "Con n ciudades hay (n − 1)!/2 rutas: 9!/2 = 181 440 con 10 y 19!/2 ≈ 6 · 10¹⁶ con 20. A mil millones por segundo, las de 20 tardarían casi dos años."),
            ],
            "vida": ["Las empresas de reparto, los autobuses escolares y los robots que taladran placas resuelven cada día versiones de este problema. Ahorrar un 5 % de kilómetros es mucho dinero y mucho combustible.",
                     "También sale en lugares inesperados: ordenar las piezas del ADN o planificar las observaciones de un telescopio."],
        },
        "ca": {
            "que": "Un viatjant ha de visitar diverses ciutats i tornar a casa recorrent la distància més curta possible. Poses les ciutats al mapa i compares tres mètodes: anar sempre a la més propera, desfer encreuaments i provar totes les rutes.",
            "descobriras": "Per què un problema tan fàcil d'explicar és tan difícil de resoldre, i com s'aconsegueixen bones rutes sense provar-les totes.",
            "mates": "Combinatòria (factorials), distàncies, algorismes aproximats, creixement exponencial.",
            "nivell": "Des de 3r d'ESO · 15 minuts",
            "reptes": [
                ("Posa 8 ciutats a l'atzar i compara la ruta del veí més proper amb la millor. Quant més llarga és?",
                 "Sol ser entre un 10 % i un 25 % més llarga. El veí més proper comença bé, però al final li queden ciutats llunyanes i ha de fer marrades llargues per recollir-les."),
                ("Dibuixa una ruta que es creuï i aplica «Desfer encreuaments». Per què una ruta amb un encreuament mai no és la millor?",
                 "Si dos trams AB i CD es creuen, canviar-los per AC i BD (o AD i BC) dona una ruta més curta: en els dos triangles que es formen, un costat és més curt que la suma dels altres dos (desigualtat triangular)."),
                ("Quantes rutes diferents hi ha amb 10 ciutats? I amb 20? Per què el botó de provar-les totes només deixa poques ciutats?",
                 "Amb n ciutats hi ha (n − 1)!/2 rutes: 9!/2 = 181 440 amb 10 i 19!/2 ≈ 6 · 10¹⁶ amb 20. A mil milions per segon, les de 20 trigarien gairebé dos anys."),
            ],
            "vida": ["Les empreses de repartiment, els autobusos escolars i els robots que trepen plaques resolen cada dia versions d'aquest problema. Estalviar un 5 % de quilòmetres són molts diners i molt de combustible.",
                     "També surt en llocs inesperats: ordenar les peces de l'ADN o planificar les observacions d'un telescopi."],
        },
        "en": {
            "que": "A salesman has to visit several cities and return home covering the shortest possible distance. You place the cities on the map and compare three methods: always go to the nearest, undo crossings and try every route.",
            "descobriras": "Why a problem that's so easy to explain is so hard to solve, and how good routes are found without trying them all.",
            "mates": "Combinatorics (factorials), distances, approximation algorithms, exponential growth.",
            "nivell": "From 3rd ESO · 15 minutes",
            "reptes": [
                ("Place 8 random cities and compare the nearest-neighbour route with the best one. How much longer is it?",
                 "Usually between 10 % and 25 % longer. Nearest neighbour starts well, but at the end it's left with distant cities and has to make long detours to collect them."),
                ("Draw a route that crosses itself and apply «Undo crossings». Why is a route with a crossing never the best?",
                 "If two legs AB and CD cross, swapping them for AC and BD (or AD and BC) gives a shorter route: in each of the two triangles formed, one side is shorter than the sum of the other two (the triangle inequality)."),
                ("How many different routes are there with 10 cities? And with 20? Why does the try-them-all button only allow a few cities?",
                 "With n cities there are (n − 1)!/2 routes: 9!/2 = 181 440 with 10 and 19!/2 ≈ 6 · 10¹⁶ with 20. At a billion per second, the 20-city ones would take almost two years."),
            ],
            "vida": ["Delivery companies, school buses and robots drilling circuit boards solve versions of this problem every day. Saving 5 % of the distance means a lot of money and a lot of fuel.",
                     "It also turns up in unexpected places: putting pieces of DNA in order or scheduling a telescope's observations."],
        },
    },
    "sombreros": {
        "es": {
            "que": "Una fila de personas con un sombrero blanco o negro. Cada una ve los de delante pero no el suyo. Empezando por la última, cada una dice un color. Si acierta el suyo, se salva. Antes pueden ponerse de acuerdo en una estrategia.",
            "descobriras": "Que una sola respuesta bien pensada (la paridad) salva a todas menos a una, cuando al azar se salvaría la mitad.",
            "mates": "Paridad (par e impar), aritmética modular, probabilidad y frecuencia relativa.",
            "nivell": "Desde 2.º de ESO; con más colores, desde 4.º · 10 minutos",
            "reptes": [
                ("Con 10 personas y la estrategia «Al azar», pulsa «Probar 10.000 filas». ¿Cuántas se salvan de media?",
                 "Unas 5: cada una acierta con probabilidad 1/2, y la media de 10 es 10 · 1/2 = 5. Las 10 000 filas lo confirman con muy poco margen."),
                ("Cambia a «Paridad» y repite. ¿Cuántas se salvan de media? ¿Quién es la única que se juega la suerte?",
                 "Unas 9,5: las nueve primeras en hablar después de la última aciertan siempre, y la última, la que da la señal, acierta la mitad de las veces. 9 + 1/2 = 9,5."),
                ("Imagina sombreros de tres colores (0, 1 y 2). ¿Qué tendría que decir la última persona?",
                 "La suma de los colores que ve, con el resto de dividir entre 3. Cada una de las demás calcula la suma de lo que ve más lo que han dicho las de detrás, y lo que falta para cuadrar con la señal es su color."),
            ],
            "vida": ["Es la idea del bit de paridad que llevan muchos datos digitales: un bit extra que dice si el número de unos es par o impar. Si llega cambiado, se sabe que hubo un error.",
                     "Las letras de control del DNI, los códigos de barras y los IBAN usan la misma idea con restos de dividir: un dato que resume a los demás."],
        },
        "ca": {
            "que": "Una filera de persones amb un barret blanc o negre. Cadascuna veu els del davant però no el seu. Començant per l'última, cadascuna diu un color. Si encerta el seu, se salva. Abans es poden posar d'acord en una estratègia.",
            "descobriras": "Que una sola resposta ben pensada (la paritat) les salva totes menys una, quan a l'atzar se'n salvaria la meitat.",
            "mates": "Paritat (parell i senar), aritmètica modular, probabilitat i freqüència relativa.",
            "nivell": "Des de 2n d'ESO; amb més colors, des de 4t · 10 minuts",
            "reptes": [
                ("Amb 10 persones i l'estratègia «A l'atzar», prem «Provar 10.000 fileres». Quantes se'n salven de mitjana?",
                 "Unes 5: cadascuna encerta amb probabilitat 1/2, i la mitjana de 10 és 10 · 1/2 = 5. Les 10 000 fileres ho confirmen amb molt poc marge."),
                ("Canvia a «Paritat» i repeteix. Quantes se'n salven de mitjana? Qui és l'única que es juga la sort?",
                 "Unes 9,5: les nou que parlen després de l'última encerten sempre, i l'última, la que dona el senyal, encerta la meitat de les vegades. 9 + 1/2 = 9,5."),
                ("Imagina barrets de tres colors (0, 1 i 2). Què hauria de dir l'última persona?",
                 "La suma dels colors que veu, amb el residu de dividir entre 3. Cadascuna de les altres calcula la suma del que veu més el que han dit les del darrere, i el que falta per quadrar amb el senyal és el seu color."),
            ],
            "vida": ["És la idea del bit de paritat que porten moltes dades digitals: un bit extra que diu si el nombre d'uns és parell o senar. Si arriba canviat, se sap que hi ha hagut un error.",
                     "Les lletres de control del DNI, els codis de barres i els IBAN fan servir la mateixa idea amb residus: una dada que resumeix les altres."],
        },
        "en": {
            "que": "A line of people, each wearing a white or black hat. Each can see the hats in front but not their own. Starting from the back, each says a colour. If they get their own right, they're saved. They can agree on a strategy beforehand.",
            "descobriras": "That a single well-chosen answer (parity) saves everyone but one, when guessing would save only half.",
            "mates": "Parity (odd and even), modular arithmetic, probability and relative frequency.",
            "nivell": "From 2nd ESO; with more colours, from 4th ESO · 10 minutes",
            "reptes": [
                ("With 10 people and the «Random» strategy, press «Try 10,000 lines». How many are saved on average?",
                 "About 5: each is right with probability 1/2, and the mean for 10 is 10 · 1/2 = 5. The 10 000 lines confirm it with a very small margin."),
                ("Switch to «Parity» and repeat. How many are saved on average? Who is the only one relying on luck?",
                 "About 9.5: the nine who speak after the last person are always right, and the last person, who gives the signal, is right half the time. 9 + 1/2 = 9.5."),
                ("Imagine hats in three colours (0, 1 and 2). What should the last person say?",
                 "The sum of the colours they see, taking the remainder on division by 3. Each of the others adds up what they see plus what those behind have said, and whatever is missing to match the signal is their colour."),
            ],
            "vida": ["It's the idea behind the parity bit carried by a lot of digital data: one extra bit that says whether the number of ones is odd or even. If it arrives changed, you know there was an error.",
                     "Check letters on ID cards, barcodes and IBANs use the same idea with remainders: one piece of data that summarises the others."],
        },
    },
    "mentirosos": {
        "es": {
            "que": "Dos tipos de personajes: los que siempre dicen la verdad y los que siempre mienten. En las puertas, una sola pregunta tiene que bastar para elegir la buena. En la isla, hay que averiguar quién es quién a partir de lo que dicen.",
            "descobriras": "Cómo razonar por casos y descartar los que llevan a una contradicción, y cómo una pregunta bien construida «anula» una mentira.",
            "mates": "Lógica: proposiciones, negación, razonamiento por casos y por reducción al absurdo.",
            "nivell": "Desde 1.º de ESO · 10 minutos",
            "reptes": [
                ("En las puertas, encuentra una pregunta que funcione hables con quien hables. ¿Qué puerta abres después?",
                 "«¿Qué puerta me diría tu compañero que es la buena?». Los dos señalan la mala: la verdad pasa una vez por el mentiroso y sale invertida. Se abre la otra."),
                ("¿Por qué «¿Eres el que dice la verdad?» no sirve para nada?",
                 "Porque los dos dicen que sí: el veraz porque es verdad y el mentiroso porque miente. Una pregunta solo da información si las dos respuestas posibles distinguen algo."),
                ("En la isla, A dice: «Los dos somos mentirosos». ¿Qué son A y B?",
                 "Si A dijera la verdad, sería mentiroso: contradicción. Así que A miente y su frase es falsa: no son los dos mentirosos. Como A sí lo es, B dice la verdad."),
            ],
            "vida": ["Los circuitos de un ordenador hacen exactamente esto: combinan verdaderos y falsos con «y», «o» y «no». Una puerta lógica NO es el mentiroso de la isla.",
                     "Razonar por casos y descartar los imposibles es lo que hace un buen detective, un médico al diagnosticar o un juez al valorar testimonios contradictorios."],
        },
        "ca": {
            "que": "Dos tipus de personatges: els que sempre diuen la veritat i els que sempre menteixen. A les portes, una sola pregunta ha de bastar per triar la bona. A l'illa, cal esbrinar qui és qui a partir del que diuen.",
            "descobriras": "Com raonar per casos i descartar els que porten a una contradicció, i com una pregunta ben construïda «anul·la» una mentida.",
            "mates": "Lògica: proposicions, negació, raonament per casos i per reducció a l'absurd.",
            "nivell": "Des de 1r d'ESO · 10 minuts",
            "reptes": [
                ("A les portes, troba una pregunta que funcioni parlis amb qui parlis. Quina porta obres després?",
                 "«Quina porta em diria el teu company que és la bona?». Tots dos assenyalen la dolenta: la veritat passa un cop pel mentider i surt invertida. S'obre l'altra."),
                ("Per què «Ets el que diu la veritat?» no serveix de res?",
                 "Perquè tots dos diuen que sí: el veraç perquè és veritat i el mentider perquè menteix. Una pregunta només dona informació si les dues respostes possibles distingeixen alguna cosa."),
                ("A l'illa, A diu: «Tots dos som mentiders». Què són A i B?",
                 "Si A digués la veritat, seria mentider: contradicció. Així que A menteix i la seva frase és falsa: no són tots dos mentiders. Com que A sí que ho és, B diu la veritat."),
            ],
            "vida": ["Els circuits d'un ordinador fan exactament això: combinen vertaders i falsos amb «i», «o» i «no». Una porta lògica NO és el mentider de l'illa.",
                     "Raonar per casos i descartar els impossibles és el que fa un bon detectiu, un metge en diagnosticar o un jutge en valorar testimonis contradictoris."],
        },
        "en": {
            "que": "Two kinds of characters: those who always tell the truth and those who always lie. At the doors, a single question has to be enough to pick the right one. On the island, you have to work out who's who from what they say.",
            "descobriras": "How to reason by cases and rule out the ones that lead to a contradiction, and how a well-built question «cancels out» a lie.",
            "mates": "Logic: statements, negation, reasoning by cases and by contradiction.",
            "nivell": "From 1st ESO · 10 minutes",
            "reptes": [
                ("At the doors, find a question that works whoever you ask. Which door do you open afterwards?",
                 "«Which door would your companion say is the right one?». Both point to the wrong one: the truth passes once through the liar and comes out reversed. Open the other one."),
                ("Why is «Are you the one who tells the truth?» useless?",
                 "Because both say yes: the truth-teller because it's true and the liar because he lies. A question only gives information if its two possible answers tell something apart."),
                ("On the island, A says: «We are both liars». What are A and B?",
                 "If A were telling the truth, A would be a liar: a contradiction. So A is lying and the statement is false: they aren't both liars. Since A is one, B tells the truth."),
            ],
            "vida": ["A computer's circuits do exactly this: they combine true and false with «and», «or» and «not». A NOT gate is the island's liar.",
                     "Reasoning by cases and ruling out the impossible ones is what a good detective does, or a doctor making a diagnosis, or a judge weighing conflicting evidence."],
        },
    },
    "einstein": {
        "es": {
            "que": "Unas casas en fila, cada una con su color, su dueño, su mascota… y una lista de pistas. Hay que deducir qué va en cada casa. Cada reto se genera al momento y tiene una única solución.",
            "descobriras": "A ordenar la información en una tabla, a anotar lo seguro y lo imposible, y a encadenar deducciones.",
            "mates": "Lógica, razonamiento por eliminación, tablas de doble entrada, combinatoria.",
            "nivell": "3 casas para todos; 5 casas, desde 3.º de ESO · 15 minutos",
            "reptes": [
                ("Resuelve un reto de 3 casas sin usar «Pista». ¿Qué pista has usado primero? ¿Por qué esa?",
                 "Las que dicen directamente una posición («en la casa del medio…», «en la primera…») o las que dejan fuera un extremo («justo a la izquierda de…»). Dan certezas desde el principio; las demás se apoyan en ellas."),
                ("Con 4 casas, cuando una pista dice «A vive justo a la izquierda de B», ¿qué casillas puedes tachar ya?",
                 "A no puede estar en la última casa y B no puede estar en la primera. Si además sabes dónde no está B, también sabes dónde no está A, y al revés."),
                ("Con 5 casas y 5 características, ¿cuántas tablas posibles hay? ¿Por qué no se puede resolver probando?",
                 "Cada característica se reparte de 5! = 120 maneras, así que hay 120⁵ ≈ 2,5 · 10¹⁰ combinaciones. Ni en una vida se prueban a mano: hay que deducir."),
            ],
            "vida": ["Un horario de exámenes, los turnos de un equipo o el reparto de aulas son acertijos de este tipo, con muchas más pistas. Los ordenadores los resuelven con la misma lógica, solo que más rápido.",
                     "Este acertijo es un buen ejemplo de bulo: no hay ninguna prueba de que lo inventara Einstein ni de que solo el 2 % de la gente sepa resolverlo."],
        },
        "ca": {
            "que": "Unes cases en filera, cadascuna amb el seu color, el seu propietari, la seva mascota… i una llista de pistes. Cal deduir què va a cada casa. Cada repte es genera al moment i té una única solució.",
            "descobriras": "A ordenar la informació en una taula, a anotar el que és segur i el que és impossible, i a encadenar deduccions.",
            "mates": "Lògica, raonament per eliminació, taules de doble entrada, combinatòria.",
            "nivell": "3 cases per a tothom; 5 cases, des de 3r d'ESO · 15 minuts",
            "reptes": [
                ("Resol un repte de 3 cases sense fer servir «Pista». Quina pista has fet servir primer? Per què aquesta?",
                 "Les que diuen directament una posició («a la casa del mig…», «a la primera…») o les que deixen fora un extrem («just a l'esquerra de…»). Donen certeses des del principi; les altres s'hi recolzen."),
                ("Amb 4 cases, quan una pista diu «A viu just a l'esquerra de B», quines caselles ja pots ratllar?",
                 "A no pot ser a l'última casa i B no pot ser a la primera. Si a més saps on no és B, també saps on no és A, i al revés."),
                ("Amb 5 cases i 5 característiques, quantes taules possibles hi ha? Per què no es pot resoldre provant?",
                 "Cada característica es reparteix de 5! = 120 maneres, així que hi ha 120⁵ ≈ 2,5 · 10¹⁰ combinacions. Ni en una vida es proven a mà: cal deduir."),
            ],
            "vida": ["Un horari d'exàmens, els torns d'un equip o el repartiment d'aules són endevinalles d'aquest tipus, amb moltes més pistes. Els ordinadors les resolen amb la mateixa lògica, només que més de pressa.",
                     "Aquesta endevinalla és un bon exemple de falsa notícia: no hi ha cap prova que la inventés Einstein ni que només el 2 % de la gent la sàpiga resoldre."],
        },
        "en": {
            "que": "Some houses in a row, each with its colour, owner, pet… and a list of clues. You have to deduce what goes in each house. Each challenge is generated on the spot and has a unique solution.",
            "descobriras": "How to organise information in a grid, mark what's certain and what's impossible, and chain deductions together.",
            "mates": "Logic, reasoning by elimination, two-way tables, combinatorics.",
            "nivell": "3 houses for everyone; 5 houses, from 3rd ESO · 15 minutes",
            "reptes": [
                ("Solve a 3-house challenge without using «Hint». Which clue did you use first? Why that one?",
                 "The ones that state a position directly («in the middle house…», «in the first…») or that rule out an end («immediately to the left of…»). They give certainties from the start; the others build on them."),
                ("With 4 houses, when a clue says «A lives immediately to the left of B», which cells can you cross out straight away?",
                 "A can't be in the last house and B can't be in the first. If you also know where B isn't, you know where A isn't, and vice versa."),
                ("With 5 houses and 5 attributes, how many possible grids are there? Why can't you solve it by trial?",
                 "Each attribute can be arranged in 5! = 120 ways, so there are 120⁵ ≈ 2.5 · 10¹⁰ combinations. You couldn't try them by hand in a lifetime: you have to deduce."),
            ],
            "vida": ["An exam timetable, team rotas or room allocation are puzzles of this kind, with many more clues. Computers solve them with the same logic, just faster.",
                     "This puzzle is a nice example of a myth: there's no evidence that Einstein invented it or that only 2 % of people can solve it."],
        },
    },
    "cubo": {
        "es": {
            "que": "Un cubo de 3 × 3 (o de 2 × 2) cuyas caras giran. Lo mezclas y lo intentas resolver. Abajo puedes escribir una secuencia de giros y ver cuántas veces hay que repetirla para volver al principio.",
            "descobriras": "Que los giros del cubo forman un grupo: cualquier secuencia, repetida bastantes veces, deshace lo que hace. Y cuántas posiciones tiene de verdad.",
            "mates": "Combinatoria (factoriales y potencias), permutaciones, el orden de un movimiento, la idea de grupo.",
            "nivell": "Desde 3.º de ESO; los grupos, desde BTL · 15 minutos",
            "reptes": [
                ("En «Repetir una secuencia», prueba R, después R U y después R U R′ U′. ¿Cuántas repeticiones necesita cada una?",
                 "R necesita 4 (un giro de cuarto de vuelta), R U necesita 105 y R U R′ U′, solo 6. Secuencias parecidas pueden tener órdenes muy distintos."),
                ("¿Por qué cualquier secuencia, repetida, acaba volviendo al cubo resuelto?",
                 "El cubo tiene un número finito de posiciones y cada secuencia se puede deshacer. Al repetirla, alguna posición se repite; deshaciendo hacia atrás, la primera que se repite es la de partida."),
                ("El 2 × 2 tiene 3 674 160 posiciones. ¿De dónde sale ese número?",
                 "Se fija una esquina para no contar giros de todo el cubo. Las otras 7 esquinas se pueden colocar de 7! maneras y orientar de 3⁶ (la última orientación queda decidida por las demás): 7! · 3⁶ = 5040 · 729 = 3 674 160."),
            ],
            "vida": ["La teoría de grupos que explica el cubo es la misma que describe las simetrías de los cristales, las partículas de la física y los códigos que corrigen errores en las comunicaciones.",
                     "Los métodos para resolverlo a mano son algoritmos: secuencias cortas que mueven solo unas pocas piezas y dejan el resto como estaba. Aprender uno es aprender a programar sin ordenador."],
        },
        "ca": {
            "que": "Un cub de 3 × 3 (o de 2 × 2) les cares del qual giren. El barreges i intentes resoldre'l. A baix pots escriure una seqüència de girs i veure quantes vegades cal repetir-la per tornar al principi.",
            "descobriras": "Que els girs del cub formen un grup: qualsevol seqüència, repetida prou vegades, desfà el que fa. I quantes posicions té de veritat.",
            "mates": "Combinatòria (factorials i potències), permutacions, l'ordre d'un moviment, la idea de grup.",
            "nivell": "Des de 3r d'ESO; els grups, des de BTL · 15 minuts",
            "reptes": [
                ("A «Repetir una seqüència», prova R, després R U i després R U R′ U′. Quantes repeticions necessita cadascuna?",
                 "R en necessita 4 (un gir de quart de volta), R U en necessita 105 i R U R′ U′, només 6. Seqüències semblants poden tenir ordres molt diferents."),
                ("Per què qualsevol seqüència, repetida, acaba tornant al cub resolt?",
                 "El cub té un nombre finit de posicions i cada seqüència es pot desfer. En repetir-la, alguna posició es repeteix; desfent cap enrere, la primera que es repeteix és la de partida."),
                ("El 2 × 2 té 3 674 160 posicions. D'on surt aquest nombre?",
                 "Es fixa una cantonada per no comptar girs de tot el cub. Les altres 7 cantonades es poden col·locar de 7! maneres i orientar de 3⁶ (l'última orientació queda decidida per les altres): 7! · 3⁶ = 5040 · 729 = 3 674 160."),
            ],
            "vida": ["La teoria de grups que explica el cub és la mateixa que descriu les simetries dels cristalls, les partícules de la física i els codis que corregeixen errors en les comunicacions.",
                     "Els mètodes per resoldre'l a mà són algorismes: seqüències curtes que mouen només unes poques peces i deixen la resta com estava. Aprendre'n un és aprendre a programar sense ordinador."],
        },
        "en": {
            "que": "A 3 × 3 (or 2 × 2) cube whose faces turn. You scramble it and try to solve it. Below you can type a sequence of turns and see how many times it has to be repeated to get back to the start.",
            "descobriras": "That the cube's turns form a group: any sequence, repeated often enough, undoes itself. And how many positions it really has.",
            "mates": "Combinatorics (factorials and powers), permutations, the order of a move, the idea of a group.",
            "nivell": "From 3rd ESO; groups, from BTL · 15 minutes",
            "reptes": [
                ("In «Repeat a sequence», try R, then R U and then R U R′ U′. How many repetitions does each one need?",
                 "R needs 4 (a quarter turn), R U needs 105 and R U R′ U′ only 6. Similar-looking sequences can have very different orders."),
                ("Why does any sequence, repeated, eventually bring the cube back to solved?",
                 "The cube has a finite number of positions and every sequence can be undone. Repeating it, some position must come up twice; undoing backwards, the first one to repeat is the starting one."),
                ("The 2 × 2 has 3 674 160 positions. Where does that number come from?",
                 "Fix one corner so that turns of the whole cube aren't counted. The other 7 corners can be placed in 7! ways and oriented in 3⁶ (the last orientation is fixed by the others): 7! · 3⁶ = 5040 · 729 = 3 674 160."),
            ],
            "vida": ["The group theory that explains the cube is the same that describes the symmetries of crystals, the particles of physics and the error-correcting codes used in communications.",
                     "Methods for solving it by hand are algorithms: short sequences that move only a few pieces and leave the rest as it was. Learning one is learning to program without a computer."],
        },
    },
}

FONS = {
    "cerillas": {
        "es": r"""
      <h3>Las cifras como conjuntos de segmentos</h3>
      <p>Una cifra de siete segmentos es un subconjunto de las siete posiciones \(\{a,b,c,d,e,f,g\}\) (arriba, arriba a la derecha, abajo a la derecha, abajo, abajo a la izquierda, arriba a la izquierda y centro). Las diez cifras gastan 6, 2, 5, 5, 4, 5, 6, 3, 7 y 6 cerillas (del 0 al 9). De los \(2^7 = 128\) subconjuntos posibles, solo diez son cifras: por eso casi cualquier cambio deja algo que no se puede leer.</p>
      <h3>El invariante y los tres tipos de jugada</h3>
      <p>Mover una cerilla conserva el total \(N\) de la igualdad. Hay tres formas de hacerlo: dentro de una misma cifra (pasa a otra con el mismo número de cerillas: \(6 \leftrightarrow 0 \leftrightarrow 9\), \(2 \leftrightarrow 3 \leftrightarrow 5\)); quitando de un sitio (\(8\to 0, 6, 9\); \(9\to 3, 5\); \(7\to 1\); \(+\to -\)) y poniendo en otro (las mismas flechas al revés). Una jugada válida es una pareja «quitar en un sitio, poner en otro» o un cambio dentro de un sitio, así que las posibilidades son pocas y se pueden recorrer todas.</p>
      <h3>Buscar como un ordenador</h3>
      <p>Si una igualdad tiene \(k\) símbolos, hay como mucho \(k\) cambios internos y \(k(k-1)\) parejas quitar-poner, cada una con muy pocas opciones: unas decenas de igualdades candidatas, que se comprueban con una cuenta. Es una búsqueda exhaustiva en un grafo cuyos vértices son las igualdades escritas con \(N\) cerillas y cuyas aristas son las jugadas. Con dos cerillas el número de candidatas crece aproximadamente con el cuadrado, pero sigue siendo pequeño: así genera y resuelve la página los retos.</p>
""",
        "ca": r"""
      <h3>Les xifres com a conjunts de segments</h3>
      <p>Una xifra de set segments és un subconjunt de les set posicions \(\{a,b,c,d,e,f,g\}\) (dalt, dalt a la dreta, baix a la dreta, baix, baix a l'esquerra, dalt a l'esquerra i centre). Les deu xifres gasten 6, 2, 5, 5, 4, 5, 6, 3, 7 i 6 llumins (del 0 al 9). Dels \(2^7 = 128\) subconjunts possibles, només deu són xifres: per això gairebé qualsevol canvi deixa una cosa que no es pot llegir.</p>
      <h3>L'invariant i els tres tipus de jugada</h3>
      <p>Moure un llumí conserva el total \(N\) de la igualtat. Hi ha tres maneres de fer-ho: dins d'una mateixa xifra (passa a una altra amb el mateix nombre de llumins: \(6 \leftrightarrow 0 \leftrightarrow 9\), \(2 \leftrightarrow 3 \leftrightarrow 5\)); traient d'un lloc (\(8\to 0, 6, 9\); \(9\to 3, 5\); \(7\to 1\); \(+\to -\)) i posant en un altre (les mateixes fletxes al revés). Una jugada vàlida és una parella «treure d'un lloc, posar en un altre» o un canvi dins d'un lloc, així que les possibilitats són poques i es poden recórrer totes.</p>
      <h3>Buscar com un ordinador</h3>
      <p>Si una igualtat té \(k\) símbols, hi ha com a molt \(k\) canvis interns i \(k(k-1)\) parelles treure-posar, cadascuna amb molt poques opcions: unes desenes d'igualtats candidates, que es comproven amb un càlcul. És una cerca exhaustiva en un graf els vèrtexs del qual són les igualtats escrites amb \(N\) llumins i les arestes, les jugades. Amb dos llumins el nombre de candidates creix aproximadament amb el quadrat, però continua sent petit: així genera i resol la pàgina els reptes.</p>
""",
        "en": r"""
      <h3>Digits as sets of segments</h3>
      <p>A seven-segment digit is a subset of the seven positions \(\{a,b,c,d,e,f,g\}\) (top, top right, bottom right, bottom, bottom left, top left and middle). The ten digits use 6, 2, 5, 5, 4, 5, 6, 3, 7 and 6 matches (from 0 to 9). Of the \(2^7 = 128\) possible subsets only ten are digits: that is why almost any change leaves something unreadable.</p>
      <h3>The invariant and the three kinds of move</h3>
      <p>Moving a match keeps the total \(N\) in the equation the same. There are three ways to do it: within a single digit (it becomes another with the same number of matches: \(6 \leftrightarrow 0 \leftrightarrow 9\), \(2 \leftrightarrow 3 \leftrightarrow 5\)); taking from one place (\(8\to 0, 6, 9\); \(9\to 3, 5\); \(7\to 1\); \(+\to -\)) and adding to another (the same arrows reversed). A valid move is either a «take here, add there» pair or a change within one place, so there are few possibilities and you can go through them all.</p>
      <h3>Searching like a computer</h3>
      <p>If an equation has \(k\) symbols, there are at most \(k\) internal changes and \(k(k-1)\) take-and-add pairs, each with very few options: a few dozen candidate equations, each checked with one calculation. It is an exhaustive search in a graph whose vertices are the equations written with \(N\) matches and whose edges are the moves. With two matches the number of candidates grows roughly with the square, but it stays small: that is how the page generates and solves its challenges.</p>
""",
    },
    "tres-casas": {
        "es": r"""
      <h3>La fórmula de Euler para grafos planos</h3>
      <p>Si un grafo conexo con \(V\) vértices y \(A\) aristas se dibuja en el plano sin cruces, divide el plano en \(C\) regiones (contando la de fuera), y \[V - A + C = 2.\] Se demuestra por inducción en las aristas: un árbol tiene \(A = V-1\) y \(C = 1\); cada arista nueva que cierra un ciclo parte una región en dos y suma 1 a \(A\) y 1 a \(C\).</p>
      <h3>K₃,₃ no es plano</h3>
      <p>Para \(K_{3,3}\), \(V = 6\) y \(A = 9\), así que \(C = 5\). Cada región está rodeada por un ciclo, y en \(K_{3,3}\) los ciclos alternan casas y suministros, así que tienen longitud par: al menos 4. Contando aristas por los bordes de las regiones, cada arista se cuenta dos veces: \[2A \ge 4C \;\Rightarrow\; 18 \ge 20,\] que es falso. No hay dibujo plano.</p>
      <h3>K₅ tampoco</h3>
      <p>Con \(V=5\), \(A=10\): \(C=7\), y cada región tiene al menos 3 lados: \(2\cdot 10 \ge 3\cdot 7\), \(20\ge 21\), falso. En general, un grafo plano simple con \(V\ge 3\) cumple \(A \le 3V-6\), y si no tiene triángulos, \(A\le 2V-4\).</p>
      <h3>Kuratowski y el toro</h3>
      <p>Kuratowski (1930): un grafo es plano si y solo si no contiene una subdivisión de \(K_5\) ni de \(K_{3,3}\). En una superficie con \(g\) asas la fórmula pasa a ser \(V - A + C = 2 - 2g\). En el toro (\(g=1\)) da \(C = 3\) para \(K_{3,3}\), y \(18 \ge 12\) no impide nada: ahí sí se puede.</p>
""",
        "ca": r"""
      <h3>La fórmula d'Euler per a grafs plans</h3>
      <p>Si un graf connex amb \(V\) vèrtexs i \(A\) arestes es dibuixa en el pla sense encreuaments, divideix el pla en \(C\) regions (comptant la de fora), i \[V - A + C = 2.\] Es demostra per inducció en les arestes: un arbre té \(A = V-1\) i \(C = 1\); cada aresta nova que tanca un cicle parteix una regió en dues i suma 1 a \(A\) i 1 a \(C\).</p>
      <h3>K₃,₃ no és pla</h3>
      <p>Per a \(K_{3,3}\), \(V = 6\) i \(A = 9\), així que \(C = 5\). Cada regió està envoltada per un cicle, i a \(K_{3,3}\) els cicles alternen cases i subministraments, així que tenen longitud parella: almenys 4. Comptant arestes per les vores de les regions, cada aresta es compta dues vegades: \[2A \ge 4C \;\Rightarrow\; 18 \ge 20,\] que és fals. No hi ha dibuix pla.</p>
      <h3>K₅ tampoc</h3>
      <p>Amb \(V=5\), \(A=10\): \(C=7\), i cada regió té almenys 3 costats: \(2\cdot 10 \ge 3\cdot 7\), \(20\ge 21\), fals. En general, un graf pla simple amb \(V\ge 3\) compleix \(A \le 3V-6\), i si no té triangles, \(A\le 2V-4\).</p>
      <h3>Kuratowski i el tor</h3>
      <p>Kuratowski (1930): un graf és pla si i només si no conté una subdivisió de \(K_5\) ni de \(K_{3,3}\). En una superfície amb \(g\) nanses la fórmula passa a ser \(V - A + C = 2 - 2g\). Al tor (\(g=1\)) dona \(C = 3\) per a \(K_{3,3}\), i \(18 \ge 12\) no impedeix res: allà sí que es pot.</p>
""",
        "en": r"""
      <h3>Euler's formula for planar graphs</h3>
      <p>If a connected graph with \(V\) vertices and \(E\) edges is drawn on the plane without crossings, it divides the plane into \(F\) regions (counting the outside one), and \[V - E + F = 2.\] It's proved by induction on the edges: a tree has \(E = V-1\) and \(F = 1\); each new edge that closes a cycle splits a region in two, adding 1 to \(E\) and 1 to \(F\).</p>
      <h3>K₃,₃ isn't planar</h3>
      <p>For \(K_{3,3}\), \(V = 6\) and \(E = 9\), so \(F = 5\). Each region is bounded by a cycle, and in \(K_{3,3}\) cycles alternate houses and utilities, so they have even length: at least 4. Counting edges around the region boundaries, each edge is counted twice: \[2E \ge 4F \;\Rightarrow\; 18 \ge 20,\] which is false. There's no planar drawing.</p>
      <h3>Nor is K₅</h3>
      <p>With \(V=5\), \(E=10\): \(F=7\), and each region has at least 3 sides: \(2\cdot 10 \ge 3\cdot 7\), \(20\ge 21\), false. In general, a simple planar graph with \(V\ge 3\) satisfies \(E \le 3V-6\), and if it has no triangles, \(E\le 2V-4\).</p>
      <h3>Kuratowski and the torus</h3>
      <p>Kuratowski (1930): a graph is planar if and only if it contains no subdivision of \(K_5\) or \(K_{3,3}\). On a surface with \(g\) handles the formula becomes \(V - E + F = 2 - 2g\). On the torus (\(g=1\)) it gives \(F = 3\) for \(K_{3,3}\), and \(18 \ge 12\) rules nothing out: there it can be done.</p>
""",
    },
    "cuadrados-magicos": {
        "es": r"""
      <h3>La constante mágica</h3>
      <p>En un cuadrado de \(n\times n\) con los números \(1, 2, \dots, n^2\), la suma de todos es \(\frac{n^2(n^2+1)}{2}\). Las \(n\) filas se reparten esa suma sin compartir números, así que cada una suma \[M_n = \frac{n(n^2+1)}{2}:\qquad M_3 = 15,\; M_4 = 34,\; M_5 = 65.\]</p>
      <h3>El 5 en el centro</h3>
      <p>En el de 3 × 3, las cuatro líneas que pasan por el centro (fila, columna y dos diagonales) suman \(4\cdot 15 = 60\). Juntas cubren todas las casillas una vez y el centro \(c\) cuatro veces: \(45 + 3c = 60\), así que \(c = 5\). Un razonamiento parecido muestra que el 1 y el 9 no caben en una esquina: van en el centro de dos lados opuestos, y los pares acaban en las esquinas. Salvo giros y reflejos, solo hay uno.</p>
      <h3>El método siamés</h3>
      <p>Para \(n\) impar: el 1 en el centro de la fila de arriba; cada número siguiente, una casilla en diagonal hacia arriba a la derecha (saliendo por un borde se entra por el de enfrente); si está ocupada, se baja una. En coordenadas módulo \(n\), el número \(k\) cae en una posición que es lineal en \(k\), y cada fila y columna recibe exactamente un número de cada «vuelta» y uno de cada resto: por eso todas suman lo mismo.</p>
      <h3>El de Subirachs</h3>
      <p>En la Sagrada Família hay dos números repetidos (el 10 y el 14, dos veces cada uno) y faltan el 12 y el 16. No es un cuadrado mágico normal, pero cada fila, columna y diagonal suma 33.</p>
""",
        "ca": r"""
      <h3>La constant màgica</h3>
      <p>En un quadrat de \(n\times n\) amb els nombres \(1, 2, \dots, n^2\), la suma de tots és \(\frac{n^2(n^2+1)}{2}\). Les \(n\) files es reparteixen aquesta suma sense compartir nombres, així que cadascuna suma \[M_n = \frac{n(n^2+1)}{2}:\qquad M_3 = 15,\; M_4 = 34,\; M_5 = 65.\]</p>
      <h3>El 5 al centre</h3>
      <p>Al de 3 × 3, les quatre línies que passen pel centre (fila, columna i dues diagonals) sumen \(4\cdot 15 = 60\). Juntes cobreixen totes les caselles una vegada i el centre \(c\) quatre vegades: \(45 + 3c = 60\), així que \(c = 5\). Un raonament semblant mostra que l'1 i el 9 no caben en una cantonada: van al centre de dos costats oposats, i els parells acaben a les cantonades. Llevat de girs i reflexos, només n'hi ha un.</p>
      <h3>El mètode siamès</h3>
      <p>Per a \(n\) senar: l'1 al centre de la fila de dalt; cada nombre següent, una casella en diagonal cap amunt a la dreta (sortint per una vora s'entra per la del davant); si és ocupada, es baixa una. En coordenades mòdul \(n\), el nombre \(k\) cau en una posició que és lineal en \(k\), i cada fila i columna rep exactament un nombre de cada «volta» i un de cada residu: per això totes sumen el mateix.</p>
      <h3>El de Subirachs</h3>
      <p>A la Sagrada Família hi ha dos nombres repetits (el 10 i el 14, dues vegades cadascun) i hi falten el 12 i el 16. No és un quadrat màgic normal, però cada fila, columna i diagonal suma 33.</p>
""",
        "en": r"""
      <h3>The magic constant</h3>
      <p>In an \(n\times n\) square with the numbers \(1, 2, \dots, n^2\), the total is \(\frac{n^2(n^2+1)}{2}\). The \(n\) rows share that total without sharing numbers, so each adds up to \[M_n = \frac{n(n^2+1)}{2}:\qquad M_3 = 15,\; M_4 = 34,\; M_5 = 65.\]</p>
      <h3>5 in the centre</h3>
      <p>In the 3 × 3, the four lines through the centre (row, column and two diagonals) add up to \(4\cdot 15 = 60\). Together they cover every square once and the centre \(c\) four times: \(45 + 3c = 60\), so \(c = 5\). A similar argument shows that 1 and 9 can't go in a corner: they sit in the middle of two opposite sides, and the even numbers end up in the corners. Up to rotations and reflections there's only one.</p>
      <h3>The Siamese method</h3>
      <p>For odd \(n\): 1 in the middle of the top row; each next number one square diagonally up and to the right (leaving through an edge you come in through the opposite one); if it's taken, go down one instead. In coordinates modulo \(n\), number \(k\) lands in a position that is linear in \(k\), and each row and column gets exactly one number from each «round» and one from each remainder: that's why they all add up to the same.</p>
      <h3>Subirachs' square</h3>
      <p>On the Sagrada Família, two numbers are repeated (10 and 14, twice each) and 12 and 16 are missing. It isn't a normal magic square, but every row, column and diagonal adds up to 33.</p>
""",
    },
    "cuadrado-perdido": {
        "es": r"""
      <h3>Las pendientes</h3>
      <p>El triángulo de Curry tiene catetos 13 y 5; su hipotenusa tendría pendiente \(5/13 \approx 0{,}3846\). Las piezas tienen pendientes \(3/8 = 0{,}375\) y \(2/5 = 0{,}4\). En una posición la «hipotenusa» se dobla un poco hacia dentro y en la otra hacia fuera. La diferencia de alturas en el vértice del medio es de \(8\cdot(5/13 - 3/8) = 1/13\) de casilla: invisible.</p>
      <h3>El área que falta</h3>
      <p>El área del triángulo de verdad sería \(\tfrac{13\cdot 5}{2} = 32{,}5\). Las piezas suman \(12 + 5 + 7 + 8 = 32\). Una figura queda medio cuadradito por debajo y la otra medio por encima: la diferencia entre las dos es exactamente 1.</p>
      <h3>La identidad de Cassini</h3>
      <p>Si \(F_1 = F_2 = 1\) y \(F_{n+1} = F_n + F_{n-1}\), \[F_{n-1}\,F_{n+1} - F_n^2 = (-1)^n.\] Se demuestra con determinantes: \(\begin{pmatrix}1&1\\1&0\end{pmatrix}^n = \begin{pmatrix}F_{n+1}&F_n\\F_n&F_{n-1}\end{pmatrix}\), y el determinante de la izquierda es \((-1)^n\).</p>
      <h3>El paralelogramo de área 1</h3>
      <p>En el truco 64 = 65 (\(F_4, F_5, F_6 = 3, 5, 8\) y el rectángulo \(13\times 5\)), el hueco es un paralelogramo con vértices en la diagonal. Su área es el valor absoluto de un determinante de dos vectores de lados, que sale \(|5\cdot 13 - 8^2| = 1\). Con números de Fibonacci más grandes el hueco sigue valiendo 1, pero es aún más fino.</p>
""",
        "ca": r"""
      <h3>Els pendents</h3>
      <p>El triangle de Curry té catets 13 i 5; la hipotenusa tindria pendent \(5/13 \approx 0{,}3846\). Les peces tenen pendents \(3/8 = 0{,}375\) i \(2/5 = 0{,}4\). En una posició la «hipotenusa» es doblega una mica cap a dins i en l'altra cap a fora. La diferència d'alçades al vèrtex del mig és de \(8\cdot(5/13 - 3/8) = 1/13\) de casella: invisible.</p>
      <h3>L'àrea que falta</h3>
      <p>L'àrea del triangle de veritat seria \(\tfrac{13\cdot 5}{2} = 32{,}5\). Les peces sumen \(12 + 5 + 7 + 8 = 32\). Una figura queda mig quadradet per sota i l'altra mig per sobre: la diferència entre totes dues és exactament 1.</p>
      <h3>La identitat de Cassini</h3>
      <p>Si \(F_1 = F_2 = 1\) i \(F_{n+1} = F_n + F_{n-1}\), \[F_{n-1}\,F_{n+1} - F_n^2 = (-1)^n.\] Es demostra amb determinants: \(\begin{pmatrix}1&1\\1&0\end{pmatrix}^n = \begin{pmatrix}F_{n+1}&F_n\\F_n&F_{n-1}\end{pmatrix}\), i el determinant de l'esquerra és \((-1)^n\).</p>
      <h3>El paral·lelogram d'àrea 1</h3>
      <p>Al truc 64 = 65 (\(F_4, F_5, F_6 = 3, 5, 8\) i el rectangle \(13\times 5\)), el forat és un paral·lelogram amb vèrtexs a la diagonal. La seva àrea és el valor absolut d'un determinant de dos vectors de costats, que surt \(|5\cdot 13 - 8^2| = 1\). Amb nombres de Fibonacci més grans el forat continua valent 1, però és encara més prim.</p>
""",
        "en": r"""
      <h3>The slopes</h3>
      <p>Curry's triangle has legs 13 and 5; its hypotenuse would have slope \(5/13 \approx 0.3846\). The pieces have slopes \(3/8 = 0.375\) and \(2/5 = 0.4\). In one arrangement the «hypotenuse» bends slightly inwards and in the other slightly outwards. The difference in height at the middle vertex is \(8\cdot(5/13 - 3/8) = 1/13\) of a cell: invisible.</p>
      <h3>The missing area</h3>
      <p>The area of a real triangle would be \(\tfrac{13\cdot 5}{2} = 32.5\). The pieces add up to \(12 + 5 + 7 + 8 = 32\). One figure falls half a cell short and the other is half a cell over: the difference between them is exactly 1.</p>
      <h3>Cassini's identity</h3>
      <p>If \(F_1 = F_2 = 1\) and \(F_{n+1} = F_n + F_{n-1}\), \[F_{n-1}\,F_{n+1} - F_n^2 = (-1)^n.\] It's proved with determinants: \(\begin{pmatrix}1&1\\1&0\end{pmatrix}^n = \begin{pmatrix}F_{n+1}&F_n\\F_n&F_{n-1}\end{pmatrix}\), and the determinant on the left is \((-1)^n\).</p>
      <h3>The parallelogram of area 1</h3>
      <p>In the 64 = 65 trick (\(F_4, F_5, F_6 = 3, 5, 8\) and the \(13\times 5\) rectangle), the gap is a parallelogram with vertices on the diagonal. Its area is the absolute value of a determinant of two side vectors, which comes out as \(|5\cdot 13 - 8^2| = 1\). With larger Fibonacci numbers the gap is still 1, but even thinner.</p>
""",
    },
    "viajante": {
        "es": r"""
      <h3>Cuántas rutas hay</h3>
      <p>Con \(n\) ciudades, una ruta cerrada es un orden de visita. Fijando la ciudad de salida quedan \((n-1)!\) órdenes, y cada ruta se cuenta dos veces (en un sentido y en el otro): \[\frac{(n-1)!}{2}\] rutas. Con 5 ciudades, 12; con 10, 181 440; con 20, unos \(6\cdot 10^{16}\). El factorial crece más deprisa que cualquier potencia \(a^n\).</p>
      <h3>Por qué un cruce nunca es óptimo</h3>
      <p>Si los tramos \(AB\) y \(CD\) se cortan en un punto \(P\), por la desigualdad triangular \(AC \le AP + PC\) y \(BD \le BP + PD\). Sumando, \(AC + BD \le AB + CD\), con igualdad solo si los puntos están alineados. Cambiar los dos tramos (y recorrer al revés el trozo de en medio) acorta la ruta. Esa operación es el <em>2-opt</em>.</p>
      <h3>Vecino más cercano y garantías</h3>
      <p>El vecino más cercano no tiene una garantía fija: hay mapas en los que su ruta es tan larga como se quiera respecto a la mejor (crece como \(\log n\)). El algoritmo de Christofides (1976) garantiza, si las distancias cumplen la desigualdad triangular, una ruta como mucho 1,5 veces la óptima.</p>
      <h3>P frente a NP</h3>
      <p>Comprobar que una ruta mide menos de \(L\) es fácil; encontrarla parece difícil. El problema del viajante es NP-difícil: si se encontrara un algoritmo que lo resolviera siempre en tiempo polinómico, se resolverían a la vez miles de problemas, y se respondería a «¿P = NP?», uno de los problemas del milenio del Instituto Clay.</p>
""",
        "ca": r"""
      <h3>Quantes rutes hi ha</h3>
      <p>Amb \(n\) ciutats, una ruta tancada és un ordre de visita. Fixant la ciutat de sortida queden \((n-1)!\) ordres, i cada ruta es compta dues vegades (en un sentit i en l'altre): \[\frac{(n-1)!}{2}\] rutes. Amb 5 ciutats, 12; amb 10, 181 440; amb 20, uns \(6\cdot 10^{16}\). El factorial creix més de pressa que qualsevol potència \(a^n\).</p>
      <h3>Per què un encreuament mai no és òptim</h3>
      <p>Si els trams \(AB\) i \(CD\) es tallen en un punt \(P\), per la desigualtat triangular \(AC \le AP + PC\) i \(BD \le BP + PD\). Sumant, \(AC + BD \le AB + CD\), amb igualtat només si els punts estan alineats. Canviar els dos trams (i recórrer al revés el tros del mig) escurça la ruta. Aquesta operació és el <em>2-opt</em>.</p>
      <h3>Veí més proper i garanties</h3>
      <p>El veí més proper no té una garantia fixa: hi ha mapes en què la seva ruta és tan llarga com es vulgui respecte a la millor (creix com \(\log n\)). L'algorisme de Christofides (1976) garanteix, si les distàncies compleixen la desigualtat triangular, una ruta com a molt 1,5 vegades l'òptima.</p>
      <h3>P davant NP</h3>
      <p>Comprovar que una ruta mesura menys de \(L\) és fàcil; trobar-la sembla difícil. El problema del viatjant és NP-difícil: si es trobés un algorisme que el resolgués sempre en temps polinòmic, es resoldrien alhora milers de problemes, i es respondria a «P = NP?», un dels problemes del mil·lenni de l'Institut Clay.</p>
""",
        "en": r"""
      <h3>How many routes there are</h3>
      <p>With \(n\) cities, a closed route is an order of visits. Fixing the starting city leaves \((n-1)!\) orders, and each route is counted twice (one direction and the other): \[\frac{(n-1)!}{2}\] routes. With 5 cities, 12; with 10, 181 440; with 20, about \(6\cdot 10^{16}\). The factorial grows faster than any power \(a^n\).</p>
      <h3>Why a crossing is never optimal</h3>
      <p>If legs \(AB\) and \(CD\) meet at a point \(P\), the triangle inequality gives \(AC \le AP + PC\) and \(BD \le BP + PD\). Adding, \(AC + BD \le AB + CD\), with equality only if the points are collinear. Swapping the two legs (and reversing the stretch in between) shortens the route. That move is <em>2-opt</em>.</p>
      <h3>Nearest neighbour and guarantees</h3>
      <p>Nearest neighbour has no fixed guarantee: there are maps where its route is as long as you like compared with the best (it grows like \(\log n\)). Christofides' algorithm (1976) guarantees, when distances satisfy the triangle inequality, a route at most 1.5 times the optimum.</p>
      <h3>P versus NP</h3>
      <p>Checking that a route is shorter than \(L\) is easy; finding it seems hard. The travelling salesman problem is NP-hard: an algorithm that always solved it in polynomial time would solve thousands of problems at once, and answer «P = NP?», one of the Clay Institute's Millennium Problems.</p>
""",
    },
    "sombreros": {
        "es": r"""
      <h3>La estrategia de la paridad</h3>
      <p>Codifica blanco = 0 y negro = 1, y llama \(x_1, \dots, x_n\) a los sombreros, de delante (1) a detrás (\(n\)). La persona \(n\) dice \[s = x_1 + x_2 + \dots + x_{n-1} \pmod 2.\] La persona \(k\) ve \(x_1, \dots, x_{k-1}\) y ha oído \(s\) y los colores \(x_{k+1}, \dots, x_{n-1}\), que han dicho bien las de detrás. Así que \[x_k = s - \sum_{i\ne k,\, i&lt;n} x_i \pmod 2.\]</p>
      <h3>Por qué no se puede hacer mejor</h3>
      <p>La última persona no ve ningún sombrero que dependa del suyo, y nadie le da información: haga lo que haga, acierta con probabilidad \(1/2\). Por tanto ninguna estrategia salva siempre a todas, y la paridad es óptima: \(n-1\) seguras y la última a cara o cruz, con una media de \(n - \tfrac12\).</p>
      <h3>Con \(q\) colores</h3>
      <p>Numera los colores \(0, 1, \dots, q-1\) y cambia «módulo 2» por «módulo \(q\)»: la última dice la suma de lo que ve módulo \(q\), y cada una despeja su color. Siguen salvándose \(n-1\) seguro y la última con probabilidad \(1/q\).</p>
      <h3>Comparación con el azar</h3>
      <p>Al azar, el número de aciertos sigue una binomial \(B(n, 1/2)\), de media \(n/2\) y desviación típica \(\sqrt{n}/2\): con 10 personas, \(5 \pm 1{,}6\). La simulación de 10 000 filas da medias muy cercanas a 5 y a 9,5.</p>
""",
        "ca": r"""
      <h3>L'estratègia de la paritat</h3>
      <p>Codifica blanc = 0 i negre = 1, i anomena \(x_1, \dots, x_n\) els barrets, del davant (1) al darrere (\(n\)). La persona \(n\) diu \[s = x_1 + x_2 + \dots + x_{n-1} \pmod 2.\] La persona \(k\) veu \(x_1, \dots, x_{k-1}\) i ha sentit \(s\) i els colors \(x_{k+1}, \dots, x_{n-1}\), que han dit bé les del darrere. Així que \[x_k = s - \sum_{i\ne k,\, i&lt;n} x_i \pmod 2.\]</p>
      <h3>Per què no es pot fer millor</h3>
      <p>L'última persona no veu cap barret que depengui del seu, i ningú no li dona informació: faci el que faci, encerta amb probabilitat \(1/2\). Per tant cap estratègia no les salva sempre totes, i la paritat és òptima: \(n-1\) segures i l'última a cara o creu, amb una mitjana de \(n - \tfrac12\).</p>
      <h3>Amb \(q\) colors</h3>
      <p>Numera els colors \(0, 1, \dots, q-1\) i canvia «mòdul 2» per «mòdul \(q\)»: l'última diu la suma del que veu mòdul \(q\), i cadascuna aïlla el seu color. Continuen salvant-se'n \(n-1\) segur i l'última amb probabilitat \(1/q\).</p>
      <h3>Comparació amb l'atzar</h3>
      <p>A l'atzar, el nombre d'encerts segueix una binomial \(B(n, 1/2)\), de mitjana \(n/2\) i desviació típica \(\sqrt{n}/2\): amb 10 persones, \(5 \pm 1{,}6\). La simulació de 10 000 fileres dona mitjanes molt a prop de 5 i de 9,5.</p>
""",
        "en": r"""
      <h3>The parity strategy</h3>
      <p>Code white = 0 and black = 1, and call the hats \(x_1, \dots, x_n\), from front (1) to back (\(n\)). Person \(n\) says \[s = x_1 + x_2 + \dots + x_{n-1} \pmod 2.\] Person \(k\) sees \(x_1, \dots, x_{k-1}\) and has heard \(s\) and the colours \(x_{k+1}, \dots, x_{n-1}\), correctly announced by those behind. So \[x_k = s - \sum_{i\ne k,\, i&lt;n} x_i \pmod 2.\]</p>
      <h3>Why you can't do better</h3>
      <p>The last person sees no hat that depends on their own and nobody gives them information: whatever they do, they're right with probability \(1/2\). So no strategy always saves everyone, and parity is optimal: \(n-1\) certain and the last one a coin toss, with a mean of \(n - \tfrac12\).</p>
      <h3>With \(q\) colours</h3>
      <p>Number the colours \(0, 1, \dots, q-1\) and replace «modulo 2» with «modulo \(q\)»: the last person says the sum of what they see modulo \(q\), and each of the others solves for their colour. \(n-1\) are still saved for sure and the last with probability \(1/q\).</p>
      <h3>Compared with guessing</h3>
      <p>Guessing, the number of correct answers follows a binomial \(B(n, 1/2)\), with mean \(n/2\) and standard deviation \(\sqrt{n}/2\): with 10 people, \(5 \pm 1.6\). The 10 000-line simulation gives means very close to 5 and 9.5.</p>
""",
    },
    "mentirosos": {
        "es": r"""
      <h3>Traducir a lógica</h3>
      <p>Llama \(V_A\) a «A dice la verdad». Si A afirma una frase \(F\), lo que se sabe es \[V_A \iff F:\] si A es veraz, \(F\) es cierta; si es mentiroso, \(F\) es falsa. Cada frase de la isla da una equivalencia, y resolver el enigma es encontrar qué valores de \(V_A, V_B, \dots\) las cumplen todas.</p>
      <h3>«Los dos somos mentirosos»</h3>
      <p>La frase es \(F = \lnot V_A \land \lnot V_B\). Si \(V_A\) fuera cierta, \(F\) tendría que serlo y \(\lnot V_A\) también: contradicción. Así que \(V_A\) es falsa, \(F\) es falsa y, como \(\lnot V_A\) es cierta, tiene que fallar \(\lnot V_B\): B es veraz.</p>
      <h3>La pregunta de las puertas</h3>
      <p>Sea \(P\) = «la puerta izquierda es la buena». Si preguntas «¿qué diría tu compañero?», la respuesta pasa por un veraz y un mentiroso en algún orden: una negación y una identidad, y \(\lnot(\text{id}(P)) = \text{id}(\lnot P) = \lnot P\). Sale siempre lo contrario de la verdad.</p>
      <p>La otra pregunta, «si te preguntara si \(P\), ¿dirías que sí?», hace que el mentiroso niegue dos veces: \(\lnot\lnot P = P\). Sale siempre la verdad. Son dos maneras de cancelar la incertidumbre sobre quién habla.</p>
      <h3>Por casos</h3>
      <p>Con \(k\) personajes hay \(2^k\) asignaciones de veraz y mentiroso. Para \(k\) pequeño se pueden mirar todas en una tabla de verdad, que es lo que hace la página para comprobar que cada enigma tiene una sola solución.</p>
""",
        "ca": r"""
      <h3>Traduir a lògica</h3>
      <p>Anomena \(V_A\) «A diu la veritat». Si A afirma una frase \(F\), el que se sap és \[V_A \iff F:\] si A és veraç, \(F\) és certa; si és mentider, \(F\) és falsa. Cada frase de l'illa dona una equivalència, i resoldre l'enigma és trobar quins valors de \(V_A, V_B, \dots\) les compleixen totes.</p>
      <h3>«Tots dos som mentiders»</h3>
      <p>La frase és \(F = \lnot V_A \land \lnot V_B\). Si \(V_A\) fos certa, \(F\) ho hauria de ser i \(\lnot V_A\) també: contradicció. Així que \(V_A\) és falsa, \(F\) és falsa i, com que \(\lnot V_A\) és certa, ha de fallar \(\lnot V_B\): B és veraç.</p>
      <h3>La pregunta de les portes</h3>
      <p>Sigui \(P\) = «la porta esquerra és la bona». Si preguntes «què diria el teu company?», la resposta passa per un veraç i un mentider en algun ordre: una negació i una identitat, i \(\lnot(\text{id}(P)) = \text{id}(\lnot P) = \lnot P\). Surt sempre el contrari de la veritat.</p>
      <p>L'altra pregunta, «si et preguntés si \(P\), diries que sí?», fa que el mentider negui dues vegades: \(\lnot\lnot P = P\). Surt sempre la veritat. Són dues maneres de cancel·lar la incertesa sobre qui parla.</p>
      <h3>Per casos</h3>
      <p>Amb \(k\) personatges hi ha \(2^k\) assignacions de veraç i mentider. Per a \(k\) petit es poden mirar totes en una taula de veritat, que és el que fa la pàgina per comprovar que cada enigma té una sola solució.</p>
""",
        "en": r"""
      <h3>Translating into logic</h3>
      <p>Let \(T_A\) be «A tells the truth». If A states a sentence \(S\), what we know is \[T_A \iff S:\] if A is truthful, \(S\) is true; if A is a liar, \(S\) is false. Each statement on the island gives an equivalence, and solving the puzzle means finding which values of \(T_A, T_B, \dots\) satisfy them all.</p>
      <h3>«We are both liars»</h3>
      <p>The sentence is \(S = \lnot T_A \land \lnot T_B\). If \(T_A\) were true, \(S\) would have to be true and so would \(\lnot T_A\): a contradiction. So \(T_A\) is false, \(S\) is false and, since \(\lnot T_A\) is true, \(\lnot T_B\) must fail: B is truthful.</p>
      <h3>The doors question</h3>
      <p>Let \(P\) = «the left door is the right one». If you ask «what would your companion say?», the answer passes through a truth-teller and a liar in some order: one negation and one identity, and \(\lnot(\text{id}(P)) = \text{id}(\lnot P) = \lnot P\). It always comes out as the opposite of the truth.</p>
      <p>The other question, «if I asked you whether \(P\), would you say yes?», makes the liar negate twice: \(\lnot\lnot P = P\). It always comes out true. They're two ways of cancelling the uncertainty about who's speaking.</p>
      <h3>By cases</h3>
      <p>With \(k\) characters there are \(2^k\) assignments of truth-teller and liar. For small \(k\) you can check them all in a truth table, which is what the page does to make sure each puzzle has exactly one solution.</p>
""",
    },
    "einstein": {
        "es": r"""
      <h3>El tamaño del problema</h3>
      <p>Con \(n\) casas y \(m\) características, cada característica es una permutación de \(n\) valores: hay \((n!)^m\) tablas posibles. Para \(n = m = 5\), \(120^5 \approx 2{,}5\cdot 10^{10}\). Cada pista elimina una parte; el reto es elegir pistas que, juntas, dejen exactamente una.</p>
      <h3>Tipos de pistas</h3>
      <p>Cada pista es una restricción. Si \(p(x)\) es la casa del valor \(x\): «el inglés vive en la casa roja» es \(p(\text{inglés}) = p(\text{roja})\); «A justo a la izquierda de B» es \(p(B) = p(A) + 1\); «A al lado de B» es \(|p(A) - p(B)| = 1\). La primera mezcla dos características; las otras fijan distancias.</p>
      <h3>Propagación</h3>
      <p>La tabla de doble entrada guarda, para cada valor, las casas posibles. Cada pista recorta esos conjuntos: si \(p(B) = p(A)+1\), A no puede estar en la casa \(n\) y B no puede estar en la 1; y si A solo puede estar en \(\{2, 3\}\), B solo puede estar en \(\{3, 4\}\). Cuando un valor solo tiene una casa posible, se fija y se quita de las demás filas. Repetir esto resuelve la mayoría de los retos sin probar nada.</p>
      <h3>Cómo se fabrican los retos</h3>
      <p>La página elige una tabla al azar, genera pistas ciertas sobre ella y las va añadiendo hasta que un resolvedor encuentra una única solución. Después prueba a quitar cada pista: si la solución sigue siendo única sin ella, sobra. Lo que queda es un conjunto mínimo.</p>
""",
        "ca": r"""
      <h3>La mida del problema</h3>
      <p>Amb \(n\) cases i \(m\) característiques, cada característica és una permutació de \(n\) valors: hi ha \((n!)^m\) taules possibles. Per a \(n = m = 5\), \(120^5 \approx 2{,}5\cdot 10^{10}\). Cada pista n'elimina una part; el repte és triar pistes que, juntes, en deixin exactament una.</p>
      <h3>Tipus de pistes</h3>
      <p>Cada pista és una restricció. Si \(p(x)\) és la casa del valor \(x\): «l'anglès viu a la casa vermella» és \(p(\text{anglès}) = p(\text{vermella})\); «A just a l'esquerra de B» és \(p(B) = p(A) + 1\); «A al costat de B» és \(|p(A) - p(B)| = 1\). La primera barreja dues característiques; les altres fixen distàncies.</p>
      <h3>Propagació</h3>
      <p>La taula de doble entrada guarda, per a cada valor, les cases possibles. Cada pista retalla aquests conjunts: si \(p(B) = p(A)+1\), A no pot ser a la casa \(n\) i B no pot ser a la 1; i si A només pot ser a \(\{2, 3\}\), B només pot ser a \(\{3, 4\}\). Quan un valor només té una casa possible, es fixa i es treu de les altres files. Repetir això resol la majoria dels reptes sense provar res.</p>
      <h3>Com es fabriquen els reptes</h3>
      <p>La pàgina tria una taula a l'atzar, genera pistes certes sobre ella i les va afegint fins que un resolutor troba una única solució. Després prova de treure cada pista: si la solució continua sent única sense ella, sobra. El que queda és un conjunt mínim.</p>
""",
        "en": r"""
      <h3>The size of the problem</h3>
      <p>With \(n\) houses and \(m\) attributes, each attribute is a permutation of \(n\) values: there are \((n!)^m\) possible grids. For \(n = m = 5\), \(120^5 \approx 2.5\cdot 10^{10}\). Each clue rules out part of them; the challenge is choosing clues that together leave exactly one.</p>
      <h3>Kinds of clue</h3>
      <p>Each clue is a constraint. If \(p(x)\) is the house of value \(x\): «the Englishman lives in the red house» is \(p(\text{English}) = p(\text{red})\); «A immediately to the left of B» is \(p(B) = p(A) + 1\); «A next to B» is \(|p(A) - p(B)| = 1\). The first links two attributes; the others fix distances.</p>
      <h3>Propagation</h3>
      <p>The grid stores, for each value, the houses still possible. Each clue trims those sets: if \(p(B) = p(A)+1\), A can't be in house \(n\) and B can't be in house 1; and if A can only be in \(\{2, 3\}\), B can only be in \(\{3, 4\}\). When a value has only one possible house, it's fixed and removed from the other rows. Repeating this solves most challenges without any guessing.</p>
      <h3>How the challenges are made</h3>
      <p>The page picks a random grid, generates true clues about it and keeps adding them until a solver finds a unique solution. Then it tries removing each clue: if the solution is still unique without it, it's redundant. What's left is a minimal set.</p>
""",
    },
    "cubo": {
        "es": r"""
      <h3>Cuántas posiciones tiene el 3 × 3</h3>
      <p>Hay 8 esquinas y 12 aristas. Las esquinas se pueden colocar de \(8!\) maneras y orientar de \(3^7\) (la orientación de la última queda fijada por las demás); las aristas, de \(12!\) maneras y \(2^{11}\) orientaciones. Además, la permutación de esquinas y la de aristas tienen que tener la misma paridad, lo que divide entre 2: \[\frac{8!\cdot 3^7\cdot 12!\cdot 2^{11}}{2} = 43\,252\,003\,274\,489\,856\,000.\]</p>
      <h3>El grupo del cubo</h3>
      <p>Las secuencias de giros se pueden componer (una detrás de otra), tienen inversa (deshacer al revés, cambiando cada giro por su contrario) y hay un elemento neutro (no hacer nada). Eso es un <em>grupo</em>. Como el grupo es finito, cada elemento \(g\) tiene un <em>orden</em>: el menor \(k\ge 1\) con \(g^k = \text{identidad}\).</p>
      <h3>Por qué R U tiene orden 105</h3>
      <p>R U lleva 7 aristas en un ciclo y 5 esquinas en otro, y además retuerce esquinas, de manera que su orientación solo vuelve a estar bien tras un múltiplo de 3 repeticiones. Todo cuadra a la vez en el mínimo común múltiplo: \(\mathrm{mcm}(7, 5, 3) = 105\). En cambio, R U R′ U′ (un <em>conmutador</em>) toca pocas piezas y tiene orden 6.</p>
      <h3>El número de Dios</h3>
      <p>En 2010 se demostró con ordenador que cualquier posición se resuelve en 20 giros como máximo (contando las medias vueltas como un giro), y que hay posiciones que necesitan exactamente 20. Con solo cuartos de vuelta, el máximo es 26.</p>
""",
        "ca": r"""
      <h3>Quantes posicions té el 3 × 3</h3>
      <p>Hi ha 8 cantonades i 12 arestes. Les cantonades es poden col·locar de \(8!\) maneres i orientar de \(3^7\) (l'orientació de l'última queda fixada per les altres); les arestes, de \(12!\) maneres i \(2^{11}\) orientacions. A més, la permutació de cantonades i la d'arestes han de tenir la mateixa paritat, cosa que divideix entre 2: \[\frac{8!\cdot 3^7\cdot 12!\cdot 2^{11}}{2} = 43\,252\,003\,274\,489\,856\,000.\]</p>
      <h3>El grup del cub</h3>
      <p>Les seqüències de girs es poden compondre (una darrere l'altra), tenen inversa (desfer al revés, canviant cada gir pel contrari) i hi ha un element neutre (no fer res). Això és un <em>grup</em>. Com que el grup és finit, cada element \(g\) té un <em>ordre</em>: el menor \(k\ge 1\) amb \(g^k = \text{identitat}\).</p>
      <h3>Per què R U té ordre 105</h3>
      <p>R U porta 7 arestes en un cicle i 5 cantonades en un altre, i a més recargola cantonades, de manera que la seva orientació només torna a estar bé després d'un múltiple de 3 repeticions. Tot quadra alhora en el mínim comú múltiple: \(\mathrm{mcm}(7, 5, 3) = 105\). En canvi, R U R′ U′ (un <em>commutador</em>) toca poques peces i té ordre 6.</p>
      <h3>El nombre de Déu</h3>
      <p>El 2010 es va demostrar amb ordinador que qualsevol posició es resol en 20 girs com a màxim (comptant les mitges voltes com un gir), i que hi ha posicions que en necessiten exactament 20. Amb només quarts de volta, el màxim és 26.</p>
""",
        "en": r"""
      <h3>How many positions the 3 × 3 has</h3>
      <p>There are 8 corners and 12 edges. The corners can be placed in \(8!\) ways and oriented in \(3^7\) (the last one's orientation is fixed by the others); the edges in \(12!\) ways with \(2^{11}\) orientations. Also, the corner permutation and the edge permutation must have the same parity, which divides by 2: \[\frac{8!\cdot 3^7\cdot 12!\cdot 2^{11}}{2} = 43\,252\,003\,274\,489\,856\,000.\]</p>
      <h3>The cube group</h3>
      <p>Sequences of turns can be composed (one after another), have inverses (undo backwards, replacing each turn by its opposite) and there's an identity (do nothing). That's a <em>group</em>. Since the group is finite, each element \(g\) has an <em>order</em>: the smallest \(k\ge 1\) with \(g^k = \text{identity}\).</p>
      <h3>Why R U has order 105</h3>
      <p>R U sends 7 edges round one cycle and 5 corners round another, and also twists corners, so that their orientation only comes right after a multiple of 3 repetitions. Everything lines up at once at the least common multiple: \(\mathrm{lcm}(7, 5, 3) = 105\). By contrast, R U R′ U′ (a <em>commutator</em>) touches few pieces and has order 6.</p>
      <h3>God's number</h3>
      <p>In 2010 it was proved by computer that any position can be solved in at most 20 turns (counting half turns as one), and that some positions need exactly 20. With quarter turns only, the maximum is 26.</p>
""",
    },
}

MES = {
    "tres-casas": [
        ("Problema de los tres servicios (Wikipedia)", "https://es.wikipedia.org/wiki/Problema_de_los_tres_servicios", "es"),
        ("Graf bipartit complet (Viquipèdia)", "https://ca.wikipedia.org/wiki/Graf_bipartit_complet", "ca"),
        ("Graf pla (Viquipèdia)", "https://ca.wikipedia.org/wiki/Graf_pla", "ca"),
        ("Three utilities problem (Wikipedia)", "https://en.wikipedia.org/wiki/Three_utilities_problem", "en"),
    ],
    "cerillas": [
        ("Visualizador de siete segmentos (Wikipedia)", "https://es.wikipedia.org/wiki/Visualizador_de_siete_segmentos", "es"),
        ("Visualitzador de set segments (Viquipèdia)", "https://ca.wikipedia.org/wiki/Visualitzador_de_set_segments", "ca"),
        ("Seven-segment display (Wikipedia)", "https://en.wikipedia.org/wiki/Seven-segment_display", "en"),
    ],
    "cuadrados-magicos": [
        ("Cuadrado mágico (Wikipedia)", "https://es.wikipedia.org/wiki/Cuadrado_m%C3%A1gico", "es"),
        ("Quadrat màgic (Viquipèdia)", "https://ca.wikipedia.org/wiki/Quadrat_m%C3%A0gic", "ca"),
        ("Magic square (Wikipedia)", "https://en.wikipedia.org/wiki/Magic_square", "en"),
    ],
    "cuadrado-perdido": [
        ("Paradoja del cuadrado perdido (Wikipedia)", "https://es.wikipedia.org/wiki/Paradoja_del_cuadrado_perdido", "es"),
        ("Paradoxa del quadrat perdut (Viquipèdia)", "https://ca.wikipedia.org/wiki/Paradoxa_del_quadrat_perdut", "ca"),
        ("Missing square puzzle (Wikipedia)", "https://en.wikipedia.org/wiki/Missing_square_puzzle", "en"),
    ],
    "viajante": [
        ("Problema del viajante (Wikipedia)", "https://es.wikipedia.org/wiki/Problema_del_viajante", "es"),
        ("Problema del viatjant de comerç (Viquipèdia)", "https://ca.wikipedia.org/wiki/Problema_del_viatjant_de_comer%C3%A7", "ca"),
        ("Travelling salesman problem (Wikipedia)", "https://en.wikipedia.org/wiki/Travelling_salesman_problem", "en"),
    ],
    "sombreros": [
        ("Aritmética modular (Wikipedia)", "https://es.wikipedia.org/wiki/Aritm%C3%A9tica_modular", "es"),
        ("Aritmètica modular (Viquipèdia)", "https://ca.wikipedia.org/wiki/Aritm%C3%A8tica_modular", "ca"),
        ("Hat puzzle (Wikipedia)", "https://en.wikipedia.org/wiki/Hat_puzzle", "en"),
    ],
    "mentirosos": [
        ("Acertijo lógico (Wikipedia)", "https://es.wikipedia.org/wiki/Acertijo_l%C3%B3gico", "es"),
        ("Trencaclosques de lògica (Viquipèdia)", "https://ca.wikipedia.org/wiki/Trencaclosques_de_l%C3%B2gica", "ca"),
        ("Knights and Knaves (Wikipedia)", "https://en.wikipedia.org/wiki/Knights_and_Knaves", "en"),
    ],
    "einstein": [
        ("Acertijo de la cebra (Wikipedia)", "https://es.wikipedia.org/wiki/Acertijo_de_la_cebra", "es"),
        ("Trencaclosques de lògica (Viquipèdia)", "https://ca.wikipedia.org/wiki/Trencaclosques_de_l%C3%B2gica", "ca"),
        ("Zebra Puzzle (Wikipedia)", "https://en.wikipedia.org/wiki/Zebra_Puzzle", "en"),
    ],
    "cubo": [
        ("Cubo de Rubik (Wikipedia)", "https://es.wikipedia.org/wiki/Cubo_de_Rubik", "es"),
        ("Cub de Rubik (Viquipèdia)", "https://ca.wikipedia.org/wiki/Cub_de_Rubik", "ca"),
        ("Rubik's Cube group (Wikipedia)", "https://en.wikipedia.org/wiki/Rubik%27s_Cube_group", "en"),
    ],
}

CLASSE = {}
