"""Guia comuna (jocs_guia.py) de la secció «Grans teoremes»: Pitàgores, infinits primers,
fórmula d'Euler, Napoleó i Morley, recta d'Euler, galeria d'art, sumes sense paraules i
hotel de Hilbert (Pick ja és a jocs_guia.py)."""

GUIA = {
    "pitagoras": {
        "es": {
            "que": "Cuatro demostraciones animadas del teorema más famoso de las matemáticas: el cuadrado de la hipotenusa es la suma de los cuadrados de los catetos. Cada una lo explica de una manera distinta, con piezas, áreas o un trapecio.",
            "descobriras": "Por qué el teorema es cierto (no solo que lo es), y que se puede demostrar de muchas formas.",
            "mates": "Áreas de cuadrados, triángulos y trapecios, igualdades algebraicas, triángulos rectángulos.",
            "nivell": "Desde 2.º de ESO · 15 minutos",
            "reptes": [
                ("En el «Puzle», el cuadrado grande tiene lado a + b en los dos dibujos. ¿Qué queda al quitar los cuatro triángulos en cada uno?",
                 "En un dibujo queda un cuadrado inclinado de lado c (área c²); en el otro, dos cuadrados de lados a y b (áreas a² y b²). Como se ha quitado lo mismo del mismo cuadrado, c² = a² + b²."),
                ("En la de «Garfield», calcula el área del trapecio de dos maneras: con su fórmula y sumando los tres triángulos.",
                 "Con la fórmula: (a + b)/2 · (a + b) = (a + b)²/2. Con los triángulos: ab/2 + ab/2 + c²/2. Igualando y multiplicando por 2: a² + 2ab + b² = 2ab + c², es decir, a² + b² = c²."),
                ("Los egipcios marcaban ángulos rectos con una cuerda de 12 nudos (3 + 4 + 5). ¿Qué triángulo rectángulo se puede hacer con una cuerda de 30 nudos?",
                 "El de lados 5, 12 y 13: 5 + 12 + 13 = 30 y 25 + 144 = 169 = 13². También vale el de 3, 4, 5 multiplicado por 2,5, pero no sale con nudos enteros."),
            ],
            "vida": ["Albañiles y carpinteros comprueban que una esquina es recta midiendo 60 cm, 80 cm y 1 m (el 3, 4, 5 en grande).",
                     "Los GPS, los mapas y los videojuegos calculan distancias con Pitágoras: la distancia entre (x₁, y₁) y (x₂, y₂) es √((x₂ − x₁)² + (y₂ − y₁)²). Y la diagonal de una pantalla de televisor se mide igual."],
        },
        "ca": {
            "que": "Quatre demostracions animades del teorema més famós de les matemàtiques: el quadrat de la hipotenusa és la suma dels quadrats dels catets. Cadascuna l'explica d'una manera diferent, amb peces, àrees o un trapezi.",
            "descobriras": "Per què el teorema és cert (no només que ho és), i que es pot demostrar de moltes maneres.",
            "mates": "Àrees de quadrats, triangles i trapezis, igualtats algebraiques, triangles rectangles.",
            "nivell": "Des de 2n d'ESO · 15 minuts",
            "reptes": [
                ("Al «Trencaclosques», el quadrat gran té costat a + b als dos dibuixos. Què queda en treure els quatre triangles a cadascun?",
                 "En un dibuix queda un quadrat inclinat de costat c (àrea c²); a l'altre, dos quadrats de costats a i b (àrees a² i b²). Com que s'ha tret el mateix del mateix quadrat, c² = a² + b²."),
                ("A la de «Garfield», calcula l'àrea del trapezi de dues maneres: amb la seva fórmula i sumant els tres triangles.",
                 "Amb la fórmula: (a + b)/2 · (a + b) = (a + b)²/2. Amb els triangles: ab/2 + ab/2 + c²/2. Igualant i multiplicant per 2: a² + 2ab + b² = 2ab + c², és a dir, a² + b² = c²."),
                ("Els egipcis marcaven angles rectes amb una corda de 12 nusos (3 + 4 + 5). Quin triangle rectangle es pot fer amb una corda de 30 nusos?",
                 "El de costats 5, 12 i 13: 5 + 12 + 13 = 30 i 25 + 144 = 169 = 13². També val el de 3, 4, 5 multiplicat per 2,5, però no surt amb nusos enters."),
            ],
            "vida": ["Paletes i fusters comproven que una cantonada és recta mesurant 60 cm, 80 cm i 1 m (el 3, 4, 5 en gran).",
                     "Els GPS, els mapes i els videojocs calculen distàncies amb Pitàgores: la distància entre (x₁, y₁) i (x₂, y₂) és √((x₂ − x₁)² + (y₂ − y₁)²). I la diagonal d'una pantalla de televisor es mesura igual."],
        },
        "en": {
            "que": "Four animated proofs of the most famous theorem in mathematics: the square on the hypotenuse equals the sum of the squares on the other two sides. Each one explains it differently, with pieces, areas or a trapezium.",
            "descobriras": "Why the theorem is true (not just that it is), and that it can be proved in many ways.",
            "mates": "Areas of squares, triangles and trapeziums, algebraic identities, right-angled triangles.",
            "nivell": "From 2nd ESO · 15 minutes",
            "reptes": [
                ("In the «Puzzle», the big square has side a + b in both pictures. What is left when you remove the four triangles from each?",
                 "In one picture a tilted square of side c is left (area c²); in the other, two squares of sides a and b (areas a² and b²). Since the same was removed from the same square, c² = a² + b²."),
                ("In «Garfield», work out the area of the trapezium in two ways: with its formula and by adding the three triangles.",
                 "With the formula: (a + b)/2 · (a + b) = (a + b)²/2. With the triangles: ab/2 + ab/2 + c²/2. Setting them equal and multiplying by 2: a² + 2ab + b² = 2ab + c², that is, a² + b² = c²."),
                ("The Egyptians marked right angles with a rope of 12 knots (3 + 4 + 5). Which right-angled triangle can you make with a rope of 30 knots?",
                 "The one with sides 5, 12 and 13: 5 + 12 + 13 = 30 and 25 + 144 = 169 = 13². The 3, 4, 5 triangle scaled by 2.5 also works, but not with whole knots."),
            ],
            "vida": ["Builders and carpenters check that a corner is square by measuring 60 cm, 80 cm and 1 m (the 3, 4, 5 triangle, scaled up).",
                     "GPS, maps and video games compute distances with Pythagoras: the distance between (x₁, y₁) and (x₂, y₂) is √((x₂ − x₁)² + (y₂ − y₁)²). And the diagonal of a TV screen is measured the same way."],
        },
    },
    "infinitos-primos": {
        "es": {
            "que": "Tres maneras de mirar los números primos: la demostración de Euclides de que nunca se acaban, la criba de Eratóstenes para encontrarlos y la espiral de Ulam, donde forman diagonales que nadie sabe explicar del todo.",
            "descobriras": "Cómo se demuestra que hay infinitos primos con un argumento de dos líneas, y cómo se buscan sin dividir número a número.",
            "mates": "Divisibilidad, números primos y compuestos, factorización, demostración por reducción al absurdo.",
            "nivell": "Desde 1.º de ESO; la demostración, desde 3.º · 15 minutos",
            "reptes": [
                ("En «Euclides», empieza con el 2 y ve añadiendo: 2, 3, 5, 7, 11, 13. ¿Es primo el producto + 1 de esos seis?",
                 "No: 2·3·5·7·11·13 + 1 = 30031 = 59 · 509. Pero 59 y 509 son primos que no estaban en la lista, y eso es lo que hace funcionar la demostración: siempre aparece un primo nuevo."),
                ("En la «Criba» hasta 100, ¿cuál es el último primo cuyos múltiplos hace falta tachar? ¿Cuántos primos quedan?",
                 "El 7. El siguiente, 11, ya no tacha nada nuevo: 11 · 11 = 121 > 100, y los múltiplos menores de 11 ya los tachó un primo más pequeño. Quedan 25 primos."),
                ("En la espiral que empieza en 41, la diagonal de n² + n + 41 está llena de primos. ¿Para qué n falla por primera vez?",
                 "Para n = 40: 40² + 40 + 41 = 1681 = 41². Ningún polinomio con coeficientes enteros (que no sea constante) da solo primos."),
            ],
            "vida": ["Las claves que protegen las compras por internet (RSA) se fabrican multiplicando dos primos de cientos de cifras: es fácil multiplicarlos y prácticamente imposible separarlos.",
                     "Las cigarras de algunas especies salen de la tierra cada 13 o 17 años, dos números primos; una explicación es que así casi nunca coinciden con los ciclos de sus depredadores."],
        },
        "ca": {
            "que": "Tres maneres de mirar els nombres primers: la demostració d'Euclides que no s'acaben mai, el garbell d'Eratòstenes per trobar-los i l'espiral d'Ulam, on formen diagonals que ningú no sap explicar del tot.",
            "descobriras": "Com es demostra que hi ha infinits primers amb un argument de dues línies, i com es busquen sense dividir nombre a nombre.",
            "mates": "Divisibilitat, nombres primers i compostos, factorització, demostració per reducció a l'absurd.",
            "nivell": "Des de 1r d'ESO; la demostració, des de 3r · 15 minuts",
            "reptes": [
                ("A «Euclides», comença amb el 2 i ves afegint: 2, 3, 5, 7, 11, 13. És primer el producte + 1 d'aquests sis?",
                 "No: 2·3·5·7·11·13 + 1 = 30031 = 59 · 509. Però 59 i 509 són primers que no eren a la llista, i això és el que fa funcionar la demostració: sempre apareix un primer nou."),
                ("Al «Garbell» fins a 100, quin és l'últim primer dels quals cal ratllar els múltiples? Quants primers queden?",
                 "El 7. El següent, 11, ja no ratlla res de nou: 11 · 11 = 121 > 100, i els múltiples menors d'11 ja els va ratllar un primer més petit. Queden 25 primers."),
                ("A l'espiral que comença a 41, la diagonal de n² + n + 41 és plena de primers. Per a quina n falla per primer cop?",
                 "Per a n = 40: 40² + 40 + 41 = 1681 = 41². Cap polinomi amb coeficients enters (que no sigui constant) no dona només primers."),
            ],
            "vida": ["Les claus que protegeixen les compres per internet (RSA) es fabriquen multiplicant dos primers de centenars de xifres: és fàcil multiplicar-los i pràcticament impossible separar-los.",
                     "Les cigales d'algunes espècies surten de terra cada 13 o 17 anys, dos nombres primers; una explicació és que així gairebé mai no coincideixen amb els cicles dels seus depredadors."],
        },
        "en": {
            "que": "Three ways of looking at prime numbers: Euclid's proof that they never run out, the sieve of Eratosthenes for finding them and the Ulam spiral, where they line up along diagonals nobody can fully explain.",
            "descobriras": "How to prove there are infinitely many primes with a two-line argument, and how to find them without dividing number by number.",
            "mates": "Divisibility, prime and composite numbers, factorisation, proof by contradiction.",
            "nivell": "From 1st ESO; the proof, from 3rd · 15 minutes",
            "reptes": [
                ("In «Euclid», start with 2 and keep adding: 2, 3, 5, 7, 11, 13. Is the product + 1 of those six prime?",
                 "No: 2·3·5·7·11·13 + 1 = 30031 = 59 · 509. But 59 and 509 are primes that weren't on the list, and that's what makes the proof work: a new prime always turns up."),
                ("In the «Sieve» up to 100, which is the last prime whose multiples need crossing out? How many primes are left?",
                 "7. The next one, 11, crosses out nothing new: 11 · 11 = 121 > 100, and the smaller multiples of 11 were already crossed out by a smaller prime. 25 primes are left."),
                ("In the spiral starting at 41, the diagonal of n² + n + 41 is full of primes. For which n does it fail for the first time?",
                 "For n = 40: 40² + 40 + 41 = 1681 = 41². No non-constant polynomial with integer coefficients gives only primes."),
            ],
            "vida": ["The keys that protect online shopping (RSA) are made by multiplying two primes hundreds of digits long: multiplying them is easy and splitting them apart is practically impossible.",
                     "Some species of cicada come out of the ground every 13 or 17 years, two primes; one explanation is that this way they hardly ever coincide with their predators' cycles."],
        },
    },
    "formula-euler": {
        "es": {
            "que": "Cuenta vértices, aristas y caras de un poliedro: V − A + C da siempre 2, lo cortes como lo cortes. Con un agujero, como un donut, da 0. Es una de las fórmulas más bonitas de la geometría.",
            "descobriras": "Por qué ese número no cambia al cortar puntas, qué pasa con los agujeros y cómo se usa la fórmula para demostrar cosas.",
            "mates": "Poliedros, recuento de elementos, invariantes, ecuaciones, topología.",
            "nivell": "Desde 1.º de ESO; las demostraciones, desde 4.º · 10 minutos",
            "reptes": [
                ("Con el cubo, apunta V, A y C. Corta una punta: ¿cuánto cambia cada número?",
                 "El cubo tiene 8 vértices, 12 aristas y 6 caras: 8 − 12 + 6 = 2. En una punta del cubo se juntan 3 aristas; al cortarla salen 2 vértices más (se pierde 1 y aparecen 3), 3 aristas más y 1 cara más: +2 − 3 + 1 = 0. El total sigue siendo 2."),
                ("Elige el toro. ¿Cuánto da V − A + C?",
                 "0. Cualquier superficie con un agujero da 0; con g agujeros, 2 − 2g. El número no depende de cómo se divida la superficie, solo de su forma topológica."),
                ("Un balón de fútbol clásico tiene 12 pentágonos y 20 hexágonos, y en cada vértice se juntan 3 caras. Comprueba la fórmula.",
                 "C = 32. Cada arista es de dos caras: A = (12·5 + 20·6)/2 = 90. Cada vértice es de tres caras: V = (60 + 120)/3 = 60. Y 60 − 90 + 32 = 2."),
            ],
            "vida": ["Los químicos la usan con las moléculas en forma de jaula, como los fulerenos: el C₆₀ tiene la forma del balón, con 12 pentágonos.",
                     "En los gráficos por ordenador, las figuras 3D se hacen con mallas de triángulos; la fórmula sirve para comprobar que una malla no tiene agujeros ni errores."],
        },
        "ca": {
            "que": "Compta vèrtexs, arestes i cares d'un poliedre: V − A + C dona sempre 2, el tallis com el tallis. Amb un forat, com un dònut, dona 0. És una de les fórmules més boniques de la geometria.",
            "descobriras": "Per què aquest nombre no canvia en tallar puntes, què passa amb els forats i com es fa servir la fórmula per demostrar coses.",
            "mates": "Poliedres, recompte d'elements, invariants, equacions, topologia.",
            "nivell": "Des de 1r d'ESO; les demostracions, des de 4t · 10 minuts",
            "reptes": [
                ("Amb el cub, apunta V, A i C. Talla una punta: quant canvia cada nombre?",
                 "El cub té 8 vèrtexs, 12 arestes i 6 cares: 8 − 12 + 6 = 2. En una punta del cub s'hi ajunten 3 arestes; en tallar-la surten 2 vèrtexs més (se'n perd 1 i n'apareixen 3), 3 arestes més i 1 cara més: +2 − 3 + 1 = 0. El total continua sent 2."),
                ("Tria el tor. Quant dona V − A + C?",
                 "0. Qualsevol superfície amb un forat dona 0; amb g forats, 2 − 2g. El nombre no depèn de com es divideixi la superfície, només de la seva forma topològica."),
                ("Una pilota de futbol clàssica té 12 pentàgons i 20 hexàgons, i a cada vèrtex s'hi ajunten 3 cares. Comprova la fórmula.",
                 "C = 32. Cada aresta és de dues cares: A = (12·5 + 20·6)/2 = 90. Cada vèrtex és de tres cares: V = (60 + 120)/3 = 60. I 60 − 90 + 32 = 2."),
            ],
            "vida": ["Els químics la fan servir amb les molècules en forma de gàbia, com els ful·lerens: el C₆₀ té la forma de la pilota, amb 12 pentàgons.",
                     "En els gràfics per ordinador, les figures 3D es fan amb malles de triangles; la fórmula serveix per comprovar que una malla no té forats ni errors."],
        },
        "en": {
            "que": "Count the vertices, edges and faces of a polyhedron: V − E + F is always 2, however you cut it. With a hole, like a doughnut, it's 0. It's one of the most beautiful formulas in geometry.",
            "descobriras": "Why that number doesn't change when you cut off corners, what happens with holes and how the formula is used to prove things.",
            "mates": "Polyhedra, counting, invariants, equations, topology.",
            "nivell": "From 1st ESO; the proofs, from 4th · 10 minutes",
            "reptes": [
                ("With the cube, write down V, E and F. Cut off a corner: how much does each number change?",
                 "The cube has 8 vertices, 12 edges and 6 faces: 8 − 12 + 6 = 2. Three edges meet at a corner of the cube; cutting it off gives 2 more vertices (1 is lost and 3 appear), 3 more edges and 1 more face: +2 − 3 + 1 = 0. The total is still 2."),
                ("Choose the torus. What is V − E + F?",
                 "0. Any surface with one hole gives 0; with g holes, 2 − 2g. The number doesn't depend on how the surface is divided up, only on its topological shape."),
                ("A classic football has 12 pentagons and 20 hexagons, and 3 faces meet at each vertex. Check the formula.",
                 "F = 32. Each edge belongs to two faces: E = (12·5 + 20·6)/2 = 90. Each vertex belongs to three faces: V = (60 + 120)/3 = 60. And 60 − 90 + 32 = 2."),
            ],
            "vida": ["Chemists use it for cage-shaped molecules like fullerenes: C₆₀ has the shape of the football, with 12 pentagons.",
                     "In computer graphics, 3D shapes are built from meshes of triangles; the formula is used to check that a mesh has no holes or errors."],
        },
    },
    "napoleon-morley": {
        "es": {
            "que": "Dos teoremas en los que, dibujes el triángulo que dibujes, aparece siempre un triángulo equilátero perfecto. Arrastra los vértices: el triángulo azul no se deforma nunca.",
            "descobriras": "Que en un triángulo cualquiera se esconde orden, y por qué algo tan simple como dividir un ángulo en tres tardó tanto en dar este resultado.",
            "mates": "Triángulos, ángulos, construcciones con regla y compás, giros, centros de un triángulo.",
            "nivell": "Desde 3.º de ESO; las demostraciones, en BTL · 10 minutos",
            "reptes": [
                ("En «Napoleón», arrastra los vértices y fíjate en el centro del triángulo azul. ¿Con qué punto del triángulo ABC coincide siempre?",
                 "Con el baricentro de ABC (el corte de las medianas). Pasa con los equiláteros hacia fuera y también hacia dentro."),
                ("En «Morley», haz un triángulo muy obtuso, casi plano. ¿Sigue siendo equilátero el triángulo azul? ¿Cómo cambia su tamaño?",
                 "Sí, siempre es equilátero, aunque se hace muy pequeño. Su lado vale 8R · sin(A/3) · sin(B/3) · sin(C/3), donde R es el radio de la circunferencia circunscrita: si un ángulo se acerca a 0, el lado también."),
                ("Para dibujar el de Morley hace falta dividir cada ángulo en tres. ¿Se puede hacer con regla y compás?",
                 "En general, no: Pierre Wantzel demostró en 1837 que es imposible trisecar un ángulo de 60° con regla y compás. El programa calcula los ángulos con números, y por eso puede dibujarlo."),
            ],
            "vida": ["Los triángulos equiláteros que aparecen en estos teoremas se usan en problemas de redes: el punto de Fermat, que minimiza la suma de distancias a tres ciudades, se encuentra con los mismos triángulos equiláteros sobre los lados que el de Napoleón.",
                     "El teorema de Morley es un ejemplo famoso de resultado elemental que nadie vio en 2000 años de geometría: muestra que todavía se pueden descubrir cosas nuevas en un triángulo."],
        },
        "ca": {
            "que": "Dos teoremes en què, dibuixis el triangle que dibuixis, apareix sempre un triangle equilàter perfecte. Arrossega els vèrtexs: el triangle blau no es deforma mai.",
            "descobriras": "Que en un triangle qualsevol s'hi amaga ordre, i per què una cosa tan simple com dividir un angle en tres va trigar tant a donar aquest resultat.",
            "mates": "Triangles, angles, construccions amb regle i compàs, girs, centres d'un triangle.",
            "nivell": "Des de 3r d'ESO; les demostracions, a BTL · 10 minuts",
            "reptes": [
                ("A «Napoleó», arrossega els vèrtexs i fixa't en el centre del triangle blau. Amb quin punt del triangle ABC coincideix sempre?",
                 "Amb el baricentre d'ABC (el tall de les mitjanes). Passa amb els equilàters cap a fora i també cap a dins."),
                ("A «Morley», fes un triangle molt obtús, gairebé pla. Continua sent equilàter el triangle blau? Com canvia la seva mida?",
                 "Sí, sempre és equilàter, encara que es fa molt petit. El seu costat val 8R · sin(A/3) · sin(B/3) · sin(C/3), on R és el radi de la circumferència circumscrita: si un angle s'acosta a 0, el costat també."),
                ("Per dibuixar el de Morley cal dividir cada angle en tres. Es pot fer amb regle i compàs?",
                 "En general, no: Pierre Wantzel va demostrar el 1837 que és impossible trisecar un angle de 60° amb regle i compàs. El programa calcula els angles amb nombres, i per això el pot dibuixar."),
            ],
            "vida": ["Els triangles equilàters que apareixen en aquests teoremes es fan servir en problemes de xarxes: el punt de Fermat, que minimitza la suma de distàncies a tres ciutats, es troba amb els mateixos triangles equilàters sobre els costats que el de Napoleó.",
                     "El teorema de Morley és un exemple famós de resultat elemental que ningú no va veure en 2000 anys de geometria: mostra que encara es poden descobrir coses noves en un triangle."],
        },
        "en": {
            "que": "Two theorems in which, whatever triangle you draw, a perfect equilateral triangle always appears. Drag the vertices: the blue triangle never loses its shape.",
            "descobriras": "That any triangle hides some order, and why something as simple as dividing an angle into three took so long to give this result.",
            "mates": "Triangles, angles, ruler-and-compass constructions, rotations, triangle centres.",
            "nivell": "From 3rd ESO; the proofs, in BTL · 10 minutes",
            "reptes": [
                ("In «Napoleon», drag the vertices and watch the centre of the blue triangle. Which point of triangle ABC does it always coincide with?",
                 "With the centroid of ABC (where the medians meet). This holds with the equilaterals drawn outwards and inwards."),
                ("In «Morley», make a very obtuse, almost flat triangle. Is the blue triangle still equilateral? How does its size change?",
                 "Yes, it's always equilateral, though it gets very small. Its side is 8R · sin(A/3) · sin(B/3) · sin(C/3), where R is the circumradius: if an angle approaches 0, so does the side."),
                ("To draw Morley's triangle you need to divide each angle into three. Can it be done with ruler and compass?",
                 "In general, no: Pierre Wantzel proved in 1837 that a 60° angle can't be trisected with ruler and compass. The program works out the angles with numbers, which is why it can draw it."),
            ],
            "vida": ["The equilateral triangles in these theorems are used in network problems: the Fermat point, which minimises the total distance to three towns, is found with the same equilateral triangles on the sides as Napoleon's.",
                     "Morley's theorem is a famous example of an elementary result nobody noticed in 2000 years of geometry: it shows there are still new things to discover in a triangle."],
        },
    },
    "recta-euler": {
        "es": {
            "que": "Tres centros de un triángulo, cada uno construido de una forma distinta, que siempre quedan en línea recta. Y una circunferencia que pasa por nueve puntos a la vez.",
            "descobriras": "Qué son el circuncentro, el baricentro y el ortocentro, por qué están alineados y qué relación hay entre sus distancias.",
            "mates": "Rectas notables del triángulo, circunferencias, proporciones, vectores.",
            "nivell": "Desde 3.º de ESO; la demostración, en BTL · 10 minutos",
            "reptes": [
                ("Arrastra los vértices hasta que el triángulo sea equilátero. ¿Qué pasa con O, G y H?",
                 "Los tres coinciden en el mismo punto, y la recta deja de estar definida. En cualquier otro triángulo son tres puntos distintos sobre una recta."),
                ("Haz un triángulo rectángulo. ¿Dónde quedan el ortocentro H y el circuncentro O?",
                 "H cae en el vértice del ángulo recto, porque allí se cortan los dos catetos, que son alturas. O cae en el punto medio de la hipotenusa: la hipotenusa es un diámetro de la circunferencia circunscrita."),
                ("Haz un triángulo obtuso. ¿Dónde está H? ¿Sigue valiendo que HG es el doble de GO?",
                 "H sale fuera del triángulo, al otro lado del ángulo obtuso (y O también sale). Pero G sigue dentro, entre los dos, y HG = 2 · GO siempre."),
            ],
            "vida": ["El baricentro es el centro de gravedad: un triángulo de cartón recortado se sostiene en equilibrio sobre la punta de un lápiz justo en G.",
                     "El circuncentro es el punto que está a la misma distancia de tres lugares: sirve, por ejemplo, para situar una antena o un almacén equidistante de tres pueblos."],
        },
        "ca": {
            "que": "Tres centres d'un triangle, cadascun construït d'una manera diferent, que sempre queden en línia recta. I una circumferència que passa per nou punts alhora.",
            "descobriras": "Què són el circumcentre, el baricentre i l'ortocentre, per què estan alineats i quina relació hi ha entre les seves distàncies.",
            "mates": "Rectes notables del triangle, circumferències, proporcions, vectors.",
            "nivell": "Des de 3r d'ESO; la demostració, a BTL · 10 minuts",
            "reptes": [
                ("Arrossega els vèrtexs fins que el triangle sigui equilàter. Què passa amb O, G i H?",
                 "Els tres coincideixen en el mateix punt, i la recta deixa d'estar definida. En qualsevol altre triangle són tres punts diferents sobre una recta."),
                ("Fes un triangle rectangle. On queden l'ortocentre H i el circumcentre O?",
                 "H cau al vèrtex de l'angle recte, perquè s'hi tallen els dos catets, que són altures. O cau al punt mitjà de la hipotenusa: la hipotenusa és un diàmetre de la circumferència circumscrita."),
                ("Fes un triangle obtús. On és H? Continua valent que HG és el doble de GO?",
                 "H surt fora del triangle, a l'altre costat de l'angle obtús (i O també surt). Però G continua dins, entre els dos, i HG = 2 · GO sempre."),
            ],
            "vida": ["El baricentre és el centre de gravetat: un triangle de cartró retallat s'aguanta en equilibri sobre la punta d'un llapis just a G.",
                     "El circumcentre és el punt que és a la mateixa distància de tres llocs: serveix, per exemple, per situar una antena o un magatzem equidistant de tres pobles."],
        },
        "en": {
            "que": "Three centres of a triangle, each built in a different way, which always lie on a straight line. And a circle that passes through nine points at once.",
            "descobriras": "What the circumcentre, centroid and orthocentre are, why they are collinear and how their distances are related.",
            "mates": "Special lines of a triangle, circles, ratios, vectors.",
            "nivell": "From 3rd ESO; the proof, in BTL · 10 minutes",
            "reptes": [
                ("Drag the vertices until the triangle is equilateral. What happens to O, G and H?",
                 "All three coincide at one point, and the line is no longer defined. In any other triangle they are three different points on a line."),
                ("Make a right-angled triangle. Where do the orthocentre H and the circumcentre O end up?",
                 "H lands on the right-angle vertex, because the two shorter sides, which are altitudes, meet there. O lands at the midpoint of the hypotenuse: the hypotenuse is a diameter of the circumcircle."),
                ("Make an obtuse triangle. Where is H? Is HG still twice GO?",
                 "H moves outside the triangle, beyond the obtuse angle (and so does O). But G stays inside, between the two, and HG = 2 · GO always."),
            ],
            "vida": ["The centroid is the centre of gravity: a cardboard triangle balances on the tip of a pencil exactly at G.",
                     "The circumcentre is the point at the same distance from three places: it can be used, for example, to place an antenna or a warehouse equidistant from three villages."],
        },
    },
    "galeria-arte": {
        "es": {
            "que": "¿Cuántos vigilantes hacen falta para ver todas las paredes de un museo con muchas esquinas? Pon vigilantes, mira lo que ve cada uno y descubre una demostración preciosa que usa tres colores.",
            "descobriras": "Que n/3 vigilantes bastan siempre, que a veces hacen falta todos, y cómo se demuestra pintando triángulos.",
            "mates": "Polígonos, triangulaciones, diagonales, coloraciones, demostración y contraejemplo.",
            "nivell": "Desde 2.º de ESO; la demostración, desde 4.º · 15 minutos",
            "reptes": [
                ("En el «Peine», ¿puedes vigilarlo con menos de un vigilante por diente? ¿Cuántas paredes tiene y cuántos vigilantes hacen falta?",
                 "No: desde un diente no se ve el fondo de otro. Con 5 dientes tiene 15 paredes y hacen falta 5 vigilantes, justo 15/3. Por eso la cota ⌊n/3⌋ no se puede mejorar."),
                ("La «Sala en L» tiene 6 paredes, así que ⌊6/3⌋ = 2 vigilantes bastan seguro. ¿Puedes hacerlo con 1?",
                 "Sí: un vigilante en la esquina de dentro (la que entra en la sala) ve las dos alas. La fórmula dice cuántos bastan siempre, no cuántos hacen falta en cada museo."),
                ("Pulsa «Demostración de Fisk» en el «Museo». ¿Por qué basta con poner vigilantes en el color que menos sale?",
                 "Cada triángulo tiene un vértice de cada color, así que también uno del color elegido, y un vigilante en una esquina de un triángulo lo ve entero. Como los n vértices se reparten en tres colores, el que menos sale tiene como mucho n/3."),
            ],
            "vida": ["Se usa para colocar cámaras de seguridad, sensores, antenas wifi o farolas de manera que no quede ningún rincón sin cubrir.",
                     "Los robots de limpieza y los programas de videojuegos calculan qué zonas se ven desde un punto con estas mismas ideas de visibilidad."],
        },
        "ca": {
            "que": "Quants vigilants calen per veure totes les parets d'un museu amb moltes cantonades? Posa vigilants, mira el que veu cadascun i descobreix una demostració preciosa que fa servir tres colors.",
            "descobriras": "Que n/3 vigilants sempre n'hi ha prou, que de vegades calen tots, i com es demostra pintant triangles.",
            "mates": "Polígons, triangulacions, diagonals, coloracions, demostració i contraexemple.",
            "nivell": "Des de 2n d'ESO; la demostració, des de 4t · 15 minuts",
            "reptes": [
                ("A la «Pinta», la pots vigilar amb menys d'un vigilant per dent? Quantes parets té i quants vigilants calen?",
                 "No: des d'una dent no es veu el fons d'una altra. Amb 5 dents té 15 parets i calen 5 vigilants, just 15/3. Per això la fita ⌊n/3⌋ no es pot millorar."),
                ("La «Sala en L» té 6 parets, així que ⌊6/3⌋ = 2 vigilants n'hi ha prou segur. Ho pots fer amb 1?",
                 "Sí: un vigilant a la cantonada de dins (la que entra a la sala) veu les dues ales. La fórmula diu quants n'hi ha prou sempre, no quants en calen a cada museu."),
                ("Prem «Demostració de Fisk» al «Museu». Per què n'hi ha prou de posar vigilants al color que menys surt?",
                 "Cada triangle té un vèrtex de cada color, així que també un del color triat, i un vigilant a la cantonada d'un triangle el veu sencer. Com que els n vèrtexs es reparteixen en tres colors, el que menys surt en té com a molt n/3."),
            ],
            "vida": ["Es fa servir per col·locar càmeres de seguretat, sensors, antenes wifi o fanals de manera que no quedi cap racó sense cobrir.",
                     "Els robots de neteja i els programes de videojocs calculen quines zones es veuen des d'un punt amb aquestes mateixes idees de visibilitat."],
        },
        "en": {
            "que": "How many guards do you need to see every wall of a museum with lots of corners? Place guards, see what each one sees and discover a lovely proof that uses three colours.",
            "descobriras": "That n/3 guards are always enough, that sometimes all of them are needed, and how to prove it by colouring triangles.",
            "mates": "Polygons, triangulations, diagonals, colourings, proof and counterexample.",
            "nivell": "From 2nd ESO; the proof, from 4th · 15 minutes",
            "reptes": [
                ("In the «Comb», can you guard it with fewer than one guard per tooth? How many walls does it have and how many guards are needed?",
                 "No: from one tooth you can't see the end of another. With 5 teeth it has 15 walls and needs 5 guards, exactly 15/3. That's why the bound ⌊n/3⌋ can't be improved."),
                ("The «L-shaped room» has 6 walls, so ⌊6/3⌋ = 2 guards are certainly enough. Can you do it with 1?",
                 "Yes: a guard at the inner corner (the one pointing into the room) sees both wings. The formula says how many are always enough, not how many each museum needs."),
                ("Press «Fisk's proof» in the «Museum». Why is it enough to put guards on the least used colour?",
                 "Each triangle has one vertex of each colour, so one of the chosen colour too, and a guard at a corner of a triangle sees all of it. Since the n vertices are shared among three colours, the least used one has at most n/3."),
            ],
            "vida": ["It's used to place security cameras, sensors, wifi antennas or street lights so that no corner is left uncovered.",
                     "Cleaning robots and video-game programs work out which areas can be seen from a point with these same ideas of visibility."],
        },
    },
    "sumas-sin-palabras": {
        "es": {
            "que": "Cuatro sumas famosas demostradas con dibujos: los impares que forman cuadrados, la escalera de Gauss, los cubos que forman un cuadrado y las mitades que llenan un todo. Se ve por qué son ciertas sin escribir una sola cuenta.",
            "descobriras": "Que un dibujo bien hecho puede ser una demostración, y cómo pasar del dibujo a la fórmula.",
            "mates": "Sucesiones, sumas, números figurados, áreas, series geométricas, inducción.",
            "nivell": "Desde 1.º de ESO; la inducción, en BTL · 10 minutos",
            "reptes": [
                ("En «Impares», pon n = 5. ¿Cuánto suma 1 + 3 + 5 + 7 + 9? ¿Cuánto añade cada «L» nueva?",
                 "25 = 5². Pasar de un cuadrado de lado n a uno de lado n + 1 añade una L con 2n + 1 bolitas, que es el siguiente impar: (n + 1)² − n² = 2n + 1."),
                ("En «1 + 2 + … + n», ¿qué figura forman dos escaleras iguales juntas? Úsalo para sumar del 1 al 100.",
                 "Un rectángulo de n por n + 1. Cada escalera es la mitad: n(n + 1)/2. Del 1 al 100: 100 · 101 / 2 = 5050."),
                ("En «Cubos», pon n = 4. Comprueba que 1 + 8 + 27 + 64 es un cuadrado. ¿De qué número?",
                 "100 = 10², y 10 = 1 + 2 + 3 + 4. En general, la suma de los n primeros cubos es el cuadrado de la suma de los n primeros números."),
            ],
            "vida": ["Para contar cuántos apretones de manos hay en un grupo de n personas, o cuántos partidos se juegan en una liga a una vuelta, se usa 1 + 2 + … + (n − 1) = n(n − 1)/2.",
                     "La suma de mitades aparece en los préstamos y en los medicamentos: cada día queda en el cuerpo una fracción de la dosis anterior, y la cantidad total se estabiliza en un valor que da la serie geométrica."],
        },
        "ca": {
            "que": "Quatre sumes famoses demostrades amb dibuixos: els senars que formen quadrats, l'escala de Gauss, els cubs que formen un quadrat i les meitats que omplen un tot. Es veu per què són certes sense escriure ni un sol compte.",
            "descobriras": "Que un dibuix ben fet pot ser una demostració, i com passar del dibuix a la fórmula.",
            "mates": "Successions, sumes, nombres figurats, àrees, sèries geomètriques, inducció.",
            "nivell": "Des de 1r d'ESO; la inducció, a BTL · 10 minuts",
            "reptes": [
                ("A «Senars», posa n = 5. Quant suma 1 + 3 + 5 + 7 + 9? Quant afegeix cada «L» nova?",
                 "25 = 5². Passar d'un quadrat de costat n a un de costat n + 1 afegeix una L amb 2n + 1 boletes, que és el senar següent: (n + 1)² − n² = 2n + 1."),
                ("A «1 + 2 + … + n», quina figura formen dues escales iguals juntes? Fes-ho servir per sumar de l'1 al 100.",
                 "Un rectangle de n per n + 1. Cada escala n'és la meitat: n(n + 1)/2. De l'1 al 100: 100 · 101 / 2 = 5050."),
                ("A «Cubs», posa n = 4. Comprova que 1 + 8 + 27 + 64 és un quadrat. De quin nombre?",
                 "100 = 10², i 10 = 1 + 2 + 3 + 4. En general, la suma dels n primers cubs és el quadrat de la suma dels n primers nombres."),
            ],
            "vida": ["Per comptar quantes encaixades de mans hi ha en un grup de n persones, o quants partits es juguen en una lliga a una volta, es fa servir 1 + 2 + … + (n − 1) = n(n − 1)/2.",
                     "La suma de meitats apareix en els préstecs i en els medicaments: cada dia queda al cos una fracció de la dosi anterior, i la quantitat total s'estabilitza en un valor que dona la sèrie geomètrica."],
        },
        "en": {
            "que": "Four famous sums proved with pictures: odd numbers making squares, Gauss's staircase, cubes making a square and halves filling a whole. You can see why they're true without writing a single calculation.",
            "descobriras": "That a well-made picture can be a proof, and how to get from the picture to the formula.",
            "mates": "Sequences, sums, figurate numbers, areas, geometric series, induction.",
            "nivell": "From 1st ESO; induction, in BTL · 10 minutes",
            "reptes": [
                ("In «Odd numbers», set n = 5. What is 1 + 3 + 5 + 7 + 9? How much does each new «L» add?",
                 "25 = 5². Going from a square of side n to one of side n + 1 adds an L with 2n + 1 dots, which is the next odd number: (n + 1)² − n² = 2n + 1."),
                ("In «1 + 2 + … + n», what shape do two equal staircases make together? Use it to add 1 to 100.",
                 "An n by n + 1 rectangle. Each staircase is half of it: n(n + 1)/2. From 1 to 100: 100 · 101 / 2 = 5050."),
                ("In «Cubes», set n = 4. Check that 1 + 8 + 27 + 64 is a square. Of which number?",
                 "100 = 10², and 10 = 1 + 2 + 3 + 4. In general, the sum of the first n cubes is the square of the sum of the first n numbers."),
            ],
            "vida": ["To count the handshakes in a group of n people, or the matches in a single round-robin league, you use 1 + 2 + … + (n − 1) = n(n − 1)/2.",
                     "Sums of halves turn up with loans and medicines: each day a fraction of the previous dose stays in the body, and the total settles at the value given by the geometric series."],
        },
    },
    "hotel-hilbert": {
        "es": {
            "que": "Un hotel con infinitas habitaciones, todas ocupadas. ¿Cabe alguien más? Sí, y un autobús infinito, y infinitos autobuses. Pero hay un infinito que no cabe: el de los números decimales.",
            "descobriras": "Que con el infinito «lleno» no quiere decir «no cabe nadie», y que hay infinitos más grandes que otros.",
            "mates": "Conjuntos, correspondencias uno a uno, números naturales, pares e impares, decimales, demostración por contradicción.",
            "nivell": "Desde 3.º de ESO; la diagonal de Cantor, en BTL · 15 minutos",
            "reptes": [
                ("Con el hotel lleno, pulsa «Llega un huésped». ¿Adónde va el de la habitación n? ¿Y si llegaran 5 huéspedes?",
                 "El de la n pasa a la n + 1 y queda libre la 1. Con 5 huéspedes, cada uno pasa de la n a la n + 5 y quedan libres de la 1 a la 5."),
                ("Ahora «Llega un autobús infinito». ¿Por qué no sirve mover a todos k habitaciones? ¿Qué hace el hotel?",
                 "Porque solo quedarían libres k habitaciones, y llegan infinitos. El hotel manda al de la n a la 2n: los antiguos quedan en las pares y las impares, que son infinitas, quedan libres para el autobús."),
                ("En la «Diagonal de Cantor», pulsa «Siguiente cifra» hasta el final. ¿Por qué el número que sale no puede estar en ninguna fila de la lista?",
                 "Porque se diferencia del número de la fila n justo en la cifra n. Si estuviera en la fila 7, tendría que coincidir con ella en la cifra 7, y se ha fabricado para que no coincida. Pasa con cualquier lista."),
            ],
            "vida": ["La idea de emparejar uno a uno es la de contar: así se comprueba que dos colecciones tienen el mismo tamaño sin contarlas, como en un baile en el que no sobra nadie.",
                     "El argumento de la diagonal de Cantor es la base de un resultado de Alan Turing (1936): hay problemas que ningún ordenador puede resolver, por muy potente que sea."],
        },
        "ca": {
            "que": "Un hotel amb infinites habitacions, totes ocupades. Hi cap algú més? Sí, i un autobús infinit, i infinits autobusos. Però hi ha un infinit que no hi cap: el dels nombres decimals.",
            "descobriras": "Que amb l'infinit «ple» no vol dir «no hi cap ningú», i que hi ha infinits més grans que d'altres.",
            "mates": "Conjunts, correspondències u a u, nombres naturals, parells i senars, decimals, demostració per contradicció.",
            "nivell": "Des de 3r d'ESO; la diagonal de Cantor, a BTL · 15 minuts",
            "reptes": [
                ("Amb l'hotel ple, prem «Arriba un hoste». On va el de l'habitació n? I si n'arribessin 5?",
                 "El de la n passa a la n + 1 i queda lliure la 1. Amb 5 hostes, cadascun passa de la n a la n + 5 i queden lliures de la 1 a la 5."),
                ("Ara «Arriba un autobús infinit». Per què no serveix moure tothom k habitacions? Què fa l'hotel?",
                 "Perquè només en quedarien lliures k, i n'arriben infinits. L'hotel envia el de la n a la 2n: els antics queden a les parells i les senars, que són infinites, queden lliures per a l'autobús."),
                ("A la «Diagonal de Cantor», prem «Xifra següent» fins al final. Per què el nombre que surt no pot ser a cap fila de la llista?",
                 "Perquè es diferencia del nombre de la fila n just a la xifra n. Si fos a la fila 7, hi hauria de coincidir a la xifra 7, i s'ha fabricat perquè no hi coincideixi. Passa amb qualsevol llista."),
            ],
            "vida": ["La idea d'aparellar u a u és la de comptar: així es comprova que dues col·leccions tenen la mateixa mida sense comptar-les, com en un ball en què no sobra ningú.",
                     "L'argument de la diagonal de Cantor és la base d'un resultat d'Alan Turing (1936): hi ha problemes que cap ordinador no pot resoldre, per molt potent que sigui."],
        },
        "en": {
            "que": "A hotel with infinitely many rooms, all of them taken. Is there room for one more? Yes, and for an infinite bus, and for infinitely many buses. But there is one infinity that doesn't fit: the decimal numbers.",
            "descobriras": "That with infinity «full» doesn't mean «no room», and that some infinities are bigger than others.",
            "mates": "Sets, one-to-one correspondences, natural numbers, even and odd numbers, decimals, proof by contradiction.",
            "nivell": "From 3rd ESO; Cantor's diagonal, in BTL · 15 minutes",
            "reptes": [
                ("With the hotel full, press «One guest arrives». Where does the guest in room n go? And if 5 guests arrived?",
                 "The guest in n moves to n + 1 and room 1 is free. With 5 guests, everyone moves from n to n + 5 and rooms 1 to 5 are free."),
                ("Now «An infinite bus arrives». Why doesn't moving everyone k rooms work? What does the hotel do?",
                 "Because only k rooms would be free, and infinitely many people are arriving. The hotel sends the guest in n to 2n: the old guests end up in the even rooms and the odd ones, infinitely many, are free for the bus."),
                ("In «Cantor's diagonal», press «Next digit» to the end. Why can't the number you get be on any row of the list?",
                 "Because it differs from the number in row n exactly at digit n. If it were in row 7, it would have to agree with it at digit 7, and it was built not to. It works for any list."),
            ],
            "vida": ["Pairing things off one to one is what counting is: it shows that two collections are the same size without counting them, like a dance where nobody is left over.",
                     "Cantor's diagonal argument is the basis of a result of Alan Turing (1936): there are problems that no computer can solve, however powerful."],
        },
    },
}

