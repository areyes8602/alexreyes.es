"""Guia comuna (jocs_guia.py) de la secció «Càlcul mental i equacions»: Xifres, Fes 24,
Contrarellotge, La cadena, Estimació, La piràmide i Equacions."""

GUIA = {
    "cifras": {
        "es": {
            "que": "Seis números al azar y un objetivo de tres cifras. Con sumas, restas, productos y divisiones exactas tienes que llegar al objetivo, o quedarte lo más cerca posible, antes de que se acabe el tiempo.",
            "descobriras": "Estrategias de cálculo mental que funcionan con cualquier objetivo: buscar un múltiplo cercano, factorizar y corregir con lo que sobra.",
            "mates": "Las cuatro operaciones, jerarquía y paréntesis, múltiplos y divisores.",
            "nivell": "Para todos · 5 minutos por ronda",
            "reptes": [
                ("Juega una ronda con 2 grandes y 4 pequeños. Antes de operar, busca qué múltiplo de uno de los grandes está más cerca del objetivo.",
                 "Si el objetivo es 754 y tienes un 25, 25 · 30 = 750 está a 4: el problema pasa a ser conseguir un 30 y un 4 con los demás números. Casi todas las soluciones empiezan así."),
                ("Con «¿Se puede?», busca una ronda en la que no se llegue al objetivo. ¿Cuánto se queda de lejos la mejor solución?",
                 "Pasa sobre todo con muchos números pequeños y un objetivo alto, o con objetivos cerca de 999: con seis números del 1 al 10 el producto máximo ya es limitado. La mejor solución suele quedarse a una o dos unidades."),
                ("En el nivel difícil, el objetivo tiene cuatro cifras. ¿Qué operación tiene que aparecer casi siempre? ¿Por qué?",
                 "La multiplicación de dos números grandes (por ejemplo 250 · 25 = 6250): con sumas no se llega a miles. Después se corrige con los pequeños, igual que en el nivel normal."),
            ],
            "vida": ["Es lo que hacemos al pagar, al repartir una cuenta o al calcular un descuento sin calculadora: acercarse con una operación grande y corregir con las pequeñas.",
                     "Los programas que juegan a esto prueban todas las combinaciones. Una persona no puede, así que necesita estrategia: ahí está la gracia."],
        },
        "ca": {
            "que": "Sis nombres a l'atzar i un objectiu de tres xifres. Amb sumes, restes, productes i divisions exactes has d'arribar a l'objectiu, o quedar-te'n tan a prop com puguis, abans que s'acabi el temps.",
            "descobriras": "Estratègies de càlcul mental que funcionen amb qualsevol objectiu: buscar un múltiple proper, factoritzar i corregir amb el que sobra.",
            "mates": "Les quatre operacions, jerarquia i parèntesis, múltiples i divisors.",
            "nivell": "Per a tothom · 5 minuts per ronda",
            "reptes": [
                ("Juga una ronda amb 2 grans i 4 petits. Abans d'operar, busca quin múltiple d'un dels grans és més a prop de l'objectiu.",
                 "Si l'objectiu és 754 i tens un 25, 25 · 30 = 750 és a 4: el problema passa a ser aconseguir un 30 i un 4 amb els altres nombres. Gairebé totes les solucions comencen així."),
                ("Amb «Es pot?», busca una ronda en què no s'arribi a l'objectiu. Quant se'n queda lluny la millor solució?",
                 "Passa sobretot amb molts nombres petits i un objectiu alt, o amb objectius a prop de 999: amb sis nombres de l'1 al 10 el producte màxim ja és limitat. La millor solució sol quedar-se a una o dues unitats."),
                ("Al nivell difícil, l'objectiu té quatre xifres. Quina operació ha d'aparèixer gairebé sempre? Per què?",
                 "La multiplicació de dos nombres grans (per exemple 250 · 25 = 6250): amb sumes no s'arriba a milers. Després es corregeix amb els petits, igual que al nivell normal."),
            ],
            "vida": ["És el que fem quan paguem, quan repartim un compte o quan calculem un descompte sense calculadora: acostar-nos amb una operació grossa i corregir amb les petites.",
                     "Els programes que hi juguen proven totes les combinacions. Una persona no pot, així que necessita estratègia: aquí hi ha la gràcia."],
        },
        "en": {
            "que": "Six random numbers and a three-digit target. Using addition, subtraction, multiplication and exact division you have to reach the target, or get as close as you can, before time runs out.",
            "descobriras": "Mental strategies that work for any target: look for a nearby multiple, factorise and fix the difference with what is left.",
            "mates": "The four operations, order of operations and brackets, multiples and factors.",
            "nivell": "For everyone · 5 minutes a round",
            "reptes": [
                ("Play a round with 2 large and 4 small numbers. Before you start, find which multiple of one of the large numbers is closest to the target.",
                 "If the target is 754 and you have a 25, 25 · 30 = 750 is 4 away: the problem becomes making 30 and 4 from the other numbers. Almost every solution starts like that."),
                ("Use «Is it possible?» to find a round where the target can't be reached. How far off is the best solution?",
                 "It happens mostly with many small numbers and a high target, or with targets close to 999: with six numbers from 1 to 10 the largest product is limited. The best solution is usually one or two away."),
                ("On the hard level the target has four digits. Which operation almost always has to appear? Why?",
                 "Multiplying two large numbers (for example 250 · 25 = 6250): additions don't get you into the thousands. Then you adjust with the small ones, as on the normal level."),
            ],
            "vida": ["It's what we do when paying, splitting a bill or working out a discount without a calculator: get close with one big operation and adjust with the small ones.",
                     "Programs that play this game try every combination. A person can't, so you need strategy: that's the fun of it."],
        },
    },
    "haz-24": {
        "es": {
            "que": "Cuatro números y un objetivo, normalmente 24. Hay que usarlos todos, una vez cada uno, con las cuatro operaciones.",
            "descobriras": "Que a veces el camino pasa por fracciones o por números negativos aunque el resultado sea un número natural.",
            "mates": "Operaciones con naturales, enteros y fracciones; paréntesis; factorizar el objetivo (24 = 3 · 8 = 4 · 6 = 2 · 12).",
            "nivell": "Para todos; el nivel difícil, desde 2.º de ESO · 5 minutos",
            "reptes": [
                ("En fácil, resuelve cinco manos. ¿Qué factorizaciones de 24 has usado más?",
                 "Casi siempre 3 · 8, 4 · 6 o 2 · 12: se busca una pareja de números que dé uno de los factores y otra que dé el otro. Pensar en los divisores del objetivo es la estrategia."),
                ("Prueba con 1, 5, 5, 5. ¿Por qué no hay solución sin fracciones?",
                 "Con naturales no se llega. La solución es 5 · (5 − 1/5) = 5 · 24/5 = 24: hace falta pasar por 1/5. El nivel difícil solo da manos así."),
                ("Cambia el objetivo a 10 y busca una mano que no tenga solución con naturales pero sí con negativos.",
                 "Por ejemplo, con una resta que dé negativo y una multiplicación que lo compense: (2 − 7) · (1 − 3) = 10. Los negativos también son un camino."),
            ],
            "vida": ["Es un juego de cartas que se juega en muchos países con una baraja: se sacan cuatro cartas y gana quien dice primero una solución.",
                     "La idea de factorizar el objetivo es la misma que se usa para simplificar fracciones o resolver ecuaciones de segundo grado por tanteo."],
        },
        "ca": {
            "que": "Quatre nombres i un objectiu, normalment 24. Cal fer-los servir tots, una vegada cadascun, amb les quatre operacions.",
            "descobriras": "Que de vegades el camí passa per fraccions o per nombres negatius encara que el resultat sigui un nombre natural.",
            "mates": "Operacions amb naturals, enters i fraccions; parèntesis; factoritzar l'objectiu (24 = 3 · 8 = 4 · 6 = 2 · 12).",
            "nivell": "Per a tothom; el nivell difícil, des de 2n d'ESO · 5 minuts",
            "reptes": [
                ("En fàcil, resol cinc mans. Quines factoritzacions de 24 has fet servir més?",
                 "Gairebé sempre 3 · 8, 4 · 6 o 2 · 12: es busca una parella de nombres que doni un dels factors i una altra que doni l'altre. Pensar en els divisors de l'objectiu és l'estratègia."),
                ("Prova amb 1, 5, 5, 5. Per què no hi ha solució sense fraccions?",
                 "Amb naturals no s'hi arriba. La solució és 5 · (5 − 1/5) = 5 · 24/5 = 24: cal passar per 1/5. El nivell difícil només dona mans així."),
                ("Canvia l'objectiu a 10 i busca una mà que no tingui solució amb naturals però sí amb negatius.",
                 "Per exemple, amb una resta que doni negatiu i una multiplicació que la compensi: (2 − 7) · (1 − 3) = 10. Els negatius també són un camí."),
            ],
            "vida": ["És un joc de cartes que es juga a molts països amb una baralla: es treuen quatre cartes i guanya qui diu primer una solució.",
                     "La idea de factoritzar l'objectiu és la mateixa que es fa servir per simplificar fraccions o resoldre equacions de segon grau per tempteig."],
        },
        "en": {
            "que": "Four numbers and a target, usually 24. You have to use all of them, each once, with the four operations.",
            "descobriras": "That sometimes the route goes through fractions or negative numbers even though the answer is a whole number.",
            "mates": "Operations with whole numbers, integers and fractions; brackets; factorising the target (24 = 3 · 8 = 4 · 6 = 2 · 12).",
            "nivell": "For everyone; the hard level, from 2nd ESO · 5 minutes",
            "reptes": [
                ("On easy, solve five hands. Which factorisations of 24 did you use most?",
                 "Almost always 3 · 8, 4 · 6 or 2 · 12: you look for one pair of numbers that makes one factor and another pair that makes the other. Thinking about the factors of the target is the strategy."),
                ("Try 1, 5, 5, 5. Why is there no solution without fractions?",
                 "Whole numbers don't get there. The solution is 5 · (5 − 1/5) = 5 · 24/5 = 24: you have to go through 1/5. The hard level only deals hands like that."),
                ("Change the target to 10 and look for a hand with no whole-number solution but one with negatives.",
                 "For example, a subtraction that goes negative and a multiplication that makes up for it: (2 − 7) · (1 − 3) = 10. Negatives are a route too."),
            ],
            "vida": ["It's a card game played in many countries with an ordinary deck: four cards are turned over and whoever says a solution first wins.",
                     "Factorising the target is the same idea used to simplify fractions or to solve quadratic equations by trial."],
        },
    },
    "contrarreloj": {
        "es": {
            "que": "Preguntas de cálculo una detrás de otra, contra el reloj: tablas, sumas y restas, potencias, porcentajes o fracciones.",
            "descobriras": "Qué cálculos tienes automatizados y cuáles no, y trucos que hacen rápidos los que parecían lentos.",
            "mates": "Tablas de multiplicar, potencias, porcentajes y fracciones de una cantidad.",
            "nivell": "Para todos · 1 o 2 minutos",
            "reptes": [
                ("Haz una partida de un minuto de «Tablas» y apunta los aciertos. Repítela tres veces. ¿Cuánto mejoras?",
                 "Lo normal es mejorar bastante en las primeras partidas y después estancarse: a partir de ahí, lo que hace ir más rápido ya no es pensar más deprisa sino tener los resultados memorizados."),
                ("En «Porcentajes», ¿cómo se calcula de cabeza el 15 % de 80?",
                 "El 10 % es 8 y el 5 % es la mitad, 4: en total 12. Casi todos los porcentajes se montan con el 10 %, el 5 %, el 1 % y el 50 %."),
                ("En «Potencias», ¿cómo se calcula 49² sin multiplicar 49 · 49?",
                 "(50 − 1)² = 2500 − 100 + 1 = 2401. El cuadrado de un número cercano a uno redondo sale de la identidad (a − b)² = a² − 2ab + b²."),
            ],
            "vida": ["El cálculo rápido sirve para comprobar si un resultado de la calculadora tiene sentido: si 15 % de 80 sale 120, algo se ha tecleado mal.",
                     "En los deportes de mente, como el cálculo mental de competición, se entrena igual que aquí: series cortas, contra el reloj y mirando dónde se falla."],
        },
        "ca": {
            "que": "Preguntes de càlcul una darrere l'altra, contra rellotge: taules, sumes i restes, potències, percentatges o fraccions.",
            "descobriras": "Quins càlculs tens automatitzats i quins no, i trucs que fan ràpids els que semblaven lents.",
            "mates": "Taules de multiplicar, potències, percentatges i fraccions d'una quantitat.",
            "nivell": "Per a tothom · 1 o 2 minuts",
            "reptes": [
                ("Fes una partida d'un minut de «Taules» i apunta els encerts. Repeteix-la tres vegades. Quant millores?",
                 "El normal és millorar força a les primeres partides i després estancar-se: a partir d'aquí, el que fa anar més ràpid ja no és pensar més de pressa sinó tenir els resultats memoritzats."),
                ("A «Percentatges», com es calcula de memòria el 15 % de 80?",
                 "El 10 % és 8 i el 5 % n'és la meitat, 4: en total 12. Gairebé tots els percentatges es munten amb el 10 %, el 5 %, l'1 % i el 50 %."),
                ("A «Potències», com es calcula 49² sense multiplicar 49 · 49?",
                 "(50 − 1)² = 2500 − 100 + 1 = 2401. El quadrat d'un nombre proper a un de rodó surt de la identitat (a − b)² = a² − 2ab + b²."),
            ],
            "vida": ["El càlcul ràpid serveix per comprovar si un resultat de la calculadora té sentit: si el 15 % de 80 surt 120, alguna cosa s'ha teclejat malament.",
                     "En els esports de ment, com el càlcul mental de competició, s'entrena igual que aquí: sèries curtes, contra rellotge i mirant on es falla."],
        },
        "en": {
            "que": "Calculation questions one after another, against the clock: times tables, addition and subtraction, powers, percentages or fractions.",
            "descobriras": "Which calculations are automatic for you and which aren't, and tricks that make the slow ones fast.",
            "mates": "Times tables, powers, percentages and fractions of an amount.",
            "nivell": "For everyone · 1 or 2 minutes",
            "reptes": [
                ("Play a one-minute round of «Tables» and write down your score. Repeat it three times. How much do you improve?",
                 "You usually improve a lot in the first rounds and then level off: from then on, what makes you faster is not thinking quicker but having the results memorised."),
                ("In «Percentages», how do you work out 15 % of 80 in your head?",
                 "10 % is 8 and 5 % is half of that, 4: 12 in total. Almost every percentage can be built from 10 %, 5 %, 1 % and 50 %."),
                ("In «Powers», how do you work out 49² without multiplying 49 · 49?",
                 "(50 − 1)² = 2500 − 100 + 1 = 2401. The square of a number close to a round one comes from the identity (a − b)² = a² − 2ab + b²."),
            ],
            "vida": ["Quick mental arithmetic lets you check whether a calculator result makes sense: if 15 % of 80 comes out as 120, something was typed wrong.",
                     "In mind sports such as competitive mental calculation, people train just like this: short sets, against the clock, looking at where they slip."],
        },
    },
    "cadena": {
        "es": {
            "que": "Sale un número y luego operaciones, una detrás de otra, a un ritmo fijo. Hay que llevar la cuenta de cabeza y escribir el resultado al final.",
            "descobriras": "Que la dificultad no está en cada operación, que son fáciles, sino en no perder el número que llevas.",
            "mates": "Operaciones encadenadas, operaciones inversas, cálculo de cabeza.",
            "nivell": "Para todos · 2 minutos por cadena",
            "reptes": [
                ("Juega en normal con 8 operaciones y un ritmo de 2,5 s. Después sube a 12 operaciones. ¿Qué cuesta más, más operaciones o más rapidez?",
                 "Para la mayoría, la rapidez: con más operaciones solo hay que aguantar, pero si el ritmo es alto no da tiempo a terminar una antes de que llegue la siguiente."),
                ("Cuando falles, mira los pasos con «Ver el resultado» y busca dónde te has equivocado. ¿Es al principio o al final?",
                 "Muchas veces es en una operación en la que el número cambia de decena o de centena (por ejemplo, 47 + 8), o justo después de una división. Son los puntos donde conviene ir más despacio."),
                ("Una cadena empieza en un número, hace × 3, + 6, la mitad y − 3, y acaba en 9. ¿En qué número empezaba?",
                 "Se deshace al revés con las operaciones inversas: 9 + 3 = 12, el doble 24, − 6 = 18, entre 3 = 6. Empezaba en 6."),
            ],
            "vida": ["Es lo que se hace al sumar una compra mientras se van pasando los productos, o al llevar la cuenta de los puntos en un juego.",
                     "Deshacer una cadena con las operaciones inversas es exactamente lo que se hace al despejar una ecuación."],
        },
        "ca": {
            "que": "Surt un nombre i després operacions, una darrere l'altra, a un ritme fix. Cal portar el compte de memòria i escriure el resultat al final.",
            "descobriras": "Que la dificultat no és a cada operació, que són fàcils, sinó a no perdre el nombre que portes.",
            "mates": "Operacions encadenades, operacions inverses, càlcul mental.",
            "nivell": "Per a tothom · 2 minuts per cadena",
            "reptes": [
                ("Juga en normal amb 8 operacions i un ritme de 2,5 s. Després puja a 12 operacions. Què costa més, més operacions o més rapidesa?",
                 "Per a la majoria, la rapidesa: amb més operacions només cal aguantar, però si el ritme és alt no hi ha temps d'acabar-ne una abans que arribi la següent."),
                ("Quan fallis, mira els passos amb «Veure el resultat» i busca on t'has equivocat. És al principi o al final?",
                 "Moltes vegades és en una operació en què el nombre canvia de desena o de centena (per exemple, 47 + 8), o just després d'una divisió. Són els punts on convé anar més a poc a poc."),
                ("Una cadena comença en un nombre, fa × 3, + 6, la meitat i − 3, i acaba en 9. En quin nombre començava?",
                 "Es desfà al revés amb les operacions inverses: 9 + 3 = 12, el doble 24, − 6 = 18, entre 3 = 6. Començava en 6."),
            ],
            "vida": ["És el que es fa quan es suma una compra mentre es van passant els productes, o quan es porta el compte dels punts en un joc.",
                     "Desfer una cadena amb les operacions inverses és exactament el que es fa quan s'aïlla la incògnita d'una equació."],
        },
        "en": {
            "que": "A number appears, then operations, one after another, at a fixed pace. You keep the running total in your head and type the result at the end.",
            "descobriras": "That the hard part isn't any single operation, which are all easy, but not losing the number you are carrying.",
            "mates": "Chained operations, inverse operations, mental arithmetic.",
            "nivell": "For everyone · 2 minutes a chain",
            "reptes": [
                ("Play on normal with 8 operations at 2.5 s. Then go up to 12 operations. What is harder, more operations or more speed?",
                 "For most people, speed: with more operations you just have to hold on, but at a high pace there's no time to finish one before the next arrives."),
                ("When you get one wrong, look at the steps with «Show the result» and find where you slipped. At the start or at the end?",
                 "Often it's an operation where the number crosses a ten or a hundred (say 47 + 8), or just after a division. Those are the points to slow down."),
                ("A chain starts at some number, does × 3, + 6, halve and − 3, and ends at 9. Where did it start?",
                 "Undo it backwards with the inverse operations: 9 + 3 = 12, double 24, − 6 = 18, divided by 3 = 6. It started at 6."),
            ],
            "vida": ["It's what you do when adding up shopping as the items go through, or when keeping score in a game.",
                     "Undoing a chain with inverse operations is exactly what you do when solving an equation."],
        },
    },
    "estimacion": {
        "es": {
            "que": "Sale una operación con números poco redondos y tienes unos segundos para dar una aproximación. Cuanto más cerca, más puntos.",
            "descobriras": "Cómo redondear para que los errores se compensen, y cuánto se equivoca una estimación según cómo redondees.",
            "mates": "Redondeo, cifras significativas, error relativo, orden de magnitud.",
            "nivell": "Desde 1.º de ESO · 5 minutos",
            "reptes": [
                ("Juega en normal con 8 segundos. En cada producto, redondea un factor hacia arriba y el otro hacia abajo. ¿Ganas puntos?",
                 "Sí: 47 · 83 ≈ 50 · 80 = 4000, y el exacto es 3901 (un 2,5 % de error). Si redondeas los dos hacia arriba, 50 · 90 = 4500, te vas un 15 %. Los errores de los dos factores se suman."),
                ("Haz una ronda en difícil con 5 segundos. ¿Qué es más importante, acertar las primeras cifras o el número de cifras?",
                 "El número de cifras (el orden de magnitud): equivocarse en un cero es un error del 900 %. Primero se decide si es del orden de mil, diez mil…, y después se afina."),
                ("¿Por qué en las divisiones conviene redondear el dividendo y el divisor en el mismo sentido?",
                 "Porque al dividir los errores relativos se restan: si los dos suben un 5 %, el cociente casi no cambia. En los productos pasa al revés: se suman."),
            ],
            "vida": ["Estimar es lo que hace un científico antes de calcular: Enrico Fermi era famoso por dar respuestas bastante buenas a preguntas como «¿cuántos afinadores de piano hay en Chicago?».",
                     "En la compra, saber que tres cosas de 2,95 € cuestan unos 9 € evita sorpresas en la caja."],
        },
        "ca": {
            "que": "Surt una operació amb nombres poc rodons i tens uns segons per donar-ne una aproximació. Com més a prop, més punts.",
            "descobriras": "Com arrodonir perquè els errors es compensin, i quant s'equivoca una estimació segons com arrodoneixis.",
            "mates": "Arrodoniment, xifres significatives, error relatiu, ordre de magnitud.",
            "nivell": "Des d'1r d'ESO · 5 minuts",
            "reptes": [
                ("Juga en normal amb 8 segons. A cada producte, arrodoneix un factor cap amunt i l'altre cap avall. Guanyes punts?",
                 "Sí: 47 · 83 ≈ 50 · 80 = 4000, i l'exacte és 3901 (un 2,5 % d'error). Si arrodoneixes els dos cap amunt, 50 · 90 = 4500, te'n vas un 15 %. Els errors dels dos factors se sumen."),
                ("Fes una ronda en difícil amb 5 segons. Què és més important, encertar les primeres xifres o el nombre de xifres?",
                 "El nombre de xifres (l'ordre de magnitud): equivocar-se en un zero és un error del 900 %. Primer es decideix si és de l'ordre de mil, deu mil…, i després s'afina."),
                ("Per què en les divisions convé arrodonir el dividend i el divisor en el mateix sentit?",
                 "Perquè en dividir els errors relatius es resten: si tots dos pugen un 5 %, el quocient gairebé no canvia. En els productes passa al revés: se sumen."),
            ],
            "vida": ["Estimar és el que fa un científic abans de calcular: Enrico Fermi era famós per donar respostes força bones a preguntes com «quants afinadors de pianos hi ha a Chicago?».",
                     "A la compra, saber que tres coses de 2,95 € costen uns 9 € evita sorpreses a la caixa."],
        },
        "en": {
            "que": "An operation with awkward numbers appears and you have a few seconds to give an approximation. The closer you are, the more points.",
            "descobriras": "How to round so that the errors cancel out, and how far off an estimate is depending on how you round.",
            "mates": "Rounding, significant figures, relative error, order of magnitude.",
            "nivell": "From 1st ESO · 5 minutes",
            "reptes": [
                ("Play on normal with 8 seconds. In each product, round one factor up and the other down. Do you score?",
                 "Yes: 47 · 83 ≈ 50 · 80 = 4000, and the exact answer is 3901 (2.5 % off). If you round both up, 50 · 90 = 4500, you are 15 % out. The errors of the two factors add up."),
                ("Play a round on hard with 5 seconds. What matters more, getting the first digits right or the number of digits?",
                 "The number of digits (the order of magnitude): a missing zero is a 900 % error. First decide whether it's in the thousands, tens of thousands…, then refine."),
                ("Why, when dividing, should you round the dividend and the divisor in the same direction?",
                 "Because in a division the relative errors subtract: if both go up 5 %, the quotient barely changes. In products it's the opposite: they add."),
            ],
            "vida": ["Estimating is what a scientist does before calculating: Enrico Fermi was famous for giving fairly good answers to questions like «how many piano tuners are there in Chicago?».",
                     "When shopping, knowing that three items at €2.95 come to about €9 avoids surprises at the till."],
        },
    },
    "piramide": {
        "es": {
            "que": "Una pirámide de ladrillos en la que cada uno es la suma de los dos que tiene debajo. Faltan algunos y hay que encontrarlos.",
            "descobriras": "Cuándo basta con sumar y restar y cuándo hace falta una incógnita y una ecuación. Y qué tiene que ver la pirámide con el triángulo de Pascal.",
            "mates": "Sumas y restas, operaciones inversas, lenguaje algebraico, ecuaciones de primer grado.",
            "nivell": "Desde 1.º de ESO; el nivel difícil, 2.º de ESO · 10 minutos",
            "reptes": [
                ("Resuelve una pirámide fácil de 3 pisos. ¿Qué operación usas para bajar de un piso al de debajo?",
                 "La resta: si conoces un ladrillo y uno de los dos de debajo, el otro es la diferencia. Para subir se suma; para bajar se resta."),
                ("Resuelve una difícil de 4 pisos. Llama x a un ladrillo de la base que falta y escribe los demás en función de x.",
                 "Cada ladrillo queda como «número + número · x». El de arriba da una ecuación de primer grado: al despejar x sale el ladrillo y, con él, todos los demás."),
                ("En una pirámide de 4 pisos con base a, b, c, d, ¿cuánto vale el ladrillo de arriba?",
                 "a + 3b + 3c + d: los coeficientes 1, 3, 3, 1 son la fila 3 del triángulo de Pascal. Los ladrillos del centro de la base cuentan más porque llegan arriba por más caminos."),
            ],
            "vida": ["Las pirámides numéricas son un clásico de los libros de cálculo de primaria y secundaria de muchos países porque obligan a pensar en las operaciones inversas.",
                     "El mismo cálculo, sumar vecinos piso a piso, es el que hace un filtro de suavizado en una imagen o en una señal de audio."],
        },
        "ca": {
            "que": "Una piràmide de maons en què cadascun és la suma dels dos que té a sota. En falten alguns i cal trobar-los.",
            "descobriras": "Quan n'hi ha prou de sumar i restar i quan cal una incògnita i una equació. I què té a veure la piràmide amb el triangle de Pascal.",
            "mates": "Sumes i restes, operacions inverses, llenguatge algebraic, equacions de primer grau.",
            "nivell": "Des d'1r d'ESO; el nivell difícil, 2n d'ESO · 10 minuts",
            "reptes": [
                ("Resol una piràmide fàcil de 3 pisos. Quina operació fas servir per baixar d'un pis al de sota?",
                 "La resta: si coneixes un maó i un dels dos de sota, l'altre és la diferència. Per pujar se suma; per baixar es resta."),
                ("Resol-ne una de difícil de 4 pisos. Digues x a un maó de la base que falta i escriu els altres en funció d'x.",
                 "Cada maó queda com a «nombre + nombre · x». El de dalt dona una equació de primer grau: quan aïlles x surt el maó i, amb ell, tots els altres."),
                ("En una piràmide de 4 pisos amb base a, b, c, d, quant val el maó de dalt?",
                 "a + 3b + 3c + d: els coeficients 1, 3, 3, 1 són la fila 3 del triangle de Pascal. Els maons del centre de la base compten més perquè arriben a dalt per més camins."),
            ],
            "vida": ["Les piràmides numèriques són un clàssic dels llibres de càlcul de primària i secundària de molts països perquè obliguen a pensar en les operacions inverses.",
                     "El mateix càlcul, sumar veïns pis a pis, és el que fa un filtre de suavitzat en una imatge o en un senyal d'àudio."],
        },
        "en": {
            "que": "A pyramid of bricks in which each brick is the sum of the two below it. Some are missing and you have to find them.",
            "descobriras": "When adding and subtracting is enough and when you need an unknown and an equation. And what the pyramid has to do with Pascal's triangle.",
            "mates": "Addition and subtraction, inverse operations, algebraic language, linear equations.",
            "nivell": "From 1st ESO; the hard level, 2nd ESO · 10 minutes",
            "reptes": [
                ("Solve an easy pyramid with 3 rows. Which operation do you use to go down a row?",
                 "Subtraction: if you know a brick and one of the two below it, the other is the difference. To go up you add; to go down you subtract."),
                ("Solve a hard one with 4 rows. Call a missing base brick x and write the others in terms of x.",
                 "Each brick becomes «number + number · x». The top brick gives a linear equation: solving for x gives that brick and, with it, all the rest."),
                ("In a 4-row pyramid with base a, b, c, d, what is the top brick?",
                 "a + 3b + 3c + d: the coefficients 1, 3, 3, 1 are row 3 of Pascal's triangle. The bricks in the middle of the base count more because they reach the top by more paths."),
            ],
            "vida": ["Number pyramids are a classic of arithmetic textbooks in many countries because they make you think about inverse operations.",
                     "The same calculation, adding neighbours row by row, is what a smoothing filter does to an image or an audio signal."],
        },
    },
    "ecuaciones": {
        "es": {
            "que": "Una balanza en equilibrio, o dos mesas con cajas de cerillas cerradas y cerillas sueltas. Hay que averiguar cuánto pesa cada x o cuántas cerillas hay en cada caja.",
            "descobriras": "Por qué se puede «pasar restando» o «pasar dividiendo»: es quitar o repartir lo mismo a los dos lados.",
            "mates": "Ecuaciones de primer grado, igualdad, transformaciones equivalentes.",
            "nivell": "1.º y 2.º de ESO · 15 minutos",
            "reptes": [
                ("En normal, resuelve una ecuación con la balanza y apunta cada paso como ecuación (por ejemplo, 3x + 2 = 11 → 3x = 9).",
                 "Cada vez que quitas una pesa de 1 de los dos platos, en la ecuación restas 1 a los dos miembros. Lo que en clase se llama «pasar restando» es eso."),
                ("En difícil, la x está en los dos lados. ¿Qué conviene quitar primero, las x o las unidades?",
                 "Da igual el orden, pero conviene quitar primero las x del lado que tiene menos: así nunca queda un número negativo de x, que la balanza no sabría representar."),
                ("Escribe en «Tu ecuación» 2x + 7 = x + 3. ¿Qué pasa? ¿Por qué?",
                 "Al quitar x de cada lado queda x + 7 = 3: haría falta quitar 7 de un plato que solo tiene 3. La solución es x = −4, un número negativo, y con pesas o cerillas no se puede representar. Los modelos tienen límites."),
            ],
            "vida": ["Una balanza de dos platos es literalmente una ecuación: así se pesaba en los mercados antes de las básculas electrónicas.",
                     "Calcular cuánto cuesta cada cosa sabiendo el total de una compra, o cuántas horas hacen falta para llegar a un objetivo, es plantear y resolver una ecuación."],
        },
        "ca": {
            "que": "Una balança en equilibri, o dues taules amb capses de llumins tancades i llumins solts. Cal esbrinar quant pesa cada x o quants llumins hi ha a cada capsa.",
            "descobriras": "Per què es pot «passar restant» o «passar dividint»: és treure o repartir el mateix als dos costats.",
            "mates": "Equacions de primer grau, igualtat, transformacions equivalents.",
            "nivell": "1r i 2n d'ESO · 15 minuts",
            "reptes": [
                ("En normal, resol una equació amb la balança i apunta cada pas com a equació (per exemple, 3x + 2 = 11 → 3x = 9).",
                 "Cada vegada que treus una pesa d'1 dels dos plats, a l'equació restes 1 als dos membres. El que a classe se'n diu «passar restant» és això."),
                ("En difícil, la x és als dos costats. Què convé treure primer, les x o les unitats?",
                 "L'ordre és igual, però convé treure primer les x del costat que en té menys: així no queda mai un nombre negatiu d'x, que la balança no sabria representar."),
                ("Escriu a «La teva equació» 2x + 7 = x + 3. Què passa? Per què?",
                 "Quan treus x de cada costat queda x + 7 = 3: caldria treure 7 d'un plat que només en té 3. La solució és x = −4, un nombre negatiu, i amb peses o llumins no es pot representar. Els models tenen límits."),
            ],
            "vida": ["Una balança de dos plats és literalment una equació: així es pesava als mercats abans de les bàscules electròniques.",
                     "Calcular quant costa cada cosa sabent el total d'una compra, o quantes hores calen per arribar a un objectiu, és plantejar i resoldre una equació."],
        },
        "en": {
            "que": "A balance in equilibrium, or two tables with closed matchboxes and loose matches. You have to work out what each x weighs or how many matches are in each box.",
            "descobriras": "Why you can «move a term to the other side»: it is taking away or sharing out the same amount on both sides.",
            "mates": "Linear equations, equality, equivalent transformations.",
            "nivell": "1st and 2nd ESO · 15 minutes",
            "reptes": [
                ("On normal, solve an equation with the balance and write each step as an equation (for example, 3x + 2 = 11 → 3x = 9).",
                 "Each time you take a weight of 1 off both pans, in the equation you subtract 1 from both sides. What we call «moving it across» is exactly that."),
                ("On hard, x is on both sides. What should you take away first, the x's or the units?",
                 "The order doesn't matter, but it helps to take away the x's from the side that has fewer first: that way you never end up with a negative number of x's, which the balance can't show."),
                ("Type 2x + 7 = x + 3 into «Your equation». What happens? Why?",
                 "Taking x off each side leaves x + 7 = 3: you'd need to take 7 from a pan that only has 3. The solution is x = −4, a negative number, and weights or matches can't show it. Models have limits."),
            ],
            "vida": ["A two-pan balance is literally an equation: that's how goods were weighed at markets before electronic scales.",
                     "Working out what each item costs from the total of a shopping trip, or how many hours you need to reach a goal, is setting up and solving an equation."],
        },
    },
}

