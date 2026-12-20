"""Guia comuna (jocs_guia.py) de la secció «Física i joguines», primera part: rattleback,
baldufa que es capgira, levitró, pèndol doble, ona de pèndols i efecte Djanibékov.
Les xifres dels reptes surten de les simulacions mateixes (rattleback.js, tippe-top.js,
levitro.js, doble.js, ola.js, dzhani.js)."""

GUIA = {
    "rattleback": {
        "es": {
            "que": "Una pieza de madera alargada que, si la haces girar hacia un lado, gira tan tranquila; pero si la haces girar hacia el otro, se pone a cabecear, se para y acaba girando al revés.",
            "descobriras": "Cómo una pequeña asimetría de la masa convierte un movimiento en otro, y por qué sin rozamiento con la mesa no funcionaría.",
            "mates": "Rotación y momento de inercia, ejes principales, rodadura sin deslizar, oscilaciones acopladas, conservación de la energía.",
            "nivell": "Desde 4.º de ESO, como experiencia; las ecuaciones, en la universidad · 15 minutos",
            "reptes": [
                ("Con la piedra «Celta», pulsa «Girar ↻» y después «Girar ↺». ¿En qué sentido se da la vuelta? ¿Cuánto tarda?",
                 "Hacia ↻ (horario) gira sin problemas hasta pararse. Hacia ↺ (antihorario) empieza a cabecear de punta a punta, se frena y, a los 7 segundos más o menos, ya gira en sentido horario. Todas las piezas de la simulación prefieren el sentido horario."),
                ("Ahora, con la «Celta» quieta, prueba «Golpe en una punta» y luego «Golpe de lado». ¿Hacia dónde empieza a girar en cada caso?",
                 "Con el golpe en una punta (cabeceo) se pone a girar en sentido horario, y bastante. Con el golpe de lado (balanceo) gira un poco en sentido antihorario. El cabeceo y el balanceo empujan el giro en sentidos opuestos: esa es la clave de todo el juguete."),
                ("Elige «De los dos lados» y hazlo girar. ¿Cuántas veces cambia de sentido antes de pararse?",
                 "Varias decenas: el contador del mensaje va subiendo. En esta pieza la masa está torcida al revés que la forma de un modo que hace inestables los dos sentidos, y como frena poco, el giro pasa a cabeceo, el cabeceo a giro al revés, y así una y otra vez."),
            ],
            "vida": ["Puedes fabricar uno con una cuchara de plástico: corta el mango, ponla boca abajo y pega dos bolitas de plastilina en extremos opuestos, una a cada lado del eje largo. Si la torsión es la buena, se da la vuelta como la de la pantalla.",
                     "La idea de fondo, que un pequeño desajuste entre la forma y la masa acopla dos movimientos, aparece en muchos sitios: en una rueda mal equilibrada que hace vibrar el volante, o en los satélites, que hay que equilibrar con cuidado para que un giro no se convierta en otro."],
        },
        "ca": {
            "que": "Una peça de fusta allargada que, si la fas girar cap a un costat, gira la mar de tranquil·la; però si la fas girar cap a l'altre, es posa a capcinejar, s'atura i acaba girant al revés.",
            "descobriras": "Com una petita asimetria de la massa converteix un moviment en un altre, i per què sense fregament amb la taula no funcionaria.",
            "mates": "Rotació i moment d'inèrcia, eixos principals, rodolament sense lliscament, oscil·lacions acoblades, conservació de l'energia.",
            "nivell": "Des de 4t d'ESO, com a experiència; les equacions, a la universitat · 15 minuts",
            "reptes": [
                ("Amb la pedra «Celta», prem «Gira ↻» i després «Gira ↺». En quin sentit es capgira? Quant triga?",
                 "Cap a ↻ (horari) gira sense problemes fins que s'atura. Cap a ↺ (antihorari) comença a capcinejar de punta a punta, es frena i, als 7 segons més o menys, ja gira en sentit horari. Totes les peces de la simulació prefereixen el sentit horari."),
                ("Ara, amb la «Celta» quieta, prova «Cop a una punta» i després «Cop de costat». Cap on comença a girar en cada cas?",
                 "Amb el cop a una punta (capcineig) es posa a girar en sentit horari, i força. Amb el cop de costat (balanceig) gira una mica en sentit antihorari. El capcineig i el balanceig empenyen el gir en sentits oposats: aquesta és la clau de tota la joguina."),
                ("Tria «Dels dos costats» i fes-la girar. Quantes vegades canvia de sentit abans d'aturar-se?",
                 "Unes quantes desenes: el comptador del missatge va pujant. En aquesta peça la massa està torta respecte de la forma d'una manera que fa inestables els dos sentits, i com que frena poc, el gir passa a capcineig, el capcineig a gir al revés, i així una vegada i una altra."),
            ],
            "vida": ["En pots fer un amb una cullera de plàstic: talla'n el mànec, posa-la de cap per avall i enganxa-hi dues boletes de plastilina a extrems oposats, una a cada costat de l'eix llarg. Si la torsió és la bona, es capgira com la de la pantalla.",
                     "La idea de fons, que un petit desajust entre la forma i la massa acobla dos moviments, apareix a molts llocs: en una roda mal equilibrada que fa vibrar el volant, o en els satèl·lits, que cal equilibrar amb cura perquè un gir no es converteixi en un altre."],
        },
        "en": {
            "que": "An elongated piece of wood that spins quite happily one way; but spin it the other way and it starts to pitch, stops and ends up spinning backwards.",
            "descobriras": "How a small asymmetry in the mass turns one motion into another, and why it would not work without friction with the table.",
            "mates": "Rotation and moment of inertia, principal axes, rolling without slipping, coupled oscillations, conservation of energy.",
            "nivell": "From 4th ESO, as an experience; the equations, at university · 15 minutes",
            "reptes": [
                ("With the «Celt» stone, press «Spin ↻» and then «Spin ↺». Which way does it reverse? How long does it take?",
                 "Spun ↻ (clockwise) it turns smoothly until it stops. Spun ↺ (anticlockwise) it starts pitching end to end, slows down and, after about 7 seconds, it is spinning clockwise. All the pieces in the simulation prefer the clockwise direction."),
                ("Now, with the «Celt» at rest, try «Tap one end» and then «Tap the side». Which way does it start spinning each time?",
                 "Tapping an end (pitching) sets it spinning clockwise, quite fast. Tapping the side (rolling) makes it spin a little anticlockwise. Pitching and rolling push the spin in opposite directions: that is the key to the whole toy."),
                ("Choose «Both ways» and spin it. How many times does it change direction before stopping?",
                 "Several dozen: the counter in the message keeps going up. In this piece the mass is twisted relative to the shape in a way that makes both directions unstable, and since it hardly slows down, spin turns into pitching, pitching into reverse spin, and so on again and again."),
            ],
            "vida": ["You can make one from a plastic spoon: cut off the handle, turn it upside down and stick two small blobs of plasticine at opposite ends, one on each side of the long axis. If the twist is the right way round, it reverses like the one on screen.",
                     "The underlying idea, that a small mismatch between shape and mass couples two motions, turns up in many places: in an unbalanced wheel that makes the steering wheel shake, or in satellites, which have to be carefully balanced so that one rotation does not turn into another."],
        },
    },
    "tippe-top": {
        "es": {
            "que": "Una peonza con forma de bola cortada y un palito. La lanzas con la bola abajo y, en pocos segundos, se da la vuelta sola y acaba girando sobre el palito.",
            "descobriras": "Que el rozamiento, que normalmente frena, aquí es lo que hace subir el centro de masas, y que hay una cantidad que se conserva y predice con qué velocidad girará al final.",
            "mates": "Centro de masas, energía potencial y cinética de rotación, rozamiento, momento angular, cantidades que se conservan.",
            "nivell": "Desde 4.º de ESO; el balance de energía, en 1.º de BTL · 15 minutos",
            "reptes": [
                ("Baja la velocidad de giro de 5 en 5 y lánzala cada vez. ¿Cuál es el giro más lento con el que todavía se da la vuelta?",
                 "Unas 12 vueltas por segundo: con 12 se da la vuelta, justo, a los 10 segundos; con 11 se queda inclinada a medio camino. Con 13 tarda unos 6 s, y con 14, menos de 4."),
                ("Prueba 19 vueltas/s y luego el máximo, 32. ¿Con cuál se da la vuelta antes?",
                 "Con 19 se da la vuelta en unos 2,4 s, que es casi lo más rápido. Con 32 gira tan deprisa que el efecto giroscópico la mantiene derecha y no le da tiempo de darse la vuelta en los 12 s que dura la simulación: ni demasiado despacio ni demasiado deprisa."),
                ("Lánzala a 24 vueltas/s (150 en la gráfica) y fíjate en el giro final. ¿Con qué velocidad gira sobre el palito? ¿Por qué ha bajado?",
                 "Acaba girando a unos 80 de los 150 iniciales (casi la mitad). Una parte de la energía de rotación se ha usado para subir el centro de masas y otra se ha perdido en el rozamiento. Pero hay una cantidad que no cambia (la integral de Jellett) y que da exactamente 150 · 0,7/1,3 ≈ 81: lo explica «La explicación a fondo»."),
            ],
            "vida": ["Un huevo duro hace lo mismo: si lo haces girar muy deprisa tumbado sobre la mesa, se levanta y gira de punta. Un huevo crudo no lo hace, porque el líquido de dentro no gira con la cáscara: es una manera de distinguirlos sin romperlos.",
                     "Hay una foto famosa de Niels Bohr y Wolfgang Pauli, dos de los padres de la física cuántica, mirando con mucha atención una de estas peonzas. Explicar bien su movimiento costó décadas."],
        },
        "ca": {
            "que": "Una baldufa en forma de bola tallada i amb un bastonet. La llances amb la bola a sota i, en pocs segons, es capgira tota sola i acaba girant sobre el bastonet.",
            "descobriras": "Que el fregament, que normalment frena, aquí és el que fa pujar el centre de masses, i que hi ha una quantitat que es conserva i prediu a quina velocitat girarà al final.",
            "mates": "Centre de masses, energia potencial i cinètica de rotació, fregament, moment angular, quantitats que es conserven.",
            "nivell": "Des de 4t d'ESO; el balanç d'energia, a 1r de BTL · 15 minuts",
            "reptes": [
                ("Abaixa la velocitat de gir de 5 en 5 i llança-la cada vegada. Quin és el gir més lent amb què encara es capgira?",
                 "Unes 12 voltes per segon: amb 12 es capgira, just, als 10 segons; amb 11 es queda inclinada a mig camí. Amb 13 triga uns 6 s, i amb 14, menys de 4."),
                ("Prova 19 voltes/s i després el màxim, 32. Amb quin es capgira abans?",
                 "Amb 19 es capgira en uns 2,4 s, que és gairebé el més ràpid. Amb 32 gira tan de pressa que l'efecte giroscòpic la manté dreta i no té temps de capgirar-se en els 12 s que dura la simulació: ni massa a poc a poc ni massa de pressa."),
                ("Llança-la a 24 voltes/s (150 a la gràfica) i fixa't en el gir final. A quina velocitat gira sobre el bastonet? Per què ha baixat?",
                 "Acaba girant a uns 80 dels 150 inicials (gairebé la meitat). Una part de l'energia de rotació s'ha fet servir per pujar el centre de masses i una altra s'ha perdut en el fregament. Però hi ha una quantitat que no canvia (la integral de Jellett) i que dona exactament 150 · 0,7/1,3 ≈ 81: ho explica «L'explicació a fons»."),
            ],
            "vida": ["Un ou dur fa el mateix: si el fas girar molt de pressa ajagut sobre la taula, s'aixeca i gira de punta. Un ou cru no ho fa, perquè el líquid de dins no gira amb la closca: és una manera de distingir-los sense trencar-los.",
                     "Hi ha una foto famosa de Niels Bohr i Wolfgang Pauli, dos dels pares de la física quàntica, mirant amb molta atenció una d'aquestes baldufes. Explicar bé el seu moviment va costar dècades."],
        },
        "en": {
            "que": "A top shaped like a truncated ball with a little stem. You spin it ball-down and within a few seconds it turns itself over and ends up spinning on the stem.",
            "descobriras": "That friction, which usually slows things down, is here what lifts the centre of mass, and that a conserved quantity predicts how fast it will spin at the end.",
            "mates": "Centre of mass, potential and rotational kinetic energy, friction, angular momentum, conserved quantities.",
            "nivell": "From 4th ESO; the energy balance, in 1st BTL · 15 minutes",
            "reptes": [
                ("Lower the spin speed 5 at a time and launch it each time. What is the slowest spin at which it still turns over?",
                 "About 12 turns per second: at 12 it just turns over, after 10 seconds; at 11 it stays tilted halfway. At 13 it takes about 6 s, and at 14 less than 4."),
                ("Try 19 turns/s and then the maximum, 32. Which one turns over first?",
                 "At 19 it turns over in about 2.4 s, which is nearly the fastest. At 32 it spins so fast that the gyroscopic effect keeps it upright and it does not manage to turn over within the 12 s of the simulation: neither too slow nor too fast."),
                ("Launch it at 24 turns/s (150 on the graph) and look at the final spin. How fast does it spin on the stem? Why has it dropped?",
                 "It ends up spinning at about 80 of the initial 150 (almost half). Part of the rotational energy has gone into lifting the centre of mass and part has been lost to friction. But there is a quantity that does not change (Jellett's integral), and it gives exactly 150 · 0.7/1.3 ≈ 81: see «The explanation in depth»."),
            ],
            "vida": ["A hard-boiled egg does the same: spin it very fast lying on the table and it stands up and spins on its end. A raw egg does not, because the liquid inside does not turn with the shell: it is a way to tell them apart without breaking them.",
                     "There is a famous photo of Niels Bohr and Wolfgang Pauli, two of the founders of quantum physics, watching one of these tops very closely. Explaining its motion properly took decades."],
        },
    },
    "levitron": {
        "es": {
            "que": "Una peonza con un imán que flota en el aire sobre una base imantada, sin hilos ni trampas. Solo funciona si pesa lo justo y gira a la velocidad adecuada.",
            "descobriras": "Por qué con imanes quietos es imposible flotar de forma estable, y cómo el giro de la peonza se salta esa prohibición.",
            "mates": "Fuerza magnética y peso, equilibrio estable e inestable, energía potencial, giroscopio, decaimiento exponencial.",
            "nivell": "Desde 4.º de ESO, como experiencia; el equilibrio y la energía, en BTL · 15 minutos",
            "reptes": [
                ("Con el giro en 30 vueltas/s, prueba todos los pesos. ¿Con cuántas arandelas flota?",
                 "Con 4, 5, 6 o 7. Con 3 o menos sube a una altura donde no se aguanta por los lados y sale disparada hacia fuera; con 8 o más el imán no puede con ella y cae sobre la base. La franja verde del dibujo muestra lo estrecha que es la zona buena."),
                ("Con 5 arandelas, busca el giro más lento y el más rápido con los que flota.",
                 "La ventana de giro va de 15 a 35 vueltas por segundo. Por debajo, la peonza no es lo bastante giroscópica, se inclina y se da la vuelta. Por encima, su imán no tiene tiempo de seguir la dirección del campo y también cae."),
                ("Suéltala a 30 vueltas/s y cronometra cuánto flota. El aire reduce el giro a la mitad cada 28 segundos. ¿Lo cuadra?",
                 "El giro baja de forma exponencial, \\(\\omega = 30\\,e^{-t/40}\\) vueltas/s, y cae al pasar de 15: \\(t = 40 \\ln 2 \\approx 28\\) s. Con 35 vueltas/s aguanta \\(40 \\ln(35/15) \\approx 34\\) s. Es el mismo cálculo que el del periodo de semidesintegración."),
            ],
            "vida": ["Los trenes de levitación magnética no pueden quedarse flotando con imanes fijos, por el mismo teorema: usan electroimanes que se corrigen miles de veces por segundo, o el giro de las corrientes en superconductores.",
                     "Hay otra manera de saltarse el teorema: los materiales diamagnéticos, como el agua, son repelidos por los imanes. Con un imán muy potente se hizo flotar una rana viva (Andre Geim y Michael Berry, 1997), y Geim ganó años después el Nobel por otro trabajo, el grafeno."],
        },
        "ca": {
            "que": "Una baldufa amb un imant que sura a l'aire sobre una base imantada, sense fils ni trampes. Només funciona si pesa el just i gira a la velocitat adequada.",
            "descobriras": "Per què amb imants quiets és impossible surar de manera estable, i com el gir de la baldufa se salta aquesta prohibició.",
            "mates": "Força magnètica i pes, equilibri estable i inestable, energia potencial, giroscopi, decaïment exponencial.",
            "nivell": "Des de 4t d'ESO, com a experiència; l'equilibri i l'energia, a BTL · 15 minuts",
            "reptes": [
                ("Amb el gir a 30 voltes/s, prova tots els pesos. Amb quantes volanderes sura?",
                 "Amb 4, 5, 6 o 7. Amb 3 o menys puja a una alçada on no s'aguanta pels costats i surt disparada cap enfora; amb 8 o més l'imant no pot amb ella i cau sobre la base. La franja verda del dibuix mostra que la zona bona és molt estreta."),
                ("Amb 5 volanderes, busca el gir més lent i el més ràpid amb què sura.",
                 "La finestra de gir va de 15 a 35 voltes per segon. Per sota, la baldufa no és prou giroscòpica, s'inclina i es capgira. Per sobre, el seu imant no té temps de seguir la direcció del camp i també cau."),
                ("Deixa-la anar a 30 voltes/s i cronometra quant sura. L'aire redueix el gir a la meitat cada 28 segons. Hi quadra?",
                 "El gir baixa de manera exponencial, \\(\\omega = 30\\,e^{-t/40}\\) voltes/s, i cau en passar de 15: \\(t = 40 \\ln 2 \\approx 28\\) s. Amb 35 voltes/s aguanta \\(40 \\ln(35/15) \\approx 34\\) s. És el mateix càlcul que el del període de semidesintegració."),
            ],
            "vida": ["Els trens de levitació magnètica no poden quedar-se surant amb imants fixos, pel mateix teorema: fan servir electroimants que es corregeixen milers de vegades per segon, o les corrents dels superconductors.",
                     "Hi ha una altra manera de saltar-se el teorema: els materials diamagnètics, com l'aigua, són repel·lits pels imants. Amb un imant molt potent es va fer surar una granota viva (Andre Geim i Michael Berry, 1997), i Geim va guanyar anys després el Nobel per una altra feina, el grafè."],
        },
        "en": {
            "que": "A top with a magnet that floats in the air above a magnetic base, with no strings or tricks. It only works if it weighs just the right amount and spins at the right speed.",
            "descobriras": "Why stable floating with stationary magnets is impossible, and how the spinning top gets round that ban.",
            "mates": "Magnetic force and weight, stable and unstable equilibrium, potential energy, gyroscopes, exponential decay.",
            "nivell": "From 4th ESO, as an experience; equilibrium and energy, in BTL · 15 minutes",
            "reptes": [
                ("With the spin at 30 turns/s, try every weight. With how many washers does it float?",
                 "With 4, 5, 6 or 7. With 3 or fewer it rises to a height where it is not held sideways and shoots off to one side; with 8 or more the magnet cannot hold it and it falls onto the base. The green band in the drawing shows how narrow the good zone is."),
                ("With 5 washers, find the slowest and the fastest spin at which it floats.",
                 "The spin window runs from 15 to 35 turns per second. Below that, the top is not gyroscopic enough, tilts and flips over. Above it, its magnet does not have time to follow the direction of the field and it also falls."),
                ("Release it at 30 turns/s and time how long it floats. The air halves the spin every 28 seconds. Does it fit?",
                 "The spin decays exponentially, \\(\\omega = 30\\,e^{-t/40}\\) turns/s, and it falls when it drops below 15: \\(t = 40 \\ln 2 \\approx 28\\) s. At 35 turns/s it lasts \\(40 \\ln(35/15) \\approx 34\\) s. It is the same calculation as for a half-life."),
            ],
            "vida": ["Magnetic levitation trains cannot float on fixed magnets, because of the same theorem: they use electromagnets corrected thousands of times a second, or the currents in superconductors.",
                     "There is another way round the theorem: diamagnetic materials, like water, are repelled by magnets. With a very strong magnet a live frog was made to float (Andre Geim and Michael Berry, 1997), and years later Geim won the Nobel Prize for different work, on graphene."],
        },
    },
    "pendulo-doble": {
        "es": {
            "que": "Dos péndulos dobles que se sueltan casi desde el mismo sitio: la diferencia es de una milésima de grado. Al principio van juntos y, en pocos segundos, cada uno hace lo que quiere.",
            "descobriras": "Qué es el caos: un sistema sin nada de azar que, aun así, no se puede predecir a la larga.",
            "mates": "Ecuaciones del movimiento, conservación de la energía, sensibilidad a las condiciones iniciales, crecimiento exponencial y logaritmos.",
            "nivell": "Desde 3.º de ESO, como experiencia; el crecimiento exponencial, en 4.º y BTL · 15 minutos",
            "reptes": [
                ("Suéltalos desde la posición inicial con una diferencia de 0,001°. ¿Cuánto tardan en separarse del todo (más de medio metro)?",
                 "Unos 7 segundos. Hasta entonces las dos bolas parecen una sola; después, nada que ver."),
                ("Repite con 0,01° y con 0,1°. La diferencia es 10 y 100 veces mayor. ¿Se separan 10 y 100 veces antes?",
                 "No: con 0,01° se separan hacia los 6 s y con 0,1° hacia los 4,4 s. Multiplicar la diferencia por 100 solo adelanta la separación unos 2,7 s. Es la huella del crecimiento exponencial: la diferencia se multiplica por una cantidad fija cada segundo."),
                ("Arrastra la bola de abajo cerca del punto más bajo, con ángulos pequeños, y suéltalos. ¿Qué pasa ahora?",
                 "Siguen juntos todo el rato: con ángulos pequeños el péndulo doble es casi regular (dos oscilaciones acopladas) y no hay caos. El caos aparece cuando tiene energía suficiente para dar vueltas."),
            ],
            "vida": ["Por esto el tiempo atmosférico no se puede predecir más allá de una o dos semanas, por buenos que sean los ordenadores: cualquier error en los datos de hoy crece igual que la diferencia entre los dos péndulos.",
                     "El sistema solar también es caótico a escalas muy largas: los cálculos de Jacques Laskar muestran que la posición de los planetas interiores no se puede predecir más allá de unas decenas de millones de años."],
        },
        "ca": {
            "que": "Dos pèndols dobles que es deixen anar gairebé des del mateix lloc: la diferència és d'una mil·lèsima de grau. Al principi van junts i, en pocs segons, cadascun fa el que vol.",
            "descobriras": "Què és el caos: un sistema sense gens d'atzar que, tot i així, no es pot predir a la llarga.",
            "mates": "Equacions del moviment, conservació de l'energia, sensibilitat a les condicions inicials, creixement exponencial i logaritmes.",
            "nivell": "Des de 3r d'ESO, com a experiència; el creixement exponencial, a 4t i BTL · 15 minuts",
            "reptes": [
                ("Deixa'ls anar des de la posició inicial amb una diferència de 0,001°. Quant triguen a separar-se del tot (més de mig metre)?",
                 "Uns 7 segons. Fins aleshores les dues boles semblen una de sola; després, no s'hi assemblen gens."),
                ("Repeteix amb 0,01° i amb 0,1°. La diferència és 10 i 100 vegades més gran. Se separen 10 i 100 vegades abans?",
                 "No: amb 0,01° se separen cap als 6 s i amb 0,1° cap als 4,4 s. Multiplicar la diferència per 100 només avança la separació uns 2,7 s. És l'empremta del creixement exponencial: la diferència es multiplica per una quantitat fixa cada segon."),
                ("Arrossega la bola de sota a prop del punt més baix, amb angles petits, i deixa'ls anar. Què passa ara?",
                 "Continuen junts tota l'estona: amb angles petits el pèndol doble és gairebé regular (dues oscil·lacions acoblades) i no hi ha caos. El caos apareix quan té prou energia per fer voltes."),
            ],
            "vida": ["Per això el temps atmosfèric no es pot predir més enllà d'una o dues setmanes, per bons que siguin els ordinadors: qualsevol error a les dades d'avui creix igual que la diferència entre els dos pèndols.",
                     "El sistema solar també és caòtic a escales molt llargues: els càlculs de Jacques Laskar mostren que la posició dels planetes interiors no es pot predir més enllà d'unes desenes de milions d'anys."],
        },
        "en": {
            "que": "Two double pendulums released from almost the same place: the difference is a thousandth of a degree. At first they move together and, within a few seconds, each does its own thing.",
            "descobriras": "What chaos is: a system with no randomness at all that still cannot be predicted in the long run.",
            "mates": "Equations of motion, conservation of energy, sensitivity to initial conditions, exponential growth and logarithms.",
            "nivell": "From 3rd ESO, as an experience; exponential growth, in 4th ESO and BTL · 15 minutes",
            "reptes": [
                ("Release them from the starting position with a difference of 0.001°. How long until they are completely apart (more than half a metre)?",
                 "About 7 seconds. Until then the two bobs look like one; after that, nothing alike."),
                ("Repeat with 0.01° and with 0.1°. The difference is 10 and 100 times bigger. Do they separate 10 and 100 times sooner?",
                 "No: with 0.01° they separate at about 6 s and with 0.1° at about 4.4 s. Multiplying the difference by 100 only brings the separation forward by about 2.7 s. That is the fingerprint of exponential growth: the difference is multiplied by a fixed amount every second."),
                ("Drag the lower bob close to the lowest point, with small angles, and release them. What happens now?",
                 "They stay together the whole time: with small angles the double pendulum is almost regular (two coupled oscillations) and there is no chaos. Chaos appears when it has enough energy to swing over the top."),
            ],
            "vida": ["This is why the weather cannot be forecast more than a week or two ahead, however good the computers are: any error in today's data grows just like the difference between the two pendulums.",
                     "The solar system is chaotic too, on very long time scales: Jacques Laskar's calculations show that the positions of the inner planets cannot be predicted beyond a few tens of millions of years."],
        },
    },
    "ola-pendulos": {
        "es": {
            "que": "Quince péndulos de longitudes un poco distintas, colgados en fila y soltados a la vez. Forman serpientes, ondas, dos filas, tres grupos… y al minuto vuelven a estar alineados.",
            "descobriras": "Cómo el periodo de un péndulo depende de su longitud, y cómo unos simples desfases dibujan figuras que parecen moverse.",
            "mates": "Periodo del péndulo, raíz cuadrada, fracciones, fase y desfase, mínimo común múltiplo.",
            "nivell": "Desde 2.º de ESO, como experiencia; el periodo del péndulo, en 4.º de ESO · 10 minutos",
            "reptes": [
                ("Ponlos en marcha y fíjate en el reloj. ¿En qué segundo forman dos filas? ¿Y tres grupos? ¿Cuándo vuelven a estar todos alineados?",
                 "Dos filas a los 30 s; tres grupos a los 20 s y otra vez a los 40 s; todos alineados a los 60 s. En 60 s el primero hace 51 oscilaciones y el último 65, todas enteras."),
                ("El primer péndulo hace 51 oscilaciones en 60 s. ¿Cuánto mide? (Usa \\(T = 2\\pi\\sqrt{L/g}\\) con g = 9,81 m/s².)",
                 "T = 60/51 ≈ 1,176 s y L = g · (T/2π)² ≈ 0,344 m, unos 34 cm. El último, con 65 oscilaciones, mide unos 21 cm. Para hacer el triple de oscilaciones haría falta un péndulo nueve veces más corto."),
                ("¿Cuántas oscilaciones ha hecho el octavo péndulo a los 30 s? ¿Y el noveno? ¿Por qué quedan en filas opuestas?",
                 "El octavo hace 58 en 60 s, así que 29 en 30 s: está donde empezó. El noveno hace 59, así que 29,5: media oscilación, en el lado contrario. Los pares y los impares quedan en dos filas."),
            ],
            "vida": ["Las luces de Navidad que parecen correr por un cable no se mueven: se encienden con un desfase, igual que estos péndulos. Y las ruedas de los coches que en las películas parecen girar hacia atrás son el mismo efecto con el ritmo de la cámara.",
                     "Al afinar una guitarra se oyen batidos: dos cuerdas casi iguales se desfasan y vuelven a coincidir, y el sonido sube y baja de volumen. Cuanto más lentos son los batidos, más cerca está la afinación."],
        },
        "ca": {
            "que": "Quinze pèndols de llargades una mica diferents, penjats en fila i deixats anar alhora. Formen serps, ones, dues files, tres grups… i al cap d'un minut tornen a estar alineats.",
            "descobriras": "Com el període d'un pèndol depèn de la seva llargada, i com uns simples desfasaments dibuixen figures que semblen moure's.",
            "mates": "Període del pèndol, arrel quadrada, fraccions, fase i desfasament, mínim comú múltiple.",
            "nivell": "Des de 2n d'ESO, com a experiència; el període del pèndol, a 4t d'ESO · 10 minuts",
            "reptes": [
                ("Posa'ls en marxa i fixa't en el rellotge. En quin segon formen dues files? I tres grups? Quan tornen a estar tots alineats?",
                 "Dues files als 30 s; tres grups als 20 s i un altre cop als 40 s; tots alineats als 60 s. En 60 s el primer fa 51 oscil·lacions i l'últim 65, totes senceres."),
                ("El primer pèndol fa 51 oscil·lacions en 60 s. Quant fa? (Fes servir \\(T = 2\\pi\\sqrt{L/g}\\) amb g = 9,81 m/s².)",
                 "T = 60/51 ≈ 1,176 s i L = g · (T/2π)² ≈ 0,344 m, uns 34 cm. L'últim, amb 65 oscil·lacions, fa uns 21 cm. Per fer el triple d'oscil·lacions caldria un pèndol nou vegades més curt."),
                ("Quantes oscil·lacions ha fet el vuitè pèndol als 30 s? I el novè? Per què queden en files oposades?",
                 "El vuitè en fa 58 en 60 s, és a dir, 29 en 30 s: és on va començar. El novè en fa 59, és a dir, 29,5: mitja oscil·lació, al costat contrari. Els parells i els senars queden en dues files."),
            ],
            "vida": ["Els llums de Nadal que semblen córrer per un cable no es mouen: s'encenen amb un desfasament, igual que aquests pèndols. I les rodes dels cotxes que a les pel·lícules semblen girar cap enrere són el mateix efecte amb el ritme de la càmera.",
                     "Quan s'afina una guitarra se senten batecs: dues cordes gairebé iguals es desfasen i tornen a coincidir, i el so puja i baixa de volum. Com més lents són els batecs, més a prop és l'afinació."],
        },
        "en": {
            "que": "Fifteen pendulums of slightly different lengths, hung in a row and released together. They form snakes, waves, two rows, three groups… and after a minute they are in line again.",
            "descobriras": "How a pendulum's period depends on its length, and how simple phase differences draw patterns that seem to move.",
            "mates": "The period of a pendulum, square roots, fractions, phase and phase difference, lowest common multiple.",
            "nivell": "From 2nd ESO, as an experience; the pendulum period, in 4th ESO · 10 minutes",
            "reptes": [
                ("Start them and watch the clock. At what second do they form two rows? And three groups? When are they all in line again?",
                 "Two rows at 30 s; three groups at 20 s and again at 40 s; all in line at 60 s. In 60 s the first one makes 51 swings and the last one 65, all whole numbers."),
                ("The first pendulum makes 51 swings in 60 s. How long is it? (Use \\(T = 2\\pi\\sqrt{L/g}\\) with g = 9.81 m/s².)",
                 "T = 60/51 ≈ 1.176 s and L = g · (T/2π)² ≈ 0.344 m, about 34 cm. The last one, with 65 swings, is about 21 cm. To make three times as many swings you would need a pendulum nine times shorter."),
                ("How many swings has the eighth pendulum made at 30 s? And the ninth? Why are they in opposite rows?",
                 "The eighth makes 58 in 60 s, so 29 in 30 s: it is back where it started. The ninth makes 59, so 29.5: half a swing, on the opposite side. Even and odd pendulums end up in two rows."),
            ],
            "vida": ["Christmas lights that seem to run along a wire do not move: they light up with a phase delay, just like these pendulums. And car wheels that seem to turn backwards in films are the same effect with the camera's frame rate.",
                     "When you tune a guitar you hear beats: two almost equal strings drift out of phase and back in, and the sound swells and fades. The slower the beats, the closer the tuning."],
        },
    },
    "efecto-dzhanibekov": {
        "es": {
            "que": "Un libro que gira en el espacio, sin nada que lo toque. Alrededor de dos de sus ejes gira tan tranquilo; alrededor del tercero, da media vuelta cada cierto tiempo.",
            "descobriras": "Que todo objeto tiene tres ejes de giro especiales, y por qué el del medio es inestable.",
            "mates": "Momento de inercia, ejes principales, conservación de la energía y del momento angular, estabilidad.",
            "nivell": "Desde 4.º de ESO, como experiencia; las ecuaciones de Euler, en la universidad · 10 minutos",
            "reptes": [
                ("Pon el libro a girar alrededor de cada uno de los tres ejes. ¿Alrededor de cuál da volteretas?",
                 "Solo alrededor del eje intermedio. Alrededor del largo y del corto sigue girando igual: la pequeña perturbación inicial no crece."),
                ("Pruébalo en casa: lanza al aire un libro con una goma, o un móvil con funda, girando alrededor de cada eje. ¿Pasa lo mismo?",
                 "Sí. Girando alrededor del eje que atraviesa la portada o del que va a lo largo del lomo cae limpio; girando alrededor del eje intermedio (el que va de lado a lado de la tapa, paralelo a las líneas del texto) casi siempre da además media vuelta. Mejor encima de una cama."),
                ("El satélite Explorer 1 (1958) giraba alrededor de su eje largo y, al perder energía por las antenas flexibles, acabó dando tumbos. ¿Alrededor de qué eje acaba girando un objeto que pierde energía?",
                 "Alrededor del de mayor momento de inercia (en el libro, el eje corto, el que atraviesa la portada). Con el momento angular fijo, la energía de rotación es \\(L^2/(2I)\\): es mínima cuando \\(I\\) es máxima, y ahí acaba un objeto que va perdiendo energía."),
            ],
            "vida": ["Los ingenieros de satélites tienen muy en cuenta este efecto desde el Explorer 1: un satélite que se estabiliza girando debe hacerlo alrededor del eje de mayor momento de inercia, o llevar sistemas que corrijan el giro.",
                     "Los saltadores de trampolín y las gimnastas lo aprovechan sin saberlo: con un pequeño movimiento de brazos durante un mortal, el giro alrededor del eje intermedio les añade un tirabuzón."],
        },
        "ca": {
            "que": "Un llibre que gira a l'espai, sense res que el toqui. Al voltant de dos dels seus eixos gira la mar de tranquil; al voltant del tercer, fa mitja volta cada cert temps.",
            "descobriras": "Que tot objecte té tres eixos de gir especials, i per què el del mig és inestable.",
            "mates": "Moment d'inèrcia, eixos principals, conservació de l'energia i del moment angular, estabilitat.",
            "nivell": "Des de 4t d'ESO, com a experiència; les equacions d'Euler, a la universitat · 10 minuts",
            "reptes": [
                ("Posa el llibre a girar al voltant de cadascun dels tres eixos. Al voltant de quin fa tombarelles?",
                 "Només al voltant de l'eix intermedi. Al voltant del llarg i del curt continua girant igual: la petita pertorbació inicial no creix."),
                ("Prova-ho a casa: llança enlaire un llibre amb una goma, o un mòbil amb funda, girant al voltant de cada eix. Passa el mateix?",
                 "Sí. Girant al voltant de l'eix que travessa la portada o del que va al llarg del llom cau net; girant al voltant de l'eix intermedi (el que va de banda a banda de la tapa, paral·lel a les línies del text) gairebé sempre fa a més mitja volta. Millor a sobre d'un llit."),
                ("El satèl·lit Explorer 1 (1958) girava al voltant del seu eix llarg i, en perdre energia per les antenes flexibles, va acabar fent tombs. Al voltant de quin eix acaba girant un objecte que perd energia?",
                 "Al voltant del de moment d'inèrcia més gran (en el llibre, l'eix curt, el que travessa la portada). Amb el moment angular fix, l'energia de rotació és \\(L^2/(2I)\\): és mínima quan \\(I\\) és màxima, i és allà on acaba un objecte que va perdent energia."),
            ],
            "vida": ["Els enginyers de satèl·lits tenen molt en compte aquest efecte des de l'Explorer 1: un satèl·lit que s'estabilitza girant ho ha de fer al voltant de l'eix de moment d'inèrcia més gran, o portar sistemes que corregeixin el gir.",
                     "Els saltadors de trampolí i les gimnastes ho aprofiten sense saber-ho: amb un petit moviment de braços durant un salt mortal, el gir al voltant de l'eix intermedi els afegeix una barrina."],
        },
        "en": {
            "que": "A book spinning in space, with nothing touching it. About two of its axes it spins quite steadily; about the third, it flips half over every so often.",
            "descobriras": "That every object has three special spin axes, and why the middle one is unstable.",
            "mates": "Moment of inertia, principal axes, conservation of energy and angular momentum, stability.",
            "nivell": "From 4th ESO, as an experience; Euler's equations, at university · 10 minutes",
            "reptes": [
                ("Set the book spinning about each of the three axes. About which one does it flip?",
                 "Only about the intermediate axis. About the long and the short axes it keeps spinning the same way: the small initial wobble does not grow."),
                ("Try it at home: toss a book with a rubber band round it, or a phone in a case, spinning about each axis. Does the same happen?",
                 "Yes. Spinning about the axis through the cover or along the spine it lands cleanly; spinning about the intermediate axis (the one running across the cover, parallel to the lines of text) it nearly always adds a half turn. Best done over a bed."),
                ("The Explorer 1 satellite (1958) spun about its long axis and, losing energy through its flexible antennas, ended up tumbling. About which axis does an object that loses energy end up spinning?",
                 "About the one with the largest moment of inertia (for the book, the short axis through the cover). With fixed angular momentum, the rotational energy is \\(L^2/(2I)\\): it is smallest when \\(I\\) is largest, and that is where an object losing energy ends up."),
            ],
            "vida": ["Satellite engineers have taken this effect into account ever since Explorer 1: a spin-stabilised satellite must spin about its axis of largest moment of inertia, or carry systems that correct its spin.",
                     "Divers and gymnasts use it without knowing: with a small arm movement during a somersault, the spin about the intermediate axis adds a twist."],
        },
    },
}

