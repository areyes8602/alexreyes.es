"""Guia comuna (jocs_guia.py) de la secció «Nombres i atzar», primera part: π, nombre
auri, triangle de Pascal, Kaprekar, trucs amb xifres, nombres enormes, Collatz, Benford
i aniversaris."""

GUIA = {
    "pi": {
        "es": {
            "que": "Tres maneras de calcular π: lanzar puntos al azar, encerrar el círculo entre polígonos como Arquímedes y sumar series infinitas. Todas llegan, pero a velocidades muy distintas.",
            "descobriras": "De dónde salen las cifras de π y por qué unos métodos ganan una cifra en cada paso y otros necesitan millones de intentos.",
            "mates": "Área del círculo, polígonos regulares, probabilidad, series, error y convergencia.",
            "nivell": "Desde 2.º de ESO; las series, en BTL · 15 minutos",
            "reptes": [
                ("«Al azar»: lanza 1000 puntos. ¿Cuántas cifras de π aciertas? ¿Y si lanzas 10 veces más?",
                 "Con 1000 puntos el error típico es de unas 5 centésimas, así que solo se acierta el 3 y a veces el 3,1. Para ganar una cifra hay que multiplicar los puntos por 100, porque el error baja como 1/√N: con 10 veces más, el error solo se divide entre 3,2."),
                ("«Arquímedes»: pon 96 lados, como él. ¿Entre qué dos números queda π?",
                 "El polígono de dentro da 3,1410… y el de fuera 3,1427…, así que π está entre los dos. Arquímedes, haciendo las cuentas a mano y redondeando siempre hacia el lado seguro, escribió 3 + 10/71 < π < 3 + 1/7."),
                ("«Series»: suma 10 términos con Leibniz y 10 con Nilakantha. ¿Cuál se acerca más?",
                 "Nilakantha, con mucha diferencia: con 10 términos da 3,1414, y Leibniz aún va por 3,04. Con Leibniz hacen falta unos 1000 términos para acertar 3,14, porque el error es más o menos 1/N; con Nilakantha baja como 1/N³."),
            ],
            "vida": ["Cualquier cálculo con círculos, esferas, ondas o rotaciones usa π: desde fabricar una rueda o una lata hasta los cálculos de las órbitas de la NASA, que con 15 decimales ya tienen precisión de sobra.",
                     "Calcular billones de cifras de π se usa para poner a prueba superordenadores y discos: un solo error en una cifra delata un fallo del equipo."],
        },
        "ca": {
            "que": "Tres maneres de calcular π: llançar punts a l'atzar, tancar el cercle entre polígons com Arquimedes i sumar sèries infinites. Totes hi arriben, però a velocitats molt diferents.",
            "descobriras": "D'on surten les xifres de π i per què uns mètodes guanyen una xifra a cada pas i d'altres necessiten milions d'intents.",
            "mates": "Àrea del cercle, polígons regulars, probabilitat, sèries, error i convergència.",
            "nivell": "Des de 2n d'ESO; les sèries, a BTL · 15 minuts",
            "reptes": [
                ("«A l'atzar»: llança 1000 punts. Quantes xifres de π encertes? I si en llances 10 vegades més?",
                 "Amb 1000 punts l'error típic és d'unes 5 centèsimes, així que només s'encerta el 3 i de vegades el 3,1. Per guanyar una xifra cal multiplicar els punts per 100, perquè l'error baixa com 1/√N: amb 10 vegades més, l'error només es divideix entre 3,2."),
                ("«Arquimedes»: posa 96 costats, com ell. Entre quins dos nombres queda π?",
                 "El polígon de dins dona 3,1410… i el de fora 3,1427…, així que π és entre tots dos. Arquimedes, fent els comptes a mà i arrodonint sempre cap al costat segur, va escriure 3 + 10/71 < π < 3 + 1/7."),
                ("«Sèries»: suma 10 termes amb Leibniz i 10 amb Nilakantha. Quina s'hi acosta més?",
                 "Nilakantha, amb molta diferència: amb 10 termes dona 3,1414, i Leibniz encara és a 3,04. Amb Leibniz calen uns 1000 termes per encertar 3,14, perquè l'error és més o menys 1/N; amb Nilakantha baixa com 1/N³."),
            ],
            "vida": ["Qualsevol càlcul amb cercles, esferes, ones o rotacions fa servir π: des de fabricar una roda o una llauna fins als càlculs de les òrbites de la NASA, que amb 15 decimals ja tenen precisió de sobres.",
                     "Calcular bilions de xifres de π serveix per posar a prova superordinadors i discos: un sol error en una xifra delata una fallada de l'equip."],
        },
        "en": {
            "que": "Three ways of calculating π: throwing points at random, trapping the circle between polygons like Archimedes and adding up infinite series. They all get there, but at very different speeds.",
            "descobriras": "Where the digits of π come from and why some methods gain a digit at every step while others need millions of tries.",
            "mates": "Area of a circle, regular polygons, probability, series, error and convergence.",
            "nivell": "From 2nd ESO; the series, in BTL · 15 minutes",
            "reptes": [
                ("«At random»: throw 1000 points. How many digits of π do you get right? And with 10 times as many?",
                 "With 1000 points the typical error is about 5 hundredths, so you only get the 3 and sometimes 3.1. To gain one digit you need 100 times as many points, because the error shrinks like 1/√N: with 10 times as many, the error is only divided by 3.2."),
                ("«Archimedes»: set 96 sides, as he did. Between which two numbers does π lie?",
                 "The inner polygon gives 3.1410… and the outer one 3.1427…, so π is between them. Archimedes, working by hand and always rounding on the safe side, wrote 3 + 10/71 < π < 3 + 1/7."),
                ("«Series»: add 10 terms with Leibniz and 10 with Nilakantha. Which gets closer?",
                 "Nilakantha, by a long way: with 10 terms it gives 3.1414, while Leibniz is still at 3.04. With Leibniz you need about 1000 terms to get 3.14, because the error is roughly 1/N; with Nilakantha it falls like 1/N³."),
            ],
            "vida": ["Any calculation with circles, spheres, waves or rotations uses π: from making a wheel or a can to NASA's orbit calculations, for which 15 decimal places are more than enough.",
                     "Computing trillions of digits of π is used to stress-test supercomputers and disks: a single wrong digit gives away a hardware fault."],
        },
    },
    "numero-aureo": {
        "es": {
            "que": "Un girasol hecho de semillas que van girando siempre el mismo ángulo. Con 137,5° las semillas llenan el disco sin huecos; con un grado más o menos, salen rayos. Ese ángulo sale del número áureo, que también aparece en la sucesión de Fibonacci.",
            "descobriras": "Por qué el número áureo es el «más irracional» de todos y qué tiene que ver con cómo crecen las plantas.",
            "mates": "Ángulos y fracciones de vuelta, sucesión de Fibonacci, cocientes, números irracionales, ecuación de segundo grado.",
            "nivell": "Desde 1.º de ESO; las fracciones continuas, en BTL · 15 minutos",
            "reptes": [
                ("En «Girasol», prueba 144° y luego 135°. ¿Cuántos rayos salen en cada caso? ¿Por qué?",
                 "Con 144° salen 5 rayos y con 135°, 8. 144° son 2/5 de vuelta, así que cada 5 semillas se vuelve al mismo sitio; 135° son 3/8 de vuelta, y cada 8 semillas se repite. Cualquier fracción de vuelta acaba haciendo rayos."),
                ("En «Fibonacci», ve juntando cuadrados. ¿A qué número se acerca el cociente entre dos lados seguidos?",
                 "A φ ≈ 1,618: 8/5 = 1,6; 13/8 = 1,625; 21/13 ≈ 1,615; 34/21 ≈ 1,619… Va quedando una vez por encima y otra por debajo, cada vez más cerca."),
                ("φ cumple φ² = φ + 1. Comprueba con la calculadora que 1,618² ≈ 2,618. ¿De qué ecuación es solución?",
                 "De x² − x − 1 = 0. Con la fórmula de segundo grado, x = (1 + √5)/2 ≈ 1,618 (la otra solución, (1 − √5)/2 ≈ −0,618, es negativa). Por eso φ y 1/φ tienen las mismas cifras decimales: 1/φ = φ − 1 ≈ 0,618."),
            ],
            "vida": ["Los girasoles, las piñas, las piñas tropicales y las margaritas colocan sus semillas o escamas con un ángulo muy cercano a 137,5°, y por eso se cuentan en ellas espirales en números de Fibonacci.",
                     "Las proporciones cercanas a 1,6 aparecen en tarjetas y pantallas, pero muchos «φ» que se atribuyen al arte o al cuerpo humano no resisten una medición cuidadosa: es un buen ejercicio de espíritu crítico comprobarlo."],
        },
        "ca": {
            "que": "Un gira-sol fet de llavors que van girant sempre el mateix angle. Amb 137,5° les llavors omplen el disc sense forats; amb un grau més o menys, surten raigs. Aquest angle surt del nombre auri, que també apareix a la successió de Fibonacci.",
            "descobriras": "Per què el nombre auri és el «més irracional» de tots i què té a veure amb com creixen les plantes.",
            "mates": "Angles i fraccions de volta, successió de Fibonacci, quocients, nombres irracionals, equació de segon grau.",
            "nivell": "Des de 1r d'ESO; les fraccions contínues, a BTL · 15 minuts",
            "reptes": [
                ("A «Gira-sol», prova 144° i després 135°. Quants raigs surten en cada cas? Per què?",
                 "Amb 144° surten 5 raigs i amb 135°, 8. 144° són 2/5 de volta, així que cada 5 llavors es torna al mateix lloc; 135° són 3/8 de volta, i cada 8 llavors es repeteix. Qualsevol fracció de volta acaba fent raigs."),
                ("A «Fibonacci», ves ajuntant quadrats. A quin nombre s'acosta el quocient entre dos costats seguits?",
                 "A φ ≈ 1,618: 8/5 = 1,6; 13/8 = 1,625; 21/13 ≈ 1,615; 34/21 ≈ 1,619… Va quedant un cop per sobre i un altre per sota, cada vegada més a prop."),
                ("φ compleix φ² = φ + 1. Comprova amb la calculadora que 1,618² ≈ 2,618. De quina equació és solució?",
                 "De x² − x − 1 = 0. Amb la fórmula de segon grau, x = (1 + √5)/2 ≈ 1,618 (l'altra solució, (1 − √5)/2 ≈ −0,618, és negativa). Per això φ i 1/φ tenen les mateixes xifres decimals: 1/φ = φ − 1 ≈ 0,618."),
            ],
            "vida": ["Els gira-sols, les pinyes, les pinyes tropicals i les margarides col·loquen les llavors o les escates amb un angle molt proper a 137,5°, i per això s'hi compten espirals en nombres de Fibonacci.",
                     "Les proporcions properes a 1,6 apareixen en targetes i pantalles, però molts «φ» que s'atribueixen a l'art o al cos humà no resisteixen una mesura acurada: és un bon exercici d'esperit crític comprovar-ho."],
        },
        "en": {
            "que": "A sunflower made of seeds, each turned by the same angle from the last. With 137.5° the seeds fill the disc with no gaps; one degree more or less and spokes appear. That angle comes from the golden ratio, which also turns up in the Fibonacci sequence.",
            "descobriras": "Why the golden ratio is the «most irrational» number of all and what it has to do with how plants grow.",
            "mates": "Angles and fractions of a turn, the Fibonacci sequence, ratios, irrational numbers, quadratic equations.",
            "nivell": "From 1st ESO; continued fractions, in BTL · 15 minutes",
            "reptes": [
                ("In «Sunflower», try 144° and then 135°. How many spokes do you get each time? Why?",
                 "With 144° you get 5 spokes and with 135°, 8. 144° is 2/5 of a turn, so every 5 seeds you're back in the same place; 135° is 3/8 of a turn, so it repeats every 8 seeds. Any fraction of a turn ends up making spokes."),
                ("In «Fibonacci», keep adding squares. Which number does the ratio of two consecutive sides approach?",
                 "φ ≈ 1.618: 8/5 = 1.6; 13/8 = 1.625; 21/13 ≈ 1.615; 34/21 ≈ 1.619… It lands alternately above and below, closer each time."),
                ("φ satisfies φ² = φ + 1. Check on a calculator that 1.618² ≈ 2.618. Which equation does it solve?",
                 "x² − x − 1 = 0. With the quadratic formula, x = (1 + √5)/2 ≈ 1.618 (the other solution, (1 − √5)/2 ≈ −0.618, is negative). That's why φ and 1/φ have the same decimals: 1/φ = φ − 1 ≈ 0.618."),
            ],
            "vida": ["Sunflowers, pine cones, pineapples and daisies place their seeds or scales at an angle very close to 137.5°, which is why you can count Fibonacci numbers of spirals on them.",
                     "Proportions close to 1.6 appear in cards and screens, but many «φ»s claimed in art or the human body don't survive careful measurement: checking them is a good exercise in critical thinking."],
        },
    },
    "triangulo-pascal": {
        "es": {
            "que": "Un triángulo de números donde cada uno es la suma de los dos de encima. Parece sencillo, pero esconde los caminos, las combinaciones, las potencias de 2, un fractal y la sucesión de Fibonacci.",
            "descobriras": "Por qué cada número cuenta caminos, para qué sirve en álgebra y en probabilidad, y qué dibujo sale al colorear los impares.",
            "mates": "Combinatoria, números combinatorios, binomio de Newton, potencias, divisibilidad, sucesiones.",
            "nivell": "Desde 1.º de ESO; los combinatorios y el binomio, en 4.º y BTL · 15 minutos",
            "reptes": [
                ("Toca el 6 de la fila 4 (1 4 6 4 1). ¿Cuántos caminos bajan hasta él? ¿Cuánto suma la fila?",
                 "6 caminos: hay que bajar 4 pasos y elegir en cuáles 2 se va a la derecha, C(4, 2) = 6. La fila suma 16 = 2⁴, porque cada uno de los 4 pasos tiene dos opciones."),
                ("Colorea por el resto al dividir entre 2 con 32 filas. ¿Qué figura sale?",
                 "El triángulo de Sierpinski: tres copias del triángulo de arriba, con un hueco en el centro. La fila 31 es toda impar y la 32 es toda par salvo los dos unos de los extremos."),
                ("Usa la fila 3 para desarrollar (x + 2)³.",
                 "La fila 3 es 1 3 3 1: (x + 2)³ = x³ + 3·x²·2 + 3·x·2² + 2³ = x³ + 6x² + 12x + 8."),
            ],
            "vida": ["Para calcular probabilidades de tipo «cuántas caras salen en n lanzamientos»: con 4 monedas, las probabilidades de 0, 1, 2, 3 o 4 caras son 1, 4, 6, 4, 1 dieciseisavos. Es la misma fila que reparte las bolas de la máquina de Galton.",
                     "Las quinielas, la lotería y los repartos de equipos se cuentan con números combinatorios: hay C(49, 6) = 13 983 816 combinaciones de la Primitiva."],
        },
        "ca": {
            "que": "Un triangle de nombres on cadascun és la suma dels dos de sobre. Sembla senzill, però hi amaga els camins, les combinacions, les potències de 2, un fractal i la successió de Fibonacci.",
            "descobriras": "Per què cada nombre compta camins, per a què serveix en àlgebra i en probabilitat, i quin dibuix surt en acolorir els senars.",
            "mates": "Combinatòria, nombres combinatoris, binomi de Newton, potències, divisibilitat, successions.",
            "nivell": "Des de 1r d'ESO; els combinatoris i el binomi, a 4t i BTL · 15 minuts",
            "reptes": [
                ("Toca el 6 de la fila 4 (1 4 6 4 1). Quants camins baixen fins a ell? Quant suma la fila?",
                 "6 camins: cal baixar 4 passos i triar en quins 2 es va cap a la dreta, C(4, 2) = 6. La fila suma 16 = 2⁴, perquè cadascun dels 4 passos té dues opcions."),
                ("Acoloreix pel residu en dividir entre 2 amb 32 files. Quina figura surt?",
                 "El triangle de Sierpinski: tres còpies del triangle de dalt, amb un forat al centre. La fila 31 és tota senar i la 32 és tota parell llevat dels dos uns dels extrems."),
                ("Fes servir la fila 3 per desenvolupar (x + 2)³.",
                 "La fila 3 és 1 3 3 1: (x + 2)³ = x³ + 3·x²·2 + 3·x·2² + 2³ = x³ + 6x² + 12x + 8."),
            ],
            "vida": ["Per calcular probabilitats del tipus «quantes cares surten en n llançaments»: amb 4 monedes, les probabilitats de 0, 1, 2, 3 o 4 cares són 1, 4, 6, 4, 1 setzens. És la mateixa fila que reparteix les boles de la màquina de Galton.",
                     "Les travesses, la loteria i els repartiments d'equips es compten amb nombres combinatoris: hi ha C(49, 6) = 13 983 816 combinacions de la Primitiva."],
        },
        "en": {
            "que": "A triangle of numbers in which each one is the sum of the two above it. It looks simple, but it hides paths, combinations, powers of 2, a fractal and the Fibonacci sequence.",
            "descobriras": "Why each number counts paths, what it's used for in algebra and probability, and what picture appears when you colour the odd numbers.",
            "mates": "Combinatorics, binomial coefficients, the binomial theorem, powers, divisibility, sequences.",
            "nivell": "From 1st ESO; binomial coefficients and expansion, in 4th and BTL · 15 minutes",
            "reptes": [
                ("Tap the 6 in row 4 (1 4 6 4 1). How many paths lead down to it? What does the row add up to?",
                 "6 paths: you go down 4 steps and choose which 2 go right, C(4, 2) = 6. The row adds up to 16 = 2⁴, because each of the 4 steps has two options."),
                ("Colour by the remainder on division by 2 with 32 rows. What shape appears?",
                 "The Sierpinski triangle: three copies of the top triangle, with a hole in the middle. Row 31 is all odd and row 32 is all even apart from the two 1s at the ends."),
                ("Use row 3 to expand (x + 2)³.",
                 "Row 3 is 1 3 3 1: (x + 2)³ = x³ + 3·x²·2 + 3·x·2² + 2³ = x³ + 6x² + 12x + 8."),
            ],
            "vida": ["For probabilities of the kind «how many heads in n tosses»: with 4 coins, the probabilities of 0, 1, 2, 3 or 4 heads are 1, 4, 6, 4, 1 sixteenths. It's the same row that sorts the balls in Galton's board.",
                     "Lotteries and choosing teams are counted with binomial coefficients: there are C(49, 6) = 13,983,816 ways to choose 6 numbers out of 49."],
        },
    },
    "kaprekar": {
        "es": {
            "que": "Ordena las cifras de un número de mayor a menor, réstale el mismo número ordenado al revés y repite. Con cuatro cifras, empieces donde empieces, siempre acabas en 6174, y en 7 pasos como mucho.",
            "descobriras": "Por qué el proceso se estabiliza, qué tiene de especial el 6174 y qué pasa con otras cantidades de cifras.",
            "mates": "Valor posicional, restas, múltiplos de 9, procesos iterativos y puntos fijos.",
            "nivell": "Desde 1.º de ESO; la explicación, desde 3.º · 10 minutos",
            "reptes": [
                ("Empieza con 3524. ¿Cuántos pasos tarda en llegar a 6174?",
                 "3: 5432 − 2345 = 3087; 8730 − 0378 = 8352; 8532 − 2358 = 6174. Y a partir de ahí se queda quieto: 7641 − 1467 = 6174."),
                ("Haz varias restas y fíjate en los resultados. ¿Por qué todos son múltiplos de 9?",
                 "Un número y el mismo con las cifras cambiadas de orden tienen la misma suma de cifras, así que dejan el mismo resto al dividir entre 9. Su diferencia deja resto 0: es múltiplo de 9. 6174 = 9 · 686."),
                ("Cambia a 3 cifras y prueba con 721. ¿Dónde acaba?",
                 "En 495: 721 − 127 = 594; 954 − 459 = 495; y 954 − 459 = 495 otra vez. Con 3 cifras se llega a 495 en 6 pasos como mucho."),
            ],
            "vida": ["Los procesos que se repiten hasta quedarse quietos (puntos fijos) están detrás de muchos algoritmos: el de Google para ordenar páginas, los que calculan raíces cuadradas en una calculadora o los que encuentran el equilibrio de un sistema.",
                     "Las cuentas de este juego entrenan el cálculo mental con restas llevando, uno de los errores más frecuentes en ESO."],
        },
        "ca": {
            "que": "Ordena les xifres d'un nombre de més gran a més petita, resta-li el mateix nombre ordenat al revés i repeteix. Amb quatre xifres, comencis on comencis, sempre acabes a 6174, i en 7 passos com a molt.",
            "descobriras": "Per què el procés s'estabilitza, què té d'especial el 6174 i què passa amb altres quantitats de xifres.",
            "mates": "Valor posicional, restes, múltiples de 9, processos iteratius i punts fixos.",
            "nivell": "Des de 1r d'ESO; l'explicació, des de 3r · 10 minuts",
            "reptes": [
                ("Comença amb 3524. Quants passos triga a arribar a 6174?",
                 "3: 5432 − 2345 = 3087; 8730 − 0378 = 8352; 8532 − 2358 = 6174. I a partir d'aquí es queda quiet: 7641 − 1467 = 6174."),
                ("Fes diverses restes i fixa't en els resultats. Per què tots són múltiples de 9?",
                 "Un nombre i el mateix amb les xifres canviades d'ordre tenen la mateixa suma de xifres, així que deixen el mateix residu en dividir entre 9. La seva diferència deixa residu 0: és múltiple de 9. 6174 = 9 · 686."),
                ("Canvia a 3 xifres i prova amb 721. On acaba?",
                 "A 495: 721 − 127 = 594; 954 − 459 = 495; i 954 − 459 = 495 un altre cop. Amb 3 xifres s'arriba a 495 en 6 passos com a molt."),
            ],
            "vida": ["Els processos que es repeteixen fins a quedar-se quiets (punts fixos) són darrere de molts algorismes: el de Google per ordenar pàgines, els que calculen arrels quadrades en una calculadora o els que troben l'equilibri d'un sistema.",
                     "Els comptes d'aquest joc entrenen el càlcul mental amb restes portant-ne, un dels errors més freqüents a l'ESO."],
        },
        "en": {
            "que": "Arrange the digits of a number from largest to smallest, subtract the same digits in reverse order and repeat. With four digits, wherever you start you always end up at 6174, in at most 7 steps.",
            "descobriras": "Why the process settles down, what is special about 6174 and what happens with other numbers of digits.",
            "mates": "Place value, subtraction, multiples of 9, iterative processes and fixed points.",
            "nivell": "From 1st ESO; the explanation, from 3rd · 10 minutes",
            "reptes": [
                ("Start with 3524. How many steps does it take to reach 6174?",
                 "3: 5432 − 2345 = 3087; 8730 − 0378 = 8352; 8532 − 2358 = 6174. And from then on it stays put: 7641 − 1467 = 6174."),
                ("Do several subtractions and look at the results. Why are they all multiples of 9?",
                 "A number and the same digits in a different order have the same digit sum, so they leave the same remainder on division by 9. Their difference leaves remainder 0: it's a multiple of 9. 6174 = 9 · 686."),
                ("Switch to 3 digits and try 721. Where does it end?",
                 "At 495: 721 − 127 = 594; 954 − 459 = 495; and 954 − 459 = 495 again. With 3 digits you reach 495 in at most 6 steps."),
            ],
            "vida": ["Processes repeated until they stop changing (fixed points) are behind many algorithms: Google's for ranking pages, those that compute square roots in a calculator and those that find the equilibrium of a system.",
                     "The calculations in this game train mental subtraction with borrowing, one of the most common sources of mistakes in secondary school."],
        },
    },
    "trucos-cifras": {
        "es": {
            "que": "Tres trucos de magia con números: uno que siempre da 1089, unas cartas que adivinan el número que piensas y un número que, multiplicado, repite sus cifras en otro orden. Primero sorprenden; luego, se entienden.",
            "descobriras": "Que detrás de cada truco hay álgebra sencilla o el sistema binario, y cómo inventar trucos propios.",
            "mates": "Valor posicional, álgebra con letras, sistema binario, fracciones y decimales periódicos.",
            "nivell": "Desde 1.º de ESO; el álgebra, desde 2.º · 15 minutos",
            "reptes": [
                ("Haz el truco del 1089 con 532. ¿Qué resta sale? ¿Y la suma final?",
                 "532 − 235 = 297, y 297 + 792 = 1089. Con cualquier número de tres cifras cuyas cifras primera y última se diferencien al menos en 2 sale lo mismo."),
                ("Piensa el 45. ¿En qué cartas está? ¿Cómo lo adivina el truco?",
                 "En las cartas que empiezan por 32, 8, 4 y 1, porque 45 = 32 + 8 + 4 + 1, que en binario es 101101. El truco suma el primer número de cada carta elegida."),
                ("Multiplica 142857 por 2, 3 y 7. ¿Qué pasa?",
                 "142857 · 2 = 285714 y 142857 · 3 = 428571: las mismas cifras en el mismo orden circular. Pero 142857 · 7 = 999999, porque 1/7 = 0,142857… y 7 · 1/7 = 1 = 0,999999…"),
            ],
            "vida": ["Los ordenadores guardan todo en binario, como las cartas: cada carta es un bit (sí o no), y con 6 cartas se distinguen 2⁶ = 64 números.",
                     "Los trucos de este tipo son una forma excelente de introducir el álgebra: «piensa un número» es justamente usar una letra."],
        },
        "ca": {
            "que": "Tres trucs de màgia amb nombres: un que sempre dona 1089, unes cartes que endevinen el nombre que penses i un nombre que, multiplicat, repeteix les seves xifres en un altre ordre. Primer sorprenen; després, s'entenen.",
            "descobriras": "Que darrere de cada truc hi ha àlgebra senzilla o el sistema binari, i com inventar trucs propis.",
            "mates": "Valor posicional, àlgebra amb lletres, sistema binari, fraccions i decimals periòdics.",
            "nivell": "Des de 1r d'ESO; l'àlgebra, des de 2n · 15 minuts",
            "reptes": [
                ("Fes el truc del 1089 amb 532. Quina resta surt? I la suma final?",
                 "532 − 235 = 297, i 297 + 792 = 1089. Amb qualsevol nombre de tres xifres la primera i l'última xifra del qual es diferenciïn almenys en 2 surt el mateix."),
                ("Pensa el 45. A quines cartes és? Com l'endevina el truc?",
                 "A les cartes que comencen per 32, 8, 4 i 1, perquè 45 = 32 + 8 + 4 + 1, que en binari és 101101. El truc suma el primer nombre de cada carta triada."),
                ("Multiplica 142857 per 2, 3 i 7. Què passa?",
                 "142857 · 2 = 285714 i 142857 · 3 = 428571: les mateixes xifres en el mateix ordre circular. Però 142857 · 7 = 999999, perquè 1/7 = 0,142857… i 7 · 1/7 = 1 = 0,999999…"),
            ],
            "vida": ["Els ordinadors ho guarden tot en binari, com les cartes: cada carta és un bit (sí o no), i amb 6 cartes es distingeixen 2⁶ = 64 nombres.",
                     "Els trucs d'aquest tipus són una manera excel·lent d'introduir l'àlgebra: «pensa un nombre» és justament fer servir una lletra."],
        },
        "en": {
            "que": "Three number tricks: one that always gives 1089, some cards that guess the number you're thinking of and a number that, when multiplied, repeats its digits in another order. First they surprise you; then you understand them.",
            "descobriras": "That behind each trick there is simple algebra or the binary system, and how to invent your own tricks.",
            "mates": "Place value, algebra with letters, the binary system, fractions and recurring decimals.",
            "nivell": "From 1st ESO; the algebra, from 2nd · 15 minutes",
            "reptes": [
                ("Do the 1089 trick with 532. What does the subtraction give? And the final sum?",
                 "532 − 235 = 297, and 297 + 792 = 1089. Any three-digit number whose first and last digits differ by at least 2 gives the same."),
                ("Think of 45. Which cards is it on? How does the trick guess it?",
                 "On the cards starting with 32, 8, 4 and 1, because 45 = 32 + 8 + 4 + 1, which is 101101 in binary. The trick adds the first number of each chosen card."),
                ("Multiply 142857 by 2, 3 and 7. What happens?",
                 "142857 · 2 = 285714 and 142857 · 3 = 428571: the same digits in the same circular order. But 142857 · 7 = 999999, because 1/7 = 0.142857… and 7 · 1/7 = 1 = 0.999999…"),
            ],
            "vida": ["Computers store everything in binary, like the cards: each card is a bit (yes or no), and with 6 cards you can tell 2⁶ = 64 numbers apart.",
                     "Tricks like these are a great way into algebra: «think of a number» is exactly what using a letter means."],
        },
    },
    "numeros-grandes": {
        "es": {
            "que": "Un grano de trigo en la primera casilla del tablero, dos en la segunda, cuatro en la tercera… Al llegar a la última, la cantidad es tan enorme que no cabe en el mundo. Debajo, una escalera para hacerse una idea de los números gigantes.",
            "descobriras": "Lo rápido que crece algo que se dobla una y otra vez, y trucos para estimar números que no se pueden imaginar.",
            "mates": "Potencias, notación científica, estimación, órdenes de magnitud, crecimiento exponencial.",
            "nivell": "Desde 1.º de ESO · 10 minutos",
            "reptes": [
                ("Toca la casilla 11 y la 21. ¿Cuántos granos hay en cada una? Usa que 2¹⁰ ≈ 1000.",
                 "En la casilla n hay 2ⁿ⁻¹ granos: en la 11, 2¹⁰ = 1024 (unos mil); en la 21, 2²⁰ = 1 048 576 (un millón). Cada 10 casillas, multiplicar por 1000."),
                ("¿Cuántos granos hay en la última casilla? ¿Y en todo el tablero?",
                 "En la 64, 2⁶³ ≈ 9,2 · 10¹⁸. En total, 1 + 2 + 4 + … + 2⁶³ = 2⁶⁴ − 1 ≈ 1,8 · 10¹⁹. La última casilla tiene más que todas las anteriores juntas."),
                ("Si un grano pesa unos 0,025 g, ¿cuánto pesaría todo? Contando un grano por segundo, ¿cuánto se tardaría?",
                 "1,8 · 10¹⁹ · 0,025 g ≈ 4,6 · 10¹⁷ g, unos 460 000 millones de toneladas, cientos de veces la cosecha anual de trigo del mundo. Y contándolos, 1,8 · 10¹⁹ s ≈ 585 000 millones de años, unas 40 veces la edad del universo."),
            ],
            "vida": ["El interés compuesto, una epidemia sin control o un vídeo que se hace viral crecen así, multiplicando: al principio no se nota y de repente se dispara.",
                     "Las contraseñas aguantan por lo mismo: con 12 caracteres de 70 posibles hay 70¹² ≈ 1,4 · 10²² combinaciones, demasiadas para probarlas todas."],
        },
        "ca": {
            "que": "Un gra de blat a la primera casella del tauler, dos a la segona, quatre a la tercera… En arribar a l'última, la quantitat és tan enorme que no cap al món. A sota, una escala per fer-se una idea dels nombres gegants.",
            "descobriras": "Que de pressa que creix una cosa que es dobla un cop i un altre, i trucs per estimar nombres que no es poden imaginar.",
            "mates": "Potències, notació científica, estimació, ordres de magnitud, creixement exponencial.",
            "nivell": "Des de 1r d'ESO · 10 minuts",
            "reptes": [
                ("Toca la casella 11 i la 21. Quants grans hi ha a cadascuna? Fes servir que 2¹⁰ ≈ 1000.",
                 "A la casella n hi ha 2ⁿ⁻¹ grans: a l'11, 2¹⁰ = 1024 (uns mil); a la 21, 2²⁰ = 1 048 576 (un milió). Cada 10 caselles, multiplicar per 1000."),
                ("Quants grans hi ha a l'última casella? I a tot el tauler?",
                 "A la 64, 2⁶³ ≈ 9,2 · 10¹⁸. En total, 1 + 2 + 4 + … + 2⁶³ = 2⁶⁴ − 1 ≈ 1,8 · 10¹⁹. L'última casella en té més que totes les anteriors juntes."),
                ("Si un gra pesa uns 0,025 g, quant pesaria tot? Comptant un gra per segon, quant es trigaria?",
                 "1,8 · 10¹⁹ · 0,025 g ≈ 4,6 · 10¹⁷ g, uns 460 000 milions de tones, centenars de vegades la collita anual de blat del món. I comptant-los, 1,8 · 10¹⁹ s ≈ 585 000 milions d'anys, unes 40 vegades l'edat de l'univers."),
            ],
            "vida": ["L'interès compost, una epidèmia sense control o un vídeo que es fa viral creixen així, multiplicant: al principi no es nota i de sobte es dispara.",
                     "Les contrasenyes aguanten pel mateix: amb 12 caràcters de 70 possibles hi ha 70¹² ≈ 1,4 · 10²² combinacions, massa per provar-les totes."],
        },
        "en": {
            "que": "One grain of wheat on the first square of the board, two on the second, four on the third… By the last square the amount is so huge it wouldn't fit in the world. Below, a ladder to get a feel for giant numbers.",
            "descobriras": "How fast something grows when it doubles over and over, and tricks for estimating numbers you can't picture.",
            "mates": "Powers, standard form, estimation, orders of magnitude, exponential growth.",
            "nivell": "From 1st ESO · 10 minutes",
            "reptes": [
                ("Tap square 11 and square 21. How many grains are on each? Use 2¹⁰ ≈ 1000.",
                 "Square n has 2ⁿ⁻¹ grains: square 11 has 2¹⁰ = 1024 (about a thousand); square 21 has 2²⁰ = 1,048,576 (a million). Every 10 squares, multiply by 1000."),
                ("How many grains are on the last square? And on the whole board?",
                 "Square 64 has 2⁶³ ≈ 9.2 · 10¹⁸. In total, 1 + 2 + 4 + … + 2⁶³ = 2⁶⁴ − 1 ≈ 1.8 · 10¹⁹. The last square has more than all the others put together."),
                ("If a grain weighs about 0.025 g, how much would it all weigh? Counting one grain a second, how long would it take?",
                 "1.8 · 10¹⁹ · 0.025 g ≈ 4.6 · 10¹⁷ g, about 460 billion tonnes, hundreds of times the world's yearly wheat harvest. And counting them would take 1.8 · 10¹⁹ s ≈ 585 billion years, about 40 times the age of the universe."),
            ],
            "vida": ["Compound interest, an uncontrolled epidemic or a video going viral grow like this, by multiplying: at first you don't notice, and then it explodes.",
                     "Passwords hold up for the same reason: with 12 characters from 70 possible ones there are 70¹² ≈ 1.4 · 10²² combinations, too many to try them all."],
        },
    },
    "collatz": {
        "es": {
            "que": "Una regla que cabe en una línea: si el número es par, divídelo entre 2; si es impar, multiplícalo por 3 y súmale 1. Todos los números que se han probado acaban en 1, pero nadie ha conseguido demostrar que pase siempre.",
            "descobriras": "Cómo suben y bajan las trayectorias, qué números tardan más y por qué un problema tan fácil de enunciar es tan difícil.",
            "mates": "Números pares e impares, sucesiones definidas por recurrencia, gráficas, conjeturas y demostraciones.",
            "nivell": "Desde 1.º de ESO · 10 minutos",
            "reptes": [
                ("Haz a mano el 7. ¿Cuántos pasos tarda en llegar a 1? ¿Hasta dónde sube?",
                 "7, 22, 11, 34, 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, 4, 2, 1: 16 pasos, y sube hasta 52."),
                ("Prueba con 64 y con 63. ¿Por qué uno baja enseguida y el otro no?",
                 "64 = 2⁶ baja en 6 pasos, dividiendo siempre entre 2. 63 tarda 107 pasos y sube hasta 9232, porque al ser impar sube, y lo que sale vuelve a ser impar tras dividir una vez."),
                ("Si n es impar, ¿3n + 1 es par o impar? ¿Qué quiere decir eso para el paso siguiente?",
                 "Siempre par: un impar por 3 es impar, y más 1 es par. Así que después de subir siempre se divide al menos una vez: un paso impar multiplica más o menos por 3/2, no por 3."),
            ],
            "vida": ["Es un ejemplo perfecto para entender qué es una conjetura: algo que se ha comprobado en trillones de casos y aun así no se sabe si es verdad. Con un solo contraejemplo caería.",
                     "En esta web hay dos notas sobre Collatz, y es un tema de investigación de su autor, con un artículo en arXiv."],
        },
        "ca": {
            "que": "Una regla que cap en una línia: si el nombre és parell, divideix-lo entre 2; si és senar, multiplica'l per 3 i suma-hi 1. Tots els nombres que s'han provat acaben a 1, però ningú no ha aconseguit demostrar que passi sempre.",
            "descobriras": "Com pugen i baixen les trajectòries, quins nombres triguen més i per què un problema tan fàcil d'enunciar és tan difícil.",
            "mates": "Nombres parells i senars, successions definides per recurrència, gràfiques, conjectures i demostracions.",
            "nivell": "Des de 1r d'ESO · 10 minuts",
            "reptes": [
                ("Fes a mà el 7. Quants passos triga a arribar a 1? Fins on puja?",
                 "7, 22, 11, 34, 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, 4, 2, 1: 16 passos, i puja fins a 52."),
                ("Prova amb 64 i amb 63. Per què un baixa de seguida i l'altre no?",
                 "64 = 2⁶ baixa en 6 passos, dividint sempre entre 2. 63 triga 107 passos i puja fins a 9232, perquè com que és senar puja, i el que surt torna a ser senar després de dividir un cop."),
                ("Si n és senar, 3n + 1 és parell o senar? Què vol dir això per al pas següent?",
                 "Sempre parell: un senar per 3 és senar, i més 1 és parell. Així que després de pujar sempre es divideix almenys una vegada: un pas senar multiplica més o menys per 3/2, no per 3."),
            ],
            "vida": ["És un exemple perfecte per entendre què és una conjectura: una cosa que s'ha comprovat en trilions de casos i tot i així no se sap si és veritat. Amb un sol contraexemple cauria.",
                     "En aquesta web hi ha dues notes sobre Collatz, i és un tema de recerca del seu autor, amb un article a arXiv."],
        },
        "en": {
            "que": "A rule that fits on one line: if the number is even, halve it; if it's odd, multiply by 3 and add 1. Every number ever tried ends at 1, but nobody has managed to prove that it always happens.",
            "descobriras": "How the trajectories rise and fall, which numbers take longest and why a problem so easy to state is so hard.",
            "mates": "Even and odd numbers, sequences defined by recurrence, graphs, conjectures and proofs.",
            "nivell": "From 1st ESO · 10 minutes",
            "reptes": [
                ("Work out 7 by hand. How many steps does it take to reach 1? How high does it go?",
                 "7, 22, 11, 34, 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, 4, 2, 1: 16 steps, and it climbs to 52."),
                ("Try 64 and 63. Why does one come straight down and the other doesn't?",
                 "64 = 2⁶ comes down in 6 steps, halving every time. 63 takes 107 steps and climbs to 9232, because being odd it goes up, and what comes out is odd again after a single halving."),
                ("If n is odd, is 3n + 1 even or odd? What does that mean for the next step?",
                 "Always even: an odd number times 3 is odd, and plus 1 is even. So after going up you always halve at least once: an odd step multiplies by roughly 3/2, not 3."),
            ],
            "vida": ["It's a perfect example of what a conjecture is: something checked in trillions of cases that we still don't know is true. A single counterexample would bring it down.",
                     "This site has two notes on Collatz, and it's one of its author's research topics, with a paper on arXiv."],
        },
    },
    "benford": {
        "es": {
            "que": "En muchas listas de datos reales, la primera cifra es un 1 casi un tercio de las veces y un 9 menos de una vez de cada veinte. Compara listas de números con la ley de Benford y descubre cuáles la cumplen.",
            "descobriras": "Por qué los números que crecen multiplicando prefieren empezar por 1, y cómo se usa eso para cazar datos inventados.",
            "mates": "Frecuencias y porcentajes, diagramas de barras, potencias, logaritmos, escalas.",
            "nivell": "Desde 2.º de ESO; los logaritmos, en 4.º y BTL · 10 minutos",
            "reptes": [
                ("Elige «Potencias de 2» con 1000 números. ¿Qué porcentaje empieza por 1? ¿Se parece a Benford?",
                 "Casi exactamente un 30 %, como dice la ley (30,1 %). Las potencias de 2 la cumplen cada vez mejor cuantas más se toman."),
                ("Ahora «Al azar (1–999)». ¿Cumple la ley? ¿Por qué?",
                 "No: cada cifra sale más o menos un 11 % de las veces (1/9), porque del 1 al 999 hay exactamente 111 números que empiezan por cada cifra. Los datos en un rango fijo no siguen Benford."),
                ("Si todos los precios de una tienda se multiplican por 2, ¿qué les pasa a los que empezaban por 5, 6, 7, 8 o 9?",
                 "Pasan a empezar por 1 (por ejemplo, 5 → 10, 9 → 18). Para que la distribución no cambie al cambiar de unidades, el 1 tiene que ser tan probable como el 5, 6, 7, 8 y 9 juntos: log 2 ≈ 0,301 = log 10 − log 5."),
            ],
            "vida": ["Hacienda, auditores y científicos usan la ley de Benford como señal de alarma: unas cuentas o unos datos que se apartan mucho pueden estar manipulados, aunque eso por sí solo no es una prueba.",
                     "La cumplen las poblaciones de los municipios, las superficies de los países, los precios de la bolsa o las constantes físicas: datos que abarcan muchos órdenes de magnitud."],
        },
        "ca": {
            "que": "En moltes llistes de dades reals, la primera xifra és un 1 gairebé un terç de les vegades i un 9 menys d'una vegada de cada vint. Compara llistes de nombres amb la llei de Benford i descobreix quines la compleixen.",
            "descobriras": "Per què els nombres que creixen multiplicant prefereixen començar per 1, i com es fa servir això per caçar dades inventades.",
            "mates": "Freqüències i percentatges, diagrames de barres, potències, logaritmes, escales.",
            "nivell": "Des de 2n d'ESO; els logaritmes, a 4t i BTL · 10 minuts",
            "reptes": [
                ("Tria «Potències de 2» amb 1000 nombres. Quin percentatge comença per 1? S'assembla a Benford?",
                 "Gairebé exactament un 30 %, com diu la llei (30,1 %). Les potències de 2 la compleixen cada vegada millor com més se'n prenen."),
                ("Ara «A l'atzar (1–999)». Compleix la llei? Per què?",
                 "No: cada xifra surt més o menys un 11 % de les vegades (1/9), perquè de l'1 al 999 hi ha exactament 111 nombres que comencen per cada xifra. Les dades en un rang fix no segueixen Benford."),
                ("Si tots els preus d'una botiga es multipliquen per 2, què els passa als que començaven per 5, 6, 7, 8 o 9?",
                 "Passen a començar per 1 (per exemple, 5 → 10, 9 → 18). Perquè la distribució no canviï en canviar d'unitats, l'1 ha de ser tan probable com el 5, 6, 7, 8 i 9 junts: log 2 ≈ 0,301 = log 10 − log 5."),
            ],
            "vida": ["Hisenda, auditors i científics fan servir la llei de Benford com a senyal d'alarma: uns comptes o unes dades que se n'aparten molt poden estar manipulats, tot i que això sol no és una prova.",
                     "La compleixen les poblacions dels municipis, les superfícies dels països, els preus de la borsa o les constants físiques: dades que abasten molts ordres de magnitud."],
        },
        "en": {
            "que": "In many lists of real data, the first digit is a 1 almost a third of the time and a 9 less than one time in twenty. Compare lists of numbers with Benford's law and find out which ones follow it.",
            "descobriras": "Why numbers that grow by multiplying prefer to start with 1, and how that is used to catch made-up data.",
            "mates": "Frequencies and percentages, bar charts, powers, logarithms, scales.",
            "nivell": "From 2nd ESO; logarithms, in 4th and BTL · 10 minutes",
            "reptes": [
                ("Choose «Powers of 2» with 1000 numbers. What percentage starts with 1? Does it look like Benford?",
                 "Almost exactly 30 %, as the law says (30.1 %). Powers of 2 fit it better and better the more of them you take."),
                ("Now «Random (1–999)». Does it follow the law? Why?",
                 "No: each digit comes up about 11 % of the time (1/9), because from 1 to 999 there are exactly 111 numbers starting with each digit. Data within a fixed range don't follow Benford."),
                ("If every price in a shop is doubled, what happens to the ones that started with 5, 6, 7, 8 or 9?",
                 "They now start with 1 (for example 5 → 10, 9 → 18). For the distribution not to change when the units change, 1 must be as likely as 5, 6, 7, 8 and 9 together: log 2 ≈ 0.301 = log 10 − log 5."),
            ],
            "vida": ["Tax offices, auditors and scientists use Benford's law as a warning sign: accounts or data that stray far from it may have been tampered with, although that alone is not proof.",
                     "Town populations, the areas of countries, share prices and physical constants follow it: data that span many orders of magnitude."],
        },
    },
    "cumpleanos": {
        "es": {
            "que": "¿Cuántas personas hacen falta para que sea más probable que no que dos cumplan años el mismo día? La intuición dice que unas 180, pero bastan 23. Compruébalo con grupos al azar o con tu propia clase.",
            "descobriras": "Por qué nuestra intuición falla con las coincidencias y cómo se calcula una probabilidad pasando por el suceso contrario.",
            "mates": "Probabilidad, regla del producto, suceso contrario, combinaciones de parejas, simulación.",
            "nivell": "Desde 3.º de ESO · 15 minutos",
            "reptes": [
                ("Pon 23 personas y pulsa «Simular 1000». ¿En qué porcentaje de grupos coinciden dos?",
                 "En la mitad, más o menos: la probabilidad exacta es 50,7 %. Con 30 personas sube al 70,6 % y con 50, al 97 %."),
                ("¿Cuántas personas hacen falta para tener un 99 % de probabilidad?",
                 "57. A partir de 70 la probabilidad pasa del 99,9 %."),
                ("En un grupo de 23, ¿qué probabilidad hay de que alguien cumpla años el mismo día que tú?",
                 "Mucho menos: 1 − (364/365)²² ≈ 5,9 %. La paradoja sale porque no importa qué pareja coincida, y con 23 personas hay 253 parejas."),
            ],
            "vida": ["Los informáticos la tienen en cuenta en seguridad: es el «ataque del cumpleaños», que busca dos documentos con la misma huella digital (hash) mucho antes de lo que parece.",
                     "Explica por qué nos sorprenden tanto las coincidencias: encontrarse a un conocido de viaje es improbable para una persona concreta, pero muy probable que le pase a alguien."],
        },
        "ca": {
            "que": "Quantes persones calen perquè sigui més probable que sí que no que dues facin anys el mateix dia? La intuïció diu que unes 180, però n'hi ha prou amb 23. Comprova-ho amb grups a l'atzar o amb la teva classe.",
            "descobriras": "Per què la intuïció falla amb les coincidències i com es calcula una probabilitat passant pel succés contrari.",
            "mates": "Probabilitat, regla del producte, succés contrari, combinacions de parelles, simulació.",
            "nivell": "Des de 3r d'ESO · 15 minuts",
            "reptes": [
                ("Posa 23 persones i prem «Simula 1000». En quin percentatge de grups en coincideixen dues?",
                 "En la meitat, més o menys: la probabilitat exacta és 50,7 %. Amb 30 persones puja al 70,6 % i amb 50, al 97 %."),
                ("Quantes persones calen per tenir un 99 % de probabilitat?",
                 "57. A partir de 70 la probabilitat passa del 99,9 %."),
                ("En un grup de 23, quina probabilitat hi ha que algú faci anys el mateix dia que tu?",
                 "Molt menys: 1 − (364/365)²² ≈ 5,9 %. La paradoxa surt perquè no importa quina parella coincideixi, i amb 23 persones hi ha 253 parelles."),
            ],
            "vida": ["Els informàtics la tenen en compte en seguretat: és l'«atac de l'aniversari», que busca dos documents amb la mateixa empremta digital (hash) molt abans del que sembla.",
                     "Explica per què ens sorprenen tant les coincidències: trobar-se un conegut de viatge és improbable per a una persona concreta, però és molt probable que li passi a algú."],
        },
        "en": {
            "que": "How many people do you need for it to be more likely than not that two share a birthday? Intuition says about 180, but 23 is enough. Check it with random groups or with your own class.",
            "descobriras": "Why our intuition fails with coincidences and how to work out a probability by way of the opposite event.",
            "mates": "Probability, the product rule, complementary events, counting pairs, simulation.",
            "nivell": "From 3rd ESO · 15 minutes",
            "reptes": [
                ("Set 23 people and press «Simulate 1000». In what percentage of groups do two share a birthday?",
                 "About half: the exact probability is 50.7 %. With 30 people it rises to 70.6 % and with 50, to 97 %."),
                ("How many people do you need for a 99 % probability?",
                 "57. From 70 on, the probability is over 99.9 %."),
                ("In a group of 23, what is the probability that someone has the same birthday as you?",
                 "Much lower: 1 − (364/365)²² ≈ 5.9 %. The paradox arises because it doesn't matter which pair coincides, and with 23 people there are 253 pairs."),
            ],
            "vida": ["Computer scientists take it into account in security: the «birthday attack» finds two documents with the same digital fingerprint (hash) much sooner than you'd expect.",
                     "It explains why coincidences surprise us so much: bumping into someone you know on holiday is unlikely for any one person, but very likely to happen to somebody."],
        },
    },
}