FONS = {
    "cifras": {
        "es": r"""
<h3>Cuántas maneras hay</h3>
<p>Con 6 números se elige una pareja (hay \(\binom{6}{2} = 15\)) y una de las operaciones posibles: suma, producto y, según el orden, dos restas y dos divisiones, hasta 6. Queda una lista de 5 números y se repite. Contando todas las secuencias, sin quitar las repetidas ni las que no son válidas,</p>
\[15 \cdot 10 \cdot 6 \cdot 3 \cdot 1 \cdot 6^5 = 2\,700 \cdot 7\,776 \approx 2{,}1 \cdot 10^7.\]
<p>Son unos veinte millones de caminos: un ordenador los recorre en un momento (es lo que hace «¿Se puede?»), pero una persona no. Por eso el juego premia la estrategia y no la fuerza bruta.</p>
<h3>La estrategia del múltiplo cercano</h3>
<p>Si el objetivo es \(N\) y tienes un número grande \(g\), se escribe \(N = g \cdot q + r\) con \(q\) y \(r\) pequeños (la división entera). El problema se parte en dos más fáciles: hacer \(q\) y hacer \(r\) con los números que quedan. Con \(N = 754\) y \(g = 25\): \(754 = 25 \cdot 30 + 4\).</p>
<p>Se puede refinar: a veces conviene pasarse y restar, \(N = g \cdot (q+1) - (g - r)\). Con \(N = 746\): \(25 \cdot 30 - 4\).</p>
<h3>Por qué la división tiene que ser exacta</h3>
<p>Con fracciones, el juego sería otro: los números alcanzables serían muchísimos más y casi cualquier objetivo saldría. Exigir naturales es lo que hace que haya objetivos imposibles, y que pensar en divisores y múltiplos dé ventaja.</p>
""",
        "ca": r"""
<h3>Quantes maneres hi ha</h3>
<p>Amb 6 nombres es tria una parella (n'hi ha \(\binom{6}{2} = 15\)) i una de les operacions possibles: suma, producte i, segons l'ordre, dues restes i dues divisions, fins a 6. Queda una llista de 5 nombres i es repeteix. Comptant totes les seqüències, sense treure les repetides ni les que no són vàlides,</p>
\[15 \cdot 10 \cdot 6 \cdot 3 \cdot 1 \cdot 6^5 = 2\,700 \cdot 7\,776 \approx 2{,}1 \cdot 10^7.\]
<p>Són uns vint milions de camins: un ordinador els recorre en un moment (és el que fa «Es pot?»), però una persona no. Per això el joc premia l'estratègia i no la força bruta.</p>
<h3>L'estratègia del múltiple proper</h3>
<p>Si l'objectiu és \(N\) i tens un nombre gran \(g\), s'escriu \(N = g \cdot q + r\) amb \(q\) i \(r\) petits (la divisió entera). El problema es parteix en dos de més fàcils: fer \(q\) i fer \(r\) amb els nombres que queden. Amb \(N = 754\) i \(g = 25\): \(754 = 25 \cdot 30 + 4\).</p>
<p>Es pot afinar: de vegades convé passar-se i restar, \(N = g \cdot (q+1) - (g - r)\). Amb \(N = 746\): \(25 \cdot 30 - 4\).</p>
<h3>Per què la divisió ha de ser exacta</h3>
<p>Amb fraccions, el joc seria un altre: els nombres que s'hi poden fer serien moltíssims més i gairebé qualsevol objectiu sortiria. Exigir naturals és el que fa que hi hagi objectius impossibles, i que pensar en divisors i múltiples doni avantatge.</p>
""",
        "en": r"""
<h3>How many ways there are</h3>
<p>With 6 numbers you choose a pair (there are \(\binom{6}{2} = 15\)) and one of the possible operations: addition, multiplication and, depending on the order, two subtractions and two divisions, up to 6. That leaves a list of 5 numbers and you repeat. Counting every sequence, without removing repeats or invalid ones,</p>
\[15 \cdot 10 \cdot 6 \cdot 3 \cdot 1 \cdot 6^5 = 2\,700 \cdot 7\,776 \approx 2.1 \cdot 10^7.\]
<p>About twenty million routes: a computer runs through them in an instant (that's what «Is it possible?» does), but a person can't. That's why the game rewards strategy rather than brute force.</p>
<h3>The nearby-multiple strategy</h3>
<p>If the target is \(N\) and you have a large number \(g\), write \(N = g \cdot q + r\) with \(q\) and \(r\) small (integer division). The problem splits into two easier ones: make \(q\) and make \(r\) from the numbers left. With \(N = 754\) and \(g = 25\): \(754 = 25 \cdot 30 + 4\).</p>
<p>You can refine it: sometimes it pays to overshoot and subtract, \(N = g \cdot (q+1) - (g - r)\). With \(N = 746\): \(25 \cdot 30 - 4\).</p>
<h3>Why division has to be exact</h3>
<p>With fractions it would be a different game: far more numbers could be made and almost any target would come out. Requiring whole numbers is what makes some targets impossible, and what gives an advantage to thinking in factors and multiples.</p>
""",
    },
    "haz-24": {
        "es": r"""
<h3>Las manos posibles</h3>
<p>Con cartas del 1 al 13 y sin importar el orden, hay \(\binom{16}{4} = 1820\) manos distintas (combinaciones con repetición de 4 elementos entre 13). Permitiendo fracciones, 1362 tienen solución y 458 no; por ejemplo, 1, 1, 1, 1 o 1, 1, 1, 2.</p>
<h3>Por qué a veces hacen falta fracciones</h3>
<p>Con 1, 5, 5, 5 los productos y sumas de naturales no llegan a 24, pero</p>
\[5 \cdot \left(5 - \frac{1}{5}\right) = 5 \cdot \frac{24}{5} = 24.\]
<p>La idea: 24 no es múltiplo de 5, así que se fabrica \(\tfrac{24}{5}\) y se multiplica por 5. Igual con 3, 3, 8, 8: \(8 : \left(3 - \tfrac{8}{3}\right) = 8 : \tfrac{1}{3} = 24\).</p>
<h3>Cómo lo resuelve el ordenador</h3>
<p>Prueba todas las parejas y operaciones, como en Cifras, pero con 4 números el árbol es pequeño: \(\binom{4}{2} \cdot 6 \cdot \binom{3}{2} \cdot 6 \cdot 6 = 6 \cdot 6 \cdot 3 \cdot 6 \cdot 6 = 3888\) caminos. Para el nivel fácil, se queda solo con las manos que se resuelven sin salir de los naturales; para el difícil, con las que solo se resuelven saliendo de ellos.</p>
""",
        "ca": r"""
<h3>Les mans possibles</h3>
<p>Amb cartes de l'1 al 13 i sense que importi l'ordre, hi ha \(\binom{16}{4} = 1820\) mans diferents (combinacions amb repetició de 4 elements entre 13). Permetent fraccions, 1362 tenen solució i 458 no; per exemple, 1, 1, 1, 1 o 1, 1, 1, 2.</p>
<h3>Per què de vegades calen fraccions</h3>
<p>Amb 1, 5, 5, 5 els productes i les sumes de naturals no arriben a 24, però</p>
\[5 \cdot \left(5 - \frac{1}{5}\right) = 5 \cdot \frac{24}{5} = 24.\]
<p>La idea: 24 no és múltiple de 5, així que es fabrica \(\tfrac{24}{5}\) i es multiplica per 5. Igual amb 3, 3, 8, 8: \(8 : \left(3 - \tfrac{8}{3}\right) = 8 : \tfrac{1}{3} = 24\).</p>
<h3>Com ho resol l'ordinador</h3>
<p>Prova totes les parelles i operacions, com a Xifres, però amb 4 nombres l'arbre és petit: \(\binom{4}{2} \cdot 6 \cdot \binom{3}{2} \cdot 6 \cdot 6 = 6 \cdot 6 \cdot 3 \cdot 6 \cdot 6 = 3888\) camins. Per al nivell fàcil, es queda només amb les mans que es resolen sense sortir dels naturals; per al difícil, amb les que només es resolen sortint-ne.</p>
""",
        "en": r"""
<h3>The possible hands</h3>
<p>With cards from 1 to 13 and order not mattering, there are \(\binom{16}{4} = 1820\) different hands (combinations with repetition of 4 out of 13). Allowing fractions, 1362 can be solved and 458 can't; for example 1, 1, 1, 1 or 1, 1, 1, 2.</p>
<h3>Why fractions are sometimes needed</h3>
<p>With 1, 5, 5, 5 whole-number sums and products don't reach 24, but</p>
\[5 \cdot \left(5 - \frac{1}{5}\right) = 5 \cdot \frac{24}{5} = 24.\]
<p>The idea: 24 is not a multiple of 5, so you build \(\tfrac{24}{5}\) and multiply by 5. Likewise with 3, 3, 8, 8: \(8 \div \left(3 - \tfrac{8}{3}\right) = 8 \div \tfrac{1}{3} = 24\).</p>
<h3>How the computer solves it</h3>
<p>It tries every pair and operation, as in Numbers, but with 4 numbers the tree is small: \(\binom{4}{2} \cdot 6 \cdot \binom{3}{2} \cdot 6 \cdot 6 = 6 \cdot 6 \cdot 3 \cdot 6 \cdot 6 = 3888\) routes. For the easy level it keeps only hands solvable without leaving the whole numbers; for the hard level, those that can only be solved by leaving them.</p>
""",
    },
    "contrarreloj": {
        "es": r"""
<h3>Trucos que son álgebra</h3>
<p>Casi todos los trucos de cálculo rápido son identidades que se usan sin escribirlas:</p>
<ul>
<li>Multiplicar por 9 o por 11: \(9a = 10a - a\), \(11a = 10a + a\). Así \(9 \cdot 47 = 470 - 47 = 423\).</li>
<li>Cuadrados cerca de un número redondo: \((a \pm b)^2 = a^2 \pm 2ab + b^2\). Así \(52^2 = 2500 + 200 + 4 = 2704\).</li>
<li>Productos simétricos: \((a+b)(a-b) = a^2 - b^2\). Así \(48 \cdot 52 = 2500 - 4 = 2496\).</li>
<li>Porcentajes: \(p\,\%\) de \(N\) es \(\tfrac{p \cdot N}{100}\), y es lo mismo que \(N\,\%\) de \(p\). El 8 % de 50 es el 50 % de 8: 4.</li>
<li>Fracciones de una cantidad: \(\tfrac{3}{4}\) de 60 es «la cuarta parte, 15, tres veces»: 45.</li>
</ul>
<h3>Por qué entrenar ayuda</h3>
<p>Un cálculo se puede hacer de dos maneras: reconstruyéndolo (\(7 \cdot 8\) es \(7 \cdot 4\) dos veces) o recuperándolo de memoria (\(56\)). Lo segundo es mucho más rápido y deja la cabeza libre para el resto del problema. Las series cortas contra el reloj, repetidas en días distintos, son una manera eficaz de pasar cálculos de un grupo al otro.</p>
""",
        "ca": r"""
<h3>Trucs que són àlgebra</h3>
<p>Gairebé tots els trucs de càlcul ràpid són identitats que es fan servir sense escriure-les:</p>
<ul>
<li>Multiplicar per 9 o per 11: \(9a = 10a - a\), \(11a = 10a + a\). Així \(9 \cdot 47 = 470 - 47 = 423\).</li>
<li>Quadrats a prop d'un nombre rodó: \((a \pm b)^2 = a^2 \pm 2ab + b^2\). Així \(52^2 = 2500 + 200 + 4 = 2704\).</li>
<li>Productes simètrics: \((a+b)(a-b) = a^2 - b^2\). Així \(48 \cdot 52 = 2500 - 4 = 2496\).</li>
<li>Percentatges: el \(p\,\%\) de \(N\) és \(\tfrac{p \cdot N}{100}\), i és el mateix que el \(N\,\%\) de \(p\). El 8 % de 50 és el 50 % de 8: 4.</li>
<li>Fraccions d'una quantitat: \(\tfrac{3}{4}\) de 60 és «la quarta part, 15, tres vegades»: 45.</li>
</ul>
<h3>Per què entrenar ajuda</h3>
<p>Un càlcul es pot fer de dues maneres: reconstruint-lo (\(7 \cdot 8\) és \(7 \cdot 4\) dues vegades) o recuperant-lo de memòria (\(56\)). El segon és molt més ràpid i deixa el cap lliure per a la resta del problema. Les sèries curtes contra rellotge, repetides en dies diferents, són una manera eficaç de passar càlculs d'un grup a l'altre.</p>
""",
        "en": r"""
<h3>Tricks that are algebra</h3>
<p>Almost every quick-calculation trick is an identity used without writing it down:</p>
<ul>
<li>Multiplying by 9 or 11: \(9a = 10a - a\), \(11a = 10a + a\). So \(9 \cdot 47 = 470 - 47 = 423\).</li>
<li>Squares near a round number: \((a \pm b)^2 = a^2 \pm 2ab + b^2\). So \(52^2 = 2500 + 200 + 4 = 2704\).</li>
<li>Symmetric products: \((a+b)(a-b) = a^2 - b^2\). So \(48 \cdot 52 = 2500 - 4 = 2496\).</li>
<li>Percentages: \(p\,\%\) of \(N\) is \(\tfrac{p \cdot N}{100}\), the same as \(N\,\%\) of \(p\). 8 % of 50 is 50 % of 8: 4.</li>
<li>Fractions of an amount: \(\tfrac{3}{4}\) of 60 is «a quarter, 15, three times»: 45.</li>
</ul>
<h3>Why practice helps</h3>
<p>A calculation can be done in two ways: by rebuilding it (\(7 \cdot 8\) is \(7 \cdot 4\) twice) or by recalling it (\(56\)). The second is much faster and leaves your mind free for the rest of the problem. Short timed sets, repeated on different days, are an effective way of moving calculations from the first group to the second.</p>
""",
    },
    "cadena": {
        "es": r"""
<h3>Una cadena es una composición de funciones</h3>
<p>Cada paso es una función: \(f_1(x) = x + 7\), \(f_2(x) = 3x\), \(f_3(x) = x/2\)… y el resultado final es la composición</p>
\[r = f_n(\cdots f_2(f_1(x_0))\cdots) = (f_n \circ \cdots \circ f_1)(x_0).\]
<p>Para saber de dónde se partía, se aplican las inversas en orden contrario:</p>
\[x_0 = (f_1^{-1} \circ \cdots \circ f_n^{-1})(r).\]
<p>Es la misma regla que al quitarse los calcetines y los zapatos: lo último que se puso es lo primero que se quita. Y es lo que se hace al despejar una ecuación: \(\tfrac{3x + 6}{2} - 3 = 9\) se deshace sumando 3, multiplicando por 2, restando 6 y dividiendo entre 3.</p>
<h3>Por qué todos los números son naturales</h3>
<p>El generador elige cada operación mirando el número que hay en ese momento: solo divide si la división es exacta y no resta más de lo que hay. Así el resultado intermedio nunca sale de los naturales del 1 al 200, y la dificultad está en el ritmo, no en las cuentas.</p>
<h3>La memoria de trabajo</h3>
<p>La cabeza puede tener a la vez muy pocos datos «en uso». Una cadena obliga a guardar uno solo, el número actual, y a sustituirlo cada pocos segundos. Por eso ayuda decirlo en voz baja: repetirlo lo mantiene vivo mientras se lee la operación siguiente.</p>
""",
        "ca": r"""
<h3>Una cadena és una composició de funcions</h3>
<p>Cada pas és una funció: \(f_1(x) = x + 7\), \(f_2(x) = 3x\), \(f_3(x) = x/2\)… i el resultat final és la composició</p>
\[r = f_n(\cdots f_2(f_1(x_0))\cdots) = (f_n \circ \cdots \circ f_1)(x_0).\]
<p>Per saber d'on es partia, s'apliquen les inverses en l'ordre contrari:</p>
\[x_0 = (f_1^{-1} \circ \cdots \circ f_n^{-1})(r).\]
<p>És la mateixa regla que quan et treus els mitjons i les sabates: el que et vas posar l'últim és el primer que et treus. I és el que es fa quan s'aïlla la incògnita: \(\tfrac{3x + 6}{2} - 3 = 9\) es desfà sumant 3, multiplicant per 2, restant 6 i dividint entre 3.</p>
<h3>Per què tots els nombres són naturals</h3>
<p>El generador tria cada operació mirant el nombre que hi ha en aquell moment: només divideix si la divisió és exacta i no resta més del que hi ha. Així el resultat intermedi no surt mai dels naturals de l'1 al 200, i la dificultat és al ritme, no als comptes.</p>
<h3>La memòria de treball</h3>
<p>El cap pot tenir alhora molt poques dades «en ús». Una cadena obliga a guardar-ne una sola, el nombre actual, i a substituir-la cada pocs segons. Per això ajuda dir-lo en veu baixa: repetir-lo el manté viu mentre es llegeix l'operació següent.</p>
""",
        "en": r"""
<h3>A chain is a composition of functions</h3>
<p>Each step is a function: \(f_1(x) = x + 7\), \(f_2(x) = 3x\), \(f_3(x) = x/2\)… and the final result is the composition</p>
\[r = f_n(\cdots f_2(f_1(x_0))\cdots) = (f_n \circ \cdots \circ f_1)(x_0).\]
<p>To find the starting number, apply the inverses in reverse order:</p>
\[x_0 = (f_1^{-1} \circ \cdots \circ f_n^{-1})(r).\]
<p>It's the same rule as taking off socks and shoes: what went on last comes off first. And it's what you do when solving an equation: \(\tfrac{3x + 6}{2} - 3 = 9\) is undone by adding 3, multiplying by 2, subtracting 6 and dividing by 3.</p>
<h3>Why every number is a whole number</h3>
<p>The generator picks each operation by looking at the current number: it only divides when the division is exact and never subtracts more than there is. So the running total never leaves the whole numbers from 1 to 200, and the difficulty is in the pace, not the sums.</p>
<h3>Working memory</h3>
<p>The mind can hold very few items «in use» at once. A chain makes you keep just one, the current number, and replace it every few seconds. That's why saying it under your breath helps: repeating it keeps it alive while you read the next operation.</p>
""",
    },
    "estimacion": {
        "es": r"""
<h3>El error relativo de un producto</h3>
<p>Si redondeas \(a\) a \(a(1 + e_1)\) y \(b\) a \(b(1 + e_2)\), con \(e_1\) y \(e_2\) pequeños,</p>
\[a(1+e_1) \cdot b(1+e_2) = ab\,(1 + e_1 + e_2 + e_1 e_2) \approx ab\,(1 + e_1 + e_2).\]
<p>Los errores relativos se suman. Con \(47 \to 50\) (\(e_1 \approx +6\,\%\)) y \(83 \to 80\) (\(e_2 \approx -3,6\,\%\)) queda un \(+2,5\,\%\): por eso conviene redondear un factor hacia arriba y el otro hacia abajo.</p>
<h3>Y el de un cociente</h3>
<p>Dividiendo, \(\dfrac{1+e_1}{1+e_2} \approx 1 + e_1 - e_2\): los errores se restan. Si los dos números suben a la vez, el cociente casi no cambia. Por ejemplo, \(\tfrac{618}{29} \approx \tfrac{600}{30} = 20\) (el exacto es 21,3).</p>
<h3>El orden de magnitud</h3>
<p>Un número se puede escribir como \(m \cdot 10^k\) con \(1 \le m < 10\). Estimar bien es, primero, acertar \(k\) y, después, \(m\). Un error en \(k\) multiplica o divide por 10; un error de una unidad en \(m\) es, como mucho, un factor 2. Los problemas de Fermi se resuelven así: se trocea la pregunta en factores que se pueden estimar y se multiplican órdenes de magnitud.</p>
""",
        "ca": r"""
<h3>L'error relatiu d'un producte</h3>
<p>Si arrodoneixes \(a\) a \(a(1 + e_1)\) i \(b\) a \(b(1 + e_2)\), amb \(e_1\) i \(e_2\) petits,</p>
\[a(1+e_1) \cdot b(1+e_2) = ab\,(1 + e_1 + e_2 + e_1 e_2) \approx ab\,(1 + e_1 + e_2).\]
<p>Els errors relatius se sumen. Amb \(47 \to 50\) (\(e_1 \approx +6\,\%\)) i \(83 \to 80\) (\(e_2 \approx -3,6\,\%\)) queda un \(+2,5\,\%\): per això convé arrodonir un factor cap amunt i l'altre cap avall.</p>
<h3>I el d'un quocient</h3>
<p>Dividint, \(\dfrac{1+e_1}{1+e_2} \approx 1 + e_1 - e_2\): els errors es resten. Si els dos nombres pugen alhora, el quocient gairebé no canvia. Per exemple, \(\tfrac{618}{29} \approx \tfrac{600}{30} = 20\) (l'exacte és 21,3).</p>
<h3>L'ordre de magnitud</h3>
<p>Un nombre es pot escriure com \(m \cdot 10^k\) amb \(1 \le m < 10\). Estimar bé és, primer, encertar \(k\) i, després, \(m\). Un error en \(k\) multiplica o divideix per 10; un error d'una unitat en \(m\) és, com a molt, un factor 2. Els problemes de Fermi es resolen així: es trosseja la pregunta en factors que es poden estimar i es multipliquen ordres de magnitud.</p>
""",
        "en": r"""
<h3>The relative error of a product</h3>
<p>If you round \(a\) to \(a(1 + e_1)\) and \(b\) to \(b(1 + e_2)\), with \(e_1\) and \(e_2\) small,</p>
\[a(1+e_1) \cdot b(1+e_2) = ab\,(1 + e_1 + e_2 + e_1 e_2) \approx ab\,(1 + e_1 + e_2).\]
<p>Relative errors add. With \(47 \to 50\) (\(e_1 \approx +6\,\%\)) and \(83 \to 80\) (\(e_2 \approx -3.6\,\%\)) you are left with \(+2.5\,\%\): that's why you round one factor up and the other down.</p>
<h3>And that of a quotient</h3>
<p>When dividing, \(\dfrac{1+e_1}{1+e_2} \approx 1 + e_1 - e_2\): the errors subtract. If both numbers go up together, the quotient barely changes. For example, \(\tfrac{618}{29} \approx \tfrac{600}{30} = 20\) (the exact value is 21.3).</p>
<h3>Order of magnitude</h3>
<p>A number can be written as \(m \cdot 10^k\) with \(1 \le m < 10\). Estimating well means getting \(k\) right first, then \(m\). A mistake in \(k\) multiplies or divides by 10; being one out in \(m\) is at most a factor of 2. Fermi problems are solved like this: break the question into factors you can estimate and multiply orders of magnitude.</p>
""",
    },
    "piramide": {
        "es": r"""
<h3>El ladrillo de arriba</h3>
<p>En una pirámide de \(n\) pisos con base \(a_0, a_1, \dots, a_{n-1}\), el ladrillo de arriba es</p>
\[\text{arriba} = \sum_{k=0}^{n-1} \binom{n-1}{k}\, a_k.\]
<p>Con 3 pisos, \(a + 2b + c\); con 4, \(a + 3b + 3c + d\); con 5, \(a + 4b + 6c + 4d + e\). El motivo: el coeficiente de \(a_k\) es el número de caminos que suben desde ese ladrillo hasta arriba, y en cada piso se puede subir por la izquierda o por la derecha. Son \(n-1\) decisiones y en \(k\) de ellas se va hacia un lado: \(\binom{n-1}{k}\) caminos, como en el triángulo de Pascal.</p>
<h3>Cuándo hace falta una ecuación</h3>
<p>Si en cada momento hay un ladrillo con sus dos de debajo conocidos, o uno de debajo y el de encima, basta con sumar o restar. Si no, ningún ladrillo se puede calcular directamente: se llama \(x\) a uno, todos los demás quedan como \(p + q\,x\) y el dato que sobra da una ecuación de primer grado. Por ejemplo, con base \(3, x, 5\) y arriba 20: \(3 + 2x + 5 = 20\), \(x = 6\).</p>
<h3>Cuántos datos hacen falta</h3>
<p>Una pirámide de \(n\) pisos tiene \(\tfrac{n(n+1)}{2}\) ladrillos, pero queda decidida por \(n\) de ellos (la base, por ejemplo). Con menos de \(n\) datos hay infinitas soluciones; con más, puede que ninguna. Las pirámides de esta página tienen exactamente los datos justos y en posiciones que dan una única solución.</p>
""",
        "ca": r"""
<h3>El maó de dalt</h3>
<p>En una piràmide de \(n\) pisos amb base \(a_0, a_1, \dots, a_{n-1}\), el maó de dalt és</p>
\[\text{dalt} = \sum_{k=0}^{n-1} \binom{n-1}{k}\, a_k.\]
<p>Amb 3 pisos, \(a + 2b + c\); amb 4, \(a + 3b + 3c + d\); amb 5, \(a + 4b + 6c + 4d + e\). El motiu: el coeficient d'\(a_k\) és el nombre de camins que pugen des d'aquell maó fins a dalt, i a cada pis es pot pujar per l'esquerra o per la dreta. Són \(n-1\) decisions i en \(k\) d'elles es va cap a un costat: \(\binom{n-1}{k}\) camins, com al triangle de Pascal.</p>
<h3>Quan cal una equació</h3>
<p>Si en cada moment hi ha un maó amb els dos de sota coneguts, o un de sota i el de sobre, n'hi ha prou de sumar o restar. Si no, cap maó es pot calcular directament: es diu \(x\) a un, tots els altres queden com \(p + q\,x\) i la dada que sobra dona una equació de primer grau. Per exemple, amb base \(3, x, 5\) i dalt 20: \(3 + 2x + 5 = 20\), \(x = 6\).</p>
<h3>Quantes dades calen</h3>
<p>Una piràmide de \(n\) pisos té \(\tfrac{n(n+1)}{2}\) maons, però queda decidida per \(n\) d'ells (la base, per exemple). Amb menys de \(n\) dades hi ha infinites solucions; amb més, potser cap. Les piràmides d'aquesta pàgina tenen exactament les dades justes i en posicions que donen una única solució.</p>
""",
        "en": r"""
<h3>The top brick</h3>
<p>In a pyramid with \(n\) rows and base \(a_0, a_1, \dots, a_{n-1}\), the top brick is</p>
\[\text{top} = \sum_{k=0}^{n-1} \binom{n-1}{k}\, a_k.\]
<p>With 3 rows, \(a + 2b + c\); with 4, \(a + 3b + 3c + d\); with 5, \(a + 4b + 6c + 4d + e\). The reason: the coefficient of \(a_k\) is the number of paths going up from that brick to the top, and at each row you can go up to the left or to the right. That's \(n-1\) choices, \(k\) of them to one side: \(\binom{n-1}{k}\) paths, as in Pascal's triangle.</p>
<h3>When you need an equation</h3>
<p>If at every moment there's a brick with both bricks below it known, or one below and the one above, adding or subtracting is enough. If not, no brick can be found directly: call one \(x\), all the others become \(p + q\,x\) and the extra piece of data gives a linear equation. For example, with base \(3, x, 5\) and top 20: \(3 + 2x + 5 = 20\), \(x = 6\).</p>
<h3>How much data you need</h3>
<p>A pyramid with \(n\) rows has \(\tfrac{n(n+1)}{2}\) bricks, but \(n\) of them decide it (the base, for example). With fewer than \(n\) pieces of data there are infinitely many solutions; with more, perhaps none. The pyramids on this page have exactly enough data, in positions that give a single solution.</p>
""",
    },
    "ecuaciones": {
        "es": r"""
<h3>Transformaciones que no cambian la solución</h3>
<p>Dos ecuaciones son equivalentes si tienen las mismas soluciones. Estas operaciones dan siempre una ecuación equivalente:</p>
<ul>
<li>Sumar o restar el mismo número, o la misma expresión, a los dos miembros: si \(A = B\), entonces \(A + c = B + c\).</li>
<li>Multiplicar o dividir los dos miembros por un mismo número distinto de cero: si \(A = B\) y \(c \neq 0\), entonces \(A/c = B/c\).</li>
</ul>
<p>En la balanza, la primera es quitar o poner lo mismo en los dos platos; la segunda, repartir cada plato en partes iguales. Lo que se llama «pasar restando» es un atajo de la primera: de \(3x + 2 = 11\) a \(3x = 11 - 2\).</p>
<h3>Por qué no se puede dividir entre cero</h3>
<p>Dividir los dos miembros por cero no está definido, y multiplicarlos por cero sí, pero da \(0 = 0\): se pierde la ecuación. Por eso, si al resolver una ecuación se divide por una expresión que puede valer cero, hay que revisar ese caso aparte.</p>
<h3>Dónde se acaba el modelo</h3>
<p>Las pesas y las cerillas solo representan cantidades positivas. Una ecuación como \(2x + 7 = x + 3\) tiene solución \(x = -4\), que no cabe en la balanza. Para seguir hace falta otra idea: una «pesa» que tira hacia arriba (un globo), o simplemente dejar el dibujo y trabajar con los símbolos. Es el paso del modelo concreto al álgebra.</p>
""",
        "ca": r"""
<h3>Transformacions que no canvien la solució</h3>
<p>Dues equacions són equivalents si tenen les mateixes solucions. Aquestes operacions donen sempre una equació equivalent:</p>
<ul>
<li>Sumar o restar el mateix nombre, o la mateixa expressió, als dos membres: si \(A = B\), aleshores \(A + c = B + c\).</li>
<li>Multiplicar o dividir els dos membres per un mateix nombre diferent de zero: si \(A = B\) i \(c \neq 0\), aleshores \(A/c = B/c\).</li>
</ul>
<p>A la balança, la primera és treure o posar el mateix als dos plats; la segona, repartir cada plat en parts iguals. El que se'n diu «passar restant» és una drecera de la primera: de \(3x + 2 = 11\) a \(3x = 11 - 2\).</p>
<h3>Per què no es pot dividir entre zero</h3>
<p>Dividir els dos membres per zero no està definit, i multiplicar-los per zero sí, però dona \(0 = 0\): es perd l'equació. Per això, si en resoldre una equació es divideix per una expressió que pot valer zero, cal revisar aquest cas a part.</p>
<h3>On s'acaba el model</h3>
<p>Les peses i els llumins només representen quantitats positives. Una equació com \(2x + 7 = x + 3\) té solució \(x = -4\), que no cap a la balança. Per continuar cal una altra idea: una «pesa» que estira cap amunt (un globus), o simplement deixar el dibuix i treballar amb els símbols. És el pas del model concret a l'àlgebra.</p>
""",
        "en": r"""
<h3>Transformations that don't change the solution</h3>
<p>Two equations are equivalent if they have the same solutions. These operations always give an equivalent equation:</p>
<ul>
<li>Adding or subtracting the same number, or the same expression, on both sides: if \(A = B\), then \(A + c = B + c\).</li>
<li>Multiplying or dividing both sides by the same non-zero number: if \(A = B\) and \(c \neq 0\), then \(A/c = B/c\).</li>
</ul>
<p>On the balance, the first is taking away or adding the same on both pans; the second, sharing each pan into equal parts. What we call «moving a term across» is a shortcut for the first: from \(3x + 2 = 11\) to \(3x = 11 - 2\).</p>
<h3>Why you can't divide by zero</h3>
<p>Dividing both sides by zero isn't defined, and multiplying them by zero is, but gives \(0 = 0\): the equation is lost. So if, while solving, you divide by an expression that might be zero, that case has to be checked separately.</p>
<h3>Where the model ends</h3>
<p>Weights and matches only stand for positive amounts. An equation like \(2x + 7 = x + 3\) has solution \(x = -4\), which doesn't fit on the balance. To go on you need another idea: a «weight» that pulls upwards (a balloon), or just leaving the picture behind and working with the symbols. That's the step from a concrete model to algebra.</p>
""",
    },
}

