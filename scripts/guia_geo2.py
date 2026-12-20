"""Guia comuna (jocs_guia.py) de la secció «Geometria i formes», segona part: con
d'Apol·loni, banda de Möbius, fractals, joc del caos, tessel·lacions, joc de la vida i
problema del sofà."""

GUIA = {
    "secciones-conicas": {
        "es": {
            "que": "Un cono doble cortado por un plano. Según cómo inclines el plano, el corte es una circunferencia, una elipse, una parábola o una hipérbola: las cuatro curvas que describen órbitas, chorros de agua y antenas.",
            "descobriras": "Qué decide cuál de las cuatro sale, dónde están los focos y por qué la hipérbola tiene dos ramas.",
            "mates": "Cónicas, ángulos, focos y excentricidad, lugares geométricos, geometría en el espacio.",
            "nivell": "Desde 4.º de ESO; las ecuaciones, en 1.º de BTL · 15 minutos",
            "reptes": [
                ("Pon la inclinación a cero y ve subiéndola poco a poco. ¿En qué momento la elipse deja de cerrarse?",
                 "Justo cuando el plano queda igual de inclinado que la generatriz (el lado del cono): ahí sale la parábola, que se abre hacia el infinito. Si lo inclinas un poco más, el plano corta también la hoja de arriba y aparece la hipérbola."),
                ("Elige la elipse y activa las esferas de Dandelin. ¿Dónde tocan el plano? Coge un punto cualquiera de la elipse: ¿qué no cambia?",
                 "Las dos esferas tocan el plano en los dos focos. Para cualquier punto de la elipse, la suma de sus distancias a los dos focos es siempre la misma: es lo que mide un trozo de generatriz entre las dos circunferencias donde las esferas tocan el cono."),
                ("Con la hipérbola, separa las piezas. ¿Por qué tiene dos ramas? ¿Y por qué un cono de madera solo enseña una?",
                 "Porque el plano, tan inclinado, corta las dos hojas del cono doble: cada rama sale de una hoja. Un cono de madera es una sola hoja, así que solo puede enseñar una de las dos ramas."),
            ],
            "vida": ["Los planetas y los cometas giran en elipses con el Sol en un foco; un chorro de agua y una pelota lanzada dibujan parábolas; la luz de una lámpara con pantalla cilíndrica dibuja hipérbolas en la pared.",
                     "Las antenas parabólicas y los faros de los coches usan la propiedad del foco de la parábola: los rayos paralelos al eje se reflejan todos hacia el foco, y al revés."],
        },
        "ca": {
            "que": "Un con doble tallat per un pla. Segons com inclinis el pla, el tall és una circumferència, una el·lipse, una paràbola o una hipèrbola: les quatre corbes que descriuen òrbites, dolls d'aigua i antenes.",
            "descobriras": "Què decideix quina de les quatre surt, on són els focus i per què la hipèrbola té dues branques.",
            "mates": "Còniques, angles, focus i excentricitat, llocs geomètrics, geometria a l'espai.",
            "nivell": "Des de 4t d'ESO; les equacions, a 1r de BTL · 15 minuts",
            "reptes": [
                ("Posa la inclinació a zero i ves-la pujant a poc a poc. En quin moment l'el·lipse deixa de tancar-se?",
                 "Just quan el pla queda igual d'inclinat que la generatriu (el costat del con): aquí surt la paràbola, que s'obre cap a l'infinit. Si l'inclines una mica més, el pla talla també el full de dalt i apareix la hipèrbola."),
                ("Tria l'el·lipse i activa les esferes de Dandelin. On toquen el pla? Agafa un punt qualsevol de l'el·lipse: què no canvia?",
                 "Les dues esferes toquen el pla als dos focus. Per a qualsevol punt de l'el·lipse, la suma de les seves distàncies als dos focus és sempre la mateixa: és el que mesura un tros de generatriu entre les dues circumferències on les esferes toquen el con."),
                ("Amb la hipèrbola, separa les peces. Per què té dues branques? I per què un con de fusta només n'ensenya una?",
                 "Perquè el pla, tan inclinat, talla els dos fulls del con doble: cada branca surt d'un full. Un con de fusta és un sol full, així que només pot ensenyar una de les dues branques."),
            ],
            "vida": ["Els planetes i els cometes giren en el·lipses amb el Sol en un focus; un doll d'aigua i una pilota llançada dibuixen paràboles; la llum d'un llum amb pantalla cilíndrica dibuixa hipèrboles a la paret.",
                     "Les antenes parabòliques i els fars dels cotxes fan servir la propietat del focus de la paràbola: els raigs paral·lels a l'eix es reflecteixen tots cap al focus, i al revés."],
        },
        "en": {
            "que": "A double cone cut by a plane. Depending on how you tilt the plane, the cut is a circle, an ellipse, a parabola or a hyperbola: the four curves that describe orbits, jets of water and dish antennas.",
            "descobriras": "What decides which of the four you get, where the foci are and why the hyperbola has two branches.",
            "mates": "Conics, angles, foci and eccentricity, loci, geometry in space.",
            "nivell": "From 4th ESO; the equations, in 1st BTL · 15 minutes",
            "reptes": [
                ("Set the tilt to zero and raise it little by little. At what moment does the ellipse stop closing?",
                 "Exactly when the plane is as steep as the slant side of the cone: then you get the parabola, which opens out to infinity. Tilt it a bit more and the plane also cuts the upper nappe, and the hyperbola appears."),
                ("Choose the ellipse and turn on the Dandelin spheres. Where do they touch the plane? Take any point on the ellipse: what stays the same?",
                 "The two spheres touch the plane at the two foci. For any point on the ellipse, the sum of its distances to the two foci is always the same: it is the length of a piece of slant line between the two circles where the spheres touch the cone."),
                ("With the hyperbola, pull the pieces apart. Why does it have two branches? And why does a wooden cone show only one?",
                 "Because the plane, being so steep, cuts both nappes of the double cone: each branch comes from one nappe. A wooden cone is a single nappe, so it can only show one of the two branches."),
            ],
            "vida": ["Planets and comets move in ellipses with the Sun at one focus; a jet of water and a thrown ball trace parabolas; the light from a lamp with a cylindrical shade draws hyperbolas on the wall.",
                     "Satellite dishes and car headlights use the focus of the parabola: rays parallel to the axis all reflect to the focus, and the other way round."],
        },
    },
    "mobius": {
        "es": {
            "que": "Una tira de papel con media vuelta antes de pegar los extremos. Parece una cinta normal, pero tiene una sola cara y un solo borde, y al cortarla pasan cosas que nadie se espera.",
            "descobriras": "Qué quiere decir que una superficie tenga una sola cara y cómo cambia todo con el número de medias vueltas.",
            "mates": "Topología: caras, bordes, orientabilidad. Conjeturar, comprobar y contar.",
            "nivell": "Desde 1.º de ESO (y antes, con papel y tijeras) · 15 minutos",
            "reptes": [
                ("Con 1 media vuelta, pulsa «Pintar una cara». ¿Qué parte de la banda queda sin pintar?",
                 "Ninguna: sin cruzar ningún borde se pinta la banda entera, por dentro y por fuera. Tiene una sola cara."),
                ("Antes de cortar por la mitad la banda de 1 media vuelta, apuesta: ¿cuántas piezas saldrán? Luego compruébalo.",
                 "Una sola: una banda el doble de larga con 4 medias vueltas (dos vueltas enteras). Como tiene un número par de medias vueltas, esa banda nueva ya tiene dos caras."),
                ("Ahora con 2 medias vueltas: ¿cuántas caras y bordes tiene? ¿Qué sale al cortarla por la mitad?",
                 "Tiene 2 caras y 2 bordes, como una cinta normal. Al cortarla salen dos bandas, cada una con 2 medias vueltas, enlazadas entre sí como dos eslabones."),
            ],
            "vida": ["Hay cintas transportadoras y cintas de impresora con media vuelta: se gastan por las dos «caras» por igual y duran el doble.",
                     "El símbolo del reciclaje son tres flechas que forman una banda de Möbius, y hay esculturas, joyas y hasta pistas de montaña rusa con esta forma."],
        },
        "ca": {
            "que": "Una tira de paper amb mitja volta abans d'enganxar-ne els extrems. Sembla una cinta normal, però té una sola cara i una sola vora, i quan la talles passen coses que ningú no s'espera.",
            "descobriras": "Què vol dir que una superfície tingui una sola cara i com canvia tot amb el nombre de mitges voltes.",
            "mates": "Topologia: cares, vores, orientabilitat. Conjecturar, comprovar i comptar.",
            "nivell": "Des de 1r d'ESO (i abans, amb paper i tisores) · 15 minuts",
            "reptes": [
                ("Amb 1 mitja volta, prem «Pinta una cara». Quina part de la banda queda sense pintar?",
                 "Cap: sense creuar cap vora es pinta la banda sencera, per dins i per fora. Té una sola cara."),
                ("Abans de tallar pel mig la banda d'1 mitja volta, aposta: quantes peces en sortiran? Després comprova-ho.",
                 "Una de sola: una banda el doble de llarga amb 4 mitges voltes (dues voltes senceres). Com que té un nombre parell de mitges voltes, aquesta banda nova ja té dues cares."),
                ("Ara amb 2 mitges voltes: quantes cares i vores té? Què surt si la talles pel mig?",
                 "Té 2 cares i 2 vores, com una cinta normal. En tallar-la surten dues bandes, cadascuna amb 2 mitges voltes, enllaçades entre si com dues baules."),
            ],
            "vida": ["Hi ha cintes transportadores i cintes d'impressora amb mitja volta: es gasten per les dues «cares» per igual i duren el doble.",
                     "El símbol del reciclatge són tres fletxes que formen una banda de Möbius, i hi ha escultures, joies i fins i tot muntanyes russes amb aquesta forma."],
        },
        "en": {
            "que": "A strip of paper given a half twist before the ends are joined. It looks like an ordinary loop, but it has only one side and one edge, and cutting it does things nobody expects.",
            "descobriras": "What it means for a surface to have only one side and how everything changes with the number of half twists.",
            "mates": "Topology: sides, edges, orientability. Conjecturing, checking and counting.",
            "nivell": "From 1st ESO (and earlier, with paper and scissors) · 15 minutes",
            "reptes": [
                ("With 1 half twist, press «Paint one side». Which part of the strip is left unpainted?",
                 "None: without crossing any edge the whole strip gets painted, inside and out. It has only one side."),
                ("Before cutting the 1-half-twist strip down the middle, make a bet: how many pieces will you get? Then check.",
                 "Just one: a strip twice as long with 4 half twists (two full twists). Because it has an even number of half twists, the new strip has two sides."),
                ("Now with 2 half twists: how many sides and edges does it have? What do you get when you cut it down the middle?",
                 "It has 2 sides and 2 edges, like an ordinary loop. Cutting it gives two strips, each with 2 half twists, linked together like two links of a chain."),
            ],
            "vida": ["Some conveyor belts and printer ribbons have a half twist: they wear evenly on both «sides» and last twice as long.",
                     "The recycling symbol is three arrows forming a Möbius strip, and there are sculptures, jewellery and even roller-coaster tracks with this shape."],
        },
    },
    "fractales": {
        "es": {
            "que": "Tres figuras que se construyen repitiendo una regla sencilla una y otra vez: el copo de Koch, el triángulo de Sierpinski y el conjunto de Mandelbrot. Se parecen a sí mismas a cualquier escala.",
            "descobriras": "Cómo una figura puede tener perímetro infinito y área finita, y qué es una dimensión que no es un número entero.",
            "mates": "Sucesiones geométricas, límites, áreas y perímetros, logaritmos, números complejos.",
            "nivell": "Desde 3.º de ESO; la dimensión, desde 4.º; Mandelbrot, en BTL · 15 minutos",
            "reptes": [
                ("Copo de Koch: sube las iteraciones de 0 a 3. ¿Cuántos lados tiene en cada paso? ¿Y cuánto mide el perímetro si el triángulo empieza con lados de 1?",
                 "Cada lado se convierte en 4, así que hay 3, 12, 48 y 192 lados. Cada uno mide un tercio del anterior, así que el perímetro se multiplica por 4/3: 3, 4, 5,33… y 7,11… Crece sin límite."),
                ("Triángulo de Sierpinski: ¿qué fracción del área queda después de 3 iteraciones? ¿Y si siguieras para siempre?",
                 "Cada paso deja 3/4 de lo que había: (3/4)³ = 27/64, un 42 %. Como (3/4)ⁿ tiende a 0, al final el área es cero, aunque la figura siga ahí."),
                ("Mandelbrot: calcula a mano z → z² + c empezando en z = 0, para c = 1 y para c = −1. ¿Cuál está dentro del conjunto? Búscalos en el dibujo.",
                 "Con c = 1 sale 0, 1, 2, 5, 26…: se escapa, está fuera. Con c = −1 sale 0, −1, 0, −1…: se queda dando vueltas, está dentro (en el círculo grande a la izquierda del cuerpo principal)."),
            ],
            "vida": ["Las costas, los helechos, el brócoli romanesco, los rayos y los vasos sanguíneos tienen forma fractal: se ramifican de manera parecida a distintas escalas.",
                     "Las antenas de muchos móviles tienen forma fractal para recibir bien varias frecuencias, y los fractales se usan para generar paisajes y montañas en el cine y los videojuegos."],
        },
        "ca": {
            "que": "Tres figures que es construeixen repetint una regla senzilla un cop i un altre: el floc de Koch, el triangle de Sierpinski i el conjunt de Mandelbrot. S'assemblen a si mateixes a qualsevol escala.",
            "descobriras": "Com una figura pot tenir perímetre infinit i àrea finita, i què és una dimensió que no és un nombre enter.",
            "mates": "Successions geomètriques, límits, àrees i perímetres, logaritmes, nombres complexos.",
            "nivell": "Des de 3r d'ESO; la dimensió, des de 4t; Mandelbrot, a BTL · 15 minuts",
            "reptes": [
                ("Floc de Koch: puja les iteracions de 0 a 3. Quants costats té a cada pas? I quant mesura el perímetre si el triangle comença amb costats d'1?",
                 "Cada costat es converteix en 4, així que hi ha 3, 12, 48 i 192 costats. Cadascun mesura un terç de l'anterior, així que el perímetre es multiplica per 4/3: 3, 4, 5,33… i 7,11… Creix sense límit."),
                ("Triangle de Sierpinski: quina fracció de l'àrea queda després de 3 iteracions? I si continuessis per sempre?",
                 "Cada pas deixa 3/4 del que hi havia: (3/4)³ = 27/64, un 42 %. Com que (3/4)ⁿ tendeix a 0, al final l'àrea és zero, encara que la figura continuï allà."),
                ("Mandelbrot: calcula a mà z → z² + c començant a z = 0, per a c = 1 i per a c = −1. Quin és dins del conjunt? Busca'ls al dibuix.",
                 "Amb c = 1 surt 0, 1, 2, 5, 26…: s'escapa, és fora. Amb c = −1 surt 0, −1, 0, −1…: es queda fent voltes, és dins (al cercle gran a l'esquerra del cos principal)."),
            ],
            "vida": ["Les costes, les falgueres, el bròquil romanesco, els llamps i els vasos sanguinis tenen forma fractal: es ramifiquen de manera semblant a escales diferents.",
                     "Les antenes de molts mòbils tenen forma fractal per rebre bé diverses freqüències, i els fractals es fan servir per generar paisatges i muntanyes al cinema i als videojocs."],
        },
        "en": {
            "que": "Three figures built by repeating a simple rule over and over: the Koch snowflake, the Sierpinski triangle and the Mandelbrot set. They look like themselves at every scale.",
            "descobriras": "How a figure can have an infinite perimeter and a finite area, and what a dimension that isn't a whole number is.",
            "mates": "Geometric sequences, limits, areas and perimeters, logarithms, complex numbers.",
            "nivell": "From 3rd ESO; the dimension, from 4th; Mandelbrot, in BTL · 15 minutes",
            "reptes": [
                ("Koch snowflake: raise the iterations from 0 to 3. How many sides are there at each step? And how long is the perimeter if the triangle starts with sides of 1?",
                 "Each side becomes 4, so there are 3, 12, 48 and 192 sides. Each is a third as long as before, so the perimeter is multiplied by 4/3: 3, 4, 5.33… and 7.11… It grows without limit."),
                ("Sierpinski triangle: what fraction of the area is left after 3 iterations? And if you carried on for ever?",
                 "Each step keeps 3/4 of what was there: (3/4)³ = 27/64, about 42 %. Since (3/4)ⁿ tends to 0, in the end the area is zero, even though the figure is still there."),
                ("Mandelbrot: work out z → z² + c by hand starting from z = 0, for c = 1 and for c = −1. Which one is inside the set? Find them in the picture.",
                 "With c = 1 you get 0, 1, 2, 5, 26…: it escapes, so it's outside. With c = −1 you get 0, −1, 0, −1…: it keeps going round, so it's inside (in the big disc to the left of the main body)."),
            ],
            "vida": ["Coastlines, ferns, Romanesco broccoli, lightning and blood vessels have fractal shapes: they branch in a similar way at different scales.",
                     "Many mobile phone antennas are fractal-shaped so they pick up several frequencies well, and fractals are used to generate landscapes and mountains in films and video games."],
        },
    },
    "caos": {
        "es": {
            "que": "Un juego de azar con una regla muy simple: elige un vértice al azar y avanza hacia él una fracción del camino. Repítelo miles de veces y, en vez de una nube de puntos sin orden, sale un dibujo perfecto.",
            "descobriras": "Por qué el azar puede dibujar una figura exacta, y cómo cambia esa figura con el número de vértices, la fracción y una pequeña regla extra.",
            "mates": "Probabilidad, semejanza y homotecias, fracciones, polígonos regulares, número áureo.",
            "nivell": "Desde 2.º de ESO; la explicación, en BTL · 10 minutos",
            "reptes": [
                ("Con el triángulo y r = 0,50, pulsa «+10 000». ¿Cae algún punto dentro del gran hueco central? ¿Por qué?",
                 "No, ninguno (salvo los primeros, que no se dibujan). Un punto del triángulo va a parar a una de las tres copias a la mitad de tamaño que tocan los vértices, y el hueco central no está en ninguna de ellas."),
                ("Cambia a 4 vértices con r = 0,50. ¿Qué sale? Ahora activa «No repetir el mismo vértice».",
                 "Sin la regla, el cuadrado se llena entero, sin ningún dibujo: las cuatro copias a la mitad tapan el cuadrado justo. Con la regla, faltan algunos saltos y aparece un fractal con huecos."),
                ("Con 5 vértices, prueba r = 0,50 y después r ≈ 0,618. ¿Cuál queda más nítido?",
                 "Con 0,50 las cinco copias se solapan y sale un dibujo borroso. Con 0,618 (el número áureo menos 1) las copias se tocan sin pisarse y sale un copo de pentágonos muy nítido."),
            ],
            "vida": ["Con esta idea (aplicar al azar varias transformaciones) Michael Barnsley dibujó en 1988 un helecho muy realista con solo cuatro reglas. Es una forma de comprimir imágenes.",
                     "En estadística y en física se usan métodos parecidos, de Monte Carlo, para explorar todas las posibilidades a base de pasos aleatorios."],
        },
        "ca": {
            "que": "Un joc d'atzar amb una regla molt simple: tria un vèrtex a l'atzar i avança cap a ell una fracció del camí. Repeteix-ho milers de vegades i, en lloc d'un núvol de punts sense ordre, surt un dibuix perfecte.",
            "descobriras": "Per què l'atzar pot dibuixar una figura exacta, i com canvia aquesta figura amb el nombre de vèrtexs, la fracció i una petita regla extra.",
            "mates": "Probabilitat, semblança i homotècies, fraccions, polígons regulars, nombre auri.",
            "nivell": "Des de 2n d'ESO; l'explicació, a BTL · 10 minuts",
            "reptes": [
                ("Amb el triangle i r = 0,50, prem «+10 000». Cau cap punt dins del gran forat central? Per què?",
                 "No, cap (llevat dels primers, que no es dibuixen). Un punt del triangle va a parar a una de les tres còpies a la meitat de mida que toquen els vèrtexs, i el forat central no és a cap d'elles."),
                ("Canvia a 4 vèrtexs amb r = 0,50. Què surt? Ara activa «No repetir el mateix vèrtex».",
                 "Sense la regla, el quadrat s'omple sencer, sense cap dibuix: les quatre còpies a la meitat tapen el quadrat just. Amb la regla, falten alguns salts i apareix un fractal amb forats."),
                ("Amb 5 vèrtexs, prova r = 0,50 i després r ≈ 0,618. Quin queda més nítid?",
                 "Amb 0,50 les cinc còpies se solapen i surt un dibuix borrós. Amb 0,618 (el nombre auri menys 1) les còpies es toquen sense trepitjar-se i surt un floc de pentàgons molt nítid."),
            ],
            "vida": ["Amb aquesta idea (aplicar a l'atzar diverses transformacions) Michael Barnsley va dibuixar el 1988 una falguera molt realista amb només quatre regles. És una manera de comprimir imatges.",
                     "En estadística i en física es fan servir mètodes semblants, de Montecarlo, per explorar totes les possibilitats a base de passos aleatoris."],
        },
        "en": {
            "que": "A game of chance with a very simple rule: pick a vertex at random and move a fraction of the way towards it. Repeat it thousands of times and, instead of a messy cloud of points, a perfect picture appears.",
            "descobriras": "Why chance can draw an exact figure, and how that figure changes with the number of vertices, the fraction and one small extra rule.",
            "mates": "Probability, similarity and enlargements, fractions, regular polygons, the golden ratio.",
            "nivell": "From 2nd ESO; the explanation, in BTL · 10 minutes",
            "reptes": [
                ("With the triangle and r = 0.50, press «+10 000». Does any point land inside the big central hole? Why?",
                 "No, none (apart from the first ones, which aren't drawn). A point in the triangle always lands in one of the three half-size copies touching the vertices, and the central hole isn't in any of them."),
                ("Switch to 4 vertices with r = 0.50. What do you get? Now turn on «Never repeat the same vertex».",
                 "Without the rule the square fills up completely, with no picture: the four half-size copies cover the square exactly. With the rule some jumps are missing and a fractal with holes appears."),
                ("With 5 vertices, try r = 0.50 and then r ≈ 0.618. Which one is sharper?",
                 "With 0.50 the five copies overlap and the picture is blurry. With 0.618 (the golden ratio minus 1) the copies touch without overlapping and you get a very sharp flake of pentagons."),
            ],
            "vida": ["With this idea (applying several transformations at random) Michael Barnsley drew a very realistic fern in 1988 with just four rules. It is a way of compressing images.",
                     "Statistics and physics use similar Monte Carlo methods to explore all the possibilities through random steps."],
        },
    },
    "teselaciones": {
        "es": {
            "que": "Una baldosa que se repite para llenar el suelo sin huecos ni solapes. Deforma sus bordes y verás que, si lo que quitas de un lado lo añades al de enfrente, el mosaico sigue encajando: así dibujaba Escher sus pájaros y peces.",
            "descobriras": "Qué polígonos regulares llenan el plano, por qué, y cómo convertir un cuadrado o un hexágono en cualquier forma que encaje.",
            "mates": "Ángulos de polígonos, traslaciones y simetrías, áreas, ecuaciones con números enteros.",
            "nivell": "Desde 1.º de ESO · 15 minutos (y una sesión para dibujar)",
            "reptes": [
                ("Con el cuadrado, saca un bulto en el lado de arriba. ¿Qué pasa en el lado de abajo? ¿Cambia el área de la baldosa?",
                 "Abajo aparece un hueco con la misma forma: es lo que encaja con el bulto de la baldosa de debajo. El área no cambia, porque lo que se añade arriba se quita abajo."),
                ("¿Por qué no hay suelos de pentágonos regulares? Pista: piensa en los ángulos que se juntan en un vértice.",
                 "Alrededor de un vértice los ángulos tienen que sumar 360°. El del pentágono regular es 108° y 360/108 no es un número entero: tres dejan un hueco de 36° y cuatro se pisan. Solo funcionan el triángulo (60°), el cuadrado (90°) y el hexágono (120°)."),
                ("¿Cuántas parejas de lados se pueden deformar libremente con el cuadrado? ¿Y con el hexágono?",
                 "Con el cuadrado, 2 parejas (arriba con abajo e izquierda con derecha). Con el hexágono, 3 parejas de lados opuestos, así que hay más libertad para inventar formas."),
            ],
            "vida": ["Los suelos y las paredes de baldosas, los panales de las abejas (hexágonos) y los mosaicos de la Alhambra, que tienen muchas de las 17 maneras posibles de repetir un dibujo en el plano.",
                     "En las fábricas se buscan formas que encajen para cortar piezas de una plancha sin desperdiciar material."],
        },
        "ca": {
            "que": "Una rajola que es repeteix per omplir el terra sense forats ni solapaments. Deforma'n les vores i veuràs que, si el que treus d'un costat ho afegeixes al de davant, el mosaic continua encaixant: així dibuixava Escher els seus ocells i peixos.",
            "descobriras": "Quins polígons regulars omplen el pla, per què, i com convertir un quadrat o un hexàgon en qualsevol forma que encaixi.",
            "mates": "Angles de polígons, translacions i simetries, àrees, equacions amb nombres enters.",
            "nivell": "Des de 1r d'ESO · 15 minuts (i una sessió per dibuixar)",
            "reptes": [
                ("Amb el quadrat, treu un bony al costat de dalt. Què passa al costat de baix? Canvia l'àrea de la rajola?",
                 "A baix apareix un forat amb la mateixa forma: és el que encaixa amb el bony de la rajola de sota. L'àrea no canvia, perquè el que s'afegeix a dalt es treu a baix."),
                ("Per què no hi ha terres de pentàgons regulars? Pista: pensa en els angles que s'ajunten en un vèrtex.",
                 "Al voltant d'un vèrtex els angles han de sumar 360°. El del pentàgon regular és 108° i 360/108 no és un nombre enter: tres deixen un forat de 36° i quatre es trepitgen. Només funcionen el triangle (60°), el quadrat (90°) i l'hexàgon (120°)."),
                ("Quantes parelles de costats es poden deformar lliurement amb el quadrat? I amb l'hexàgon?",
                 "Amb el quadrat, 2 parelles (dalt amb baix i esquerra amb dreta). Amb l'hexàgon, 3 parelles de costats oposats, així que hi ha més llibertat per inventar formes."),
            ],
            "vida": ["Els terres i les parets de rajoles, les bresques de les abelles (hexàgons) i els mosaics de l'Alhambra, que tenen moltes de les 17 maneres possibles de repetir un dibuix al pla.",
                     "A les fàbriques es busquen formes que encaixin per tallar peces d'una planxa sense malbaratar material."],
        },
        "en": {
            "que": "A tile repeated to cover the floor with no gaps or overlaps. Bend its edges and you'll see that if what you take off one side you add to the opposite one, the tiling still fits: that's how Escher drew his birds and fish.",
            "descobriras": "Which regular polygons fill the plane, why, and how to turn a square or a hexagon into any shape that fits.",
            "mates": "Angles of polygons, translations and symmetries, areas, equations in whole numbers.",
            "nivell": "From 1st ESO · 15 minutes (and a lesson for drawing)",
            "reptes": [
                ("With the square, pull out a bump on the top side. What happens on the bottom side? Does the tile's area change?",
                 "A dent with the same shape appears at the bottom: it's what fits the bump of the tile below. The area doesn't change, because what is added at the top is taken away at the bottom."),
                ("Why are there no floors of regular pentagons? Hint: think about the angles that meet at a vertex.",
                 "Around a vertex the angles must add up to 360°. The regular pentagon's angle is 108° and 360/108 isn't a whole number: three leave a 36° gap and four overlap. Only the triangle (60°), the square (90°) and the hexagon (120°) work."),
                ("How many pairs of sides can you bend freely with the square? And with the hexagon?",
                 "With the square, 2 pairs (top with bottom, left with right). With the hexagon, 3 pairs of opposite sides, so there is more freedom to invent shapes."),
            ],
            "vida": ["Tiled floors and walls, honeycombs (hexagons) and the mosaics of the Alhambra, which use many of the 17 possible ways of repeating a pattern in the plane.",
                     "Factories look for shapes that fit together so they can cut parts from a sheet without wasting material."],
        },
    },
    "vida": {
        "es": {
            "que": "Una cuadrícula de células que viven o mueren según cuántas vecinas tienen. Con dos reglas muy simples salen figuras que se quedan quietas, que laten, que viajan y hasta que fabrican otras.",
            "descobriras": "Cómo de unas reglas locales y sencillas sale un comportamiento complicado que nadie programó.",
            "mates": "Reglas y algoritmos, patrones y periodos, contar vecinos, simetría, modelos.",
            "nivell": "Desde 1.º de ESO · 15 minutos",
            "reptes": [
                ("Elige el «Planeador» y pulsa «Un paso» varias veces. ¿Cada cuántas generaciones vuelve a tener la misma forma? ¿Cuánto se ha movido?",
                 "Cada 4 generaciones recupera la forma, desplazada una casilla en diagonal. Va a un cuarto de la velocidad máxima posible, que es una casilla por generación."),
                ("Elige el «Púlsar» y juega. ¿Cada cuántas generaciones se repite?",
                 "Cada 3 generaciones: es un oscilador de periodo 3. Fíjate en que conserva las simetrías de un cuadrado en todas sus fases."),
                ("Vacía la cuadrícula y dibuja un cuadrado de 2×2. ¿Qué le pasa? ¿Y a una fila de 3 células?",
                 "El cuadrado se queda quieto para siempre: cada célula tiene 3 vecinas (sobrevive) y ninguna casilla de fuera tiene 3 (no nace nada). La fila de 3 gira: vertical, horizontal, vertical… un oscilador de periodo 2."),
            ],
            "vida": ["Los autómatas celulares se usan para simular incendios forestales, el tráfico, el crecimiento de cristales y la propagación de epidemias.",
                     "Las manchas de algunas conchas de caracoles marinos siguen reglas de autómata celular, y la idea inspiró los primeros trabajos sobre vida artificial."],
        },
        "ca": {
            "que": "Una quadrícula de cèl·lules que viuen o moren segons quantes veïnes tenen. Amb dues regles molt simples surten figures que es queden quietes, que bateguen, que viatgen i fins i tot que en fabriquen d'altres.",
            "descobriras": "Com d'unes regles locals i senzilles surt un comportament complicat que ningú no ha programat.",
            "mates": "Regles i algorismes, patrons i períodes, comptar veïns, simetria, models.",
            "nivell": "Des de 1r d'ESO · 15 minuts",
            "reptes": [
                ("Tria el «Planador» i prem «Un pas» diverses vegades. Cada quantes generacions torna a tenir la mateixa forma? Quant s'ha mogut?",
                 "Cada 4 generacions recupera la forma, desplaçada una casella en diagonal. Va a un quart de la velocitat màxima possible, que és una casella per generació."),
                ("Tria el «Púlsar» i juga. Cada quantes generacions es repeteix?",
                 "Cada 3 generacions: és un oscil·lador de període 3. Fixa't que conserva les simetries d'un quadrat en totes les fases."),
                ("Buida la quadrícula i dibuixa un quadrat de 2×2. Què li passa? I a una fila de 3 cèl·lules?",
                 "El quadrat es queda quiet per sempre: cada cèl·lula té 3 veïnes (sobreviu) i cap casella de fora no en té 3 (no neix res). La fila de 3 gira: vertical, horitzontal, vertical… un oscil·lador de període 2."),
            ],
            "vida": ["Els autòmats cel·lulars es fan servir per simular incendis forestals, el trànsit, el creixement de cristalls i la propagació d'epidèmies.",
                     "Les taques d'algunes closques de cargols marins segueixen regles d'autòmat cel·lular, i la idea va inspirar els primers treballs sobre vida artificial."],
        },
        "en": {
            "que": "A grid of cells that live or die depending on how many neighbours they have. Two very simple rules give patterns that stay still, pulse, travel and even build other patterns.",
            "descobriras": "How simple, local rules produce complicated behaviour that nobody programmed.",
            "mates": "Rules and algorithms, patterns and periods, counting neighbours, symmetry, models.",
            "nivell": "From 1st ESO · 15 minutes",
            "reptes": [
                ("Choose the «Glider» and press «One step» several times. Every how many generations does it get its shape back? How far has it moved?",
                 "Every 4 generations it gets its shape back, moved one square diagonally. It travels at a quarter of the top possible speed, which is one square per generation."),
                ("Choose the «Pulsar» and play. Every how many generations does it repeat?",
                 "Every 3 generations: it's an oscillator of period 3. Notice that it keeps the symmetries of a square in every phase."),
                ("Clear the grid and draw a 2×2 square. What happens to it? And to a row of 3 cells?",
                 "The square stays still for ever: each cell has 3 neighbours (it survives) and no square outside has 3 (nothing is born). The row of 3 turns: vertical, horizontal, vertical… an oscillator of period 2."),
            ],
            "vida": ["Cellular automata are used to simulate forest fires, traffic, crystal growth and the spread of epidemics.",
                     "The patterns on some sea-snail shells follow cellular-automaton rules, and the idea inspired the first work on artificial life."],
        },
    },
    "problema-sofa": {
        "es": {
            "que": "¿Cuál es el sofá más grande que se puede llevar por un pasillo con una esquina en ángulo recto, sin levantarlo? Una pregunta que entiende cualquiera y que tardó casi 60 años en tener respuesta.",
            "descobriras": "Cómo pasan los distintos sofás por la esquina, por qué el mejor tiene un hueco y cómo se calcula su tamaño óptimo.",
            "mates": "Áreas de figuras compuestas, giros, optimización con derivadas.",
            "nivell": "Desde 2.º de ESO; la optimización, en 2.º de BTL · 15 minutos",
            "reptes": [
                ("Elige el semicírculo de radio 1. ¿Qué área tiene? ¿Cómo consigue doblar la esquina?",
                 "Su área es π/2 ≈ 1,571, más que el cuadrado de lado 1. Llega a la esquina, gira 90° con el centro del diámetro clavado en la esquina de dentro y sigue por el otro pasillo."),
                ("El sofá de Hammersley son dos cuartos de círculo de radio 1 separados por un rectángulo de 4/π × 1, al que se le quita un semicírculo de radio 2/π. Calcula su área.",
                 "Dos cuartos de círculo: π/2. Rectángulo: 4/π. Semicírculo quitado: (π/2)·(2/π)² = 2/π. Total: π/2 + 4/π − 2/π = π/2 + 2/π ≈ 2,2074."),
                ("Mira el sofá de Hammersley mientras gira. ¿Para qué sirve el hueco?",
                 "Mientras el sofá gira, la esquina de dentro del pasillo pasa justo por el hueco. Sin él, el rectángulo central chocaría con la esquina."),
            ],
            "vida": ["Cualquiera que haya hecho una mudanza lo conoce: es la escena de «¡Pivota!» de la serie Friends. Los ingenieros resuelven problemas parecidos para mover piezas grandes por fábricas, barcos y edificios.",
                     "Los robots y los coches autónomos tienen que planear movimientos así: llevar una forma rígida por un espacio estrecho sin chocar."],
        },
        "ca": {
            "que": "Quin és el sofà més gran que es pot portar per un passadís amb una cantonada en angle recte, sense aixecar-lo? Una pregunta que entén tothom i que va trigar gairebé 60 anys a tenir resposta.",
            "descobriras": "Com passen els diferents sofàs per la cantonada, per què el millor té un forat i com se'n calcula la mida òptima.",
            "mates": "Àrees de figures compostes, girs, optimització amb derivades.",
            "nivell": "Des de 2n d'ESO; l'optimització, a 2n de BTL · 15 minuts",
            "reptes": [
                ("Tria el semicercle de radi 1. Quina àrea té? Com aconsegueix girar la cantonada?",
                 "La seva àrea és π/2 ≈ 1,571, més que el quadrat de costat 1. Arriba a la cantonada, gira 90° amb el centre del diàmetre clavat a la cantonada de dins i continua per l'altre passadís."),
                ("El sofà de Hammersley són dos quarts de cercle de radi 1 separats per un rectangle de 4/π × 1, al qual es treu un semicercle de radi 2/π. Calcula'n l'àrea.",
                 "Dos quarts de cercle: π/2. Rectangle: 4/π. Semicercle tret: (π/2)·(2/π)² = 2/π. Total: π/2 + 4/π − 2/π = π/2 + 2/π ≈ 2,2074."),
                ("Mira el sofà de Hammersley mentre gira. Per a què serveix el forat?",
                 "Mentre el sofà gira, la cantonada de dins del passadís passa just pel forat. Sense ell, el rectangle central xocaria amb la cantonada."),
            ],
            "vida": ["Qualsevol que hagi fet una mudança ho coneix: és l'escena de «Pivota!» de la sèrie Friends. Els enginyers resolen problemes semblants per moure peces grans per fàbriques, vaixells i edificis.",
                     "Els robots i els cotxes autònoms han de planificar moviments així: portar una forma rígida per un espai estret sense xocar."],
        },
        "en": {
            "que": "What is the largest sofa you can carry round a right-angled corner in a corridor without lifting it? A question anyone can understand that took almost 60 years to answer.",
            "descobriras": "How different sofas get round the corner, why the best one has a hole and how to work out its best size.",
            "mates": "Areas of composite shapes, rotations, optimisation with derivatives.",
            "nivell": "From 2nd ESO; the optimisation, in 2nd BTL · 15 minutes",
            "reptes": [
                ("Choose the semicircle of radius 1. What is its area? How does it get round the corner?",
                 "Its area is π/2 ≈ 1.571, more than the square of side 1. It reaches the corner, turns 90° with the centre of its diameter pinned to the inner corner and carries on along the other corridor."),
                ("Hammersley's sofa is two quarter circles of radius 1 separated by a 4/π × 1 rectangle, with a semicircle of radius 2/π removed. Work out its area.",
                 "Two quarter circles: π/2. Rectangle: 4/π. Semicircle removed: (π/2)·(2/π)² = 2/π. Total: π/2 + 4/π − 2/π = π/2 + 2/π ≈ 2.2074."),
                ("Watch Hammersley's sofa as it turns. What is the hole for?",
                 "As the sofa turns, the inner corner of the corridor passes right through the hole. Without it, the central rectangle would hit the corner."),
            ],
            "vida": ["Anyone who has moved house knows it: it's the «Pivot!» scene from the series Friends. Engineers solve similar problems to move large parts through factories, ships and buildings.",
                     "Robots and self-driving cars have to plan movements like this: getting a rigid shape through a narrow space without hitting anything."],
        },
    },
}