FONS = {
    "rattleback": {
        "es": r"""
      <h3>Rodar sin deslizar</h3>
      <p>La base del rattleback es un trozo de elipsoide de semiejes \(a > b > c\). Mientras está sobre la mesa, el punto de contacto \(P\) no resbala: su velocidad es cero. Si \(\vec v_G\) es la velocidad del centro de masas, \(\vec\omega\) la velocidad angular y \(\vec r\) el vector del centro de masas a \(P\), \[\vec v_G + \vec\omega \times \vec r = \vec 0.\] Esta ligadura es la que hace posible todo: el rozamiento estático con la mesa transmite fuerzas sin gastar energía. Sin rozamiento, el giro y el cabeceo no se comunicarían.</p>
      <h3>La masa torcida</h3>
      <p>El tensor de inercia tiene tres ejes principales. En un rattleback, los ejes horizontales de la masa están girados un ángulo pequeño \(\delta\) respecto de los ejes de curvatura de la base (en la simulación, \(\delta = -0{,}08\) rad, unos 4,6°). Eso hace que el tensor, escrito en los ejes de la forma, tenga un término cruzado \[I_{xy} = (I_1 - I_2)\,\sin\delta\cos\delta \ne 0,\] que acopla el cabeceo (giro alrededor del eje corto horizontal) con el balanceo (alrededor del eje largo) y con el giro vertical.</p>
      <h3>Cabeceo y balanceo empujan en sentidos opuestos</h3>
      <p>Para oscilaciones pequeñas, Keith Moffatt y Tadashi Tokieda (2008) demostraron que la velocidad de giro \(\Omega\) cambia, en promedio, como \[\dot\Omega \approx K\,\big(A_{\text{cab}}^2 - A_{\text{bal}}^2\big),\] donde \(A_{\text{cab}}\) y \(A_{\text{bal}}\) son las amplitudes del cabeceo y del balanceo y \(K\) es proporcional a \(\sin 2\delta\). Por eso un golpe en la punta hace girar hacia un lado y un golpe de lado, hacia el otro: es lo que ves en los dos retos.</p>
      <h3>Por qué se invierte</h3>
      <p>Al girar en el sentido «malo», el giro excita el cabeceo, que crece de forma exponencial; el cabeceo, por la fórmula de arriba, frena el giro y lo acaba invirtiendo. En el sentido «bueno» el cabeceo se amortigua. La energía total no aumenta: solo pasa de una forma de movimiento a otra (y se pierde poco a poco por el aire). La simulación integra las ecuaciones completas del sólido rígido con la ligadura de rodadura, con el método de Runge-Kutta.</p>
""",
        "ca": r"""
      <h3>Rodolar sense lliscar</h3>
      <p>La base del rattleback és un tros d'el·lipsoide de semieixos \(a > b > c\). Mentre és sobre la taula, el punt de contacte \(P\) no rellisca: la seva velocitat és zero. Si \(\vec v_G\) és la velocitat del centre de masses, \(\vec\omega\) la velocitat angular i \(\vec r\) el vector del centre de masses a \(P\), \[\vec v_G + \vec\omega \times \vec r = \vec 0.\] Aquesta lligadura és la que ho fa possible tot: el fregament estàtic amb la taula transmet forces sense gastar energia. Sense fregament, el gir i el capcineig no es comunicarien.</p>
      <h3>La massa torta</h3>
      <p>El tensor d'inèrcia té tres eixos principals. En un rattleback, els eixos horitzontals de la massa estan girats un angle petit \(\delta\) respecte dels eixos de curvatura de la base (a la simulació, \(\delta = -0{,}08\) rad, uns 4,6°). Això fa que el tensor, escrit en els eixos de la forma, tingui un terme creuat \[I_{xy} = (I_1 - I_2)\,\sin\delta\cos\delta \ne 0,\] que acobla el capcineig (gir al voltant de l'eix curt horitzontal) amb el balanceig (al voltant de l'eix llarg) i amb el gir vertical.</p>
      <h3>Capcineig i balanceig empenyen en sentits oposats</h3>
      <p>Per a oscil·lacions petites, Keith Moffatt i Tadashi Tokieda (2008) van demostrar que la velocitat de gir \(\Omega\) canvia, de mitjana, com \[\dot\Omega \approx K\,\big(A_{\text{cap}}^2 - A_{\text{bal}}^2\big),\] on \(A_{\text{cap}}\) i \(A_{\text{bal}}\) són les amplituds del capcineig i del balanceig i \(K\) és proporcional a \(\sin 2\delta\). Per això un cop a la punta fa girar cap a un costat i un cop de costat, cap a l'altre: és el que veus en els dos reptes.</p>
      <h3>Per què s'inverteix</h3>
      <p>En girar en el sentit «dolent», el gir excita el capcineig, que creix de manera exponencial; el capcineig, per la fórmula de dalt, frena el gir i l'acaba invertint. En el sentit «bo» el capcineig s'esmorteeix. L'energia total no augmenta: només passa d'una forma de moviment a una altra (i es perd a poc a poc per l'aire). La simulació integra les equacions completes del sòlid rígid amb la lligadura de rodolament, amb el mètode de Runge-Kutta.</p>
""",
        "en": r"""
      <h3>Rolling without slipping</h3>
      <p>The base of the rattleback is a piece of an ellipsoid with semi-axes \(a > b > c\). While it is on the table, the contact point \(P\) does not slip: its velocity is zero. If \(\vec v_G\) is the velocity of the centre of mass, \(\vec\omega\) the angular velocity and \(\vec r\) the vector from the centre of mass to \(P\), \[\vec v_G + \vec\omega \times \vec r = \vec 0.\] This constraint is what makes everything possible: static friction with the table transmits forces without using up energy. Without friction, spinning and pitching would not communicate.</p>
      <h3>The twisted mass</h3>
      <p>The inertia tensor has three principal axes. In a rattleback, the horizontal axes of the mass are turned by a small angle \(\delta\) relative to the curvature axes of the base (in the simulation, \(\delta = -0.08\) rad, about 4.6°). As a result the tensor, written in the axes of the shape, has a cross term \[I_{xy} = (I_1 - I_2)\,\sin\delta\cos\delta \ne 0,\] which couples pitching (rotation about the short horizontal axis) with rolling (about the long axis) and with the vertical spin.</p>
      <h3>Pitching and rolling push opposite ways</h3>
      <p>For small oscillations, Keith Moffatt and Tadashi Tokieda (2008) showed that the spin rate \(\Omega\) changes, on average, as \[\dot\Omega \approx K\,\big(A_{\text{pitch}}^2 - A_{\text{roll}}^2\big),\] where \(A_{\text{pitch}}\) and \(A_{\text{roll}}\) are the amplitudes of pitching and rolling and \(K\) is proportional to \(\sin 2\delta\). That is why a tap on the end makes it spin one way and a tap on the side, the other way: it is what you see in the two challenges.</p>
      <h3>Why it reverses</h3>
      <p>Spinning the «wrong» way, the spin excites pitching, which grows exponentially; pitching, by the formula above, slows the spin and eventually reverses it. Spinning the «right» way, the pitching dies out. The total energy does not increase: it just passes from one kind of motion to another (and is slowly lost to the air). The simulation integrates the full rigid-body equations with the rolling constraint, using the Runge-Kutta method.</p>
""",
    },
    "tippe-top": {
        "es": r"""
      <h3>La peonza</h3>
      <p>Es una esfera de radio \(R\) con el centro de masas \(G\) a una distancia \(a = \alpha R\) por debajo del centro geométrico (en la simulación, \(R = 2\) cm y \(\alpha = 0{,}3\)). Al darse la vuelta, \(G\) pasa de estar a \(R - a\) de la mesa a estar a \(R + a\): sube \(2a = 1{,}2\) cm. La energía potencial aumenta \(\Delta U = 2Mga\).</p>
      <h3>De dónde sale la energía</h3>
      <p>Al principio la peonza tiene energía de rotación \(\tfrac12 I_3\omega_0^2\). Mientras está inclinada, el punto de contacto resbala sobre la mesa y la fuerza de rozamiento \(\vec F = -\mu N\,\hat v_P\) hace un momento respecto de \(G\) que, a la vez, frena el giro y aumenta la inclinación. Una parte de la energía de rotación se convierte en energía potencial y otra se pierde como calor. Sin rozamiento (\(\mu = 0\)) la inclinación no cambia nunca: pruébalo con la casilla.</p>
      <h3>La integral de Jellett</h3>
      <p>Aunque el rozamiento cambia el momento angular \(\vec L\), John Jellett descubrió en 1872 una cantidad que no cambia: \[\lambda = \vec L \cdot \vec r_{GP},\] el producto escalar del momento angular por el vector de \(G\) al punto de contacto. (El momento del rozamiento es perpendicular a \(\vec r_{GP}\), y eso basta.) Al empezar, girando derecha con velocidad \(\omega_0\), \(\lambda = -(R - a)\,I_3\omega_0\). Al final, girando sobre el palito, \(\lambda = -(R + a)\,I_3\omega_f\). Igualando, \[\omega_f = \omega_0\,\frac{1 - \alpha}{1 + \alpha} = 150 \cdot \frac{0{,}7}{1{,}3} \approx 81\ \text{rad/s},\] que es lo que da la simulación.</p>
      <h3>Cuándo se da la vuelta</h3>
      <p>No basta con girar: hace falta que \(1 - \alpha < I_3/I_1 < 1 + \alpha\), donde \(I_1\) e \(I_3\) son los momentos de inercia respecto de \(G\) (perpendicular y a lo largo del eje). Además, la velocidad tiene que ser suficiente para que la peonza sea giroscópica; si es enorme, la inclinación sube tan despacio que tarda mucho. La simulación resuelve las ecuaciones del sólido rígido con la fuerza normal y el rozamiento de deslizamiento, con el método de Runge-Kutta.</p>
""",
        "ca": r"""
      <h3>La baldufa</h3>
      <p>És una esfera de radi \(R\) amb el centre de masses \(G\) a una distància \(a = \alpha R\) per sota del centre geomètric (a la simulació, \(R = 2\) cm i \(\alpha = 0{,}3\)). En capgirar-se, \(G\) passa d'estar a \(R - a\) de la taula a estar a \(R + a\): puja \(2a = 1{,}2\) cm. L'energia potencial augmenta \(\Delta U = 2Mga\).</p>
      <h3>D'on surt l'energia</h3>
      <p>Al principi la baldufa té energia de rotació \(\tfrac12 I_3\omega_0^2\). Mentre és inclinada, el punt de contacte rellisca sobre la taula i la força de fregament \(\vec F = -\mu N\,\hat v_P\) fa un moment respecte de \(G\) que, alhora, frena el gir i augmenta la inclinació. Una part de l'energia de rotació es converteix en energia potencial i una altra es perd com a calor. Sense fregament (\(\mu = 0\)) la inclinació no canvia mai: prova-ho amb la casella.</p>
      <h3>La integral de Jellett</h3>
      <p>Tot i que el fregament canvia el moment angular \(\vec L\), John Jellett va descobrir el 1872 una quantitat que no canvia: \[\lambda = \vec L \cdot \vec r_{GP},\] el producte escalar del moment angular pel vector de \(G\) al punt de contacte. (El moment del fregament és perpendicular a \(\vec r_{GP}\), i això n'hi ha prou.) En començar, girant dreta amb velocitat \(\omega_0\), \(\lambda = -(R - a)\,I_3\omega_0\). Al final, girant sobre el bastonet, \(\lambda = -(R + a)\,I_3\omega_f\). Igualant, \[\omega_f = \omega_0\,\frac{1 - \alpha}{1 + \alpha} = 150 \cdot \frac{0{,}7}{1{,}3} \approx 81\ \text{rad/s},\] que és el que dona la simulació.</p>
      <h3>Quan es capgira</h3>
      <p>No n'hi ha prou amb girar: cal que \(1 - \alpha < I_3/I_1 < 1 + \alpha\), on \(I_1\) i \(I_3\) són els moments d'inèrcia respecte de \(G\) (perpendicular i al llarg de l'eix). A més, la velocitat ha de ser prou gran perquè la baldufa sigui giroscòpica; si és enorme, la inclinació puja tan a poc a poc que triga molt. La simulació resol les equacions del sòlid rígid amb la força normal i el fregament de lliscament, amb el mètode de Runge-Kutta.</p>
""",
        "en": r"""
      <h3>The top</h3>
      <p>It is a sphere of radius \(R\) with its centre of mass \(G\) a distance \(a = \alpha R\) below the geometric centre (in the simulation, \(R = 2\) cm and \(\alpha = 0.3\)). When it turns over, \(G\) goes from \(R - a\) above the table to \(R + a\): it rises by \(2a = 1.2\) cm. The potential energy increases by \(\Delta U = 2Mga\).</p>
      <h3>Where the energy comes from</h3>
      <p>At the start the top has rotational energy \(\tfrac12 I_3\omega_0^2\). While it is tilted, the contact point slides on the table and the friction force \(\vec F = -\mu N\,\hat v_P\) exerts a torque about \(G\) that both slows the spin and increases the tilt. Part of the rotational energy becomes potential energy and part is lost as heat. Without friction (\(\mu = 0\)) the tilt never changes: try it with the checkbox.</p>
      <h3>Jellett's integral</h3>
      <p>Although friction changes the angular momentum \(\vec L\), John Jellett discovered in 1872 a quantity that does not change: \[\lambda = \vec L \cdot \vec r_{GP},\] the dot product of the angular momentum with the vector from \(G\) to the contact point. (The friction torque is perpendicular to \(\vec r_{GP}\), and that is enough.) At the start, spinning upright at \(\omega_0\), \(\lambda = -(R - a)\,I_3\omega_0\). At the end, spinning on the stem, \(\lambda = -(R + a)\,I_3\omega_f\). Equating, \[\omega_f = \omega_0\,\frac{1 - \alpha}{1 + \alpha} = 150 \cdot \frac{0.7}{1.3} \approx 81\ \text{rad/s},\] which is what the simulation gives.</p>
      <h3>When it turns over</h3>
      <p>Spinning is not enough: you need \(1 - \alpha < I_3/I_1 < 1 + \alpha\), where \(I_1\) and \(I_3\) are the moments of inertia about \(G\) (perpendicular to and along the axis). The speed must also be high enough for the top to be gyroscopic; if it is huge, the tilt grows so slowly that it takes a long time. The simulation solves the rigid-body equations with the normal force and sliding friction, using the Runge-Kutta method.</p>
""",
    },
    "levitron": {
        "es": r"""
      <h3>El teorema de Earnshaw</h3>
      <p>Un imán pequeño con momento magnético \(\vec\mu\) fijo en un campo \(\vec B\) tiene energía \(U = -\vec\mu\cdot\vec B + mgz\). Cada componente de \(\vec B\) cumple la ecuación de Laplace, \(\nabla^2 B_i = 0\), así que \(U\) también: una función armónica no tiene mínimos, solo puntos de silla. Samuel Earnshaw lo demostró en 1842: con imanes (o cargas) quietos no hay equilibrio estable.</p>
      <h3>El giro cambia las reglas</h3>
      <p>Si la peonza gira deprisa, su eje sigue la dirección del campo (como un giroscopio que precesa alrededor de \(\vec B\)), con el imán en sentido contrario al de la base. Entonces la energía es \[U = \mu\,|\vec B| + mgz,\] y \(|\vec B|\) no es armónica: puede tener un mínimo. Para eso el giro tiene que estar en una ventana: lo bastante rápido para que la peonza no se dé la vuelta y lo bastante lento para que su eje pueda seguir al campo (en la simulación, de 15 a 35 vueltas/s).</p>
      <h3>La ventana de alturas</h3>
      <p>Cerca del eje de la base, si \(B(z)\) es el campo en el eje, \[|\vec B|(\rho, z) \approx B(z) + \frac{\rho^2}{4}\left(\frac{B'(z)^2}{2B(z)} - B''(z)\right).\] La peonza está en equilibrio donde \(\mu |B'(z)| = mg\). Es estable hacia arriba y hacia abajo si \(B'' > 0\), y hacia los lados si \(B'^2 > 2BB''\). Las dos condiciones a la vez solo se cumplen en una franja estrecha de alturas, y por eso el peso tiene que ser justo: con 4 a 7 arandelas, la peonza de la simulación flota entre 37 y 39 mm.</p>
      <h3>El frenado del aire</h3>
      <p>El rozamiento del aire es proporcional a la velocidad de giro, así que \(\omega(t) = \omega_0 e^{-t/\tau}\), con \(\tau = 40\) s en la simulación. La peonza cae cuando \(\omega\) baja del mínimo: \(t = \tau \ln(\omega_0/\omega_{\min})\). Michael Berry explicó toda esta física en 1996.</p>
""",
        "ca": r"""
      <h3>El teorema d'Earnshaw</h3>
      <p>Un imant petit amb moment magnètic \(\vec\mu\) fix en un camp \(\vec B\) té energia \(U = -\vec\mu\cdot\vec B + mgz\). Cada component de \(\vec B\) compleix l'equació de Laplace, \(\nabla^2 B_i = 0\), de manera que \(U\) també: una funció harmònica no té mínims, només punts de sella. Samuel Earnshaw ho va demostrar el 1842: amb imants (o càrregues) quiets no hi ha equilibri estable.</p>
      <h3>El gir canvia les regles</h3>
      <p>Si la baldufa gira de pressa, el seu eix segueix la direcció del camp (com un giroscopi que precessa al voltant de \(\vec B\)), amb l'imant en sentit contrari al de la base. Aleshores l'energia és \[U = \mu\,|\vec B| + mgz,\] i \(|\vec B|\) no és harmònica: pot tenir un mínim. Per això el gir ha de ser dins d'una finestra: prou ràpid perquè la baldufa no es capgiri i prou lent perquè el seu eix pugui seguir el camp (a la simulació, de 15 a 35 voltes/s).</p>
      <h3>La finestra d'alçades</h3>
      <p>A prop de l'eix de la base, si \(B(z)\) és el camp a l'eix, \[|\vec B|(\rho, z) \approx B(z) + \frac{\rho^2}{4}\left(\frac{B'(z)^2}{2B(z)} - B''(z)\right).\] La baldufa és en equilibri on \(\mu |B'(z)| = mg\). És estable cap amunt i cap avall si \(B'' > 0\), i cap als costats si \(B'^2 > 2BB''\). Les dues condicions alhora només es compleixen en una franja estreta d'alçades, i per això el pes ha de ser el just: amb 4 a 7 volanderes, la baldufa de la simulació sura entre 37 i 39 mm.</p>
      <h3>La frenada de l'aire</h3>
      <p>El fregament de l'aire és proporcional a la velocitat de gir, de manera que \(\omega(t) = \omega_0 e^{-t/\tau}\), amb \(\tau = 40\) s a la simulació. La baldufa cau quan \(\omega\) baixa del mínim: \(t = \tau \ln(\omega_0/\omega_{\min})\). Michael Berry va explicar tota aquesta física el 1996.</p>
""",
        "en": r"""
      <h3>Earnshaw's theorem</h3>
      <p>A small magnet with a fixed magnetic moment \(\vec\mu\) in a field \(\vec B\) has energy \(U = -\vec\mu\cdot\vec B + mgz\). Each component of \(\vec B\) satisfies Laplace's equation, \(\nabla^2 B_i = 0\), so \(U\) does too: a harmonic function has no minima, only saddle points. Samuel Earnshaw proved it in 1842: with stationary magnets (or charges) there is no stable equilibrium.</p>
      <h3>Spinning changes the rules</h3>
      <p>If the top spins fast, its axis follows the direction of the field (like a gyroscope precessing about \(\vec B\)), with its magnet opposing the base. Then the energy is \[U = \mu\,|\vec B| + mgz,\] and \(|\vec B|\) is not harmonic: it can have a minimum. For that, the spin must lie in a window: fast enough for the top not to flip over, and slow enough for its axis to follow the field (in the simulation, 15 to 35 turns/s).</p>
      <h3>The height window</h3>
      <p>Near the axis of the base, if \(B(z)\) is the field on the axis, \[|\vec B|(\rho, z) \approx B(z) + \frac{\rho^2}{4}\left(\frac{B'(z)^2}{2B(z)} - B''(z)\right).\] The top is in equilibrium where \(\mu |B'(z)| = mg\). It is stable up and down if \(B'' > 0\), and sideways if \(B'^2 > 2BB''\). Both conditions hold together only in a narrow band of heights, which is why the weight has to be just right: with 4 to 7 washers, the simulated top floats between 37 and 39 mm.</p>
      <h3>Air drag</h3>
      <p>Air drag is proportional to the spin rate, so \(\omega(t) = \omega_0 e^{-t/\tau}\), with \(\tau = 40\) s in the simulation. The top falls when \(\omega\) drops below the minimum: \(t = \tau \ln(\omega_0/\omega_{\min})\). Michael Berry explained all this physics in 1996.</p>
""",
    },
    "pendulo-doble": {
        "es": r"""
      <h3>Las ecuaciones</h3>
      <p>Con dos varillas de longitud \(\ell\) y dos masas \(m\) iguales, y los ángulos \(\theta_1\), \(\theta_2\) medidos desde la vertical, la energía es \[E = m\ell^2\left(\dot\theta_1^2 + \tfrac12\dot\theta_2^2 + \dot\theta_1\dot\theta_2\cos(\theta_1 - \theta_2)\right) - mg\ell\,(2\cos\theta_1 + \cos\theta_2),\] y se conserva. Con el método de Lagrange salen dos ecuaciones acopladas para \(\ddot\theta_1\) y \(\ddot\theta_2\) que no tienen solución con fórmulas: la simulación las integra paso a paso con el método de Runge-Kutta de orden 4, con 400 pasos por segundo.</p>
      <h3>El exponente de Lyapunov</h3>
      <p>Si al principio las dos posiciones difieren en \(\delta_0\), en un sistema caótico la diferencia crece, en promedio, como \[\delta(t) \approx \delta_0\,e^{\lambda t},\] donde \(\lambda > 0\) es el exponente de Lyapunov. En el reto, multiplicar \(\delta_0\) por 100 adelanta la separación unos 2,7 s, así que \(e^{2{,}7\lambda} \approx 100\) y \(\lambda \approx \ln 100 / 2{,}7 \approx 1{,}7\ \text{s}^{-1}\): la diferencia se multiplica por unas 5,5 cada segundo.</p>
      <h3>El horizonte de predicción</h3>
      <p>Si podemos tolerar un error \(\Delta\), el tiempo durante el que la predicción vale es \[t \approx \frac1\lambda \ln\frac{\Delta}{\delta_0}.\] Depende del logaritmo de la precisión: para predecir 10 s más, haría falta medir la posición inicial \(e^{17} \approx 2{,}4\cdot 10^7\) veces mejor. Por eso el caos pone un límite práctico, no solo técnico.</p>
      <h3>Cuándo hay caos</h3>
      <p>Con energía baja, el movimiento es casi la suma de dos modos normales de oscilación, con frecuencias \(\omega^2 = (2 \mp \sqrt2)\,g/\ell\), y es regular. Al subir la energía aparecen zonas caóticas cada vez más grandes, mezcladas con islas de movimiento regular. Henri Poincaré se dio cuenta en 1890, estudiando el problema de los tres cuerpos, de que estos sistemas podían ser impredecibles.</p>
""",
        "ca": r"""
      <h3>Les equacions</h3>
      <p>Amb dues varetes de llargada \(\ell\) i dues masses \(m\) iguals, i els angles \(\theta_1\), \(\theta_2\) mesurats des de la vertical, l'energia és \[E = m\ell^2\left(\dot\theta_1^2 + \tfrac12\dot\theta_2^2 + \dot\theta_1\dot\theta_2\cos(\theta_1 - \theta_2)\right) - mg\ell\,(2\cos\theta_1 + \cos\theta_2),\] i es conserva. Amb el mètode de Lagrange en surten dues equacions acoblades per a \(\ddot\theta_1\) i \(\ddot\theta_2\) que no tenen solució amb fórmules: la simulació les integra pas a pas amb el mètode de Runge-Kutta d'ordre 4, amb 400 passos per segon.</p>
      <h3>L'exponent de Liapunov</h3>
      <p>Si al principi les dues posicions difereixen en \(\delta_0\), en un sistema caòtic la diferència creix, de mitjana, com \[\delta(t) \approx \delta_0\,e^{\lambda t},\] on \(\lambda > 0\) és l'exponent de Liapunov. En el repte, multiplicar \(\delta_0\) per 100 avança la separació uns 2,7 s, de manera que \(e^{2{,}7\lambda} \approx 100\) i \(\lambda \approx \ln 100 / 2{,}7 \approx 1{,}7\ \text{s}^{-1}\): la diferència es multiplica per unes 5,5 cada segon.</p>
      <h3>L'horitzó de predicció</h3>
      <p>Si podem tolerar un error \(\Delta\), el temps durant el qual la predicció val és \[t \approx \frac1\lambda \ln\frac{\Delta}{\delta_0}.\] Depèn del logaritme de la precisió: per predir 10 s més, caldria mesurar la posició inicial \(e^{17} \approx 2{,}4\cdot 10^7\) vegades millor. Per això el caos posa un límit pràctic, no només tècnic.</p>
      <h3>Quan hi ha caos</h3>
      <p>Amb energia baixa, el moviment és gairebé la suma de dos modes normals d'oscil·lació, amb freqüències \(\omega^2 = (2 \mp \sqrt2)\,g/\ell\), i és regular. En pujar l'energia apareixen zones caòtiques cada vegada més grans, barrejades amb illes de moviment regular. Henri Poincaré se'n va adonar el 1890, estudiant el problema dels tres cossos: aquests sistemes podien ser impredictibles.</p>
""",
        "en": r"""
      <h3>The equations</h3>
      <p>With two rods of length \(\ell\) and two equal masses \(m\), and the angles \(\theta_1\), \(\theta_2\) measured from the vertical, the energy is \[E = m\ell^2\left(\dot\theta_1^2 + \tfrac12\dot\theta_2^2 + \dot\theta_1\dot\theta_2\cos(\theta_1 - \theta_2)\right) - mg\ell\,(2\cos\theta_1 + \cos\theta_2),\] and it is conserved. Lagrange's method gives two coupled equations for \(\ddot\theta_1\) and \(\ddot\theta_2\) that have no formula solution: the simulation integrates them step by step with the fourth-order Runge-Kutta method, at 400 steps per second.</p>
      <h3>The Lyapunov exponent</h3>
      <p>If the two positions differ by \(\delta_0\) at the start, in a chaotic system the difference grows, on average, as \[\delta(t) \approx \delta_0\,e^{\lambda t},\] where \(\lambda > 0\) is the Lyapunov exponent. In the challenge, multiplying \(\delta_0\) by 100 brings the separation forward by about 2.7 s, so \(e^{2.7\lambda} \approx 100\) and \(\lambda \approx \ln 100 / 2.7 \approx 1.7\ \text{s}^{-1}\): the difference is multiplied by about 5.5 every second.</p>
      <h3>The prediction horizon</h3>
      <p>If we can tolerate an error \(\Delta\), the prediction holds for a time \[t \approx \frac1\lambda \ln\frac{\Delta}{\delta_0}.\] It depends on the logarithm of the precision: to predict 10 s further you would need to measure the initial position \(e^{17} \approx 2.4\cdot 10^7\) times better. That is why chaos sets a practical limit, not just a technical one.</p>
      <h3>When there is chaos</h3>
      <p>At low energy the motion is almost the sum of two normal modes of oscillation, with frequencies \(\omega^2 = (2 \mp \sqrt2)\,g/\ell\), and it is regular. As the energy rises, chaotic regions appear and grow, mixed with islands of regular motion. Henri Poincaré realised in 1890, studying the three-body problem, that such systems could be unpredictable.</p>
""",
    },
    "ola-pendulos": {
        "es": r"""
      <h3>El periodo de un péndulo</h3>
      <p>Para oscilaciones pequeñas, un péndulo de longitud \(L\) cumple \(\ddot\theta = -\frac gL\,\theta\), que es un movimiento armónico simple con periodo \[T = 2\pi\sqrt{\frac Lg}.\] No depende ni de la masa ni (si el ángulo es pequeño) de la amplitud: lo observó Galileo. Despejando, \(L = g\,(T/2\pi)^2\).</p>
      <h3>El diseño</h3>
      <p>Se elige un ciclo de \(\tau = 60\) s y se hace que el péndulo número \(n\) (de 0 a 14) dé exactamente \(N_n = 51 + n\) oscilaciones en ese tiempo: \(T_n = \tau/N_n\) y \[L_n = g\left(\frac{\tau}{2\pi N_n}\right)^2.\] Los péndulos van de 34,4 cm a 21,2 cm. Cada uno tiene ángulo \(\theta_n(t) = A\cos(2\pi N_n t/\tau)\).</p>
      <h3>Las figuras</h3>
      <p>Dos péndulos vecinos se desfasan \(\Delta\varphi(t) = 2\pi t/\tau\), que crece con el tiempo. Cuando \(t = \tau\,p/q\) (una fracción irreducible del ciclo), las fases de todos los péndulos solo toman \(q\) valores distintos, y los péndulos forman \(q\) grupos: dos filas a \(t = 30\) s (\(\frac12\)), tres grupos a 20 y 40 s (\(\frac13\), \(\frac23\)), cuatro a 15 y 45 s… Entre esos momentos, el desfase que va creciendo a lo largo de la fila se ve como una onda que viaja, aunque cada péndulo solo oscila en su sitio.</p>
      <h3>El reencuentro</h3>
      <p>Todos vuelven a estar alineados cuando cada uno ha hecho un número entero de oscilaciones, es decir, cuando \(t\) es múltiplo común de todos los periodos. Con periodos \(60/51, 60/52, \dots, 60/65\) s, el primer tiempo que es múltiplo de todos es 60 s. En un montaje real el ángulo no es tan pequeño y el periodo crece un poco con la amplitud, por eso las figuras se van emborronando.</p>
""",
        "ca": r"""
      <h3>El període d'un pèndol</h3>
      <p>Per a oscil·lacions petites, un pèndol de llargada \(L\) compleix \(\ddot\theta = -\frac gL\,\theta\), que és un moviment harmònic simple amb període \[T = 2\pi\sqrt{\frac Lg}.\] No depèn ni de la massa ni (si l'angle és petit) de l'amplitud: ho va observar Galileu. Aïllant, \(L = g\,(T/2\pi)^2\).</p>
      <h3>El disseny</h3>
      <p>Es tria un cicle de \(\tau = 60\) s i es fa que el pèndol número \(n\) (de 0 a 14) faci exactament \(N_n = 51 + n\) oscil·lacions en aquest temps: \(T_n = \tau/N_n\) i \[L_n = g\left(\frac{\tau}{2\pi N_n}\right)^2.\] Els pèndols van de 34,4 cm a 21,2 cm. Cadascun té angle \(\theta_n(t) = A\cos(2\pi N_n t/\tau)\).</p>
      <h3>Les figures</h3>
      <p>Dos pèndols veïns es desfasen \(\Delta\varphi(t) = 2\pi t/\tau\), que creix amb el temps. Quan \(t = \tau\,p/q\) (una fracció irreductible del cicle), les fases de tots els pèndols només prenen \(q\) valors diferents, i els pèndols formen \(q\) grups: dues files a \(t = 30\) s (\(\frac12\)), tres grups a 20 i 40 s (\(\frac13\), \(\frac23\)), quatre a 15 i 45 s… Entre aquests moments, el desfasament que va creixent al llarg de la fila es veu com una ona que viatja, tot i que cada pèndol només oscil·la al seu lloc.</p>
      <h3>El retrobament</h3>
      <p>Tots tornen a estar alineats quan cadascun ha fet un nombre enter d'oscil·lacions, és a dir, quan \(t\) és múltiple comú de tots els períodes. Amb períodes \(60/51, 60/52, \dots, 60/65\) s, el primer temps que és múltiple de tots és 60 s. En un muntatge real l'angle no és tan petit i el període creix una mica amb l'amplitud, per això les figures es van desdibuixant.</p>
""",
        "en": r"""
      <h3>The period of a pendulum</h3>
      <p>For small swings, a pendulum of length \(L\) satisfies \(\ddot\theta = -\frac gL\,\theta\), which is simple harmonic motion with period \[T = 2\pi\sqrt{\frac Lg}.\] It depends neither on the mass nor (if the angle is small) on the amplitude: Galileo noticed it. Solving for the length, \(L = g\,(T/2\pi)^2\).</p>
      <h3>The design</h3>
      <p>Choose a cycle of \(\tau = 60\) s and make pendulum number \(n\) (from 0 to 14) make exactly \(N_n = 51 + n\) swings in that time: \(T_n = \tau/N_n\) and \[L_n = g\left(\frac{\tau}{2\pi N_n}\right)^2.\] The pendulums range from 34.4 cm to 21.2 cm. Each has angle \(\theta_n(t) = A\cos(2\pi N_n t/\tau)\).</p>
      <h3>The patterns</h3>
      <p>Two neighbouring pendulums are out of phase by \(\Delta\varphi(t) = 2\pi t/\tau\), which grows with time. When \(t = \tau\,p/q\) (a fraction of the cycle in lowest terms), the phases of all the pendulums take only \(q\) different values, and the pendulums form \(q\) groups: two rows at \(t = 30\) s (\(\frac12\)), three groups at 20 and 40 s (\(\frac13\), \(\frac23\)), four at 15 and 45 s… In between, the phase difference growing along the row looks like a travelling wave, although each pendulum just swings in place.</p>
      <h3>Back in line</h3>
      <p>They are all in line again when each has made a whole number of swings, that is, when \(t\) is a common multiple of all the periods. With periods \(60/51, 60/52, \dots, 60/65\) s, the first time that is a multiple of all of them is 60 s. In a real set-up the angle is not that small and the period grows slightly with amplitude, which is why the patterns slowly blur.</p>
""",
    },
    "efecto-dzhanibekov": {
        "es": r"""
      <h3>Los tres ejes principales</h3>
      <p>Todo sólido rígido tiene tres ejes perpendiculares, los ejes principales, en los que el momento angular es simplemente \(L_i = I_i\omega_i\). Para un bloque de lados \(a, b, c\) y masa \(M\), por ejemplo, \(I_1 = \tfrac{M}{12}(b^2 + c^2)\), y así con los otros. El libro de la simulación tiene \(I_1 < I_2 < I_3\) (5, 10 y 13 en sus unidades): el eje largo es el de menor momento y el corto, el que atraviesa la portada, el de mayor.</p>
      <h3>Las ecuaciones de Euler</h3>
      <p>Sin fuerzas externas, en los ejes del propio libro, \[I_1\dot\omega_1 = (I_2 - I_3)\,\omega_2\omega_3,\quad I_2\dot\omega_2 = (I_3 - I_1)\,\omega_3\omega_1,\quad I_3\dot\omega_3 = (I_1 - I_2)\,\omega_1\omega_2.\] Leonhard Euler las escribió en 1765. Se conservan la energía \(E = \tfrac12\sum I_i\omega_i^2\) y el módulo del momento angular \(L^2 = \sum I_i^2\omega_i^2\).</p>
      <h3>Estabilidad</h3>
      <p>Supón que gira alrededor del eje 2 con velocidad \(\Omega\) y que \(\omega_1\), \(\omega_3\) son pequeños. Derivando y sustituyendo, \[\ddot\omega_1 = \frac{(I_2 - I_3)(I_1 - I_2)}{I_1 I_3}\,\Omega^2\,\omega_1.\] Si \(I_2\) es el intermedio, el coeficiente es positivo y \(\omega_1\) crece de forma exponencial, con ritmo \(\Omega\sqrt{(I_2 - I_1)(I_3 - I_2)/(I_1 I_3)}\) (para el libro, \(0{,}48\,\Omega\)): el libro se voltea. Si el eje es el mayor o el menor, el coeficiente es negativo y la perturbación solo oscila.</p>
      <h3>Por qué vuelve</h3>
      <p>El movimiento sigue, en el espacio de \((\omega_1, \omega_2, \omega_3)\), la intersección de dos elipsoides: el de energía constante y el de \(L^2\) constante. Cerca del eje intermedio esas curvas pasan de un lado al otro, y por eso el libro da media vuelta, vuelve a girar casi bien un rato y repite, de forma periódica. Si pierde energía con \(L\) fijo, la energía \(L^2/(2I)\) baja hasta el mínimo, que corresponde al eje de \(I\) máximo.</p>
""",
        "ca": r"""
      <h3>Els tres eixos principals</h3>
      <p>Tot sòlid rígid té tres eixos perpendiculars, els eixos principals, en què el moment angular és simplement \(L_i = I_i\omega_i\). Per a un bloc de costats \(a, b, c\) i massa \(M\), per exemple, \(I_1 = \tfrac{M}{12}(b^2 + c^2)\), i així amb els altres. El llibre de la simulació té \(I_1 < I_2 < I_3\) (5, 10 i 13 en les seves unitats): l'eix llarg és el de moment més petit i el curt, el que travessa la portada, el de més gran.</p>
      <h3>Les equacions d'Euler</h3>
      <p>Sense forces externes, en els eixos del mateix llibre, \[I_1\dot\omega_1 = (I_2 - I_3)\,\omega_2\omega_3,\quad I_2\dot\omega_2 = (I_3 - I_1)\,\omega_3\omega_1,\quad I_3\dot\omega_3 = (I_1 - I_2)\,\omega_1\omega_2.\] Leonhard Euler les va escriure el 1765. Es conserven l'energia \(E = \tfrac12\sum I_i\omega_i^2\) i el mòdul del moment angular \(L^2 = \sum I_i^2\omega_i^2\).</p>
      <h3>Estabilitat</h3>
      <p>Suposa que gira al voltant de l'eix 2 amb velocitat \(\Omega\) i que \(\omega_1\), \(\omega_3\) són petits. Derivant i substituint, \[\ddot\omega_1 = \frac{(I_2 - I_3)(I_1 - I_2)}{I_1 I_3}\,\Omega^2\,\omega_1.\] Si \(I_2\) és l'intermedi, el coeficient és positiu i \(\omega_1\) creix de manera exponencial, amb ritme \(\Omega\sqrt{(I_2 - I_1)(I_3 - I_2)/(I_1 I_3)}\) (per al llibre, \(0{,}48\,\Omega\)): el llibre es tomba. Si l'eix és el més gran o el més petit, el coeficient és negatiu i la pertorbació només oscil·la.</p>
      <h3>Per què torna</h3>
      <p>El moviment segueix, a l'espai de \((\omega_1, \omega_2, \omega_3)\), la intersecció de dos el·lipsoides: el d'energia constant i el de \(L^2\) constant. A prop de l'eix intermedi aquestes corbes passen d'un costat a l'altre, i per això el llibre fa mitja volta, torna a girar gairebé bé una estona i repeteix, de manera periòdica. Si perd energia amb \(L\) fix, l'energia \(L^2/(2I)\) baixa fins al mínim, que correspon a l'eix d'\(I\) màxim.</p>
""",
        "en": r"""
      <h3>The three principal axes</h3>
      <p>Every rigid body has three perpendicular axes, the principal axes, along which the angular momentum is simply \(L_i = I_i\omega_i\). For a block with sides \(a, b, c\) and mass \(M\), for example, \(I_1 = \tfrac{M}{12}(b^2 + c^2)\), and likewise for the others. The book in the simulation has \(I_1 < I_2 < I_3\) (5, 10 and 13 in its units): the long axis has the smallest moment and the short one, through the cover, the largest.</p>
      <h3>Euler's equations</h3>
      <p>With no external forces, in the book's own axes, \[I_1\dot\omega_1 = (I_2 - I_3)\,\omega_2\omega_3,\quad I_2\dot\omega_2 = (I_3 - I_1)\,\omega_3\omega_1,\quad I_3\dot\omega_3 = (I_1 - I_2)\,\omega_1\omega_2.\] Leonhard Euler wrote them down in 1765. The energy \(E = \tfrac12\sum I_i\omega_i^2\) and the size of the angular momentum \(L^2 = \sum I_i^2\omega_i^2\) are conserved.</p>
      <h3>Stability</h3>
      <p>Suppose it spins about axis 2 at rate \(\Omega\) and that \(\omega_1\), \(\omega_3\) are small. Differentiating and substituting, \[\ddot\omega_1 = \frac{(I_2 - I_3)(I_1 - I_2)}{I_1 I_3}\,\Omega^2\,\omega_1.\] If \(I_2\) is the intermediate one, the coefficient is positive and \(\omega_1\) grows exponentially, at rate \(\Omega\sqrt{(I_2 - I_1)(I_3 - I_2)/(I_1 I_3)}\) (for the book, \(0.48\,\Omega\)): the book flips. If the axis is the largest or the smallest, the coefficient is negative and the disturbance just oscillates.</p>
      <h3>Why it comes back</h3>
      <p>In the space of \((\omega_1, \omega_2, \omega_3)\), the motion follows the intersection of two ellipsoids: the one of constant energy and the one of constant \(L^2\). Near the intermediate axis these curves pass from one side to the other, so the book flips half over, spins almost properly for a while and repeats, periodically. If it loses energy with \(L\) fixed, the energy \(L^2/(2I)\) drops to its minimum, which corresponds to the axis of largest \(I\).</p>
""",
    },
}

