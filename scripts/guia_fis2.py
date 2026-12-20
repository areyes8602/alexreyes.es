"""Guia comuna (jocs_guia.py) de la secció «Física i joguines», segona part: billars,
miralls, pila de blocs, òrbites de Kepler, picot i caminant de la rampa. Les xifres
dels reptes surten de les simulacions (billar.js, espills.js, voladis.js, kepler.js,
picot.js, elefant.js)."""

GUIA = {
    "billares": {
        "es": {
            "que": "Una bola que rebota sin rozamiento dentro de mesas con formas distintas: un rectángulo, una elipse y un estadio. La forma de la mesa decide si el movimiento es ordenado o caótico.",
            "descobriras": "Por qué en la elipse un tiro por un foco va siempre al otro, qué es una cáustica y cómo una mesa con bordes rectos y curvos se vuelve caótica.",
            "mates": "Reflexión (ángulo de entrada igual al de salida), simetría, elipse y focos, hipérbola, pendientes racionales e irracionales, caos.",
            "nivell": "Desde 2.º de ESO, como experiencia; las cónicas, en 1.º de BTL · 15 minutos",
            "reptes": [
                ("Elige la elipse y pulsa «Desde un foco». Sube los rebotes a 200. ¿Por dónde pasa la bola? ¿Qué forma acaba teniendo la trayectoria?",
                 "Después de pasar por un foco, rebota hacia el otro foco, y así siempre: cada tramo pasa por uno de los dos. Con muchos rebotes la trayectoria se va pegando al eje mayor, la recta que une los focos."),
                ("En la elipse, lanza la bola sin pasar por un foco, primero cruzando entre los dos focos y luego por fuera de ellos. ¿Qué curva dibujan los tramos?",
                 "Si los tramos pasan entre los focos, la bola nunca sale de la zona limitada por una hipérbola con los mismos focos. Si pasan por fuera, los tramos son tangentes a una elipse más pequeña, también con los mismos focos: la cáustica."),
                ("Activa «Dos tiros casi iguales» y compara la elipse con el estadio. ¿Cuántos rebotes tardan en separarse en cada mesa?",
                 "En el estadio, solo unos pocos rebotes: la diferencia crece de forma exponencial y la bola acaba llenando toda la mesa. En la elipse los dos tiros se separan muy despacio (la diferencia crece de forma lineal) y siguen dibujando casi lo mismo."),
            ],
            "vida": ["En una sala con forma de elipse, un susurro en un foco se oye en el otro, por la misma propiedad de los rebotes. Hay «galerías de los susurros» así en algunas catedrales y en el Capitolio de Washington.",
                     "Los billares caóticos como el estadio sirven de modelo para entender cómo se mueven los electrones en chips muy pequeños y cómo se reparten los modos de vibración en una sala de conciertos."],
        },
        "ca": {
            "que": "Una bola que rebota sense fregament dins de taules de formes diferents: un rectangle, una el·lipse i un estadi. La forma de la taula decideix si el moviment és ordenat o caòtic.",
            "descobriras": "Per què a l'el·lipse un tir per un focus va sempre a l'altre, què és una càustica i com una taula amb vores rectes i corbes es torna caòtica.",
            "mates": "Reflexió (angle d'entrada igual al de sortida), simetria, el·lipse i focus, hipèrbola, pendents racionals i irracionals, caos.",
            "nivell": "Des de 2n d'ESO, com a experiència; les còniques, a 1r de BTL · 15 minuts",
            "reptes": [
                ("Tria l'el·lipse i prem «Des d'un focus». Puja els rebots a 200. Per on passa la bola? Quina forma acaba tenint la trajectòria?",
                 "Després de passar per un focus, rebota cap a l'altre focus, i així sempre: cada tram passa per un dels dos. Amb molts rebots la trajectòria es va enganxant a l'eix major, la recta que uneix els focus."),
                ("A l'el·lipse, llança la bola sense passar per un focus, primer creuant entre els dos focus i després per fora. Quina corba dibuixen els trams?",
                 "Si els trams passen entre els focus, la bola no surt mai de la zona limitada per una hipèrbola amb els mateixos focus. Si passen per fora, els trams són tangents a una el·lipse més petita, també amb els mateixos focus: la càustica."),
                ("Activa «Dos tirs gairebé iguals» i compara l'el·lipse amb l'estadi. Quants rebots triguen a separar-se a cada taula?",
                 "A l'estadi, només uns quants rebots: la diferència creix de manera exponencial i la bola acaba omplint tota la taula. A l'el·lipse els dos tirs se separen molt a poc a poc (la diferència creix de manera lineal) i continuen dibuixant gairebé el mateix."),
            ],
            "vida": ["En una sala amb forma d'el·lipse, un xiuxiueig en un focus se sent a l'altre, per la mateixa propietat dels rebots. Hi ha «galeries dels xiuxiueigs» així en algunes catedrals i al Capitoli de Washington.",
                     "Els billars caòtics com l'estadi serveixen de model per entendre com es mouen els electrons en xips molt petits i com es reparteixen els modes de vibració en una sala de concerts."],
        },
        "en": {
            "que": "A ball bouncing without friction inside tables of different shapes: a rectangle, an ellipse and a stadium. The shape of the table decides whether the motion is orderly or chaotic.",
            "descobriras": "Why in the ellipse a shot through one focus always goes to the other, what a caustic is, and how a table with straight and curved edges becomes chaotic.",
            "mates": "Reflection (angle in equals angle out), symmetry, the ellipse and its foci, the hyperbola, rational and irrational slopes, chaos.",
            "nivell": "From 2nd ESO, as an experience; conics, in 1st BTL · 15 minutes",
            "reptes": [
                ("Choose the ellipse and press «From a focus». Raise the bounces to 200. Where does the ball go? What shape does the path end up with?",
                 "After passing through one focus, it bounces towards the other, and so on for ever: every segment passes through one of the two. With many bounces the path hugs the major axis, the line joining the foci."),
                ("In the ellipse, shoot the ball without passing through a focus, first crossing between the two foci and then outside them. What curve do the segments draw?",
                 "If the segments pass between the foci, the ball never leaves the region bounded by a hyperbola with the same foci. If they pass outside, the segments are tangent to a smaller ellipse, also with the same foci: the caustic."),
                ("Turn on «Two almost equal shots» and compare the ellipse with the stadium. How many bounces until they separate on each table?",
                 "In the stadium, only a few bounces: the difference grows exponentially and the ball ends up filling the whole table. In the ellipse the two shots drift apart very slowly (the difference grows linearly) and keep drawing almost the same thing."),
            ],
            "vida": ["In an elliptical room, a whisper at one focus can be heard at the other, because of the same bouncing property. There are «whispering galleries» like this in some cathedrals and in the US Capitol.",
                     "Chaotic billiards like the stadium are used as models to understand how electrons move in very small chips and how vibration modes spread out in a concert hall."],
        },
    },
    "espejos": {
        "es": {
            "que": "Rayos de luz que rebotan en espejos curvos: una parábola, una elipse y el borde de una taza. Cada curva junta los rayos de una manera distinta.",
            "descobriras": "Por qué las antenas parabólicas tienen esa forma, qué tienen de especial los focos de una elipse y de dónde sale la curva brillante del fondo de una taza.",
            "mates": "Ley de la reflexión, parábola, elipse y circunferencia, focos, tangente y normal a una curva, envolventes.",
            "nivell": "Desde 3.º de ESO, como experiencia; las cónicas, en 1.º de BTL · 15 minutos",
            "reptes": [
                ("En la parábola, con la inclinación a 0°, ¿dónde se juntan los rayos? Inclina la luz a 10° y luego a 30°. ¿Qué pasa?",
                 "A 0° todos los rayos reflejados pasan por el foco. Al inclinar la luz ya no se juntan en un punto sino en una mancha que se alarga cuanto más inclinas: por eso una antena parabólica tiene que apuntar justo al satélite."),
                ("En la elipse, pulsa «Poner en el foco» y luego arrastra la luz poco a poco fuera de él. ¿Qué les pasa a los rayos reflejados?",
                 "Desde un foco, todos rebotan hacia el otro foco y llegan a la vez, porque todos recorren la misma distancia (2a). Fuera del foco ya no se juntan: se cruzan en una zona borrosa."),
                ("En la taza, con «Luz paralela», ¿a qué distancia del centro queda la punta brillante de la curva? Cambia a «Luz en el borde». ¿Qué curva sale?",
                 "La punta de la nefroide está a mitad de camino entre el centro y el borde: los rayos cercanos al eje se juntan a la mitad del radio. Con la luz en el borde sale una cardioide, con la punta justo en el punto de luz."),
            ],
            "vida": ["Los faros de los coches y las linternas ponen la bombilla en el foco de un espejo parabólico para que la luz salga en un haz paralelo, y los hornos solares hacen lo contrario: juntan la luz del Sol en el foco para cocinar.",
                     "Los médicos rompen piedras de riñón sin cirugía con un espejo elíptico de ultrasonidos (litotricia): la onda sale de un foco y se concentra en el otro, donde se coloca la piedra."],
        },
        "ca": {
            "que": "Raigs de llum que reboten en miralls corbs: una paràbola, una el·lipse i la vora d'una tassa. Cada corba ajunta els raigs d'una manera diferent.",
            "descobriras": "Per què les antenes parabòliques tenen aquesta forma, què tenen d'especial els focus d'una el·lipse i d'on surt la corba brillant del fons d'una tassa.",
            "mates": "Llei de la reflexió, paràbola, el·lipse i circumferència, focus, tangent i normal a una corba, envolupants.",
            "nivell": "Des de 3r d'ESO, com a experiència; les còniques, a 1r de BTL · 15 minuts",
            "reptes": [
                ("A la paràbola, amb la inclinació a 0°, on s'ajunten els raigs? Inclina la llum a 10° i després a 30°. Què passa?",
                 "A 0° tots els raigs reflectits passen pel focus. En inclinar la llum ja no s'ajunten en un punt sinó en una taca que s'allarga com més inclines: per això una antena parabòlica ha d'apuntar just al satèl·lit."),
                ("A l'el·lipse, prem «Posa-la al focus» i després arrossega la llum a poc a poc fora d'ell. Què els passa als raigs reflectits?",
                 "Des d'un focus, tots reboten cap a l'altre focus i hi arriben alhora, perquè tots recorren la mateixa distància (2a). Fora del focus ja no s'ajunten: es creuen en una zona borrosa."),
                ("A la tassa, amb «Llum paral·lela», a quina distància del centre queda la punta brillant de la corba? Canvia a «Llum a la vora». Quina corba surt?",
                 "La punta de la nefroide és a mig camí entre el centre i la vora: els raigs propers a l'eix s'ajunten a la meitat del radi. Amb la llum a la vora surt una cardioide, amb la punta just al punt de llum."),
            ],
            "vida": ["Els fars dels cotxes i les llanternes posen la bombeta al focus d'un mirall parabòlic perquè la llum surti en un feix paral·lel, i els forns solars fan el contrari: ajunten la llum del Sol al focus per cuinar.",
                     "Els metges trenquen pedres del ronyó sense cirurgia amb un mirall el·líptic d'ultrasons (litotrícia): l'ona surt d'un focus i es concentra a l'altre, on es col·loca la pedra."],
        },
        "en": {
            "que": "Light rays bouncing off curved mirrors: a parabola, an ellipse and the rim of a cup. Each curve brings the rays together in a different way.",
            "descobriras": "Why satellite dishes have that shape, what is special about the foci of an ellipse and where the bright curve at the bottom of a cup comes from.",
            "mates": "The law of reflection, parabola, ellipse and circle, foci, tangent and normal to a curve, envelopes.",
            "nivell": "From 3rd ESO, as an experience; conics, in 1st BTL · 15 minutes",
            "reptes": [
                ("In the parabola, with the tilt at 0°, where do the rays meet? Tilt the light to 10° and then 30°. What happens?",
                 "At 0° every reflected ray passes through the focus. When you tilt the light they no longer meet at a point but in a smudge that stretches the more you tilt: that is why a satellite dish has to point exactly at the satellite."),
                ("In the ellipse, press «Put it at the focus» and then drag the light slowly away from it. What happens to the reflected rays?",
                 "From one focus, they all bounce towards the other focus and arrive at the same time, because they all travel the same distance (2a). Away from the focus they no longer meet: they cross in a blurry region."),
                ("In the cup, with «Parallel light», how far from the centre is the bright tip of the curve? Switch to «Light on the rim». What curve appears?",
                 "The tip of the nephroid is halfway between the centre and the rim: rays close to the axis meet at half the radius. With the light on the rim you get a cardioid, with its tip right at the light."),
            ],
            "vida": ["Car headlights and torches put the bulb at the focus of a parabolic mirror so the light comes out as a parallel beam, and solar cookers do the opposite: they gather sunlight at the focus to cook.",
                     "Doctors break kidney stones without surgery using an elliptical ultrasound reflector (lithotripsy): the wave starts at one focus and concentrates at the other, where the stone is placed."],
        },
    },
    "voladizo": {
        "es": {
            "que": "Bloques iguales apilados que se van desplazando hacia fuera de la mesa sin caerse. Con pocos bloques, el de arriba ya puede quedar entero en el aire.",
            "descobriras": "Cuándo aguanta una pila, cuánto puede sobresalir como máximo y por qué, con bloques suficientes, se podría llegar tan lejos como se quiera.",
            "mates": "Centro de gravedad, media ponderada, fracciones, la serie armónica, series divergentes, logaritmos.",
            "nivell": "Desde 1.º de ESO, como experiencia; la serie armónica, en BTL · 15 minutos",
            "reptes": [
                ("Con 4 bloques, intenta que el de arriba quede entero fuera de la mesa, sin pulsar «Pila óptima». ¿Se puede?",
                 "Sí: la pila óptima de 4 sobresale 1/2 + 1/4 + 1/6 + 1/8 = 25/24 de bloque, un poco más de uno entero. Hay poco margen: empieza por el bloque de arriba, que puede sobresalir medio bloque del de debajo, y ve bajando."),
                ("Pulsa «Pila óptima» con 2, 3, 4, 6, 8 y 12 bloques y apunta cuánto sobresale. ¿Cuánto añade cada bloque nuevo?",
                 "0,75 · 0,92 · 1,04 · 1,23 · 1,36 · 1,55 bloques. Cada bloque nuevo, puesto debajo, añade 1/(2n): cada vez menos. El total es la mitad de la suma 1 + 1/2 + 1/3 + … + 1/n."),
                ("¿Cuántos bloques hacen falta para que la pila sobresalga 2 bloques? ¿Y 3?",
                 "Hay que llegar a \\(H_n = 1 + \\tfrac12 + \\dots + \\tfrac1n \\ge 4\\): con 31 bloques (con 30 no basta). Para 3 bloques hace falta \\(H_n \\ge 6\\): 227 bloques. Crece muy despacio, como el logaritmo, pero sin límite."),
            ],
            "vida": ["Los puentes y balcones en voladizo, y los puentes de piedra más antiguos (bóvedas por aproximación de hiladas, como en algunas tumbas micénicas), usan esta idea: cada piedra sobresale un poco de la de debajo sin que el centro de gravedad se salga.",
                     "Puedes probarlo con cartas, libros o fichas de dominó: con cinco o seis piezas iguales es fácil que la de arriba quede entera fuera de la mesa."],
        },
        "ca": {
            "que": "Blocs iguals apilats que es van desplaçant cap enfora de la taula sense caure. Amb pocs blocs, el de dalt ja pot quedar sencer a l'aire.",
            "descobriras": "Quan aguanta una pila, quant pot sobresortir com a màxim i per què, amb prou blocs, es podria arribar tan lluny com es vulgui.",
            "mates": "Centre de gravetat, mitjana ponderada, fraccions, la sèrie harmònica, sèries divergents, logaritmes.",
            "nivell": "Des de 1r d'ESO, com a experiència; la sèrie harmònica, a BTL · 15 minuts",
            "reptes": [
                ("Amb 4 blocs, intenta que el de dalt quedi sencer fora de la taula, sense prémer «Pila òptima». Es pot?",
                 "Sí: la pila òptima de 4 sobresurt 1/2 + 1/4 + 1/6 + 1/8 = 25/24 de bloc, una mica més d'un de sencer. Hi ha poc marge: comença pel bloc de dalt, que pot sobresortir mig bloc del de sota, i ves baixant."),
                ("Prem «Pila òptima» amb 2, 3, 4, 6, 8 i 12 blocs i apunta quant sobresurt. Quant afegeix cada bloc nou?",
                 "0,75 · 0,92 · 1,04 · 1,23 · 1,36 · 1,55 blocs. Cada bloc nou, posat a sota, afegeix 1/(2n): cada vegada menys. El total és la meitat de la suma 1 + 1/2 + 1/3 + … + 1/n."),
                ("Quants blocs calen perquè la pila sobresurti 2 blocs? I 3?",
                 "Cal arribar a \\(H_n = 1 + \\tfrac12 + \\dots + \\tfrac1n \\ge 4\\): amb 31 blocs (amb 30 no n'hi ha prou). Per a 3 blocs cal \\(H_n \\ge 6\\): 227 blocs. Creix molt a poc a poc, com el logaritme, però sense límit."),
            ],
            "vida": ["Els ponts i balcons en voladís, i les construccions de pedra més antigues (voltes per aproximació de filades, com en algunes tombes micèniques), fan servir aquesta idea: cada pedra sobresurt una mica de la de sota sense que el centre de gravetat en surti.",
                     "Ho pots provar amb cartes, llibres o fitxes de dòmino: amb cinc o sis peces iguals és fàcil que la de dalt quedi sencera fora de la taula."],
        },
        "en": {
            "que": "Identical blocks stacked and shifted out over the edge of the table without falling. With just a few blocks, the top one can already be completely in the air.",
            "descobriras": "When a stack holds, how far it can stick out at most and why, with enough blocks, you could go as far as you like.",
            "mates": "Centre of gravity, weighted mean, fractions, the harmonic series, divergent series, logarithms.",
            "nivell": "From 1st ESO, as an experience; the harmonic series, in BTL · 15 minutes",
            "reptes": [
                ("With 4 blocks, try to get the top one completely past the edge of the table, without pressing «Best stack». Can it be done?",
                 "Yes: the best stack of 4 sticks out 1/2 + 1/4 + 1/6 + 1/8 = 25/24 of a block, a little more than a whole one. There is little room for error: start with the top block, which can stick out half a block beyond the one below, and work downwards."),
                ("Press «Best stack» with 2, 3, 4, 6, 8 and 12 blocks and write down the overhang. How much does each new block add?",
                 "0.75 · 0.92 · 1.04 · 1.23 · 1.36 · 1.55 blocks. Each new block, placed underneath, adds 1/(2n): less each time. The total is half the sum 1 + 1/2 + 1/3 + … + 1/n."),
                ("How many blocks do you need for the stack to stick out 2 blocks? And 3?",
                 "You need \\(H_n = 1 + \\tfrac12 + \\dots + \\tfrac1n \\ge 4\\): 31 blocks (30 are not enough). For 3 blocks you need \\(H_n \\ge 6\\): 227 blocks. It grows very slowly, like the logarithm, but without limit."),
            ],
            "vida": ["Cantilever bridges and balconies, and the oldest stone buildings (corbelled vaults, as in some Mycenaean tombs), use this idea: each stone sticks out a little beyond the one below without the centre of gravity going past it.",
                     "Try it with cards, books or dominoes: with five or six identical pieces it is easy to get the top one completely past the edge of the table."],
        },
    },
    "orbitas-kepler": {
        "es": {
            "que": "Un planeta alrededor del Sol, calculado paso a paso con la ley de la gravedad de Newton. Lanzándolo a distintas velocidades salen círculos, elipses o caminos que no vuelven.",
            "descobriras": "Cómo las tres leyes de Kepler salen de una sola ley de la gravedad, y qué velocidad hace falta para escapar.",
            "mates": "Elipse, focos y excentricidad, áreas, proporcionalidad entre potencias, energía cinética y potencial, vectores.",
            "nivell": "Desde 4.º de ESO; la gravitación, en 1.º y 2.º de BTL · 15 minutos",
            "reptes": [
                ("Pulsa «Circular», «Elíptica» y «Muy alargada» y apunta en cada caso el semieje mayor, el periodo y T²/a³. ¿Qué observas?",
                 "Circular: a = 1,60 y T = 12,72. Elíptica: a = 1,06 y T = 6,81. Muy alargada: a = 1,18 y T = 8,07. En los tres casos T²/a³ = 39,48, que es 4π²: la tercera ley de Kepler."),
                ("En la órbita muy alargada, fíjate en los sectores de colores. ¿Dónde va más deprisa el planeta? ¿Cómo lo sabes sin medir velocidades?",
                 "Cerca del Sol. Cada sector se barre en el mismo tiempo y todos tienen la misma área (segunda ley): cerca del Sol los sectores son cortos y anchos, así que el planeta recorre mucho arco en ese tiempo."),
                ("Desde el mismo punto que la órbita circular (r = 1,6), ¿qué velocidad hace falta para que escape? Compárala con la de la órbita circular.",
                 "La circular va a \\(v = \\sqrt{1/1{,}6} \\approx 0{,}79\\) y la de escape es \\(\\sqrt{2/1{,}6} \\approx 1{,}12\\), es decir, \\(\\sqrt2\\) veces más. «Escapa» lo lanza a 1,2 y sale una hipérbola. Arrastrando, cualquier lanzamiento por encima de 1,12 no vuelve."),
            ],
            "vida": ["Los satélites de GPS, los de comunicaciones y la Estación Espacial siguen exactamente estas leyes: la ISS, a unos 400 km de altura, da una vuelta cada hora y media, y los satélites geoestacionarios, a 36 000 km, una cada día.",
                     "Las sondas que van a otros planetas no van en línea recta: se ponen en una elipse que toca la órbita de la Tierra y la del planeta de destino (la transferencia de Hohmann), porque es la manera de gastar menos combustible."],
        },
        "ca": {
            "que": "Un planeta al voltant del Sol, calculat pas a pas amb la llei de la gravetat de Newton. Llançant-lo a velocitats diferents en surten cercles, el·lipses o camins que no tornen.",
            "descobriras": "Com les tres lleis de Kepler surten d'una sola llei de la gravetat, i quina velocitat cal per escapar.",
            "mates": "El·lipse, focus i excentricitat, àrees, proporcionalitat entre potències, energia cinètica i potencial, vectors.",
            "nivell": "Des de 4t d'ESO; la gravitació, a 1r i 2n de BTL · 15 minuts",
            "reptes": [
                ("Prem «Circular», «El·líptica» i «Molt allargada» i apunta en cada cas el semieix major, el període i T²/a³. Què observes?",
                 "Circular: a = 1,60 i T = 12,72. El·líptica: a = 1,06 i T = 6,81. Molt allargada: a = 1,18 i T = 8,07. En els tres casos T²/a³ = 39,48, que és 4π²: la tercera llei de Kepler."),
                ("A l'òrbita molt allargada, fixa't en els sectors de colors. On va més de pressa el planeta? Com ho saps sense mesurar velocitats?",
                 "A prop del Sol. Cada sector s'escombra en el mateix temps i tots tenen la mateixa àrea (segona llei): a prop del Sol els sectors són curts i amples, així que el planeta recorre molt d'arc en aquest temps."),
                ("Des del mateix punt que l'òrbita circular (r = 1,6), quina velocitat cal perquè s'escapi? Compara-la amb la de l'òrbita circular.",
                 "La circular va a \\(v = \\sqrt{1/1{,}6} \\approx 0{,}79\\) i la d'escapament és \\(\\sqrt{2/1{,}6} \\approx 1{,}12\\), és a dir, \\(\\sqrt2\\) vegades més. «S'escapa» el llança a 1,2 i en surt una hipèrbola. Arrossegant, qualsevol llançament per sobre d'1,12 no torna."),
            ],
            "vida": ["Els satèl·lits de GPS, els de comunicacions i l'Estació Espacial segueixen exactament aquestes lleis: l'ISS, a uns 400 km d'altura, fa una volta cada hora i mitja, i els satèl·lits geoestacionaris, a 36 000 km, una cada dia.",
                     "Les sondes que van a altres planetes no hi van en línia recta: es posen en una el·lipse que toca l'òrbita de la Terra i la del planeta de destinació (la transferència de Hohmann), perquè és la manera de gastar menys combustible."],
        },
        "en": {
            "que": "A planet around the Sun, computed step by step with Newton's law of gravity. Launch it at different speeds and you get circles, ellipses or paths that never come back.",
            "descobriras": "How Kepler's three laws follow from a single law of gravity, and what speed you need to escape.",
            "mates": "The ellipse, its foci and eccentricity, areas, proportionality between powers, kinetic and potential energy, vectors.",
            "nivell": "From 4th ESO; gravitation, in 1st and 2nd BTL · 15 minutes",
            "reptes": [
                ("Press «Circular», «Elliptical» and «Very elongated» and write down the semi-major axis, the period and T²/a³ each time. What do you notice?",
                 "Circular: a = 1.60 and T = 12.72. Elliptical: a = 1.06 and T = 6.81. Very elongated: a = 1.18 and T = 8.07. In all three, T²/a³ = 39.48, which is 4π²: Kepler's third law."),
                ("In the very elongated orbit, look at the coloured sectors. Where does the planet move fastest? How can you tell without measuring speeds?",
                 "Near the Sun. Each sector is swept out in the same time and they all have the same area (second law): near the Sun the sectors are short and wide, so the planet covers a lot of arc in that time."),
                ("From the same point as the circular orbit (r = 1.6), what speed does it need to escape? Compare it with the circular orbit's speed.",
                 "The circular one moves at \\(v = \\sqrt{1/1.6} \\approx 0.79\\) and escape speed is \\(\\sqrt{2/1.6} \\approx 1.12\\), that is, \\(\\sqrt2\\) times as much. «Escapes» launches it at 1.2 and you get a hyperbola. Dragging, any launch above 1.12 never comes back."),
            ],
            "vida": ["GPS and communications satellites and the Space Station follow exactly these laws: the ISS, about 400 km up, goes round once every hour and a half, and geostationary satellites, 36,000 km up, once a day.",
                     "Probes sent to other planets do not go in a straight line: they are put on an ellipse that touches the Earth's orbit and the target planet's (the Hohmann transfer), because that is the way to use the least fuel."],
        },
    },
    "pajaro-carpintero": {
        "es": {
            "que": "Un pájaro de madera unido por un muelle a un anillo que rodea una barra. Lo subes, lo sueltas y baja solo a saltitos, dando picotazos a la barra: toc, toc, toc.",
            "descobriras": "Cómo el rozamiento puede frenar y soltar a la vez, y cómo la gravedad mantiene viva una oscilación que, si no, se apagaría.",
            "mates": "Rozamiento estático y dinámico, oscilaciones y frecuencia, energía potencial, choques, velocidad media.",
            "nivell": "Desde 3.º de ESO, como experiencia; las oscilaciones y la energía, en 4.º y BTL · 10 minutos",
            "reptes": [
                ("Con los valores de entrada (holgura 4, muelle 5 Hz), súbelo y suéltalo. ¿Cuántos picotazos da por segundo y a qué velocidad baja?",
                 "Unos 6 o 7 picotazos por segundo, y baja muy despacio, alrededor de 1 cm/s: tarda unos 40 segundos en recorrer los 40 cm de barra."),
                ("Con el muelle en 5 Hz, pon la holgura al mínimo (1) y luego al máximo (10). ¿Qué pasa en cada caso?",
                 "Con holgura 1 el anillo no llega a soltarse y el pájaro se queda atascado arriba. Con holgura 10 apenas se frena y baja más del triple de deprisa, unos 3,5 cm/s. La holgura decide la velocidad de bajada."),
                ("Deja la holgura en 4 y compara el muelle a 3 Hz y a 8 Hz. ¿Qué cambia más, el ritmo de los picotazos o la velocidad de bajada?",
                 "El ritmo: pasa de unos 4,4 a unos 9,5 picotazos por segundo, casi en la misma proporción que la frecuencia del muelle. La velocidad de bajada casi no cambia (de 1,0 a 0,8 cm/s): el muelle marca el compás y la holgura, la velocidad."),
            ],
            "vida": ["El mismo «se pega y resbala» del anillo es lo que hace chirriar una puerta, sonar un violín (el arco arrastra la cuerda y la suelta cientos de veces por segundo) o vibrar los frenos de una bicicleta.",
                     "Los terremotos son, a gran escala, otro caso: dos placas se quedan pegadas por el rozamiento mientras se acumula la tensión, y de golpe resbalan."],
        },
        "ca": {
            "que": "Un ocell de fusta unit per una molla a un anell que envolta una barra. El puges, el deixes anar i baixa sol a saltirons, picant la barra: toc, toc, toc.",
            "descobriras": "Com el fregament pot frenar i deixar anar alhora, i com la gravetat manté viva una oscil·lació que, si no, s'apagaria.",
            "mates": "Fregament estàtic i dinàmic, oscil·lacions i freqüència, energia potencial, xocs, velocitat mitjana.",
            "nivell": "Des de 3r d'ESO, com a experiència; les oscil·lacions i l'energia, a 4t i BTL · 10 minuts",
            "reptes": [
                ("Amb els valors d'entrada (joc 4, molla 5 Hz), puja'l i deixa'l anar. Quants cops de bec fa per segon i a quina velocitat baixa?",
                 "Uns 6 o 7 cops de bec per segon, i baixa molt a poc a poc, al voltant d'1 cm/s: triga uns 40 segons a recórrer els 40 cm de barra."),
                ("Amb la molla a 5 Hz, posa el joc al mínim (1) i després al màxim (10). Què passa en cada cas?",
                 "Amb joc 1 l'anell no arriba a deixar-se anar i el picot es queda encallat a dalt. Amb joc 10 gairebé no frena i baixa més del triple de de pressa, uns 3,5 cm/s. El joc decideix la velocitat de baixada."),
                ("Deixa el joc a 4 i compara la molla a 3 Hz i a 8 Hz. Què canvia més, el ritme dels cops de bec o la velocitat de baixada?",
                 "El ritme: passa d'uns 4,4 a uns 9,5 cops de bec per segon, gairebé en la mateixa proporció que la freqüència de la molla. La velocitat de baixada gairebé no canvia (d'1,0 a 0,8 cm/s): la molla marca el compàs i el joc, la velocitat."),
            ],
            "vida": ["El mateix «s'enganxa i rellisca» de l'anell és el que fa grinyolar una porta, sonar un violí (l'arc arrossega la corda i la deixa anar centenars de vegades per segon) o vibrar els frens d'una bicicleta.",
                     "Els terratrèmols són, a gran escala, un altre cas: dues plaques es queden enganxades pel fregament mentre s'acumula la tensió, i de cop rellisquen."],
        },
        "en": {
            "que": "A wooden bird joined by a spring to a ring around a pole. Lift it, let go and it comes down on its own in little hops, pecking the pole: tock, tock, tock.",
            "descobriras": "How friction can grip and release at the same time, and how gravity keeps alive an oscillation that would otherwise die out.",
            "mates": "Static and kinetic friction, oscillations and frequency, potential energy, collisions, average speed.",
            "nivell": "From 3rd ESO, as an experience; oscillations and energy, in 4th ESO and BTL · 10 minutes",
            "reptes": [
                ("With the starting values (play 4, spring 5 Hz), lift it and let go. How many pecks per second does it make, and how fast does it come down?",
                 "About 6 or 7 pecks a second, and it comes down very slowly, around 1 cm/s: it takes about 40 seconds to cover the 40 cm of pole."),
                ("With the spring at 5 Hz, set the play to the minimum (1) and then the maximum (10). What happens each time?",
                 "With play 1 the ring never comes loose and the bird stays stuck at the top. With play 10 it hardly brakes and comes down more than three times as fast, about 3.5 cm/s. The play sets the speed of descent."),
                ("Leave the play at 4 and compare the spring at 3 Hz and at 8 Hz. What changes more, the rhythm of the pecks or the speed of descent?",
                 "The rhythm: it goes from about 4.4 to about 9.5 pecks a second, almost in proportion to the spring's frequency. The speed of descent hardly changes (from 1.0 to 0.8 cm/s): the spring sets the beat and the play, the speed."),
            ],
            "vida": ["The same «stick and slip» as the ring is what makes a door creak, a violin sound (the bow drags the string and lets it go hundreds of times a second) or bicycle brakes judder.",
                     "Earthquakes are another case, on a huge scale: two plates stay stuck by friction while stress builds up, and then suddenly slip."],
        },
    },
    "elefante-rampa": {
        "es": {
            "que": "Un elefante de madera que baja solo por una rampa, a pasitos y haciendo tic tac. No tiene motor ni muelle: lo mueve la gravedad, y la forma de los pies hace el resto.",
            "descobriras": "Cómo un tentetieso se convierte en caminante, por qué solo avanza mientras tiene los pies separados y de dónde sale la energía que pierde en cada golpe.",
            "mates": "Centro de masas y centro de curvatura, equilibrio estable, plano inclinado, energía potencial, choques, velocidad media.",
            "nivell": "Desde 3.º de ESO, como experiencia; la energía y el plano inclinado, en 4.º y BTL · 15 minutos",
            "reptes": [
                ("Suéltalo y cuenta los golpes de madera durante 10 segundos (activa el sonido). ¿Cuántos pasos da? ¿Cuánto dura cada uno?",
                 "Unos 22 golpes, es decir, unos 11 pasos: cada paso tiene dos golpes (tic al separarse los pies hasta el tope, tac al juntarse) y dura unos 0,9 s."),
                ("Mira la velocidad media y el recorrido. ¿Cuánto avanza en cada paso? ¿Cuánto tarda en bajar toda la rampa?",
                 "Va a unos 1,8 cm/s, así que cada paso avanza unos 1,6 cm. La rampa mide unos 35 cm: baja entera en unos 20 segundos y unos 21 pasos."),
                ("Pon la cámara lenta y mira las franjas de abajo. ¿En qué momentos avanza de verdad el juguete?",
                 "Solo mientras los pies están separados (las franjas azules): desde que el apoyo llega al talón del pie suelto hasta que el pie fijo aterriza más abajo. El resto del tiempo se mece adelante y atrás sobre las suelas, que es un vaivén que va y vuelve."),
            ],
            "vida": ["Los «caminantes pasivos» de los laboratorios de robótica andan rampa abajo sin motor ni control, solo con la gravedad y la forma de las piernas. Estudiarlos ayudó a hacer robots que gastan mucha menos energía al andar.",
                     "Nosotros también aprovechamos algo parecido: al andar, la pierna que avanza se balancea casi como un péndulo, y por eso andar a nuestro ritmo natural cansa menos que ir más despacio o más deprisa."],
        },
        "ca": {
            "que": "Un elefant de fusta que baixa sol per una rampa, a passets i fent tic tac. No té motor ni molla: el mou la gravetat, i la forma dels peus fa la resta.",
            "descobriras": "Com un tentetieso es converteix en caminant, per què només avança mentre té els peus separats i d'on surt l'energia que perd a cada cop.",
            "mates": "Centre de masses i centre de curvatura, equilibri estable, pla inclinat, energia potencial, xocs, velocitat mitjana.",
            "nivell": "Des de 3r d'ESO, com a experiència; l'energia i el pla inclinat, a 4t i BTL · 15 minuts",
            "reptes": [
                ("Deixa'l anar i compta els cops de fusta durant 10 segons (activa el so). Quants passos fa? Quant dura cadascun?",
                 "Uns 22 cops, és a dir, uns 11 passos: cada pas té dos cops (tic quan els peus se separen fins al topall, tac quan s'ajunten) i dura uns 0,9 s."),
                ("Mira la velocitat mitjana i el recorregut. Quant avança a cada pas? Quant triga a baixar tota la rampa?",
                 "Va a uns 1,8 cm/s, així que cada pas avança uns 1,6 cm. La rampa fa uns 35 cm: la baixa sencera en uns 20 segons i uns 21 passos."),
                ("Posa la càmera lenta i mira les franges de sota. En quins moments avança de debò la joguina?",
                 "Només mentre els peus són separats (les franges blaves): des que el suport arriba al taló del peu solt fins que el peu fix aterra més avall. La resta del temps es gronxa endavant i endarrere sobre les soles, que és un vaivé que va i torna."),
            ],
            "vida": ["Els «caminants passius» dels laboratoris de robòtica caminen rampa avall sense motor ni control, només amb la gravetat i la forma de les cames. Estudiar-los va ajudar a fer robots que gasten molta menys energia en caminar.",
                     "Nosaltres també aprofitem una cosa semblant: en caminar, la cama que avança es balanceja gairebé com un pèndol, i per això caminar al nostre ritme natural cansa menys que anar més a poc a poc o més de pressa."],
        },
        "en": {
            "que": "A wooden elephant that walks down a ramp on its own, in little steps, going tick tock. It has no motor or spring: gravity moves it, and the shape of its feet does the rest.",
            "descobriras": "How a roly-poly toy becomes a walker, why it only moves forward while its feet are apart, and where the energy it loses at each knock comes from.",
            "mates": "Centre of mass and centre of curvature, stable equilibrium, the inclined plane, potential energy, collisions, average speed.",
            "nivell": "From 3rd ESO, as an experience; energy and the inclined plane, in 4th ESO and BTL · 15 minutes",
            "reptes": [
                ("Let it go and count the wooden knocks for 10 seconds (turn on the sound). How many steps does it take? How long is each one?",
                 "About 22 knocks, that is, about 11 steps: each step has two knocks (tick as the feet open to the stop, tock as they come together) and lasts about 0.9 s."),
                ("Look at the average speed and the distance. How far does it go with each step? How long does it take to get down the whole ramp?",
                 "It moves at about 1.8 cm/s, so each step covers about 1.6 cm. The ramp is about 35 cm long: it gets all the way down in about 20 seconds and some 21 steps."),
                ("Turn on slow motion and watch the strips below. At what moments does the toy really move forward?",
                 "Only while the feet are apart (the blue bands): from when the support reaches the heel of the loose foot until the fixed foot lands further down. The rest of the time it rocks back and forth on its soles, a to-and-fro that gets nowhere."),
            ],
            "vida": ["The «passive walkers» in robotics labs walk down ramps with no motor or control, just gravity and the shape of their legs. Studying them helped to build robots that use much less energy to walk.",
                     "We use something similar ourselves: when walking, the leg moving forward swings almost like a pendulum, which is why walking at our natural pace is less tiring than going slower or faster."],
        },
    },
}

