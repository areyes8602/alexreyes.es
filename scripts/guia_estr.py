"""Guia comuna (jocs_guia.py) de la secció «Estratègia»: el codi secret, el Nim, els
quatre colors, el dilema del presoner, les tres portes, els daus d'Efron i la secretària."""

GUIA = {
    "codigo-secreto": {
        "es": {
            "que": "El ordenador piensa un código de cifras del 1 al 6 y tú lo vas adivinando. Después de cada intento te dice cuántas cifras están en su sitio y cuántas están en el código pero en otro sitio.",
            "descobriras": "Que cada pista divide los códigos posibles en grupos, y que un buen intento no es el que puede acertar, sino el que más información da en el peor caso.",
            "mates": "Combinatoria (6⁴ = 1296), razonamiento por casos, la idea de información, estrategia minimax.",
            "nivell": "3 cifras para todos; la estrategia, desde 3.º de ESO · 10 minutos",
            "reptes": [
                ("Juega con 3 cifras y activa «Ver cuántos códigos quedan». ¿Cuántos quedan después del primer intento?",
                 "Al principio hay 6³ = 216. Depende de la respuesta, pero casi siempre quedan unas decenas: un solo intento ya descarta la mayor parte. Mirar el número después de cada pista enseña qué intentos han servido más."),
                ("Con 4 cifras, compara empezar por 1234 y por 1122. ¿Cuál deja menos códigos en el peor caso?",
                 "1122. En el peor caso deja 256 códigos posibles; 1234 puede dejar 312. Repetir cifras parece desperdiciar el intento, pero reparte mejor las posibilidades. Es lo que descubrió Donald Knuth en 1977."),
                ("Pulsa «Que lo resuelva el ordenador» varias veces. ¿Cuántos intentos necesita como máximo?",
                 "Nunca más de 5. En cada intento elige el código que deja el grupo más pequeño en el peor caso (minimax). De media le bastan unos 4,5."),
            ],
            "vida": ["Así trabaja quien busca una avería: cada prueba tiene que descartar el máximo de causas posibles, pase lo que pase. Y así se diseñan los juegos de preguntas de sí o no.",
                     "La teoría de la información, la que mide cuánto dice una respuesta, está detrás de la compresión de archivos y de las comunicaciones móviles."],
        },
        "ca": {
            "que": "L'ordinador pensa un codi de xifres de l'1 al 6 i tu el vas endevinant. Després de cada intent et diu quantes xifres són al seu lloc i quantes són al codi però en un altre lloc.",
            "descobriras": "Que cada pista divideix els codis possibles en grups, i que un bon intent no és el que pot encertar, sinó el que dona més informació en el pitjor cas.",
            "mates": "Combinatòria (6⁴ = 1296), raonament per casos, la idea d'informació, estratègia minimax.",
            "nivell": "3 xifres per a tothom; l'estratègia, des de 3r d'ESO · 10 minuts",
            "reptes": [
                ("Juga amb 3 xifres i activa «Veure quants codis queden». Quants en queden després del primer intent?",
                 "Al principi n'hi ha 6³ = 216. Depèn de la resposta, però gairebé sempre en queden unes desenes: un sol intent ja en descarta la major part. Mirar el nombre després de cada pista ensenya quins intents han servit més."),
                ("Amb 4 xifres, compara començar per 1234 i per 1122. Quin deixa menys codis en el pitjor cas?",
                 "1122. En el pitjor cas deixa 256 codis possibles; 1234 en pot deixar 312. Repetir xifres sembla malbaratar l'intent, però reparteix millor les possibilitats. És el que va descobrir Donald Knuth el 1977."),
                ("Prem «Que el resolgui l'ordinador» diverses vegades. Quants intents necessita com a màxim?",
                 "Mai més de 5. A cada intent tria el codi que deixa el grup més petit en el pitjor cas (minimax). De mitjana n'hi ha prou amb uns 4,5."),
            ],
            "vida": ["Així treballa qui busca una avaria: cada prova ha de descartar el màxim de causes possibles, passi el que passi. I així es dissenyen els jocs de preguntes de sí o no.",
                     "La teoria de la informació, la que mesura quant diu una resposta, és darrere de la compressió d'arxius i de les comunicacions mòbils."],
        },
        "en": {
            "que": "The computer thinks of a code made of digits from 1 to 6 and you try to guess it. After each guess it tells you how many digits are in the right place and how many are in the code but in another place.",
            "descobriras": "That each clue splits the possible codes into groups, and that a good guess isn't the one that might be right, but the one that gives the most information in the worst case.",
            "mates": "Combinatorics (6⁴ = 1296), reasoning by cases, the idea of information, minimax strategy.",
            "nivell": "3 digits for everyone; the strategy, from 3rd ESO · 10 minutes",
            "reptes": [
                ("Play with 3 digits and turn on «Show how many codes are left». How many are left after the first guess?",
                 "At the start there are 6³ = 216. It depends on the answer, but usually a few dozen remain: a single guess already rules out most of them. Watching the number after each clue shows which guesses helped most."),
                ("With 4 digits, compare starting with 1234 and with 1122. Which leaves fewer codes in the worst case?",
                 "1122. In the worst case it leaves 256 possible codes; 1234 can leave 312. Repeating digits seems to waste a guess, but it splits the possibilities better. That's what Donald Knuth found in 1977."),
                ("Press «Let the computer solve it» several times. What's the most guesses it needs?",
                 "Never more than 5. At each step it picks the code that leaves the smallest group in the worst case (minimax). On average about 4.5 are enough."),
            ],
            "vida": ["That's how a good fault-finder works: each test should rule out as many causes as possible, whatever the outcome. It's also how yes-or-no guessing games are designed.",
                     "Information theory, which measures how much an answer tells you, is behind file compression and mobile communications."],
        },
    },
    "nim": {
        "es": {
            "que": "Varios montones de fichas. Por turnos, cada jugador quita tantas como quiera de un solo montón. Quien se lleva la última, gana. Puedes jugar contra el ordenador o contra otra persona.",
            "descobriras": "Que hay una estrategia ganadora perfecta y que se calcula escribiendo los montones en binario.",
            "mates": "Sistema binario, la suma nim (XOR), posiciones ganadoras y perdedoras, razonar hacia atrás.",
            "nivell": "Desde 1.º de ESO; el binario, desde 2.º · 10 minutos",
            "reptes": [
                ("Juega con dos montones iguales, por ejemplo 4 y 4, y empieza el otro. ¿Cómo ganas siempre?",
                 "Imitando: quita del otro montón lo mismo que haya quitado tu rival. Los montones vuelven a quedar iguales y tú te llevas la última ficha. Con dos montones, la suma nim es 0 exactamente cuando son iguales."),
                ("Con los montones 3, 4, 5, ¿cuál es la única jugada ganadora para quien empieza?",
                 "En binario, 011, 100 y 101: la suma nim es 010 = 2. Hay que dejarla en 0, y solo se puede quitando 2 del montón de 3 (queda 1, 4, 5: 001 ⊕ 100 ⊕ 101 = 000). Compruébalo con «Ver la suma nim»."),
                ("Con 1, 3, 5, 7 contra el ordenador experto, empieza tú y después empieza él. ¿Qué pasa?",
                 "Si empiezas tú, pierdes siempre: la suma nim es 0 y cualquier jugada tuya la estropea. Si empieza él, la posición es mala para él y, si no te equivocas, ganas."),
            ],
            "vida": ["Muchos juegos de dos jugadores sin azar (las tres en raya, las damas, el ajedrez) tienen, en teoría, una estrategia perfecta como la del Nim. La diferencia es que en el Nim se puede calcular en un segundo.",
                     "El XOR que usa la suma nim es una operación básica de los ordenadores: sirve para cifrar, para detectar errores y para hacer copias de seguridad en discos (RAID)."],
        },
        "ca": {
            "que": "Diverses piles de fitxes. Per torns, cada jugador en treu tantes com vulgui d'una sola pila. Qui s'emporta l'última, guanya. Pots jugar contra l'ordinador o contra una altra persona.",
            "descobriras": "Que hi ha una estratègia guanyadora perfecta i que es calcula escrivint les piles en binari.",
            "mates": "Sistema binari, la suma nim (XOR), posicions guanyadores i perdedores, raonar cap enrere.",
            "nivell": "Des de 1r d'ESO; el binari, des de 2n · 10 minuts",
            "reptes": [
                ("Juga amb dues piles iguals, per exemple 4 i 4, i que comenci l'altre. Com guanyes sempre?",
                 "Imitant: treu de l'altra pila el mateix que hagi tret el teu rival. Les piles tornen a quedar iguals i tu t'emportes l'última fitxa. Amb dues piles, la suma nim és 0 exactament quan són iguals."),
                ("Amb les piles 3, 4, 5, quina és l'única jugada guanyadora per a qui comença?",
                 "En binari, 011, 100 i 101: la suma nim és 010 = 2. Cal deixar-la en 0, i només es pot traient-ne 2 de la pila de 3 (queda 1, 4, 5: 001 ⊕ 100 ⊕ 101 = 000). Comprova-ho amb «Veure la suma nim»."),
                ("Amb 1, 3, 5, 7 contra l'ordinador expert, comença tu i després que comenci ell. Què passa?",
                 "Si comences tu, perds sempre: la suma nim és 0 i qualsevol jugada teva l'espatlla. Si comença ell, la posició és dolenta per a ell i, si no t'equivoques, guanyes."),
            ],
            "vida": ["Molts jocs de dos jugadors sense atzar (el tres en ratlla, les dames, els escacs) tenen, en teoria, una estratègia perfecta com la del Nim. La diferència és que al Nim es pot calcular en un segon.",
                     "L'XOR que fa servir la suma nim és una operació bàsica dels ordinadors: serveix per xifrar, per detectar errors i per fer còpies de seguretat en discos (RAID)."],
        },
        "en": {
            "que": "Several piles of counters. Taking turns, each player removes as many as they like from a single pile. Whoever takes the last one wins. You can play against the computer or another person.",
            "descobriras": "That there's a perfect winning strategy and that it's worked out by writing the piles in binary.",
            "mates": "Binary, the nim-sum (XOR), winning and losing positions, reasoning backwards.",
            "nivell": "From 1st ESO; binary, from 2nd ESO · 10 minutes",
            "reptes": [
                ("Play with two equal piles, for example 4 and 4, and let the other player start. How do you always win?",
                 "By copying: take from the other pile whatever your opponent took. The piles are equal again and you take the last counter. With two piles, the nim-sum is 0 exactly when they're equal."),
                ("With piles 3, 4, 5, what's the only winning move for the first player?",
                 "In binary, 011, 100 and 101: the nim-sum is 010 = 2. You have to make it 0, and the only way is to take 2 from the pile of 3 (leaving 1, 4, 5: 001 ⊕ 100 ⊕ 101 = 000). Check it with «Show the nim-sum»."),
                ("With 1, 3, 5, 7 against the expert computer, start first and then let it start. What happens?",
                 "If you start, you always lose: the nim-sum is 0 and any move you make spoils it. If it starts, the position is bad for it and, if you don't slip up, you win."),
            ],
            "vida": ["Many two-player games without chance (noughts and crosses, draughts, chess) have, in theory, a perfect strategy like Nim's. The difference is that in Nim you can work it out in a second.",
                     "The XOR used in the nim-sum is a basic computer operation: it's used for encryption, error detection and disk backups (RAID)."],
        },
    },
    "cuatro-colores": {
        "es": {
            "que": "Mapas de regiones que hay que pintar de manera que dos vecinas nunca tengan el mismo color. ¿Cuántos colores hacen falta? La página prueba con tres y con cuatro, y tiene mapas al azar de distintos tamaños.",
            "descobriras": "Que cuatro colores bastan siempre, que tres a veces no, y por qué la demostración costó más de un siglo.",
            "mates": "Grafos planos, coloración, la fórmula de Euler, demostraciones asistidas por ordenador.",
            "nivell": "Desde 1.º de ESO; las demostraciones, desde BTL · 10 minutos",
            "reptes": [
                ("Abre «La rueda» e intenta pintarla con tres colores. ¿Por qué no se puede?",
                 "El anillo tiene cinco regiones, un número impar: al alternar colores alrededor, la quinta toca a la primera, y el anillo solo ya necesita tres. La región del centro toca a las cinco, así que necesita un cuarto color."),
                ("En un mapa de 8 regiones, prueba «¿Basta con 3?» varias veces. ¿Es fácil encontrar uno que necesite 4?",
                 "Con pocos colores y mapas pequeños, casi siempre bastan tres. Hace falta una configuración como la rueda (una región rodeada por un número impar de vecinas que se tocan en cadena) para obligar a usar cuatro."),
                ("¿Por qué dos regiones que solo se tocan en un punto no cuentan como vecinas?",
                 "Si contaran, una pizza cortada en 8 porciones necesitaría 8 colores, porque todas se tocan en el centro. No habría ningún número que bastara para todos los mapas."),
            ],
            "vida": ["Colorear un grafo es repartir recursos sin conflictos: frecuencias de radio para antenas cercanas, horarios de exámenes para alumnos que comparten asignaturas o registros de un procesador.",
                     "Fue la primera gran demostración hecha con ordenador, y abrió el debate de qué cuenta como demostración. Hoy se ha comprobado entera con un programa que verifica cada paso lógico."],
        },
        "ca": {
            "que": "Mapes de regions que cal pintar de manera que dues veïnes no tinguin mai el mateix color. Quants colors calen? La pàgina prova amb tres i amb quatre, i té mapes a l'atzar de mides diferents.",
            "descobriras": "Que quatre colors n'hi ha prou sempre, que tres de vegades no, i per què la demostració va costar més d'un segle.",
            "mates": "Grafs plans, coloració, la fórmula d'Euler, demostracions assistides per ordinador.",
            "nivell": "Des de 1r d'ESO; les demostracions, des de BTL · 10 minuts",
            "reptes": [
                ("Obre «La roda» i intenta pintar-la amb tres colors. Per què no es pot?",
                 "L'anell té cinc regions, un nombre senar: en alternar colors al voltant, la cinquena toca la primera, i l'anell sol ja en necessita tres. La regió del centre toca les cinc, així que necessita un quart color."),
                ("En un mapa de 8 regions, prova «N'hi ha prou amb 3?» diverses vegades. És fàcil trobar-ne un que en necessiti 4?",
                 "Amb mapes petits, gairebé sempre n'hi ha prou amb tres. Cal una configuració com la roda (una regió envoltada per un nombre senar de veïnes que es toquen en cadena) per obligar a fer-ne servir quatre."),
                ("Per què dues regions que només es toquen en un punt no compten com a veïnes?",
                 "Si comptessin, una pizza tallada en 8 porcions necessitaria 8 colors, perquè totes es toquen al centre. No hi hauria cap nombre que bastés per a tots els mapes."),
            ],
            "vida": ["Pintar un graf és repartir recursos sense conflictes: freqüències de ràdio per a antenes properes, horaris d'exàmens per a alumnes que comparteixen assignatures o registres d'un processador.",
                     "Va ser la primera gran demostració feta amb ordinador, i va obrir el debat de què compta com a demostració. Avui s'ha comprovat sencera amb un programa que verifica cada pas lògic."],
        },
        "en": {
            "que": "Maps of regions to be coloured so that two neighbours never share a colour. How many colours are needed? The page tries three and four, and has random maps of different sizes.",
            "descobriras": "That four colours are always enough, that three sometimes aren't, and why the proof took more than a century.",
            "mates": "Planar graphs, colouring, Euler's formula, computer-assisted proofs.",
            "nivell": "From 1st ESO; the proofs, from BTL · 10 minutes",
            "reptes": [
                ("Open «The wheel» and try to colour it with three colours. Why can't you?",
                 "The ring has five regions, an odd number: alternating colours round it, the fifth touches the first, so the ring alone already needs three. The centre region touches all five, so it needs a fourth colour."),
                ("On an 8-region map, try «Are 3 enough?» several times. Is it easy to find one that needs 4?",
                 "On small maps, three are almost always enough. You need a configuration like the wheel (a region surrounded by an odd number of neighbours touching in a chain) to force a fourth."),
                ("Why don't two regions that only meet at a point count as neighbours?",
                 "If they did, a pizza cut into 8 slices would need 8 colours, because they all meet in the middle. No number would be enough for every map."),
            ],
            "vida": ["Colouring a graph means sharing out resources without conflicts: radio frequencies for nearby masts, exam slots for students who share subjects, or registers in a processor.",
                     "It was the first major proof done by computer, and it started a debate about what counts as a proof. Today it has been checked completely by a program that verifies every logical step."],
        },
    },
    "dilema-prisionero": {
        "es": {
            "que": "Dos jugadores eligen a la vez cooperar o traicionar. Si los dos cooperan ganan bastante, si los dos traicionan ganan poco, y si uno traiciona al otro, el traidor gana mucho. Juegas tú contra una estrategia secreta y después haces un torneo entre estrategias.",
            "descobriras": "Por qué lo mejor para cada uno puede ser lo peor para los dos, y qué estrategias funcionan cuando el juego se repite.",
            "mates": "Teoría de juegos, tablas de pagos, medias, simulación, evolución de poblaciones.",
            "nivell": "Desde 3.º de ESO; también para Filosofía y Economía · 15 minutos",
            "reptes": [
                ("Imagina que juegas 10 rondas contra «Toma y daca». ¿Cuántos puntos sacas si traicionas siempre? ¿Y si cooperas siempre?",
                 "Traicionando: 5 en la primera ronda y después 1 en cada una, porque te copia: 5 + 9 = 14. Cooperando: 3 en cada ronda, 30. Traicionar gana la primera ronda y pierde la partida."),
                ("Haz el torneo sin errores. ¿Qué estrategias quedan arriba? ¿Gana «Toma y daca» alguno de sus enfrentamientos?",
                 "Arriba suelen quedar «Toma y daca» y «Toma y daca generoso», y abajo las que traicionan. Lo curioso es que «Toma y daca» no gana ningún enfrentamiento: como mucho empata o pierde por poco. Gana el torneo porque saca mucho con las amables y no se deja explotar."),
                ("Activa «Con un 5 % de errores» y repite. ¿Qué le pasa a «Toma y daca»?",
                 "Baja: un error suyo o del rival provoca una cadena de venganzas en la que los dos se van traicionando por turnos. Suben las estrategias que perdonan de vez en cuando, como la generosa o «Pavlov», y la ventaja de las amables se reduce mucho."),
            ],
            "vida": ["El cambio climático, la pesca en un mar común o una carrera de precios entre dos tiendas son dilemas del prisionero: a cada uno le conviene «traicionar», pero si todos lo hacen, salen perdiendo todos.",
                     "Los torneos de Axelrod explican por qué la cooperación puede surgir sin un árbitro: si nos volveremos a encontrar, devolver el favor (y el castigo) sale a cuenta."],
        },
        "ca": {
            "que": "Dos jugadors trien alhora cooperar o trair. Si tots dos cooperen guanyen força, si tots dos traeixen guanyen poc, i si un traeix l'altre, el traïdor guanya molt. Jugues tu contra una estratègia secreta i després fas un torneig entre estratègies.",
            "descobriras": "Per què el millor per a cadascú pot ser el pitjor per a tots dos, i quines estratègies funcionen quan el joc es repeteix.",
            "mates": "Teoria de jocs, taules de pagaments, mitjanes, simulació, evolució de poblacions.",
            "nivell": "Des de 3r d'ESO; també per a Filosofia i Economia · 15 minuts",
            "reptes": [
                ("Imagina que jugues 10 rondes contra «Tal faràs, tal trobaràs». Quants punts treus si traeixes sempre? I si cooperes sempre?",
                 "Traint: 5 a la primera ronda i després 1 a cadascuna, perquè et copia: 5 + 9 = 14. Cooperant: 3 a cada ronda, 30. Trair guanya la primera ronda i perd la partida."),
                ("Fes el torneig sense errors. Quines estratègies queden a dalt? Guanya «Tal faràs, tal trobaràs» algun dels seus enfrontaments?",
                 "A dalt solen quedar «Tal faràs, tal trobaràs» i «Tal faràs generós», i a baix les que traeixen. El curiós és que «Tal faràs» no guanya cap enfrontament: com a molt empata o perd per poc. Guanya el torneig perquè treu molt amb les amables i no es deixa explotar."),
                ("Activa «Amb un 5 % d'errors» i repeteix. Què li passa a «Tal faràs, tal trobaràs»?",
                 "Baixa: un error seu o del rival provoca una cadena de venjances en què tots dos es van traint per torns. Pugen les estratègies que perdonen de tant en tant, com la generosa o «Pàvlov», i l'avantatge de les amables es redueix molt."),
            ],
            "vida": ["El canvi climàtic, la pesca en un mar comú o una guerra de preus entre dues botigues són dilemes del presoner: a cadascú li convé «trair», però si tothom ho fa, tothom hi perd.",
                     "Els tornejos d'Axelrod expliquen per què la cooperació pot sorgir sense un àrbitre: si ens tornarem a trobar, tornar el favor (i el càstig) surt a compte."],
        },
        "en": {
            "que": "Two players choose at the same time to cooperate or defect. If both cooperate they score well, if both defect they score little, and if one defects on the other, the defector scores a lot. You play against a secret strategy and then run a tournament between strategies.",
            "descobriras": "Why what's best for each player can be worst for both, and which strategies work when the game is repeated.",
            "mates": "Game theory, payoff tables, means, simulation, population dynamics.",
            "nivell": "From 3rd ESO; also for Philosophy and Economics · 15 minutes",
            "reptes": [
                ("Imagine playing 10 rounds against «Tit for tat». How many points do you get if you always defect? And if you always cooperate?",
                 "Defecting: 5 in the first round and then 1 in each, because it copies you: 5 + 9 = 14. Cooperating: 3 every round, 30. Defecting wins the first round and loses the game."),
                ("Run the tournament without errors. Which strategies come out on top? Does «Tit for tat» win any of its matches?",
                 "«Tit for tat» and «Generous tit for tat» usually come out on top, with the defectors at the bottom. The odd thing is that «Tit for tat» never wins a match: at best it draws or loses narrowly. It wins the tournament because it scores well with the nice strategies and can't be exploited."),
                ("Turn on «With 5 % errors» and repeat. What happens to «Tit for tat»?",
                 "It drops: one mistake, its own or the opponent's, sets off a chain of revenge in which both defect in turn. Strategies that sometimes forgive, like the generous one or «Pavlov», move up, and the nice strategies' advantage shrinks a lot."),
            ],
            "vida": ["Climate change, fishing in a shared sea or a price war between two shops are prisoner's dilemmas: each side is better off «defecting», but if everyone does, everyone loses.",
                     "Axelrod's tournaments explain how cooperation can arise without a referee: if we'll meet again, returning favours (and punishments) pays off."],
        },
    },
    "monty-hall": {
        "es": {
            "que": "Tres puertas: detrás de una hay un coche y detrás de las otras, cabras. Eliges una, el presentador (que sabe dónde está el coche) abre otra con una cabra y te pregunta si quieres cambiar. ¿Qué conviene?",
            "descobriras": "Que cambiar gana 2 de cada 3 veces, por qué la intuición del 50 % falla y cómo una simulación ayuda a convencerse.",
            "mates": "Probabilidad, frecuencia relativa y ley de los grandes números, probabilidad condicionada.",
            "nivell": "Desde 2.º de ESO; la probabilidad condicionada, desde 4.º · 10 minutos",
            "reptes": [
                ("Juega 10 partidas quedándote siempre y 10 cambiando siempre. ¿Cuántas ganas de cada manera? ¿Te convence?",
                 "Con solo 10 partidas el azar pesa mucho: puedes sacar 4 y 6, o incluso al revés. Por eso conviene juntar los resultados de toda la clase o usar la simulación de 1000: ahí cambiar se pega a 2/3 y quedarse a 1/3."),
                ("Pon 10 puertas. El presentador abre 8 con cabra. ¿Qué probabilidad tienes de ganar si cambias?",
                 "9/10. Solo pierdes si habías acertado a la primera, que pasa 1 de cada 10 veces. Con muchas puertas se ve claro que el presentador te está señalando la buena."),
                ("¿Y si el presentador no supiera dónde está el coche y, por casualidad, abriera una puerta con cabra?",
                 "Entonces sí sería 1/2 y 1/2. Lo que cambia las probabilidades es que él sabe y está obligado a abrir una cabra: su elección da información. Si abre al azar, una cabra no dice nada a favor de ninguna puerta."),
            ],
            "vida": ["En 1990 Marilyn vos Savant explicó en una revista que había que cambiar y recibió miles de cartas, muchas de matemáticos, diciéndole que se equivocaba. Tenía razón.",
                     "La misma trampa de intuición aparece al leer una prueba médica, en un juicio o al valorar una noticia: lo que importa es cómo se ha obtenido la información, no solo qué dice."],
        },
        "ca": {
            "que": "Tres portes: darrere d'una hi ha un cotxe i darrere de les altres, cabres. En tries una, el presentador (que sap on és el cotxe) n'obre una altra amb una cabra i et pregunta si vols canviar. Què et convé?",
            "descobriras": "Que canviar guanya 2 de cada 3 vegades, per què la intuïció del 50 % falla i com una simulació ajuda a convèncer-se'n.",
            "mates": "Probabilitat, freqüència relativa i llei dels grans nombres, probabilitat condicionada.",
            "nivell": "Des de 2n d'ESO; la probabilitat condicionada, des de 4t · 10 minuts",
            "reptes": [
                ("Juga 10 partides quedant-te sempre i 10 canviant sempre. Quantes en guanyes de cada manera? T'acaba de convèncer?",
                 "Amb només 10 partides l'atzar pesa molt: pots treure 4 i 6, o fins i tot al revés. Per això convé ajuntar els resultats de tota la classe o fer servir la simulació de 1000: allà canviar s'enganxa a 2/3 i quedar-se a 1/3."),
                ("Posa 10 portes. El presentador n'obre 8 amb cabra. Quina probabilitat tens de guanyar si canvies?",
                 "9/10. Només perds si havies encertat a la primera, cosa que passa 1 de cada 10 vegades. Amb moltes portes es veu clar que el presentador t'està assenyalant la bona."),
                ("I si el presentador no sabés on és el cotxe i, per casualitat, obrís una porta amb cabra?",
                 "Aleshores sí que seria 1/2 i 1/2. El que canvia les probabilitats és que ell sap i està obligat a obrir una cabra: la seva elecció dona informació. Si obre a l'atzar, una cabra no diu res a favor de cap porta."),
            ],
            "vida": ["El 1990 Marilyn vos Savant va explicar en una revista que calia canviar i va rebre milers de cartes, moltes de matemàtics, dient-li que s'equivocava. Tenia raó.",
                     "El mateix parany d'intuïció apareix en llegir una prova mèdica, en un judici o en valorar una notícia: el que importa és com s'ha obtingut la informació, no només què diu."],
        },
        "en": {
            "que": "Three doors: behind one there's a car and behind the others, goats. You pick one, the host (who knows where the car is) opens another with a goat and asks if you want to switch. What should you do?",
            "descobriras": "That switching wins 2 times in 3, why the 50 % intuition fails and how a simulation helps convince you.",
            "mates": "Probability, relative frequency and the law of large numbers, conditional probability.",
            "nivell": "From 2nd ESO; conditional probability, from 4th ESO · 10 minutes",
            "reptes": [
                ("Play 10 games always staying and 10 always switching. How many do you win each way? Are you convinced?",
                 "With only 10 games chance matters a lot: you might get 4 and 6, or even the other way round. That's why it helps to pool the whole class's results or use the 1000-game simulation: there switching settles at 2/3 and staying at 1/3."),
                ("Set 10 doors. The host opens 8 with goats. What's your probability of winning if you switch?",
                 "9/10. You only lose if you were right first time, which happens 1 time in 10. With many doors it's clear the host is pointing you to the right one."),
                ("What if the host didn't know where the car was and happened to open a door with a goat?",
                 "Then it really would be 1/2 and 1/2. What changes the odds is that the host knows and must open a goat: the choice carries information. If the host opens at random, a goat says nothing in favour of either door."),
            ],
            "vida": ["In 1990 Marilyn vos Savant explained in a magazine that you should switch and received thousands of letters, many from mathematicians, telling her she was wrong. She was right.",
                     "The same intuition trap appears when reading a medical test, in court or when judging a news story: what matters is how the information was obtained, not just what it says."],
        },
    },
    "dados-efron": {
        "es": {
            "que": "Cuatro dados con números raros. Tú eliges uno, el ordenador elige el suyo sabiendo el tuyo, y gana quien saca más. Por mucho que pienses, a la larga siempre gana él.",
            "descobriras": "Que «ser mejor que» no tiene por qué ser transitivo cuando hay azar: A gana a B, B a C, C a D… y D gana a A.",
            "mates": "Probabilidad con tablas de doble entrada (36 casos), relaciones transitivas, esperanza.",
            "nivell": "Desde 2.º de ESO · 10 minutos",
            "reptes": [
                ("Elige el dado A y tira 1000 veces. ¿Qué dado elige el ordenador y con qué frecuencia gana?",
                 "Elige D (5, 5, 5, 1, 1, 1), que gana a A cerca de 2/3 de las veces. Para cada dado hay otro que le gana 2 de cada 3: elegir segundo es la ventaja."),
                ("Calcula a mano la probabilidad de que A (4, 4, 4, 4, 0, 0) gane a B (3, 3, 3, 3, 3, 3).",
                 "B saca siempre 3, así que A gana justo cuando saca 4: 4 caras de 6, 2/3. No hace falta la tabla."),
                ("Calcula la probabilidad de que C (6, 6, 2, 2, 2, 2) gane a D (5, 5, 5, 1, 1, 1).",
                 "Si C saca 6 (probabilidad 1/3) gana siempre. Si saca 2 (2/3), gana cuando D saca 1 (1/2). En total 1/3 + 2/3 · 1/2 = 2/3. En la tabla: 24 de las 36 combinaciones."),
            ],
            "vida": ["Pasa lo mismo con piedra, papel o tijera, en algunos deportes (un equipo gana a otro que gana a un tercero que gana al primero) y en las votaciones con tres opciones (la paradoja de Condorcet).",
                     "Warren Buffett, según una anécdota conocida, retó a Bill Gates con dados así; Gates sospechó y le pidió que eligiera primero."],
        },
        "ca": {
            "que": "Quatre daus amb nombres estranys. Tu en tries un, l'ordinador tria el seu sabent el teu, i guanya qui treu més. Per molt que pensis, a la llarga sempre guanya ell.",
            "descobriras": "Que «ser millor que» no ha de ser transitiu quan hi ha atzar: A guanya B, B guanya C, C guanya D… i D guanya A.",
            "mates": "Probabilitat amb taules de doble entrada (36 casos), relacions transitives, esperança.",
            "nivell": "Des de 2n d'ESO · 10 minuts",
            "reptes": [
                ("Tria el dau A i tira 1000 vegades. Quin dau tria l'ordinador i amb quina freqüència guanya?",
                 "Tria D (5, 5, 5, 1, 1, 1), que guanya A prop de 2/3 de les vegades. Per a cada dau n'hi ha un altre que el guanya 2 de cada 3: triar segon és l'avantatge."),
                ("Calcula a mà la probabilitat que A (4, 4, 4, 4, 0, 0) guanyi B (3, 3, 3, 3, 3, 3).",
                 "B treu sempre 3, així que A guanya just quan treu 4: 4 cares de 6, 2/3. No cal la taula."),
                ("Calcula la probabilitat que C (6, 6, 2, 2, 2, 2) guanyi D (5, 5, 5, 1, 1, 1).",
                 "Si C treu 6 (probabilitat 1/3) guanya sempre. Si treu 2 (2/3), guanya quan D treu 1 (1/2). En total 1/3 + 2/3 · 1/2 = 2/3. A la taula: 24 de les 36 combinacions."),
            ],
            "vida": ["Passa el mateix amb pedra, paper, tisores, en alguns esports (un equip en guanya un altre que en guanya un tercer que guanya el primer) i en les votacions amb tres opcions (la paradoxa de Condorcet).",
                     "Warren Buffett, segons una anècdota coneguda, va desafiar Bill Gates amb daus així; Gates en va sospitar i li va demanar que triés primer."],
        },
        "en": {
            "que": "Four dice with odd numbers on them. You choose one, the computer chooses its own knowing yours, and the higher roll wins. However much you think, in the long run it always wins.",
            "descobriras": "That «being better than» needn't be transitive when chance is involved: A beats B, B beats C, C beats D… and D beats A.",
            "mates": "Probability with two-way tables (36 cases), transitive relations, expected value.",
            "nivell": "From 2nd ESO · 10 minutes",
            "reptes": [
                ("Choose die A and roll 1000 times. Which die does the computer choose and how often does it win?",
                 "It chooses D (5, 5, 5, 1, 1, 1), which beats A about 2/3 of the time. For every die there's another that beats it 2 times in 3: choosing second is the advantage."),
                ("Work out by hand the probability that A (4, 4, 4, 4, 0, 0) beats B (3, 3, 3, 3, 3, 3).",
                 "B always rolls 3, so A wins exactly when it rolls 4: 4 faces out of 6, 2/3. You don't need the table."),
                ("Work out the probability that C (6, 6, 2, 2, 2, 2) beats D (5, 5, 5, 1, 1, 1).",
                 "If C rolls 6 (probability 1/3) it always wins. If it rolls 2 (2/3), it wins when D rolls 1 (1/2). Altogether 1/3 + 2/3 · 1/2 = 2/3. In the table: 24 of the 36 combinations."),
            ],
            "vida": ["The same happens with rock, paper, scissors, in some sports (one team beats another that beats a third that beats the first) and in three-way votes (Condorcet's paradox).",
                     "According to a well-known story, Warren Buffett challenged Bill Gates with dice like these; Gates got suspicious and asked him to choose first."],
        },
    },
    "secretaria": {
        "es": {
            "que": "Llegan candidatos uno a uno en orden al azar. De cada uno solo sabes si es mejor o peor que los que ya has visto, y tienes que contratarlo o descartarlo en el momento, sin vuelta atrás. ¿Cómo maximizas la probabilidad de quedarte con el mejor?",
            "descobriras": "La regla del 37 %: mirar sin elegir a una parte de los candidatos y después quedarse con el primero que supere a todos.",
            "mates": "Probabilidad, simulación, optimización, el número e.",
            "nivell": "Desde 4.º de ESO; la fórmula, desde BTL · 15 minutos",
            "reptes": [
                ("Juega varias partidas con 10 candidatos. ¿Cuántos dejas pasar antes de decidir? ¿Con qué frecuencia te quedas con el mejor?",
                 "Si te lanzas pronto, casi nunca aciertas; si esperas demasiado, el mejor ya se ha ido. Dejando pasar 3 o 4 aciertas alrededor de un 40 % de las veces con 10 candidatos."),
                ("En «Estrategia», con 20 candidatos, simula 5000 veces dejando pasar 2, 7 y 15. ¿Cuál funciona mejor?",
                 "Dejar pasar 7 (más o menos 20/e ≈ 7,4) da cerca de un 38 % de aciertos. Con 2 baja a un 26 % y con 15, a un 22 %."),
                ("Con 40 candidatos, ¿la probabilidad de acertar baja mucho respecto a 10?",
                 "Casi nada: tiende a 1/e ≈ 0,368 por muchos candidatos que haya. Es lo sorprendente: elegir al mejor entre un millón con esta regla sale bien más de una vez de cada tres."),
            ],
            "vida": ["La misma regla sirve para buscar piso, aparcar en una calle larga o vender algo cuando llegan ofertas una a una: primero calibrar, después decidir.",
                     "Es un problema de «parada óptima», una rama de la probabilidad que también se usa para decidir cuándo vender una acción o cuándo parar un ensayo clínico."],
        },
        "ca": {
            "que": "Arriben candidats un a un en ordre a l'atzar. De cadascun només saps si és millor o pitjor que els que ja has vist, i l'has de contractar o descartar al moment, sense tornar enrere. Com maximitzes la probabilitat de quedar-te el millor?",
            "descobriras": "La regla del 37 %: mirar sense triar una part dels candidats i després quedar-se el primer que els superi tots.",
            "mates": "Probabilitat, simulació, optimització, el nombre e.",
            "nivell": "Des de 4t d'ESO; la fórmula, des de BTL · 15 minuts",
            "reptes": [
                ("Juga diverses partides amb 10 candidats. Quants en deixes passar abans de decidir? Amb quina freqüència et quedes el millor?",
                 "Si et llances aviat, gairebé mai no encertes; si esperes massa, el millor ja ha marxat. Deixant-ne passar 3 o 4 encertes al voltant d'un 40 % de les vegades amb 10 candidats."),
                ("A «Estratègia», amb 20 candidats, simula 5000 vegades deixant-ne passar 2, 7 i 15. Quina funciona millor?",
                 "Deixar-ne passar 7 (més o menys 20/e ≈ 7,4) dona prop d'un 38 % d'encerts. Amb 2 baixa a un 26 % i amb 15, a un 22 %."),
                ("Amb 40 candidats, la probabilitat d'encertar baixa molt respecte a 10?",
                 "Gairebé gens: tendeix a 1/e ≈ 0,368 per molts candidats que hi hagi. És el sorprenent: triar el millor entre un milió amb aquesta regla surt bé més d'una vegada de cada tres."),
            ],
            "vida": ["La mateixa regla serveix per buscar pis, aparcar en un carrer llarg o vendre una cosa quan arriben ofertes una a una: primer calibrar, després decidir.",
                     "És un problema d'«aturada òptima», una branca de la probabilitat que també es fa servir per decidir quan vendre una acció o quan aturar un assaig clínic."],
        },
        "en": {
            "que": "Candidates arrive one by one in random order. For each one you only know whether they're better or worse than those you've already seen, and you must hire or reject them on the spot, with no going back. How do you maximise your chance of getting the best?",
            "descobriras": "The 37 % rule: watch part of the candidates without choosing and then take the first one who beats them all.",
            "mates": "Probability, simulation, optimisation, the number e.",
            "nivell": "From 4th ESO; the formula, from BTL · 15 minutes",
            "reptes": [
                ("Play several games with 10 candidates. How many do you let go before deciding? How often do you end up with the best?",
                 "Jump in early and you're almost never right; wait too long and the best has gone. Letting 3 or 4 go, you're right about 40 % of the time with 10 candidates."),
                ("In «Strategy», with 20 candidates, simulate 5000 times letting 2, 7 and 15 go. Which works best?",
                 "Letting 7 go (roughly 20/e ≈ 7.4) gives about 38 % success. With 2 it drops to 26 % and with 15 to 22 %."),
                ("With 40 candidates, does the probability of success drop much compared with 10?",
                 "Hardly at all: it tends to 1/e ≈ 0.368 however many candidates there are. That's the surprise: picking the best out of a million with this rule works more than one time in three."),
            ],
            "vida": ["The same rule works for flat-hunting, parking on a long street or selling something when offers come in one at a time: first calibrate, then decide.",
                     "It's an «optimal stopping» problem, a branch of probability also used to decide when to sell a share or when to stop a clinical trial."],
        },
    },
}

