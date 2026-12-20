"""Guia comuna (jocs_guia.py) de la secció «Nombres i atzar», segona part: Galton,
Buffon, falsos positius, cromos, votacions, criptografia, RSA, dígits de control i xarxa
neuronal."""

GUIA = {
    "galton": {
        "es": {
            "que": "Bolas que caen entre filas de clavos y rebotan a izquierda o derecha al azar. Cada bola es imprevisible, pero mil bolas dibujan siempre la misma campana.",
            "descobriras": "Por qué el azar, repetido muchas veces, se vuelve predecible, y cómo nacen la distribución binomial y la normal.",
            "mates": "Probabilidad, distribución binomial, triángulo de Pascal, media y varianza, distribución normal.",
            "nivell": "Desde 3.º de ESO; la binomial y la normal, en 1.º de BTL · 15 minutos",
            "reptes": [
                ("Con 10 filas y p = 0,50, ¿qué probabilidad tiene una bola de caer en la casilla central (la 5)? ¿Y en una de las de los extremos?",
                 "En la central, C(10, 5)/2¹⁰ = 252/1024 ≈ 24,6 %. En cada extremo, 1/1024 ≈ 0,1 %: hay que ir siempre hacia el mismo lado. Suelta 1000 bolas y comprueba que en el centro caen unas 246."),
                ("Suelta 1000 bolas con p = 0,50. ¿Qué media y qué varianza deberían salir?",
                 "Media np = 10 · 0,5 = 5 y varianza np(1 − p) = 2,5 (desviación típica ≈ 1,58). Con 1000 bolas, los valores medidos quedan muy cerca."),
                ("Pon p = 0,3 con pocas filas y luego con muchas. ¿Qué le pasa a la campana?",
                 "Se desplaza hacia la izquierda (media np) y, con pocas filas, queda torcida: más larga por la derecha. Con muchas filas vuelve a parecerse a la normal: es el teorema central del límite."),
            ],
            "vida": ["Las alturas de las personas, los errores de medida o las notas de un examen muy largo se reparten en campana por el mismo motivo: son la suma de muchos efectos pequeños e independientes.",
                     "Las fábricas usan la binomial para controlar la calidad: si una máquina hace un 2 % de piezas defectuosas, saben cuántas esperar en cada caja y cuándo preocuparse."],
        },
        "ca": {
            "que": "Boles que cauen entre files de claus i reboten a esquerra o dreta a l'atzar. Cada bola és imprevisible, però mil boles dibuixen sempre la mateixa campana.",
            "descobriras": "Per què l'atzar, repetit moltes vegades, es torna previsible, i com neixen la distribució binomial i la normal.",
            "mates": "Probabilitat, distribució binomial, triangle de Pascal, mitjana i variància, distribució normal.",
            "nivell": "Des de 3r d'ESO; la binomial i la normal, a 1r de BTL · 15 minuts",
            "reptes": [
                ("Amb 10 files i p = 0,50, quina probabilitat té una bola de caure a la casella central (la 5)? I a una de les dels extrems?",
                 "A la central, C(10, 5)/2¹⁰ = 252/1024 ≈ 24,6 %. A cada extrem, 1/1024 ≈ 0,1 %: cal anar sempre cap al mateix costat. Deixa anar 1000 boles i comprova que al centre en cauen unes 246."),
                ("Deixa anar 1000 boles amb p = 0,50. Quina mitjana i quina variància haurien de sortir?",
                 "Mitjana np = 10 · 0,5 = 5 i variància np(1 − p) = 2,5 (desviació típica ≈ 1,58). Amb 1000 boles, els valors mesurats queden molt a prop."),
                ("Posa p = 0,3 amb poques files i després amb moltes. Què li passa a la campana?",
                 "Es desplaça cap a l'esquerra (mitjana np) i, amb poques files, queda torta: més llarga per la dreta. Amb moltes files torna a semblar-se a la normal: és el teorema central del límit."),
            ],
            "vida": ["Les alçades de les persones, els errors de mesura o les notes d'un examen molt llarg es reparteixen en campana pel mateix motiu: són la suma de molts efectes petits i independents.",
                     "Les fàbriques fan servir la binomial per controlar la qualitat: si una màquina fa un 2 % de peces defectuoses, saben quantes n'han d'esperar a cada caixa i quan s'han de preocupar."],
        },
        "en": {
            "que": "Balls falling through rows of pegs, bouncing left or right at random. Each ball is unpredictable, but a thousand balls always draw the same bell.",
            "descobriras": "Why chance, repeated many times, becomes predictable, and where the binomial and normal distributions come from.",
            "mates": "Probability, the binomial distribution, Pascal's triangle, mean and variance, the normal distribution.",
            "nivell": "From 3rd ESO; binomial and normal, in 1st BTL · 15 minutes",
            "reptes": [
                ("With 10 rows and p = 0.50, what is the probability that a ball lands in the middle slot (slot 5)? And in one of the end slots?",
                 "In the middle, C(10, 5)/2¹⁰ = 252/1024 ≈ 24.6 %. In each end slot, 1/1024 ≈ 0.1 %: the ball must go the same way every time. Drop 1000 balls and check that about 246 land in the middle."),
                ("Drop 1000 balls with p = 0.50. What mean and variance should you get?",
                 "Mean np = 10 · 0.5 = 5 and variance np(1 − p) = 2.5 (standard deviation ≈ 1.58). With 1000 balls the measured values come out very close."),
                ("Set p = 0.3 with few rows and then with many. What happens to the bell?",
                 "It shifts to the left (mean np) and, with few rows, it's lopsided: with a longer tail on the right. With many rows it looks like the normal again: that's the central limit theorem."),
            ],
            "vida": ["People's heights, measurement errors and marks in a very long test are bell-shaped for the same reason: they are the sum of many small, independent effects.",
                     "Factories use the binomial for quality control: if a machine makes 2 % faulty parts, they know how many to expect in each box and when to worry."],
        },
    },
    "buffon": {
        "es": {
            "que": "Tira agujas al azar sobre un suelo de tablas paralelas y cuenta cuántas cruzan una raya. Ese recuento sirve para calcular π, un número que nadie diría que tiene que ver con agujas.",
            "descobriras": "Por qué π aparece en un problema sin círculos y cómo se estima un número con experimentos al azar.",
            "mates": "Probabilidad geométrica, ángulos y trigonometría, áreas, estimación, frecuencia relativa.",
            "nivell": "Desde 4.º de ESO; la integral, en 2.º de BTL · 10 minutos",
            "reptes": [
                ("Con agujas de largo igual a la separación (l/d = 1), ¿qué fracción debería tocar una raya? Tira 1000 y compara.",
                 "2/π ≈ 0,637: unas 637 de cada 1000. Con eso, π ≈ 2 · 1000 / 637 ≈ 3,14."),
                ("Tira 1000 agujas varias veces. ¿Cuánto varía la estimación de π de una vez a otra?",
                 "Unas 7 u 8 centésimas arriba o abajo (la desviación típica es ≈ 0,075). Para acertar la segunda cifra decimal hacen falta decenas de miles de agujas."),
                ("Haz las agujas más cortas (l/d = 0,5). ¿Tocan más o menos rayas? ¿La estimación de π sigue funcionando?",
                 "Tocan la mitad: la probabilidad es 2l/(πd), proporcional al largo. La fórmula sigue dando π, pero con menos aciertos el error es mayor."),
            ],
            "vida": ["La idea de estimar un número tirando al azar es la base de los métodos de Montecarlo, que hoy se usan para calcular riesgos financieros, diseñar reactores o predecir el tiempo.",
                     "Una versión de este problema sirve en biología y medicina para estimar la longitud de vasos sanguíneos o raíces en una imagen, contando cuántas veces cruzan una cuadrícula."],
        },
        "ca": {
            "que": "Llança agulles a l'atzar sobre un terra de taulons paral·lels i compta quantes creuen una ratlla. Aquest recompte serveix per calcular π, un nombre que ningú no diria que té a veure amb agulles.",
            "descobriras": "Per què π apareix en un problema sense cercles i com s'estima un nombre amb experiments a l'atzar.",
            "mates": "Probabilitat geomètrica, angles i trigonometria, àrees, estimació, freqüència relativa.",
            "nivell": "Des de 4t d'ESO; la integral, a 2n de BTL · 10 minuts",
            "reptes": [
                ("Amb agulles de llargada igual a la separació (l/d = 1), quina fracció hauria de tocar una ratlla? Llança'n 1000 i compara.",
                 "2/π ≈ 0,637: unes 637 de cada 1000. Amb això, π ≈ 2 · 1000 / 637 ≈ 3,14."),
                ("Llança 1000 agulles diverses vegades. Quant varia l'estimació de π d'un cop a l'altre?",
                 "Unes 7 o 8 centèsimes amunt o avall (la desviació típica és ≈ 0,075). Per encertar la segona xifra decimal calen desenes de milers d'agulles."),
                ("Fes les agulles més curtes (l/d = 0,5). Toquen més o menys ratlles? L'estimació de π continua funcionant?",
                 "Toquen la meitat: la probabilitat és 2l/(πd), proporcional a la llargada. La fórmula continua donant π, però amb menys encerts l'error és més gran."),
            ],
            "vida": ["La idea d'estimar un nombre llançant a l'atzar és la base dels mètodes de Montecarlo, que avui es fan servir per calcular riscos financers, dissenyar reactors o predir el temps.",
                     "Una versió d'aquest problema serveix en biologia i medicina per estimar la longitud de vasos sanguinis o arrels en una imatge, comptant quantes vegades creuen una quadrícula."],
        },
        "en": {
            "que": "Drop needles at random on a floor of parallel boards and count how many cross a line. That count can be used to calculate π, a number nobody would connect with needles.",
            "descobriras": "Why π turns up in a problem with no circles and how to estimate a number with random experiments.",
            "mates": "Geometric probability, angles and trigonometry, areas, estimation, relative frequency.",
            "nivell": "From 4th ESO; the integral, in 2nd BTL · 10 minutes",
            "reptes": [
                ("With needles as long as the spacing (l/d = 1), what fraction should touch a line? Drop 1000 and compare.",
                 "2/π ≈ 0.637: about 637 in every 1000. From that, π ≈ 2 · 1000 / 637 ≈ 3.14."),
                ("Drop 1000 needles several times. How much does the estimate of π vary from one go to the next?",
                 "About 7 or 8 hundredths up or down (the standard deviation is ≈ 0.075). Getting the second decimal right takes tens of thousands of needles."),
                ("Make the needles shorter (l/d = 0.5). Do they touch more or fewer lines? Does the estimate of π still work?",
                 "Half as many: the probability is 2l/(πd), proportional to the length. The formula still gives π, but with fewer hits the error is larger."),
            ],
            "vida": ["Estimating a number by throwing things at random is the idea behind Monte Carlo methods, used today to assess financial risk, design reactors and forecast the weather.",
                     "A version of this problem is used in biology and medicine to estimate the length of blood vessels or roots in an image, by counting how often they cross a grid."],
        },
    },
    "falsos-positivos": {
        "es": {
            "que": "Una prueba médica que acierta el 90 % de las veces da positivo. ¿Qué probabilidad hay de estar enfermo? Muchas veces, bastante menos de lo que parece. Aquí se ve contando personas.",
            "descobriras": "Por qué en las enfermedades raras la mayoría de los positivos son falsos, y cómo cambia todo al repetir la prueba.",
            "mates": "Probabilidad condicionada, teorema de Bayes, tablas de contingencia, porcentajes, diagramas de árbol.",
            "nivell": "Desde 3.º de ESO contando; Bayes, en 1.º de BTL · 15 minutos",
            "reptes": [
                ("Con un 1 % de enfermos, sensibilidad del 90 % y especificidad del 95 %, mira solo los positivos. ¿Qué parte está enferma de verdad?",
                 "De cada 1000 personas: 9 enfermos dan positivo y unos 50 sanos también. De 59 positivos, solo 9 están enfermos: un 15 %."),
                ("Repite la prueba a los positivos. ¿Qué parte de los que dan positivo dos veces está enferma?",
                 "De los 9 enfermos, unos 8 vuelven a dar positivo; de los 50 sanos, unos 2,5. Ahora es 8/10,5 ≈ 76 %, si los errores de las dos pruebas son independientes."),
                ("Sube los enfermos al 10 % con la misma prueba. ¿Qué parte de los positivos está enferma ahora?",
                 "De 1000 personas: 100 enfermos, de los que 90 dan positivo, y 900 sanos, de los que 45 dan positivo. 90/135 ≈ 67 %. La misma prueba vale mucho más donde la enfermedad es frecuente."),
            ],
            "vida": ["Por eso los cribados masivos de enfermedades raras siempre se confirman con una segunda prueba distinta antes de dar un diagnóstico.",
                     "El mismo error aparece en los juicios (la «falacia del fiscal»), en los filtros de spam y en los sistemas que detectan fraudes o reconocen caras: un sistema muy fiable que busca algo muy raro da muchas falsas alarmas."],
        },
        "ca": {
            "que": "Una prova mèdica que encerta el 90 % de les vegades dona positiu. Quina probabilitat hi ha d'estar malalt? Moltes vegades, força menys del que sembla. Aquí es veu comptant persones.",
            "descobriras": "Per què en les malalties rares la majoria dels positius són falsos, i com canvia tot en repetir la prova.",
            "mates": "Probabilitat condicionada, teorema de Bayes, taules de contingència, percentatges, diagrames d'arbre.",
            "nivell": "Des de 3r d'ESO comptant; Bayes, a 1r de BTL · 15 minuts",
            "reptes": [
                ("Amb un 1 % de malalts, sensibilitat del 90 % i especificitat del 95 %, mira només els positius. Quina part està malalta de veritat?",
                 "De cada 1000 persones: 9 malalts donen positiu i uns 50 sans també. De 59 positius, només 9 estan malalts: un 15 %."),
                ("Repeteix la prova als positius. Quina part dels que donen positiu dues vegades està malalta?",
                 "Dels 9 malalts, uns 8 tornen a donar positiu; dels 50 sans, uns 2,5. Ara és 8/10,5 ≈ 76 %, si els errors de les dues proves són independents."),
                ("Puja els malalts al 10 % amb la mateixa prova. Quina part dels positius està malalta ara?",
                 "De 1000 persones: 100 malalts, dels quals 90 donen positiu, i 900 sans, dels quals 45 donen positiu. 90/135 ≈ 67 %. La mateixa prova val molt més on la malaltia és freqüent."),
            ],
            "vida": ["Per això els cribratges massius de malalties rares sempre es confirmen amb una segona prova diferent abans de donar un diagnòstic.",
                     "El mateix error apareix en els judicis (la «fal·làcia del fiscal»), en els filtres de correu brossa i en els sistemes que detecten fraus o reconeixen cares: un sistema molt fiable que busca una cosa molt rara dona moltes falses alarmes."],
        },
        "en": {
            "que": "A medical test that is right 90 % of the time comes back positive. What's the probability you're ill? Often a lot less than it seems. Here you can see it by counting people.",
            "descobriras": "Why most positives are false for rare diseases, and how everything changes when the test is repeated.",
            "mates": "Conditional probability, Bayes' theorem, two-way tables, percentages, tree diagrams.",
            "nivell": "From 3rd ESO by counting; Bayes, in 1st BTL · 15 minutes",
            "reptes": [
                ("With 1 % ill, sensitivity 90 % and specificity 95 %, show only the positives. What fraction are really ill?",
                 "Out of 1000 people: 9 ill people test positive and so do about 50 healthy ones. Of 59 positives, only 9 are ill: 15 %."),
                ("Repeat the test on the positives. What fraction of those who test positive twice are ill?",
                 "Of the 9 ill people, about 8 test positive again; of the 50 healthy ones, about 2.5. Now it's 8/10.5 ≈ 76 %, provided the two tests' errors are independent."),
                ("Raise the ill to 10 % with the same test. What fraction of the positives are ill now?",
                 "Out of 1000 people: 100 ill, of whom 90 test positive, and 900 healthy, of whom 45 test positive. 90/135 ≈ 67 %. The same test is worth far more where the disease is common."),
            ],
            "vida": ["That's why mass screening for rare diseases is always confirmed with a second, different test before a diagnosis is given.",
                     "The same mistake turns up in court cases (the «prosecutor's fallacy»), spam filters and systems that detect fraud or recognise faces: a very reliable system looking for something very rare raises lots of false alarms."],
        },
    },
    "cromos": {
        "es": {
            "que": "¿Cuántos sobres hay que comprar para llenar un álbum? Al principio casi todos los cromos son nuevos; al final, casi todos salen repetidos. Llénalo tú o simula mil álbumes de golpe.",
            "descobriras": "Por qué los últimos cromos cuestan tanto, cuántos hacen falta de media y cuánto ayuda cambiar los repetidos.",
            "mates": "Probabilidad, esperanza, suma de fracciones, serie armónica, logaritmo neperiano, simulación.",
            "nivell": "Desde 2.º de ESO; la esperanza, en BTL · 10 minutos",
            "reptes": [
                ("Con un álbum de 50 cromos, cuando ya tienes 49, ¿cuántos cromos tendrás que comprar de media para conseguir el último?",
                 "50: cada cromo tiene una probabilidad de 1/50 de ser el que falta, así que de media se necesitan 50 intentos (10 sobres)."),
                ("Pulsa «Simular 1000 álbumes» con 50 cromos. ¿Cuántos cromos cuesta de media llenarlo? ¿Cuántos sobres?",
                 "Unos 225 cromos: 50 · (1 + 1/2 + … + 1/50) ≈ 225, es decir, unos 45 sobres. Más de cuatro veces el tamaño del álbum."),
                ("¿Qué cuesta más, la primera mitad del álbum o la segunda?",
                 "La segunda, con mucha diferencia: los primeros 25 cromos cuestan unos 34 y los 25 últimos, unos 191. Es lo que pasa cuando cada éxito hace más difícil el siguiente."),
            ],
            "vida": ["Las colecciones de juguetes en huevos sorpresa, los sobres de cartas o las «cajas de botín» de los videojuegos se basan en esta cuenta: los últimos premios hacen gastar mucho más.",
                     "Los informáticos usan el mismo cálculo para saber cuántas pruebas al azar hacen falta para probar todos los casos de un programa, o cuántas personas hay que encuestar para encontrar todas las respuestas posibles."],
        },
        "ca": {
            "que": "Quants sobres cal comprar per omplir un àlbum? Al principi gairebé tots els cromos són nous; al final, gairebé tots surten repetits. Omple'l tu o simula mil àlbums de cop.",
            "descobriras": "Per què els últims cromos costen tant, quants en calen de mitjana i quant ajuda canviar els repetits.",
            "mates": "Probabilitat, esperança, suma de fraccions, sèrie harmònica, logaritme neperià, simulació.",
            "nivell": "Des de 2n d'ESO; l'esperança, a BTL · 10 minuts",
            "reptes": [
                ("Amb un àlbum de 50 cromos, quan ja en tens 49, quants cromos hauràs de comprar de mitjana per aconseguir l'últim?",
                 "50: cada cromo té una probabilitat d'1/50 de ser el que falta, així que de mitjana calen 50 intents (10 sobres)."),
                ("Prem «Simula 1000 àlbums» amb 50 cromos. Quants cromos costa de mitjana omplir-lo? Quants sobres?",
                 "Uns 225 cromos: 50 · (1 + 1/2 + … + 1/50) ≈ 225, és a dir, uns 45 sobres. Més de quatre vegades la mida de l'àlbum."),
                ("Què costa més, la primera meitat de l'àlbum o la segona?",
                 "La segona, amb molta diferència: els primers 25 cromos en costen uns 34 i els 25 últims, uns 191. És el que passa quan cada èxit fa més difícil el següent."),
            ],
            "vida": ["Les col·leccions de joguines en ous sorpresa, els sobres de cartes o les «caixes de botí» dels videojocs es basen en aquest compte: els últims premis fan gastar molt més.",
                     "Els informàtics fan servir el mateix càlcul per saber quantes proves a l'atzar calen per provar tots els casos d'un programa, o quantes persones s'han d'enquestar per trobar totes les respostes possibles."],
        },
        "en": {
            "que": "How many packs do you need to buy to fill an album? At first almost every sticker is new; at the end, almost all are duplicates. Fill it yourself or simulate a thousand albums at once.",
            "descobriras": "Why the last stickers cost so much, how many you need on average and how much swapping duplicates helps.",
            "mates": "Probability, expected value, adding fractions, the harmonic series, the natural logarithm, simulation.",
            "nivell": "From 2nd ESO; expected value, in BTL · 10 minutes",
            "reptes": [
                ("With a 50-sticker album, when you already have 49, how many stickers will you need to buy on average to get the last one?",
                 "50: each sticker has probability 1/50 of being the missing one, so on average it takes 50 tries (10 packs)."),
                ("Press «Simulate 1000 albums» with 50 stickers. How many stickers does it take on average to fill it? How many packs?",
                 "About 225 stickers: 50 · (1 + 1/2 + … + 1/50) ≈ 225, that is, about 45 packs. More than four times the size of the album."),
                ("Which costs more, the first half of the album or the second?",
                 "The second, by far: the first 25 stickers cost about 34 and the last 25, about 191. That's what happens when each success makes the next one harder."),
            ],
            "vida": ["Toy collections in surprise eggs, packs of trading cards and video-game «loot boxes» rely on this calculation: the last prizes make people spend much more.",
                     "Computer scientists use the same calculation to work out how many random tests are needed to try every case of a program, or how many people to survey to find every possible answer."],
        },
    },
    "votaciones": {
        "es": {
            "que": "Con los mismos votos, distintos métodos de reparto dan distintos parlamentos. Y con tres opciones o más, puede que no exista un ganador que la mayoría prefiera a todos los demás.",
            "descobriras": "Cómo funcionan D'Hondt, Sainte-Laguë y los restos mayores, por qué ninguno es perfecto y qué es la paradoja de Condorcet.",
            "mates": "Proporcionalidad, divisiones y cocientes, redondeo, porcentajes, ordenaciones y lógica.",
            "nivell": "Desde 2.º de ESO · 15 minutos",
            "reptes": [
                ("Reparte a mano 5 escaños entre tres partidos con 8000, 5000 y 2000 votos, primero con D'Hondt y luego con Sainte-Laguë.",
                 "D'Hondt (divide entre 1, 2, 3…): los 5 cocientes mayores son 8000, 5000, 4000, 2667 y 2500, así que 3, 2 y 0. Sainte-Laguë (entre 1, 3, 5…): 8000, 5000, 2667, 2000 y 1667, así que 2, 2 y 1. El partido pequeño solo entra con Sainte-Laguë."),
                ("En «Condorcet», elige «Ciclo». ¿Quién gana cada duelo? ¿Hay un ganador?",
                 "Cada opción gana a una y pierde con otra: la mayoría prefiere X a Y, Y a Z y Z a X, aunque cada votante por separado sea coherente. No hay ganador de Condorcet."),
                ("Pon un umbral del 5 % y haz que un partido tenga el 4 %. ¿Adónde van sus votos?",
                 "Se quedan sin escaño y sus votos no cuentan para el reparto: los escaños se reparten entre los demás, que salen ganando. Un umbral alto deja a mucha gente sin representación."),
            ],
            "vida": ["El Congreso se reparte con D'Hondt provincia a provincia, el Parlamento Europeo se elige en España en circunscripción única y Alemania usa Sainte-Laguë: el método escogido puede cambiar mayorías.",
                     "Los repartos proporcionales aparecen también en el día a día: repartir horas de clase entre grupos, plazas entre centros o premios entre participantes."],
        },
        "ca": {
            "que": "Amb els mateixos vots, mètodes de repartiment diferents donen parlaments diferents. I amb tres opcions o més, pot ser que no existeixi un guanyador que la majoria prefereixi a tots els altres.",
            "descobriras": "Com funcionen D'Hondt, Sainte-Laguë i les restes més grans, per què cap no és perfecte i què és la paradoxa de Condorcet.",
            "mates": "Proporcionalitat, divisions i quocients, arrodoniment, percentatges, ordenacions i lògica.",
            "nivell": "Des de 2n d'ESO · 15 minuts",
            "reptes": [
                ("Reparteix a mà 5 escons entre tres partits amb 8000, 5000 i 2000 vots, primer amb D'Hondt i després amb Sainte-Laguë.",
                 "D'Hondt (divideix entre 1, 2, 3…): els 5 quocients més grans són 8000, 5000, 4000, 2667 i 2500, així que 3, 2 i 0. Sainte-Laguë (entre 1, 3, 5…): 8000, 5000, 2667, 2000 i 1667, així que 2, 2 i 1. El partit petit només entra amb Sainte-Laguë."),
                ("A «Condorcet», tria «Cicle». Qui guanya cada duel? Hi ha un guanyador?",
                 "Cada opció en guanya una i perd amb una altra: la majoria prefereix X a Y, Y a Z i Z a X, encara que cada votant per separat sigui coherent. No hi ha guanyador de Condorcet."),
                ("Posa un llindar del 5 % i fes que un partit tingui el 4 %. On van els seus vots?",
                 "Es queden sense escó i els seus vots no compten per al repartiment: els escons es reparteixen entre els altres, que hi surten guanyant. Un llindar alt deixa molta gent sense representació."),
            ],
            "vida": ["El Congrés es reparteix amb D'Hondt província a província, el Parlament Europeu s'escull a Espanya en circumscripció única i Alemanya fa servir Sainte-Laguë: el mètode triat pot canviar majories.",
                     "Els repartiments proporcionals apareixen també en el dia a dia: repartir hores de classe entre grups, places entre centres o premis entre participants."],
        },
        "en": {
            "que": "With the same votes, different ways of sharing out seats give different parliaments. And with three or more options, there may be no winner that a majority prefers to all the others.",
            "descobriras": "How D'Hondt, Sainte-Laguë and largest remainder work, why none is perfect and what Condorcet's paradox is.",
            "mates": "Proportion, division and quotients, rounding, percentages, rankings and logic.",
            "nivell": "From 2nd ESO · 15 minutes",
            "reptes": [
                ("By hand, share 5 seats between three parties with 8000, 5000 and 2000 votes, first with D'Hondt and then with Sainte-Laguë.",
                 "D'Hondt (divide by 1, 2, 3…): the 5 largest quotients are 8000, 5000, 4000, 2667 and 2500, so 3, 2 and 0. Sainte-Laguë (by 1, 3, 5…): 8000, 5000, 2667, 2000 and 1667, so 2, 2 and 1. The small party only gets in with Sainte-Laguë."),
                ("In «Condorcet», choose «Cycle». Who wins each head-to-head? Is there a winner?",
                 "Each option beats one and loses to another: the majority prefers X to Y, Y to Z and Z to X, even though each voter on their own is consistent. There is no Condorcet winner."),
                ("Set a 5 % threshold and give one party 4 %. Where do its votes go?",
                 "It gets no seats and its votes don't count in the share-out: the seats go to the others, who gain from it. A high threshold leaves many people unrepresented."),
            ],
            "vida": ["Spain's Congress is allocated with D'Hondt province by province, while Germany uses Sainte-Laguë: the method chosen can change who has a majority.",
                     "Proportional sharing turns up in everyday life too: dividing teaching hours between groups, places between schools or prizes between participants."],
        },
    },
    "criptografia": {
        "es": {
            "que": "El cifrado de Julio César: cada letra se cambia por la que va unas posiciones más adelante. Cifra tus propios mensajes y descifra uno secreto sin saber la clave, contando letras.",
            "descobriras": "Cómo funciona un cifrado por desplazamiento, por qué es tan fácil de romper y qué es el análisis de frecuencias.",
            "mates": "Aritmética modular, frecuencias y porcentajes, diagramas de barras, combinatoria.",
            "nivell": "Desde 1.º de ESO; la aritmética modular, desde 3.º · 15 minutos",
            "reptes": [
                ("Cifra «MATEMATICAS» con clave 3. Luego descifra el resultado con clave 3.",
                 "Sale «PDWHPDWLFDV»: la M pasa a P, la A a D, la T a W… Descifrar es retroceder 3, y se vuelve a MATEMATICAS."),
                ("¿Cuántas claves distintas tiene el cifrado César? ¿Qué pasa con la clave 26?",
                 "Solo 25 que cambien algo: la clave 26 da la vuelta entera al alfabeto y deja el mensaje igual, como la 0. Probarlas todas lleva un minuto."),
                ("En «Un mensaje secreto», busca la letra que más se repite. Si fuera la E, ¿qué clave tendría?",
                 "Si la letra más frecuente del mensaje es, por ejemplo, la H, la clave sería 3 (de E a H hay 3 posiciones). Si no tiene sentido, prueba que la más frecuente sea la A. Así se rompe sin probar todas."),
            ],
            "vida": ["Cada vez que se entra en una web con «https», se paga con el móvil o se manda un mensaje por WhatsApp, se usa criptografía, mucho más fuerte que la de César pero con la misma idea de clave.",
                     "El análisis de frecuencias se usó para romper cifrados durante siglos; los descifradores de Bletchley Park, en la Segunda Guerra Mundial, combinaban ideas parecidas con las primeras máquinas de calcular."],
        },
        "ca": {
            "que": "El xifratge de Juli Cèsar: cada lletra es canvia per la que va unes posicions més endavant. Xifra els teus propis missatges i desxifra'n un de secret sense saber la clau, comptant lletres.",
            "descobriras": "Com funciona un xifratge per desplaçament, per què és tan fàcil de trencar i què és l'anàlisi de freqüències.",
            "mates": "Aritmètica modular, freqüències i percentatges, diagrames de barres, combinatòria.",
            "nivell": "Des de 1r d'ESO; l'aritmètica modular, des de 3r · 15 minuts",
            "reptes": [
                ("Xifra «MATEMATIQUES» amb clau 3. Després desxifra el resultat amb clau 3.",
                 "Surt «PDWHPDWLTXHV»: la M passa a P, la A a D, la T a W… Desxifrar és retrocedir 3, i es torna a MATEMATIQUES."),
                ("Quantes claus diferents té el xifratge Cèsar? Què passa amb la clau 26?",
                 "Només 25 que canviïn alguna cosa: la clau 26 fa la volta sencera a l'alfabet i deixa el missatge igual, com la 0. Provar-les totes porta un minut."),
                ("A «Un missatge secret», busca la lletra que més es repeteix. Si fos la E, quina clau tindria?",
                 "Si la lletra més freqüent del missatge és, per exemple, la H, la clau seria 3 (de E a H hi ha 3 posicions). Si no té sentit, prova que la més freqüent sigui la A. Així es trenca sense provar-les totes."),
            ],
            "vida": ["Cada vegada que s'entra en una web amb «https», es paga amb el mòbil o s'envia un missatge per WhatsApp, es fa servir criptografia, molt més forta que la de Cèsar però amb la mateixa idea de clau.",
                     "L'anàlisi de freqüències es va fer servir per trencar xifratges durant segles; els desxifradors de Bletchley Park, a la Segona Guerra Mundial, combinaven idees semblants amb les primeres màquines de calcular."],
        },
        "en": {
            "que": "Julius Caesar's cipher: each letter is replaced by the one a few places further on. Encrypt your own messages and crack a secret one without knowing the key, by counting letters.",
            "descobriras": "How a shift cipher works, why it's so easy to break and what frequency analysis is.",
            "mates": "Modular arithmetic, frequencies and percentages, bar charts, combinatorics.",
            "nivell": "From 1st ESO; modular arithmetic, from 3rd · 15 minutes",
            "reptes": [
                ("Encrypt «MATHEMATICS» with key 3. Then decrypt the result with key 3.",
                 "You get «PDWKHPDWLFV»: M becomes P, A becomes D, T becomes W… Decrypting means going back 3, and you're back to MATHEMATICS."),
                ("How many different keys does the Caesar cipher have? What happens with key 26?",
                 "Only 25 that change anything: key 26 goes all the way round the alphabet and leaves the message unchanged, like 0. Trying them all takes a minute."),
                ("In «A secret message», find the letter that appears most. If it were E, what would the key be?",
                 "If the most frequent letter in the message is, say, H, the key would be 3 (from E to H is 3 places). If that makes no sense, try the most frequent being T or A. That way you break it without trying every key."),
            ],
            "vida": ["Every time you open a website with «https», pay with your phone or send a WhatsApp message, cryptography is at work: far stronger than Caesar's, but with the same idea of a key.",
                     "Frequency analysis was used to break ciphers for centuries; the codebreakers at Bletchley Park in the Second World War combined similar ideas with the first calculating machines."],
        },
    },
    "rsa": {
        "es": {
            "que": "El sistema que protege internet, con números pequeños: dos primos multiplicados forman una clave que todo el mundo puede usar para cifrar, pero solo quien conoce los primos puede descifrar.",
            "descobriras": "Cómo se puede cifrar con una clave pública, por qué funciona y por qué romperla equivale a factorizar un número enorme.",
            "mates": "Números primos, máximo común divisor, aritmética modular, potencias, inversos modulares.",
            "nivell": "Desde 4.º de ESO; la demostración, en BTL · 20 minutos",
            "reptes": [
                ("Con p = 61 y q = 53, calcula n y φ(n). ¿Qué e elige la aplicación y por qué no puede ser 3 ni 5?",
                 "n = 3233 y φ(n) = 60 · 52 = 3120. e tiene que no compartir divisores con 3120 = 2⁴ · 3 · 5 · 13, así que 3 y 5 no valen: el primer impar que sirve es 7."),
                ("Comprueba que d = 1783 es la clave privada para e = 7.",
                 "7 · 1783 = 12 481 = 4 · 3120 + 1, así que 7 · 1783 ≡ 1 (mod 3120). Es el inverso de 7 módulo φ(n)."),
                ("Pulsa «Factorizar» con el número de la aplicación y luego «Probar con uno más grande». ¿Cuánto tarda cada uno?",
                 "El pequeño, al instante. El grande (999983 · 999979, de 12 cifras) también, porque un ordenador prueba millones de divisores por segundo. Pero cada cifra más multiplica el trabajo: con 600 cifras no basta ni todo el tiempo del universo."),
            ],
            "vida": ["RSA y sus parientes protegen el «https» de las webs, las firmas digitales de los documentos de la Administración y las actualizaciones de los móviles.",
                     "Como un ordenador cuántico grande podría romperlo, desde 2024 hay estándares nuevos de criptografía «postcuántica» que ya empiezan a usarse."],
        },
        "ca": {
            "que": "El sistema que protegeix internet, amb nombres petits: dos primers multiplicats formen una clau que tothom pot fer servir per xifrar, però només qui coneix els primers pot desxifrar.",
            "descobriras": "Com es pot xifrar amb una clau pública, per què funciona i per què trencar-la equival a factoritzar un nombre enorme.",
            "mates": "Nombres primers, màxim comú divisor, aritmètica modular, potències, inversos modulars.",
            "nivell": "Des de 4t d'ESO; la demostració, a BTL · 20 minuts",
            "reptes": [
                ("Amb p = 61 i q = 53, calcula n i φ(n). Quina e tria l'aplicació i per què no pot ser 3 ni 5?",
                 "n = 3233 i φ(n) = 60 · 52 = 3120. e no ha de compartir divisors amb 3120 = 2⁴ · 3 · 5 · 13, així que 3 i 5 no valen: el primer senar que serveix és 7."),
                ("Comprova que d = 1783 és la clau privada per a e = 7.",
                 "7 · 1783 = 12 481 = 4 · 3120 + 1, així que 7 · 1783 ≡ 1 (mod 3120). És l'invers de 7 mòdul φ(n)."),
                ("Prem «Factoritza» amb el nombre de l'aplicació i després «Prova amb un de més gran». Quant triga cadascun?",
                 "El petit, a l'instant. El gran (999983 · 999979, de 12 xifres) també, perquè un ordinador prova milions de divisors per segon. Però cada xifra més multiplica la feina: amb 600 xifres no n'hi ha prou ni amb tot el temps de l'univers."),
            ],
            "vida": ["RSA i els seus parents protegeixen l'«https» de les webs, les signatures digitals dels documents de l'Administració i les actualitzacions dels mòbils.",
                     "Com que un ordinador quàntic gran el podria trencar, des del 2024 hi ha estàndards nous de criptografia «postquàntica» que ja es comencen a fer servir."],
        },
        "en": {
            "que": "The system that protects the internet, with small numbers: two primes multiplied together make a key that anyone can use to encrypt, but only someone who knows the primes can decrypt.",
            "descobriras": "How you can encrypt with a public key, why it works and why breaking it amounts to factorising a huge number.",
            "mates": "Prime numbers, greatest common divisor, modular arithmetic, powers, modular inverses.",
            "nivell": "From 4th ESO; the proof, in BTL · 20 minutes",
            "reptes": [
                ("With p = 61 and q = 53, work out n and φ(n). Which e does the app choose and why can't it be 3 or 5?",
                 "n = 3233 and φ(n) = 60 · 52 = 3120. e must share no factor with 3120 = 2⁴ · 3 · 5 · 13, so 3 and 5 are out: the first odd number that works is 7."),
                ("Check that d = 1783 is the private key for e = 7.",
                 "7 · 1783 = 12,481 = 4 · 3120 + 1, so 7 · 1783 ≡ 1 (mod 3120). It's the inverse of 7 modulo φ(n)."),
                ("Press «Factorise» with the app's number and then «Try a bigger one». How long does each take?",
                 "The small one, instantly. The big one (999983 · 999979, 12 digits) too, because a computer tries millions of divisors a second. But each extra digit multiplies the work: with 600 digits, not even the age of the universe would be enough."),
            ],
            "vida": ["RSA and its relatives protect websites' «https», digital signatures on official documents and phone updates.",
                     "Because a large quantum computer could break it, new «post-quantum» cryptography standards were published in 2024 and are starting to be used."],
        },
    },
    "digitos-control": {
        "es": {
            "que": "La letra del DNI, la última cifra del ISBN de un libro y los dos números del IBAN de una cuenta no son información: son un control. Sirven para detectar si alguien se ha equivocado al escribir el número.",
            "descobriras": "Cómo se calcula cada dígito de control, qué errores detecta y por qué se eligen números como 23, 10 u 97.",
            "mates": "División entera y resto, aritmética modular, sumas con pesos, números primos.",
            "nivell": "Desde 1.º de ESO; la aritmética modular, desde 3.º · 15 minutos",
            "reptes": [
                ("Calcula la letra del DNI 12345678. Pista: divide entre 23 y busca el resto en la tabla TRWAGMYFPDXBNJZSQVHLCKE (empezando a contar en 0).",
                 "12345678 = 23 · 536768 + 14. La posición 14 de la tabla es la Z: 12345678Z."),
                ("El ISBN 978-0-306-40615-? tiene la última cifra borrada. Calcúlala con los pesos 1, 3, 1, 3…",
                 "9·1 + 7·3 + 8·1 + 0·3 + 3·1 + 0·3 + 6·1 + 4·3 + 0·1 + 6·3 + 1·1 + 5·3 = 93. Para llegar al siguiente múltiplo de 10 faltan 7: el ISBN es 978-0-306-40615-7."),
                ("Con un ISBN, pulsa «Intercambiar dos seguidas» varias veces. ¿Lo detecta siempre?",
                 "Casi siempre, pero no cuando las dos cifras se diferencian en 5 (como un 2 y un 7): cambiar a y b de sitio cambia la suma en 2(a − b), que es múltiplo de 10 si a − b = ±5. El IBAN, con el resto entre 97, sí lo detecta siempre."),
            ],
            "vida": ["Las cajas del supermercado, los bancos y las bibliotecas comprueban estos dígitos en cada lectura: si no cuadran, piden repetir antes de cobrar o de transferir dinero a quien no toca.",
                     "Los códigos QR, los CD y los mensajes de las sondas espaciales van más allá: llevan códigos que no solo detectan errores, también los corrigen."],
        },
        "ca": {
            "que": "La lletra del DNI, l'última xifra de l'ISBN d'un llibre i els dos nombres de l'IBAN d'un compte no són informació: són un control. Serveixen per detectar si algú s'ha equivocat en escriure el número.",
            "descobriras": "Com es calcula cada dígit de control, quins errors detecta i per què es trien nombres com 23, 10 o 97.",
            "mates": "Divisió entera i residu, aritmètica modular, sumes amb pesos, nombres primers.",
            "nivell": "Des de 1r d'ESO; l'aritmètica modular, des de 3r · 15 minuts",
            "reptes": [
                ("Calcula la lletra del DNI 12345678. Pista: divideix entre 23 i busca el residu a la taula TRWAGMYFPDXBNJZSQVHLCKE (començant a comptar a 0).",
                 "12345678 = 23 · 536768 + 14. La posició 14 de la taula és la Z: 12345678Z."),
                ("L'ISBN 978-0-306-40615-? té l'última xifra esborrada. Calcula-la amb els pesos 1, 3, 1, 3…",
                 "9·1 + 7·3 + 8·1 + 0·3 + 3·1 + 0·3 + 6·1 + 4·3 + 0·1 + 6·3 + 1·1 + 5·3 = 93. Per arribar al múltiple de 10 següent en falten 7: l'ISBN és 978-0-306-40615-7."),
                ("Amb un ISBN, prem «Intercanvia'n dues de seguides» diverses vegades. Ho detecta sempre?",
                 "Gairebé sempre, però no quan les dues xifres es diferencien en 5 (com un 2 i un 7): canviar a i b de lloc canvia la suma en 2(a − b), que és múltiple de 10 si a − b = ±5. L'IBAN, amb el residu entre 97, sí que ho detecta sempre."),
            ],
            "vida": ["Les caixes del supermercat, els bancs i les biblioteques comproven aquests dígits a cada lectura: si no quadren, demanen repetir abans de cobrar o de transferir diners a qui no toca.",
                     "Els codis QR, els CD i els missatges de les sondes espacials van més enllà: porten codis que no només detecten errors, també els corregeixen."],
        },
        "en": {
            "que": "The letter on a Spanish ID number, the last digit of a book's ISBN and the two digits in an IBAN aren't information: they're a check. They're there to catch mistakes when the number is typed.",
            "descobriras": "How each check digit is computed, which mistakes it catches and why numbers like 23, 10 or 97 are chosen.",
            "mates": "Integer division and remainders, modular arithmetic, weighted sums, prime numbers.",
            "nivell": "From 1st ESO; modular arithmetic, from 3rd · 15 minutes",
            "reptes": [
                ("Work out the letter for ID number 12345678. Hint: divide by 23 and look up the remainder in the table TRWAGMYFPDXBNJZSQVHLCKE (counting from 0).",
                 "12345678 = 23 · 536768 + 14. Position 14 in the table is Z: 12345678Z."),
                ("ISBN 978-0-306-40615-? has its last digit missing. Work it out with weights 1, 3, 1, 3…",
                 "9·1 + 7·3 + 8·1 + 0·3 + 3·1 + 0·3 + 6·1 + 4·3 + 0·1 + 6·3 + 1·1 + 5·3 = 93. To reach the next multiple of 10 you need 7: the ISBN is 978-0-306-40615-7."),
                ("With an ISBN, press «Swap two neighbours» several times. Does it always catch it?",
                 "Almost always, but not when the two digits differ by 5 (like a 2 and a 7): swapping a and b changes the sum by 2(a − b), which is a multiple of 10 if a − b = ±5. The IBAN, using the remainder on division by 97, always catches it."),
            ],
            "vida": ["Supermarket tills, banks and libraries check these digits on every scan: if they don't match, they ask you to try again before charging you or sending money to the wrong person.",
                     "QR codes, CDs and messages from space probes go further: they carry codes that not only detect errors but correct them."],
        },
    },
    "red-neuronal": {
        "es": {
            "que": "La red neuronal más pequeña posible, aprendiendo delante de ti a separar puntos de dos colores. El fondo muestra lo que la red cree en cada zona y cómo va cambiando mientras aprende.",
            "descobriras": "Qué hace por dentro una red neuronal, qué significa «entrenar» y por qué hace falta más de una neurona para algunos problemas.",
            "mates": "Funciones, rectas y semiplanos, sumas con pesos, derivadas, optimización.",
            "nivell": "Desde 3.º de ESO; el gradiente, en 2.º de BTL · 15 minutos",
            "reptes": [
                ("Elige «Recta» con «Ninguna (1 neurona)» y entrena. ¿Qué forma tiene la frontera entre colores?",
                 "Una recta. Una sola neurona calcula w₁x + w₂y + b y mira si es positivo o negativo: eso divide el plano en dos semiplanos. Con datos separables por una recta, aprende sin problemas."),
                ("Ahora «XOR» con una sola neurona. ¿Lo consigue? ¿Y con 2 neuronas ocultas?",
                 "Con una no: en el XOR las esquinas opuestas tienen el mismo color, y ninguna recta las separa. Con 2 ocultas sí (aunque a veces se atasca y hay que empezar de nuevo): cada una traza una recta y la última las combina."),
                ("Con «Círculo», compara 2 y 8 neuronas ocultas. ¿Cuál dibuja mejor la frontera?",
                 "Con 8, la frontera se cierra y se parece a un círculo. Con 2 solo hay dos rectas que combinar y no se puede encerrar una zona. Más neuronas, fronteras más complicadas (y más riesgo de aprenderse los datos de memoria)."),
            ],
            "vida": ["Las mismas ideas, a una escala enorme, están detrás del reconocimiento de voz del móvil, de los traductores automáticos, de los coches que reconocen señales y de los asistentes de inteligencia artificial.",
                     "En medicina se usan redes entrenadas con miles de imágenes para ayudar a detectar tumores en radiografías, siempre con un especialista que revisa el resultado."],
        },
        "ca": {
            "que": "La xarxa neuronal més petita possible, aprenent davant teu a separar punts de dos colors. El fons mostra el que la xarxa creu a cada zona i com va canviant mentre aprèn.",
            "descobriras": "Què fa per dins una xarxa neuronal, què vol dir «entrenar» i per què cal més d'una neurona per a alguns problemes.",
            "mates": "Funcions, rectes i semiplans, sumes amb pesos, derivades, optimització.",
            "nivell": "Des de 3r d'ESO; el gradient, a 2n de BTL · 15 minuts",
            "reptes": [
                ("Tria «Recta» amb «Cap (1 neurona)» i entrena. Quina forma té la frontera entre colors?",
                 "Una recta. Una sola neurona calcula w₁x + w₂y + b i mira si és positiu o negatiu: això divideix el pla en dos semiplans. Amb dades separables per una recta, aprèn sense problemes."),
                ("Ara «XOR» amb una sola neurona. Ho aconsegueix? I amb 2 neurones ocultes?",
                 "Amb una no: al XOR les cantonades oposades tenen el mateix color, i cap recta no les separa. Amb 2 d'ocultes sí (tot i que de vegades s'encalla i cal tornar a començar): cadascuna traça una recta i l'última les combina."),
                ("Amb «Cercle», compara 2 i 8 neurones ocultes. Quina dibuixa millor la frontera?",
                 "Amb 8, la frontera es tanca i s'assembla a un cercle. Amb 2 només hi ha dues rectes per combinar i no es pot tancar una zona. Més neurones, fronteres més complicades (i més risc d'aprendre's les dades de memòria)."),
            ],
            "vida": ["Les mateixes idees, a una escala enorme, són darrere del reconeixement de veu del mòbil, dels traductors automàtics, dels cotxes que reconeixen senyals i dels assistents d'intel·ligència artificial.",
                     "En medicina es fan servir xarxes entrenades amb milers d'imatges per ajudar a detectar tumors en radiografies, sempre amb un especialista que revisa el resultat."],
        },
        "en": {
            "que": "The smallest possible neural network, learning in front of you to separate points of two colours. The background shows what the network believes in each region and how that changes as it learns.",
            "descobriras": "What a neural network does inside, what «training» means and why some problems need more than one neuron.",
            "mates": "Functions, lines and half-planes, weighted sums, derivatives, optimisation.",
            "nivell": "From 3rd ESO; the gradient, in 2nd BTL · 15 minutes",
            "reptes": [
                ("Choose «Line» with «None (1 neuron)» and train. What shape is the boundary between the colours?",
                 "A straight line. A single neuron computes w₁x + w₂y + b and checks whether it's positive or negative: that splits the plane into two half-planes. With data that a line can separate, it learns easily."),
                ("Now «XOR» with a single neuron. Does it manage? And with 2 hidden neurons?",
                 "With one, no: in XOR opposite corners have the same colour, and no line separates them. With 2 hidden ones, yes (though it sometimes gets stuck and you need to start again): each draws a line and the last one combines them."),
                ("With «Circle», compare 2 and 8 hidden neurons. Which draws the boundary better?",
                 "With 8 the boundary closes up and looks like a circle. With 2 there are only two lines to combine and you can't enclose a region. More neurons, more complicated boundaries (and more risk of learning the data by heart)."),
            ],
            "vida": ["The same ideas, on a huge scale, are behind phone voice recognition, machine translation, cars that recognise road signs and AI assistants.",
                     "In medicine, networks trained on thousands of images help spot tumours in X-rays, always with a specialist checking the result."],
        },
    },
}