FONS = {
    "pitagoras": {
        "es": r"""
      <h3>El puzle, con álgebra</h3>
      <p>El cuadrado de lado \(a + b\) contiene cuatro triángulos de área \(\tfrac{ab}{2}\) y un cuadrado inclinado de lado \(c\): \[(a + b)^2 = 4\cdot\frac{ab}{2} + c^2 \iff a^2 + 2ab + b^2 = 2ab + c^2 \iff a^2 + b^2 = c^2.\]</p>
      <h3>La de Euclides y la semejanza</h3>
      <p>Traza la altura desde el ángulo recto: corta la hipotenusa en dos trozos \(p\) y \(q\), con \(p + q = c\). Los dos triángulos pequeños son semejantes al grande, así que \(\tfrac{a}{c} = \tfrac{p}{a}\) y \(\tfrac{b}{c} = \tfrac{q}{b}\), es decir, \(a^2 = cp\) y \(b^2 = cq\) (es el teorema del cateto). Sumando, \(a^2 + b^2 = c(p + q) = c^2\). Euclides lo hace con áreas: el cuadrado de cada cateto tiene la misma área que un rectángulo del cuadrado de la hipotenusa.</p>
      <h3>El recíproco</h3>
      <p>Si \(a^2 + b^2 = c^2\), el triángulo es rectángulo. Por el teorema del coseno, \(c^2 = a^2 + b^2 - 2ab\cos\gamma\), así que \(\cos\gamma = 0\) y \(\gamma = 90^\circ\). Más aún, el signo de \(a^2 + b^2 - c^2\) dice si \(\gamma\) es agudo (positivo) u obtuso (negativo).</p>
      <h3>Todas las ternas</h3>
      <p>Todas las ternas pitagóricas primitivas (sin divisor común) se obtienen con la fórmula de Euclides: \[a = m^2 - n^2,\quad b = 2mn,\quad c = m^2 + n^2,\] con \(m > n > 0\), primos entre sí y de distinta paridad. Por ejemplo, \((m, n) = (2, 1)\) da \(3, 4, 5\); \((3, 2)\) da \(5, 12, 13\); \((4, 1)\) da \(15, 8, 17\).</p>
      <h3>En el espacio y más allá</h3>
      <p>Aplicando el teorema dos veces, la diagonal de un ortoedro de aristas \(a, b, c\) mide \(\sqrt{a^2 + b^2 + c^2}\). Y la distancia en el plano o el espacio, \(d = \sqrt{\sum (x_i - y_i)^2}\), es el teorema de Pitágoras con otro nombre.</p>
""",
        "ca": r"""
      <h3>El trencaclosques, amb àlgebra</h3>
      <p>El quadrat de costat \(a + b\) conté quatre triangles d'àrea \(\tfrac{ab}{2}\) i un quadrat inclinat de costat \(c\): \[(a + b)^2 = 4\cdot\frac{ab}{2} + c^2 \iff a^2 + 2ab + b^2 = 2ab + c^2 \iff a^2 + b^2 = c^2.\]</p>
      <h3>La d'Euclides i la semblança</h3>
      <p>Traça l'altura des de l'angle recte: talla la hipotenusa en dos trossos \(p\) i \(q\), amb \(p + q = c\). Els dos triangles petits són semblants al gran, així que \(\tfrac{a}{c} = \tfrac{p}{a}\) i \(\tfrac{b}{c} = \tfrac{q}{b}\), és a dir, \(a^2 = cp\) i \(b^2 = cq\) (és el teorema del catet). Sumant, \(a^2 + b^2 = c(p + q) = c^2\). Euclides ho fa amb àrees: el quadrat de cada catet té la mateixa àrea que un rectangle del quadrat de la hipotenusa.</p>
      <h3>El recíproc</h3>
      <p>Si \(a^2 + b^2 = c^2\), el triangle és rectangle. Pel teorema del cosinus, \(c^2 = a^2 + b^2 - 2ab\cos\gamma\), així que \(\cos\gamma = 0\) i \(\gamma = 90^\circ\). Encara més, el signe de \(a^2 + b^2 - c^2\) diu si \(\gamma\) és agut (positiu) o obtús (negatiu).</p>
      <h3>Totes les ternes</h3>
      <p>Totes les ternes pitagòriques primitives (sense divisor comú) s'obtenen amb la fórmula d'Euclides: \[a = m^2 - n^2,\quad b = 2mn,\quad c = m^2 + n^2,\] amb \(m > n > 0\), primers entre si i de paritat diferent. Per exemple, \((m, n) = (2, 1)\) dona \(3, 4, 5\); \((3, 2)\) dona \(5, 12, 13\); \((4, 1)\) dona \(15, 8, 17\).</p>
      <h3>A l'espai i més enllà</h3>
      <p>Aplicant el teorema dues vegades, la diagonal d'un ortoedre d'arestes \(a, b, c\) mesura \(\sqrt{a^2 + b^2 + c^2}\). I la distància al pla o a l'espai, \(d = \sqrt{\sum (x_i - y_i)^2}\), és el teorema de Pitàgores amb un altre nom.</p>
""",
        "en": r"""
      <h3>The puzzle, with algebra</h3>
      <p>The square of side \(a + b\) contains four triangles of area \(\tfrac{ab}{2}\) and a tilted square of side \(c\): \[(a + b)^2 = 4\cdot\frac{ab}{2} + c^2 \iff a^2 + 2ab + b^2 = 2ab + c^2 \iff a^2 + b^2 = c^2.\]</p>
      <h3>Euclid's proof and similarity</h3>
      <p>Draw the altitude from the right angle: it splits the hypotenuse into two pieces \(p\) and \(q\), with \(p + q = c\). The two small triangles are similar to the big one, so \(\tfrac{a}{c} = \tfrac{p}{a}\) and \(\tfrac{b}{c} = \tfrac{q}{b}\), that is, \(a^2 = cp\) and \(b^2 = cq\). Adding, \(a^2 + b^2 = c(p + q) = c^2\). Euclid does it with areas: the square on each leg has the same area as a rectangle inside the square on the hypotenuse.</p>
      <h3>The converse</h3>
      <p>If \(a^2 + b^2 = c^2\), the triangle is right-angled. By the cosine rule, \(c^2 = a^2 + b^2 - 2ab\cos\gamma\), so \(\cos\gamma = 0\) and \(\gamma = 90^\circ\). Better still, the sign of \(a^2 + b^2 - c^2\) tells you whether \(\gamma\) is acute (positive) or obtuse (negative).</p>
      <h3>All the triples</h3>
      <p>Every primitive Pythagorean triple (no common factor) comes from Euclid's formula: \[a = m^2 - n^2,\quad b = 2mn,\quad c = m^2 + n^2,\] with \(m > n > 0\), coprime and of opposite parity. For example, \((m, n) = (2, 1)\) gives \(3, 4, 5\); \((3, 2)\) gives \(5, 12, 13\); \((4, 1)\) gives \(15, 8, 17\).</p>
      <h3>In space and beyond</h3>
      <p>Applying the theorem twice, the diagonal of a cuboid with edges \(a, b, c\) is \(\sqrt{a^2 + b^2 + c^2}\). And distance in the plane or in space, \(d = \sqrt{\sum (x_i - y_i)^2}\), is Pythagoras' theorem under another name.</p>
""",
    },
    "infinitos-primos": {
        "es": r"""
      <h3>La demostración de Euclides</h3>
      <p>Supón que solo hay un número finito de primos, \(p_1, p_2, \dots, p_k\), y sea \(N = p_1 p_2 \cdots p_k + 1\). Como \(N > 1\), tiene algún divisor primo \(p\). Ese \(p\) tendría que ser uno de los \(p_i\); pero entonces \(p\) dividiría a \(N\) y a \(p_1 \cdots p_k\), y por tanto a su diferencia, 1. Imposible. Así que la lista no podía estar completa.</p>
      <h3>Por qué basta llegar a la raíz</h3>
      <p>Si \(n = ab\) con \(1 < a \le b\), entonces \(a^2 \le ab = n\), es decir, \(a \le \sqrt n\). Todo compuesto tiene un divisor primo \(\le \sqrt n\), y la criba hasta \(n\) solo necesita los primos hasta \(\sqrt n\). Además, para cada primo \(p\) se puede empezar a tachar en \(p^2\): los múltiplos menores ya tienen un factor más pequeño.</p>
      <h3>Cuántos hay</h3>
      <p>Si \(\pi(x)\) es el número de primos hasta \(x\), el teorema de los números primos (Hadamard y de la Vallée Poussin, 1896) dice que \[\pi(x) \sim \frac{x}{\ln x}.\] Para \(x = 100\) da unos 22 (hay 25); para \(x = 10^6\), unos 72 382 (hay 78 498). La aproximación mejora en proporción, aunque despacio.</p>
      <h3>Huecos tan grandes como quieras</h3>
      <p>Los números \(n! + 2,\ n! + 3,\ \dots,\ n! + n\) son \(n - 1\) compuestos seguidos (\(n! + k\) es múltiplo de \(k\)). Así que entre primos consecutivos hay saltos arbitrariamente largos. En cambio, nadie sabe si hay infinitas parejas de primos gemelos, como 11 y 13 o 17 y 19.</p>
      <h3>Otra demostración, la de Euler</h3>
      <p>Euler se dio cuenta de que, por la factorización única, \[\sum_{n=1}^{\infty} \frac1n = \prod_{p\ \text{primo}} \frac{1}{1 - 1/p}.\] La suma de la izquierda (la serie armónica) es infinita; si hubiera un número finito de primos, el producto de la derecha sería un número finito. De hecho, Euler probó que hasta \(\sum 1/p\) es infinita.</p>
""",
        "ca": r"""
      <h3>La demostració d'Euclides</h3>
      <p>Suposa que només hi ha un nombre finit de primers, \(p_1, p_2, \dots, p_k\), i sigui \(N = p_1 p_2 \cdots p_k + 1\). Com que \(N > 1\), té algun divisor primer \(p\). Aquest \(p\) hauria de ser un dels \(p_i\); però aleshores \(p\) dividiria \(N\) i \(p_1 \cdots p_k\), i per tant la seva diferència, 1. Impossible. Així que la llista no podia ser completa.</p>
      <h3>Per què n'hi ha prou d'arribar a l'arrel</h3>
      <p>Si \(n = ab\) amb \(1 < a \le b\), aleshores \(a^2 \le ab = n\), és a dir, \(a \le \sqrt n\). Tot compost té un divisor primer \(\le \sqrt n\), i el garbell fins a \(n\) només necessita els primers fins a \(\sqrt n\). A més, per a cada primer \(p\) es pot començar a ratllar a \(p^2\): els múltiples menors ja tenen un factor més petit.</p>
      <h3>Quants n'hi ha</h3>
      <p>Si \(\pi(x)\) és el nombre de primers fins a \(x\), el teorema dels nombres primers (Hadamard i de la Vallée Poussin, 1896) diu que \[\pi(x) \sim \frac{x}{\ln x}.\] Per a \(x = 100\) dona uns 22 (n'hi ha 25); per a \(x = 10^6\), uns 72 382 (n'hi ha 78 498). L'aproximació millora en proporció, tot i que a poc a poc.</p>
      <h3>Forats tan grans com vulguis</h3>
      <p>Els nombres \(n! + 2,\ n! + 3,\ \dots,\ n! + n\) són \(n - 1\) compostos seguits (\(n! + k\) és múltiple de \(k\)). Així que entre primers consecutius hi ha salts arbitràriament llargs. En canvi, ningú no sap si hi ha infinites parelles de primers bessons, com 11 i 13 o 17 i 19.</p>
      <h3>Una altra demostració, la d'Euler</h3>
      <p>Euler es va adonar que, per la factorització única, \[\sum_{n=1}^{\infty} \frac1n = \prod_{p\ \text{primer}} \frac{1}{1 - 1/p}.\] La suma de l'esquerra (la sèrie harmònica) és infinita; si hi hagués un nombre finit de primers, el producte de la dreta seria un nombre finit. De fet, Euler va provar que fins i tot \(\sum 1/p\) és infinita.</p>
""",
        "en": r"""
      <h3>Euclid's proof</h3>
      <p>Suppose there are only finitely many primes, \(p_1, p_2, \dots, p_k\), and let \(N = p_1 p_2 \cdots p_k + 1\). Since \(N > 1\), it has some prime divisor \(p\). That \(p\) would have to be one of the \(p_i\); but then \(p\) would divide \(N\) and \(p_1 \cdots p_k\), and hence their difference, 1. Impossible. So the list couldn't have been complete.</p>
      <h3>Why the square root is enough</h3>
      <p>If \(n = ab\) with \(1 < a \le b\), then \(a^2 \le ab = n\), that is, \(a \le \sqrt n\). Every composite number has a prime divisor \(\le \sqrt n\), so the sieve up to \(n\) only needs the primes up to \(\sqrt n\). Also, for each prime \(p\) you can start crossing out at \(p^2\): smaller multiples already have a smaller factor.</p>
      <h3>How many there are</h3>
      <p>If \(\pi(x)\) is the number of primes up to \(x\), the prime number theorem (Hadamard and de la Vallée Poussin, 1896) says that \[\pi(x) \sim \frac{x}{\ln x}.\] For \(x = 100\) it gives about 22 (there are 25); for \(x = 10^6\), about 72,382 (there are 78,498). The approximation improves in proportion, though slowly.</p>
      <h3>Gaps as large as you like</h3>
      <p>The numbers \(n! + 2,\ n! + 3,\ \dots,\ n! + n\) are \(n - 1\) composites in a row (\(n! + k\) is a multiple of \(k\)). So there are arbitrarily long gaps between consecutive primes. On the other hand, nobody knows whether there are infinitely many twin primes, like 11 and 13 or 17 and 19.</p>
      <h3>Another proof, Euler's</h3>
      <p>Euler noticed that, by unique factorisation, \[\sum_{n=1}^{\infty} \frac1n = \prod_{p\ \text{prime}} \frac{1}{1 - 1/p}.\] The sum on the left (the harmonic series) is infinite; if there were finitely many primes, the product on the right would be a finite number. In fact Euler proved that even \(\sum 1/p\) is infinite.</p>
""",
    },
    "formula-euler": {
        "es": r"""
      <h3>Una demostración aplastando el poliedro</h3>
      <p>Quita una cara y aplasta el resto sobre el plano: queda un dibujo de puntos y líneas (un grafo plano) con \(V\) vértices, \(A\) aristas y \(C - 1\) regiones interiores. Hay que ver que \(V - A + (C - 1) = 1\). Si alguna región no es un triángulo, traza una diagonal: \(A\) y el número de regiones suben 1, y la cuenta no cambia. Luego ve quitando triángulos del borde: quitar uno con una arista en el borde resta 1 arista y 1 región; quitar uno con dos aristas en el borde resta 1 vértice, 2 aristas y 1 región. En los dos casos \(V - A + R\) se conserva. Al final queda un solo triángulo: \(3 - 3 + 1 = 1\).</p>
      <h3>Solo cinco sólidos platónicos</h3>
      <p>Si todas las caras son polígonos de \(p\) lados y en cada vértice se juntan \(q\), entonces \(pC = 2A = qV\). Sustituyendo en \(V - A + C = 2\): \[\frac{2A}{q} - A + \frac{2A}{p} = 2 \iff \frac1p + \frac1q = \frac12 + \frac1A > \frac12.\] Con \(p, q \ge 3\), las únicas soluciones son \((3,3), (4,3), (3,4), (5,3), (3,5)\): tetraedro, cubo, octaedro, dodecaedro e icosaedro.</p>
      <h3>Siempre 12 pentágonos</h3>
      <p>Un balón (o cualquier poliedro) hecho de \(P\) pentágonos y \(H\) hexágonos con tres caras por vértice cumple \(C = P + H\), \(A = \tfrac{5P + 6H}{2}\), \(V = \tfrac{5P + 6H}{3}\). Entonces \[V - A + C = -\frac{5P + 6H}{6} + P + H = \frac{P}{6} = 2 \implies P = 12,\] sea cual sea el número de hexágonos. Por eso los fulerenos y las cúpulas geodésicas tienen siempre 12 pentágonos.</p>
      <h3>La característica de Euler</h3>
      <p>El número \(\chi = V - A + C\) es un invariante topológico: da lo mismo para cualquier manera de dividir la superficie en caras. La esfera tiene \(\chi = 2\), el toro \(\chi = 0\) y una superficie con \(g\) agujeros \(\chi = 2 - 2g\). Dos superficies cerradas y orientables son deformables una en la otra si y solo si tienen la misma \(\chi\).</p>
""",
        "ca": r"""
      <h3>Una demostració aixafant el poliedre</h3>
      <p>Treu una cara i aixafa la resta sobre el pla: queda un dibuix de punts i línies (un graf pla) amb \(V\) vèrtexs, \(A\) arestes i \(C - 1\) regions interiors. Cal veure que \(V - A + (C - 1) = 1\). Si alguna regió no és un triangle, traça-hi una diagonal: \(A\) i el nombre de regions pugen 1, i el compte no canvia. Després ves traient triangles de la vora: treure'n un amb una aresta a la vora resta 1 aresta i 1 regió; treure'n un amb dues arestes a la vora resta 1 vèrtex, 2 arestes i 1 regió. En els dos casos \(V - A + R\) es conserva. Al final queda un sol triangle: \(3 - 3 + 1 = 1\).</p>
      <h3>Només cinc sòlids platònics</h3>
      <p>Si totes les cares són polígons de \(p\) costats i a cada vèrtex se n'hi ajunten \(q\), aleshores \(pC = 2A = qV\). Substituint a \(V - A + C = 2\): \[\frac{2A}{q} - A + \frac{2A}{p} = 2 \iff \frac1p + \frac1q = \frac12 + \frac1A > \frac12.\] Amb \(p, q \ge 3\), les úniques solucions són \((3,3), (4,3), (3,4), (5,3), (3,5)\): tetraedre, cub, octaedre, dodecaedre i icosaedre.</p>
      <h3>Sempre 12 pentàgons</h3>
      <p>Una pilota (o qualsevol poliedre) feta de \(P\) pentàgons i \(H\) hexàgons amb tres cares per vèrtex compleix \(C = P + H\), \(A = \tfrac{5P + 6H}{2}\), \(V = \tfrac{5P + 6H}{3}\). Aleshores \[V - A + C = -\frac{5P + 6H}{6} + P + H = \frac{P}{6} = 2 \implies P = 12,\] sigui quin sigui el nombre d'hexàgons. Per això els ful·lerens i les cúpules geodèsiques tenen sempre 12 pentàgons.</p>
      <h3>La característica d'Euler</h3>
      <p>El nombre \(\chi = V - A + C\) és un invariant topològic: dona el mateix per a qualsevol manera de dividir la superfície en cares. L'esfera té \(\chi = 2\), el tor \(\chi = 0\) i una superfície amb \(g\) forats \(\chi = 2 - 2g\). Dues superfícies tancades i orientables es poden deformar l'una en l'altra si i només si tenen la mateixa \(\chi\).</p>
""",
        "en": r"""
      <h3>A proof by flattening the polyhedron</h3>
      <p>Remove one face and flatten the rest onto the plane: you get a drawing of points and lines (a plane graph) with \(V\) vertices, \(E\) edges and \(F - 1\) inner regions. We need \(V - E + (F - 1) = 1\). If a region isn't a triangle, draw a diagonal: \(E\) and the number of regions both go up by 1, and the count doesn't change. Then keep removing triangles from the boundary: removing one with one edge on the boundary takes away 1 edge and 1 region; removing one with two edges on the boundary takes away 1 vertex, 2 edges and 1 region. Either way \(V - E + R\) is preserved. In the end a single triangle is left: \(3 - 3 + 1 = 1\).</p>
      <h3>Only five Platonic solids</h3>
      <p>If every face is a polygon with \(p\) sides and \(q\) meet at each vertex, then \(pF = 2E = qV\). Substituting into \(V - E + F = 2\): \[\frac{2E}{q} - E + \frac{2E}{p} = 2 \iff \frac1p + \frac1q = \frac12 + \frac1E > \frac12.\] With \(p, q \ge 3\), the only solutions are \((3,3), (4,3), (3,4), (5,3), (3,5)\): tetrahedron, cube, octahedron, dodecahedron and icosahedron.</p>
      <h3>Always 12 pentagons</h3>
      <p>A ball (or any polyhedron) made of \(P\) pentagons and \(H\) hexagons with three faces at each vertex has \(F = P + H\), \(E = \tfrac{5P + 6H}{2}\), \(V = \tfrac{5P + 6H}{3}\). Then \[V - E + F = -\frac{5P + 6H}{6} + P + H = \frac{P}{6} = 2 \implies P = 12,\] whatever the number of hexagons. That's why fullerenes and geodesic domes always have 12 pentagons.</p>
      <h3>The Euler characteristic</h3>
      <p>The number \(\chi = V - E + F\) is a topological invariant: it is the same for any way of dividing the surface into faces. The sphere has \(\chi = 2\), the torus \(\chi = 0\) and a surface with \(g\) holes \(\chi = 2 - 2g\). Two closed orientable surfaces can be deformed into each other if and only if they have the same \(\chi\).</p>
""",
    },
    "napoleon-morley": {
        "es": r"""
      <h3>Napoleón con giros</h3>
      <p>Sean \(N_a, N_b, N_c\) los centros de los equiláteros construidos hacia fuera sobre \(BC, CA, AB\). El giro de \(120^\circ\) alrededor de \(N_c\) lleva \(A\) a \(B\); el de \(120^\circ\) alrededor de \(N_a\) lleva \(B\) a \(C\), y el de \(120^\circ\) alrededor de \(N_b\) lleva \(C\) a \(A\). La composición de los tres es un giro total de \(360^\circ\), es decir, una traslación, y deja fijo el punto \(A\): es la identidad. Se puede comprobar que tres giros de \(120^\circ\) cuya composición es la identidad tienen sus centros en los vértices de un triángulo equilátero. Así que \(N_a N_b N_c\) es equilátero.</p>
      <h3>El centro y las áreas</h3>
      <p>Con números complejos, cada centro es un promedio, como \(N_c = \tfrac{A + B + X_c}{3}\), donde \(X_c\) es el tercer vértice del equilátero; al sumar los tres, los términos de los giros se cancelan y \(\tfrac{N_a + N_b + N_c}{3} = \tfrac{A + B + C}{3}\): el centro del triángulo de Napoleón es el baricentro de \(ABC\). Además, el área del de los equiláteros hacia fuera menos la del de los equiláteros hacia dentro es exactamente el área de \(ABC\).</p>
      <h3>Morley: el tamaño</h3>
      <p>Si los ángulos son \(3\alpha, 3\beta, 3\gamma\) (así \(\alpha + \beta + \gamma = 60^\circ\)) y \(R\) es el radio de la circunferencia circunscrita, el triángulo de Morley tiene lado \[\ell = 8R\,\sin\alpha\,\sin\beta\,\sin\gamma.\] La expresión es simétrica en los tres ángulos: ya sugiere que los tres lados sean iguales.</p>
      <h3>Morley al revés (la idea de Conway)</h3>
      <p>En lugar de partir de \(ABC\), John Conway empezó con un triángulo equilátero de lado 1 y le pegó seis triángulos con ángulos escogidos a propósito (con \(\alpha^+ = \alpha + 60^\circ\), etc.). Las piezas encajan y forman un triángulo semejante a \(ABC\), con sus trisectrices justo en su sitio. Como el triángulo está determinado salvo el tamaño, el de Morley de \(ABC\) tiene que ser ese equilátero, ampliado.</p>
      <h3>Por qué no hay regla y compás</h3>
      <p>Trisecar \(60^\circ\) equivale a construir \(\cos 20^\circ\), que cumple \(4x^3 - 3x = \tfrac12\) (de \(\cos 3\theta = 4\cos^3\theta - 3\cos\theta\)). Es una ecuación cúbica sin raíces racionales, y Wantzel demostró en 1837 que con regla y compás solo se construyen números que se obtienen con sumas, productos y raíces cuadradas. Una raíz de una cúbica irreducible no es de ese tipo.</p>
""",
        "ca": r"""
      <h3>Napoleó amb girs</h3>
      <p>Siguin \(N_a, N_b, N_c\) els centres dels equilàters construïts cap a fora sobre \(BC, CA, AB\). El gir de \(120^\circ\) al voltant de \(N_c\) porta \(A\) a \(B\); el de \(120^\circ\) al voltant de \(N_a\) porta \(B\) a \(C\), i el de \(120^\circ\) al voltant de \(N_b\) porta \(C\) a \(A\). La composició dels tres és un gir total de \(360^\circ\), és a dir, una translació, i deixa fix el punt \(A\): és la identitat. Es pot comprovar que tres girs de \(120^\circ\) la composició dels quals és la identitat tenen els centres als vèrtexs d'un triangle equilàter. Així que \(N_a N_b N_c\) és equilàter.</p>
      <h3>El centre i les àrees</h3>
      <p>Amb nombres complexos, cada centre és una mitjana, com \(N_c = \tfrac{A + B + X_c}{3}\), on \(X_c\) és el tercer vèrtex de l'equilàter; en sumar els tres, els termes dels girs es cancel·len i \(\tfrac{N_a + N_b + N_c}{3} = \tfrac{A + B + C}{3}\): el centre del triangle de Napoleó és el baricentre d'\(ABC\). A més, l'àrea del dels equilàters cap a fora menys la del dels equilàters cap a dins és exactament l'àrea d'\(ABC\).</p>
      <h3>Morley: la mida</h3>
      <p>Si els angles són \(3\alpha, 3\beta, 3\gamma\) (així \(\alpha + \beta + \gamma = 60^\circ\)) i \(R\) és el radi de la circumferència circumscrita, el triangle de Morley té costat \[\ell = 8R\,\sin\alpha\,\sin\beta\,\sin\gamma.\] L'expressió és simètrica en els tres angles: ja suggereix que els tres costats siguin iguals.</p>
      <h3>Morley al revés (la idea de Conway)</h3>
      <p>En lloc de partir d'\(ABC\), John Conway va començar amb un triangle equilàter de costat 1 i li va enganxar sis triangles amb angles triats a posta (amb \(\alpha^+ = \alpha + 60^\circ\), etc.). Les peces encaixen i formen un triangle semblant a \(ABC\), amb les trisectrius just al seu lloc. Com que el triangle està determinat llevat de la mida, el de Morley d'\(ABC\) ha de ser aquell equilàter, ampliat.</p>
      <h3>Per què no hi ha regle i compàs</h3>
      <p>Trisecar \(60^\circ\) equival a construir \(\cos 20^\circ\), que compleix \(4x^3 - 3x = \tfrac12\) (de \(\cos 3\theta = 4\cos^3\theta - 3\cos\theta\)). És una equació cúbica sense arrels racionals, i Wantzel va demostrar el 1837 que amb regle i compàs només es construeixen nombres que s'obtenen amb sumes, productes i arrels quadrades. Una arrel d'una cúbica irreductible no és d'aquest tipus.</p>
""",
        "en": r"""
      <h3>Napoleon with rotations</h3>
      <p>Let \(N_a, N_b, N_c\) be the centres of the equilateral triangles built outwards on \(BC, CA, AB\). The \(120^\circ\) rotation about \(N_c\) takes \(A\) to \(B\); the \(120^\circ\) rotation about \(N_a\) takes \(B\) to \(C\), and the \(120^\circ\) rotation about \(N_b\) takes \(C\) to \(A\). Composing the three gives a total turn of \(360^\circ\), that is, a translation, and it fixes \(A\): it is the identity. One can check that three \(120^\circ\) rotations whose composition is the identity have their centres at the vertices of an equilateral triangle. So \(N_a N_b N_c\) is equilateral.</p>
      <h3>The centre and the areas</h3>
      <p>With complex numbers, each centre is an average, such as \(N_c = \tfrac{A + B + X_c}{3}\), where \(X_c\) is the third vertex of the equilateral triangle; adding all three, the rotation terms cancel and \(\tfrac{N_a + N_b + N_c}{3} = \tfrac{A + B + C}{3}\): the centre of Napoleon's triangle is the centroid of \(ABC\). Moreover, the area of the outer Napoleon triangle minus that of the inner one is exactly the area of \(ABC\).</p>
      <h3>Morley: the size</h3>
      <p>If the angles are \(3\alpha, 3\beta, 3\gamma\) (so \(\alpha + \beta + \gamma = 60^\circ\)) and \(R\) is the circumradius, Morley's triangle has side \[\ell = 8R\,\sin\alpha\,\sin\beta\,\sin\gamma.\] The expression is symmetric in the three angles: already a hint that all three sides are equal.</p>
      <h3>Morley backwards (Conway's idea)</h3>
      <p>Instead of starting from \(ABC\), John Conway started with an equilateral triangle of side 1 and attached six triangles with carefully chosen angles (with \(\alpha^+ = \alpha + 60^\circ\), and so on). The pieces fit and form a triangle similar to \(ABC\), with its trisectors exactly in place. Since the triangle is determined up to size, the Morley triangle of \(ABC\) must be that equilateral triangle, scaled up.</p>
      <h3>Why ruler and compass won't do</h3>
      <p>Trisecting \(60^\circ\) amounts to constructing \(\cos 20^\circ\), which satisfies \(4x^3 - 3x = \tfrac12\) (from \(\cos 3\theta = 4\cos^3\theta - 3\cos\theta\)). It's a cubic equation with no rational roots, and Wantzel proved in 1837 that ruler and compass only construct numbers obtained with sums, products and square roots. A root of an irreducible cubic is not of that kind.</p>
""",
    },
    "recta-euler": {
        "es": r"""
      <h3>Una demostración con vectores</h3>
      <p>Pon el origen en el circuncentro \(O\), de modo que \(|A| = |B| = |C| = R\). Define el punto \(H = A + B + C\). Entonces \[(H - A)\cdot(B - C) = (B + C)\cdot(B - C) = |B|^2 - |C|^2 = 0,\] así que \(AH\) es perpendicular a \(BC\): \(H\) está en la altura desde \(A\). Igual con las otras dos: \(H\) es el ortocentro. Como el baricentro es \(G = \tfrac{A + B + C}{3}\), resulta \[H = 3G,\] es decir, \(O\), \(G\) y \(H\) están alineados, con \(OH = 3\,OG\) y por tanto \(HG = 2\,GO\).</p>
      <h3>La circunferencia de los nueve puntos</h3>
      <p>Sea \(N = \tfrac{A + B + C}{2}\), el punto medio de \(O\) y \(H\). La distancia de \(N\) al punto medio de \(BC\), \(\tfrac{B + C}{2}\), es \(\tfrac{|A|}{2} = \tfrac R2\); la distancia al punto medio de \(A\) y \(H\), \(\tfrac{2A + B + C}{2}\), es \(\tfrac{|A|}{2} = \tfrac R2\) también. Lo mismo para los otros lados y vértices, y los pies de las alturas quedan en la misma circunferencia porque ven el segmento entre esos dos puntos bajo un ángulo recto. Son nueve puntos en una circunferencia de radio \(R/2\) y centro \(N\).</p>
      <h3>Por qué el baricentro corta las medianas en 2 : 1</h3>
      <p>El punto \(\tfrac{A + B + C}{3}\) se puede escribir como \(\tfrac13 A + \tfrac23 \cdot \tfrac{B + C}{2}\): está en el segmento que une \(A\) con el punto medio de \(BC\), a dos tercios del vértice. La misma cuenta vale para las tres medianas, así que se cortan ahí.</p>
      <h3>Cuándo falla</h3>
      <p>La recta de Euler existe mientras \(O \ne G\). Si \(O = G\), entonces \(H = 3G = 3O = O\) (con el origen en \(O\), \(A + B + C = 0\)), y eso pasa solo en el triángulo equilátero.</p>
""",
        "ca": r"""
      <h3>Una demostració amb vectors</h3>
      <p>Posa l'origen al circumcentre \(O\), de manera que \(|A| = |B| = |C| = R\). Defineix el punt \(H = A + B + C\). Aleshores \[(H - A)\cdot(B - C) = (B + C)\cdot(B - C) = |B|^2 - |C|^2 = 0,\] així que \(AH\) és perpendicular a \(BC\): \(H\) és a l'altura des d'\(A\). Igual amb les altres dues: \(H\) és l'ortocentre. Com que el baricentre és \(G = \tfrac{A + B + C}{3}\), resulta \[H = 3G,\] és a dir, \(O\), \(G\) i \(H\) estan alineats, amb \(OH = 3\,OG\) i per tant \(HG = 2\,GO\).</p>
      <h3>La circumferència dels nou punts</h3>
      <p>Sigui \(N = \tfrac{A + B + C}{2}\), el punt mitjà d'\(O\) i \(H\). La distància de \(N\) al punt mitjà de \(BC\), \(\tfrac{B + C}{2}\), és \(\tfrac{|A|}{2} = \tfrac R2\); la distància al punt mitjà d'\(A\) i \(H\), \(\tfrac{2A + B + C}{2}\), és \(\tfrac{|A|}{2} = \tfrac R2\) també. El mateix per als altres costats i vèrtexs, i els peus de les altures queden a la mateixa circumferència perquè veuen el segment entre aquests dos punts sota un angle recte. Són nou punts en una circumferència de radi \(R/2\) i centre \(N\).</p>
      <h3>Per què el baricentre talla les mitjanes en 2 : 1</h3>
      <p>El punt \(\tfrac{A + B + C}{3}\) es pot escriure com \(\tfrac13 A + \tfrac23 \cdot \tfrac{B + C}{2}\): és al segment que uneix \(A\) amb el punt mitjà de \(BC\), a dos terços del vèrtex. El mateix compte val per a les tres mitjanes, així que s'hi tallen.</p>
      <h3>Quan falla</h3>
      <p>La recta d'Euler existeix mentre \(O \ne G\). Si \(O = G\), aleshores \(H = 3G = 3O = O\) (amb l'origen a \(O\), \(A + B + C = 0\)), i això només passa en el triangle equilàter.</p>
""",
        "en": r"""
      <h3>A proof with vectors</h3>
      <p>Put the origin at the circumcentre \(O\), so that \(|A| = |B| = |C| = R\). Define the point \(H = A + B + C\). Then \[(H - A)\cdot(B - C) = (B + C)\cdot(B - C) = |B|^2 - |C|^2 = 0,\] so \(AH\) is perpendicular to \(BC\): \(H\) lies on the altitude from \(A\). The same goes for the other two: \(H\) is the orthocentre. Since the centroid is \(G = \tfrac{A + B + C}{3}\), we get \[H = 3G,\] that is, \(O\), \(G\) and \(H\) are collinear, with \(OH = 3\,OG\) and therefore \(HG = 2\,GO\).</p>
      <h3>The nine-point circle</h3>
      <p>Let \(N = \tfrac{A + B + C}{2}\), the midpoint of \(O\) and \(H\). The distance from \(N\) to the midpoint of \(BC\), \(\tfrac{B + C}{2}\), is \(\tfrac{|A|}{2} = \tfrac R2\); the distance to the midpoint of \(A\) and \(H\), \(\tfrac{2A + B + C}{2}\), is also \(\tfrac{|A|}{2} = \tfrac R2\). The same holds for the other sides and vertices, and the feet of the altitudes lie on the same circle because they see the segment between those two points at a right angle. That's nine points on a circle of radius \(R/2\) centred at \(N\).</p>
      <h3>Why the centroid divides the medians 2 : 1</h3>
      <p>The point \(\tfrac{A + B + C}{3}\) can be written as \(\tfrac13 A + \tfrac23 \cdot \tfrac{B + C}{2}\): it lies on the segment from \(A\) to the midpoint of \(BC\), two thirds of the way from the vertex. The same calculation works for all three medians, so they meet there.</p>
      <h3>When it fails</h3>
      <p>The Euler line exists as long as \(O \ne G\). If \(O = G\), then \(H = 3G = 3O = O\) (with the origin at \(O\), \(A + B + C = 0\)), and that only happens in the equilateral triangle.</p>
""",
    },
    "galeria-arte": {
        "es": r"""
      <h3>Paso 1: todo polígono se triangula</h3>
      <p>Un polígono simple de \(n\) vértices se puede dividir en \(n - 2\) triángulos con diagonales que no se cruzan. La suma de sus ángulos lo confirma: \((n - 2)\cdot180^\circ\). Una forma de verlo es el teorema de las orejas (Meisters, 1975): todo polígono con \(n \ge 4\) tiene al menos dos «orejas», vértices cuyo triángulo con sus dos vecinos queda dentro del polígono. Cortando una oreja queda un polígono de \(n - 1\) vértices.</p>
      <h3>Paso 2: tres colores bastan</h3>
      <p>Por inducción: corta una oreja, colorea el polígono que queda y devuelve la oreja. Su vértice nuevo solo toca dos vértices, que tienen colores distintos, así que se le da el tercero. Cada triángulo queda con un vértice de cada color.</p>
      <h3>Paso 3: el palomar</h3>
      <p>Si los \(n\) vértices se reparten en tres colores, \(n = n_1 + n_2 + n_3\), el más pequeño cumple \(\min n_i \le \tfrac n3\), y como es entero, \(\le \lfloor n/3\rfloor\). Un vigilante en cada vértice de ese color está en una esquina de cada triángulo, y un triángulo es convexo: desde una esquina se ve entero. Todo el museo queda vigilado.</p>
      <h3>La cota es la mejor posible</h3>
      <p>El peine de \(k\) dientes tiene \(n = 3k\) paredes, y las puntas de los dientes no se ven desde ningún punto que vea la punta de otro diente: hacen falta \(k = n/3\) vigilantes.</p>
      <h3>Variantes</h3>
      <p>Si todas las paredes forman ángulos rectos, bastan \(\lfloor n/4\rfloor\) (Kahn, Klawe y Kleitman, 1983). Con agujeros (columnas dentro del museo) el problema cambia. Y encontrar el número mínimo de vigilantes de un museo concreto es un problema muy difícil para los ordenadores (es NP-difícil): la fórmula da una cota que sirve siempre, no el mínimo.</p>
""",
        "ca": r"""
      <h3>Pas 1: tot polígon es triangula</h3>
      <p>Un polígon simple de \(n\) vèrtexs es pot dividir en \(n - 2\) triangles amb diagonals que no es creuen. La suma dels seus angles ho confirma: \((n - 2)\cdot180^\circ\). Una manera de veure-ho és el teorema de les orelles (Meisters, 1975): tot polígon amb \(n \ge 4\) té almenys dues «orelles», vèrtexs el triangle dels quals amb els dos veïns queda dins del polígon. Tallant una orella queda un polígon de \(n - 1\) vèrtexs.</p>
      <h3>Pas 2: tres colors n'hi ha prou</h3>
      <p>Per inducció: talla una orella, acoloreix el polígon que queda i torna-hi l'orella. El seu vèrtex nou només toca dos vèrtexs, que tenen colors diferents, així que se li dona el tercer. Cada triangle queda amb un vèrtex de cada color.</p>
      <h3>Pas 3: el colomar</h3>
      <p>Si els \(n\) vèrtexs es reparteixen en tres colors, \(n = n_1 + n_2 + n_3\), el més petit compleix \(\min n_i \le \tfrac n3\), i com que és enter, \(\le \lfloor n/3\rfloor\). Un vigilant a cada vèrtex d'aquest color és a una cantonada de cada triangle, i un triangle és convex: des d'una cantonada es veu sencer. Tot el museu queda vigilat.</p>
      <h3>La fita és la millor possible</h3>
      <p>La pinta de \(k\) dents té \(n = 3k\) parets, i les puntes de les dents no es veuen des de cap punt que vegi la punta d'una altra dent: calen \(k = n/3\) vigilants.</p>
      <h3>Variants</h3>
      <p>Si totes les parets formen angles rectes, n'hi ha prou amb \(\lfloor n/4\rfloor\) (Kahn, Klawe i Kleitman, 1983). Amb forats (columnes dins del museu) el problema canvia. I trobar el nombre mínim de vigilants d'un museu concret és un problema molt difícil per als ordinadors (és NP-difícil): la fórmula dona una fita que serveix sempre, no el mínim.</p>
""",
        "en": r"""
      <h3>Step 1: every polygon can be triangulated</h3>
      <p>A simple polygon with \(n\) vertices can be divided into \(n - 2\) triangles by non-crossing diagonals. The angle sum confirms it: \((n - 2)\cdot180^\circ\). One way to see it is the two ears theorem (Meisters, 1975): every polygon with \(n \ge 4\) has at least two «ears», vertices whose triangle with their two neighbours lies inside the polygon. Cutting off an ear leaves a polygon with \(n - 1\) vertices.</p>
      <h3>Step 2: three colours are enough</h3>
      <p>By induction: cut off an ear, colour the polygon that remains and put the ear back. Its new vertex only touches two vertices, which have different colours, so it gets the third. Every triangle ends up with one vertex of each colour.</p>
      <h3>Step 3: the pigeonhole</h3>
      <p>If the \(n\) vertices are shared among three colours, \(n = n_1 + n_2 + n_3\), the smallest satisfies \(\min n_i \le \tfrac n3\), and being a whole number, \(\le \lfloor n/3\rfloor\). A guard at every vertex of that colour stands at a corner of every triangle, and a triangle is convex: from a corner you see all of it. The whole museum is guarded.</p>
      <h3>The bound is the best possible</h3>
      <p>The comb with \(k\) teeth has \(n = 3k\) walls, and no point sees the tips of two different teeth: \(k = n/3\) guards are needed.</p>
      <h3>Variations</h3>
      <p>If all the walls meet at right angles, \(\lfloor n/4\rfloor\) are enough (Kahn, Klawe and Kleitman, 1983). With holes (pillars inside the museum) the problem changes. And finding the minimum number of guards for a particular museum is very hard for computers (it is NP-hard): the formula gives a bound that always works, not the minimum.</p>
""",
    },
    "sumas-sin-palabras": {
        "es": r"""
      <h3>Impares: el dibujo y la inducción</h3>
      <p>El dibujo dice que el cuadrado de lado \(n + 1\) es el de lado \(n\) más una L de \(2n + 1\) bolitas. Eso es justo el paso de inducción: si \(1 + 3 + \dots + (2n - 1) = n^2\), entonces \[1 + 3 + \dots + (2n - 1) + (2n + 1) = n^2 + 2n + 1 = (n + 1)^2.\] Como para \(n = 1\) es cierto (\(1 = 1^2\)), lo es para todo \(n\).</p>
      <h3>La escalera de Gauss</h3>
      <p>Escribe la suma dos veces, una al derecho y otra al revés, y suma columna a columna: \[\begin{aligned} S &= 1 + 2 + \dots + n\\ S &= n + (n - 1) + \dots + 1\\ 2S &= (n + 1) + (n + 1) + \dots + (n + 1) = n(n + 1).\end{aligned}\] Son las dos escaleras que forman el rectángulo. Los números \(T_n = \tfrac{n(n + 1)}{2}\) se llaman triangulares: 1, 3, 6, 10, 15…</p>
      <h3>Los cubos de Nicómaco</h3>
      <p>El cuadrado de lado \(T_n\) se descompone en L (gnomones): el que va de \(T_{k-1}\) a \(T_k\) tiene área \[T_k^2 - T_{k-1}^2 = (T_k - T_{k-1})(T_k + T_{k-1}) = k \cdot k^2 = k^3,\] porque \(T_k - T_{k-1} = k\) y \(T_k + T_{k-1} = k^2\). Sumando todas las L: \(1^3 + 2^3 + \dots + n^3 = T_n^2 = \left(\tfrac{n(n + 1)}{2}\right)^2\).</p>
      <h3>Las mitades: serie geométrica</h3>
      <p>Si \(S_n = \tfrac12 + \tfrac14 + \dots + \tfrac1{2^n}\), entonces \(S_n - \tfrac12 S_n = \tfrac12 - \tfrac1{2^{n+1}}\), así que \(S_n = 1 - \tfrac1{2^n}\), que tiende a 1. En general, para \(|r| < 1\), \[a + ar + ar^2 + \dots = \frac{a}{1 - r}.\] Es lo que deshace la paradoja de Zenón: infinitos tramos cada vez más cortos se recorren en un tiempo finito.</p>
""",
        "ca": r"""
      <h3>Senars: el dibuix i la inducció</h3>
      <p>El dibuix diu que el quadrat de costat \(n + 1\) és el de costat \(n\) més una L de \(2n + 1\) boletes. Això és just el pas d'inducció: si \(1 + 3 + \dots + (2n - 1) = n^2\), aleshores \[1 + 3 + \dots + (2n - 1) + (2n + 1) = n^2 + 2n + 1 = (n + 1)^2.\] Com que per a \(n = 1\) és cert (\(1 = 1^2\)), ho és per a tot \(n\).</p>
      <h3>L'escala de Gauss</h3>
      <p>Escriu la suma dues vegades, una del dret i una del revés, i suma columna a columna: \[\begin{aligned} S &= 1 + 2 + \dots + n\\ S &= n + (n - 1) + \dots + 1\\ 2S &= (n + 1) + (n + 1) + \dots + (n + 1) = n(n + 1).\end{aligned}\] Són les dues escales que formen el rectangle. Els nombres \(T_n = \tfrac{n(n + 1)}{2}\) es diuen triangulars: 1, 3, 6, 10, 15…</p>
      <h3>Els cubs de Nicòmac</h3>
      <p>El quadrat de costat \(T_n\) es descompon en L (gnòmons): el que va de \(T_{k-1}\) a \(T_k\) té àrea \[T_k^2 - T_{k-1}^2 = (T_k - T_{k-1})(T_k + T_{k-1}) = k \cdot k^2 = k^3,\] perquè \(T_k - T_{k-1} = k\) i \(T_k + T_{k-1} = k^2\). Sumant totes les L: \(1^3 + 2^3 + \dots + n^3 = T_n^2 = \left(\tfrac{n(n + 1)}{2}\right)^2\).</p>
      <h3>Les meitats: sèrie geomètrica</h3>
      <p>Si \(S_n = \tfrac12 + \tfrac14 + \dots + \tfrac1{2^n}\), aleshores \(S_n - \tfrac12 S_n = \tfrac12 - \tfrac1{2^{n+1}}\), així que \(S_n = 1 - \tfrac1{2^n}\), que tendeix a 1. En general, per a \(|r| < 1\), \[a + ar + ar^2 + \dots = \frac{a}{1 - r}.\] És el que desfà la paradoxa de Zenó: infinits trams cada vegada més curts es recorren en un temps finit.</p>
""",
        "en": r"""
      <h3>Odd numbers: the picture and induction</h3>
      <p>The picture says that the square of side \(n + 1\) is the square of side \(n\) plus an L of \(2n + 1\) dots. That is exactly the induction step: if \(1 + 3 + \dots + (2n - 1) = n^2\), then \[1 + 3 + \dots + (2n - 1) + (2n + 1) = n^2 + 2n + 1 = (n + 1)^2.\] Since it holds for \(n = 1\) (\(1 = 1^2\)), it holds for every \(n\).</p>
      <h3>Gauss's staircase</h3>
      <p>Write the sum twice, forwards and backwards, and add column by column: \[\begin{aligned} S &= 1 + 2 + \dots + n\\ S &= n + (n - 1) + \dots + 1\\ 2S &= (n + 1) + (n + 1) + \dots + (n + 1) = n(n + 1).\end{aligned}\] These are the two staircases that make the rectangle. The numbers \(T_n = \tfrac{n(n + 1)}{2}\) are called triangular numbers: 1, 3, 6, 10, 15…</p>
      <h3>Nicomachus's cubes</h3>
      <p>The square of side \(T_n\) splits into L shapes (gnomons): the one from \(T_{k-1}\) to \(T_k\) has area \[T_k^2 - T_{k-1}^2 = (T_k - T_{k-1})(T_k + T_{k-1}) = k \cdot k^2 = k^3,\] because \(T_k - T_{k-1} = k\) and \(T_k + T_{k-1} = k^2\). Adding all the Ls: \(1^3 + 2^3 + \dots + n^3 = T_n^2 = \left(\tfrac{n(n + 1)}{2}\right)^2\).</p>
      <h3>Halves: the geometric series</h3>
      <p>If \(S_n = \tfrac12 + \tfrac14 + \dots + \tfrac1{2^n}\), then \(S_n - \tfrac12 S_n = \tfrac12 - \tfrac1{2^{n+1}}\), so \(S_n = 1 - \tfrac1{2^n}\), which tends to 1. In general, for \(|r| < 1\), \[a + ar + ar^2 + \dots = \frac{a}{1 - r}.\] This is what resolves Zeno's paradox: infinitely many ever-shorter stretches are covered in a finite time.</p>
""",
    },
    "hotel-hilbert": {
        "es": r"""
      <h3>Mismo tamaño = biyección</h3>
      <p>Dos conjuntos tienen el mismo cardinal si se pueden emparejar uno a uno sin que sobre nadie: una biyección. Con conjuntos finitos es contar. Con infinitos pasan cosas raras: \(n \mapsto 2n\) empareja los naturales con los pares, aunque los pares sean «una parte». Un conjunto es infinito precisamente cuando se puede emparejar con una parte suya (Dedekind).</p>
      <h3>Infinitos autobuses</h3>
      <p>El hotel usa la numeración por diagonales de Cantor. Si el huésped \(n\) del autobús \(b\) (los que ya estaban son el autobús 0) va a la habitación \[f(b, n) = \frac{(b + n - 1)(b + n)}{2} + b + 1,\] cada pareja \((b, n)\) recibe una habitación distinta y no queda ninguna vacía: se recorre la tabla de autobuses y asientos por diagonales, \(b + n = 1, 2, 3, \dots\). Así \(\mathbb N \times \mathbb N\) tiene el mismo cardinal que \(\mathbb N\), y por eso las fracciones \(\tfrac pq\) también son numerables.</p>
      <h3>La diagonal de Cantor</h3>
      <p>Supón una lista de todos los decimales de \((0, 1)\): \(x_1, x_2, x_3, \dots\), con \(x_n = 0{,}d_{n1}d_{n2}d_{n3}\dots\). Construye \(y = 0{,}e_1e_2e_3\dots\) con \(e_n = 4\) si \(d_{nn} = 5\) y \(e_n = 5\) si no. Entonces \(y \ne x_n\) para todo \(n\), porque difieren en la cifra \(n\)-ésima (y como \(y\) no tiene ni ceros ni nueves, no hay dos escrituras del mismo número). La lista no estaba completa: \((0, 1)\) no es numerable.</p>
      <h3>Una escalera de infinitos</h3>
      <p>El mismo argumento demuestra que ningún conjunto \(X\) se puede emparejar con el conjunto de todos sus subconjuntos \(\mathcal P(X)\) (teorema de Cantor): dada \(f\colon X \to \mathcal P(X)\), el conjunto \(D = \{x : x \notin f(x)\}\) no es \(f(x)\) para ningún \(x\). Así \(|\mathbb N| < |\mathcal P(\mathbb N)| < |\mathcal P(\mathcal P(\mathbb N))| < \cdots\): no hay un infinito más grande que todos. Si hay algún tamaño entre \(|\mathbb N|\) y el de los decimales es la hipótesis del continuo, y Gödel (1940) y Cohen (1963) demostraron que con los axiomas habituales no se puede ni probar ni refutar.</p>
""",
        "ca": r"""
      <h3>Mateixa mida = bijecció</h3>
      <p>Dos conjunts tenen el mateix cardinal si es poden aparellar u a u sense que en sobri cap: una bijecció. Amb conjunts finits és comptar. Amb infinits passen coses estranyes: \(n \mapsto 2n\) aparella els naturals amb els parells, tot i que els parells són «una part». Un conjunt és infinit precisament quan es pot aparellar amb una part seva (Dedekind).</p>
      <h3>Infinits autobusos</h3>
      <p>L'hotel fa servir la numeració per diagonals de Cantor. Si l'hoste \(n\) de l'autobús \(b\) (els que ja hi eren són l'autobús 0) va a l'habitació \[f(b, n) = \frac{(b + n - 1)(b + n)}{2} + b + 1,\] cada parella \((b, n)\) rep una habitació diferent i no en queda cap de buida: es recorre la taula d'autobusos i seients per diagonals, \(b + n = 1, 2, 3, \dots\). Així \(\mathbb N \times \mathbb N\) té el mateix cardinal que \(\mathbb N\), i per això les fraccions \(\tfrac pq\) també són numerables.</p>
      <h3>La diagonal de Cantor</h3>
      <p>Suposa una llista de tots els decimals de \((0, 1)\): \(x_1, x_2, x_3, \dots\), amb \(x_n = 0{,}d_{n1}d_{n2}d_{n3}\dots\). Construeix \(y = 0{,}e_1e_2e_3\dots\) amb \(e_n = 4\) si \(d_{nn} = 5\) i \(e_n = 5\) si no. Aleshores \(y \ne x_n\) per a tot \(n\), perquè difereixen a la xifra \(n\)-èsima (i com que \(y\) no té ni zeros ni nous, no hi ha dues escriptures del mateix nombre). La llista no era completa: \((0, 1)\) no és numerable.</p>
      <h3>Una escala d'infinits</h3>
      <p>El mateix argument demostra que cap conjunt \(X\) no es pot aparellar amb el conjunt de tots els seus subconjunts \(\mathcal P(X)\) (teorema de Cantor): donada \(f\colon X \to \mathcal P(X)\), el conjunt \(D = \{x : x \notin f(x)\}\) no és \(f(x)\) per a cap \(x\). Així \(|\mathbb N| < |\mathcal P(\mathbb N)| < |\mathcal P(\mathcal P(\mathbb N))| < \cdots\): no hi ha un infinit més gran que tots. Si hi ha alguna mida entre \(|\mathbb N|\) i la dels decimals és la hipòtesi del continu, i Gödel (1940) i Cohen (1963) van demostrar que amb els axiomes habituals no es pot ni provar ni refutar.</p>
""",
        "en": r"""
      <h3>Same size = bijection</h3>
      <p>Two sets have the same cardinality if they can be paired off one to one with nobody left over: a bijection. For finite sets that's counting. For infinite ones strange things happen: \(n \mapsto 2n\) pairs the natural numbers with the even numbers, even though the evens are «a part». A set is infinite precisely when it can be paired with a part of itself (Dedekind).</p>
      <h3>Infinitely many buses</h3>
      <p>The hotel uses Cantor's diagonal numbering. If guest \(n\) of bus \(b\) (those already there are bus 0) goes to room \[f(b, n) = \frac{(b + n - 1)(b + n)}{2} + b + 1,\] each pair \((b, n)\) gets a different room and none is left empty: the table of buses and seats is run through along diagonals, \(b + n = 1, 2, 3, \dots\). So \(\mathbb N \times \mathbb N\) has the same cardinality as \(\mathbb N\), and that's why the fractions \(\tfrac pq\) are countable too.</p>
      <h3>Cantor's diagonal</h3>
      <p>Suppose there is a list of all the decimals in \((0, 1)\): \(x_1, x_2, x_3, \dots\), with \(x_n = 0.d_{n1}d_{n2}d_{n3}\dots\). Build \(y = 0.e_1e_2e_3\dots\) with \(e_n = 4\) if \(d_{nn} = 5\) and \(e_n = 5\) otherwise. Then \(y \ne x_n\) for every \(n\), because they differ at digit \(n\) (and since \(y\) has no zeros or nines, there are no two ways of writing the same number). The list wasn't complete: \((0, 1)\) is uncountable.</p>
      <h3>A ladder of infinities</h3>
      <p>The same argument shows that no set \(X\) can be paired with the set of all its subsets \(\mathcal P(X)\) (Cantor's theorem): given \(f\colon X \to \mathcal P(X)\), the set \(D = \{x : x \notin f(x)\}\) is not \(f(x)\) for any \(x\). So \(|\mathbb N| < |\mathcal P(\mathbb N)| < |\mathcal P(\mathcal P(\mathbb N))| < \cdots\): there is no largest infinity. Whether there is a size between \(|\mathbb N|\) and that of the decimals is the continuum hypothesis, and Gödel (1940) and Cohen (1963) proved that the usual axioms can neither prove nor refute it.</p>
""",
    },
}