FONS = {
    "billares": {
        "es": r"""
      <h3>La ley del rebote</h3>
      <p>En cada choque con el borde, la componente de la velocidad perpendicular al borde cambia de signo y la paralela se conserva: el ángulo de salida es igual al de llegada. Si \(\vec n\) es el vector normal unitario en el punto de choque, \[\vec v^{\,\prime} = \vec v - 2(\vec v\cdot\vec n)\,\vec n.\] Entre choques, la bola va en línea recta.</p>
      <h3>El rectángulo: desdoblar la mesa</h3>
      <p>En vez de rebotar, imagina que la bola sigue recta por copias de la mesa reflejadas en cada borde. La trayectoria en la mesa es la recta en esa cuadrícula, doblada. Si la pendiente de la recta (en unidades de los lados) es racional, \(p/q\), la trayectoria se cierra; si es irracional, nunca se cierra y pasa tan cerca como se quiera de cualquier punto de la mesa (teorema de Kronecker).</p>
      <h3>La elipse: una cantidad que se conserva</h3>
      <p>La recta que une un punto de la elipse con los dos focos forma ángulos iguales con la tangente. Por eso un tiro que pasa por un foco rebota pasando por el otro. Más en general, todos los tramos de una trayectoria son tangentes a una misma cónica con los mismos focos (una elipse o una hipérbola confocal), la cáustica: esa cónica fija es lo que hace el movimiento regular. Equivale a que se conserva el producto \(L_1L_2\) de los momentos angulares respecto de los dos focos. El porisma de Poncelet dice además que, si un tiro se cierra en \(n\) rebotes, todos los que tienen la misma cáustica también.</p>
      <h3>El estadio: caos</h3>
      <p>El estadio de Bunimovich son dos semicírculos unidos por dos segmentos. Leonid Bunimovich demostró en 1979 que es ergódico: casi todas las trayectorias llenan la mesa de manera uniforme, y dos tiros cercanos se separan de forma exponencial (exponente de Lyapunov positivo). Lo curioso es que ni el círculo ni el rectángulo son caóticos por separado: el caos sale de juntarlos.</p>
""",
        "ca": r"""
      <h3>La llei del rebot</h3>
      <p>A cada xoc amb la vora, la component de la velocitat perpendicular a la vora canvia de signe i la paral·lela es conserva: l'angle de sortida és igual al d'arribada. Si \(\vec n\) és el vector normal unitari al punt de xoc, \[\vec v^{\,\prime} = \vec v - 2(\vec v\cdot\vec n)\,\vec n.\] Entre xocs, la bola va en línia recta.</p>
      <h3>El rectangle: desplegar la taula</h3>
      <p>En lloc de rebotar, imagina que la bola segueix recta per còpies de la taula reflectides a cada vora. La trajectòria a la taula és la recta en aquesta quadrícula, plegada. Si el pendent de la recta (en unitats dels costats) és racional, \(p/q\), la trajectòria es tanca; si és irracional, no es tanca mai i passa tan a prop com es vulgui de qualsevol punt de la taula (teorema de Kronecker).</p>
      <h3>L'el·lipse: una quantitat que es conserva</h3>
      <p>La recta que uneix un punt de l'el·lipse amb els dos focus forma angles iguals amb la tangent. Per això un tir que passa per un focus rebota passant per l'altre. Més en general, tots els trams d'una trajectòria són tangents a una mateixa cònica amb els mateixos focus (una el·lipse o una hipèrbola confocal), la càustica: aquesta cònica fixa és el que fa el moviment regular. Equival a dir que es conserva el producte \(L_1L_2\) dels moments angulars respecte dels dos focus. El porisma de Poncelet diu a més que, si un tir es tanca en \(n\) rebots, tots els que tenen la mateixa càustica també.</p>
      <h3>L'estadi: caos</h3>
      <p>L'estadi de Bunimóvitx són dos semicercles units per dos segments. Leonid Bunimóvitx va demostrar el 1979 que és ergòdic: gairebé totes les trajectòries omplen la taula de manera uniforme, i dos tirs propers se separen de manera exponencial (exponent de Liapunov positiu). El curiós és que ni el cercle ni el rectangle són caòtics per separat: el caos surt de juntar-los.</p>
""",
        "en": r"""
      <h3>The law of reflection</h3>
      <p>At each collision with the edge, the component of the velocity perpendicular to the edge changes sign and the parallel one is unchanged: the angle out equals the angle in. If \(\vec n\) is the unit normal at the point of impact, \[\vec v^{\,\prime} = \vec v - 2(\vec v\cdot\vec n)\,\vec n.\] Between collisions, the ball moves in a straight line.</p>
      <h3>The rectangle: unfolding the table</h3>
      <p>Instead of bouncing, imagine the ball carries straight on through copies of the table reflected in each edge. The path on the table is the straight line on that grid, folded back. If the line's slope (in units of the sides) is rational, \(p/q\), the path closes up; if it is irrational, it never closes and comes as close as you like to every point of the table (Kronecker's theorem).</p>
      <h3>The ellipse: a conserved quantity</h3>
      <p>The lines joining a point on the ellipse to the two foci make equal angles with the tangent. So a shot through one focus bounces through the other. More generally, all the segments of a path are tangent to a single conic with the same foci (a confocal ellipse or hyperbola), the caustic: that fixed conic is what makes the motion regular. It is equivalent to the conservation of the product \(L_1L_2\) of the angular momenta about the two foci. Poncelet's porism adds that if one shot closes up after \(n\) bounces, so do all the shots with the same caustic.</p>
      <h3>The stadium: chaos</h3>
      <p>Bunimovich's stadium is two semicircles joined by two straight segments. Leonid Bunimovich proved in 1979 that it is ergodic: almost every path fills the table uniformly, and two nearby shots separate exponentially (positive Lyapunov exponent). The curious thing is that neither the circle nor the rectangle is chaotic on its own: the chaos comes from putting them together.</p>
""",
    },
    "espejos": {
        "es": r"""
      <h3>La parábola</h3>
      <p>La parábola \(y = \dfrac{x^2}{4f}\) es el conjunto de puntos que están a la misma distancia del foco \(F = (0, f)\) que de la recta directriz \(y = -f\). En un punto \(P\), la tangente es la bisectriz del ángulo entre \(PF\) y la vertical (la perpendicular a la directriz). Por la ley de la reflexión, un rayo que baja en vertical se refleja justo hacia \(F\), sea cual sea \(P\). Un rayo inclinado ya no cumple esa condición: los rayos reflejados se cruzan en una zona en vez de en un punto (aberración de coma).</p>
      <h3>La elipse</h3>
      <p>La elipse es el conjunto de puntos con \(PF_1 + PF_2 = 2a\). La normal en \(P\) es la bisectriz del ángulo \(F_1PF_2\), así que un rayo que sale de \(F_1\) se refleja hacia \(F_2\). Además, todos los caminos \(F_1 \to P \to F_2\) miden \(2a\): un pulso de luz o de sonido que sale de un foco llega al otro a la vez por todos los caminos. Es el principio de Fermat: la luz sigue caminos de tiempo estacionario.</p>
      <h3>Las cáusticas de la taza</h3>
      <p>En una circunferencia no hay foco: los rayos reflejados no pasan por un punto, pero son tangentes a una curva, su envolvente, donde la luz se acumula (cáustica). Con luz paralela, en una circunferencia de radio \(R\), la envolvente es una nefroide: \[x = \tfrac R4\,(3\cos t - \cos 3t),\qquad y = \tfrac R4\,(3\sin t - \sin 3t).\] Su punta está a \(R/2\) del centro, que es el foco de los rayos cercanos al eje (\(f = R/2\), como en un espejo esférico). Con la luz en un punto de la circunferencia, la cáustica es una cardioide, con la punta en el punto de luz y que llega a \(4R/3\) de él, dos tercios del diámetro.</p>
""",
        "ca": r"""
      <h3>La paràbola</h3>
      <p>La paràbola \(y = \dfrac{x^2}{4f}\) és el conjunt de punts que són a la mateixa distància del focus \(F = (0, f)\) que de la recta directriu \(y = -f\). En un punt \(P\), la tangent és la bisectriu de l'angle entre \(PF\) i la vertical (la perpendicular a la directriu). Per la llei de la reflexió, un raig que baixa en vertical es reflecteix just cap a \(F\), sigui quin sigui \(P\). Un raig inclinat ja no compleix aquesta condició: els raigs reflectits es creuen en una zona en lloc d'en un punt (aberració de coma).</p>
      <h3>L'el·lipse</h3>
      <p>L'el·lipse és el conjunt de punts amb \(PF_1 + PF_2 = 2a\). La normal a \(P\) és la bisectriu de l'angle \(F_1PF_2\), de manera que un raig que surt de \(F_1\) es reflecteix cap a \(F_2\). A més, tots els camins \(F_1 \to P \to F_2\) fan \(2a\): un pols de llum o de so que surt d'un focus arriba a l'altre alhora per tots els camins. És el principi de Fermat: la llum segueix camins de temps estacionari.</p>
      <h3>Les càustiques de la tassa</h3>
      <p>En una circumferència no hi ha focus: els raigs reflectits no passen per un punt, però són tangents a una corba, la seva envolupant, on la llum s'acumula (càustica). Amb llum paral·lela, en una circumferència de radi \(R\), l'envolupant és una nefroide: \[x = \tfrac R4\,(3\cos t - \cos 3t),\qquad y = \tfrac R4\,(3\sin t - \sin 3t).\] La seva punta és a \(R/2\) del centre, que és el focus dels raigs propers a l'eix (\(f = R/2\), com en un mirall esfèric). Amb la llum en un punt de la circumferència, la càustica és una cardioide, amb la punta al punt de llum i que arriba a \(4R/3\) d'ell, dos terços del diàmetre.</p>
""",
        "en": r"""
      <h3>The parabola</h3>
      <p>The parabola \(y = \dfrac{x^2}{4f}\) is the set of points as far from the focus \(F = (0, f)\) as from the directrix \(y = -f\). At a point \(P\), the tangent bisects the angle between \(PF\) and the vertical (the perpendicular to the directrix). By the law of reflection, a ray coming straight down is reflected exactly towards \(F\), whatever \(P\) is. A tilted ray no longer satisfies this: the reflected rays cross in a region instead of at a point (coma).</p>
      <h3>The ellipse</h3>
      <p>The ellipse is the set of points with \(PF_1 + PF_2 = 2a\). The normal at \(P\) bisects the angle \(F_1PF_2\), so a ray leaving \(F_1\) is reflected towards \(F_2\). Moreover, every path \(F_1 \to P \to F_2\) has length \(2a\): a pulse of light or sound leaving one focus reaches the other at the same moment along every path. This is Fermat's principle: light follows paths of stationary time.</p>
      <h3>The cup's caustics</h3>
      <p>A circle has no focus: the reflected rays do not pass through a point, but they are tangent to a curve, their envelope, where light piles up (a caustic). With parallel light in a circle of radius \(R\), the envelope is a nephroid: \[x = \tfrac R4\,(3\cos t - \cos 3t),\qquad y = \tfrac R4\,(3\sin t - \sin 3t).\] Its tip is \(R/2\) from the centre, which is the focus of rays close to the axis (\(f = R/2\), as in a spherical mirror). With the light at a point on the circle, the caustic is a cardioid, with its tip at the light and reaching \(4R/3\) from it, two thirds of the diameter.</p>
""",
    },
    "voladizo": {
        "es": r"""
      <h3>Cuándo aguanta</h3>
      <p>Toma bloques de longitud 1 y numéralos desde arriba. La pila aguanta si, para cada \(k\), el centro de gravedad de los \(k\) bloques de arriba queda sobre el bloque \(k+1\), y el de toda la pila queda sobre la mesa. Si \(x_i\) es la posición del centro del bloque \(i\), el centro de gravedad de los \(k\) de arriba es la media \[G_k = \frac{x_1 + \dots + x_k}{k}.\]</p>
      <h3>La pila óptima</h3>
      <p>Para sobresalir lo máximo, cada centro de gravedad se pone justo en el borde del bloque de debajo. El bloque de arriba sobresale \(\tfrac12\) del segundo. Los dos de arriba juntos tienen su centro de gravedad a \(\tfrac14\) del borde del segundo, así que el segundo sobresale \(\tfrac14\) del tercero. En general, contando desde arriba, el bloque \(k\) sobresale \(\frac{1}{2k}\) del de debajo: al poner un bloque nuevo, con su borde justo bajo el centro de gravedad de los \(k\) de arriba, el centro de gravedad del conjunto se desplaza hacia dentro \(\frac{1}{2(k+1)}\), porque el bloque nuevo pesa uno contra \(k\) y su centro está a \(\tfrac12\). Sumando, \[D_n = \sum_{k=1}^{n}\frac{1}{2k} = \frac{H_n}{2},\qquad H_n = 1 + \frac12 + \dots + \frac1n.\]</p>
      <h3>La serie armónica diverge</h3>
      <p>Nicolás de Oresme lo demostró hacia 1350 agrupando términos: \[1 + \tfrac12 + \big(\tfrac13 + \tfrac14\big) + \big(\tfrac15 + \dots + \tfrac18\big) + \dots \ge 1 + \tfrac12 + \tfrac12 + \tfrac12 + \dots\] Cada grupo suma al menos \(\tfrac12\), así que la suma supera cualquier número. Pero crece muy despacio: \(H_n \approx \ln n + 0{,}5772\) (la constante de Euler-Mascheroni). Para sobresalir \(D\) bloques hacen falta unos \(e^{2D - 0{,}5772}\) bloques: 31 para dos, 227 para tres, más de 12 000 para cinco.</p>
      <h3>Con varios bloques por piso</h3>
      <p>Si se permite poner varios bloques en un mismo nivel (y usar algunos como contrapeso), se llega mucho más lejos. Mike Paterson y Uri Zwick lo estudiaron en 2006, y en 2009, con Yuval Peres, Mikkel Thorup y Peter Winkler, demostraron que el máximo crece como \(n^{1/3}\), muchísimo más deprisa que \(\ln n\).</p>
""",
        "ca": r"""
      <h3>Quan aguanta</h3>
      <p>Pren blocs de llargada 1 i numera'ls des de dalt. La pila aguanta si, per a cada \(k\), el centre de gravetat dels \(k\) blocs de dalt queda sobre el bloc \(k+1\), i el de tota la pila queda sobre la taula. Si \(x_i\) és la posició del centre del bloc \(i\), el centre de gravetat dels \(k\) de dalt és la mitjana \[G_k = \frac{x_1 + \dots + x_k}{k}.\]</p>
      <h3>La pila òptima</h3>
      <p>Per sobresortir el màxim, cada centre de gravetat es posa just a la vora del bloc de sota. El bloc de dalt sobresurt \(\tfrac12\) del segon. Els dos de dalt junts tenen el centre de gravetat a \(\tfrac14\) de la vora del segon, de manera que el segon sobresurt \(\tfrac14\) del tercer. En general, comptant des de dalt, el bloc \(k\) sobresurt \(\frac{1}{2k}\) del de sota: en posar un bloc nou, amb la vora just sota el centre de gravetat dels \(k\) de dalt, el centre de gravetat del conjunt es desplaça cap a dins \(\frac{1}{2(k+1)}\), perquè el bloc nou pesa un contra \(k\) i el seu centre és a \(\tfrac12\). Sumant, \[D_n = \sum_{k=1}^{n}\frac{1}{2k} = \frac{H_n}{2},\qquad H_n = 1 + \frac12 + \dots + \frac1n.\]</p>
      <h3>La sèrie harmònica divergeix</h3>
      <p>Nicolau d'Oresme ho va demostrar cap al 1350 agrupant termes: \[1 + \tfrac12 + \big(\tfrac13 + \tfrac14\big) + \big(\tfrac15 + \dots + \tfrac18\big) + \dots \ge 1 + \tfrac12 + \tfrac12 + \tfrac12 + \dots\] Cada grup suma almenys \(\tfrac12\), de manera que la suma supera qualsevol nombre. Però creix molt a poc a poc: \(H_n \approx \ln n + 0{,}5772\) (la constant d'Euler-Mascheroni). Per sobresortir \(D\) blocs calen uns \(e^{2D - 0{,}5772}\) blocs: 31 per a dos, 227 per a tres, més de 12 000 per a cinc.</p>
      <h3>Amb diversos blocs per pis</h3>
      <p>Si es permet posar diversos blocs en un mateix nivell (i fer-ne servir alguns de contrapès), s'arriba molt més lluny. Mike Paterson i Uri Zwick ho van estudiar el 2006, i el 2009, amb Yuval Peres, Mikkel Thorup i Peter Winkler, van demostrar que el màxim creix com \(n^{1/3}\), moltíssim més de pressa que \(\ln n\).</p>
""",
        "en": r"""
      <h3>When it holds</h3>
      <p>Take blocks of length 1 and number them from the top. The stack holds if, for each \(k\), the centre of gravity of the top \(k\) blocks lies over block \(k+1\), and that of the whole stack lies over the table. If \(x_i\) is the position of the centre of block \(i\), the centre of gravity of the top \(k\) is the mean \[G_k = \frac{x_1 + \dots + x_k}{k}.\]</p>
      <h3>The best stack</h3>
      <p>To stick out as far as possible, each centre of gravity is placed right at the edge of the block below. The top block sticks out \(\tfrac12\) beyond the second. The top two together have their centre of gravity \(\tfrac14\) from the edge of the second block, so the second sticks out \(\tfrac14\) beyond the third. In general, counting from the top, block \(k\) sticks out \(\frac{1}{2k}\) beyond the one below: placing a new block with its edge right under the centre of gravity of the top \(k\) shifts the centre of gravity of the whole lot inwards by \(\frac{1}{2(k+1)}\), because the new block weighs one against \(k\) and its centre is \(\tfrac12\) away. Adding up, \[D_n = \sum_{k=1}^{n}\frac{1}{2k} = \frac{H_n}{2},\qquad H_n = 1 + \frac12 + \dots + \frac1n.\]</p>
      <h3>The harmonic series diverges</h3>
      <p>Nicole Oresme proved it around 1350 by grouping terms: \[1 + \tfrac12 + \big(\tfrac13 + \tfrac14\big) + \big(\tfrac15 + \dots + \tfrac18\big) + \dots \ge 1 + \tfrac12 + \tfrac12 + \tfrac12 + \dots\] Each group adds up to at least \(\tfrac12\), so the sum exceeds any number. But it grows very slowly: \(H_n \approx \ln n + 0.5772\) (the Euler-Mascheroni constant). To stick out \(D\) blocks you need about \(e^{2D - 0.5772}\) blocks: 31 for two, 227 for three, over 12,000 for five.</p>
      <h3>With several blocks per level</h3>
      <p>If several blocks may share a level (and some are used as counterweights), you can go much further. Mike Paterson and Uri Zwick studied this in 2006, and in 2009, with Yuval Peres, Mikkel Thorup and Peter Winkler, they proved that the maximum grows like \(n^{1/3}\), far faster than \(\ln n\).</p>
""",
    },
    "orbitas-kepler": {
        "es": r"""
      <h3>Una sola ley</h3>
      <p>Newton (1687): el Sol, de masa \(M\), atrae al planeta con una fuerza dirigida hacia él y de módulo \(F = GMm/r^2\). La simulación usa unidades en las que \(GM = 1\) y calcula paso a paso la posición y la velocidad con el método de Verlet, que conserva bien la energía.</p>
      <h3>Segunda ley: áreas iguales</h3>
      <p>La fuerza apunta siempre al Sol, así que no hace momento respecto de él y el momento angular \(\vec L = m\,\vec r\times\vec v\) se conserva. El área que barre el radio en un tiempo \(dt\) es \(dA = \tfrac12|\vec r\times\vec v|\,dt\), así que \[\frac{dA}{dt} = \frac{L}{2m} = \text{constante}.\] Sirve para cualquier fuerza central, no solo para la gravedad.</p>
      <h3>Primera ley: cónicas</h3>
      <p>Resolviendo la ecuación del movimiento en polares sale \[r(\theta) = \frac{p}{1 + e\cos\theta},\qquad p = \frac{L^2}{GMm^2},\] una cónica con el Sol en un foco: circunferencia si \(e = 0\), elipse si \(e < 1\), parábola si \(e = 1\) e hipérbola si \(e > 1\). La energía decide cuál: \[E = \tfrac12 mv^2 - \frac{GMm}{r} = -\frac{GMm}{2a}\] (elipse si \(E < 0\)). De ahí sale la ecuación de la fuerza viva, \(v^2 = GM\left(\frac2r - \frac1a\right)\), y la velocidad de escape, \(v_e = \sqrt{2GM/r} = \sqrt2\,v_{\text{circ}}\).</p>
      <h3>Tercera ley</h3>
      <p>El área de la elipse es \(\pi ab\) y se barre a ritmo \(L/(2m)\), así que el periodo es \(T = 2\pi abm/L\). Usando \(b^2 = ap\) y \(p = L^2/(GMm^2)\) queda \[T^2 = \frac{4\pi^2}{GM}\,a^3.\] Con \(GM = 1\), \(T^2/a^3 = 4\pi^2 \approx 39{,}48\), lo que da la simulación en cualquier órbita cerrada.</p>
""",
        "ca": r"""
      <h3>Una sola llei</h3>
      <p>Newton (1687): el Sol, de massa \(M\), atreu el planeta amb una força dirigida cap a ell i de mòdul \(F = GMm/r^2\). La simulació fa servir unitats en què \(GM = 1\) i calcula pas a pas la posició i la velocitat amb el mètode de Verlet, que conserva bé l'energia.</p>
      <h3>Segona llei: àrees iguals</h3>
      <p>La força apunta sempre al Sol, de manera que no fa moment respecte d'ell i el moment angular \(\vec L = m\,\vec r\times\vec v\) es conserva. L'àrea que escombra el radi en un temps \(dt\) és \(dA = \tfrac12|\vec r\times\vec v|\,dt\), així que \[\frac{dA}{dt} = \frac{L}{2m} = \text{constant}.\] Val per a qualsevol força central, no només per a la gravetat.</p>
      <h3>Primera llei: còniques</h3>
      <p>Resolent l'equació del moviment en polars surt \[r(\theta) = \frac{p}{1 + e\cos\theta},\qquad p = \frac{L^2}{GMm^2},\] una cònica amb el Sol en un focus: circumferència si \(e = 0\), el·lipse si \(e < 1\), paràbola si \(e = 1\) i hipèrbola si \(e > 1\). L'energia decideix quina: \[E = \tfrac12 mv^2 - \frac{GMm}{r} = -\frac{GMm}{2a}\] (el·lipse si \(E < 0\)). D'aquí surt l'equació de la força viva, \(v^2 = GM\left(\frac2r - \frac1a\right)\), i la velocitat d'escapament, \(v_e = \sqrt{2GM/r} = \sqrt2\,v_{\text{circ}}\).</p>
      <h3>Tercera llei</h3>
      <p>L'àrea de l'el·lipse és \(\pi ab\) i s'escombra a ritme \(L/(2m)\), de manera que el període és \(T = 2\pi abm/L\). Fent servir \(b^2 = ap\) i \(p = L^2/(GMm^2)\) queda \[T^2 = \frac{4\pi^2}{GM}\,a^3.\] Amb \(GM = 1\), \(T^2/a^3 = 4\pi^2 \approx 39{,}48\), que és el que dona la simulació en qualsevol òrbita tancada.</p>
""",
        "en": r"""
      <h3>A single law</h3>
      <p>Newton (1687): the Sun, of mass \(M\), pulls the planet with a force directed towards it, of size \(F = GMm/r^2\). The simulation uses units in which \(GM = 1\) and computes position and velocity step by step with the Verlet method, which conserves energy well.</p>
      <h3>Second law: equal areas</h3>
      <p>The force always points at the Sun, so it exerts no torque about it and the angular momentum \(\vec L = m\,\vec r\times\vec v\) is conserved. The area swept by the radius in a time \(dt\) is \(dA = \tfrac12|\vec r\times\vec v|\,dt\), so \[\frac{dA}{dt} = \frac{L}{2m} = \text{constant}.\] This holds for any central force, not only gravity.</p>
      <h3>First law: conics</h3>
      <p>Solving the equation of motion in polar coordinates gives \[r(\theta) = \frac{p}{1 + e\cos\theta},\qquad p = \frac{L^2}{GMm^2},\] a conic with the Sun at one focus: a circle if \(e = 0\), an ellipse if \(e < 1\), a parabola if \(e = 1\) and a hyperbola if \(e > 1\). The energy decides which: \[E = \tfrac12 mv^2 - \frac{GMm}{r} = -\frac{GMm}{2a}\] (an ellipse if \(E < 0\)). From this comes the vis-viva equation, \(v^2 = GM\left(\frac2r - \frac1a\right)\), and the escape speed, \(v_e = \sqrt{2GM/r} = \sqrt2\,v_{\text{circ}}\).</p>
      <h3>Third law</h3>
      <p>The area of the ellipse is \(\pi ab\) and it is swept at rate \(L/(2m)\), so the period is \(T = 2\pi abm/L\). Using \(b^2 = ap\) and \(p = L^2/(GMm^2)\) gives \[T^2 = \frac{4\pi^2}{GM}\,a^3.\] With \(GM = 1\), \(T^2/a^3 = 4\pi^2 \approx 39.48\), which is what the simulation gives for any closed orbit.</p>
""",
    },
    "pajaro-carpintero": {
        "es": r"""
      <h3>Dos fases</h3>
      <p>El modelo tiene dos variables: la altura \(z\) del anillo y el ángulo \(\theta\) del pájaro respecto del anillo. El agujero del anillo tiene una holgura: mientras \(|\theta| < \theta_j\), el anillo está recto y suelto y cae con la gravedad (con algo de rozamiento); cuando \(|\theta| \ge \theta_j\), el anillo se inclina, se atasca contra la barra y se para de golpe. Es un sistema que cambia de ecuaciones según la fase, como muchos mecanismos con rozamiento y choques.</p>
      <h3>La oscilación</h3>
      <p>Mientras tanto, el pájaro oscila sobre el muelle: \[\ddot\theta = -\omega^2\theta - \gamma\dot\theta,\qquad \omega = 2\pi f,\] donde \(f\) es la frecuencia del muelle (el control «Muelle») y \(\gamma\) un amortiguamiento. Cuando \(\theta\) llega al ángulo del pico, este golpea la barra y rebota con un coeficiente de restitución \(e = 0{,}6\): el toc.</p>
      <h3>De dónde sale la energía</h3>
      <p>Cada vez que el anillo se atasca, la velocidad de caída que llevaba se pasa de golpe al balanceo del pájaro (en el modelo, \(\Delta\dot\theta = \kappa\,|\dot z|\), en el sentido en que ya se movía). Así la oscilación recupera lo que pierde en el amortiguamiento y en los golpes del pico, y el ciclo se repite. En cada ciclo se baja un poco y se gasta energía potencial: si en un ciclo baja \(\Delta z\), la energía disipada es \(mg\,\Delta z\). Es una oscilación autoexcitada: la frecuencia la pone el muelle, y la amplitud se ajusta sola hasta que lo que entra en cada ciclo es igual a lo que sale.</p>
      <h3>El papel de la holgura</h3>
      <p>La holgura \(\theta_j\) decide qué fracción de cada oscilación pasa el anillo suelto. Si es muy pequeña, la oscilación no llega a soltarlo con energía suficiente y se queda atascado; si es muy grande, pasa casi todo el tiempo suelto y baja resbalando. Friedrich Pfeiffer estudió este juguete en los años ochenta como ejemplo de sistema con choques y rozamiento.</p>
""",
        "ca": r"""
      <h3>Dues fases</h3>
      <p>El model té dues variables: l'alçada \(z\) de l'anell i l'angle \(\theta\) del picot respecte de l'anell. El forat de l'anell té un joc: mentre \(|\theta| < \theta_j\), l'anell està recte i solt i cau amb la gravetat (amb una mica de fregament); quan \(|\theta| \ge \theta_j\), l'anell s'inclina, s'encalla contra la barra i s'atura de cop. És un sistema que canvia d'equacions segons la fase, com molts mecanismes amb fregament i xocs.</p>
      <h3>L'oscil·lació</h3>
      <p>Mentrestant, el picot oscil·la sobre la molla: \[\ddot\theta = -\omega^2\theta - \gamma\dot\theta,\qquad \omega = 2\pi f,\] on \(f\) és la freqüència de la molla (el control «Molla») i \(\gamma\) un esmorteïment. Quan \(\theta\) arriba a l'angle del bec, aquest pica la barra i rebota amb un coeficient de restitució \(e = 0{,}6\): el toc.</p>
      <h3>D'on surt l'energia</h3>
      <p>Cada vegada que l'anell s'encalla, la velocitat de caiguda que portava passa de cop al balanceig del picot (al model, \(\Delta\dot\theta = \kappa\,|\dot z|\), en el sentit en què ja es movia). Així l'oscil·lació recupera el que perd en l'esmorteïment i en els cops del bec, i el cicle es repeteix. A cada cicle baixa una mica i es gasta energia potencial: si en un cicle baixa \(\Delta z\), l'energia dissipada és \(mg\,\Delta z\). És una oscil·lació autoexcitada: la freqüència la posa la molla, i l'amplitud s'ajusta sola fins que el que entra a cada cicle és igual al que surt.</p>
      <h3>El paper del joc</h3>
      <p>El joc \(\theta_j\) decideix quina fracció de cada oscil·lació passa l'anell solt. Si és molt petit, l'oscil·lació no arriba a deixar-lo anar amb prou energia i es queda encallat; si és molt gran, passa gairebé tot el temps solt i baixa relliscant. Friedrich Pfeiffer va estudiar aquesta joguina als anys vuitanta com a exemple de sistema amb xocs i fregament.</p>
""",
        "en": r"""
      <h3>Two phases</h3>
      <p>The model has two variables: the height \(z\) of the ring and the angle \(\theta\) of the bird relative to the ring. The ring's hole has some play: while \(|\theta| < \theta_j\), the ring is straight and loose and falls under gravity (with a little friction); when \(|\theta| \ge \theta_j\), the ring tilts, jams against the pole and stops dead. It is a system whose equations change with the phase, like many mechanisms with friction and impacts.</p>
      <h3>The oscillation</h3>
      <p>Meanwhile, the bird oscillates on the spring: \[\ddot\theta = -\omega^2\theta - \gamma\dot\theta,\qquad \omega = 2\pi f,\] where \(f\) is the spring's frequency (the «Spring» control) and \(\gamma\) a damping term. When \(\theta\) reaches the beak's angle, the beak hits the pole and bounces back with a coefficient of restitution \(e = 0.6\): the tock.</p>
      <h3>Where the energy comes from</h3>
      <p>Every time the ring jams, the falling speed it had is suddenly passed on to the bird's swing (in the model, \(\Delta\dot\theta = \kappa\,|\dot z|\), in the direction it was already moving). So the oscillation recovers what it loses to damping and to the beak's knocks, and the cycle repeats. Each cycle it drops a little and uses up potential energy: if it drops \(\Delta z\) in a cycle, the energy dissipated is \(mg\,\Delta z\). It is a self-excited oscillation: the spring sets the frequency, and the amplitude adjusts itself until what goes in each cycle equals what comes out.</p>
      <h3>The role of the play</h3>
      <p>The play \(\theta_j\) decides what fraction of each oscillation the ring spends loose. If it is very small, the oscillation cannot free it with enough energy and it stays stuck; if it is very large, it is loose almost all the time and slides down. Friedrich Pfeiffer studied this toy in the 1980s as an example of a system with impacts and friction.</p>
""",
    },
    "elefante-rampa": {
        "es": r"""
      <h3>Un tentetieso</h3>
      <p>Cuando los pies están juntos, las dos suelas forman un solo arco de radio \(R\) (en el juguete, unos 8,6 cm). Al rodar sin deslizar sobre un plano, el centro de curvatura \(C\) del arco se mantiene a altura \(R\) sobre el plano. Si el centro de masas \(G\) está a una distancia \(h < R\) por debajo de \(C\) y el cuerpo se inclina un ángulo \(\varphi\), su altura es \(R - h\cos\varphi\), mínima en \(\varphi = 0\): el equilibrio es estable y el juguete se mece. Para oscilaciones pequeñas, con momento de inercia \(I_G\) respecto de \(G\), \[T = 2\pi\sqrt{\frac{I_G + m(R - h)^2}{mgh}}.\]</p>
      <h3>En la rampa</h3>
      <p>En una rampa de ángulo \(\gamma\) (aquí \(\tan\gamma = 5/35\), unos 8,1°), el equilibrio se desplaza: el juguete se queda inclinado un ángulo \(\varphi_0\) con \(h\sin\varphi_0 = R\sin\gamma\), que solo existe si \(R\sin\gamma < h\). Si la rampa es demasiado empinada, no hay equilibrio y se va apoyando cada vez más delante.</p>
      <h3>El paso</h3>
      <p>El pie de detrás cuelga de un eje cerca de \(G\) y se puede abrir hasta un tope. Al rodar hacia atrás sobre el arco, el apoyo llega al final de ese pie; allí el pie se frena, pero el cuerpo sigue girando por inercia y los pies se separan (tic). El tentetieso vuelve hacia delante con los pies abiertos y el pie de delante aterriza más abajo; el de detrás queda libre y la gravedad lo lleva contra el fijo (tac). Solo en ese tramo con los pies abiertos el apoyo avanza rampa abajo; el resto es un vaivén de ida y vuelta.</p>
      <h3>El balance de energía</h3>
      <p>Cada paso de longitud \(s\) baja el centro de masas \(s\sin\gamma\): con \(s \approx 1{,}6\) cm, unos 2,3 mm. Esa energía potencial, \(mg\,s\sin\gamma\), se pierde en los dos choques inelásticos de los pies y en el roce de las suelas. Por eso hay una ventana de pendientes: con poca pendiente, lo que gana no cubre lo que pierde y se queda meciéndose; con mucha, se desboca. El modelo sigue la descripción de Christian Ucke (2012) y el de Leine, Glocker y Van Campen (2003).</p>
""",
        "ca": r"""
      <h3>Un tentetieso</h3>
      <p>Quan els peus són junts, les dues soles formen un sol arc de radi \(R\) (a la joguina, uns 8,6 cm). En rodolar sense lliscar sobre un pla, el centre de curvatura \(C\) de l'arc es manté a alçada \(R\) sobre el pla. Si el centre de masses \(G\) és a una distància \(h < R\) per sota de \(C\) i el cos s'inclina un angle \(\varphi\), la seva alçada és \(R - h\cos\varphi\), mínima a \(\varphi = 0\): l'equilibri és estable i la joguina es gronxa. Per a oscil·lacions petites, amb moment d'inèrcia \(I_G\) respecte de \(G\), \[T = 2\pi\sqrt{\frac{I_G + m(R - h)^2}{mgh}}.\]</p>
      <h3>A la rampa</h3>
      <p>En una rampa d'angle \(\gamma\) (aquí \(\tan\gamma = 5/35\), uns 8,1°), l'equilibri es desplaça: la joguina es queda inclinada un angle \(\varphi_0\) amb \(h\sin\varphi_0 = R\sin\gamma\), que només existeix si \(R\sin\gamma < h\). Si la rampa és massa costeruda, no hi ha equilibri i es va recolzant cada vegada més endavant.</p>
      <h3>El pas</h3>
      <p>El peu de darrere penja d'un eix a prop de \(G\) i es pot obrir fins a un topall. En rodolar cap enrere sobre l'arc, el suport arriba al final d'aquest peu; allà el peu es frena, però el cos continua girant per inèrcia i els peus se separen (tic). El tentetieso torna cap endavant amb els peus oberts i el peu de davant aterra més avall; el de darrere queda lliure i la gravetat el porta contra el fix (tac). Només en aquest tram amb els peus oberts el suport avança rampa avall; la resta és un vaivé d'anada i tornada.</p>
      <h3>El balanç d'energia</h3>
      <p>Cada pas de llargada \(s\) baixa el centre de masses \(s\sin\gamma\): amb \(s \approx 1{,}6\) cm, uns 2,3 mm. Aquesta energia potencial, \(mg\,s\sin\gamma\), es perd en els dos xocs inelàstics dels peus i en el frec de les soles. Per això hi ha una finestra de pendents: amb poc pendent, el que guanya no cobreix el que perd i es queda gronxant-se; amb molt, es desboca. El model segueix la descripció de Christian Ucke (2012) i el de Leine, Glocker i Van Campen (2003).</p>
""",
        "en": r"""
      <h3>A roly-poly</h3>
      <p>When the feet are together, the two soles form a single arc of radius \(R\) (on the toy, about 8.6 cm). Rolling without slipping on a plane, the arc's centre of curvature \(C\) stays at height \(R\) above the plane. If the centre of mass \(G\) is a distance \(h < R\) below \(C\) and the body tilts by an angle \(\varphi\), its height is \(R - h\cos\varphi\), lowest at \(\varphi = 0\): the equilibrium is stable and the toy rocks. For small oscillations, with moment of inertia \(I_G\) about \(G\), \[T = 2\pi\sqrt{\frac{I_G + m(R - h)^2}{mgh}}.\]</p>
      <h3>On the ramp</h3>
      <p>On a ramp at angle \(\gamma\) (here \(\tan\gamma = 5/35\), about 8.1°), the equilibrium shifts: the toy settles tilted at an angle \(\varphi_0\) with \(h\sin\varphi_0 = R\sin\gamma\), which only exists if \(R\sin\gamma < h\). If the ramp is too steep there is no equilibrium and it leans further and further forward.</p>
      <h3>The step</h3>
      <p>The back foot hangs from an axle near \(G\) and can open up to a stop. Rolling backwards on the arc, the support reaches the end of that foot; there the foot is held back, but the body keeps turning by inertia and the feet separate (tick). The roly-poly swings forward again with its feet apart and the front foot lands further down; the back foot is left free and gravity brings it against the fixed one (tock). Only in that stretch with the feet apart does the support move down the ramp; the rest is a to-and-fro.</p>
      <h3>The energy balance</h3>
      <p>Each step of length \(s\) lowers the centre of mass by \(s\sin\gamma\): with \(s \approx 1.6\) cm, about 2.3 mm. That potential energy, \(mg\,s\sin\gamma\), is lost in the two inelastic collisions of the feet and in the rubbing of the soles. That is why there is a window of slopes: with too little slope, what it gains does not cover what it loses and it just rocks; with too much, it runs away. The model follows Christian Ucke's description (2012) and the model of Leine, Glocker and Van Campen (2003).</p>
""",
    },
}