FONS = {
    "galton": {
        "es": r"""
      <h3>La binomial</h3>
      <p>Una bola que atraviesa \(n\) filas da \(n\) saltos independientes, cada uno a la derecha con probabilidad \(p\). La casilla final \(X\) es el número de saltos a la derecha. Cada camino concreto con \(k\) saltos a la derecha tiene probabilidad \(p^k(1-p)^{n-k}\), y hay \(\binom nk\) caminos así: \[P(X = k) = \binom nk p^k (1 - p)^{n-k}.\]</p>
      <h3>Media y varianza</h3>
      <p>Escribe \(X = X_1 + \cdots + X_n\), donde \(X_i\) vale 1 si en la fila \(i\) va a la derecha. Cada \(X_i\) tiene media \(p\) y varianza \(p(1 - p)\). Como la media de una suma es la suma de medias, y con variables independientes pasa lo mismo con las varianzas, \[E[X] = np,\qquad \operatorname{Var}(X) = np(1 - p).\]</p>
      <h3>De la binomial a la normal</h3>
      <p>El teorema de De Moivre-Laplace (1733) dice que, para \(n\) grande, \[P(X \le k) \approx \Phi\!\left(\frac{k + 0{,}5 - np}{\sqrt{np(1 - p)}}\right),\] donde \(\Phi\) es la función de distribución de la normal estándar y el 0,5 es la corrección por continuidad. Es el caso más sencillo del teorema central del límite: la suma de muchas variables independientes, sean como sean, se parece a una normal. La regla práctica para usarla es \(np \ge 5\) y \(n(1 - p) \ge 5\).</p>
      <h3>La ley de los grandes números</h3>
      <p>La proporción de bolas en cada casilla se acerca a su probabilidad cuando se sueltan muchas. Si se sueltan \(N\) bolas, el número que cae en la casilla \(k\) es otra binomial, de parámetros \(N\) y \(P(X = k)\), con desviación relativa del orden de \(1/\sqrt N\): con 1000 bolas, las barras se separan de la curva un 3 % o así.</p>
""",
        "ca": r"""
      <h3>La binomial</h3>
      <p>Una bola que travessa \(n\) files fa \(n\) salts independents, cadascun cap a la dreta amb probabilitat \(p\). La casella final \(X\) és el nombre de salts cap a la dreta. Cada camí concret amb \(k\) salts cap a la dreta té probabilitat \(p^k(1-p)^{n-k}\), i hi ha \(\binom nk\) camins així: \[P(X = k) = \binom nk p^k (1 - p)^{n-k}.\]</p>
      <h3>Mitjana i variància</h3>
      <p>Escriu \(X = X_1 + \cdots + X_n\), on \(X_i\) val 1 si a la fila \(i\) va cap a la dreta. Cada \(X_i\) té mitjana \(p\) i variància \(p(1 - p)\). Com que la mitjana d'una suma és la suma de mitjanes, i amb variables independents passa el mateix amb les variàncies, \[E[X] = np,\qquad \operatorname{Var}(X) = np(1 - p).\]</p>
      <h3>De la binomial a la normal</h3>
      <p>El teorema de De Moivre-Laplace (1733) diu que, per a \(n\) gran, \[P(X \le k) \approx \Phi\!\left(\frac{k + 0{,}5 - np}{\sqrt{np(1 - p)}}\right),\] on \(\Phi\) és la funció de distribució de la normal estàndard i el 0,5 és la correcció per continuïtat. És el cas més senzill del teorema central del límit: la suma de moltes variables independents, siguin com siguin, s'assembla a una normal. La regla pràctica per fer-la servir és \(np \ge 5\) i \(n(1 - p) \ge 5\).</p>
      <h3>La llei dels grans nombres</h3>
      <p>La proporció de boles a cada casella s'acosta a la seva probabilitat quan se'n deixen anar moltes. Si se'n deixen anar \(N\), el nombre que cau a la casella \(k\) és una altra binomial, de paràmetres \(N\) i \(P(X = k)\), amb desviació relativa de l'ordre d'\(1/\sqrt N\): amb 1000 boles, les barres se separen de la corba un 3 % o així.</p>
""",
        "en": r"""
      <h3>The binomial</h3>
      <p>A ball passing through \(n\) rows makes \(n\) independent jumps, each to the right with probability \(p\). The final slot \(X\) is the number of jumps to the right. Each particular path with \(k\) right jumps has probability \(p^k(1-p)^{n-k}\), and there are \(\binom nk\) such paths: \[P(X = k) = \binom nk p^k (1 - p)^{n-k}.\]</p>
      <h3>Mean and variance</h3>
      <p>Write \(X = X_1 + \cdots + X_n\), where \(X_i\) is 1 if the ball goes right in row \(i\). Each \(X_i\) has mean \(p\) and variance \(p(1 - p)\). Since the mean of a sum is the sum of the means, and for independent variables the same holds for variances, \[E[X] = np,\qquad \operatorname{Var}(X) = np(1 - p).\]</p>
      <h3>From binomial to normal</h3>
      <p>The De Moivre-Laplace theorem (1733) says that for large \(n\), \[P(X \le k) \approx \Phi\!\left(\frac{k + 0.5 - np}{\sqrt{np(1 - p)}}\right),\] where \(\Phi\) is the standard normal distribution function and the 0.5 is the continuity correction. It is the simplest case of the central limit theorem: the sum of many independent variables, whatever they are like, looks normal. The rule of thumb for using it is \(np \ge 5\) and \(n(1 - p) \ge 5\).</p>
      <h3>The law of large numbers</h3>
      <p>The proportion of balls in each slot approaches its probability as more are dropped. If \(N\) balls are dropped, the number landing in slot \(k\) is another binomial, with parameters \(N\) and \(P(X = k)\), with relative deviation of order \(1/\sqrt N\): with 1000 balls the bars stray from the curve by about 3 %.</p>
""",
    },
    "buffon": {
        "es": r"""
      <h3>Las dos variables</h3>
      <p>Una aguja de largo \(l\) cae sobre rayas separadas \(d\), con \(l \le d\). Su posición se describe con dos números al azar: la distancia \(x\) de su centro a la raya más cercana, uniforme en \([0, \tfrac d2]\), y el ángulo \(\theta\) con las rayas, uniforme en \([0, \tfrac\pi2]\). La aguja toca la raya si su media longitud, proyectada en perpendicular, llega hasta ella: \[x \le \frac l2\sin\theta.\]</p>
      <h3>La integral</h3>
      <p>Los puntos \((\theta, x)\) llenan un rectángulo de área \(\tfrac\pi2\cdot\tfrac d2\). Los que tocan están bajo la curva \(x = \tfrac l2\sin\theta\), cuya área es \(\int_0^{\pi/2}\tfrac l2\sin\theta\,d\theta = \tfrac l2\). La probabilidad es el cociente: \[P = \frac{l/2}{\pi d/4} = \frac{2l}{\pi d}.\] Ahí está π: viene de que el ángulo se reparte en una vuelta, no de ningún círculo dibujado.</p>
      <h3>Cuánto se equivoca</h3>
      <p>Si de \(N\) agujas tocan \(C\), la estimación es \(\hat\pi = \tfrac{2lN}{dC}\). Por el método delta, su desviación típica es aproximadamente \[\sigma(\hat\pi) \approx \pi\sqrt{\frac{1 - P}{P\,N}},\] que con \(l = d\) y \(N = 1000\) vale \(\approx 0{,}075\). Para tener tres decimales fiables harían falta decenas de millones de agujas.</p>
      <h3>Una historia sospechosa</h3>
      <p>En 1901 Mario Lazzarini dijo haber tirado 3408 agujas y obtenido \(\pi \approx \tfrac{355}{113} = 3{,}1415929\), con seis decimales correctos. Con el error típico de arriba eso es prácticamente imposible: eligió el número de agujas (y probablemente paró en el momento justo) para que saliera la conocida fracción \(\tfrac{355}{113}\). Es un buen ejemplo de por qué un resultado demasiado bueno también es una señal de alarma.</p>
""",
        "ca": r"""
      <h3>Les dues variables</h3>
      <p>Una agulla de llargada \(l\) cau sobre ratlles separades \(d\), amb \(l \le d\). La seva posició es descriu amb dos nombres a l'atzar: la distància \(x\) del seu centre a la ratlla més propera, uniforme a \([0, \tfrac d2]\), i l'angle \(\theta\) amb les ratlles, uniforme a \([0, \tfrac\pi2]\). L'agulla toca la ratlla si la seva mitja llargada, projectada en perpendicular, hi arriba: \[x \le \frac l2\sin\theta.\]</p>
      <h3>La integral</h3>
      <p>Els punts \((\theta, x)\) omplen un rectangle d'àrea \(\tfrac\pi2\cdot\tfrac d2\). Els que toquen són sota la corba \(x = \tfrac l2\sin\theta\), l'àrea de la qual és \(\int_0^{\pi/2}\tfrac l2\sin\theta\,d\theta = \tfrac l2\). La probabilitat és el quocient: \[P = \frac{l/2}{\pi d/4} = \frac{2l}{\pi d}.\] Aquí hi ha π: ve que l'angle es reparteix en una volta, no de cap cercle dibuixat.</p>
      <h3>Quant s'equivoca</h3>
      <p>Si de \(N\) agulles en toquen \(C\), l'estimació és \(\hat\pi = \tfrac{2lN}{dC}\). Pel mètode delta, la seva desviació típica és aproximadament \[\sigma(\hat\pi) \approx \pi\sqrt{\frac{1 - P}{P\,N}},\] que amb \(l = d\) i \(N = 1000\) val \(\approx 0{,}075\). Per tenir tres decimals fiables caldrien desenes de milions d'agulles.</p>
      <h3>Una història sospitosa</h3>
      <p>El 1901 Mario Lazzarini va dir que havia llançat 3408 agulles i obtingut \(\pi \approx \tfrac{355}{113} = 3{,}1415929\), amb sis decimals correctes. Amb l'error típic de dalt això és pràcticament impossible: va triar el nombre d'agulles (i probablement es va aturar en el moment just) perquè sortís la coneguda fracció \(\tfrac{355}{113}\). És un bon exemple de per què un resultat massa bo també és un senyal d'alarma.</p>
""",
        "en": r"""
      <h3>The two variables</h3>
      <p>A needle of length \(l\) falls on lines \(d\) apart, with \(l \le d\). Its position is described by two random numbers: the distance \(x\) from its centre to the nearest line, uniform on \([0, \tfrac d2]\), and its angle \(\theta\) with the lines, uniform on \([0, \tfrac\pi2]\). The needle touches the line if its half-length, projected perpendicularly, reaches it: \[x \le \frac l2\sin\theta.\]</p>
      <h3>The integral</h3>
      <p>The points \((\theta, x)\) fill a rectangle of area \(\tfrac\pi2\cdot\tfrac d2\). Those that touch lie under the curve \(x = \tfrac l2\sin\theta\), whose area is \(\int_0^{\pi/2}\tfrac l2\sin\theta\,d\theta = \tfrac l2\). The probability is the ratio: \[P = \frac{l/2}{\pi d/4} = \frac{2l}{\pi d}.\] That's where π comes from: the angle is spread over a turn, not from any circle in the picture.</p>
      <h3>How wrong it is</h3>
      <p>If \(C\) of \(N\) needles touch, the estimate is \(\hat\pi = \tfrac{2lN}{dC}\). By the delta method, its standard deviation is roughly \[\sigma(\hat\pi) \approx \pi\sqrt{\frac{1 - P}{P\,N}},\] which with \(l = d\) and \(N = 1000\) is \(\approx 0.075\). Three reliable decimals would take tens of millions of needles.</p>
      <h3>A suspicious story</h3>
      <p>In 1901 Mario Lazzarini claimed to have dropped 3408 needles and got \(\pi \approx \tfrac{355}{113} = 3.1415929\), six decimals right. With the standard error above that is practically impossible: he chose the number of needles (and probably stopped at just the right moment) to land on the well-known fraction \(\tfrac{355}{113}\). It's a good example of why a result that is too good is also a warning sign.</p>
""",
    },
    "falsos-positivos": {
        "es": r"""
      <h3>Las cuatro casillas</h3>
      <p>Con prevalencia \(\pi_0\) (la fracción de enfermos), sensibilidad \(s = P(+ \mid E)\) y especificidad \(e = P(- \mid S)\), en una población de \(N\) personas hay \(N\pi_0 s\) verdaderos positivos, \(N(1 - \pi_0)(1 - e)\) falsos positivos, \(N\pi_0(1 - s)\) falsos negativos y \(N(1 - \pi_0)e\) verdaderos negativos. Contar en esa tabla es todo lo que hace falta.</p>
      <h3>El teorema de Bayes</h3>
      <p>El valor predictivo positivo es la fracción de positivos que están enfermos: \[P(E \mid +) = \frac{P(+ \mid E)\,P(E)}{P(+)} = \frac{s\,\pi_0}{s\,\pi_0 + (1 - e)(1 - \pi_0)}.\] Con \(\pi_0 = 0{,}01\), \(s = 0{,}9\), \(e = 0{,}95\): \(\tfrac{0{,}009}{0{,}009 + 0{,}0495} \approx 0{,}154\). Si \(\pi_0\) es mucho menor que \(1 - e\), el denominador lo dominan los falsos positivos.</p>
      <h3>La forma con razones</h3>
      <p>Escrito con razones de probabilidad (odds), Bayes es una multiplicación: \[\frac{P(E \mid +)}{P(S \mid +)} = \frac{s}{1 - e}\cdot\frac{\pi_0}{1 - \pi_0}.\] El factor \(\tfrac{s}{1 - e}\) es la razón de verosimilitud de la prueba (aquí, 18). Las razones previas \(\tfrac{1}{99}\) pasan a \(\tfrac{18}{99} \approx 0{,}18\), es decir, un 15 %. Repetir la prueba (con errores independientes) multiplica otra vez por 18: \(\tfrac{324}{99} \approx 3{,}3\), un 77 %.</p>
      <h3>Lo que no dice el dibujo</h3>
      <p>Que las dos pruebas fallen de forma independiente es una hipótesis fuerte: si una persona sana da positivo por una causa (otra enfermedad, una sustancia), la misma prueba suele fallar otra vez. Por eso la confirmación se hace con una prueba distinta.</p>
""",
        "ca": r"""
      <h3>Les quatre caselles</h3>
      <p>Amb prevalença \(\pi_0\) (la fracció de malalts), sensibilitat \(s = P(+ \mid M)\) i especificitat \(e = P(- \mid S)\), en una població de \(N\) persones hi ha \(N\pi_0 s\) vertaders positius, \(N(1 - \pi_0)(1 - e)\) falsos positius, \(N\pi_0(1 - s)\) falsos negatius i \(N(1 - \pi_0)e\) vertaders negatius. Comptar en aquesta taula és tot el que cal.</p>
      <h3>El teorema de Bayes</h3>
      <p>El valor predictiu positiu és la fracció de positius que estan malalts: \[P(M \mid +) = \frac{P(+ \mid M)\,P(M)}{P(+)} = \frac{s\,\pi_0}{s\,\pi_0 + (1 - e)(1 - \pi_0)}.\] Amb \(\pi_0 = 0{,}01\), \(s = 0{,}9\), \(e = 0{,}95\): \(\tfrac{0{,}009}{0{,}009 + 0{,}0495} \approx 0{,}154\). Si \(\pi_0\) és molt menor que \(1 - e\), el denominador el dominen els falsos positius.</p>
      <h3>La forma amb raons</h3>
      <p>Escrit amb raons de probabilitat (odds), Bayes és una multiplicació: \[\frac{P(M \mid +)}{P(S \mid +)} = \frac{s}{1 - e}\cdot\frac{\pi_0}{1 - \pi_0}.\] El factor \(\tfrac{s}{1 - e}\) és la raó de versemblança de la prova (aquí, 18). Les raons prèvies \(\tfrac{1}{99}\) passen a \(\tfrac{18}{99} \approx 0{,}18\), és a dir, un 15 %. Repetir la prova (amb errors independents) multiplica un altre cop per 18: \(\tfrac{324}{99} \approx 3{,}3\), un 77 %.</p>
      <h3>El que no diu el dibuix</h3>
      <p>Que les dues proves fallin de manera independent és una hipòtesi forta: si una persona sana dona positiu per una causa (una altra malaltia, una substància), la mateixa prova sol tornar a fallar. Per això la confirmació es fa amb una prova diferent.</p>
""",
        "en": r"""
      <h3>The four cells</h3>
      <p>With prevalence \(\pi_0\) (the fraction who are ill), sensitivity \(s = P(+ \mid I)\) and specificity \(e = P(- \mid H)\), in a population of \(N\) people there are \(N\pi_0 s\) true positives, \(N(1 - \pi_0)(1 - e)\) false positives, \(N\pi_0(1 - s)\) false negatives and \(N(1 - \pi_0)e\) true negatives. Counting in that table is all you need.</p>
      <h3>Bayes' theorem</h3>
      <p>The positive predictive value is the fraction of positives who are ill: \[P(I \mid +) = \frac{P(+ \mid I)\,P(I)}{P(+)} = \frac{s\,\pi_0}{s\,\pi_0 + (1 - e)(1 - \pi_0)}.\] With \(\pi_0 = 0.01\), \(s = 0.9\), \(e = 0.95\): \(\tfrac{0.009}{0.009 + 0.0495} \approx 0.154\). If \(\pi_0\) is much smaller than \(1 - e\), false positives dominate the denominator.</p>
      <h3>The odds form</h3>
      <p>Written with odds, Bayes is a multiplication: \[\frac{P(I \mid +)}{P(H \mid +)} = \frac{s}{1 - e}\cdot\frac{\pi_0}{1 - \pi_0}.\] The factor \(\tfrac{s}{1 - e}\) is the test's likelihood ratio (here, 18). Prior odds of \(\tfrac{1}{99}\) become \(\tfrac{18}{99} \approx 0.18\), that is, 15 %. Repeating the test (with independent errors) multiplies by 18 again: \(\tfrac{324}{99} \approx 3.3\), 77 %.</p>
      <h3>What the picture doesn't say</h3>
      <p>That the two tests fail independently is a strong assumption: if a healthy person tests positive for some reason (another illness, a substance), the same test tends to fail again. That's why confirmation uses a different test.</p>
""",
    },
    "cromos": {
        "es": r"""
      <h3>Por etapas</h3>
      <p>Divide la colección en etapas: la etapa \(k\) empieza cuando tienes \(k\) cromos distintos y acaba cuando consigues el siguiente. En cada compra, la probabilidad de uno nuevo es \(p_k = \tfrac{n - k}{n}\). El número de compras de la etapa sigue una distribución geométrica, con media \(\tfrac{1}{p_k} = \tfrac{n}{n - k}\).</p>
      <h3>La media total</h3>
      <p>Por la linealidad de la esperanza, \[E[T] = \sum_{k=0}^{n-1}\frac{n}{n - k} = n\left(1 + \frac12 + \cdots + \frac1n\right) = n\,H_n.\] El número armónico \(H_n\) crece como \(\ln n + \gamma + \tfrac{1}{2n}\), con \(\gamma \approx 0{,}5772\) (la constante de Euler-Mascheroni). Para \(n = 50\), \(H_{50} \approx 4{,}499\) y \(E[T] \approx 225\).</p>
      <h3>Cuánto varía</h3>
      <p>Las etapas son independientes y la varianza de una geométrica es \(\tfrac{1 - p}{p^2}\), así que \[\operatorname{Var}(T) = \sum_{k=0}^{n-1}\frac{1 - p_k}{p_k^2} < n^2\sum_{j=1}^{n}\frac1{j^2} < \frac{\pi^2}{6}n^2.\] La desviación típica es del orden de \(1{,}28\,n\): para 50 cromos, unos 60. Por eso hay álbumes que se llenan con 150 cromos y otros que necesitan 350.</p>
      <h3>Con amigos</h3>
      <p>Si \(m\) amigos coleccionan juntos y se cambian los repetidos, el total que hace falta para llenar los \(m\) álbumes es aproximadamente \(n(\ln n + (m - 1)\ln\ln n)\), mucho menos que \(m\) veces \(n\ln n\). Cada uno ahorra la mayor parte del coste de los últimos cromos.</p>
""",
        "ca": r"""
      <h3>Per etapes</h3>
      <p>Divideix la col·lecció en etapes: l'etapa \(k\) comença quan tens \(k\) cromos diferents i acaba quan aconsegueixes el següent. A cada compra, la probabilitat d'un de nou és \(p_k = \tfrac{n - k}{n}\). El nombre de compres de l'etapa segueix una distribució geomètrica, amb mitjana \(\tfrac{1}{p_k} = \tfrac{n}{n - k}\).</p>
      <h3>La mitjana total</h3>
      <p>Per la linealitat de l'esperança, \[E[T] = \sum_{k=0}^{n-1}\frac{n}{n - k} = n\left(1 + \frac12 + \cdots + \frac1n\right) = n\,H_n.\] El nombre harmònic \(H_n\) creix com \(\ln n + \gamma + \tfrac{1}{2n}\), amb \(\gamma \approx 0{,}5772\) (la constant d'Euler-Mascheroni). Per a \(n = 50\), \(H_{50} \approx 4{,}499\) i \(E[T] \approx 225\).</p>
      <h3>Quant varia</h3>
      <p>Les etapes són independents i la variància d'una geomètrica és \(\tfrac{1 - p}{p^2}\), així que \[\operatorname{Var}(T) = \sum_{k=0}^{n-1}\frac{1 - p_k}{p_k^2} < n^2\sum_{j=1}^{n}\frac1{j^2} < \frac{\pi^2}{6}n^2.\] La desviació típica és de l'ordre d'\(1{,}28\,n\): per a 50 cromos, uns 60. Per això hi ha àlbums que s'omplen amb 150 cromos i d'altres que en necessiten 350.</p>
      <h3>Amb amics</h3>
      <p>Si \(m\) amics col·leccionen junts i es canvien els repetits, el total que cal per omplir els \(m\) àlbums és aproximadament \(n(\ln n + (m - 1)\ln\ln n)\), molt menys que \(m\) vegades \(n\ln n\). Cadascun s'estalvia la major part del cost dels últims cromos.</p>
""",
        "en": r"""
      <h3>In stages</h3>
      <p>Split the collection into stages: stage \(k\) starts when you have \(k\) different stickers and ends when you get the next one. On each purchase, the probability of a new one is \(p_k = \tfrac{n - k}{n}\). The number of purchases in the stage follows a geometric distribution, with mean \(\tfrac{1}{p_k} = \tfrac{n}{n - k}\).</p>
      <h3>The overall mean</h3>
      <p>By linearity of expectation, \[E[T] = \sum_{k=0}^{n-1}\frac{n}{n - k} = n\left(1 + \frac12 + \cdots + \frac1n\right) = n\,H_n.\] The harmonic number \(H_n\) grows like \(\ln n + \gamma + \tfrac{1}{2n}\), with \(\gamma \approx 0.5772\) (the Euler-Mascheroni constant). For \(n = 50\), \(H_{50} \approx 4.499\) and \(E[T] \approx 225\).</p>
      <h3>How much it varies</h3>
      <p>The stages are independent and a geometric variable has variance \(\tfrac{1 - p}{p^2}\), so \[\operatorname{Var}(T) = \sum_{k=0}^{n-1}\frac{1 - p_k}{p_k^2} < n^2\sum_{j=1}^{n}\frac1{j^2} < \frac{\pi^2}{6}n^2.\] The standard deviation is of order \(1.28\,n\): for 50 stickers, about 60. That's why some albums fill up with 150 stickers and others need 350.</p>
      <h3>With friends</h3>
      <p>If \(m\) friends collect together and swap duplicates, the total needed to fill all \(m\) albums is roughly \(n(\ln n + (m - 1)\ln\ln n)\), much less than \(m\) times \(n\ln n\). Each of them saves most of the cost of the last stickers.</p>
""",
    },
    "votaciones": {
        "es": r"""
      <h3>Los métodos de divisores</h3>
      <p>D'Hondt y Sainte-Laguë son métodos de divisores: se busca un número \(q\) (los votos que «cuesta» un escaño) y cada partido con \(v_i\) votos recibe \(\lfloor v_i/q \rfloor\) escaños (D'Hondt) o \(v_i/q\) redondeado al entero más cercano (Sainte-Laguë), ajustando \(q\) para que la suma sea el número de escaños. Ordenar los cocientes \(v_i/1, v_i/2, \dots\) o \(v_i/1, v_i/3, \dots\) y tomar los mayores es una manera rápida de encontrar ese \(q\).</p>
      <h3>Por qué D'Hondt favorece a los grandes</h3>
      <p>Con D'Hondt cada partido se queda con \(\lfloor v_i/q\rfloor\): redondear siempre hacia abajo castiga más a quien tiene pocos escaños (perder 0,9 escaños de 1 es mucho; de 20, poco). Se puede demostrar que D'Hondt garantiza que ningún partido baja de su cuota redondeada hacia abajo, pero sí puede pasarse de la redondeada hacia arriba. Sainte-Laguë redondea al más cercano y no tiene esa preferencia en promedio.</p>
      <h3>Restos mayores y la paradoja de Alabama</h3>
      <p>Con restos mayores, cada partido recibe la parte entera de su cuota \(\tfrac{v_i}{V}E\) y los escaños que sobran van a los decimales mayores. Respeta siempre las cuotas, pero puede pasar que al aumentar \(E\) un partido pierda un escaño: al crecer \(E\), las cuotas crecen en proporción a los votos, y los decimales se reordenan. El teorema de Balinski y Young (1982) dice que ningún método respeta siempre las cuotas y evita a la vez esta clase de paradojas.</p>
      <h3>Condorcet y Arrow</h3>
      <p>Con tres votantes que ordenan \(X > Y > Z\), \(Y > Z > X\) y \(Z > X > Y\), cada duelo lo gana una opción por 2 a 1 y las preferencias de la mayoría forman un ciclo: no son transitivas aunque las de cada votante sí lo sean. El teorema de Arrow (1951) generaliza el problema: con tres o más opciones, ningún método de ordenación que dependa solo de las ordenaciones de los votantes cumple a la vez la unanimidad, la independencia de alternativas irrelevantes y la ausencia de dictador.</p>
""",
        "ca": r"""
      <h3>Els mètodes de divisors</h3>
      <p>D'Hondt i Sainte-Laguë són mètodes de divisors: es busca un nombre \(q\) (els vots que «costa» un escó) i cada partit amb \(v_i\) vots rep \(\lfloor v_i/q \rfloor\) escons (D'Hondt) o \(v_i/q\) arrodonit a l'enter més proper (Sainte-Laguë), ajustant \(q\) perquè la suma sigui el nombre d'escons. Ordenar els quocients \(v_i/1, v_i/2, \dots\) o \(v_i/1, v_i/3, \dots\) i prendre els més grans és una manera ràpida de trobar aquest \(q\).</p>
      <h3>Per què D'Hondt afavoreix els grans</h3>
      <p>Amb D'Hondt cada partit es queda amb \(\lfloor v_i/q\rfloor\): arrodonir sempre cap avall castiga més qui té pocs escons (perdre 0,9 escons d'1 és molt; de 20, poc). Es pot demostrar que D'Hondt garanteix que cap partit no baixa de la seva quota arrodonida cap avall, però sí que pot passar de l'arrodonida cap amunt. Sainte-Laguë arrodoneix al més proper i no té aquesta preferència de mitjana.</p>
      <h3>Restes més grans i la paradoxa d'Alabama</h3>
      <p>Amb restes més grans, cada partit rep la part entera de la seva quota \(\tfrac{v_i}{V}E\) i els escons que sobren van als decimals més grans. Respecta sempre les quotes, però pot passar que en augmentar \(E\) un partit perdi un escó: en créixer \(E\), les quotes creixen en proporció als vots, i els decimals es reordenen. El teorema de Balinski i Young (1982) diu que cap mètode no respecta sempre les quotes i evita alhora aquesta mena de paradoxes.</p>
      <h3>Condorcet i Arrow</h3>
      <p>Amb tres votants que ordenen \(X > Y > Z\), \(Y > Z > X\) i \(Z > X > Y\), cada duel el guanya una opció per 2 a 1 i les preferències de la majoria formen un cicle: no són transitives encara que les de cada votant sí que ho siguin. El teorema d'Arrow (1951) generalitza el problema: amb tres o més opcions, cap mètode d'ordenació que depengui només de les ordenacions dels votants no compleix alhora la unanimitat, la independència d'alternatives irrellevants i l'absència de dictador.</p>
""",
        "en": r"""
      <h3>Divisor methods</h3>
      <p>D'Hondt and Sainte-Laguë are divisor methods: you look for a number \(q\) (the votes a seat «costs») and each party with \(v_i\) votes gets \(\lfloor v_i/q \rfloor\) seats (D'Hondt) or \(v_i/q\) rounded to the nearest whole number (Sainte-Laguë), adjusting \(q\) so the total is the number of seats. Sorting the quotients \(v_i/1, v_i/2, \dots\) or \(v_i/1, v_i/3, \dots\) and taking the largest is a quick way to find that \(q\).</p>
      <h3>Why D'Hondt favours big parties</h3>
      <p>With D'Hondt each party keeps \(\lfloor v_i/q\rfloor\): always rounding down hurts those with few seats more (losing 0.9 of a seat out of 1 is a lot; out of 20, little). One can prove that D'Hondt guarantees no party falls below its quota rounded down, but it may exceed its quota rounded up. Sainte-Laguë rounds to the nearest and has no such bias on average.</p>
      <h3>Largest remainder and the Alabama paradox</h3>
      <p>With largest remainder, each party gets the whole part of its quota \(\tfrac{v_i}{V}E\) and the leftover seats go to the largest decimals. It always respects the quotas, but increasing \(E\) can make a party lose a seat: as \(E\) grows the quotas grow in proportion to the votes, and the decimals get reordered. The Balinski-Young theorem (1982) says no method always respects the quotas and avoids paradoxes of this kind at the same time.</p>
      <h3>Condorcet and Arrow</h3>
      <p>With three voters ranking \(X > Y > Z\), \(Y > Z > X\) and \(Z > X > Y\), every head-to-head is won 2 to 1 and the majority's preferences form a cycle: they aren't transitive even though each voter's are. Arrow's theorem (1951) generalises the problem: with three or more options, no ranking method that depends only on the voters' rankings satisfies unanimity, independence of irrelevant alternatives and absence of a dictator all at once.</p>
""",
    },
    "criptografia": {
        "es": r"""
      <h3>César con aritmética modular</h3>
      <p>Numera las letras de 0 a 25 (A = 0, B = 1…). Cifrar con clave \(k\) es \[c = (m + k) \bmod 26,\] y descifrar, \(m = (c - k) \bmod 26\). «Mod 26» quiere decir quedarse con el resto al dividir entre 26: es la aritmética de un reloj de 26 horas. Por eso la clave 26 es lo mismo que la 0.</p>
      <h3>Cifrados afines</h3>
      <p>Una versión con más claves es \(c = (am + b) \bmod 26\). Para poder descifrar, \(a\) tiene que tener inverso módulo 26, es decir, \(\operatorname{mcd}(a, 26) = 1\): \(a \in \{1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25\}\). Son \(12 \cdot 26 = 312\) claves: siguen siendo pocas, y el análisis de frecuencias lo rompe igual.</p>
      <h3>Por qué funciona contar letras</h3>
      <p>Cualquier cifrado que cambie siempre cada letra por la misma (sustitución monoalfabética) conserva las frecuencias: solo cambia qué letra tiene cada una. Aunque la sustitución sea cualquiera de las \(26! \approx 4\cdot10^{26}\) posibles, comparando frecuencias de letras, de parejas (en castellano, «de», «es», «en»…) y de palabras cortas se rompe con unas pocas frases. Cuanto más largo es el mensaje, más se parecen sus frecuencias a las del idioma.</p>
      <h3>Lo que vino después</h3>
      <p>Para esquivarlo se inventaron cifrados polialfabéticos, como el de Vigenère (siglo XVI), que usan una clave distinta para cada letra según una palabra clave. Cayó en el siglo XIX (Babbage, Kasiski). El único cifrado demostradamente irrompible es el de libreta de un solo uso: una clave al azar tan larga como el mensaje, usada una sola vez (Shannon, 1949).</p>
""",
        "ca": r"""
      <h3>Cèsar amb aritmètica modular</h3>
      <p>Numera les lletres de 0 a 25 (A = 0, B = 1…). Xifrar amb clau \(k\) és \[c = (m + k) \bmod 26,\] i desxifrar, \(m = (c - k) \bmod 26\). «Mod 26» vol dir quedar-se amb el residu en dividir entre 26: és l'aritmètica d'un rellotge de 26 hores. Per això la clau 26 és el mateix que la 0.</p>
      <h3>Xifratges afins</h3>
      <p>Una versió amb més claus és \(c = (am + b) \bmod 26\). Per poder desxifrar, \(a\) ha de tenir invers mòdul 26, és a dir, \(\operatorname{mcd}(a, 26) = 1\): \(a \in \{1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25\}\). Són \(12 \cdot 26 = 312\) claus: continuen sent poques, i l'anàlisi de freqüències el trenca igual.</p>
      <h3>Per què funciona comptar lletres</h3>
      <p>Qualsevol xifratge que canviï sempre cada lletra per la mateixa (substitució monoalfabètica) conserva les freqüències: només canvia quina lletra té cadascuna. Encara que la substitució sigui qualsevol de les \(26! \approx 4\cdot10^{26}\) possibles, comparant freqüències de lletres, de parelles (en català, «es», «de», «la»…) i de paraules curtes es trenca amb unes poques frases. Com més llarg és el missatge, més s'assemblen les seves freqüències a les de l'idioma.</p>
      <h3>El que va venir després</h3>
      <p>Per esquivar-ho es van inventar xifratges polialfabètics, com el de Vigenère (segle XVI), que fan servir una clau diferent per a cada lletra segons una paraula clau. Va caure al segle XIX (Babbage, Kasiski). L'únic xifratge demostradament irrompible és el de llibreta d'un sol ús: una clau a l'atzar tan llarga com el missatge, feta servir una sola vegada (Shannon, 1949).</p>
""",
        "en": r"""
      <h3>Caesar with modular arithmetic</h3>
      <p>Number the letters 0 to 25 (A = 0, B = 1…). Encrypting with key \(k\) is \[c = (m + k) \bmod 26,\] and decrypting, \(m = (c - k) \bmod 26\). «Mod 26» means keeping the remainder on division by 26: it's the arithmetic of a 26-hour clock. That's why key 26 is the same as key 0.</p>
      <h3>Affine ciphers</h3>
      <p>A version with more keys is \(c = (am + b) \bmod 26\). To be able to decrypt, \(a\) must have an inverse modulo 26, that is, \(\gcd(a, 26) = 1\): \(a \in \{1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25\}\). That's \(12 \cdot 26 = 312\) keys: still few, and frequency analysis breaks it just the same.</p>
      <h3>Why counting letters works</h3>
      <p>Any cipher that always replaces each letter with the same one (monoalphabetic substitution) preserves the frequencies: it only changes which letter has which. Even if the substitution is any of the \(26! \approx 4\cdot10^{26}\) possible ones, comparing the frequencies of letters, pairs (in English «th», «he», «in»…) and short words breaks it with a few sentences. The longer the message, the closer its frequencies are to the language's.</p>
      <h3>What came next</h3>
      <p>To get round this, polyalphabetic ciphers were invented, like Vigenère's (16th century), which use a different shift for each letter according to a keyword. It fell in the 19th century (Babbage, Kasiski). The only provably unbreakable cipher is the one-time pad: a random key as long as the message, used only once (Shannon, 1949).</p>
""",
    },
    "rsa": {
        "es": r"""
      <h3>Las piezas</h3>
      <p>Se eligen dos primos \(p \ne q\) y se calcula \(n = pq\) y \(\varphi(n) = (p - 1)(q - 1)\), el número de enteros entre 1 y \(n\) sin divisores comunes con \(n\). Se elige \(e\) con \(\operatorname{mcd}(e, \varphi(n)) = 1\) y se calcula \(d\) con \(ed \equiv 1 \pmod{\varphi(n)}\) mediante el algoritmo de Euclides extendido. La clave pública es \((n, e)\); la privada, \(d\).</p>
      <h3>Por qué se descifra</h3>
      <p>Como \(ed = 1 + t\,\varphi(n)\) para algún entero \(t\), \[c^d = m^{ed} = m \cdot \left(m^{\varphi(n)}\right)^t \equiv m \pmod n,\] porque el teorema de Euler dice que \(m^{\varphi(n)} \equiv 1 \pmod n\) si \(\operatorname{mcd}(m, n) = 1\). (Si \(m\) es múltiplo de \(p\) o de \(q\), se comprueba por separado módulo \(p\) y módulo \(q\) y también funciona.)</p>
      <h3>Potencias rápidas</h3>
      <p>Calcular \(m^e \bmod n\) con exponentes de cientos de cifras parece imposible, pero no lo es: elevando al cuadrado una y otra vez y reduciendo módulo \(n\) en cada paso, basta con unas \(2\log_2 e\) multiplicaciones. Por ejemplo, \(m^{13} = m^8\cdot m^4\cdot m\), con \(m^2, m^4, m^8\) obtenidas elevando al cuadrado.</p>
      <h3>Por qué es seguro (por ahora)</h3>
      <p>Quien conoce \(p\) y \(q\) calcula \(\varphi(n)\) y \(d\) al momento. Quien solo conoce \(n\) tiene que factorizarlo. Probar divisores hasta \(\sqrt n\) cuesta del orden de \(10^{300}\) pasos para un \(n\) de 600 cifras; los mejores algoritmos conocidos (la criba general del cuerpo de números) siguen siendo inalcanzables para claves de 2048 bits. Nadie ha demostrado que no exista un método rápido: la seguridad se apoya en que nadie lo ha encontrado. El algoritmo de Shor sí factoriza deprisa, pero necesita un ordenador cuántico grande que todavía no existe.</p>
""",
        "ca": r"""
      <h3>Les peces</h3>
      <p>Es trien dos primers \(p \ne q\) i es calcula \(n = pq\) i \(\varphi(n) = (p - 1)(q - 1)\), el nombre d'enters entre 1 i \(n\) sense divisors comuns amb \(n\). Es tria \(e\) amb \(\operatorname{mcd}(e, \varphi(n)) = 1\) i es calcula \(d\) amb \(ed \equiv 1 \pmod{\varphi(n)}\) mitjançant l'algorisme d'Euclides estès. La clau pública és \((n, e)\); la privada, \(d\).</p>
      <h3>Per què es desxifra</h3>
      <p>Com que \(ed = 1 + t\,\varphi(n)\) per a algun enter \(t\), \[c^d = m^{ed} = m \cdot \left(m^{\varphi(n)}\right)^t \equiv m \pmod n,\] perquè el teorema d'Euler diu que \(m^{\varphi(n)} \equiv 1 \pmod n\) si \(\operatorname{mcd}(m, n) = 1\). (Si \(m\) és múltiple de \(p\) o de \(q\), es comprova per separat mòdul \(p\) i mòdul \(q\) i també funciona.)</p>
      <h3>Potències ràpides</h3>
      <p>Calcular \(m^e \bmod n\) amb exponents de centenars de xifres sembla impossible, però no ho és: elevant al quadrat un cop i un altre i reduint mòdul \(n\) a cada pas, n'hi ha prou amb unes \(2\log_2 e\) multiplicacions. Per exemple, \(m^{13} = m^8\cdot m^4\cdot m\), amb \(m^2, m^4, m^8\) obtingudes elevant al quadrat.</p>
      <h3>Per què és segur (de moment)</h3>
      <p>Qui coneix \(p\) i \(q\) calcula \(\varphi(n)\) i \(d\) al moment. Qui només coneix \(n\) l'ha de factoritzar. Provar divisors fins a \(\sqrt n\) costa de l'ordre de \(10^{300}\) passos per a un \(n\) de 600 xifres; els millors algorismes coneguts (el garbell general del cos de nombres) continuen sent inabastables per a claus de 2048 bits. Ningú no ha demostrat que no existeixi un mètode ràpid: la seguretat es basa en el fet que ningú no l'ha trobat. L'algorisme de Shor sí que factoritza de pressa, però necessita un ordinador quàntic gran que encara no existeix.</p>
""",
        "en": r"""
      <h3>The pieces</h3>
      <p>Choose two primes \(p \ne q\) and compute \(n = pq\) and \(\varphi(n) = (p - 1)(q - 1)\), the number of integers from 1 to \(n\) sharing no factor with \(n\). Choose \(e\) with \(\gcd(e, \varphi(n)) = 1\) and compute \(d\) with \(ed \equiv 1 \pmod{\varphi(n)}\) using the extended Euclidean algorithm. The public key is \((n, e)\); the private key, \(d\).</p>
      <h3>Why decryption works</h3>
      <p>Since \(ed = 1 + t\,\varphi(n)\) for some integer \(t\), \[c^d = m^{ed} = m \cdot \left(m^{\varphi(n)}\right)^t \equiv m \pmod n,\] because Euler's theorem says \(m^{\varphi(n)} \equiv 1 \pmod n\) when \(\gcd(m, n) = 1\). (If \(m\) is a multiple of \(p\) or \(q\), checking modulo \(p\) and modulo \(q\) separately shows it still works.)</p>
      <h3>Fast powers</h3>
      <p>Computing \(m^e \bmod n\) with exponents hundreds of digits long looks impossible, but it isn't: squaring over and over and reducing modulo \(n\) at each step takes only about \(2\log_2 e\) multiplications. For example, \(m^{13} = m^8\cdot m^4\cdot m\), with \(m^2, m^4, m^8\) obtained by squaring.</p>
      <h3>Why it's secure (for now)</h3>
      <p>Anyone who knows \(p\) and \(q\) gets \(\varphi(n)\) and \(d\) at once. Anyone who only knows \(n\) has to factorise it. Trying divisors up to \(\sqrt n\) takes around \(10^{300}\) steps for a 600-digit \(n\); the best known algorithms (the general number field sieve) are still out of reach for 2048-bit keys. Nobody has proved there's no fast method: security rests on nobody having found one. Shor's algorithm does factorise quickly, but it needs a large quantum computer that doesn't yet exist.</p>
""",
    },
    "digitos-control": {
        "es": r"""
      <h3>La idea general</h3>
      <p>Se añade al número un símbolo que depende de todas sus cifras, de forma que un error típico (una cifra cambiada, dos seguidas intercambiadas) cambie el valor de control. Casi siempre se usa un resto: \(\text{control} = f(\text{cifras}) \bmod m\).</p>
      <h3>DNI: módulo 23</h3>
      <p>La letra corresponde a \(N \bmod 23\). Si se cambia la cifra de posición \(j\) (valor \(10^j\)) de \(a\) a \(b\), el número cambia en \((b - a)\cdot10^j\). Como 23 es primo y no divide ni a \(b - a\) (entre \(-9\) y 9, no nulo) ni a \(10^j\), tampoco divide a su producto: el resto cambia y la letra también. Un intercambio de dos cifras seguidas \(a, b\) cambia el número en \(9(a - b)\cdot10^j\), que tampoco es múltiplo de 23.</p>
      <h3>ISBN-13: pesos 1 y 3, módulo 10</h3>
      <p>Se exige \(\sum w_i x_i \equiv 0 \pmod{10}\) con pesos \(w_i = 1, 3, 1, 3, \dots\) Cambiar una cifra en \(\delta\) cambia la suma en \(\delta\) o \(3\delta\), y ninguno es múltiplo de 10 si \(0 < |\delta| \le 9\) (3 es inversible módulo 10). Intercambiar dos cifras seguidas cambia la suma en \(\pm2(a - b)\), que sí es múltiplo de 10 cuando \(|a - b| = 5\). El ISBN-10 usaba pesos \(10, 9, \dots, 1\) y módulo 11, primo, y detectaba ambos tipos de error.</p>
      <h3>IBAN: módulo 97</h3>
      <p>Se mueve el código del país y los dígitos de control al final, se cambian las letras por números (A = 10…) y el número enorme que resulta tiene que dejar resto 1 al dividir entre 97. Como 97 es primo y \(10\) tiene orden 96 módulo 97, detecta cualquier cambio de una cifra, cualquier intercambio de dos cifras seguidas y la gran mayoría de los demás errores: solo pasa inadvertido aproximadamente uno de cada 97 errores al azar.</p>
      <h3>De detectar a corregir</h3>
      <p>Para corregir hace falta más redundancia: los códigos de Hamming (1950) añaden varios bits de paridad que señalan qué bit está mal, y los de Reed-Solomon (1960), basados en polinomios sobre cuerpos finitos, corrigen ráfagas de errores. Son los de los CD, los QR y las sondas espaciales.</p>
""",
        "ca": r"""
      <h3>La idea general</h3>
      <p>S'afegeix al número un símbol que depèn de totes les seves xifres, de manera que un error típic (una xifra canviada, dues de seguides intercanviades) canviï el valor de control. Gairebé sempre es fa servir un residu: \(\text{control} = f(\text{xifres}) \bmod m\).</p>
      <h3>DNI: mòdul 23</h3>
      <p>La lletra correspon a \(N \bmod 23\). Si es canvia la xifra de la posició \(j\) (valor \(10^j\)) de \(a\) a \(b\), el número canvia en \((b - a)\cdot10^j\). Com que 23 és primer i no divideix ni \(b - a\) (entre \(-9\) i 9, no nul) ni \(10^j\), tampoc no divideix el producte: el residu canvia i la lletra també. Un intercanvi de dues xifres seguides \(a, b\) canvia el número en \(9(a - b)\cdot10^j\), que tampoc no és múltiple de 23.</p>
      <h3>ISBN-13: pesos 1 i 3, mòdul 10</h3>
      <p>S'exigeix \(\sum w_i x_i \equiv 0 \pmod{10}\) amb pesos \(w_i = 1, 3, 1, 3, \dots\) Canviar una xifra en \(\delta\) canvia la suma en \(\delta\) o \(3\delta\), i cap no és múltiple de 10 si \(0 < |\delta| \le 9\) (3 és invertible mòdul 10). Intercanviar dues xifres seguides canvia la suma en \(\pm2(a - b)\), que sí que és múltiple de 10 quan \(|a - b| = 5\). L'ISBN-10 feia servir pesos \(10, 9, \dots, 1\) i mòdul 11, primer, i detectava els dos tipus d'error.</p>
      <h3>IBAN: mòdul 97</h3>
      <p>Es mou el codi del país i els dígits de control al final, es canvien les lletres per nombres (A = 10…) i el nombre enorme que en resulta ha de deixar residu 1 en dividir entre 97. Com que 97 és primer i \(10\) té ordre 96 mòdul 97, detecta qualsevol canvi d'una xifra, qualsevol intercanvi de dues xifres seguides i la gran majoria dels altres errors: només passa desapercebut aproximadament un de cada 97 errors a l'atzar.</p>
      <h3>De detectar a corregir</h3>
      <p>Per corregir cal més redundància: els codis de Hamming (1950) afegeixen diversos bits de paritat que assenyalen quin bit està malament, i els de Reed-Solomon (1960), basats en polinomis sobre cossos finits, corregeixen ràfegues d'errors. Són els dels CD, els QR i les sondes espacials.</p>
""",
        "en": r"""
      <h3>The general idea</h3>
      <p>A symbol depending on all the digits is appended to the number, so that a typical mistake (one digit changed, two neighbours swapped) changes the check value. Almost always a remainder is used: \(\text{check} = f(\text{digits}) \bmod m\).</p>
      <h3>Spanish ID: modulo 23</h3>
      <p>The letter corresponds to \(N \bmod 23\). If the digit in position \(j\) (value \(10^j\)) changes from \(a\) to \(b\), the number changes by \((b - a)\cdot10^j\). Since 23 is prime and divides neither \(b - a\) (between \(-9\) and 9, non-zero) nor \(10^j\), it doesn't divide their product: the remainder changes and so does the letter. Swapping two neighbouring digits \(a, b\) changes the number by \(9(a - b)\cdot10^j\), which isn't a multiple of 23 either.</p>
      <h3>ISBN-13: weights 1 and 3, modulo 10</h3>
      <p>It requires \(\sum w_i x_i \equiv 0 \pmod{10}\) with weights \(w_i = 1, 3, 1, 3, \dots\) Changing one digit by \(\delta\) changes the sum by \(\delta\) or \(3\delta\), and neither is a multiple of 10 when \(0 < |\delta| \le 9\) (3 is invertible modulo 10). Swapping two neighbours changes the sum by \(\pm2(a - b)\), which is a multiple of 10 when \(|a - b| = 5\). ISBN-10 used weights \(10, 9, \dots, 1\) and the prime modulus 11, and caught both kinds of error.</p>
      <h3>IBAN: modulo 97</h3>
      <p>The country code and check digits are moved to the end, letters are replaced by numbers (A = 10…) and the huge resulting number must leave remainder 1 on division by 97. Since 97 is prime and 10 has order 96 modulo 97, it catches every single-digit change, every swap of neighbours and the vast majority of other errors: only about one random error in 97 slips through.</p>
      <h3>From detecting to correcting</h3>
      <p>Correcting needs more redundancy: Hamming codes (1950) add several parity bits that point to the wrong bit, and Reed-Solomon codes (1960), based on polynomials over finite fields, correct bursts of errors. They're the ones in CDs, QR codes and space probes.</p>
""",
    },
    "red-neuronal": {
        "es": r"""
      <h3>Una neurona</h3>
      <p>Recibe las coordenadas \((x, y)\) del punto y calcula \[z = w_1x + w_2y + b,\qquad a = \sigma(z) = \frac{1}{1 + e^{-z}}.\] La función sigmoide \(\sigma\) aplasta cualquier número a \((0, 1)\): \(a\) es la confianza en que el punto sea naranja. La frontera, donde \(a = \tfrac12\), es la recta \(w_1x + w_2y + b = 0\). Por eso una sola neurona solo separa con rectas.</p>
      <h3>El error y el gradiente</h3>
      <p>Para cada punto con etiqueta \(t \in \{0, 1\}\) se mide el error con la entropía cruzada, \(L = -t\ln a - (1 - t)\ln(1 - a)\), y se suma para todos los puntos. Entrenar es buscar los pesos que hacen \(L\) mínimo. El descenso del gradiente mueve cada peso un poco en contra de su derivada: \[w \leftarrow w - \eta\,\frac{\partial L}{\partial w},\] con un paso \(\eta\) pequeño. Con la sigmoide y la entropía cruzada la derivada queda muy simple: \(\tfrac{\partial L}{\partial z} = a - t\), así que \(\tfrac{\partial L}{\partial w_1} = (a - t)\,x\).</p>
      <h3>Una capa oculta y la retropropagación</h3>
      <p>Con una capa de \(h\) neuronas ocultas, cada una calcula \(a_j = \sigma(w_{j1}x + w_{j2}y + b_j)\) y la neurona final combina \(a_1, \dots, a_h\). La regla de la cadena da las derivadas capa a capa, de atrás hacia delante: primero \(a - t\) en la salida, después \((a - t)\,v_j\,a_j(1 - a_j)\) en cada oculta (\(v_j\) es su peso en la salida). Eso es la retropropagación.</p>
      <h3>Qué puede aprender</h3>
      <p>Cada neurona oculta aporta una «rampa» suave a lo largo de una recta; la salida suma rampas. Con dos se pueden hacer bandas y esquinas (el XOR); para cerrar una región como un círculo hacen falta al menos tres. El teorema de aproximación universal (Cybenko, 1989) dice que con bastantes neuronas ocultas se puede aproximar cualquier frontera razonable. Lo difícil no es que exista la red, sino encontrar sus pesos con el gradiente y que funcione bien con datos que no ha visto.</p>
""",
        "ca": r"""
      <h3>Una neurona</h3>
      <p>Rep les coordenades \((x, y)\) del punt i calcula \[z = w_1x + w_2y + b,\qquad a = \sigma(z) = \frac{1}{1 + e^{-z}}.\] La funció sigmoide \(\sigma\) aixafa qualsevol nombre a \((0, 1)\): \(a\) és la confiança que el punt sigui taronja. La frontera, on \(a = \tfrac12\), és la recta \(w_1x + w_2y + b = 0\). Per això una sola neurona només separa amb rectes.</p>
      <h3>L'error i el gradient</h3>
      <p>Per a cada punt amb etiqueta \(t \in \{0, 1\}\) es mesura l'error amb l'entropia creuada, \(L = -t\ln a - (1 - t)\ln(1 - a)\), i se suma per a tots els punts. Entrenar és buscar els pesos que fan \(L\) mínim. El descens del gradient mou cada pes una mica en contra de la seva derivada: \[w \leftarrow w - \eta\,\frac{\partial L}{\partial w},\] amb un pas \(\eta\) petit. Amb la sigmoide i l'entropia creuada la derivada queda molt simple: \(\tfrac{\partial L}{\partial z} = a - t\), així que \(\tfrac{\partial L}{\partial w_1} = (a - t)\,x\).</p>
      <h3>Una capa oculta i la retropropagació</h3>
      <p>Amb una capa d'\(h\) neurones ocultes, cadascuna calcula \(a_j = \sigma(w_{j1}x + w_{j2}y + b_j)\) i la neurona final combina \(a_1, \dots, a_h\). La regla de la cadena dona les derivades capa a capa, de darrere cap endavant: primer \(a - t\) a la sortida, després \((a - t)\,v_j\,a_j(1 - a_j)\) a cada oculta (\(v_j\) és el seu pes a la sortida). Això és la retropropagació.</p>
      <h3>Què pot aprendre</h3>
      <p>Cada neurona oculta aporta una «rampa» suau al llarg d'una recta; la sortida suma rampes. Amb dues es poden fer bandes i cantonades (el XOR); per tancar una regió com un cercle en calen almenys tres. El teorema d'aproximació universal (Cybenko, 1989) diu que amb prou neurones ocultes es pot aproximar qualsevol frontera raonable. El difícil no és que existeixi la xarxa, sinó trobar-ne els pesos amb el gradient i que funcioni bé amb dades que no ha vist.</p>
""",
        "en": r"""
      <h3>One neuron</h3>
      <p>It receives the point's coordinates \((x, y)\) and computes \[z = w_1x + w_2y + b,\qquad a = \sigma(z) = \frac{1}{1 + e^{-z}}.\] The sigmoid \(\sigma\) squashes any number into \((0, 1)\): \(a\) is the confidence that the point is orange. The boundary, where \(a = \tfrac12\), is the line \(w_1x + w_2y + b = 0\). That's why a single neuron can only separate with lines.</p>
      <h3>The error and the gradient</h3>
      <p>For each point with label \(t \in \{0, 1\}\) the error is measured with cross-entropy, \(L = -t\ln a - (1 - t)\ln(1 - a)\), summed over all points. Training means finding the weights that make \(L\) smallest. Gradient descent moves each weight a little against its derivative: \[w \leftarrow w - \eta\,\frac{\partial L}{\partial w},\] with a small step \(\eta\). With the sigmoid and cross-entropy the derivative is very simple: \(\tfrac{\partial L}{\partial z} = a - t\), so \(\tfrac{\partial L}{\partial w_1} = (a - t)\,x\).</p>
      <h3>A hidden layer and backpropagation</h3>
      <p>With a layer of \(h\) hidden neurons, each computes \(a_j = \sigma(w_{j1}x + w_{j2}y + b_j)\) and the final neuron combines \(a_1, \dots, a_h\). The chain rule gives the derivatives layer by layer, from back to front: first \(a - t\) at the output, then \((a - t)\,v_j\,a_j(1 - a_j)\) at each hidden neuron (\(v_j\) is its weight in the output). That's backpropagation.</p>
      <h3>What it can learn</h3>
      <p>Each hidden neuron contributes a smooth «ramp» along a line; the output adds ramps. With two you can make bands and corners (XOR); to enclose a region like a circle you need at least three. The universal approximation theorem (Cybenko, 1989) says that with enough hidden neurons any reasonable boundary can be approximated. The hard part isn't that the network exists, but finding its weights by gradient descent and making it work on data it hasn't seen.</p>
""",
    },
}