FONS = {
    "secciones-conicas": {
        "es": r"""
      <h3>Qué decide la curva</h3>
      <p>Llama \(\alpha\) al ángulo entre el eje del cono y la generatriz, y \(\beta\) al ángulo entre el eje y el plano de corte. La excentricidad del corte es \[e = \frac{\cos\beta}{\cos\alpha}.\] Si el plano es perpendicular al eje (\(\beta = 90^\circ\)), \(e = 0\): circunferencia. Si \(\beta > \alpha\), \(0 < e < 1\): elipse. Si \(\beta = \alpha\) (plano paralelo a la generatriz), \(e = 1\): parábola. Si \(\beta < \alpha\), \(e > 1\): hipérbola, y el plano corta las dos hojas.</p>
      <h3>La demostración de Dandelin</h3>
      <p>Mete en el cono una esfera que toque al cono a lo largo de una circunferencia \(C_1\) y al plano en un punto \(F_1\), y otra al otro lado del plano, que toque al cono en \(C_2\) y al plano en \(F_2\). Sea \(P\) un punto del corte. Dos tangentes trazadas a una esfera desde un mismo punto miden lo mismo; por eso \(PF_1 = PA\), donde \(A\) es el punto de \(C_1\) en la generatriz que pasa por \(P\), y \(PF_2 = PB\), con \(B\) en \(C_2\). Entonces \[PF_1 + PF_2 = PA + PB = AB,\] y \(AB\) es la distancia entre las dos circunferencias medida sobre una generatriz: la misma para todos los puntos. Es la definición de elipse con focos \(F_1\) y \(F_2\). Para la hipérbola, las dos esferas quedan en hojas distintas y lo que se conserva es la diferencia \(|PF_1 - PF_2|\).</p>
      <h3>La recta directriz</h3>
      <p>El plano de la circunferencia \(C_1\) corta al plano del corte en una recta \(d\), la directriz. Comparando \(PA\) con la distancia de \(P\) a \(d\) se obtiene \(PF_1 = e \cdot \operatorname{dist}(P, d)\), con la misma \(e\) de antes. Así, las cuatro cónicas son el lugar de los puntos cuya distancia a un foco es \(e\) veces su distancia a una recta.</p>
      <h3>Las ecuaciones</h3>
      <p>Centrando cada curva en el origen: circunferencia \(x^2 + y^2 = r^2\); elipse \(\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1\) con focos en \((\pm c, 0)\), \(c^2 = a^2 - b^2\), \(e = c/a\); hipérbola \(\dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1\) con \(c^2 = a^2 + b^2\); parábola \(y^2 = 4px\) con foco en \((p, 0)\). Todas son casos de \(Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0\), y el signo de \(B^2 - 4AC\) (negativo, cero o positivo) dice si es elipse, parábola o hipérbola.</p>
""",
        "ca": r"""
      <h3>Què decideix la corba</h3>
      <p>Anomena \(\alpha\) l'angle entre l'eix del con i la generatriu, i \(\beta\) l'angle entre l'eix i el pla de tall. L'excentricitat del tall és \[e = \frac{\cos\beta}{\cos\alpha}.\] Si el pla és perpendicular a l'eix (\(\beta = 90^\circ\)), \(e = 0\): circumferència. Si \(\beta > \alpha\), \(0 < e < 1\): el·lipse. Si \(\beta = \alpha\) (pla paral·lel a la generatriu), \(e = 1\): paràbola. Si \(\beta < \alpha\), \(e > 1\): hipèrbola, i el pla talla els dos fulls.</p>
      <h3>La demostració de Dandelin</h3>
      <p>Posa dins del con una esfera que toqui el con al llarg d'una circumferència \(C_1\) i el pla en un punt \(F_1\), i una altra a l'altre costat del pla, que toqui el con a \(C_2\) i el pla a \(F_2\). Sigui \(P\) un punt del tall. Dues tangents traçades a una esfera des d'un mateix punt mesuren el mateix; per això \(PF_1 = PA\), on \(A\) és el punt de \(C_1\) a la generatriu que passa per \(P\), i \(PF_2 = PB\), amb \(B\) a \(C_2\). Aleshores \[PF_1 + PF_2 = PA + PB = AB,\] i \(AB\) és la distància entre les dues circumferències mesurada sobre una generatriu: la mateixa per a tots els punts. És la definició d'el·lipse amb focus \(F_1\) i \(F_2\). Per a la hipèrbola, les dues esferes queden en fulls diferents i el que es conserva és la diferència \(|PF_1 - PF_2|\).</p>
      <h3>La recta directriu</h3>
      <p>El pla de la circumferència \(C_1\) talla el pla del tall en una recta \(d\), la directriu. Comparant \(PA\) amb la distància de \(P\) a \(d\) s'obté \(PF_1 = e \cdot \operatorname{dist}(P, d)\), amb la mateixa \(e\) d'abans. Així, les quatre còniques són el lloc dels punts la distància dels quals a un focus és \(e\) vegades la seva distància a una recta.</p>
      <h3>Les equacions</h3>
      <p>Centrant cada corba a l'origen: circumferència \(x^2 + y^2 = r^2\); el·lipse \(\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1\) amb focus a \((\pm c, 0)\), \(c^2 = a^2 - b^2\), \(e = c/a\); hipèrbola \(\dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1\) amb \(c^2 = a^2 + b^2\); paràbola \(y^2 = 4px\) amb focus a \((p, 0)\). Totes són casos de \(Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0\), i el signe de \(B^2 - 4AC\) (negatiu, zero o positiu) diu si és el·lipse, paràbola o hipèrbola.</p>
""",
        "en": r"""
      <h3>What decides the curve</h3>
      <p>Call \(\alpha\) the angle between the cone's axis and its slant line, and \(\beta\) the angle between the axis and the cutting plane. The eccentricity of the cut is \[e = \frac{\cos\beta}{\cos\alpha}.\] If the plane is perpendicular to the axis (\(\beta = 90^\circ\)), \(e = 0\): circle. If \(\beta > \alpha\), \(0 < e < 1\): ellipse. If \(\beta = \alpha\) (plane parallel to the slant line), \(e = 1\): parabola. If \(\beta < \alpha\), \(e > 1\): hyperbola, and the plane cuts both nappes.</p>
      <h3>Dandelin's proof</h3>
      <p>Put a sphere inside the cone touching the cone along a circle \(C_1\) and the plane at a point \(F_1\), and another on the other side of the plane, touching the cone along \(C_2\) and the plane at \(F_2\). Let \(P\) be a point on the cut. Two tangents drawn to a sphere from the same point have the same length; so \(PF_1 = PA\), where \(A\) is the point of \(C_1\) on the slant line through \(P\), and \(PF_2 = PB\), with \(B\) on \(C_2\). Then \[PF_1 + PF_2 = PA + PB = AB,\] and \(AB\) is the distance between the two circles measured along a slant line: the same for every point. That is the definition of an ellipse with foci \(F_1\) and \(F_2\). For the hyperbola the two spheres sit in different nappes and what is preserved is the difference \(|PF_1 - PF_2|\).</p>
      <h3>The directrix</h3>
      <p>The plane of the circle \(C_1\) meets the cutting plane in a line \(d\), the directrix. Comparing \(PA\) with the distance from \(P\) to \(d\) gives \(PF_1 = e \cdot \operatorname{dist}(P, d)\), with the same \(e\) as before. So all four conics are the locus of points whose distance to a focus is \(e\) times their distance to a line.</p>
      <h3>The equations</h3>
      <p>With each curve centred at the origin: circle \(x^2 + y^2 = r^2\); ellipse \(\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1\) with foci at \((\pm c, 0)\), \(c^2 = a^2 - b^2\), \(e = c/a\); hyperbola \(\dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1\) with \(c^2 = a^2 + b^2\); parabola \(y^2 = 4px\) with focus at \((p, 0)\). They are all cases of \(Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0\), and the sign of \(B^2 - 4AC\) (negative, zero or positive) tells you whether it is an ellipse, a parabola or a hyperbola.</p>
""",
    },
    "mobius": {
        "es": r"""
      <h3>Una fórmula para la banda</h3>
      <p>Toma una circunferencia de radio \(R\) y, en cada punto, un segmento de longitud \(2w\) que gira a la mitad de velocidad que el punto: \[\big((R + v\cos\tfrac{u}{2})\cos u,\ (R + v\cos\tfrac{u}{2})\sin u,\ v\sin\tfrac{u}{2}\big),\quad 0 \le u < 2\pi,\ -w \le v \le w.\] Al dar la vuelta entera (\(u\) de 0 a \(2\pi\)) el segmento ha girado solo \(\pi\): el punto \(v\) vuelve como \(-v\). Con \(\tfrac{k u}{2}\) en lugar de \(\tfrac{u}{2}\) sale la banda de \(k\) medias vueltas.</p>
      <h3>Una cara: orientabilidad</h3>
      <p>Una superficie es orientable si se puede elegir en cada punto un vector perpendicular («hacia fuera») que cambie de forma continua. En la banda de Möbius, si llevas ese vector a lo largo del centro, vuelves con el vector al revés. Por eso no hay «dentro» ni «fuera»: es la superficie no orientable más sencilla. Con \(k\) medias vueltas, la banda es orientable si y solo si \(k\) es par.</p>
      <h3>Un borde</h3>
      <p>El borde es el conjunto de puntos con \(v = \pm w\). Como \(v\) vuelve cambiado de signo, al recorrer el borde \(v = w\) se llega al borde \(v = -w\) y luego se vuelve: es una sola curva cerrada, el doble de larga que el centro. Con \(k\) par hay dos bordes.</p>
      <h3>Qué sale al cortar</h3>
      <p>Cortar por el centro deja el borde nuevo como única frontera de lo que queda. Si \(k\) es impar, sale una sola banda con \(2k + 2\) medias vueltas (para \(k = 1\), 4 medias vueltas; para \(k = 3\), 8, y además anudada en forma de trébol). Si \(k\) es par, salen dos bandas de \(k\) medias vueltas, enlazadas \(k/2\) veces. Cortar a un tercio con \(k = 1\) separa una franja central, que es otra vez una banda de Möbius, de una banda doble de 4 medias vueltas que la rodea.</p>
      <h3>Contar no lo es todo</h3>
      <p>La característica de Euler \(\chi = V - A + C\) de la banda es 0, igual que la de un cilindro. Lo que las distingue no es \(\chi\), sino la orientabilidad y el número de bordes: son las dos cosas que prueba la aplicación.</p>
""",
        "ca": r"""
      <h3>Una fórmula per a la banda</h3>
      <p>Pren una circumferència de radi \(R\) i, a cada punt, un segment de longitud \(2w\) que gira a la meitat de velocitat que el punt: \[\big((R + v\cos\tfrac{u}{2})\cos u,\ (R + v\cos\tfrac{u}{2})\sin u,\ v\sin\tfrac{u}{2}\big),\quad 0 \le u < 2\pi,\ -w \le v \le w.\] En fer la volta sencera (\(u\) de 0 a \(2\pi\)) el segment només ha girat \(\pi\): el punt \(v\) torna com a \(-v\). Amb \(\tfrac{k u}{2}\) en lloc de \(\tfrac{u}{2}\) surt la banda de \(k\) mitges voltes.</p>
      <h3>Una cara: orientabilitat</h3>
      <p>Una superfície és orientable si es pot triar a cada punt un vector perpendicular («cap enfora») que canviï de manera contínua. A la banda de Möbius, si portes aquest vector al llarg del centre, tornes amb el vector al revés. Per això no hi ha «dins» ni «fora»: és la superfície no orientable més senzilla. Amb \(k\) mitges voltes, la banda és orientable si i només si \(k\) és parell.</p>
      <h3>Una vora</h3>
      <p>La vora és el conjunt de punts amb \(v = \pm w\). Com que \(v\) torna canviat de signe, en recórrer la vora \(v = w\) s'arriba a la vora \(v = -w\) i després es torna: és una sola corba tancada, el doble de llarga que el centre. Amb \(k\) parell hi ha dues vores.</p>
      <h3>Què surt en tallar</h3>
      <p>Tallar pel centre deixa la vora nova com a única frontera del que queda. Si \(k\) és senar, surt una sola banda amb \(2k + 2\) mitges voltes (per a \(k = 1\), 4 mitges voltes; per a \(k = 3\), 8, i a més nuada en forma de trèvol). Si \(k\) és parell, surten dues bandes de \(k\) mitges voltes, enllaçades \(k/2\) vegades. Tallar a un terç amb \(k = 1\) separa una franja central, que torna a ser una banda de Möbius, d'una banda doble de 4 mitges voltes que l'envolta.</p>
      <h3>Comptar no ho és tot</h3>
      <p>La característica d'Euler \(\chi = V - A + C\) de la banda és 0, igual que la d'un cilindre. El que les distingeix no és \(\chi\), sinó l'orientabilitat i el nombre de vores: són les dues coses que prova l'aplicació.</p>
""",
        "en": r"""
      <h3>A formula for the strip</h3>
      <p>Take a circle of radius \(R\) and, at each point, a segment of length \(2w\) that turns at half the speed of the point: \[\big((R + v\cos\tfrac{u}{2})\cos u,\ (R + v\cos\tfrac{u}{2})\sin u,\ v\sin\tfrac{u}{2}\big),\quad 0 \le u < 2\pi,\ -w \le v \le w.\] After a full turn (\(u\) from 0 to \(2\pi\)) the segment has only turned through \(\pi\): the point \(v\) comes back as \(-v\). With \(\tfrac{k u}{2}\) instead of \(\tfrac{u}{2}\) you get the strip with \(k\) half twists.</p>
      <h3>One side: orientability</h3>
      <p>A surface is orientable if you can choose at every point a perpendicular vector («outwards») that changes continuously. On the Möbius strip, if you carry that vector along the centre line you come back with it pointing the other way. That is why there is no «inside» or «outside»: it is the simplest non-orientable surface. With \(k\) half twists, the strip is orientable if and only if \(k\) is even.</p>
      <h3>One edge</h3>
      <p>The edge is the set of points with \(v = \pm w\). Since \(v\) comes back with its sign changed, following the edge \(v = w\) takes you to the edge \(v = -w\) and then back: it is a single closed curve, twice as long as the centre line. With \(k\) even there are two edges.</p>
      <h3>What cutting gives</h3>
      <p>Cutting along the centre leaves the new edge as the only boundary of what remains. If \(k\) is odd you get a single strip with \(2k + 2\) half twists (for \(k = 1\), 4 half twists; for \(k = 3\), 8, and tied in a trefoil knot as well). If \(k\) is even you get two strips with \(k\) half twists, linked \(k/2\) times. Cutting at one third with \(k = 1\) separates a central band, which is again a Möbius strip, from a doubled strip with 4 half twists that wraps round it.</p>
      <h3>Counting isn't everything</h3>
      <p>The Euler characteristic \(\chi = V - E + F\) of the strip is 0, the same as for a cylinder. What tells them apart is not \(\chi\) but orientability and the number of edges: the two things the app tests.</p>
""",
    },
    "fractales": {
        "es": r"""
      <h3>Perímetro infinito, área finita</h3>
      <p>Empieza con un triángulo equilátero de lado 1 y área \(A_0 = \tfrac{\sqrt3}{4}\). En el paso \(n\) hay \(3\cdot4^n\) lados de longitud \(3^{-n}\), así que el perímetro es \(P_n = 3\left(\tfrac43\right)^n \to \infty\). En el paso \(n\) se añaden \(3\cdot4^{n-1}\) triangulitos, cada uno con área \(A_0/9^n\): \[A = A_0\left(1 + \sum_{n\ge1}\frac{3\cdot4^{n-1}}{9^n}\right) = A_0\left(1 + \frac13\sum_{k\ge0}\left(\frac49\right)^k\right) = A_0\left(1 + \frac13\cdot\frac95\right) = \frac85 A_0.\]</p>
      <h3>Área cero</h3>
      <p>En el triángulo de Sierpinski cada paso conserva tres cuartos del área: \(A_n = \left(\tfrac34\right)^n A_0 \to 0\). Lo que queda tiene área cero pero no es una curva: tiene infinitos puntos en todas partes del triángulo.</p>
      <h3>Dimensión de semejanza</h3>
      <p>Si una figura está formada por \(N\) copias de sí misma reducidas a escala \(r\), su dimensión es el número \(D\) que cumple \(N\,r^D = 1\): \[D = \frac{\log N}{\log(1/r)}.\] Un segmento (2 copias a escala 1/2) da \(D = 1\); un cuadrado (4 copias a 1/2), \(D = 2\); un cubo (8 copias), \(D = 3\). El borde del copo de Koch (4 copias a 1/3) da \(\log4/\log3 \approx 1{,}262\), y el triángulo de Sierpinski (3 copias a 1/2), \(\log3/\log2 \approx 1{,}585\).</p>
      <h3>El conjunto de Mandelbrot</h3>
      <p>Para cada número complejo \(c\) se calcula \(z_0 = 0\), \(z_{n+1} = z_n^2 + c\). El conjunto \(M\) está formado por los \(c\) para los que la sucesión queda acotada. Basta con mirar si alguna vez \(|z_n| > 2\): si \(|z| > 2\) y \(|z| \ge |c|\), entonces \[|z^2 + c| \ge |z|^2 - |c| \ge |z|\,(|z| - 1) > |z|,\] y a partir de ahí crece sin parar. Por eso los colores cuentan cuántos pasos hacen falta para pasar de 2. El cuerpo principal es la cardioide de los \(c\) con un punto fijo atractivo, \(c = \tfrac{e^{it}}{2} - \tfrac{e^{2it}}{4}\), y el círculo de la izquierda, \(|c + 1| < \tfrac14\), son los \(c\) con un ciclo de periodo 2, como \(c = -1\).</p>
""",
        "ca": r"""
      <h3>Perímetre infinit, àrea finita</h3>
      <p>Comença amb un triangle equilàter de costat 1 i àrea \(A_0 = \tfrac{\sqrt3}{4}\). Al pas \(n\) hi ha \(3\cdot4^n\) costats de longitud \(3^{-n}\), així que el perímetre és \(P_n = 3\left(\tfrac43\right)^n \to \infty\). Al pas \(n\) s'afegeixen \(3\cdot4^{n-1}\) triangles petits, cadascun amb àrea \(A_0/9^n\): \[A = A_0\left(1 + \sum_{n\ge1}\frac{3\cdot4^{n-1}}{9^n}\right) = A_0\left(1 + \frac13\sum_{k\ge0}\left(\frac49\right)^k\right) = A_0\left(1 + \frac13\cdot\frac95\right) = \frac85 A_0.\]</p>
      <h3>Àrea zero</h3>
      <p>Al triangle de Sierpinski cada pas conserva tres quarts de l'àrea: \(A_n = \left(\tfrac34\right)^n A_0 \to 0\). El que queda té àrea zero però no és una corba: té infinits punts a totes les parts del triangle.</p>
      <h3>Dimensió de semblança</h3>
      <p>Si una figura està formada per \(N\) còpies d'ella mateixa reduïdes a escala \(r\), la seva dimensió és el nombre \(D\) que compleix \(N\,r^D = 1\): \[D = \frac{\log N}{\log(1/r)}.\] Un segment (2 còpies a escala 1/2) dona \(D = 1\); un quadrat (4 còpies a 1/2), \(D = 2\); un cub (8 còpies), \(D = 3\). La vora del floc de Koch (4 còpies a 1/3) dona \(\log4/\log3 \approx 1{,}262\), i el triangle de Sierpinski (3 còpies a 1/2), \(\log3/\log2 \approx 1{,}585\).</p>
      <h3>El conjunt de Mandelbrot</h3>
      <p>Per a cada nombre complex \(c\) es calcula \(z_0 = 0\), \(z_{n+1} = z_n^2 + c\). El conjunt \(M\) està format pels \(c\) per als quals la successió queda fitada. N'hi ha prou de mirar si alguna vegada \(|z_n| > 2\): si \(|z| > 2\) i \(|z| \ge |c|\), aleshores \[|z^2 + c| \ge |z|^2 - |c| \ge |z|\,(|z| - 1) > |z|,\] i a partir d'aquí creix sense parar. Per això els colors compten quants passos calen per passar de 2. El cos principal és la cardioide dels \(c\) amb un punt fix atractiu, \(c = \tfrac{e^{it}}{2} - \tfrac{e^{2it}}{4}\), i el cercle de l'esquerra, \(|c + 1| < \tfrac14\), són els \(c\) amb un cicle de període 2, com \(c = -1\).</p>
""",
        "en": r"""
      <h3>Infinite perimeter, finite area</h3>
      <p>Start with an equilateral triangle of side 1 and area \(A_0 = \tfrac{\sqrt3}{4}\). At step \(n\) there are \(3\cdot4^n\) sides of length \(3^{-n}\), so the perimeter is \(P_n = 3\left(\tfrac43\right)^n \to \infty\). At step \(n\) you add \(3\cdot4^{n-1}\) small triangles, each of area \(A_0/9^n\): \[A = A_0\left(1 + \sum_{n\ge1}\frac{3\cdot4^{n-1}}{9^n}\right) = A_0\left(1 + \frac13\sum_{k\ge0}\left(\frac49\right)^k\right) = A_0\left(1 + \frac13\cdot\frac95\right) = \frac85 A_0.\]</p>
      <h3>Zero area</h3>
      <p>In the Sierpinski triangle each step keeps three quarters of the area: \(A_n = \left(\tfrac34\right)^n A_0 \to 0\). What is left has zero area but is not a curve: it has infinitely many points in every part of the triangle.</p>
      <h3>Similarity dimension</h3>
      <p>If a figure is made of \(N\) copies of itself scaled down by \(r\), its dimension is the number \(D\) with \(N\,r^D = 1\): \[D = \frac{\log N}{\log(1/r)}.\] A segment (2 copies at scale 1/2) gives \(D = 1\); a square (4 copies at 1/2), \(D = 2\); a cube (8 copies), \(D = 3\). The edge of the Koch snowflake (4 copies at 1/3) gives \(\log4/\log3 \approx 1.262\), and the Sierpinski triangle (3 copies at 1/2), \(\log3/\log2 \approx 1.585\).</p>
      <h3>The Mandelbrot set</h3>
      <p>For each complex number \(c\) compute \(z_0 = 0\), \(z_{n+1} = z_n^2 + c\). The set \(M\) is made of the \(c\) for which the sequence stays bounded. It is enough to check whether \(|z_n| > 2\) at some point: if \(|z| > 2\) and \(|z| \ge |c|\), then \[|z^2 + c| \ge |z|^2 - |c| \ge |z|\,(|z| - 1) > |z|,\] and from then on it keeps growing. That is why the colours count how many steps it takes to pass 2. The main body is the cardioid of the \(c\) with an attracting fixed point, \(c = \tfrac{e^{it}}{2} - \tfrac{e^{2it}}{4}\), and the disc on the left, \(|c + 1| < \tfrac14\), is the \(c\) with a cycle of period 2, such as \(c = -1\).</p>
""",
    },
    "caos": {
        "es": r"""
      <h3>Cada salto es una homotecia</h3>
      <p>Avanzar una fracción \(r\) hacia el vértice \(V_i\) es aplicar \[f_i(P) = V_i + (1 - r)(P - V_i),\] una homotecia de centro \(V_i\) y razón \(s = 1 - r\). Con \(r = \tfrac12\), cada \(f_i\) reduce el triángulo a la mitad y lo pega en una esquina. El triángulo de Sierpinski \(S\) es exactamente la figura que cumple \[S = f_1(S) \cup f_2(S) \cup f_3(S).\]</p>
      <h3>Por qué el azar acierta</h3>
      <p>Las \(f_i\) acercan los puntos: \(|f_i(P) - f_i(Q)| = s\,|P - Q|\). Por el teorema del punto fijo de Banach (versión de Hutchinson, 1981), hay una única figura compacta \(S\) que cumple la ecuación de arriba, y cualquier punto se le acerca: después de \(n\) saltos, la distancia a \(S\) es como mucho \(s^n\) veces la inicial. Con \(s = \tfrac12\), tras 20 saltos el error es menor que una millonésima. Por eso no se dibujan los primeros puntos y da igual dónde empieces. Y como los vértices se eligen al azar, el punto acaba pasando cerca de todas las partes de \(S\).</p>
      <h3>La fracción justa</h3>
      <p>Para un polígono regular de \(n\) lados, las \(n\) copias se tocan sin solaparse cuando la razón vale \[s = \frac{1}{2\left(1 + \sum_{k=1}^{\lfloor n/4\rfloor} \cos\frac{2\pi k}{n}\right)}.\] Para \(n = 3\) y \(n = 4\) da \(s = \tfrac12\) (\(r = 0{,}5\)); para \(n = 5\), \(s = \tfrac{1}{1 + \varphi} \approx 0{,}382\), es decir \(r = \tfrac{1}{\varphi} \approx 0{,}618\); para \(n = 6\), \(s = \tfrac13\) y \(r = \tfrac23\).</p>
      <h3>El cuadrado se llena</h3>
      <p>Con el cuadrado y \(r = \tfrac12\), las cuatro mitades cubren el cuadrado justo, así que la figura que cumple la ecuación es el cuadrado entero. La regla de no repetir vértice cambia el juego: ya no se aplican todas las composiciones \(f_i \circ f_j\), sino solo las que tienen \(i \ne j\), y faltan trozos del cuadrado.</p>
      <h3>Dimensión</h3>
      <p>Si las \(n\) copias no se solapan, la dimensión es \(D = \dfrac{\log n}{\log(1/s)}\): \(\log 3/\log 2 \approx 1{,}585\) para el triángulo, \(\log 5/\log(1+\varphi) \approx 1{,}672\) para el pentágono y \(\log 6/\log 3 \approx 1{,}631\) para el hexágono.</p>
""",
        "ca": r"""
      <h3>Cada salt és una homotècia</h3>
      <p>Avançar una fracció \(r\) cap al vèrtex \(V_i\) és aplicar \[f_i(P) = V_i + (1 - r)(P - V_i),\] una homotècia de centre \(V_i\) i raó \(s = 1 - r\). Amb \(r = \tfrac12\), cada \(f_i\) redueix el triangle a la meitat i l'enganxa en una cantonada. El triangle de Sierpinski \(S\) és exactament la figura que compleix \[S = f_1(S) \cup f_2(S) \cup f_3(S).\]</p>
      <h3>Per què l'atzar l'encerta</h3>
      <p>Les \(f_i\) apropen els punts: \(|f_i(P) - f_i(Q)| = s\,|P - Q|\). Pel teorema del punt fix de Banach (versió de Hutchinson, 1981), hi ha una única figura compacta \(S\) que compleix l'equació de dalt, i qualsevol punt s'hi acosta: després de \(n\) salts, la distància a \(S\) és com a molt \(s^n\) vegades la inicial. Amb \(s = \tfrac12\), després de 20 salts l'error és menor que una milionèsima. Per això no es dibuixen els primers punts i és igual on comencis. I com que els vèrtexs es trien a l'atzar, el punt acaba passant a prop de totes les parts de \(S\).</p>
      <h3>La fracció justa</h3>
      <p>Per a un polígon regular de \(n\) costats, les \(n\) còpies es toquen sense solapar-se quan la raó val \[s = \frac{1}{2\left(1 + \sum_{k=1}^{\lfloor n/4\rfloor} \cos\frac{2\pi k}{n}\right)}.\] Per a \(n = 3\) i \(n = 4\) dona \(s = \tfrac12\) (\(r = 0{,}5\)); per a \(n = 5\), \(s = \tfrac{1}{1 + \varphi} \approx 0{,}382\), és a dir \(r = \tfrac{1}{\varphi} \approx 0{,}618\); per a \(n = 6\), \(s = \tfrac13\) i \(r = \tfrac23\).</p>
      <h3>El quadrat s'omple</h3>
      <p>Amb el quadrat i \(r = \tfrac12\), les quatre meitats cobreixen el quadrat just, així que la figura que compleix l'equació és el quadrat sencer. La regla de no repetir vèrtex canvia el joc: ja no s'apliquen totes les composicions \(f_i \circ f_j\), sinó només les que tenen \(i \ne j\), i falten trossos del quadrat.</p>
      <h3>Dimensió</h3>
      <p>Si les \(n\) còpies no se solapen, la dimensió és \(D = \dfrac{\log n}{\log(1/s)}\): \(\log 3/\log 2 \approx 1{,}585\) per al triangle, \(\log 5/\log(1+\varphi) \approx 1{,}672\) per al pentàgon i \(\log 6/\log 3 \approx 1{,}631\) per a l'hexàgon.</p>
""",
        "en": r"""
      <h3>Each jump is an enlargement</h3>
      <p>Moving a fraction \(r\) towards vertex \(V_i\) means applying \[f_i(P) = V_i + (1 - r)(P - V_i),\] an enlargement with centre \(V_i\) and scale factor \(s = 1 - r\). With \(r = \tfrac12\), each \(f_i\) shrinks the triangle to half size and sticks it in a corner. The Sierpinski triangle \(S\) is exactly the figure satisfying \[S = f_1(S) \cup f_2(S) \cup f_3(S).\]</p>
      <h3>Why chance gets it right</h3>
      <p>The \(f_i\) bring points closer: \(|f_i(P) - f_i(Q)| = s\,|P - Q|\). By Banach's fixed-point theorem (in Hutchinson's version, 1981), there is a unique compact figure \(S\) satisfying the equation above, and every point approaches it: after \(n\) jumps, the distance to \(S\) is at most \(s^n\) times the initial one. With \(s = \tfrac12\), after 20 jumps the error is less than a millionth. That is why the first points aren't drawn and it doesn't matter where you start. And since the vertices are chosen at random, the point ends up passing close to every part of \(S\).</p>
      <h3>The right fraction</h3>
      <p>For a regular polygon with \(n\) sides, the \(n\) copies touch without overlapping when the scale factor is \[s = \frac{1}{2\left(1 + \sum_{k=1}^{\lfloor n/4\rfloor} \cos\frac{2\pi k}{n}\right)}.\] For \(n = 3\) and \(n = 4\) it gives \(s = \tfrac12\) (\(r = 0.5\)); for \(n = 5\), \(s = \tfrac{1}{1 + \varphi} \approx 0.382\), that is \(r = \tfrac{1}{\varphi} \approx 0.618\); for \(n = 6\), \(s = \tfrac13\) and \(r = \tfrac23\).</p>
      <h3>The square fills up</h3>
      <p>With the square and \(r = \tfrac12\), the four halves cover the square exactly, so the figure satisfying the equation is the whole square. The no-repeat rule changes the game: not every composition \(f_i \circ f_j\) is applied any more, only those with \(i \ne j\), and pieces of the square go missing.</p>
      <h3>Dimension</h3>
      <p>If the \(n\) copies don't overlap, the dimension is \(D = \dfrac{\log n}{\log(1/s)}\): \(\log 3/\log 2 \approx 1.585\) for the triangle, \(\log 5/\log(1+\varphi) \approx 1.672\) for the pentagon and \(\log 6/\log 3 \approx 1.631\) for the hexagon.</p>
""",
    },
    "teselaciones": {
        "es": r"""
      <h3>Solo tres polígonos regulares</h3>
      <p>El ángulo interior de un polígono regular de \(n\) lados es \(\tfrac{(n-2)\,180^\circ}{n}\). Si en cada vértice se juntan \(k\) polígonos, \[k\cdot\frac{(n-2)\,180^\circ}{n} = 360^\circ \iff (n - 2)(k - 2) = 4.\] Las únicas soluciones en enteros positivos son \((n, k) = (3, 6), (4, 4), (6, 3)\): seis triángulos, cuatro cuadrados o tres hexágonos.</p>
      <h3>Mezclando polígonos</h3>
      <p>Si se permiten varios polígonos regulares y todos los vértices son iguales, hay exactamente 8 mosaicos más, los arquimedianos (por ejemplo, octógonos con cuadrados, 8·8·4: \(135^\circ + 135^\circ + 90^\circ = 360^\circ\)).</p>
      <h3>Por qué lo que se quita se añade</h3>
      <p>En un mosaico por traslaciones, la baldosa vecina de arriba es la misma baldosa trasladada por un vector \(\vec v\). Para que encajen, el borde de arriba tiene que ser el borde de abajo trasladado por \(\vec v\). Por eso un cuadrado (o un paralelogramo) tiene 2 parejas de bordes libres y un hexágono con lados opuestos paralelos, 3. Un teorema de Beauquier y Nivat (1991) dice que no hay más: una baldosa que llena el plano solo con traslaciones tiene que ser, en este sentido, un «cuadrado» o un «hexágono» deformado.</p>
      <h3>Con giros y simetrías</h3>
      <p>Escher también usaba giros: si un borde se deforma y se gira 90° o 180° alrededor de un vértice o del punto medio del lado, se obtienen lagartos, pájaros y caballeros. Todas las maneras de repetir un dibujo en el plano con traslaciones, giros y simetrías caben en 17 grupos (Fedorov, 1891), los grupos cristalográficos planos.</p>
      <h3>Pentágonos y más</h3>
      <p>Aunque el pentágono regular no funciona, hay 15 familias de pentágonos convexos que sí llenan el plano; la última la encontraron en 2015, y Michaël Rao demostró en 2017 que no hay más. Y en 2023 se encontró «el sombrero», una sola baldosa que llena el plano pero nunca de forma periódica.</p>
""",
        "ca": r"""
      <h3>Només tres polígons regulars</h3>
      <p>L'angle interior d'un polígon regular de \(n\) costats és \(\tfrac{(n-2)\,180^\circ}{n}\). Si a cada vèrtex s'hi ajunten \(k\) polígons, \[k\cdot\frac{(n-2)\,180^\circ}{n} = 360^\circ \iff (n - 2)(k - 2) = 4.\] Les úniques solucions en enters positius són \((n, k) = (3, 6), (4, 4), (6, 3)\): sis triangles, quatre quadrats o tres hexàgons.</p>
      <h3>Barrejant polígons</h3>
      <p>Si es permeten diversos polígons regulars i tots els vèrtexs són iguals, hi ha exactament 8 mosaics més, els arquimedians (per exemple, octògons amb quadrats, 8·8·4: \(135^\circ + 135^\circ + 90^\circ = 360^\circ\)).</p>
      <h3>Per què el que es treu s'afegeix</h3>
      <p>En un mosaic per translacions, la rajola veïna de dalt és la mateixa rajola traslladada per un vector \(\vec v\). Perquè encaixin, la vora de dalt ha de ser la vora de baix traslladada per \(\vec v\). Per això un quadrat (o un paral·lelogram) té 2 parelles de vores lliures i un hexàgon amb costats oposats paral·lels, 3. Un teorema de Beauquier i Nivat (1991) diu que no n'hi ha més: una rajola que omple el pla només amb translacions ha de ser, en aquest sentit, un «quadrat» o un «hexàgon» deformat.</p>
      <h3>Amb girs i simetries</h3>
      <p>Escher també feia servir girs: si una vora es deforma i es gira 90° o 180° al voltant d'un vèrtex o del punt mitjà del costat, s'obtenen sargantanes, ocells i cavallers. Totes les maneres de repetir un dibuix al pla amb translacions, girs i simetries caben en 17 grups (Fiódorov, 1891), els grups cristal·logràfics plans.</p>
      <h3>Pentàgons i més</h3>
      <p>Tot i que el pentàgon regular no funciona, hi ha 15 famílies de pentàgons convexos que sí que omplen el pla; l'última la van trobar el 2015, i Michaël Rao va demostrar el 2017 que no n'hi ha més. I el 2023 es va trobar «el barret», una sola rajola que omple el pla però mai de manera periòdica.</p>
""",
        "en": r"""
      <h3>Only three regular polygons</h3>
      <p>The interior angle of a regular polygon with \(n\) sides is \(\tfrac{(n-2)\,180^\circ}{n}\). If \(k\) polygons meet at each vertex, \[k\cdot\frac{(n-2)\,180^\circ}{n} = 360^\circ \iff (n - 2)(k - 2) = 4.\] The only solutions in positive whole numbers are \((n, k) = (3, 6), (4, 4), (6, 3)\): six triangles, four squares or three hexagons.</p>
      <h3>Mixing polygons</h3>
      <p>If several regular polygons are allowed and every vertex looks the same, there are exactly 8 more tilings, the Archimedean ones (for example octagons with squares, 8·8·4: \(135^\circ + 135^\circ + 90^\circ = 360^\circ\)).</p>
      <h3>Why what you remove you add</h3>
      <p>In a tiling by translations, the neighbouring tile above is the same tile moved by a vector \(\vec v\). For them to fit, the top edge must be the bottom edge moved by \(\vec v\). That's why a square (or a parallelogram) has 2 pairs of free edges and a hexagon with parallel opposite sides has 3. A theorem of Beauquier and Nivat (1991) says there are no others: a tile that fills the plane by translations alone must be, in this sense, a deformed «square» or «hexagon».</p>
      <h3>With rotations and reflections</h3>
      <p>Escher also used rotations: if an edge is bent and turned through 90° or 180° about a vertex or the midpoint of a side, you get lizards, birds and horsemen. All the ways of repeating a pattern in the plane with translations, rotations and reflections fall into 17 groups (Fedorov, 1891), the wallpaper groups.</p>
      <h3>Pentagons and more</h3>
      <p>Although the regular pentagon doesn't work, there are 15 families of convex pentagons that do fill the plane; the last was found in 2015, and Michaël Rao proved in 2017 that there are no more. And in 2023 «the hat» was found: a single tile that fills the plane but never periodically.</p>
""",
    },
    "vida": {
        "es": r"""
      <h3>Las reglas, en notación</h3>
      <p>Si \(N\) es el número de vecinas vivas de una casilla (de 0 a 8), la regla es \(\mathrm{B3/S23}\): nace con \(N = 3\) (<i>birth</i>) y sobrevive con \(N = 2\) o \(N = 3\) (<i>survival</i>). Hay \(2^9 \cdot 2^9 = 262\,144\) reglas posibles de este tipo; Conway buscó una en la que ningún patrón sencillo creciera claramente sin límite ni muriera siempre, y que fuera difícil predecir.</p>
      <h3>Por qué el bloque no se mueve</h3>
      <p>En un bloque de 2×2, cada célula tiene exactamente 3 vecinas vivas (las otras tres del bloque): sobrevive. Una casilla vacía pegada al bloque toca como mucho 2 de sus células: no nace nada. Las figuras que no cambian se llaman vidas estáticas; las que se repiten cada \(p\) pasos, osciladores de periodo \(p\) (el parpadeador, \(p = 2\); el púlsar, \(p = 3\)), y las que se repiten desplazadas, naves.</p>
      <h3>La velocidad de la luz</h3>
      <p>El estado de una casilla en la generación \(t+1\) solo depende de su entorno de 3×3 en la generación \(t\). Por eso ninguna información viaja más de una casilla por generación: es la «velocidad de la luz» \(c\). El planeador se desplaza una casilla en diagonal cada 4 generaciones: va a \(c/4\). Se ha demostrado que ninguna nave puede ir en diagonal más rápido que \(c/4\), ni en horizontal más rápido que \(c/2\).</p>
      <h3>Crecer sin límite</h3>
      <p>Conway ofreció 50 dólares a quien encontrara un patrón con un número de células que creciera sin límite. Gosper lo ganó con el cañón: cada 30 generaciones dispara un planeador, así que el número de células vivas crece linealmente, como \(\tfrac{5}{30}\,t\) aproximadamente.</p>
      <h3>Lo que no se puede predecir</h3>
      <p>Con planeadores como señales y choques como puertas lógicas se puede construir un ordenador dentro del juego: es Turing-completo. Una consecuencia sorprendente es que no existe ningún algoritmo que, dado un patrón cualquiera, diga si acabará muriendo o no: la única forma general de saberlo es dejarlo correr, y quizá no acabe nunca.</p>
""",
        "ca": r"""
      <h3>Les regles, en notació</h3>
      <p>Si \(N\) és el nombre de veïnes vives d'una casella (de 0 a 8), la regla és \(\mathrm{B3/S23}\): neix amb \(N = 3\) (<i>birth</i>) i sobreviu amb \(N = 2\) o \(N = 3\) (<i>survival</i>). Hi ha \(2^9 \cdot 2^9 = 262\,144\) regles possibles d'aquest tipus; Conway en va buscar una en què cap patró senzill no creixés clarament sense límit ni morís sempre, i que fos difícil de predir.</p>
      <h3>Per què el bloc no es mou</h3>
      <p>En un bloc de 2×2, cada cèl·lula té exactament 3 veïnes vives (les altres tres del bloc): sobreviu. Una casella buida tocant al bloc en toca com a molt 2 cèl·lules: no neix res. Les figures que no canvien es diuen vides estàtiques; les que es repeteixen cada \(p\) passos, oscil·ladors de període \(p\) (el parpellejador, \(p = 2\); el púlsar, \(p = 3\)), i les que es repeteixen desplaçades, naus.</p>
      <h3>La velocitat de la llum</h3>
      <p>L'estat d'una casella a la generació \(t+1\) només depèn del seu entorn de 3×3 a la generació \(t\). Per això cap informació no viatja més d'una casella per generació: és la «velocitat de la llum» \(c\). El planador es desplaça una casella en diagonal cada 4 generacions: va a \(c/4\). S'ha demostrat que cap nau no pot anar en diagonal més de pressa que \(c/4\), ni en horitzontal més de pressa que \(c/2\).</p>
      <h3>Créixer sense límit</h3>
      <p>Conway va oferir 50 dòlars a qui trobés un patró amb un nombre de cèl·lules que creixés sense límit. Gosper els va guanyar amb el canó: cada 30 generacions dispara un planador, així que el nombre de cèl·lules vives creix linealment, aproximadament com \(\tfrac{5}{30}\,t\).</p>
      <h3>El que no es pot predir</h3>
      <p>Amb planadors com a senyals i xocs com a portes lògiques es pot construir un ordinador dins del joc: és Turing-complet. Una conseqüència sorprenent és que no existeix cap algorisme que, donat un patró qualsevol, digui si acabarà morint o no: l'única manera general de saber-ho és deixar-lo córrer, i potser no s'acaba mai.</p>
""",
        "en": r"""
      <h3>The rules, in notation</h3>
      <p>If \(N\) is the number of live neighbours of a square (0 to 8), the rule is \(\mathrm{B3/S23}\): a cell is born with \(N = 3\) and survives with \(N = 2\) or \(N = 3\). There are \(2^9 \cdot 2^9 = 262\,144\) possible rules of this kind; Conway looked for one in which no simple pattern obviously grew without limit or always died out, and which was hard to predict.</p>
      <h3>Why the block doesn't move</h3>
      <p>In a 2×2 block, each cell has exactly 3 live neighbours (the other three in the block): it survives. An empty square next to the block touches at most 2 of its cells: nothing is born. Patterns that never change are called still lifes; those that repeat every \(p\) steps, oscillators of period \(p\) (the blinker, \(p = 2\); the pulsar, \(p = 3\)), and those that repeat shifted, spaceships.</p>
      <h3>The speed of light</h3>
      <p>The state of a square in generation \(t+1\) depends only on its 3×3 neighbourhood in generation \(t\). So no information travels more than one square per generation: this is the «speed of light» \(c\). The glider moves one square diagonally every 4 generations: it travels at \(c/4\). It has been proved that no spaceship can travel diagonally faster than \(c/4\), nor orthogonally faster than \(c/2\).</p>
      <h3>Growing without limit</h3>
      <p>Conway offered 50 dollars to anyone who found a pattern whose number of cells grew without limit. Gosper won it with the gun: it fires a glider every 30 generations, so the number of live cells grows linearly, roughly as \(\tfrac{5}{30}\,t\).</p>
      <h3>What can't be predicted</h3>
      <p>With gliders as signals and collisions as logic gates you can build a computer inside the game: it is Turing-complete. A surprising consequence is that there is no algorithm that, given any pattern, says whether it will eventually die out: the only general way to know is to let it run, and it might never finish.</p>
""",
    },
    "problema-sofa": {
        "es": r"""
      <h3>Una cota fácil por arriba</h3>
      <p>Cualquier sofá que pase cabe, en cada momento, dentro de la forma de L del pasillo. Al principio está entero en el primer pasillo (anchura 1) y al final, entero en el segundo. Hammersley demostró con un argumento de este tipo que el área no puede pasar de \(2\sqrt2 \approx 2{,}83\). Kallus y Romik bajaron la cota a 2,37 en 2018, con ayuda del ordenador.</p>
      <h3>La familia de Hammersley</h3>
      <p>Toma dos cuartos de círculo de radio 1 y pon entre ellos un rectángulo de anchura \(2r\) y altura 1, con un hueco semicircular de radio \(r\) en el centro del lado de abajo (\(0 \le r \le 1\)). Al girar, el sofá pivota de forma que la esquina de dentro recorre el hueco. Su área es \[A(r) = \frac{\pi}{2} + 2r - \frac{\pi r^2}{2}.\]</p>
      <h3>La mejor elección</h3>
      <p>Derivando, \(A'(r) = 2 - \pi r\), que se anula en \(r = \tfrac{2}{\pi} \approx 0{,}637\), y \(A''(r) = -\pi < 0\), así que es un máximo: \[A\!\left(\tfrac{2}{\pi}\right) = \frac{\pi}{2} + \frac{4}{\pi} - \frac{2}{\pi} = \frac{\pi}{2} + \frac{2}{\pi} \approx 2{,}2074.\] Con \(r = 0\) sale el semicírculo (\(\pi/2\)): el hueco permite alargar el sofá más de lo que se pierde.</p>
      <h3>El sofá de Gerver</h3>
      <p>Joseph Gerver (1992) mejoró ligeramente el de Hammersley suavizando sus bordes: su sofá tiene 18 trozos de curva distintos, cada uno descrito por una ecuación diferente, y un área de \(\approx 2{,}21953\). Gerver demostró que su sofá cumple las condiciones que debe cumplir un sofá óptimo, pero no que fuera el mejor.</p>
      <h3>La respuesta</h3>
      <p>En noviembre de 2024 Jineon Baek publicó en arXiv una demostración de más de cien páginas de que el sofá de Gerver es el de área máxima. Lo hace sin ordenador: encuentra una cantidad que siempre es mayor o igual que el área de cualquier sofá y que coincide con ella en el de Gerver.</p>
""",
        "ca": r"""
      <h3>Una fita fàcil per dalt</h3>
      <p>Qualsevol sofà que passi hi cap, a cada moment, dins de la forma de L del passadís. Al principi és sencer al primer passadís (amplada 1) i al final, sencer al segon. Hammersley va demostrar amb un argument d'aquest tipus que l'àrea no pot passar de \(2\sqrt2 \approx 2{,}83\). Kallus i Romik van baixar la fita a 2,37 el 2018, amb ajuda de l'ordinador.</p>
      <h3>La família de Hammersley</h3>
      <p>Pren dos quarts de cercle de radi 1 i posa-hi entremig un rectangle d'amplada \(2r\) i alçada 1, amb un forat semicircular de radi \(r\) al centre del costat de baix (\(0 \le r \le 1\)). En girar, el sofà pivota de manera que la cantonada de dins recorre el forat. La seva àrea és \[A(r) = \frac{\pi}{2} + 2r - \frac{\pi r^2}{2}.\]</p>
      <h3>La millor tria</h3>
      <p>Derivant, \(A'(r) = 2 - \pi r\), que s'anul·la a \(r = \tfrac{2}{\pi} \approx 0{,}637\), i \(A''(r) = -\pi < 0\), així que és un màxim: \[A\!\left(\tfrac{2}{\pi}\right) = \frac{\pi}{2} + \frac{4}{\pi} - \frac{2}{\pi} = \frac{\pi}{2} + \frac{2}{\pi} \approx 2{,}2074.\] Amb \(r = 0\) surt el semicercle (\(\pi/2\)): el forat permet allargar el sofà més del que es perd.</p>
      <h3>El sofà de Gerver</h3>
      <p>Joseph Gerver (1992) va millorar lleugerament el de Hammersley suavitzant-ne les vores: el seu sofà té 18 trossos de corba diferents, cadascun descrit per una equació diferent, i una àrea de \(\approx 2{,}21953\). Gerver va demostrar que el seu sofà compleix les condicions que ha de complir un sofà òptim, però no que fos el millor.</p>
      <h3>La resposta</h3>
      <p>El novembre del 2024 Jineon Baek va publicar a arXiv una demostració de més de cent pàgines que el sofà de Gerver és el d'àrea màxima. Ho fa sense ordinador: troba una quantitat que sempre és més gran o igual que l'àrea de qualsevol sofà i que hi coincideix en el de Gerver.</p>
""",
        "en": r"""
      <h3>An easy upper bound</h3>
      <p>Any sofa that gets through fits, at every moment, inside the L shape of the corridor. At the start it lies entirely in the first corridor (width 1) and at the end entirely in the second. Hammersley used an argument of this kind to prove that the area can't exceed \(2\sqrt2 \approx 2.83\). Kallus and Romik lowered the bound to 2.37 in 2018, with computer help.</p>
      <h3>Hammersley's family</h3>
      <p>Take two quarter circles of radius 1 and put between them a rectangle of width \(2r\) and height 1, with a semicircular hole of radius \(r\) in the middle of its lower side (\(0 \le r \le 1\)). As it turns, the sofa pivots so that the inner corner travels along the hole. Its area is \[A(r) = \frac{\pi}{2} + 2r - \frac{\pi r^2}{2}.\]</p>
      <h3>The best choice</h3>
      <p>Differentiating, \(A'(r) = 2 - \pi r\), which is zero at \(r = \tfrac{2}{\pi} \approx 0.637\), and \(A''(r) = -\pi < 0\), so it's a maximum: \[A\!\left(\tfrac{2}{\pi}\right) = \frac{\pi}{2} + \frac{4}{\pi} - \frac{2}{\pi} = \frac{\pi}{2} + \frac{2}{\pi} \approx 2.2074.\] With \(r = 0\) you get the semicircle (\(\pi/2\)): the hole lets the sofa grow longer by more than it loses.</p>
      <h3>Gerver's sofa</h3>
      <p>Joseph Gerver (1992) slightly improved Hammersley's by smoothing its edges: his sofa has 18 different pieces of curve, each with its own equation, and an area of \(\approx 2.21953\). Gerver proved that his sofa satisfies the conditions an optimal sofa must satisfy, but not that it was the best.</p>
      <h3>The answer</h3>
      <p>In November 2024 Jineon Baek posted on arXiv a proof, over a hundred pages long, that Gerver's sofa has the largest area. It uses no computer: it finds a quantity that is always greater than or equal to the area of any sofa and equals it for Gerver's.</p>
""",
    },
}