FONS = {
    "codigo-secreto": {
        "es": r"""
      <h3>Cuántas respuestas puede dar una pista</h3>
      <p>Con 4 posiciones, la pista es una pareja \((b, w)\): \(b\) cifras en su sitio y \(w\) en el código pero en otro sitio, con \(b + w \le 4\). Hay 15 parejas, pero \((3,1)\) es imposible (si tres están en su sitio y la cuarta está en el código, también está en el suyo). Quedan 14 respuestas posibles.</p>
      <h3>Una cota inferior</h3>
      <p>Con \(k\) intentos se pueden distinguir como mucho \(14^{k-1}\) situaciones antes del último intento, que tiene que acertar. Como \(14^2 = 196 &lt; 1296\), dos pistas no bastan para dejar un solo código siempre: hacen falta al menos 4 intentos en el peor caso. Knuth demostró que 5 bastan, y otros autores que 4 no bastan siempre.</p>
      <h3>La estrategia minimax</h3>
      <p>Sea \(S\) el conjunto de códigos que aún son posibles. Para cada intento \(g\), las 14 respuestas reparten \(S\) en grupos \(S_{(b,w)}(g)\). Knuth elige \[g^* = \arg\min_g \;\max_{(b,w)} \,|S_{(b,w)}(g)|,\] el intento cuyo peor grupo es el más pequeño. Con \(g = 1122\) el peor grupo tiene 256 códigos; con \(1234\), 312. Repetir el proceso con \(S\) cada vez más pequeño acaba siempre en 5 intentos o menos.</p>
      <h3>Información</h3>
      <p>Otra manera de elegir es maximizar la información esperada: la entropía \(H = -\sum p_i \log_2 p_i\) del reparto en grupos. Identificar uno de 1296 códigos necesita \(\log_2 1296 \approx 10{,}3\) bits; un buen primer intento da unos 3.</p>
""",
        "ca": r"""
      <h3>Quantes respostes pot donar una pista</h3>
      <p>Amb 4 posicions, la pista és una parella \((b, w)\): \(b\) xifres al seu lloc i \(w\) al codi però en un altre lloc, amb \(b + w \le 4\). Hi ha 15 parelles, però \((3,1)\) és impossible (si tres són al seu lloc i la quarta és al codi, també és al seu). Queden 14 respostes possibles.</p>
      <h3>Una fita inferior</h3>
      <p>Amb \(k\) intents es poden distingir com a molt \(14^{k-1}\) situacions abans de l'últim intent, que ha d'encertar. Com que \(14^2 = 196 &lt; 1296\), dues pistes no basten per deixar un sol codi sempre: calen almenys 4 intents en el pitjor cas. Knuth va demostrar que 5 basten, i altres autors que 4 no basten sempre.</p>
      <h3>L'estratègia minimax</h3>
      <p>Sigui \(S\) el conjunt de codis que encara són possibles. Per a cada intent \(g\), les 14 respostes reparteixen \(S\) en grups \(S_{(b,w)}(g)\). Knuth tria \[g^* = \arg\min_g \;\max_{(b,w)} \,|S_{(b,w)}(g)|,\] l'intent el pitjor grup del qual és el més petit. Amb \(g = 1122\) el pitjor grup té 256 codis; amb \(1234\), 312. Repetir el procés amb \(S\) cada vegada més petit acaba sempre en 5 intents o menys.</p>
      <h3>Informació</h3>
      <p>Una altra manera de triar és maximitzar la informació esperada: l'entropia \(H = -\sum p_i \log_2 p_i\) del repartiment en grups. Identificar un de 1296 codis necessita \(\log_2 1296 \approx 10{,}3\) bits; un bon primer intent en dona uns 3.</p>
""",
        "en": r"""
      <h3>How many answers a clue can give</h3>
      <p>With 4 positions, the clue is a pair \((b, w)\): \(b\) digits in the right place and \(w\) in the code but elsewhere, with \(b + w \le 4\). There are 15 pairs, but \((3,1)\) is impossible (if three are in place and the fourth is in the code, it must be in its place too). That leaves 14 possible answers.</p>
      <h3>A lower bound</h3>
      <p>With \(k\) guesses you can tell apart at most \(14^{k-1}\) situations before the last guess, which has to be right. Since \(14^2 = 196 &lt; 1296\), two clues can't always narrow it down to one code: at least 4 guesses are needed in the worst case. Knuth proved that 5 are enough, and later authors that 4 aren't always enough.</p>
      <h3>The minimax strategy</h3>
      <p>Let \(S\) be the set of codes still possible. For each guess \(g\), the 14 answers split \(S\) into groups \(S_{(b,w)}(g)\). Knuth chooses \[g^* = \arg\min_g \;\max_{(b,w)} \,|S_{(b,w)}(g)|,\] the guess whose worst group is smallest. With \(g = 1122\) the worst group has 256 codes; with \(1234\), 312. Repeating the process with an ever smaller \(S\) always finishes in 5 guesses or fewer.</p>
      <h3>Information</h3>
      <p>Another way to choose is to maximise expected information: the entropy \(H = -\sum p_i \log_2 p_i\) of the split into groups. Identifying one code in 1296 needs \(\log_2 1296 \approx 10.3\) bits; a good first guess gives about 3.</p>
""",
    },
    "nim": {
        "es": r"""
      <h3>La suma nim</h3>
      <p>Escribe cada montón en binario. La suma nim \(a_1 \oplus a_2 \oplus \dots \oplus a_k\) se hace columna a columna sin llevar: cada cifra es 1 si en esa columna hay un número impar de unos. Por ejemplo, \(3 \oplus 4 \oplus 5 = 011 \oplus 100 \oplus 101 = 010 = 2\).</p>
      <h3>El teorema de Bouton (1901)</h3>
      <p>Una posición es perdedora para quien tiene que mover si y solo si su suma nim es 0. Hacen falta tres cosas:</p>
      <p>1. La posición final (todos los montones vacíos) tiene suma 0, y el que tiene que mover ya ha perdido.</p>
      <p>2. Desde suma 0, cualquier jugada da suma distinta de 0: cambiar un solo montón \(a_i\) por \(a_i' \ne a_i\) cambia alguna cifra de la suma.</p>
      <p>3. Desde suma \(s \ne 0\), siempre hay una jugada a suma 0. Mira la cifra 1 más alta de \(s\); algún montón \(a_i\) tiene un 1 en esa columna. Entonces \(a_i \oplus s &lt; a_i\) (esa cifra pasa a 0 y las de la izquierda no cambian), y basta con dejar ese montón en \(a_i \oplus s\).</p>
      <p>Quien deja siempre suma 0 obliga al otro a romperla y, como las fichas se acaban, acaba llevándose la última.</p>
      <h3>Más allá del Nim</h3>
      <p>El teorema de Sprague-Grundy (años treinta) dice que cualquier juego imparcial (los dos jugadores tienen las mismas jugadas) equivale a un montón de Nim de cierto tamaño, su <em>número de Grundy</em>. Por eso la suma nim resuelve muchísimos juegos de fichas. En la variante en que pierde quien se lleva la última, la estrategia es la misma hasta que solo quedan montones de 1.</p>
""",
        "ca": r"""
      <h3>La suma nim</h3>
      <p>Escriu cada pila en binari. La suma nim \(a_1 \oplus a_2 \oplus \dots \oplus a_k\) es fa columna a columna sense portar-ne: cada xifra és 1 si en aquella columna hi ha un nombre senar d'uns. Per exemple, \(3 \oplus 4 \oplus 5 = 011 \oplus 100 \oplus 101 = 010 = 2\).</p>
      <h3>El teorema de Bouton (1901)</h3>
      <p>Una posició és perdedora per a qui ha de moure si i només si la seva suma nim és 0. Calen tres coses:</p>
      <p>1. La posició final (totes les piles buides) té suma 0, i el que ha de moure ja ha perdut.</p>
      <p>2. Des de suma 0, qualsevol jugada dona suma diferent de 0: canviar una sola pila \(a_i\) per \(a_i' \ne a_i\) canvia alguna xifra de la suma.</p>
      <p>3. Des de suma \(s \ne 0\), sempre hi ha una jugada a suma 0. Mira la xifra 1 més alta de \(s\); alguna pila \(a_i\) té un 1 en aquella columna. Aleshores \(a_i \oplus s &lt; a_i\) (aquella xifra passa a 0 i les de l'esquerra no canvien), i n'hi ha prou de deixar aquella pila en \(a_i \oplus s\).</p>
      <p>Qui deixa sempre suma 0 obliga l'altre a trencar-la i, com que les fitxes s'acaben, acaba emportant-se l'última.</p>
      <h3>Més enllà del Nim</h3>
      <p>El teorema de Sprague-Grundy (anys trenta) diu que qualsevol joc imparcial (els dos jugadors tenen les mateixes jugades) equival a una pila de Nim d'una certa mida, el seu <em>nombre de Grundy</em>. Per això la suma nim resol moltíssims jocs de fitxes. En la variant en què perd qui s'emporta l'última, l'estratègia és la mateixa fins que només queden piles d'1.</p>
""",
        "en": r"""
      <h3>The nim-sum</h3>
      <p>Write each pile in binary. The nim-sum \(a_1 \oplus a_2 \oplus \dots \oplus a_k\) is done column by column without carrying: each digit is 1 if that column has an odd number of ones. For example, \(3 \oplus 4 \oplus 5 = 011 \oplus 100 \oplus 101 = 010 = 2\).</p>
      <h3>Bouton's theorem (1901)</h3>
      <p>A position is lost for the player to move if and only if its nim-sum is 0. Three things are needed:</p>
      <p>1. The final position (all piles empty) has sum 0, and the player to move has already lost.</p>
      <p>2. From sum 0, every move gives a non-zero sum: changing a single pile \(a_i\) to \(a_i' \ne a_i\) changes some digit of the sum.</p>
      <p>3. From sum \(s \ne 0\), there's always a move to sum 0. Look at the highest 1 in \(s\); some pile \(a_i\) has a 1 in that column. Then \(a_i \oplus s &lt; a_i\) (that digit becomes 0 and those to its left don't change), so just reduce that pile to \(a_i \oplus s\).</p>
      <p>Whoever always leaves sum 0 forces the other to break it and, since the counters run out, ends up taking the last one.</p>
      <h3>Beyond Nim</h3>
      <p>The Sprague-Grundy theorem (1930s) says that every impartial game (both players have the same moves) is equivalent to a Nim pile of some size, its <em>Grundy number</em>. That's why the nim-sum solves so many counter games. In the version where taking the last counter loses, the strategy is the same until only piles of 1 remain.</p>
""",
    },
    "cuatro-colores": {
        "es": r"""
      <h3>Del mapa al grafo</h3>
      <p>Cada región es un vértice y dos vértices se unen si las regiones comparten una frontera (no solo un punto). El grafo que sale es plano. Colorear el mapa es colorear los vértices de modo que dos vértices unidos tengan colores distintos.</p>
      <h3>Seis colores, fácil</h3>
      <p>En un grafo plano simple con \(V \ge 3\), la fórmula de Euler da \(A \le 3V - 6\). La suma de los grados es \(2A \le 6V - 12 &lt; 6V\), así que algún vértice tiene grado \(\le 5\). Quítalo, colorea el resto (por inducción) y vuelve a ponerlo: tiene como mucho 5 vecinos, así que queda un sexto color libre.</p>
      <h3>Cinco colores: las cadenas de Kempe</h3>
      <p>Si el vértice \(v\) tiene 5 vecinos con 5 colores distintos \(1,\dots,5\), mira los vértices de colores 1 y 3 conectados con el vecino de color 1. Si esa cadena no llega al vecino de color 3, intercambia 1 y 3 en ella y el color 1 queda libre para \(v\). Si llega, forma un ciclo que separa el vecino de color 2 del de color 4, y entonces la cadena 2-4 no puede unirlos: se intercambia esa. Así lo demostró Heawood en 1890, corrigiendo un error de Kempe, que creía haber probado el de cuatro.</p>
      <h3>Cuatro colores</h3>
      <p>Appel y Haken (1976) encontraron un conjunto <em>inevitable</em> de unas 1500 configuraciones (todo mapa contiene alguna) y comprobaron con ordenador que cada una es <em>reducible</em> (si aparece, el mapa se puede colorear con cuatro si se puede uno más pequeño). En 1997 se simplificó a 633 configuraciones, y en 2005 Gonthier lo verificó completamente con el asistente Coq.</p>
""",
        "ca": r"""
      <h3>Del mapa al graf</h3>
      <p>Cada regió és un vèrtex i dos vèrtexs s'uneixen si les regions comparteixen una frontera (no només un punt). El graf que en surt és pla. Pintar el mapa és pintar els vèrtexs de manera que dos vèrtexs units tinguin colors diferents.</p>
      <h3>Sis colors, fàcil</h3>
      <p>En un graf pla simple amb \(V \ge 3\), la fórmula d'Euler dona \(A \le 3V - 6\). La suma dels graus és \(2A \le 6V - 12 &lt; 6V\), així que algun vèrtex té grau \(\le 5\). Treu-lo, pinta la resta (per inducció) i torna'l a posar: té com a molt 5 veïns, així que queda un sisè color lliure.</p>
      <h3>Cinc colors: les cadenes de Kempe</h3>
      <p>Si el vèrtex \(v\) té 5 veïns amb 5 colors diferents \(1,\dots,5\), mira els vèrtexs de colors 1 i 3 connectats amb el veí de color 1. Si aquesta cadena no arriba al veí de color 3, intercanvia l'1 i el 3 en ella i el color 1 queda lliure per a \(v\). Si hi arriba, forma un cicle que separa el veí de color 2 del de color 4, i aleshores la cadena 2-4 no els pot unir: s'intercanvia aquesta. Així ho va demostrar Heawood el 1890, corregint un error de Kempe, que creia haver provat el de quatre.</p>
      <h3>Quatre colors</h3>
      <p>Appel i Haken (1976) van trobar un conjunt <em>inevitable</em> d'unes 1500 configuracions (tot mapa en conté alguna) i van comprovar amb ordinador que cadascuna és <em>reductible</em> (si apareix, el mapa es pot pintar amb quatre si se'n pot un de més petit). El 1997 es va simplificar a 633 configuracions, i el 2005 Gonthier el va verificar completament amb l'assistent Coq.</p>
""",
        "en": r"""
      <h3>From map to graph</h3>
      <p>Each region is a vertex, and two vertices are joined if the regions share a border (not just a point). The resulting graph is planar. Colouring the map means colouring the vertices so that joined vertices get different colours.</p>
      <h3>Six colours, easily</h3>
      <p>In a simple planar graph with \(V \ge 3\), Euler's formula gives \(E \le 3V - 6\). The sum of the degrees is \(2E \le 6V - 12 &lt; 6V\), so some vertex has degree \(\le 5\). Remove it, colour the rest (by induction) and put it back: it has at most 5 neighbours, so a sixth colour is free.</p>
      <h3>Five colours: Kempe chains</h3>
      <p>If vertex \(v\) has 5 neighbours with 5 different colours \(1,\dots,5\), look at the vertices of colours 1 and 3 connected to the neighbour coloured 1. If that chain doesn't reach the neighbour coloured 3, swap 1 and 3 along it and colour 1 is free for \(v\). If it does, it forms a cycle separating the neighbour coloured 2 from the one coloured 4, so the 2-4 chain can't join them: swap that one instead. That's how Heawood proved it in 1890, fixing a mistake by Kempe, who thought he had proved the four-colour case.</p>
      <h3>Four colours</h3>
      <p>Appel and Haken (1976) found an <em>unavoidable</em> set of about 1500 configurations (every map contains one) and checked by computer that each is <em>reducible</em> (if it appears, the map can be four-coloured whenever a smaller one can). In 1997 this was simplified to 633 configurations, and in 2005 Gonthier verified it completely with the Coq proof assistant.</p>
""",
    },
    "dilema-prisionero": {
        "es": r"""
      <h3>La tabla de pagos</h3>
      <p>Con \(T = 5\) (tentación), \(R = 3\) (recompensa por cooperar), \(P = 1\) (castigo por traicionar los dos) y \(S = 0\) (el ingenuo), el juego es un dilema porque \[T > R > P > S \quad\text{y}\quad 2R > T + S.\] Traicionar es una <em>estrategia dominante</em>: si el otro coopera, \(5 > 3\); si traiciona, \(1 > 0\). Los dos traicionan (es el único equilibrio de Nash) y sacan 1, cuando podrían sacar 3.</p>
      <h3>El juego repetido</h3>
      <p>Si se juega un número fijo y conocido de rondas, el razonamiento hacia atrás dice que se traiciona en la última, después en la penúltima… y en todas. Pero si no se sabe cuándo acaba (cada ronda hay una probabilidad \(\delta\) de que haya otra), cooperar mientras el otro coopere puede ser un equilibrio: la amenaza de castigo futuro compensa la tentación si \[R \ge (1-\delta)\,T + \delta\, P \;\iff\; \delta \ge \frac{T-R}{T-P} = \frac{1}{2}.\]</p>
      <h3>El torneo y la evolución</h3>
      <p>En el torneo, cada estrategia juega contra todas y se suma la media por ronda. En la evolución, la proporción \(x_i\) de cada estrategia cambia según lo que saca frente a la población: \(x_i' \propto x_i\, f_i(x)\), la dinámica del replicador. Las que traicionan crecen al principio, a costa de las ingenuas, y después se quedan sin presas.</p>
      <h3>Ruido</h3>
      <p>Con errores, «Toma y daca» contra sí mismo cae en ciclos de represalias: tras un error, C-D, D-C, C-D… y saca \((T+S)/2 = 2{,}5\) por ronda en vez de 3 hasta que otro error lo arregla o lo empeora. Perdonar una parte de las traiciones (la versión generosa) rompe los ciclos.</p>
""",
        "ca": r"""
      <h3>La taula de pagaments</h3>
      <p>Amb \(T = 5\) (temptació), \(R = 3\) (recompensa per cooperar), \(P = 1\) (càstig per trair tots dos) i \(S = 0\) (l'ingenu), el joc és un dilema perquè \[T > R > P > S \quad\text{i}\quad 2R > T + S.\] Trair és una <em>estratègia dominant</em>: si l'altre coopera, \(5 > 3\); si traeix, \(1 > 0\). Tots dos traeixen (és l'únic equilibri de Nash) i treuen 1, quan podrien treure'n 3.</p>
      <h3>El joc repetit</h3>
      <p>Si es juga un nombre fix i conegut de rondes, el raonament cap enrere diu que es traeix a l'última, després a la penúltima… i a totes. Però si no se sap quan s'acaba (cada ronda hi ha una probabilitat \(\delta\) que n'hi hagi una altra), cooperar mentre l'altre cooperi pot ser un equilibri: l'amenaça de càstig futur compensa la temptació si \[R \ge (1-\delta)\,T + \delta\, P \;\iff\; \delta \ge \frac{T-R}{T-P} = \frac{1}{2}.\]</p>
      <h3>El torneig i l'evolució</h3>
      <p>Al torneig, cada estratègia juga contra totes i se suma la mitjana per ronda. A l'evolució, la proporció \(x_i\) de cada estratègia canvia segons el que treu davant la població: \(x_i' \propto x_i\, f_i(x)\), la dinàmica del replicador. Les que traeixen creixen al principi, a costa de les ingènues, i després es queden sense preses.</p>
      <h3>Soroll</h3>
      <p>Amb errors, «Tal faràs, tal trobaràs» contra si mateix cau en cicles de represàlies: després d'un error, C-D, D-C, C-D… i treu \((T+S)/2 = 2{,}5\) per ronda en lloc de 3 fins que un altre error ho arregla o ho empitjora. Perdonar una part de les traïcions (la versió generosa) trenca els cicles.</p>
""",
        "en": r"""
      <h3>The payoff table</h3>
      <p>With \(T = 5\) (temptation), \(R = 3\) (reward for cooperating), \(P = 1\) (punishment when both defect) and \(S = 0\) (the sucker), the game is a dilemma because \[T > R > P > S \quad\text{and}\quad 2R > T + S.\] Defecting is a <em>dominant strategy</em>: if the other cooperates, \(5 > 3\); if they defect, \(1 > 0\). Both defect (the only Nash equilibrium) and get 1, when they could get 3.</p>
      <h3>The repeated game</h3>
      <p>If a fixed, known number of rounds is played, backward induction says you defect in the last, then in the second-to-last… and in all of them. But if you don't know when it ends (each round there's a probability \(\delta\) of another), cooperating while the other cooperates can be an equilibrium: the threat of future punishment outweighs the temptation if \[R \ge (1-\delta)\,T + \delta\, P \;\iff\; \delta \ge \frac{T-R}{T-P} = \frac{1}{2}.\]</p>
      <h3>Tournament and evolution</h3>
      <p>In the tournament, each strategy plays all the others and its average per round is added up. In the evolution, the share \(x_i\) of each strategy changes according to what it scores against the population: \(x_i' \propto x_i\, f_i(x)\), the replicator dynamics. Defectors grow at first, at the expense of the suckers, and then run out of prey.</p>
      <h3>Noise</h3>
      <p>With errors, «Tit for tat» against itself falls into cycles of retaliation: after a mistake, C-D, D-C, C-D… scoring \((T+S)/2 = 2.5\) a round instead of 3 until another error fixes or worsens it. Forgiving some defections (the generous version) breaks the cycles.</p>
""",
    },
    "monty-hall": {
        "es": r"""
      <h3>Contar casos</h3>
      <p>Supón que eliges la puerta 1. El coche está en 1, 2 o 3 con probabilidad \(1/3\) cada una. Si está en 1, cambiar pierde. Si está en 2, el presentador tiene que abrir la 3 y cambiar gana. Si está en 3, abre la 2 y cambiar gana. Cambiar gana en 2 de los 3 casos igual de probables.</p>
      <h3>Con el teorema de Bayes</h3>
      <p>Sea \(C_i\) «el coche está en \(i\)» y \(A_3\) «el presentador abre la 3». Con tu elección en la 1: \(P(A_3\mid C_1) = 1/2\), \(P(A_3\mid C_2) = 1\), \(P(A_3\mid C_3) = 0\). Entonces \[P(C_2 \mid A_3) = \frac{P(A_3\mid C_2)\,P(C_2)}{\sum_i P(A_3\mid C_i)\,P(C_i)} = \frac{1\cdot\frac13}{\frac12\cdot\frac13 + 1\cdot\frac13 + 0} = \frac{2}{3}.\]</p>
      <h3>Con \(n\) puertas</h3>
      <p>Si el presentador abre \(n-2\) puertas con cabra, quedarse gana con probabilidad \(1/n\) y cambiar, con \((n-1)/n\). Si solo abre una, cambiar a una de las \(n-2\) cerradas gana con \(\frac{n-1}{n}\cdot\frac{1}{n-2}\), que sigue siendo más que \(1/n\).</p>
      <h3>Si el presentador no sabe</h3>
      <p>Si abre una de las otras dos al azar, \(P(\text{cabra} \mid C_1) = 1\) y \(P(\text{cabra}\mid C_2) = P(\text{cabra}\mid C_3) = 1/2\). Condicionando a que ha salido cabra, quedarse y cambiar valen \(1/2\) cada uno. La diferencia está en la regla que sigue el presentador, no en lo que se ve.</p>
""",
        "ca": r"""
      <h3>Comptar casos</h3>
      <p>Suposa que tries la porta 1. El cotxe és a l'1, a la 2 o a la 3 amb probabilitat \(1/3\) cadascuna. Si és a l'1, canviar perd. Si és a la 2, el presentador ha d'obrir la 3 i canviar guanya. Si és a la 3, obre la 2 i canviar guanya. Canviar guanya en 2 dels 3 casos igual de probables.</p>
      <h3>Amb el teorema de Bayes</h3>
      <p>Sigui \(C_i\) «el cotxe és a \(i\)» i \(A_3\) «el presentador obre la 3». Amb la teva elecció a l'1: \(P(A_3\mid C_1) = 1/2\), \(P(A_3\mid C_2) = 1\), \(P(A_3\mid C_3) = 0\). Aleshores \[P(C_2 \mid A_3) = \frac{P(A_3\mid C_2)\,P(C_2)}{\sum_i P(A_3\mid C_i)\,P(C_i)} = \frac{1\cdot\frac13}{\frac12\cdot\frac13 + 1\cdot\frac13 + 0} = \frac{2}{3}.\]</p>
      <h3>Amb \(n\) portes</h3>
      <p>Si el presentador obre \(n-2\) portes amb cabra, quedar-se guanya amb probabilitat \(1/n\) i canviar, amb \((n-1)/n\). Si només n'obre una, canviar a una de les \(n-2\) tancades guanya amb \(\frac{n-1}{n}\cdot\frac{1}{n-2}\), que continua sent més que \(1/n\).</p>
      <h3>Si el presentador no ho sap</h3>
      <p>Si obre una de les altres dues a l'atzar, \(P(\text{cabra} \mid C_1) = 1\) i \(P(\text{cabra}\mid C_2) = P(\text{cabra}\mid C_3) = 1/2\). Condicionant al fet que ha sortit cabra, quedar-se i canviar valen \(1/2\) cadascun. La diferència és en la regla que segueix el presentador, no en el que es veu.</p>
""",
        "en": r"""
      <h3>Counting cases</h3>
      <p>Suppose you pick door 1. The car is behind 1, 2 or 3 with probability \(1/3\) each. If it's behind 1, switching loses. If it's behind 2, the host must open 3 and switching wins. If it's behind 3, the host opens 2 and switching wins. Switching wins in 2 of the 3 equally likely cases.</p>
      <h3>With Bayes' theorem</h3>
      <p>Let \(C_i\) be «the car is behind \(i\)» and \(A_3\) «the host opens 3». With your choice on 1: \(P(A_3\mid C_1) = 1/2\), \(P(A_3\mid C_2) = 1\), \(P(A_3\mid C_3) = 0\). Then \[P(C_2 \mid A_3) = \frac{P(A_3\mid C_2)\,P(C_2)}{\sum_i P(A_3\mid C_i)\,P(C_i)} = \frac{1\cdot\frac13}{\frac12\cdot\frac13 + 1\cdot\frac13 + 0} = \frac{2}{3}.\]</p>
      <h3>With \(n\) doors</h3>
      <p>If the host opens \(n-2\) doors with goats, staying wins with probability \(1/n\) and switching with \((n-1)/n\). If only one is opened, switching to one of the \(n-2\) closed doors wins with \(\frac{n-1}{n}\cdot\frac{1}{n-2}\), which is still more than \(1/n\).</p>
      <h3>If the host doesn't know</h3>
      <p>If the host opens one of the other two at random, \(P(\text{goat} \mid C_1) = 1\) and \(P(\text{goat}\mid C_2) = P(\text{goat}\mid C_3) = 1/2\). Given that a goat appeared, staying and switching are worth \(1/2\) each. The difference lies in the rule the host follows, not in what you see.</p>
""",
    },
    "dados-efron": {
        "es": r"""
      <h3>Las cuatro probabilidades</h3>
      <p>Con A = (4,4,4,4,0,0), B = (3,3,3,3,3,3), C = (6,6,2,2,2,2) y D = (5,5,5,1,1,1):</p>
      <p>\(P(A > B) = P(A = 4) = \tfrac23\). \(P(B > C) = P(C = 2) = \tfrac23\). \(P(C > D) = \tfrac13 + \tfrac23\cdot\tfrac12 = \tfrac23\). \(P(D > A) = P(D=5) + P(D=1)\,P(A=0) = \tfrac12 + \tfrac12\cdot\tfrac13 = \tfrac23.\)</p>
      <p>Cada dado gana al siguiente con probabilidad \(2/3\), y el último gana al primero. La relación «gana más de la mitad de las veces» no es transitiva.</p>
      <h3>La media no lo decide</h3>
      <p>Las medias son \(E[A] = \tfrac{16}{6} \approx 2{,}67\), \(E[B] = 3\), \(E[C] = \tfrac{20}{6} \approx 3{,}33\), \(E[D] = 3\). D gana a A teniendo más media, pero B gana a C teniendo menos. Ganar un duelo depende de cómo se reparten los valores, no solo de su media.</p>
      <h3>Elegir segundo</h3>
      <p>Como la relación es un ciclo, no hay ningún «mejor dado»: para cualquiera que elijas, el siguiente del ciclo le gana \(2/3\) de las veces. Quien elige segundo gana a la larga. Si se tiran dos veces cada dado y se suman, algunos duelos se invierten: con conjuntos de dados bien elegidos, el orden del ciclo cambia de sentido.</p>
      <h3>Una relación con las votaciones</h3>
      <p>Si tres votantes ordenan tres opciones como A &gt; B &gt; C, B &gt; C &gt; A y C &gt; A &gt; B, cada opción gana a otra por 2 a 1 y pierde con la tercera. Es la paradoja de Condorcet (1785), el mismo fenómeno: comparar de dos en dos no siempre da un orden.</p>
""",
        "ca": r"""
      <h3>Les quatre probabilitats</h3>
      <p>Amb A = (4,4,4,4,0,0), B = (3,3,3,3,3,3), C = (6,6,2,2,2,2) i D = (5,5,5,1,1,1):</p>
      <p>\(P(A > B) = P(A = 4) = \tfrac23\). \(P(B > C) = P(C = 2) = \tfrac23\). \(P(C > D) = \tfrac13 + \tfrac23\cdot\tfrac12 = \tfrac23\). \(P(D > A) = P(D=5) + P(D=1)\,P(A=0) = \tfrac12 + \tfrac12\cdot\tfrac13 = \tfrac23.\)</p>
      <p>Cada dau guanya el següent amb probabilitat \(2/3\), i l'últim guanya el primer. La relació «guanya més de la meitat de les vegades» no és transitiva.</p>
      <h3>La mitjana no ho decideix</h3>
      <p>Les mitjanes són \(E[A] = \tfrac{16}{6} \approx 2{,}67\), \(E[B] = 3\), \(E[C] = \tfrac{20}{6} \approx 3{,}33\), \(E[D] = 3\). D guanya A tenint més mitjana, però B guanya C tenint-ne menys. Guanyar un duel depèn de com es reparteixen els valors, no només de la seva mitjana.</p>
      <h3>Triar segon</h3>
      <p>Com que la relació és un cicle, no hi ha cap «millor dau»: per a qualsevol que triïs, el següent del cicle el guanya \(2/3\) de les vegades. Qui tria segon guanya a la llarga. Si es tira dues vegades cada dau i se suma, alguns duels s'inverteixen: amb conjunts de daus ben triats, l'ordre del cicle canvia de sentit.</p>
      <h3>Una relació amb les votacions</h3>
      <p>Si tres votants ordenen tres opcions com A &gt; B &gt; C, B &gt; C &gt; A i C &gt; A &gt; B, cada opció en guanya una altra per 2 a 1 i perd amb la tercera. És la paradoxa de Condorcet (1785), el mateix fenomen: comparar de dos en dos no sempre dona un ordre.</p>
""",
        "en": r"""
      <h3>The four probabilities</h3>
      <p>With A = (4,4,4,4,0,0), B = (3,3,3,3,3,3), C = (6,6,2,2,2,2) and D = (5,5,5,1,1,1):</p>
      <p>\(P(A > B) = P(A = 4) = \tfrac23\). \(P(B > C) = P(C = 2) = \tfrac23\). \(P(C > D) = \tfrac13 + \tfrac23\cdot\tfrac12 = \tfrac23\). \(P(D > A) = P(D=5) + P(D=1)\,P(A=0) = \tfrac12 + \tfrac12\cdot\tfrac13 = \tfrac23.\)</p>
      <p>Each die beats the next with probability \(2/3\), and the last beats the first. The relation «wins more than half the time» isn't transitive.</p>
      <h3>The mean doesn't decide it</h3>
      <p>The means are \(E[A] = \tfrac{16}{6} \approx 2.67\), \(E[B] = 3\), \(E[C] = \tfrac{20}{6} \approx 3.33\), \(E[D] = 3\). D beats A with a higher mean, but B beats C with a lower one. Winning a duel depends on how the values are spread, not just on their mean.</p>
      <h3>Choosing second</h3>
      <p>Since the relation is a cycle, there's no «best die»: whichever you choose, the next one in the cycle beats it \(2/3\) of the time. Whoever chooses second wins in the long run. If each die is rolled twice and the results added, some duels reverse: with well-chosen sets of dice, the cycle changes direction.</p>
      <h3>A link with voting</h3>
      <p>If three voters rank three options as A &gt; B &gt; C, B &gt; C &gt; A and C &gt; A &gt; B, each option beats another 2 to 1 and loses to the third. That's Condorcet's paradox (1785), the same phenomenon: pairwise comparisons don't always give an order.</p>
""",
    },
    "secretaria": {
        "es": r"""
      <h3>La probabilidad de acertar</h3>
      <p>Con \(n\) candidatos, la estrategia «dejar pasar \(r\) y después quedarse con el primero mejor que todos» acierta cuando el mejor está en la posición \(i > r\) y el mejor de los \(i-1\) anteriores está entre los \(r\) primeros (así nadie antes de \(i\) ha parecido «el mejor hasta ahora»). Cada posición tiene probabilidad \(1/n\) y lo segundo pasa con probabilidad \(r/(i-1)\): \[P(r) = \sum_{i=r+1}^{n} \frac{1}{n}\cdot\frac{r}{i-1} = \frac{r}{n}\sum_{j=r}^{n-1}\frac{1}{j}.\]</p>
      <h3>El límite</h3>
      <p>Si \(n\) es grande y \(r = xn\), la suma se parece a una integral: \[P \approx x\int_x^1 \frac{dt}{t} = -x\ln x.\] Derivando, \(-\ln x - 1 = 0\), es decir, \(x = 1/e\). En ese punto \(P = -\tfrac1e \ln\tfrac1e = \tfrac1e \approx 0{,}368\). Por eso se deja pasar el 37 % y se acierta un 37 % de las veces.</p>
      <h3>Por qué es la mejor estrategia</h3>
      <p>Solo tiene sentido quedarse con un candidato que sea el mejor visto hasta ese momento. En la posición \(i\), un candidato así es el mejor de todos con probabilidad \(i/n\), que crece con \(i\), mientras que seguir esperando vale cada vez menos. A partir de cierto \(r\) conviene aceptar al primero bueno y antes no: la estrategia óptima tiene exactamente esta forma de umbral.</p>
      <h3>Valores exactos</h3>
      <p>Con \(n = 10\), el mejor umbral es \(r = 3\) y \(P \approx 0{,}399\); con \(n = 20\), \(r = 7\) y \(P \approx 0{,}384\). Se acercan a \(1/e\) desde arriba.</p>
""",
        "ca": r"""
      <h3>La probabilitat d'encertar</h3>
      <p>Amb \(n\) candidats, l'estratègia «deixar-ne passar \(r\) i després quedar-se el primer millor que tots» encerta quan el millor és a la posició \(i > r\) i el millor dels \(i-1\) anteriors és entre els \(r\) primers (així ningú abans d'\(i\) no ha semblat «el millor fins ara»). Cada posició té probabilitat \(1/n\) i el segon passa amb probabilitat \(r/(i-1)\): \[P(r) = \sum_{i=r+1}^{n} \frac{1}{n}\cdot\frac{r}{i-1} = \frac{r}{n}\sum_{j=r}^{n-1}\frac{1}{j}.\]</p>
      <h3>El límit</h3>
      <p>Si \(n\) és gran i \(r = xn\), la suma s'assembla a una integral: \[P \approx x\int_x^1 \frac{dt}{t} = -x\ln x.\] Derivant, \(-\ln x - 1 = 0\), és a dir, \(x = 1/e\). En aquest punt \(P = -\tfrac1e \ln\tfrac1e = \tfrac1e \approx 0{,}368\). Per això se'n deixa passar el 37 % i s'encerta un 37 % de les vegades.</p>
      <h3>Per què és la millor estratègia</h3>
      <p>Només té sentit quedar-se un candidat que sigui el millor vist fins aquell moment. A la posició \(i\), un candidat així és el millor de tots amb probabilitat \(i/n\), que creix amb \(i\), mentre que continuar esperant val cada vegada menys. A partir d'un cert \(r\) convé acceptar el primer bo i abans no: l'estratègia òptima té exactament aquesta forma de llindar.</p>
      <h3>Valors exactes</h3>
      <p>Amb \(n = 10\), el millor llindar és \(r = 3\) i \(P \approx 0{,}399\); amb \(n = 20\), \(r = 7\) i \(P \approx 0{,}384\). S'acosten a \(1/e\) per dalt.</p>
""",
        "en": r"""
      <h3>The probability of success</h3>
      <p>With \(n\) candidates, the strategy «let \(r\) go and then take the first one better than all so far» succeeds when the best is in position \(i > r\) and the best of the \(i-1\) before it is among the first \(r\) (so nobody before \(i\) looked like «the best so far»). Each position has probability \(1/n\) and the second condition holds with probability \(r/(i-1)\): \[P(r) = \sum_{i=r+1}^{n} \frac{1}{n}\cdot\frac{r}{i-1} = \frac{r}{n}\sum_{j=r}^{n-1}\frac{1}{j}.\]</p>
      <h3>The limit</h3>
      <p>If \(n\) is large and \(r = xn\), the sum looks like an integral: \[P \approx x\int_x^1 \frac{dt}{t} = -x\ln x.\] Differentiating, \(-\ln x - 1 = 0\), that is, \(x = 1/e\). There \(P = -\tfrac1e \ln\tfrac1e = \tfrac1e \approx 0.368\). That's why you let 37 % go and succeed 37 % of the time.</p>
      <h3>Why it's the best strategy</h3>
      <p>It only makes sense to accept a candidate who is the best seen so far. At position \(i\), such a candidate is the overall best with probability \(i/n\), which grows with \(i\), while waiting is worth less and less. From some \(r\) on it pays to accept the first good one, and not before: the optimal strategy has exactly this threshold form.</p>
      <h3>Exact values</h3>
      <p>With \(n = 10\), the best threshold is \(r = 3\) and \(P \approx 0.399\); with \(n = 20\), \(r = 7\) and \(P \approx 0.384\). They approach \(1/e\) from above.</p>
""",
    },
}