MES = {'galton': [('Máquina de Galton', 'https://es.wikipedia.org/wiki/M%C3%A1quina_de_Galton', 'es'), ('Distribució binomial', 'https://ca.wikipedia.org/wiki/Distribuci%C3%B3_binomial', 'ca'), ('Galton board', 'https://en.wikipedia.org/wiki/Galton_board', 'en')], 'buffon': [('Aguja de Buffon', 'https://es.wikipedia.org/wiki/Aguja_de_Buffon', 'es'), ('Agulla de Buffon', 'https://ca.wikipedia.org/wiki/Agulla_de_Buffon', 'ca'), ("Buffon's needle problem", 'https://en.wikipedia.org/wiki/Buffon%27s_needle_problem', 'en')], 'falsos-positivos': [('Teorema de Bayes', 'https://es.wikipedia.org/wiki/Teorema_de_Bayes', 'es'), ('Teorema de Bayes', 'https://ca.wikipedia.org/wiki/Teorema_de_Bayes', 'ca'), ('Fal·làcia del fiscal', 'https://ca.wikipedia.org/wiki/Fal%C2%B7l%C3%A0cia_del_fiscal', 'ca'), ('Base rate fallacy', 'https://en.wikipedia.org/wiki/Base_rate_fallacy', 'en')], 'cromos': [('Problema del coleccionista de cupones', 'https://es.wikipedia.org/wiki/Problema_del_coleccionista_de_cupones', 'es'), ("Coupon collector's problem", 'https://en.wikipedia.org/wiki/Coupon_collector%27s_problem', 'en')], 'votaciones': [("Sistema D'Hondt", 'https://es.wikipedia.org/wiki/Sistema_D%27Hondt', 'es'), ("Regla D'Hondt", 'https://ca.wikipedia.org/wiki/Regla_D%27Hondt', 'ca'), ('Sistema electoral de Catalunya', 'https://ca.wikipedia.org/wiki/Sistema_electoral_de_Catalunya', 'ca'), ("D'Hondt method", 'https://en.wikipedia.org/wiki/D%27Hondt_method', 'en')], 'criptografia': [('Cifrado César', 'https://es.wikipedia.org/wiki/Cifrado_C%C3%A9sar', 'es'), ('Xifratge de Cèsar', 'https://ca.wikipedia.org/wiki/Xifratge_de_C%C3%A8sar', 'ca'), ('Aritmètica modular', 'https://ca.wikipedia.org/wiki/Aritm%C3%A8tica_modular', 'ca'), ('Caesar cipher', 'https://en.wikipedia.org/wiki/Caesar_cipher', 'en')], 'rsa': [('RSA', 'https://es.wikipedia.org/wiki/RSA', 'es'), ('Criptografia de clau pública', 'https://ca.wikipedia.org/wiki/Criptografia_de_clau_p%C3%BAblica', 'ca'), ('Petit teorema de Fermat', 'https://ca.wikipedia.org/wiki/Petit_teorema_de_Fermat', 'ca'), ('RSA cryptosystem', 'https://en.wikipedia.org/wiki/RSA_cryptosystem', 'en')], 'digitos-control': [('Dígito de control', 'https://es.wikipedia.org/wiki/D%C3%ADgito_de_control', 'es'), ('Número de compte bancari internacional', 'https://ca.wikipedia.org/wiki/N%C3%BAmero_de_compte_bancari_internacional', 'ca'), ('Algoritme de Luhn', 'https://ca.wikipedia.org/wiki/Algoritme_de_Luhn', 'ca'), ('Check digit', 'https://en.wikipedia.org/wiki/Check_digit', 'en')], 'red-neuronal': [('Red neuronal artificial', 'https://es.wikipedia.org/wiki/Red_neuronal_artificial', 'es'), ('Xarxa neuronal artificial', 'https://ca.wikipedia.org/wiki/Xarxa_neuronal_artificial', 'ca'), ('But what is a neural network? (3Blue1Brown)', 'https://www.youtube.com/watch?v=aircAruvnKk', 'en')]}

CLASSE = {}