MES = {'rattleback': [("Moment d'inèrcia", 'https://ca.wikipedia.org/wiki/Moment_d%27in%C3%A8rcia', 'ca'), ('Rattleback', 'https://en.wikipedia.org/wiki/Rattleback', 'en')], 'tippe-top': [('Peonza', 'https://es.wikipedia.org/wiki/Peonza', 'es'), ('Tippe top', 'https://en.wikipedia.org/wiki/Tippe_top', 'en')], 'levitron': [('Teorema de Earnshaw', 'https://es.wikipedia.org/wiki/Teorema_de_Earnshaw', 'es'), ("Teorema d'Earnshaw", 'https://ca.wikipedia.org/wiki/Teorema_d%27Earnshaw', 'ca'), ('Levitació magnètica', 'https://ca.wikipedia.org/wiki/Levitaci%C3%B3_magn%C3%A8tica', 'ca'), ('Levitron', 'https://en.wikipedia.org/wiki/Levitron', 'en')], 'pendulo-doble': [('Péndulo doble', 'https://es.wikipedia.org/wiki/P%C3%A9ndulo_doble', 'es'), ('Doble pèndol', 'https://ca.wikipedia.org/wiki/Doble_p%C3%A8ndol', 'ca'), ('Efecte papallona', 'https://ca.wikipedia.org/wiki/Efecte_papallona', 'ca'), ('Double pendulum', 'https://en.wikipedia.org/wiki/Double_pendulum', 'en')], 'ola-pendulos': [('Pèndol matemàtic', 'https://ca.wikipedia.org/wiki/P%C3%A8ndol_matem%C3%A0tic', 'ca'), ('Moviment harmònic simple', 'https://ca.wikipedia.org/wiki/Moviment_harm%C3%B2nic_simple', 'ca'), ('Pendulum', 'https://en.wikipedia.org/wiki/Pendulum', 'en')], 'efecto-dzhanibekov': [('Teorema del eje intermedio', 'https://es.wikipedia.org/wiki/Teorema_del_eje_intermedio', 'es'), ('Elipsoide de Poinsot', 'https://es.wikipedia.org/wiki/Elipsoide_de_Poinsot', 'es'), ("Moment d'inèrcia", 'https://ca.wikipedia.org/wiki/Moment_d%27in%C3%A8rcia', 'ca'), ('Tennis racket theorem', 'https://en.wikipedia.org/wiki/Tennis_racket_theorem', 'en')]}

CLASSE = {}