FONS = {
    "pi": {
        "es": r"""
      <h3>Montecarlo: cuánto se equivoca</h3>
      <p>Cada punto cae en el cuarto de círculo con probabilidad \(p = \tfrac\pi4\). Si de \(N\) puntos caen \(K\), la estimación es \(\hat\pi = 4K/N\). Como \(K\) sigue una binomial, \[\sigma(\hat\pi) = 4\sqrt{\frac{p(1 - p)}{N}} \approx \frac{1{,}64}{\sqrt N}.\] Con \(N = 1000\), \(\sigma \approx 0{,}052\); con \(N = 10^6\), \(\approx 0{,}0016\). Cada cifra nueva cuesta multiplicar \(N\) por 100.</p>
      <h3>Arquímedes: doblar los lados</h3>
      <p>Con un círculo de diámetro 1, el perímetro del polígono inscrito de \(n\) lados es \(b_n = n\sin\frac\pi n\) y el del circunscrito, \(a_n = n\tan\frac\pi n\), y \(b_n < \pi < a_n\). Al doblar los lados no hace falta trigonometría: \[a_{2n} = \frac{2a_n b_n}{a_n + b_n},\qquad b_{2n} = \sqrt{a_{2n}\, b_n}.\] Empezando por el hexágono (\(a_6 = 2\sqrt3\), \(b_6 = 3\)) y doblando cuatro veces se llega a 96 lados. El error baja a la cuarta parte cada vez que se doblan los lados.</p>
      <h3>De dónde sale la serie de Leibniz</h3>
      <p>Para \(|x| < 1\), \(\frac{1}{1 + x^2} = 1 - x^2 + x^4 - \cdots\). Integrando de 0 a \(x\): \[\arctan x = x - \frac{x^3}{3} + \frac{x^5}{5} - \cdots,\] y con \(x = 1\), \(\tfrac\pi4 = 1 - \tfrac13 + \tfrac15 - \cdots\). Es una serie alternada: el error después de \(N\) términos es menor que el primer término que falta, \(\tfrac{4}{2N + 1}\).</p>
      <h3>Más deprisa</h3>
      <p>En la de Nilakantha, \(\pi = 3 + \tfrac{4}{2\cdot3\cdot4} - \tfrac{4}{4\cdot5\cdot6} + \cdots\), los términos bajan como \(1/k^3\). Mucho mejor es la fórmula de Machin (1706), \[\frac\pi4 = 4\arctan\frac15 - \arctan\frac1{239},\] con la que calculó 100 cifras a mano: con \(x = 1/5\) cada término de la serie es unas 25 veces menor que el anterior. Los récords actuales (cientos de billones de cifras) usan series del tipo de Ramanujan, que ganan unas 14 cifras por término.</p>
""",
        "ca": r"""
      <h3>Montecarlo: quant s'equivoca</h3>
      <p>Cada punt cau al quart de cercle amb probabilitat \(p = \tfrac\pi4\). Si de \(N\) punts n'hi cauen \(K\), l'estimació és \(\hat\pi = 4K/N\). Com que \(K\) segueix una binomial, \[\sigma(\hat\pi) = 4\sqrt{\frac{p(1 - p)}{N}} \approx \frac{1{,}64}{\sqrt N}.\] Amb \(N = 1000\), \(\sigma \approx 0{,}052\); amb \(N = 10^6\), \(\approx 0{,}0016\). Cada xifra nova costa multiplicar \(N\) per 100.</p>
      <h3>Arquimedes: doblar els costats</h3>
      <p>Amb un cercle de diàmetre 1, el perímetre del polígon inscrit de \(n\) costats és \(b_n = n\sin\frac\pi n\) i el del circumscrit, \(a_n = n\tan\frac\pi n\), i \(b_n < \pi < a_n\). En doblar els costats no cal trigonometria: \[a_{2n} = \frac{2a_n b_n}{a_n + b_n},\qquad b_{2n} = \sqrt{a_{2n}\, b_n}.\] Començant per l'hexàgon (\(a_6 = 2\sqrt3\), \(b_6 = 3\)) i doblant quatre vegades s'arriba a 96 costats. L'error baixa a la quarta part cada vegada que es doblen els costats.</p>
      <h3>D'on surt la sèrie de Leibniz</h3>
      <p>Per a \(|x| < 1\), \(\frac{1}{1 + x^2} = 1 - x^2 + x^4 - \cdots\). Integrant de 0 a \(x\): \[\arctan x = x - \frac{x^3}{3} + \frac{x^5}{5} - \cdots,\] i amb \(x = 1\), \(\tfrac\pi4 = 1 - \tfrac13 + \tfrac15 - \cdots\). És una sèrie alternada: l'error després de \(N\) termes és menor que el primer terme que falta, \(\tfrac{4}{2N + 1}\).</p>
      <h3>Més de pressa</h3>
      <p>A la de Nilakantha, \(\pi = 3 + \tfrac{4}{2\cdot3\cdot4} - \tfrac{4}{4\cdot5\cdot6} + \cdots\), els termes baixen com \(1/k^3\). Molt millor és la fórmula de Machin (1706), \[\frac\pi4 = 4\arctan\frac15 - \arctan\frac1{239},\] amb què va calcular 100 xifres a mà: amb \(x = 1/5\) cada terme de la sèrie és unes 25 vegades menor que l'anterior. Els rècords actuals (centenars de bilions de xifres) fan servir sèries del tipus de Ramanujan, que guanyen unes 14 xifres per terme.</p>
""",
        "en": r"""
      <h3>Monte Carlo: how wrong it is</h3>
      <p>Each point lands in the quarter circle with probability \(p = \tfrac\pi4\). If \(K\) of \(N\) points land there, the estimate is \(\hat\pi = 4K/N\). Since \(K\) is binomial, \[\sigma(\hat\pi) = 4\sqrt{\frac{p(1 - p)}{N}} \approx \frac{1.64}{\sqrt N}.\] With \(N = 1000\), \(\sigma \approx 0.052\); with \(N = 10^6\), \(\approx 0.0016\). Each new digit costs multiplying \(N\) by 100.</p>
      <h3>Archimedes: doubling the sides</h3>
      <p>For a circle of diameter 1, the perimeter of the inscribed \(n\)-gon is \(b_n = n\sin\frac\pi n\) and that of the circumscribed one \(a_n = n\tan\frac\pi n\), with \(b_n < \pi < a_n\). Doubling the sides needs no trigonometry: \[a_{2n} = \frac{2a_n b_n}{a_n + b_n},\qquad b_{2n} = \sqrt{a_{2n}\, b_n}.\] Starting from the hexagon (\(a_6 = 2\sqrt3\), \(b_6 = 3\)) and doubling four times gives 96 sides. The error drops to a quarter each time the sides are doubled.</p>
      <h3>Where Leibniz's series comes from</h3>
      <p>For \(|x| < 1\), \(\frac{1}{1 + x^2} = 1 - x^2 + x^4 - \cdots\). Integrating from 0 to \(x\): \[\arctan x = x - \frac{x^3}{3} + \frac{x^5}{5} - \cdots,\] and with \(x = 1\), \(\tfrac\pi4 = 1 - \tfrac13 + \tfrac15 - \cdots\). It's an alternating series: the error after \(N\) terms is less than the first missing term, \(\tfrac{4}{2N + 1}\).</p>
      <h3>Faster</h3>
      <p>In Nilakantha's, \(\pi = 3 + \tfrac{4}{2\cdot3\cdot4} - \tfrac{4}{4\cdot5\cdot6} + \cdots\), the terms shrink like \(1/k^3\). Far better is Machin's formula (1706), \[\frac\pi4 = 4\arctan\frac15 - \arctan\frac1{239},\] with which he computed 100 digits by hand: with \(x = 1/5\) each term of the series is about 25 times smaller than the one before. Today's records (hundreds of trillions of digits) use Ramanujan-type series, which gain about 14 digits per term.</p>
""",
    },
    "numero-aureo": {
        "es": r"""
      <h3>El número y su ecuación</h3>
      <p>Un segmento está dividido en proporción áurea si el todo es a la parte grande como la grande a la pequeña: \(\tfrac{a + b}{a} = \tfrac ab = \varphi\). Eso da \(1 + \tfrac1\varphi = \varphi\), es decir, \(\varphi^2 = \varphi + 1\), con solución positiva \[\varphi = \frac{1 + \sqrt5}{2} \approx 1{,}6180.\] Multiplicando la ecuación por \(\varphi^{n}\): \(\varphi^{n+2} = \varphi^{n+1} + \varphi^n\), la misma regla que Fibonacci.</p>
      <h3>Fibonacci y φ: la fórmula de Binet</h3>
      <p>Con \(F_1 = F_2 = 1\) y \(F_{n+2} = F_{n+1} + F_n\), \[F_n = \frac{\varphi^n - \psi^n}{\sqrt5},\qquad \psi = \frac{1 - \sqrt5}{2} \approx -0{,}618.\] Como \(|\psi| < 1\), \(\psi^n \to 0\) y \(\tfrac{F_{n+1}}{F_n} \to \varphi\). Los cocientes quedan alternativamente por encima y por debajo porque \(\psi\) es negativo.</p>
      <h3>El más irracional</h3>
      <p>La fracción continua de \(\varphi\) es \(1 + \cfrac{1}{1 + \cfrac{1}{1 + \cdots}}\), con todos los términos iguales a 1, los más pequeños posibles. Por eso sus mejores aproximaciones, los cocientes de Fibonacci, son las peores entre los irracionales: \(\left|\varphi - \tfrac pq\right|\) no baja de \(\tfrac{1}{\sqrt5\,q^2}\) aproximadamente (teorema de Hurwitz). Un ángulo de giro que no se parece a ninguna fracción sencilla nunca alinea las semillas.</p>
      <h3>El ángulo de oro y el modelo de Vogel</h3>
      <p>El ángulo es \(360^\circ\left(1 - \tfrac1\varphi\right) = \tfrac{360^\circ}{\varphi^2} \approx 137{,}508^\circ\). En el modelo de Vogel la semilla \(n\) va en ángulo \(n\cdot137{,}5^\circ\) y radio \(c\sqrt n\): así cada semilla ocupa la misma área, porque el área del disco de radio \(c\sqrt n\) crece como \(n\). Las espirales que se ven siguen semillas cuyos números difieren en un número de Fibonacci \(F_k\), porque \(F_k\cdot137{,}5^\circ\) es casi un número entero de vueltas.</p>
""",
        "ca": r"""
      <h3>El nombre i la seva equació</h3>
      <p>Un segment està dividit en proporció àuria si el tot és a la part gran com la gran a la petita: \(\tfrac{a + b}{a} = \tfrac ab = \varphi\). Això dona \(1 + \tfrac1\varphi = \varphi\), és a dir, \(\varphi^2 = \varphi + 1\), amb solució positiva \[\varphi = \frac{1 + \sqrt5}{2} \approx 1{,}6180.\] Multiplicant l'equació per \(\varphi^{n}\): \(\varphi^{n+2} = \varphi^{n+1} + \varphi^n\), la mateixa regla que Fibonacci.</p>
      <h3>Fibonacci i φ: la fórmula de Binet</h3>
      <p>Amb \(F_1 = F_2 = 1\) i \(F_{n+2} = F_{n+1} + F_n\), \[F_n = \frac{\varphi^n - \psi^n}{\sqrt5},\qquad \psi = \frac{1 - \sqrt5}{2} \approx -0{,}618.\] Com que \(|\psi| < 1\), \(\psi^n \to 0\) i \(\tfrac{F_{n+1}}{F_n} \to \varphi\). Els quocients queden alternativament per sobre i per sota perquè \(\psi\) és negatiu.</p>
      <h3>El més irracional</h3>
      <p>La fracció contínua de \(\varphi\) és \(1 + \cfrac{1}{1 + \cfrac{1}{1 + \cdots}}\), amb tots els termes iguals a 1, els més petits possibles. Per això les seves millors aproximacions, els quocients de Fibonacci, són les pitjors entre els irracionals: \(\left|\varphi - \tfrac pq\right|\) no baixa de \(\tfrac{1}{\sqrt5\,q^2}\) aproximadament (teorema de Hurwitz). Un angle de gir que no s'assembla a cap fracció senzilla no alinea mai les llavors.</p>
      <h3>L'angle d'or i el model de Vogel</h3>
      <p>L'angle és \(360^\circ\left(1 - \tfrac1\varphi\right) = \tfrac{360^\circ}{\varphi^2} \approx 137{,}508^\circ\). Al model de Vogel la llavor \(n\) va en angle \(n\cdot137{,}5^\circ\) i radi \(c\sqrt n\): així cada llavor ocupa la mateixa àrea, perquè l'àrea del disc de radi \(c\sqrt n\) creix com \(n\). Les espirals que es veuen segueixen llavors els números de les quals difereixen en un nombre de Fibonacci \(F_k\), perquè \(F_k\cdot137{,}5^\circ\) és gairebé un nombre enter de voltes.</p>
""",
        "en": r"""
      <h3>The number and its equation</h3>
      <p>A segment is divided in the golden ratio if the whole is to the larger part as the larger part is to the smaller: \(\tfrac{a + b}{a} = \tfrac ab = \varphi\). That gives \(1 + \tfrac1\varphi = \varphi\), that is, \(\varphi^2 = \varphi + 1\), with positive solution \[\varphi = \frac{1 + \sqrt5}{2} \approx 1.6180.\] Multiplying the equation by \(\varphi^{n}\): \(\varphi^{n+2} = \varphi^{n+1} + \varphi^n\), the same rule as Fibonacci.</p>
      <h3>Fibonacci and φ: Binet's formula</h3>
      <p>With \(F_1 = F_2 = 1\) and \(F_{n+2} = F_{n+1} + F_n\), \[F_n = \frac{\varphi^n - \psi^n}{\sqrt5},\qquad \psi = \frac{1 - \sqrt5}{2} \approx -0.618.\] Since \(|\psi| < 1\), \(\psi^n \to 0\) and \(\tfrac{F_{n+1}}{F_n} \to \varphi\). The ratios fall alternately above and below because \(\psi\) is negative.</p>
      <h3>The most irrational</h3>
      <p>The continued fraction of \(\varphi\) is \(1 + \cfrac{1}{1 + \cfrac{1}{1 + \cdots}}\), with every term equal to 1, the smallest possible. That's why its best approximations, the Fibonacci ratios, are the worst among irrationals: \(\left|\varphi - \tfrac pq\right|\) doesn't get much below \(\tfrac{1}{\sqrt5\,q^2}\) (Hurwitz's theorem). A turning angle that isn't close to any simple fraction never lines the seeds up.</p>
      <h3>The golden angle and Vogel's model</h3>
      <p>The angle is \(360^\circ\left(1 - \tfrac1\varphi\right) = \tfrac{360^\circ}{\varphi^2} \approx 137.508^\circ\). In Vogel's model seed \(n\) sits at angle \(n\cdot137.5^\circ\) and radius \(c\sqrt n\): that way every seed takes up the same area, because the area of the disc of radius \(c\sqrt n\) grows like \(n\). The visible spirals follow seeds whose numbers differ by a Fibonacci number \(F_k\), because \(F_k\cdot137.5^\circ\) is almost a whole number of turns.</p>
""",
    },
    "triangulo-pascal": {
        "es": r"""
      <h3>Por qué cuenta caminos</h3>
      <p>A la casilla \((n, k)\) (fila \(n\), posición \(k\), contando desde 0) se llega bajando \(n\) pasos, \(k\) de ellos a la derecha. Elegir cuáles da \[\binom nk = \frac{n!}{k!\,(n - k)!}.\] Como el último paso viene de \((n-1, k-1)\) o de \((n-1, k)\), \[\binom nk = \binom{n-1}{k-1} + \binom{n-1}{k},\] que es la regla de sumar los dos de encima.</p>
      <h3>El binomio de Newton</h3>
      <p>Al desarrollar \((a + b)^n = (a + b)(a + b)\cdots(a + b)\), cada término sale de elegir \(a\) o \(b\) en cada paréntesis. El término \(a^{n-k}b^k\) aparece tantas veces como maneras hay de elegir los \(k\) paréntesis de los que sale \(b\): \[(a + b)^n = \sum_{k=0}^{n}\binom nk a^{n-k}b^k.\] Con \(a = b = 1\) sale que la fila \(n\) suma \(2^n\); con \(a = 1,\ b = -1\), que la suma alternada es 0.</p>
      <h3>Los impares y Sierpinski</h3>
      <p>El teorema de Lucas dice que \(\binom nk\) es impar si y solo si cada cifra binaria de \(k\) es menor o igual que la de \(n\). Por ejemplo, \(n = 31 = 11111_2\) hace impares a todos los de su fila. Esto produce el patrón autosemejante: las filas \(0\) a \(2^m - 1\) se repiten dos veces debajo, separadas por un triángulo de pares. Con un primo \(p\) pasa lo mismo cambiando 2 por \(p\).</p>
      <h3>Fibonacci en las diagonales</h3>
      <p>La diagonal que empieza en la fila \(n\) suma \[\sum_{k\ge0}\binom{n-k}{k} = F_{n+1}.\] Se demuestra con la regla de Pascal: cada diagonal es la suma de las dos anteriores, como Fibonacci. Es también el número de maneras de subir una escalera de \(n\) peldaños de uno en uno o de dos en dos.</p>
""",
        "ca": r"""
      <h3>Per què compta camins</h3>
      <p>A la casella \((n, k)\) (fila \(n\), posició \(k\), comptant des de 0) s'hi arriba baixant \(n\) passos, \(k\) dels quals cap a la dreta. Triar quins dona \[\binom nk = \frac{n!}{k!\,(n - k)!}.\] Com que l'últim pas ve de \((n-1, k-1)\) o de \((n-1, k)\), \[\binom nk = \binom{n-1}{k-1} + \binom{n-1}{k},\] que és la regla de sumar els dos de sobre.</p>
      <h3>El binomi de Newton</h3>
      <p>En desenvolupar \((a + b)^n = (a + b)(a + b)\cdots(a + b)\), cada terme surt de triar \(a\) o \(b\) a cada parèntesi. El terme \(a^{n-k}b^k\) apareix tantes vegades com maneres hi ha de triar els \(k\) parèntesis dels quals surt \(b\): \[(a + b)^n = \sum_{k=0}^{n}\binom nk a^{n-k}b^k.\] Amb \(a = b = 1\) surt que la fila \(n\) suma \(2^n\); amb \(a = 1,\ b = -1\), que la suma alternada és 0.</p>
      <h3>Els senars i Sierpinski</h3>
      <p>El teorema de Lucas diu que \(\binom nk\) és senar si i només si cada xifra binària de \(k\) és més petita o igual que la de \(n\). Per exemple, \(n = 31 = 11111_2\) fa senars tots els de la seva fila. Això produeix el patró autosemblant: les files \(0\) a \(2^m - 1\) es repeteixen dues vegades a sota, separades per un triangle de parells. Amb un primer \(p\) passa el mateix canviant 2 per \(p\).</p>
      <h3>Fibonacci a les diagonals</h3>
      <p>La diagonal que comença a la fila \(n\) suma \[\sum_{k\ge0}\binom{n-k}{k} = F_{n+1}.\] Es demostra amb la regla de Pascal: cada diagonal és la suma de les dues anteriors, com Fibonacci. És també el nombre de maneres de pujar una escala de \(n\) graons d'un en un o de dos en dos.</p>
""",
        "en": r"""
      <h3>Why it counts paths</h3>
      <p>Square \((n, k)\) (row \(n\), position \(k\), counting from 0) is reached by going down \(n\) steps, \(k\) of them to the right. Choosing which gives \[\binom nk = \frac{n!}{k!\,(n - k)!}.\] Since the last step comes from \((n-1, k-1)\) or \((n-1, k)\), \[\binom nk = \binom{n-1}{k-1} + \binom{n-1}{k},\] which is the rule of adding the two above.</p>
      <h3>The binomial theorem</h3>
      <p>Expanding \((a + b)^n = (a + b)(a + b)\cdots(a + b)\), each term comes from choosing \(a\) or \(b\) in each bracket. The term \(a^{n-k}b^k\) appears as many times as there are ways of choosing the \(k\) brackets that give \(b\): \[(a + b)^n = \sum_{k=0}^{n}\binom nk a^{n-k}b^k.\] With \(a = b = 1\) you get that row \(n\) adds up to \(2^n\); with \(a = 1,\ b = -1\), that the alternating sum is 0.</p>
      <h3>Odd numbers and Sierpinski</h3>
      <p>Lucas's theorem says that \(\binom nk\) is odd if and only if every binary digit of \(k\) is less than or equal to that of \(n\). For example, \(n = 31 = 11111_2\) makes every entry in its row odd. This produces the self-similar pattern: rows \(0\) to \(2^m - 1\) are repeated twice below, separated by a triangle of even numbers. With a prime \(p\) the same happens with 2 replaced by \(p\).</p>
      <h3>Fibonacci in the diagonals</h3>
      <p>The diagonal starting in row \(n\) adds up to \[\sum_{k\ge0}\binom{n-k}{k} = F_{n+1}.\] It follows from Pascal's rule: each diagonal is the sum of the two before, like Fibonacci. It's also the number of ways of climbing a staircase of \(n\) steps one or two at a time.</p>
""",
    },
    "kaprekar": {
        "es": r"""
      <h3>La resta en cifras</h3>
      <p>Si las cifras ordenadas son \(a \ge b \ge c \ge d\), el número grande es \(1000a + 100b + 10c + d\) y el pequeño \(1000d + 100c + 10b + a\). Su diferencia es \[999(a - d) + 90(b - c).\] Solo depende de dos números: \(a - d\) (de 1 a 9) y \(b - c\) (de 0 a \(a - d\)). Así que, después del primer paso, solo hay unas pocas decenas de resultados posibles, y se pueden comprobar todos.</p>
      <h3>Por qué 6174 es fijo</h3>
      <p>Para que el resultado tenga las mismas cifras \(a, b, c, d\) que el número de partida hay que resolver un sistema pequeño. La única solución con cifras no todas iguales es \(a = 7,\ b = 6,\ c = 4,\ d = 1\): \(999\cdot6 + 90\cdot2 = 5994 + 180 = 6174\). Revisando los 54 pares \((a - d,\ b - c)\) posibles se ve que todos llegan a 6174 en 7 pasos como mucho.</p>
      <h3>Múltiplos de 9</h3>
      <p>Como \(10 \equiv 1 \pmod 9\), un número es congruente con la suma de sus cifras módulo 9. Un número y cualquier reordenación tienen la misma suma de cifras, así que su diferencia es múltiplo de 9. Lo confirma la fórmula: \(999(a - d) + 90(b - c)\) es múltiplo de 9.</p>
      <h3>Con otras cifras</h3>
      <p>Con tres cifras la diferencia es \(99(a - c)\), y el punto fijo es \(495 = 99 \cdot 5\). Con dos cifras la diferencia es \(9(a - b)\) y el proceso cae en el ciclo \(09 \to 81 \to 63 \to 27 \to 45 \to 09\). Con cinco cifras no hay punto fijo; con seis hay dos, 549945 y 631764; con siete, ninguno.</p>
""",
        "ca": r"""
      <h3>La resta en xifres</h3>
      <p>Si les xifres ordenades són \(a \ge b \ge c \ge d\), el nombre gran és \(1000a + 100b + 10c + d\) i el petit \(1000d + 100c + 10b + a\). La seva diferència és \[999(a - d) + 90(b - c).\] Només depèn de dos nombres: \(a - d\) (d'1 a 9) i \(b - c\) (de 0 a \(a - d\)). Així que, després del primer pas, només hi ha unes poques desenes de resultats possibles, i es poden comprovar tots.</p>
      <h3>Per què 6174 és fix</h3>
      <p>Perquè el resultat tingui les mateixes xifres \(a, b, c, d\) que el nombre de partida cal resoldre un sistema petit. L'única solució amb xifres no totes iguals és \(a = 7,\ b = 6,\ c = 4,\ d = 1\): \(999\cdot6 + 90\cdot2 = 5994 + 180 = 6174\). Revisant els 54 parells \((a - d,\ b - c)\) possibles es veu que tots arriben a 6174 en 7 passos com a molt.</p>
      <h3>Múltiples de 9</h3>
      <p>Com que \(10 \equiv 1 \pmod 9\), un nombre és congruent amb la suma de les seves xifres mòdul 9. Un nombre i qualsevol reordenació tenen la mateixa suma de xifres, així que la seva diferència és múltiple de 9. Ho confirma la fórmula: \(999(a - d) + 90(b - c)\) és múltiple de 9.</p>
      <h3>Amb altres xifres</h3>
      <p>Amb tres xifres la diferència és \(99(a - c)\), i el punt fix és \(495 = 99 \cdot 5\). Amb dues xifres la diferència és \(9(a - b)\) i el procés cau al cicle \(09 \to 81 \to 63 \to 27 \to 45 \to 09\). Amb cinc xifres no hi ha punt fix; amb sis n'hi ha dos, 549945 i 631764; amb set, cap.</p>
""",
        "en": r"""
      <h3>The subtraction in digits</h3>
      <p>If the sorted digits are \(a \ge b \ge c \ge d\), the large number is \(1000a + 100b + 10c + d\) and the small one \(1000d + 100c + 10b + a\). Their difference is \[999(a - d) + 90(b - c).\] It depends on just two numbers: \(a - d\) (1 to 9) and \(b - c\) (0 to \(a - d\)). So after the first step there are only a few dozen possible results, and they can all be checked.</p>
      <h3>Why 6174 is fixed</h3>
      <p>For the result to have the same digits \(a, b, c, d\) as the starting number you need to solve a small system. The only solution with digits not all equal is \(a = 7,\ b = 6,\ c = 4,\ d = 1\): \(999\cdot6 + 90\cdot2 = 5994 + 180 = 6174\). Going through the 54 possible pairs \((a - d,\ b - c)\) shows that they all reach 6174 in at most 7 steps.</p>
      <h3>Multiples of 9</h3>
      <p>Since \(10 \equiv 1 \pmod 9\), a number is congruent to its digit sum modulo 9. A number and any rearrangement of it have the same digit sum, so their difference is a multiple of 9. The formula confirms it: \(999(a - d) + 90(b - c)\) is a multiple of 9.</p>
      <h3>With other numbers of digits</h3>
      <p>With three digits the difference is \(99(a - c)\), and the fixed point is \(495 = 99 \cdot 5\). With two digits the difference is \(9(a - b)\) and the process falls into the cycle \(09 \to 81 \to 63 \to 27 \to 45 \to 09\). With five digits there is no fixed point; with six there are two, 549945 and 631764; with seven, none.</p>
""",
    },
    "trucos-cifras": {
        "es": r"""
      <h3>El 1089 con álgebra</h3>
      <p>Si el número es \(\overline{abc} = 100a + 10b + c\) con \(a > c\), al restar \(\overline{cba}\) queda \[99(a - c).\] Con \(d = a - c\) entre 2 y 9, el resultado es \(99d = 100(d - 1) + 10\cdot9 + (10 - d)\): sus cifras son \(d - 1,\ 9,\ 10 - d\). Al darle la vuelta y sumar: \[100(d - 1) + 90 + (10 - d) + 100(10 - d) + 90 + (d - 1) = 900 + 180 + 9 = 1089.\] No depende de \(d\). (Si \(a - c = 1\), la resta da 099 y hay que escribirla con el cero delante para que funcione.)</p>
      <h3>Las cartas y el binario</h3>
      <p>Todo número entre 1 y 63 se escribe de una sola manera como suma de potencias de 2 distintas: \(n = \sum_i b_i 2^i\) con \(b_i \in \{0, 1\}\). La carta \(i\) contiene los números con \(b_i = 1\), y su primer número es \(2^i\). Decir en qué cartas está \(n\) es dar sus cifras binarias; sumar los primeros números es pasarlo a decimal.</p>
      <h3>142857 y el periodo de 1/7</h3>
      <p>Como \(10^6 \equiv 1 \pmod 7\), \(\tfrac17 = \tfrac{142857}{999999}\), es decir, \(142857 = \tfrac{10^6 - 1}{7}\). Multiplicar por \(k = 1, \dots, 6\) da \(\tfrac{k}{7}\cdot999999\), y \(\tfrac k7\) tiene el mismo periodo que \(\tfrac17\) empezando en otra cifra, porque \(10\) genera todos los restos módulo 7 (\(10^1, \dots, 10^6\) dan \(3, 2, 6, 4, 5, 1\)): \(\tfrac{k}{7} = 10^j\cdot\tfrac17 - \text{entero}\). Los primos \(p\) en los que 10 tiene esta propiedad (17, 19, 23, 29…) dan otros números cíclicos, como \(\tfrac{10^{16} - 1}{17} = 0588235294117647\).</p>
""",
        "ca": r"""
      <h3>El 1089 amb àlgebra</h3>
      <p>Si el nombre és \(\overline{abc} = 100a + 10b + c\) amb \(a > c\), en restar \(\overline{cba}\) queda \[99(a - c).\] Amb \(d = a - c\) entre 2 i 9, el resultat és \(99d = 100(d - 1) + 10\cdot9 + (10 - d)\): les seves xifres són \(d - 1,\ 9,\ 10 - d\). En girar-lo i sumar: \[100(d - 1) + 90 + (10 - d) + 100(10 - d) + 90 + (d - 1) = 900 + 180 + 9 = 1089.\] No depèn de \(d\). (Si \(a - c = 1\), la resta dona 099 i cal escriure-la amb el zero davant perquè funcioni.)</p>
      <h3>Les cartes i el binari</h3>
      <p>Tot nombre entre 1 i 63 s'escriu d'una sola manera com a suma de potències de 2 diferents: \(n = \sum_i b_i 2^i\) amb \(b_i \in \{0, 1\}\). La carta \(i\) conté els nombres amb \(b_i = 1\), i el seu primer nombre és \(2^i\). Dir a quines cartes és \(n\) és donar-ne les xifres binàries; sumar els primers nombres és passar-lo a decimal.</p>
      <h3>142857 i el període d'1/7</h3>
      <p>Com que \(10^6 \equiv 1 \pmod 7\), \(\tfrac17 = \tfrac{142857}{999999}\), és a dir, \(142857 = \tfrac{10^6 - 1}{7}\). Multiplicar per \(k = 1, \dots, 6\) dona \(\tfrac{k}{7}\cdot999999\), i \(\tfrac k7\) té el mateix període que \(\tfrac17\) començant en una altra xifra, perquè \(10\) genera tots els residus mòdul 7 (\(10^1, \dots, 10^6\) donen \(3, 2, 6, 4, 5, 1\)): \(\tfrac{k}{7} = 10^j\cdot\tfrac17 - \text{enter}\). Els primers \(p\) en què 10 té aquesta propietat (17, 19, 23, 29…) donen altres nombres cíclics, com \(\tfrac{10^{16} - 1}{17} = 0588235294117647\).</p>
""",
        "en": r"""
      <h3>1089 with algebra</h3>
      <p>If the number is \(\overline{abc} = 100a + 10b + c\) with \(a > c\), subtracting \(\overline{cba}\) leaves \[99(a - c).\] With \(d = a - c\) between 2 and 9, the result is \(99d = 100(d - 1) + 10\cdot9 + (10 - d)\): its digits are \(d - 1,\ 9,\ 10 - d\). Reversing and adding: \[100(d - 1) + 90 + (10 - d) + 100(10 - d) + 90 + (d - 1) = 900 + 180 + 9 = 1089.\] It doesn't depend on \(d\). (If \(a - c = 1\), the subtraction gives 099, which must be written with the leading zero for it to work.)</p>
      <h3>The cards and binary</h3>
      <p>Every number from 1 to 63 can be written in exactly one way as a sum of distinct powers of 2: \(n = \sum_i b_i 2^i\) with \(b_i \in \{0, 1\}\). Card \(i\) holds the numbers with \(b_i = 1\), and its first number is \(2^i\). Saying which cards \(n\) is on gives its binary digits; adding the first numbers converts it back to decimal.</p>
      <h3>142857 and the period of 1/7</h3>
      <p>Since \(10^6 \equiv 1 \pmod 7\), \(\tfrac17 = \tfrac{142857}{999999}\), that is, \(142857 = \tfrac{10^6 - 1}{7}\). Multiplying by \(k = 1, \dots, 6\) gives \(\tfrac{k}{7}\cdot999999\), and \(\tfrac k7\) has the same period as \(\tfrac17\) starting at another digit, because 10 generates every remainder modulo 7 (\(10^1, \dots, 10^6\) give \(3, 2, 6, 4, 5, 1\)): \(\tfrac{k}{7} = 10^j\cdot\tfrac17 - \text{integer}\). The primes \(p\) for which 10 has this property (17, 19, 23, 29…) give other cyclic numbers, such as \(\tfrac{10^{16} - 1}{17} = 0588235294117647\).</p>
""",
    },
    "numeros-grandes": {
        "es": r"""
      <h3>La suma del tablero</h3>
      <p>Si \(S = 1 + 2 + 4 + \cdots + 2^{63}\), entonces \(2S = 2 + 4 + \cdots + 2^{64}\), y restando, \(S = 2^{64} - 1\). En general, \(1 + r + \cdots + r^{n-1} = \tfrac{r^n - 1}{r - 1}\). Con \(r = 2\), la casilla \(n\) tiene un grano más que todas las anteriores juntas.</p>
      <h3>Estimar con potencias de 10</h3>
      <p>Como \(2^{10} = 1024 \approx 10^3\), \(2^{64} = 2^4\cdot(2^{10})^6 \approx 16\cdot10^{18}\). El error de este truco es de un 2,4 % por cada factor, y se acumula: \(1{,}024^6 \approx 1{,}15\), así que \(2^{64} \approx 1{,}8\cdot10^{19}\), no \(1{,}6\). En general, con logaritmos: \(2^{64} = 10^{64\log_{10}2} = 10^{19{,}27}\).</p>
      <h3>¿Cuántas cifras tiene 52!?</h3>
      <p>La fórmula de Stirling, \(n! \approx \sqrt{2\pi n}\left(\tfrac ne\right)^n\), da \[\log_{10}52! \approx 52\log_{10}\frac{52}{e} + \tfrac12\log_{10}(2\pi\cdot52) \approx 66{,}7 + 1{,}3 = 67{,}9,\] es decir, \(52! \approx 8\cdot10^{67}\), un número de 68 cifras. Si cada persona del mundo barajara una vez por segundo desde el Big Bang, se habrían hecho unas \(10^{27}\) barajadas: nada comparado con \(10^{67}\).</p>
      <h3>Crecimiento exponencial</h3>
      <p>Una cantidad que se multiplica por \(r > 1\) en cada paso, \(a_n = a_0 r^n\), tarda siempre lo mismo en doblarse: \(n_2 = \tfrac{\ln2}{\ln r}\). Con un crecimiento del 7 % al año, \(\tfrac{0{,}693}{0{,}068} \approx 10\) años («regla del 70»: dividir 70 entre el porcentaje). Por eso las comparaciones con cosas que crecen sumando (lineales) siempre acaban perdiendo.</p>
""",
        "ca": r"""
      <h3>La suma del tauler</h3>
      <p>Si \(S = 1 + 2 + 4 + \cdots + 2^{63}\), aleshores \(2S = 2 + 4 + \cdots + 2^{64}\), i restant, \(S = 2^{64} - 1\). En general, \(1 + r + \cdots + r^{n-1} = \tfrac{r^n - 1}{r - 1}\). Amb \(r = 2\), la casella \(n\) té un gra més que totes les anteriors juntes.</p>
      <h3>Estimar amb potències de 10</h3>
      <p>Com que \(2^{10} = 1024 \approx 10^3\), \(2^{64} = 2^4\cdot(2^{10})^6 \approx 16\cdot10^{18}\). L'error d'aquest truc és d'un 2,4 % per cada factor, i s'acumula: \(1{,}024^6 \approx 1{,}15\), així que \(2^{64} \approx 1{,}8\cdot10^{19}\), no \(1{,}6\). En general, amb logaritmes: \(2^{64} = 10^{64\log_{10}2} = 10^{19{,}27}\).</p>
      <h3>Quantes xifres té 52!?</h3>
      <p>La fórmula de Stirling, \(n! \approx \sqrt{2\pi n}\left(\tfrac ne\right)^n\), dona \[\log_{10}52! \approx 52\log_{10}\frac{52}{e} + \tfrac12\log_{10}(2\pi\cdot52) \approx 66{,}7 + 1{,}3 = 67{,}9,\] és a dir, \(52! \approx 8\cdot10^{67}\), un nombre de 68 xifres. Si cada persona del món remenés una vegada per segon des del Big Bang, s'haurien fet unes \(10^{27}\) remenades: res comparat amb \(10^{67}\).</p>
      <h3>Creixement exponencial</h3>
      <p>Una quantitat que es multiplica per \(r > 1\) a cada pas, \(a_n = a_0 r^n\), triga sempre el mateix a doblar-se: \(n_2 = \tfrac{\ln2}{\ln r}\). Amb un creixement del 7 % l'any, \(\tfrac{0{,}693}{0{,}068} \approx 10\) anys («regla del 70»: dividir 70 entre el percentatge). Per això les comparacions amb coses que creixen sumant (lineals) sempre acaben perdent.</p>
""",
        "en": r"""
      <h3>The board's total</h3>
      <p>If \(S = 1 + 2 + 4 + \cdots + 2^{63}\), then \(2S = 2 + 4 + \cdots + 2^{64}\), and subtracting, \(S = 2^{64} - 1\). In general, \(1 + r + \cdots + r^{n-1} = \tfrac{r^n - 1}{r - 1}\). With \(r = 2\), square \(n\) has one grain more than all the previous squares together.</p>
      <h3>Estimating with powers of 10</h3>
      <p>Since \(2^{10} = 1024 \approx 10^3\), \(2^{64} = 2^4\cdot(2^{10})^6 \approx 16\cdot10^{18}\). The trick is 2.4 % off for each factor, and that adds up: \(1.024^6 \approx 1.15\), so \(2^{64} \approx 1.8\cdot10^{19}\), not \(1.6\). In general, with logarithms: \(2^{64} = 10^{64\log_{10}2} = 10^{19.27}\).</p>
      <h3>How many digits does 52! have?</h3>
      <p>Stirling's formula, \(n! \approx \sqrt{2\pi n}\left(\tfrac ne\right)^n\), gives \[\log_{10}52! \approx 52\log_{10}\frac{52}{e} + \tfrac12\log_{10}(2\pi\cdot52) \approx 66.7 + 1.3 = 67.9,\] that is, \(52! \approx 8\cdot10^{67}\), a 68-digit number. If everyone in the world had shuffled once a second since the Big Bang, there would have been about \(10^{27}\) shuffles: nothing compared with \(10^{67}\).</p>
      <h3>Exponential growth</h3>
      <p>A quantity multiplied by \(r > 1\) at each step, \(a_n = a_0 r^n\), always takes the same time to double: \(n_2 = \tfrac{\ln2}{\ln r}\). With 7 % growth a year, \(\tfrac{0.693}{0.068} \approx 10\) years (the «rule of 70»: divide 70 by the percentage). That's why anything that grows by adding (linearly) always loses in the end.</p>
""",
    },
    "collatz": {
        "es": r"""
      <h3>La regla, escrita como función</h3>
      <p>\[T(n) = \begin{cases} n/2 & \text{si } n \text{ es par},\\ 3n + 1 & \text{si } n \text{ es impar}.\end{cases}\] La conjetura dice que para todo \(n \ge 1\) existe un \(k\) con \(T^k(n) = 1\). Como \(3n + 1\) es par cuando \(n\) es impar, se suele usar la versión acelerada \(T(n) = \tfrac{3n + 1}{2}\) para \(n\) impar.</p>
      <h3>Por qué «debería» ser cierta</h3>
      <p>Un argumento de probabilidad, que no es una demostración: después de un paso impar se divide entre 2 una vez seguro, otra vez con probabilidad \(\tfrac12\), otra con \(\tfrac14\)… De media se divide entre 2 dos veces por cada multiplicación por 3. El factor medio por ciclo es \(\tfrac{3}{4} < 1\), así que «en promedio» las trayectorias bajan. El problema es que un número concreto no tiene por qué comportarse como el promedio.</p>
      <h3>Lo que se sabe</h3>
      <ul>
        <li>Se ha comprobado por ordenador para todos los números hasta más de \(2^{68} \approx 3\cdot10^{20}\).</li>
        <li>Riho Terras (1976) probó que casi todos los números (en densidad) bajan alguna vez por debajo de su valor inicial.</li>
        <li>Terence Tao (2019) probó que casi todas las trayectorias llegan a valores tan pequeños como se quiera comparados con el inicial: «casi todas casi acaban».</li>
        <li>Si hubiera un ciclo distinto de \(1 \to 4 \to 2 \to 1\), tendría que ser larguísimo: de muchos miles de millones de términos.</li>
      </ul>
      <h3>El árbol al revés</h3>
      <p>Mirado hacia atrás, cada \(m\) viene de \(2m\) y, si \(m \equiv 4 \pmod 6\), también de \(\tfrac{m - 1}{3}\). La conjetura dice que este árbol, que empieza en 1, contiene a todos los números naturales. Las notas de esta web sobre Collatz estudian este tipo de estructuras.</p>
""",
        "ca": r"""
      <h3>La regla, escrita com a funció</h3>
      <p>\[T(n) = \begin{cases} n/2 & \text{si } n \text{ és parell},\\ 3n + 1 & \text{si } n \text{ és senar}.\end{cases}\] La conjectura diu que per a tot \(n \ge 1\) existeix un \(k\) amb \(T^k(n) = 1\). Com que \(3n + 1\) és parell quan \(n\) és senar, se sol fer servir la versió accelerada \(T(n) = \tfrac{3n + 1}{2}\) per a \(n\) senar.</p>
      <h3>Per què «hauria» de ser certa</h3>
      <p>Un argument de probabilitat, que no és una demostració: després d'un pas senar es divideix entre 2 un cop segur, un altre amb probabilitat \(\tfrac12\), un altre amb \(\tfrac14\)… De mitjana es divideix entre 2 dues vegades per cada multiplicació per 3. El factor mitjà per cicle és \(\tfrac{3}{4} < 1\), així que «de mitjana» les trajectòries baixen. El problema és que un nombre concret no s'ha de comportar com la mitjana.</p>
      <h3>El que se sap</h3>
      <ul>
        <li>S'ha comprovat per ordinador per a tots els nombres fins a més de \(2^{68} \approx 3\cdot10^{20}\).</li>
        <li>Riho Terras (1976) va provar que gairebé tots els nombres (en densitat) baixen alguna vegada per sota del seu valor inicial.</li>
        <li>Terence Tao (2019) va provar que gairebé totes les trajectòries arriben a valors tan petits com es vulgui comparats amb l'inicial: «gairebé totes gairebé acaben».</li>
        <li>Si hi hagués un cicle diferent de \(1 \to 4 \to 2 \to 1\), hauria de ser llarguíssim: de molts milers de milions de termes.</li>
      </ul>
      <h3>L'arbre al revés</h3>
      <p>Mirat cap enrere, cada \(m\) ve de \(2m\) i, si \(m \equiv 4 \pmod 6\), també de \(\tfrac{m - 1}{3}\). La conjectura diu que aquest arbre, que comença a 1, conté tots els nombres naturals. Les notes d'aquesta web sobre Collatz estudien aquest tipus d'estructures.</p>
""",
        "en": r"""
      <h3>The rule, written as a function</h3>
      <p>\[T(n) = \begin{cases} n/2 & \text{if } n \text{ is even},\\ 3n + 1 & \text{if } n \text{ is odd}.\end{cases}\] The conjecture says that for every \(n \ge 1\) there is a \(k\) with \(T^k(n) = 1\). Since \(3n + 1\) is even when \(n\) is odd, people often use the accelerated version \(T(n) = \tfrac{3n + 1}{2}\) for odd \(n\).</p>
      <h3>Why it «ought» to be true</h3>
      <p>A probabilistic argument, which is not a proof: after an odd step you halve once for sure, again with probability \(\tfrac12\), again with \(\tfrac14\)… On average you halve twice for every multiplication by 3. The average factor per cycle is \(\tfrac{3}{4} < 1\), so «on average» trajectories go down. The trouble is that a particular number need not behave like the average.</p>
      <h3>What is known</h3>
      <ul>
        <li>It has been checked by computer for every number up to more than \(2^{68} \approx 3\cdot10^{20}\).</li>
        <li>Riho Terras (1976) proved that almost all numbers (in density) eventually drop below their starting value.</li>
        <li>Terence Tao (2019) proved that almost all trajectories reach values as small as you like compared with the start: «almost all almost finish».</li>
        <li>If there were a cycle other than \(1 \to 4 \to 2 \to 1\), it would have to be extremely long: many billions of terms.</li>
      </ul>
      <h3>The tree backwards</h3>
      <p>Looking backwards, each \(m\) comes from \(2m\) and, if \(m \equiv 4 \pmod 6\), also from \(\tfrac{m - 1}{3}\). The conjecture says that this tree, rooted at 1, contains every natural number. The notes on Collatz on this site study structures of this kind.</p>
""",
    },
    "benford": {
        "es": r"""
      <h3>De dónde sale el logaritmo</h3>
      <p>Un número positivo \(x\) empieza por la cifra \(d\) cuando \(d\cdot10^k \le x < (d + 1)\cdot10^k\) para algún \(k\), es decir, cuando la parte decimal de \(\log_{10}x\) está entre \(\log_{10}d\) y \(\log_{10}(d + 1)\). Si esa parte decimal se reparte uniformemente entre 0 y 1, la probabilidad es la longitud del intervalo: \[P(d) = \log_{10}(d + 1) - \log_{10}d = \log_{10}\!\left(1 + \frac1d\right).\] Da 30,1 %, 17,6 %, 12,5 %, 9,7 %, 7,9 %, 6,7 %, 5,8 %, 5,1 % y 4,6 %.</p>
      <h3>Por qué las potencias de 2 la cumplen</h3>
      <p>\(\log_{10}2^n = n\log_{10}2\). Como \(\log_{10}2 \approx 0{,}30103\) es irracional, el teorema de equidistribución de Weyl dice que las partes decimales de \(n\log_{10}2\) se reparten uniformemente en \([0, 1)\). Así que las primeras cifras de \(2^n\) siguen exactamente la ley de Benford a la larga. Con Fibonacci pasa lo mismo, porque \(F_n \approx \varphi^n/\sqrt5\) y \(\log_{10}\varphi\) es irracional.</p>
      <h3>Invariancia de escala</h3>
      <p>Si una ley para las primeras cifras no cambia al multiplicar todos los datos por una constante (cambiar de euros a dólares), tiene que ser la de Benford (Pinkham, 1961). Multiplicar por \(c\) desplaza \(\log_{10}x\) en \(\log_{10}c\), y la única distribución de la parte decimal que no cambia con cualquier desplazamiento es la uniforme.</p>
      <h3>Cuándo esperarla</h3>
      <p>Funciona bien con datos que abarcan varios órdenes de magnitud y que se forman multiplicando factores (por el teorema central del límite aplicado a los logaritmos, el producto de muchos factores al azar tiene un logaritmo muy repartido). No vale para datos con un rango estrecho, para números asignados ni para datos con mínimos o máximos fijados.</p>
""",
        "ca": r"""
      <h3>D'on surt el logaritme</h3>
      <p>Un nombre positiu \(x\) comença per la xifra \(d\) quan \(d\cdot10^k \le x < (d + 1)\cdot10^k\) per a algun \(k\), és a dir, quan la part decimal de \(\log_{10}x\) és entre \(\log_{10}d\) i \(\log_{10}(d + 1)\). Si aquesta part decimal es reparteix uniformement entre 0 i 1, la probabilitat és la longitud de l'interval: \[P(d) = \log_{10}(d + 1) - \log_{10}d = \log_{10}\!\left(1 + \frac1d\right).\] Dona 30,1 %, 17,6 %, 12,5 %, 9,7 %, 7,9 %, 6,7 %, 5,8 %, 5,1 % i 4,6 %.</p>
      <h3>Per què les potències de 2 la compleixen</h3>
      <p>\(\log_{10}2^n = n\log_{10}2\). Com que \(\log_{10}2 \approx 0{,}30103\) és irracional, el teorema d'equidistribució de Weyl diu que les parts decimals de \(n\log_{10}2\) es reparteixen uniformement a \([0, 1)\). Així que les primeres xifres de \(2^n\) segueixen exactament la llei de Benford a la llarga. Amb Fibonacci passa el mateix, perquè \(F_n \approx \varphi^n/\sqrt5\) i \(\log_{10}\varphi\) és irracional.</p>
      <h3>Invariància d'escala</h3>
      <p>Si una llei per a les primeres xifres no canvia en multiplicar totes les dades per una constant (canviar d'euros a dòlars), ha de ser la de Benford (Pinkham, 1961). Multiplicar per \(c\) desplaça \(\log_{10}x\) en \(\log_{10}c\), i l'única distribució de la part decimal que no canvia amb qualsevol desplaçament és la uniforme.</p>
      <h3>Quan esperar-la</h3>
      <p>Funciona bé amb dades que abasten diversos ordres de magnitud i que es formen multiplicant factors (pel teorema central del límit aplicat als logaritmes, el producte de molts factors a l'atzar té un logaritme molt repartit). No val per a dades amb un rang estret, per a nombres assignats ni per a dades amb mínims o màxims fixats.</p>
""",
        "en": r"""
      <h3>Where the logarithm comes from</h3>
      <p>A positive number \(x\) starts with digit \(d\) when \(d\cdot10^k \le x < (d + 1)\cdot10^k\) for some \(k\), that is, when the fractional part of \(\log_{10}x\) lies between \(\log_{10}d\) and \(\log_{10}(d + 1)\). If that fractional part is spread uniformly between 0 and 1, the probability is the length of the interval: \[P(d) = \log_{10}(d + 1) - \log_{10}d = \log_{10}\!\left(1 + \frac1d\right).\] That gives 30.1 %, 17.6 %, 12.5 %, 9.7 %, 7.9 %, 6.7 %, 5.8 %, 5.1 % and 4.6 %.</p>
      <h3>Why powers of 2 follow it</h3>
      <p>\(\log_{10}2^n = n\log_{10}2\). Since \(\log_{10}2 \approx 0.30103\) is irrational, Weyl's equidistribution theorem says the fractional parts of \(n\log_{10}2\) are spread uniformly over \([0, 1)\). So the first digits of \(2^n\) follow Benford's law exactly in the long run. The same happens with Fibonacci, because \(F_n \approx \varphi^n/\sqrt5\) and \(\log_{10}\varphi\) is irrational.</p>
      <h3>Scale invariance</h3>
      <p>If a law for first digits doesn't change when all the data are multiplied by a constant (switching from euros to dollars), it must be Benford's (Pinkham, 1961). Multiplying by \(c\) shifts \(\log_{10}x\) by \(\log_{10}c\), and the only distribution of the fractional part unchanged by every shift is the uniform one.</p>
      <h3>When to expect it</h3>
      <p>It works well for data that span several orders of magnitude and are formed by multiplying factors (by the central limit theorem applied to logarithms, a product of many random factors has a widely spread logarithm). It doesn't apply to data in a narrow range, to assigned numbers or to data with fixed minimums or maximums.</p>
""",
    },
    "cumpleanos": {
        "es": r"""
      <h3>La cuenta exacta</h3>
      <p>Con 365 días igual de probables, la probabilidad de que \(n\) personas cumplan años en días distintos es \[\bar p(n) = \frac{365}{365}\cdot\frac{364}{365}\cdots\frac{365 - n + 1}{365} = \frac{365!}{(365 - n)!\,365^n},\] y la de alguna coincidencia, \(p(n) = 1 - \bar p(n)\). Para \(n = 23\), \(\bar p \approx 0{,}493\) y \(p \approx 0{,}507\).</p>
      <h3>Una aproximación que explica el 23</h3>
      <p>Como \(1 - x \approx e^{-x}\) para \(x\) pequeño, \[\bar p(n) = \prod_{k=0}^{n-1}\left(1 - \frac{k}{365}\right) \approx e^{-\frac{0 + 1 + \cdots + (n - 1)}{365}} = e^{-\frac{n(n - 1)}{2\cdot365}}.\] El exponente es el número de parejas dividido entre 365. Para que \(\bar p = \tfrac12\) hace falta \(\tfrac{n(n - 1)}{730} \approx \ln 2\), es decir, \(n \approx \sqrt{730\ln2} \approx 22{,}5\). En general, con \(N\) días posibles la mitad se alcanza hacia \(n \approx 1{,}18\sqrt N\).</p>
      <h3>Coincidir con alguien concreto</h3>
      <p>Que alguno de los otros \(n - 1\) cumpla el mismo día que tú tiene probabilidad \(1 - \left(\tfrac{364}{365}\right)^{n-1}\), que crece casi linealmente: hace falta \(n \approx 254\) para llegar al 50 %. La diferencia entre las dos preguntas es la diferencia entre \(n\) y \(\tbinom n2\).</p>
      <h3>Si los días no son igual de probables</h3>
      <p>Se puede demostrar que, si los nacimientos no se reparten por igual, la probabilidad de coincidencia solo puede subir: la distribución uniforme es la que menos coincidencias da. Por eso el 23 es un máximo para la vida real.</p>
""",
        "ca": r"""
      <h3>El compte exacte</h3>
      <p>Amb 365 dies igual de probables, la probabilitat que \(n\) persones facin anys en dies diferents és \[\bar p(n) = \frac{365}{365}\cdot\frac{364}{365}\cdots\frac{365 - n + 1}{365} = \frac{365!}{(365 - n)!\,365^n},\] i la d'alguna coincidència, \(p(n) = 1 - \bar p(n)\). Per a \(n = 23\), \(\bar p \approx 0{,}493\) i \(p \approx 0{,}507\).</p>
      <h3>Una aproximació que explica el 23</h3>
      <p>Com que \(1 - x \approx e^{-x}\) per a \(x\) petit, \[\bar p(n) = \prod_{k=0}^{n-1}\left(1 - \frac{k}{365}\right) \approx e^{-\frac{0 + 1 + \cdots + (n - 1)}{365}} = e^{-\frac{n(n - 1)}{2\cdot365}}.\] L'exponent és el nombre de parelles dividit entre 365. Perquè \(\bar p = \tfrac12\) cal \(\tfrac{n(n - 1)}{730} \approx \ln 2\), és a dir, \(n \approx \sqrt{730\ln2} \approx 22{,}5\). En general, amb \(N\) dies possibles la meitat s'assoleix cap a \(n \approx 1{,}18\sqrt N\).</p>
      <h3>Coincidir amb algú concret</h3>
      <p>Que algun dels altres \(n - 1\) faci anys el mateix dia que tu té probabilitat \(1 - \left(\tfrac{364}{365}\right)^{n-1}\), que creix gairebé linealment: cal \(n \approx 254\) per arribar al 50 %. La diferència entre les dues preguntes és la diferència entre \(n\) i \(\tbinom n2\).</p>
      <h3>Si els dies no són igual de probables</h3>
      <p>Es pot demostrar que, si els naixements no es reparteixen per igual, la probabilitat de coincidència només pot pujar: la distribució uniforme és la que dona menys coincidències. Per això el 23 és un màxim per a la vida real.</p>
""",
        "en": r"""
      <h3>The exact calculation</h3>
      <p>With 365 equally likely days, the probability that \(n\) people all have different birthdays is \[\bar p(n) = \frac{365}{365}\cdot\frac{364}{365}\cdots\frac{365 - n + 1}{365} = \frac{365!}{(365 - n)!\,365^n},\] and the probability of some coincidence is \(p(n) = 1 - \bar p(n)\). For \(n = 23\), \(\bar p \approx 0.493\) and \(p \approx 0.507\).</p>
      <h3>An approximation that explains 23</h3>
      <p>Since \(1 - x \approx e^{-x}\) for small \(x\), \[\bar p(n) = \prod_{k=0}^{n-1}\left(1 - \frac{k}{365}\right) \approx e^{-\frac{0 + 1 + \cdots + (n - 1)}{365}} = e^{-\frac{n(n - 1)}{2\cdot365}}.\] The exponent is the number of pairs divided by 365. For \(\bar p = \tfrac12\) you need \(\tfrac{n(n - 1)}{730} \approx \ln 2\), that is, \(n \approx \sqrt{730\ln2} \approx 22.5\). In general, with \(N\) possible days, one half is reached around \(n \approx 1.18\sqrt N\).</p>
      <h3>Matching one particular person</h3>
      <p>The probability that one of the other \(n - 1\) shares your birthday is \(1 - \left(\tfrac{364}{365}\right)^{n-1}\), which grows almost linearly: you need \(n \approx 254\) to reach 50 %. The difference between the two questions is the difference between \(n\) and \(\tbinom n2\).</p>
      <h3>If the days are not equally likely</h3>
      <p>One can prove that if births are not spread evenly, the probability of a coincidence can only go up: the uniform distribution gives the fewest coincidences. So 23 is an upper bound for real life.</p>
""",
    },
}