MES = {
    "cifras": [
        ("Cálculo mental (Wikipedia)", "https://es.wikipedia.org/wiki/C%C3%A1lculo_mental", "es"),
        ("El joc del 24: indicacions per al professorat (Estalmat Catalunya)", "https://www.cangur.org/estalmat/20192021/cloenda/joc24_profe_0.doc", "ca"),
        ("Mental calculation (Wikipedia)", "https://en.wikipedia.org/wiki/Mental_calculation", "en"),
    ],
    "haz-24": [
        ("Cálculo mental (Wikipedia)", "https://es.wikipedia.org/wiki/C%C3%A1lculo_mental", "es"),
        ("El joc del 24: indicacions per al professorat (Estalmat Catalunya)", "https://www.cangur.org/estalmat/20192021/cloenda/joc24_profe_0.doc", "ca"),
        ("24 (puzzle) (Wikipedia)", "https://en.wikipedia.org/wiki/24_(puzzle)", "en"),
        ("24: rules and variants (Pagat)", "https://www.pagat.com/adders/24.html", "en"),
    ],
    "contrarreloj": [
        ("Cálculo mental (Wikipedia)", "https://es.wikipedia.org/wiki/C%C3%A1lculo_mental", "es"),
        ("Estratègies de càlcul mental (treball de grau, Universitat de Vic)", "https://agora.xtec.cat/iebarnola/wp-content/uploads/usu1586/2024/10/Estrategies-de-calcul-mental.pdf", "ca"),
        ("Mental calculation (Wikipedia)", "https://en.wikipedia.org/wiki/Mental_calculation", "en"),
    ],
    "cadena": [
        ("Composición de funciones (Wikipedia)", "https://es.wikipedia.org/wiki/Composici%C3%B3n_de_funciones", "es"),
        ("Composició de funcions (Viquipèdia)", "https://ca.wikipedia.org/wiki/Composici%C3%B3_de_funcions", "ca"),
        ("Function composition (Wikipedia)", "https://en.wikipedia.org/wiki/Function_composition", "en"),
    ],
    "estimacion": [
        ("Problema de Fermi (Wikipedia)", "https://es.wikipedia.org/wiki/Problema_de_Fermi", "es"),
        ("Problemes d'estimació de grans quantitats (Albarracín i Gorgorió, UAB)", "https://core.ac.uk/download/78518427.pdf", "ca"),
        ("Fermi problem (Wikipedia)", "https://en.wikipedia.org/wiki/Fermi_problem", "en"),
    ],
    "piramide": [
        ("Triángulo de Pascal (Wikipedia)", "https://es.wikipedia.org/wiki/Tri%C3%A1ngulo_de_Pascal", "es"),
        ("El triangle de Pascal (Josep M. Brunat, FME-UPC)", "https://fme.upc.edu/ca/activitats-secundaria/treballs_de_recerca/tartaglia.pdf", "ca"),
        ("Pascal's triangle (Wikipedia)", "https://en.wikipedia.org/wiki/Pascal%27s_triangle", "en"),
    ],
    "ecuaciones": [
        ("Explorador de igualdades: lo básico (PhET)", "https://phet.colorado.edu/es/simulations/equality-explorer-basics", "es"),
        ("Explorador d'igualtat: fonaments (PhET)", "https://phet.colorado.edu/ca/simulations/equality-explorer-basics", "ca"),
        ("Equality Explorer: Basics (PhET)", "https://phet.colorado.edu/en/simulations/equality-explorer-basics", "en"),
    ],
}

CLASSE = {}