MES = {
    "secciones-conicas": [
        ("Sección cónica (Wikipedia)", "https://es.wikipedia.org/wiki/Secci%C3%B3n_c%C3%B3nica", "es"),
        ("Esferas de Dandelin (Wikipedia)", "https://es.wikipedia.org/wiki/Esferas_de_Dandelin", "es"),
        ("Cònica (Viquipèdia)", "https://ca.wikipedia.org/wiki/C%C3%B2nica", "ca"),
        ("Dandelin spheres (Wikipedia)", "https://en.wikipedia.org/wiki/Dandelin_spheres", "en"),
    ],
    "mobius": [
        ("Banda de Möbius (Wikipedia)", "https://es.wikipedia.org/wiki/Banda_de_M%C3%B6bius", "es"),
        ("Orientabilidad (Wikipedia)", "https://es.wikipedia.org/wiki/Orientabilidad", "es"),
        ("Cinta de Möbius (Viquipèdia)", "https://ca.wikipedia.org/wiki/Cinta_de_M%C3%B6bius", "ca"),
        ("Möbius strip (Wikipedia)", "https://en.wikipedia.org/wiki/M%C3%B6bius_strip", "en"),
    ],
    "fractales": [
        ("Fractal (Wikipedia)", "https://es.wikipedia.org/wiki/Geometr%C3%ADa_fractal", "es"),
        ("Dimensión fractal (Wikipedia)", "https://es.wikipedia.org/wiki/Dimensi%C3%B3n_fractal", "es"),
        ("Floc de neu de Koch (Viquipèdia)", "https://ca.wikipedia.org/wiki/Floc_de_neu_de_Koch", "ca"),
        ("Conjunt de Mandelbrot (Viquipèdia)", "https://ca.wikipedia.org/wiki/Conjunt_de_Mandelbrot", "ca"),
        ("Mandelbrot set (Wikipedia)", "https://en.wikipedia.org/wiki/Mandelbrot_set", "en"),
    ],
    "caos": [
        ("Sistema iterativo de funciones (Wikipedia)", "https://es.wikipedia.org/wiki/Sistema_iterativo_de_funciones", "es"),
        ("Sistema de funcions iterades (Viquipèdia)", "https://ca.wikipedia.org/wiki/Sistema_de_funcions_iterades", "ca"),
        ("Triangle de Sierpiński (Viquipèdia)", "https://ca.wikipedia.org/wiki/Triangle_de_Sierpi%C5%84ski", "ca"),
        ("Chaos game (Wikipedia)", "https://en.wikipedia.org/wiki/Chaos_game", "en"),
    ],
    "teselaciones": [
        ("Teselado (Wikipedia)", "https://es.wikipedia.org/wiki/Teselado", "es"),
        ("Tessel·lació (Viquipèdia)", "https://ca.wikipedia.org/wiki/Tessel%C2%B7laci%C3%B3", "ca"),
        ("Wallpaper group (Wikipedia)", "https://en.wikipedia.org/wiki/Wallpaper_group", "en"),
        ("Einstein problem: the hat (Wikipedia)", "https://en.wikipedia.org/wiki/Einstein_problem", "en"),
    ],
    "vida": [
        ("Juego de la vida (Wikipedia)", "https://es.wikipedia.org/wiki/Juego_de_la_vida", "es"),
        ("Joc de la vida (Viquipèdia)", "https://ca.wikipedia.org/wiki/Joc_de_la_vida", "ca"),
        ("Autòmat cel·lular (Viquipèdia)", "https://ca.wikipedia.org/wiki/Aut%C3%B2mat_cel%C2%B7lular", "ca"),
        ("Conway's Game of Life (Wikipedia)", "https://en.wikipedia.org/wiki/Conway%27s_Game_of_Life", "en"),
    ],
    "problema-sofa": [
        ("Problema del sofá (Wikipedia)", "https://es.wikipedia.org/wiki/Problema_del_sof%C3%A1", "es"),
        ("Moving sofa problem (Wikipedia)", "https://en.wikipedia.org/wiki/Moving_sofa_problem", "en"),
        ("Jineon Baek, Optimality of Gerver's sofa (arXiv, 2024)", "https://arxiv.org/abs/2411.19826", "en"),
    ],
}

CLASSE = {}