MES = {
    "codigo-secreto": [
        ("Teoría de la información (Wikipedia)", "https://es.wikipedia.org/wiki/Teor%C3%ADa_de_la_informaci%C3%B3n", "es"),
        ("Teoria de la informació (Viquipèdia)", "https://ca.wikipedia.org/wiki/Teoria_de_la_informaci%C3%B3", "ca"),
        ("Bulls and Cows (Wikipedia)", "https://en.wikipedia.org/wiki/Bulls_and_Cows", "en"),
    ],
    "nim": [
        ("Nim (Wikipedia)", "https://es.wikipedia.org/wiki/Nim", "es"),
        ("Nim (joc) (Viquipèdia)", "https://ca.wikipedia.org/wiki/Nim_(joc)", "ca"),
        ("Nim (Wikipedia)", "https://en.wikipedia.org/wiki/Nim", "en"),
    ],
    "cuatro-colores": [
        ("Teorema de los cuatro colores (Wikipedia)", "https://es.wikipedia.org/wiki/Teorema_de_los_cuatro_colores", "es"),
        ("Teorema dels quatre colors (Viquipèdia)", "https://ca.wikipedia.org/wiki/Teorema_dels_quatre_colors", "ca"),
        ("Four color theorem (Wikipedia)", "https://en.wikipedia.org/wiki/Four_color_theorem", "en"),
    ],
    "dilema-prisionero": [
        ("Dilema del prisionero (Wikipedia)", "https://es.wikipedia.org/wiki/Dilema_del_prisionero", "es"),
        ("Dilema del presoner (Viquipèdia)", "https://ca.wikipedia.org/wiki/Dilema_del_presoner", "ca"),
        ("Prisoner's dilemma (Stanford Encyclopedia of Philosophy)", "https://plato.stanford.edu/entries/prisoner-dilemma/", "en"),
    ],
    "monty-hall": [
        ("Problema de Monty Hall (Wikipedia)", "https://es.wikipedia.org/wiki/Problema_de_Monty_Hall", "es"),
        ("Problema de Monty Hall (Viquipèdia)", "https://ca.wikipedia.org/wiki/Problema_de_Monty_Hall", "ca"),
        ("Monty Hall problem (Wikipedia)", "https://en.wikipedia.org/wiki/Monty_Hall_problem", "en"),
    ],
    "dados-efron": [
        ("Dados no transitivos (Wikipedia)", "https://es.wikipedia.org/wiki/Dados_no_transitivos", "es"),
        ("Pedra, paper, tisores (Viquipèdia)", "https://ca.wikipedia.org/wiki/Pedra,_paper,_tisores", "ca"),
        ("Intransitive dice (Wikipedia)", "https://en.wikipedia.org/wiki/Intransitive_dice", "en"),
    ],
    "secretaria": [
        ("Problema de la secretaria (Wikipedia)", "https://es.wikipedia.org/wiki/Problema_de_la_secretaria", "es"),
        ("Secretary problem (Wikipedia)", "https://en.wikipedia.org/wiki/Secretary_problem", "en"),
    ],
}

CLASSE = {}