MES = {'pitagoras': [('Teorema de Pitágoras (Wikipedia)', 'https://es.wikipedia.org/wiki/Teorema_de_Pit%C3%A1goras', 'es'), ('Terna pitagórica (Wikipedia)', 'https://es.wikipedia.org/wiki/Terna_pitag%C3%B3rica', 'es'), ('Teorema de Pitàgores (Viquipèdia)', 'https://ca.wikipedia.org/wiki/Teorema_de_Pit%C3%A0gores', 'ca'), ('Pythagorean theorem (Wikipedia)', 'https://en.wikipedia.org/wiki/Pythagorean_theorem', 'en')], 'infinitos-primos': [('Teorema de Euclides (Wikipedia)', 'https://es.wikipedia.org/wiki/Segundo_teorema_de_Euclides', 'es'), ('Espiral de Ulam (Wikipedia)', 'https://es.wikipedia.org/wiki/Espiral_de_Ulam', 'es'), ("Teorema d'Euclides (Viquipèdia)", "https://ca.wikipedia.org/wiki/Teorema_d'Euclides", 'ca'), ('Funció de recompte de nombres primers (Viquipèdia)', 'https://ca.wikipedia.org/wiki/Funci%C3%B3_de_recompte_de_nombres_primers', 'ca'), ('Ulam spiral (Wikipedia)', 'https://en.wikipedia.org/wiki/Ulam_spiral', 'en')], 'formula-euler': [('Teorema de Euler para poliedros (Wikipedia)', 'https://es.wikipedia.org/wiki/Teorema_de_Euler_para_poliedros', 'es'), ('Característica de Euler (Wikipedia)', 'https://es.wikipedia.org/wiki/Caracter%C3%ADstica_de_Euler', 'es'), ("Característica d'Euler (Viquipèdia)", "https://ca.wikipedia.org/wiki/Caracter%C3%ADstica_d'Euler", 'ca'), ('Euler characteristic (Wikipedia)', 'https://en.wikipedia.org/wiki/Euler_characteristic', 'en')], 'napoleon-morley': [('Teorema de Napoleón (Wikipedia)', 'https://es.wikipedia.org/wiki/Teorema_de_Napole%C3%B3n', 'es'), ('Teorema de Morley (Wikipedia)', 'https://es.wikipedia.org/wiki/Teorema_de_Morley', 'es'), ('Teorema de Napoleó (Viquipèdia)', 'https://ca.wikipedia.org/wiki/Teorema_de_Napole%C3%B3', 'ca'), ("Morley's trisector theorem (Wikipedia)", 'https://en.wikipedia.org/wiki/Morley%27s_trisector_theorem', 'en')], 'recta-euler': [('Recta de Euler (Wikipedia)', 'https://es.wikipedia.org/wiki/Recta_de_Euler', 'es'), ("Recta d'Euler (Viquipèdia)", "https://ca.wikipedia.org/wiki/Recta_d'Euler", 'ca'), ('Circumferència dels nou punts (Viquipèdia)', 'https://ca.wikipedia.org/wiki/Circumfer%C3%A8ncia_dels_nou_punts', 'ca'), ('Nine-point circle (Wikipedia)', 'https://en.wikipedia.org/wiki/Nine-point_circle', 'en')], 'galeria-arte': [('Problema de la galería de arte (Wikipedia)', 'https://es.wikipedia.org/wiki/Problema_de_la_galer%C3%ADa_de_arte', 'es'), ('Problema del guarda del museu (Viquipèdia)', 'https://ca.wikipedia.org/wiki/Problema_del_guarda_del_museu', 'ca'), ('Art gallery problem (Wikipedia)', 'https://en.wikipedia.org/wiki/Art_gallery_problem', 'en')], 'sumas-sin-palabras': [('Número triangular (Wikipedia)', 'https://es.wikipedia.org/wiki/N%C3%BAmero_triangular', 'es'), ('Demostracions visuals (Viquipèdia)', 'https://ca.wikipedia.org/wiki/Demostracions_visuals', 'ca'), ('Nombre triangular (Viquipèdia)', 'https://ca.wikipedia.org/wiki/Nombre_triangular', 'ca'), ('Proof without words (Wikipedia)', 'https://en.wikipedia.org/wiki/Proof_without_words', 'en')], 'hotel-hilbert': [('El hotel infinito de Hilbert (Wikipedia)', 'https://es.wikipedia.org/wiki/El_hotel_infinito_de_Hilbert', 'es'), ('Hipótesis del continuo (Wikipedia)', 'https://es.wikipedia.org/wiki/Hip%C3%B3tesis_del_continuo', 'es'), ('Diagonalització de Cantor (Viquipèdia)', 'https://ca.wikipedia.org/wiki/Diagonalitzaci%C3%B3_de_Cantor', 'ca'), ("Hilbert's paradox of the Grand Hotel (Wikipedia)", 'https://en.wikipedia.org/wiki/Hilbert%27s_paradox_of_the_Grand_Hotel', 'en')]}

CLASSE = {}