MES = {'pi': [('Número π (Wikipedia)', 'https://es.wikipedia.org/wiki/N%C3%BAmero_%CF%80', 'es'), ('Nombre π (Viquipèdia)', 'https://ca.wikipedia.org/wiki/Nombre_%CF%80', 'ca'), ('Approximations of π (Wikipedia)', 'https://en.wikipedia.org/wiki/Approximations_of_%CF%80', 'en')], 'numero-aureo': [('Número áureo (Wikipedia)', 'https://es.wikipedia.org/wiki/N%C3%BAmero_%C3%A1ureo', 'es'), ('Sucesión de Fibonacci (Wikipedia)', 'https://es.wikipedia.org/wiki/Sucesi%C3%B3n_de_Fibonacci', 'es'), ('Secció àuria (Viquipèdia)', "https://ca.wikipedia.org/wiki/Nombre_d'or", 'ca'), ('Golden angle (Wikipedia)', 'https://en.wikipedia.org/wiki/Golden_angle', 'en')], 'triangulo-pascal': [('Triángulo de Pascal (Wikipedia)', 'https://es.wikipedia.org/wiki/Tri%C3%A1ngulo_de_Pascal', 'es'), ('Triangle de Tartaglia (Viquipèdia)', 'https://ca.wikipedia.org/wiki/Triangle_de_Tartaglia', 'ca'), ('Binomi de Newton (Viquipèdia)', 'https://ca.wikipedia.org/wiki/Binomi_de_Newton', 'ca'), ("Pascal's triangle (Wikipedia)", 'https://en.wikipedia.org/wiki/Pascal%27s_triangle', 'en')], 'kaprekar': [('Constante de Kaprekar (Wikipedia)', 'https://es.wikipedia.org/wiki/Constante_de_Kaprekar', 'es'), ('Constant de Kaprekar (Viquipèdia)', 'https://ca.wikipedia.org/wiki/Constant_de_Kaprekar', 'ca'), ('6174 (Wikipedia)', 'https://en.wikipedia.org/wiki/6174', 'en')], 'trucos-cifras': [('Sistema binario (Wikipedia)', 'https://es.wikipedia.org/wiki/Sistema_binario', 'es'), ('Cyclic number (Wikipedia)', 'https://en.wikipedia.org/wiki/Cyclic_number', 'en')], 'numeros-grandes': [('Problema del trigo y del tablero de ajedrez (Wikipedia)', 'https://es.wikipedia.org/wiki/Problema_del_trigo_y_del_tablero_de_ajedrez', 'es'), ('Wheat and chessboard problem (Wikipedia)', 'https://en.wikipedia.org/wiki/Wheat_and_chessboard_problem', 'en'), ('Googol (Wikipedia)', 'https://en.wikipedia.org/wiki/Googol', 'en')], 'collatz': [('Conjetura de Collatz (Wikipedia)', 'https://es.wikipedia.org/wiki/Conjetura_de_Collatz', 'es'), ('Conjectura de Collatz (Viquipèdia)', 'https://ca.wikipedia.org/wiki/Conjectura_de_Collatz', 'ca'), ('Collatz conjecture (Wikipedia)', 'https://en.wikipedia.org/wiki/Collatz_conjecture', 'en')], 'benford': [('Ley de Benford (Wikipedia)', 'https://es.wikipedia.org/wiki/Ley_de_Benford', 'es'), ('Llei de Benford (Viquipèdia)', 'https://ca.wikipedia.org/wiki/Llei_de_Benford', 'ca'), ("Benford's law (Wikipedia)", 'https://en.wikipedia.org/wiki/Benford%27s_law', 'en')], 'cumpleanos': [('Paradoja del cumpleaños (Wikipedia)', 'https://es.wikipedia.org/wiki/Paradoja_del_cumplea%C3%B1os', 'es'), ('Problema dels aniversaris (Viquipèdia)', 'https://ca.wikipedia.org/wiki/Problema_dels_aniversaris', 'ca'), ("Atac d'aniversari (Viquipèdia)", "https://ca.wikipedia.org/wiki/Atac_d'aniversari", 'ca'), ('Birthday problem (Wikipedia)', 'https://en.wikipedia.org/wiki/Birthday_problem', 'en')]}

CLASSE = {}