MES = {'billares': [('Billar dinámico', 'https://es.wikipedia.org/wiki/Billar_din%C3%A1mico', 'es'), ('El·lipse', 'https://ca.wikipedia.org/wiki/El%C2%B7lipse', 'ca'), ('Dynamical billiards', 'https://en.wikipedia.org/wiki/Dynamical_billiards', 'en')], 'espejos': [('Paràbola', 'https://ca.wikipedia.org/wiki/Par%C3%A0bola', 'ca'), ('Espill parabòlic', 'https://ca.wikipedia.org/wiki/Espill_parab%C3%B2lic', 'ca'), ('Caustic (optics)', 'https://en.wikipedia.org/wiki/Caustic_(optics)', 'en'), ('Nephroid', 'https://en.wikipedia.org/wiki/Nephroid', 'en')], 'voladizo': [('Problema del apilado de bloques', 'https://es.wikipedia.org/wiki/Problema_del_apilado_de_bloques', 'es'), ('Serie armónica', 'https://es.wikipedia.org/wiki/Serie_arm%C3%B3nica_(matem%C3%A1tica)', 'es'), ('Sèrie harmònica', 'https://ca.wikipedia.org/wiki/S%C3%A8rie_harm%C3%B2nica', 'ca'), ('Block-stacking problem', 'https://en.wikipedia.org/wiki/Block-stacking_problem', 'en')], 'orbitas-kepler': [('Leyes de Kepler', 'https://es.wikipedia.org/wiki/Leyes_de_Kepler', 'es'), ('Velocidad de escape', 'https://es.wikipedia.org/wiki/Velocidad_de_escape', 'es'), ('Lleis de Kepler', 'https://ca.wikipedia.org/wiki/Lleis_de_Kepler', 'ca'), ("Kepler's laws of planetary motion", 'https://en.wikipedia.org/wiki/Kepler%27s_laws_of_planetary_motion', 'en')], 'pajaro-carpintero': [('Fricció', 'https://ca.wikipedia.org/wiki/Fricci%C3%B3', 'ca'), ('Stick–slip phenomenon', 'https://en.wikipedia.org/wiki/Stick%E2%80%93slip_phenomenon', 'en')], 'elefante-rampa': [('Pla inclinat', 'https://ca.wikipedia.org/wiki/Pla_inclinat', 'ca'), ('Passive dynamics', 'https://en.wikipedia.org/wiki/Passive_dynamics', 'en')]}

CLASSE = {}
