"""Guia comuna (jocs_guia.py) de la secció «Geometria i formes», primera part: Reuleaux,
rodes quadrades, braquistòcrona, sòlids platònics, hipercub, Lissajous, Penrose i
bombolles de sabó."""

GUIA = {
    "reuleaux": {
        "es": {
            "que": "Un triángulo con los lados curvos que rueda como una rueda: una tabla apoyada encima no sube ni baja. También hay pentágonos y heptágonos de este tipo, y una broca que hace agujeros casi cuadrados.",
            "descobriras": "Que el círculo no es la única figura de anchura constante, y qué tienen en común todas ellas.",
            "mates": "Arcos de circunferencia, longitud de arco y perímetro, áreas, triángulo equilátero.",
            "nivell": "Desde 2.º de ESO; las áreas, desde 4.º · 10 minutos",
            "reptes": [
                ("Pon el triángulo a rodar. ¿Sube o baja la tabla? ¿Y el centro del triángulo?",
                 "La tabla va siempre a la misma altura, porque la anchura entre dos rectas paralelas que lo tocan es siempre el lado del triángulo. El centro sí sube y baja (la línea naranja): por eso no sirve como rueda con eje, pero sí como rodillo."),
                ("Si el triángulo equilátero tiene lado w, ¿cuánto mide el perímetro del triángulo de Reuleaux?",
                 "Son tres arcos de 60° con radio w: cada uno mide w · π/3, y los tres, π · w. Lo mismo que un círculo de diámetro w. Es el teorema de Barbier: todas las figuras de anchura w tienen perímetro π · w."),
                ("¿Tiene más área o menos que el círculo de la misma anchura?",
                 "Menos: (π − √3)/2 · w² ≈ 0,705 w², frente a π/4 · w² ≈ 0,785 w² del círculo. De todas las figuras de anchura constante, el triángulo de Reuleaux es la de menor área (teorema de Blaschke-Lebesgue)."),
            ],
            "vida": ["Las monedas de 20 y 50 peniques británicas son heptágonos de Reuleaux: las máquinas miden su anchura en cualquier posición. También hay tapas de alcantarilla y lápices con esta forma.",
                     "El motor rotativo Wankel, que montaban algunos coches deportivos, usa un rotor de forma parecida que gira dentro de una cámara."],
        },
        "ca": {
            "que": "Un triangle amb els costats corbats que roda com una roda: una taula recolzada a sobre no puja ni baixa. També hi ha pentàgons i heptàgons d'aquest tipus, i una broca que fa forats gairebé quadrats.",
            "descobriras": "Que el cercle no és l'única figura d'amplada constant, i què tenen en comú totes elles.",
            "mates": "Arcs de circumferència, longitud d'arc i perímetre, àrees, triangle equilàter.",
            "nivell": "Des de 2n d'ESO; les àrees, des de 4t · 10 minuts",
            "reptes": [
                ("Posa el triangle a rodar. Puja o baixa la taula? I el centre del triangle?",
                 "La taula va sempre a la mateixa alçada, perquè l'amplada entre dues rectes paral·leles que el toquen és sempre el costat del triangle. El centre sí que puja i baixa (la línia taronja): per això no serveix com a roda amb eix, però sí com a corró."),
                ("Si el triangle equilàter té costat w, quant mesura el perímetre del triangle de Reuleaux?",
                 "Són tres arcs de 60° amb radi w: cadascun mesura w · π/3, i tots tres, π · w. El mateix que un cercle de diàmetre w. És el teorema de Barbier: totes les figures d'amplada w tenen perímetre π · w."),
                ("Té més àrea o menys que el cercle de la mateixa amplada?",
                 "Menys: (π − √3)/2 · w² ≈ 0,705 w², davant de π/4 · w² ≈ 0,785 w² del cercle. De totes les figures d'amplada constant, el triangle de Reuleaux és la de menor àrea (teorema de Blaschke-Lebesgue)."),
            ],
            "vida": ["Les monedes de 20 i 50 penics britàniques són heptàgons de Reuleaux: les màquines en mesuren l'amplada en qualsevol posició. També hi ha tapes de clavegueram i llapis amb aquesta forma.",
                     "El motor rotatiu Wankel, que muntaven alguns cotxes esportius, fa servir un rotor de forma semblant que gira dins d'una cambra."],
        },
        "en": {
            "que": "A triangle with curved sides that rolls like a wheel: a board resting on top neither rises nor falls. There are also pentagons and heptagons like this, and a drill that makes almost square holes.",
            "descobriras": "That the circle isn't the only shape of constant width, and what they all have in common.",
            "mates": "Circular arcs, arc length and perimeter, areas, the equilateral triangle.",
            "nivell": "From 2nd ESO; the areas, from 4th ESO · 10 minutes",
            "reptes": [
                ("Set the triangle rolling. Does the board go up or down? And the centre of the triangle?",
                 "The board stays at the same height, because the width between two parallel lines touching it is always the side of the triangle. The centre does go up and down (the orange line): that's why it won't work as a wheel on an axle, but it does as a roller."),
                ("If the equilateral triangle has side w, how long is the perimeter of the Reuleaux triangle?",
                 "It's three 60° arcs of radius w: each is w · π/3 long, so all three make π · w. The same as a circle of diameter w. That's Barbier's theorem: every shape of width w has perimeter π · w."),
                ("Does it have more or less area than the circle of the same width?",
                 "Less: (π − √3)/2 · w² ≈ 0.705 w², against π/4 · w² ≈ 0.785 w² for the circle. Of all shapes of constant width, the Reuleaux triangle has the smallest area (the Blaschke-Lebesgue theorem)."),
            ],
            "vida": ["British 20p and 50p coins are Reuleaux heptagons: machines can measure their width in any position. There are also manhole covers and pencils with this shape.",
                     "The Wankel rotary engine, fitted to some sports cars, uses a rotor of a similar shape turning inside a chamber."],
        },
    },
    "ruedas-cuadradas": {
        "es": {
            "que": "Una rueda cuadrada que rueda suave, sin dar botes, sobre un camino hecho de jorobas. También funciona con pentágonos y hexágonos, cada uno con su camino.",
            "descobriras": "Que la rueda y el camino van juntos: para cada forma de rueda hay un camino que la hace rodar con el eje plano, y en el caso de los polígonos ese camino está hecho de catenarias.",
            "mates": "Rodar sin deslizar, longitud de arco, la catenaria (coseno hiperbólico), ángulos de polígonos regulares.",
            "nivell": "Desde 3.º de ESO; la deducción, desde BTL · 10 minutos",
            "reptes": [
                ("Quita el camino y mira el eje de la rueda cuadrada sobre suelo plano. ¿Cuánto sube y baja?",
                 "Si el cuadrado tiene el centro a 1 de cada lado, el eje va de altura 1 (apoyado en un lado) a √2 ≈ 1,41 (apoyado en una esquina): sube y baja unos 0,41, casi la mitad del radio interior."),
                ("Cada joroba del camino mide lo mismo que un lado del cuadrado. Si el lado mide 2, ¿cuánto mide la joroba en horizontal?",
                 "La catenaria y = −cosh x mide 2 · sinh(x₀) entre −x₀ y x₀. Igualando a 2, sinh(x₀) = 1 y x₀ = ln(1 + √2) ≈ 0,88. Cada joroba ocupa unos 1,76 en horizontal, menos que el lado, porque la curva sube y baja."),
                ("Prueba con 4, 5 y 6 lados. ¿Cómo cambian las jorobas? ¿Por qué con un triángulo no funciona?",
                 "Cuantos más lados, más bajas y cortas son las jorobas: la rueda se parece más a un círculo y el camino, a un suelo plano. Con un triángulo, el ángulo entre dos jorobas seguidas es más cerrado que la esquina de la rueda y esta choca con el camino antes de llegar al valle."),
            ],
            "vida": ["Hay bicicletas y triciclos de ruedas cuadradas en museos de ciencia y de matemáticas. Son la prueba más divertida de que una rueda no tiene por qué ser redonda si el suelo acompaña.",
                     "Diseñar a la vez una pieza y la superficie sobre la que se mueve es lo que se hace con las levas y los engranajes de perfil especial de las máquinas."],
        },
        "ca": {
            "que": "Una roda quadrada que roda suau, sense fer bots, sobre un camí fet de geps. També funciona amb pentàgons i hexàgons, cadascun amb el seu camí.",
            "descobriras": "Que la roda i el camí van junts: per a cada forma de roda hi ha un camí que la fa rodar amb l'eix pla, i en el cas dels polígons aquest camí està fet de catenàries.",
            "mates": "Rodar sense lliscar, longitud d'arc, la catenària (cosinus hiperbòlic), angles de polígons regulars.",
            "nivell": "Des de 3r d'ESO; la deducció, des de BTL · 10 minuts",
            "reptes": [
                ("Treu el camí i mira l'eix de la roda quadrada sobre terra pla. Quant puja i baixa?",
                 "Si el quadrat té el centre a 1 de cada costat, l'eix va d'alçada 1 (recolzat en un costat) a √2 ≈ 1,41 (recolzat en una cantonada): puja i baixa uns 0,41, gairebé la meitat del radi interior."),
                ("Cada gep del camí mesura el mateix que un costat del quadrat. Si el costat mesura 2, quant mesura el gep en horitzontal?",
                 "La catenària y = −cosh x mesura 2 · sinh(x₀) entre −x₀ i x₀. Igualant a 2, sinh(x₀) = 1 i x₀ = ln(1 + √2) ≈ 0,88. Cada gep ocupa uns 1,76 en horitzontal, menys que el costat, perquè la corba puja i baixa."),
                ("Prova amb 4, 5 i 6 costats. Com canvien els geps? Per què amb un triangle no funciona?",
                 "Com més costats, més baixos i curts són els geps: la roda s'assembla més a un cercle i el camí, a un terra pla. Amb un triangle, l'angle entre dos geps seguits és més tancat que la cantonada de la roda i aquesta xoca amb el camí abans d'arribar a la vall."),
            ],
            "vida": ["Hi ha bicicletes i tricicles de rodes quadrades en museus de ciència i de matemàtiques. Són la prova més divertida que una roda no ha de ser rodona si el terra hi acompanya.",
                     "Dissenyar alhora una peça i la superfície sobre la qual es mou és el que es fa amb les lleves i els engranatges de perfil especial de les màquines."],
        },
        "en": {
            "que": "A square wheel that rolls smoothly, without bumping, along a road made of humps. It also works with pentagons and hexagons, each with its own road.",
            "descobriras": "That wheel and road go together: for each wheel shape there's a road that keeps its axle level, and for polygons that road is made of catenaries.",
            "mates": "Rolling without slipping, arc length, the catenary (hyperbolic cosine), angles of regular polygons.",
            "nivell": "From 3rd ESO; the derivation, from BTL · 10 minutes",
            "reptes": [
                ("Remove the road and watch the square wheel's axle on flat ground. How much does it rise and fall?",
                 "If the square's centre is 1 from each side, the axle goes from height 1 (resting on a side) to √2 ≈ 1.41 (resting on a corner): it rises and falls about 0.41, almost half the inner radius."),
                ("Each hump of the road is as long as a side of the square. If the side is 2, how wide is the hump horizontally?",
                 "The catenary y = −cosh x has length 2 · sinh(x₀) between −x₀ and x₀. Setting it equal to 2, sinh(x₀) = 1 and x₀ = ln(1 + √2) ≈ 0.88. Each hump spans about 1.76 horizontally, less than the side, because the curve goes up and down."),
                ("Try 4, 5 and 6 sides. How do the humps change? Why doesn't it work with a triangle?",
                 "The more sides, the lower and shorter the humps: the wheel looks more like a circle and the road more like flat ground. With a triangle, the angle between two consecutive humps is sharper than the wheel's corner, so the wheel hits the road before reaching the dip."),
            ],
            "vida": ["Science and maths museums have bicycles and tricycles with square wheels. They're the most fun proof that a wheel needn't be round if the ground plays along.",
                     "Designing a part together with the surface it moves on is what engineers do with cams and specially shaped gears."],
        },
    },
    "braquistocrona": {
        "es": {
            "que": "Una carrera de bolas que bajan de A a B por distintas rampas, solo con la gravedad y sin rozamiento. ¿Cuál llega antes? Puedes dibujar tu propia curva y probar la tautócrona.",
            "descobriras": "Que el camino más corto (la recta) no es el más rápido, y que la curva ganadora, la cicloide, tiene otra propiedad sorprendente.",
            "mates": "Velocidad y energía (v = √(2gh)), la cicloide, optimización, cálculo de variaciones.",
            "nivell": "Desde 4.º de ESO; la deducción, desde BTL · 10 minutos",
            "reptes": [
                ("Pulsa «Carrera». ¿Qué curva gana? ¿En qué orden llegan las demás?",
                 "Gana la cicloide. La recta, aunque es el camino más corto, llega más tarde: la bola acelera poco al principio porque la pendiente es suave. Las curvas que bajan muy en vertical ganan velocidad pronto, pero recorren demasiado camino."),
                ("Dibuja una curva que baje todavía más deprisa al principio que la cicloide. ¿Ganas?",
                 "No: ninguna curva gana a la cicloide. Bajar más al principio da velocidad, pero alarga el recorrido. La cicloide es justo el equilibrio entre ir rápido y no dar vueltas."),
                ("En «Tautócrona», suelta bolas desde distintas alturas de la cicloide. ¿Cuál llega antes al fondo?",
                 "Llegan todas a la vez, en π · √(a/g) ≈ 1,0 s para a = 1 m. La que sale de más arriba recorre más camino, pero también va más rápida, y las dos cosas se compensan exactamente."),
            ],
            "vida": ["Algunos toboganes de parques acuáticos y rampas de skate siguen perfiles parecidos a la cicloide para ganar velocidad pronto.",
                     "Este reto de 1696 dio origen al cálculo de variaciones, la herramienta con la que hoy se calculan trayectorias de cohetes, formas de alas y, en física, casi todas las leyes del movimiento."],
        },
        "ca": {
            "que": "Una cursa de boles que baixen d'A a B per rampes diferents, només amb la gravetat i sense fregament. Quina arriba abans? Pots dibuixar la teva corba i provar la tautòcrona.",
            "descobriras": "Que el camí més curt (la recta) no és el més ràpid, i que la corba guanyadora, la cicloide, té una altra propietat sorprenent.",
            "mates": "Velocitat i energia (v = √(2gh)), la cicloide, optimització, càlcul de variacions.",
            "nivell": "Des de 4t d'ESO; la deducció, des de BTL · 10 minuts",
            "reptes": [
                ("Prem «Cursa». Quina corba guanya? En quin ordre arriben les altres?",
                 "Guanya la cicloide. La recta, tot i ser el camí més curt, arriba més tard: la bola accelera poc al principi perquè el pendent és suau. Les corbes que baixen molt en vertical guanyen velocitat aviat, però recorren massa camí."),
                ("Dibuixa una corba que baixi encara més de pressa al principi que la cicloide. Guanyes?",
                 "No: cap corba no guanya la cicloide. Baixar més al principi dona velocitat, però allarga el recorregut. La cicloide és just l'equilibri entre anar ràpid i no fer marrades."),
                ("A «Tautòcrona», deixa anar boles des de diferents alçades de la cicloide. Quina arriba abans al fons?",
                 "Arriben totes alhora, en π · √(a/g) ≈ 1,0 s per a a = 1 m. La que surt de més amunt recorre més camí, però també va més ràpida, i totes dues coses es compensen exactament."),
            ],
            "vida": ["Alguns tobogans de parcs aquàtics i rampes d'skate segueixen perfils semblants a la cicloide per guanyar velocitat aviat.",
                     "Aquest repte de 1696 va donar origen al càlcul de variacions, l'eina amb què avui es calculen trajectòries de coets, formes d'ales i, en física, gairebé totes les lleis del moviment."],
        },
        "en": {
            "que": "A race between balls rolling from A to B down different ramps, under gravity alone and without friction. Which arrives first? You can draw your own curve and try the tautochrone.",
            "descobriras": "That the shortest path (the straight line) isn't the fastest, and that the winning curve, the cycloid, has another surprising property.",
            "mates": "Speed and energy (v = √(2gh)), the cycloid, optimisation, calculus of variations.",
            "nivell": "From 4th ESO; the derivation, from BTL · 10 minutes",
            "reptes": [
                ("Press «Race». Which curve wins? In what order do the others arrive?",
                 "The cycloid wins. The straight line, although it's the shortest path, arrives later: the ball accelerates little at first because the slope is gentle. Curves that drop almost vertically gain speed early but travel too far."),
                ("Draw a curve that drops even faster at the start than the cycloid. Do you win?",
                 "No: no curve beats the cycloid. Dropping more at first gives speed but lengthens the path. The cycloid is exactly the balance between going fast and not going the long way round."),
                ("In «Tautochrone», release balls from different heights on the cycloid. Which reaches the bottom first?",
                 "They all arrive together, in π · √(a/g) ≈ 1.0 s for a = 1 m. The one starting higher travels further, but also goes faster, and the two effects cancel exactly."),
            ],
            "vida": ["Some water-park slides and skate ramps follow profiles close to a cycloid to gain speed early.",
                     "This 1696 challenge gave rise to the calculus of variations, the tool used today to work out rocket trajectories, wing shapes and, in physics, almost every law of motion."],
        },
    },
    "solidos-platonicos": {
        "es": {
            "que": "Los cinco poliedros regulares: todas las caras son el mismo polígono regular y en cada vértice se juntan las mismas. Se pueden girar, ver su dual y probar cuántos polígonos caben alrededor de un vértice.",
            "descobriras": "Por qué hay exactamente cinco y ni uno más, y la relación que cumplen sus vértices, aristas y caras.",
            "mates": "Ángulos de polígonos regulares, la fórmula de Euler V − A + C = 2, poliedros duales, desigualdades.",
            "nivell": "Desde 1.º de ESO; la clasificación, desde 3.º · 15 minutos",
            "reptes": [
                ("Para cada sólido, cuenta vértices, aristas y caras. ¿Qué da V − A + C?",
                 "Tetraedro 4 − 6 + 4, cubo 8 − 12 + 6, octaedro 6 − 12 + 8, dodecaedro 20 − 30 + 12, icosaedro 12 − 30 + 20. Siempre 2: es la fórmula de Euler."),
                ("En «¿Cuántos caben en un vértice?», junta 6 triángulos, 4 cuadrados o 3 hexágonos. ¿Qué pasa?",
                 "Suman exactamente 360° y quedan planos: no se puede cerrar un poliedro, se forma un mosaico. Para tener una esquina hace falta que la suma sea menor que 360°."),
                ("Mira el dual del cubo. ¿Qué pasa con el número de vértices y de caras?",
                 "Se intercambian: el cubo tiene 8 vértices y 6 caras, y su dual, el octaedro, 6 vértices y 8 caras. Las aristas no cambian (12). Lo mismo pasa entre el dodecaedro y el icosaedro (20 y 12)."),
            ],
            "vida": ["Muchos virus tienen la cápsula en forma de icosaedro, los dados de rol usan los cinco sólidos y la sal de mesa cristaliza en cubos.",
                     "Los arquitectos y diseñadores los usan para cúpulas y estructuras ligeras, y los químicos, para describir moléculas como el metano (un tetraedro)."],
        },
        "ca": {
            "que": "Els cinc poliedres regulars: totes les cares són el mateix polígon regular i a cada vèrtex se n'ajunten les mateixes. Es poden girar, veure'n el dual i provar quants polígons hi caben al voltant d'un vèrtex.",
            "descobriras": "Per què n'hi ha exactament cinc i ni un més, i la relació que compleixen els seus vèrtexs, arestes i cares.",
            "mates": "Angles de polígons regulars, la fórmula d'Euler V − A + C = 2, poliedres duals, desigualtats.",
            "nivell": "Des de 1r d'ESO; la classificació, des de 3r · 15 minuts",
            "reptes": [
                ("Per a cada sòlid, compta vèrtexs, arestes i cares. Què dona V − A + C?",
                 "Tetràedre 4 − 6 + 4, cub 8 − 12 + 6, octàedre 6 − 12 + 8, dodecàedre 20 − 30 + 12, icosàedre 12 − 30 + 20. Sempre 2: és la fórmula d'Euler."),
                ("A «Quants n'hi caben en un vèrtex?», ajunta 6 triangles, 4 quadrats o 3 hexàgons. Què passa?",
                 "Sumen exactament 360° i queden plans: no es pot tancar un poliedre, es forma un mosaic. Per tenir una cantonada cal que la suma sigui menor que 360°."),
                ("Mira el dual del cub. Què passa amb el nombre de vèrtexs i de cares?",
                 "S'intercanvien: el cub té 8 vèrtexs i 6 cares, i el seu dual, l'octàedre, 6 vèrtexs i 8 cares. Les arestes no canvien (12). El mateix passa entre el dodecàedre i l'icosàedre (20 i 12)."),
            ],
            "vida": ["Molts virus tenen la càpsida en forma d'icosàedre, els daus de rol fan servir els cinc sòlids i la sal de taula cristal·litza en cubs.",
                     "Els arquitectes i dissenyadors els fan servir per a cúpules i estructures lleugeres, i els químics, per descriure molècules com el metà (un tetràedre)."],
        },
        "en": {
            "que": "The five regular polyhedra: every face is the same regular polygon and the same number meet at each vertex. You can turn them, see their duals and test how many polygons fit around a vertex.",
            "descobriras": "Why there are exactly five and no more, and the relation their vertices, edges and faces satisfy.",
            "mates": "Angles of regular polygons, Euler's formula V − E + F = 2, dual polyhedra, inequalities.",
            "nivell": "From 1st ESO; the classification, from 3rd ESO · 15 minutes",
            "reptes": [
                ("For each solid, count the vertices, edges and faces. What is V − E + F?",
                 "Tetrahedron 4 − 6 + 4, cube 8 − 12 + 6, octahedron 6 − 12 + 8, dodecahedron 20 − 30 + 12, icosahedron 12 − 30 + 20. Always 2: that's Euler's formula."),
                ("In «How many fit at a vertex?», put together 6 triangles, 4 squares or 3 hexagons. What happens?",
                 "They add up to exactly 360° and lie flat: you can't close a polyhedron, you get a tiling. To make a corner the total must be less than 360°."),
                ("Look at the dual of the cube. What happens to the number of vertices and faces?",
                 "They swap: the cube has 8 vertices and 6 faces, and its dual, the octahedron, 6 vertices and 8 faces. The edges stay the same (12). The same happens between the dodecahedron and the icosahedron (20 and 12)."),
            ],
            "vida": ["Many viruses have an icosahedral shell, role-playing dice use all five solids and table salt crystallises in cubes.",
                     "Architects and designers use them for domes and lightweight structures, and chemists to describe molecules such as methane (a tetrahedron)."],
        },
    },
    "hipercubo": {
        "es": {
            "que": "Del punto al segmento, del segmento al cuadrado, del cuadrado al cubo… y del cubo al hipercubo de cuatro dimensiones. Se ve su sombra en tres dimensiones y cómo gira en la cuarta.",
            "descobriras": "Cómo se construye una figura de una dimensión más duplicando la anterior, y cómo contar sus vértices, aristas y caras sin verla.",
            "mates": "Potencias de 2, números combinatorios, proyecciones, patrones y generalización.",
            "nivell": "Desde 2.º de ESO; las fórmulas, desde 4.º · 10 minutos",
            "reptes": [
                ("Cuenta vértices y aristas en dimensiones 1, 2, 3 y 4. ¿Ves el patrón?",
                 "Vértices: 2, 4, 8, 16 (se duplican). Aristas: 1, 4, 12, 32. Al duplicar la figura se duplican las aristas y se añade una por cada vértice que se une con su copia: 2 · 12 + 8 = 32."),
                ("¿Cuántos cuadrados tiene el teseracto? ¿Y cuántos cubos?",
                 "24 cuadrados y 8 cubos. Con la fórmula C(n, k) · 2ⁿ⁻ᵏ: cuadrados C(4, 2) · 2² = 6 · 4 = 24 y cubos C(4, 3) · 2 = 8. El cubo «de dentro» y el «de fuera» son dos de los 8."),
                ("Calcula vértices − aristas + cuadrados − cubos para el teseracto.",
                 "16 − 32 + 24 − 8 = 0. Para el cubo, 8 − 12 + 6 = 2. La suma alterna (característica de Euler) del borde de un hipercubo vale 2 en dimensión impar y 0 en dimensión par."),
            ],
            "vida": ["Los datos de muchas variables (edad, nota, horas de estudio…) viven en espacios de muchas dimensiones, y la estadística y la inteligencia artificial trabajan en ellos todos los días.",
                     "Los vértices del hipercubo de dimensión n son las cadenas de n bits: dos vértices están unidos si se diferencian en un solo bit. Algunos superordenadores conectaban sus procesadores así."],
        },
        "ca": {
            "que": "Del punt al segment, del segment al quadrat, del quadrat al cub… i del cub a l'hipercub de quatre dimensions. Se'n veu l'ombra en tres dimensions i com gira en la quarta.",
            "descobriras": "Com es construeix una figura d'una dimensió més duplicant l'anterior, i com comptar-ne els vèrtexs, arestes i cares sense veure-la.",
            "mates": "Potències de 2, nombres combinatoris, projeccions, patrons i generalització.",
            "nivell": "Des de 2n d'ESO; les fórmules, des de 4t · 10 minuts",
            "reptes": [
                ("Compta vèrtexs i arestes en dimensions 1, 2, 3 i 4. Veus el patró?",
                 "Vèrtexs: 2, 4, 8, 16 (es dupliquen). Arestes: 1, 4, 12, 32. En duplicar la figura es dupliquen les arestes i se n'afegeix una per cada vèrtex que s'uneix amb la seva còpia: 2 · 12 + 8 = 32."),
                ("Quants quadrats té el teseracte? I quants cubs?",
                 "24 quadrats i 8 cubs. Amb la fórmula C(n, k) · 2ⁿ⁻ᵏ: quadrats C(4, 2) · 2² = 6 · 4 = 24 i cubs C(4, 3) · 2 = 8. El cub «de dins» i el «de fora» són dos dels 8."),
                ("Calcula vèrtexs − arestes + quadrats − cubs per al teseracte.",
                 "16 − 32 + 24 − 8 = 0. Per al cub, 8 − 12 + 6 = 2. La suma alterna (característica d'Euler) de la vora d'un hipercub val 2 en dimensió senar i 0 en dimensió parella."),
            ],
            "vida": ["Les dades de moltes variables (edat, nota, hores d'estudi…) viuen en espais de moltes dimensions, i l'estadística i la intel·ligència artificial hi treballen cada dia.",
                     "Els vèrtexs de l'hipercub de dimensió n són les cadenes de n bits: dos vèrtexs estan units si es diferencien en un sol bit. Alguns superordinadors connectaven així els seus processadors."],
        },
        "en": {
            "que": "From point to segment, from segment to square, from square to cube… and from cube to the four-dimensional hypercube. You see its shadow in three dimensions and how it turns in the fourth.",
            "descobriras": "How a shape one dimension higher is built by doubling the previous one, and how to count its vertices, edges and faces without seeing it.",
            "mates": "Powers of 2, binomial coefficients, projections, patterns and generalisation.",
            "nivell": "From 2nd ESO; the formulas, from 4th ESO · 10 minutes",
            "reptes": [
                ("Count vertices and edges in dimensions 1, 2, 3 and 4. Can you see the pattern?",
                 "Vertices: 2, 4, 8, 16 (they double). Edges: 1, 4, 12, 32. Doubling the shape doubles the edges and adds one for each vertex joined to its copy: 2 · 12 + 8 = 32."),
                ("How many squares does the tesseract have? And how many cubes?",
                 "24 squares and 8 cubes. With the formula C(n, k) · 2ⁿ⁻ᵏ: squares C(4, 2) · 2² = 6 · 4 = 24 and cubes C(4, 3) · 2 = 8. The «inner» and «outer» cubes are two of the 8."),
                ("Work out vertices − edges + squares − cubes for the tesseract.",
                 "16 − 32 + 24 − 8 = 0. For the cube, 8 − 12 + 6 = 2. The alternating sum (Euler characteristic) of a hypercube's boundary is 2 in odd dimensions and 0 in even ones."),
            ],
            "vida": ["Data with many variables (age, marks, hours of study…) live in spaces of many dimensions, and statistics and artificial intelligence work in them every day.",
                     "The vertices of the n-dimensional hypercube are the strings of n bits: two vertices are joined if they differ in a single bit. Some supercomputers connected their processors this way."],
        },
    },
    "lissajous": {
        "es": {
            "que": "Dos curvas que se dibujan solas al mover unos controles: las de Lissajous, que salen de juntar dos oscilaciones, y las del espirógrafo, que dibuja un lápiz en una rueda que gira dentro de un anillo.",
            "descobriras": "Que la forma de la curva depende de una proporción entre dos números, y cuándo se cierra el dibujo.",
            "mates": "Funciones seno y coseno, ecuaciones paramétricas, fracciones irreducibles, máximo común divisor.",
            "nivell": "Espirógrafo desde 1.º de ESO; Lissajous, desde 4.º · 10 minutos",
            "reptes": [
                ("En Lissajous, deja a = 3 y b = 2. ¿Cuántas veces toca la curva el borde derecho? ¿Y el de arriba?",
                 "Toca el borde derecho 3 veces y el de arriba 2: x llega a su máximo a veces en cada vuelta y y, b veces. Contando contactos se lee la proporción a : b de cualquier figura."),
                ("Pon a = 2 y b = 4. ¿En qué se parece a a = 1 y b = 2?",
                 "Es la misma figura, porque 2 : 4 = 1 : 2. La forma solo depende de la fracción simplificada (y del desfase). Con 1 : 2 y desfase 0 sale un ocho; con desfase 90°, una parábola."),
                ("En el espirógrafo, pon anillo 96 y rueda 36. ¿Cuántas puntas tendrá el dibujo? ¿Y con rueda 35?",
                 "m.c.d.(96, 36) = 12: 96/12 = 8 puntas, y se cierra tras 36/12 = 3 vueltas de la rueda. Con 35, m.c.d. = 1: 96 puntas y 35 vueltas. Por eso los números primos entre sí dan dibujos tan densos."),
            ],
            "vida": ["Los técnicos de sonido y de electrónica usan las figuras de Lissajous en el osciloscopio para comparar dos señales: si la figura está quieta, las frecuencias son proporcionales.",
                     "El logotipo de la televisión pública australiana (ABC) es una curva de Lissajous, y muchos diseños de encajes y guilloches de billetes son curvas de espirógrafo."],
        },
        "ca": {
            "que": "Dues corbes que es dibuixen soles quan mous uns controls: les de Lissajous, que surten de juntar dues oscil·lacions, i les de l'espirògraf, que dibuixa un llapis en una roda que gira dins d'un anell.",
            "descobriras": "Que la forma de la corba depèn d'una proporció entre dos nombres, i quan es tanca el dibuix.",
            "mates": "Funcions sinus i cosinus, equacions paramètriques, fraccions irreductibles, màxim comú divisor.",
            "nivell": "Espirògraf des de 1r d'ESO; Lissajous, des de 4t · 10 minuts",
            "reptes": [
                ("A Lissajous, deixa a = 3 i b = 2. Quantes vegades toca la corba la vora dreta? I la de dalt?",
                 "Toca la vora dreta 3 vegades i la de dalt 2: x arriba al màxim a vegades a cada volta i y, b vegades. Comptant contactes es llegeix la proporció a : b de qualsevol figura."),
                ("Posa a = 2 i b = 4. En què s'assembla a a = 1 i b = 2?",
                 "És la mateixa figura, perquè 2 : 4 = 1 : 2. La forma només depèn de la fracció simplificada (i del desfasament). Amb 1 : 2 i desfasament 0 surt un vuit; amb desfasament de 90°, una paràbola."),
                ("A l'espirògraf, posa anell 96 i roda 36. Quantes puntes tindrà el dibuix? I amb roda 35?",
                 "m.c.d.(96, 36) = 12: 96/12 = 8 puntes, i es tanca després de 36/12 = 3 voltes de la roda. Amb 35, m.c.d. = 1: 96 puntes i 35 voltes. Per això els nombres primers entre si donen dibuixos tan densos."),
            ],
            "vida": ["Els tècnics de so i d'electrònica fan servir les figures de Lissajous a l'oscil·loscopi per comparar dos senyals: si la figura està quieta, les freqüències són proporcionals.",
                     "El logotip de la televisió pública australiana (ABC) és una corba de Lissajous, i molts dissenys de puntes i de guilloixats de bitllets són corbes d'espirògraf."],
        },
        "en": {
            "que": "Two kinds of curve that draw themselves as you move some sliders: Lissajous curves, made by combining two oscillations, and spirograph curves, drawn by a pen in a wheel turning inside a ring.",
            "descobriras": "That the curve's shape depends on a ratio between two numbers, and when the drawing closes up.",
            "mates": "Sine and cosine functions, parametric equations, fractions in lowest terms, greatest common divisor.",
            "nivell": "Spirograph from 1st ESO; Lissajous, from 4th ESO · 10 minutes",
            "reptes": [
                ("In Lissajous, leave a = 3 and b = 2. How many times does the curve touch the right edge? And the top?",
                 "It touches the right edge 3 times and the top twice: x reaches its maximum a times per cycle and y, b times. Counting contacts lets you read off the ratio a : b of any figure."),
                ("Set a = 2 and b = 4. How is it like a = 1 and b = 2?",
                 "It's the same figure, because 2 : 4 = 1 : 2. The shape only depends on the fraction in lowest terms (and the phase). With 1 : 2 and phase 0 you get a figure of eight; with a 90° phase, a parabola."),
                ("In the spirograph, set ring 96 and wheel 36. How many points will the drawing have? And with wheel 35?",
                 "GCD(96, 36) = 12: 96/12 = 8 points, closing after 36/12 = 3 turns of the wheel. With 35, GCD = 1: 96 points and 35 turns. That's why coprime numbers give such dense drawings."),
            ],
            "vida": ["Sound and electronics engineers use Lissajous figures on an oscilloscope to compare two signals: if the figure stands still, the frequencies are in proportion.",
                     "The logo of the Australian Broadcasting Corporation (ABC) is a Lissajous curve, and many lace patterns and banknote guilloches are spirograph curves."],
        },
    },
    "penrose": {
        "es": {
            "que": "Un mosaico de dos tipos de rombo que cubre el plano entero sin repetirse nunca. Se construye dividiendo triángulos en otros más pequeños una y otra vez.",
            "descobriras": "Que se puede llenar el plano de forma ordenada sin que haya un patrón que se repita, y qué pinta ahí el número áureo.",
            "mates": "Ángulos y polígonos, simetría de orden 5, el número áureo, sucesión de Fibonacci, procesos iterativos.",
            "nivell": "Desde 2.º de ESO; el número áureo, desde 3.º · 10 minutos",
            "reptes": [
                ("Mira los ángulos de los dos rombos. ¿Cuánto miden? ¿Qué número aparece en todos?",
                 "El grueso tiene ángulos de 72° y 108°, y el fino, de 36° y 144°. Todos son múltiplos de 36° = 180°/5: es la geometría del pentágono y de la estrella de cinco puntas."),
                ("Busca un punto donde se junten cinco rombos iguales. ¿Cuánto suman sus ángulos?",
                 "Cinco rombos gruesos por su ángulo de 72°: 5 · 72° = 360°. Esas estrellas de cinco son la marca del mosaico. Un mosaico periódico nunca puede tener simetría de orden 5."),
                ("Ve subiendo las iteraciones. ¿Qué pasa con la proporción de rombos gruesos frente a finos?",
                 "Se acerca a φ ≈ 1,618: en cada paso, los números de piezas siguen una regla tipo Fibonacci, y el cociente de dos Fibonacci seguidos tiende al número áureo. Como φ es irracional, el mosaico no puede ser periódico."),
            ],
            "vida": ["En 1982 Dan Shechtman encontró cristales metálicos con simetría de orden 5, imposibles según la cristalografía de entonces. Eran cuasicristales, la versión real de este mosaico, y le valieron el Nobel de Química de 2011.",
                     "Hay suelos, fachadas y patios con este mosaico, y diseños parecidos en la decoración islámica medieval, como en el santuario Darb-i Imam de Isfahán (1453)."],
        },
        "ca": {
            "que": "Un mosaic de dos tipus de rombe que cobreix tot el pla sense repetir-se mai. Es construeix dividint triangles en altres de més petits una vegada i una altra.",
            "descobriras": "Que es pot omplir el pla de manera ordenada sense que hi hagi un patró que es repeteixi, i què hi pinta el nombre auri.",
            "mates": "Angles i polígons, simetria d'ordre 5, el nombre auri, successió de Fibonacci, processos iteratius.",
            "nivell": "Des de 2n d'ESO; el nombre auri, des de 3r · 10 minuts",
            "reptes": [
                ("Mira els angles dels dos rombes. Quant mesuren? Quin nombre apareix en tots?",
                 "El gruixut té angles de 72° i 108°, i el prim, de 36° i 144°. Tots són múltiples de 36° = 180°/5: és la geometria del pentàgon i de l'estrella de cinc puntes."),
                ("Busca un punt on s'ajuntin cinc rombes iguals. Quant sumen els seus angles?",
                 "Cinc rombes gruixuts pel seu angle de 72°: 5 · 72° = 360°. Aquestes estrelles de cinc són la marca del mosaic. Un mosaic periòdic no pot tenir mai simetria d'ordre 5."),
                ("Ves pujant les iteracions. Què passa amb la proporció de rombes gruixuts davant dels prims?",
                 "S'acosta a φ ≈ 1,618: a cada pas, els nombres de peces segueixen una regla tipus Fibonacci, i el quocient de dos Fibonacci seguits tendeix al nombre auri. Com que φ és irracional, el mosaic no pot ser periòdic."),
            ],
            "vida": ["El 1982 Dan Shechtman va trobar cristalls metàl·lics amb simetria d'ordre 5, impossibles segons la cristal·lografia d'aleshores. Eren quasicristalls, la versió real d'aquest mosaic, i li van valer el Nobel de Química del 2011.",
                     "Hi ha terres, façanes i patis amb aquest mosaic, i dissenys semblants a la decoració islàmica medieval, com al santuari Darb-i Imam d'Isfahan (1453)."],
        },
        "en": {
            "que": "A tiling with two kinds of rhombus that covers the whole plane without ever repeating. It's built by dividing triangles into smaller ones over and over.",
            "descobriras": "That the plane can be filled in an orderly way without any repeating pattern, and what the golden ratio has to do with it.",
            "mates": "Angles and polygons, five-fold symmetry, the golden ratio, the Fibonacci sequence, iterative processes.",
            "nivell": "From 2nd ESO; the golden ratio, from 3rd ESO · 10 minutes",
            "reptes": [
                ("Look at the angles of the two rhombuses. What are they? Which number appears in all of them?",
                 "The thick one has angles of 72° and 108°, and the thin one, 36° and 144°. All are multiples of 36° = 180°/5: it's the geometry of the pentagon and the five-pointed star."),
                ("Find a point where five identical rhombuses meet. What do their angles add up to?",
                 "Five thick rhombuses at their 72° angle: 5 · 72° = 360°. These five-fold stars are the tiling's trademark. A periodic tiling can never have five-fold symmetry."),
                ("Keep raising the iterations. What happens to the ratio of thick to thin rhombuses?",
                 "It approaches φ ≈ 1.618: at each step the numbers of pieces follow a Fibonacci-like rule, and the ratio of consecutive Fibonacci numbers tends to the golden ratio. Since φ is irrational, the tiling can't be periodic."),
            ],
            "vida": ["In 1982 Dan Shechtman found metal crystals with five-fold symmetry, impossible according to the crystallography of the time. They were quasicrystals, the real-world version of this tiling, and earned him the 2011 Nobel Prize in Chemistry.",
                     "There are floors, façades and courtyards with this tiling, and similar designs in medieval Islamic decoration, such as the Darb-i Imam shrine in Isfahan (1453)."],
        },
    },
    "superficies-minimas": {
        "es": {
            "que": "Películas de jabón en armazones de alambre, pompas que se juntan, una película que une pueblos por el camino más corto y otra estirada entre dos aros. Todas buscan la menor superficie posible.",
            "descobriras": "Que el jabón resuelve problemas de optimización sin calcular nada, y las reglas de ángulos que cumplen siempre las películas.",
            "mates": "Área mínima, ángulos de 120° y 109,5°, el camino más corto (puntos de Steiner), presión y curvatura.",
            "nivell": "Desde 1.º de ESO; las leyes, desde 4.º · 20 minutos (mejor con jabón de verdad)",
            "reptes": [
                ("En el armazón del tetraedro, ¿cuántas películas hay y dónde se juntan?",
                 "Seis películas triangulares que se juntan de tres en tres en cuatro líneas, y las cuatro líneas en el centro. El ángulo entre dos líneas es de unos 109,5° (arccos(−1/3)), el mismo que el de los enlaces de la molécula de metano."),
                ("Junta dos pompas de tamaños distintos. ¿Hacia dónde se curva la pared que comparten?",
                 "Hacia la grande: la pequeña tiene más presión dentro. Si las dos son iguales, la pared es plana. Las tres películas siempre se encuentran a 120°."),
                ("Con 4 pueblos en un cuadrado de lado 1, ¿cuánto mide el camino de jabón? Compáralo con las dos diagonales.",
                 "1 + √3 ≈ 2,73, con dos puntos nuevos donde se juntan tres caminos a 120°. Las dos diagonales miden 2√2 ≈ 2,83: el jabón ahorra un 3,4 %."),
            ],
            "vida": ["El estadio acuático de los Juegos Olímpicos de Pekín (2008) tiene una fachada inspirada en la espuma de jabón, y Frei Otto diseñó las cubiertas del estadio olímpico de Múnich (1972) con maquetas de películas de jabón.",
                     "Las redes de carreteras, de cables y de tuberías buscan el mismo «árbol de Steiner» que dibuja el jabón."],
        },
        "ca": {
            "que": "Pel·lícules de sabó en armadures de filferro, bombolles que s'ajunten, una pel·lícula que uneix pobles pel camí més curt i una altra estirada entre dues anelles. Totes busquen la menor superfície possible.",
            "descobriras": "Que el sabó resol problemes d'optimització sense calcular res, i les regles d'angles que compleixen sempre les pel·lícules.",
            "mates": "Àrea mínima, angles de 120° i 109,5°, el camí més curt (punts de Steiner), pressió i curvatura.",
            "nivell": "Des de 1r d'ESO; les lleis, des de 4t · 20 minuts (millor amb sabó de debò)",
            "reptes": [
                ("A l'armadura del tetràedre, quantes pel·lícules hi ha i on s'ajunten?",
                 "Sis pel·lícules triangulars que s'ajunten de tres en tres en quatre línies, i les quatre línies al centre. L'angle entre dues línies és d'uns 109,5° (arccos(−1/3)), el mateix que el dels enllaços de la molècula de metà."),
                ("Ajunta dues bombolles de mides diferents. Cap a on es corba la paret que comparteixen?",
                 "Cap a la gran: la petita té més pressió a dins. Si totes dues són iguals, la paret és plana. Les tres pel·lícules sempre es troben a 120°."),
                ("Amb 4 pobles en un quadrat de costat 1, quant mesura el camí de sabó? Compara'l amb les dues diagonals.",
                 "1 + √3 ≈ 2,73, amb dos punts nous on s'ajunten tres camins a 120°. Les dues diagonals mesuren 2√2 ≈ 2,83: el sabó estalvia un 3,4 %."),
            ],
            "vida": ["L'estadi aquàtic dels Jocs Olímpics de Pequín (2008) té una façana inspirada en l'escuma de sabó, i Frei Otto va dissenyar les cobertes de l'estadi olímpic de Munic (1972) amb maquetes de pel·lícules de sabó.",
                     "Les xarxes de carreteres, de cables i de canonades busquen el mateix «arbre de Steiner» que dibuixa el sabó."],
        },
        "en": {
            "que": "Soap films on wire frames, bubbles that join, a film that links towns by the shortest route and another stretched between two rings. They all seek the smallest possible surface.",
            "descobriras": "That soap solves optimisation problems without calculating anything, and the angle rules soap films always obey.",
            "mates": "Minimal area, angles of 120° and 109.5°, the shortest network (Steiner points), pressure and curvature.",
            "nivell": "From 1st ESO; the laws, from 4th ESO · 20 minutes (better with real soap)",
            "reptes": [
                ("On the tetrahedron frame, how many films are there and where do they meet?",
                 "Six triangular films meeting three at a time along four lines, and the four lines at the centre. The angle between two lines is about 109.5° (arccos(−1/3)), the same as the bond angle in a methane molecule."),
                ("Join two bubbles of different sizes. Which way does their shared wall curve?",
                 "Towards the larger one: the smaller has more pressure inside. If both are equal, the wall is flat. The three films always meet at 120°."),
                ("With 4 towns at the corners of a unit square, how long is the soap network? Compare it with the two diagonals.",
                 "1 + √3 ≈ 2.73, with two new points where three paths meet at 120°. The two diagonals are 2√2 ≈ 2.83: soap saves 3.4 %."),
            ],
            "vida": ["The aquatics centre of the Beijing Olympics (2008) has a façade inspired by soap foam, and Frei Otto designed the roofs of Munich's Olympic stadium (1972) using soap-film models.",
                     "Road, cable and pipe networks look for the same «Steiner tree» that the soap draws."],
        },
    },
}

FONS = {
    "reuleaux": {
        "es": r"""
      <h3>Anchura constante</h3>
      <p>La <em>anchura</em> de una figura convexa en una dirección es la distancia entre las dos rectas paralelas perpendiculares a esa dirección que la tocan. En el triángulo de Reuleaux, una de las rectas toca siempre un vértice y la otra el arco opuesto, que tiene su centro en ese vértice: la distancia es el radio, \(w\), en cualquier dirección.</p>
      <h3>Perímetro y área</h3>
      <p>Tres arcos de \(60^\circ = \pi/3\) y radio \(w\): perímetro \(3\cdot\frac{\pi}{3}w = \pi w\). El área es el triángulo equilátero más tres segmentos circulares: \[A = \frac{\sqrt3}{4}w^2 + 3\left(\frac{\pi}{6}w^2 - \frac{\sqrt3}{4}w^2\right) = \frac{\pi - \sqrt3}{2}\,w^2 \approx 0{,}705\,w^2.\]</p>
      <h3>Barbier y Blaschke-Lebesgue</h3>
      <p>Barbier (1860): toda figura de anchura constante \(w\) tiene perímetro \(\pi w\). Una idea de la prueba: el perímetro de una figura convexa es \(\int_0^{\pi} b(\theta)\,d\theta\), donde \(b(\theta)\) es su anchura en la dirección \(\theta\) (fórmula de Cauchy); si \(b\) es constante, sale \(\pi w\). Blaschke y Lebesgue demostraron que, con anchura fija, el área mínima es la del triángulo de Reuleaux; la máxima es la del círculo, por la desigualdad isoperimétrica.</p>
      <h3>La broca</h3>
      <p>Si el triángulo gira dentro de un cuadrado de lado \(w\) tocando los cuatro lados, su centro describe una curva cerrada formada por cuatro arcos de elipse. El agujero resultante cubre aproximadamente el 98,77 % del cuadrado: solo quedan sin taladrar unas esquinas ligeramente redondeadas.</p>
""",
        "ca": r"""
      <h3>Amplada constant</h3>
      <p>L'<em>amplada</em> d'una figura convexa en una direcció és la distància entre les dues rectes paral·leles perpendiculars a aquella direcció que la toquen. Al triangle de Reuleaux, una de les rectes toca sempre un vèrtex i l'altra l'arc oposat, que té el centre en aquell vèrtex: la distància és el radi, \(w\), en qualsevol direcció.</p>
      <h3>Perímetre i àrea</h3>
      <p>Tres arcs de \(60^\circ = \pi/3\) i radi \(w\): perímetre \(3\cdot\frac{\pi}{3}w = \pi w\). L'àrea és el triangle equilàter més tres segments circulars: \[A = \frac{\sqrt3}{4}w^2 + 3\left(\frac{\pi}{6}w^2 - \frac{\sqrt3}{4}w^2\right) = \frac{\pi - \sqrt3}{2}\,w^2 \approx 0{,}705\,w^2.\]</p>
      <h3>Barbier i Blaschke-Lebesgue</h3>
      <p>Barbier (1860): tota figura d'amplada constant \(w\) té perímetre \(\pi w\). Una idea de la prova: el perímetre d'una figura convexa és \(\int_0^{\pi} b(\theta)\,d\theta\), on \(b(\theta)\) és la seva amplada en la direcció \(\theta\) (fórmula de Cauchy); si \(b\) és constant, surt \(\pi w\). Blaschke i Lebesgue van demostrar que, amb amplada fixa, l'àrea mínima és la del triangle de Reuleaux; la màxima és la del cercle, per la desigualtat isoperimètrica.</p>
      <h3>La broca</h3>
      <p>Si el triangle gira dins d'un quadrat de costat \(w\) tocant els quatre costats, el seu centre descriu una corba tancada formada per quatre arcs d'el·lipse. El forat resultant cobreix aproximadament el 98,77 % del quadrat: només hi queden sense trepar unes cantonades lleugerament arrodonides.</p>
""",
        "en": r"""
      <h3>Constant width</h3>
      <p>The <em>width</em> of a convex shape in a given direction is the distance between the two parallel lines perpendicular to that direction that touch it. In the Reuleaux triangle, one line always touches a vertex and the other the opposite arc, which is centred on that vertex: the distance is the radius, \(w\), in every direction.</p>
      <h3>Perimeter and area</h3>
      <p>Three arcs of \(60^\circ = \pi/3\) with radius \(w\): perimeter \(3\cdot\frac{\pi}{3}w = \pi w\). The area is the equilateral triangle plus three circular segments: \[A = \frac{\sqrt3}{4}w^2 + 3\left(\frac{\pi}{6}w^2 - \frac{\sqrt3}{4}w^2\right) = \frac{\pi - \sqrt3}{2}\,w^2 \approx 0.705\,w^2.\]</p>
      <h3>Barbier and Blaschke-Lebesgue</h3>
      <p>Barbier (1860): every shape of constant width \(w\) has perimeter \(\pi w\). An idea of the proof: the perimeter of a convex shape is \(\int_0^{\pi} b(\theta)\,d\theta\), where \(b(\theta)\) is its width in direction \(\theta\) (Cauchy's formula); if \(b\) is constant, you get \(\pi w\). Blaschke and Lebesgue proved that, for a fixed width, the smallest area belongs to the Reuleaux triangle; the largest is the circle's, by the isoperimetric inequality.</p>
      <h3>The drill</h3>
      <p>If the triangle turns inside a square of side \(w\) touching all four sides, its centre traces a closed curve made of four arcs of ellipses. The resulting hole covers about 98.77 % of the square: only slightly rounded corners are left undrilled.</p>
""",
    },
    "ruedas-cuadradas": {
        "es": r"""
      <h3>La condición de rodar con el eje plano</h3>
      <p>Pon el eje de la rueda en el origen y el camino en \(y = f(x)\), por debajo. Rodar sin deslizar pide dos cosas: el punto de contacto está justo debajo del eje, a distancia \(r = -f(x)\), y la longitud recorrida sobre el camino es igual a la longitud recorrida sobre el borde de la rueda.</p>
      <h3>El lado recto de un polígono</h3>
      <p>Un lado de un polígono regular a distancia 1 del centro, visto desde el centro con ángulo \(\theta\) respecto a la perpendicular, está a distancia \(r = 1/\cos\theta\), y el trozo de lado desde el pie de la perpendicular mide \(\tan\theta\). Igualando arcos y distancias se llega a la ecuación del camino: \[f'(x)^2 = f(x)^2 - 1,\] cuya solución con \(f(0) = -1\) es \[f(x) = -\cosh x.\] Es una catenaria cabeza abajo.</p>
      <h3>Cuánto mide cada tramo</h3>
      <p>La longitud de \(y = -\cosh x\) entre \(-x_0\) y \(x_0\) es \(\int_{-x_0}^{x_0}\sqrt{1+\sinh^2 x}\,dx = 2\sinh x_0\). Para un polígono de \(n\) lados con apotema 1, cada lado mide \(2\tan(\pi/n)\), así que \(\sinh x_0 = \tan(\pi/n)\). Para el cuadrado, \(\sinh x_0 = 1\) y \(x_0 = \ln(1+\sqrt2) \approx 0{,}881\).</p>
      <h3>Por qué falla el triángulo</h3>
      <p>En el valle entre dos tramos, la pendiente de la catenaria es \(\pm\sinh x_0 = \pm\tan(\pi/n)\): el camino forma allí un ángulo igual al ángulo interior del polígono, \(\pi - 2\pi/n\). Para \(n = 3\) el valle mide 60°, pero la rueda también tiene que girar la esquina sin tocar las paredes del valle mientras se acerca, y con un ángulo tan cerrado el vértice choca con el tramo siguiente. Desde \(n = 4\) cabe. (Wagon y Hall, «Roads and wheels», 1994.)</p>
""",
        "ca": r"""
      <h3>La condició de rodar amb l'eix pla</h3>
      <p>Posa l'eix de la roda a l'origen i el camí a \(y = f(x)\), per sota. Rodar sense lliscar demana dues coses: el punt de contacte és just sota l'eix, a distància \(r = -f(x)\), i la longitud recorreguda sobre el camí és igual a la longitud recorreguda sobre la vora de la roda.</p>
      <h3>El costat recte d'un polígon</h3>
      <p>Un costat d'un polígon regular a distància 1 del centre, vist des del centre amb angle \(\theta\) respecte a la perpendicular, és a distància \(r = 1/\cos\theta\), i el tros de costat des del peu de la perpendicular mesura \(\tan\theta\). Igualant arcs i distàncies s'arriba a l'equació del camí: \[f'(x)^2 = f(x)^2 - 1,\] la solució de la qual amb \(f(0) = -1\) és \[f(x) = -\cosh x.\] És una catenària cap per avall.</p>
      <h3>Quant mesura cada tram</h3>
      <p>La longitud de \(y = -\cosh x\) entre \(-x_0\) i \(x_0\) és \(\int_{-x_0}^{x_0}\sqrt{1+\sinh^2 x}\,dx = 2\sinh x_0\). Per a un polígon de \(n\) costats amb apotema 1, cada costat mesura \(2\tan(\pi/n)\), així que \(\sinh x_0 = \tan(\pi/n)\). Per al quadrat, \(\sinh x_0 = 1\) i \(x_0 = \ln(1+\sqrt2) \approx 0{,}881\).</p>
      <h3>Per què falla el triangle</h3>
      <p>A la vall entre dos trams, el pendent de la catenària és \(\pm\sinh x_0 = \pm\tan(\pi/n)\): el camí hi forma un angle igual a l'angle interior del polígon, \(\pi - 2\pi/n\). Per a \(n = 3\) la vall fa 60°, però la roda també ha de girar la cantonada sense tocar les parets de la vall mentre s'hi acosta, i amb un angle tan tancat el vèrtex xoca amb el tram següent. Des de \(n = 4\) hi cap. (Wagon i Hall, «Roads and wheels», 1994.)</p>
""",
        "en": r"""
      <h3>The condition for rolling with a level axle</h3>
      <p>Put the wheel's axle at the origin and the road at \(y = f(x)\), below it. Rolling without slipping requires two things: the contact point is directly below the axle, at distance \(r = -f(x)\), and the length travelled along the road equals the length travelled along the wheel's rim.</p>
      <h3>The straight side of a polygon</h3>
      <p>A side of a regular polygon at distance 1 from the centre, seen from the centre at angle \(\theta\) from the perpendicular, is at distance \(r = 1/\cos\theta\), and the piece of side from the foot of the perpendicular has length \(\tan\theta\). Matching arcs and distances leads to the road's equation: \[f'(x)^2 = f(x)^2 - 1,\] whose solution with \(f(0) = -1\) is \[f(x) = -\cosh x.\] It's an upside-down catenary.</p>
      <h3>How long each piece is</h3>
      <p>The length of \(y = -\cosh x\) between \(-x_0\) and \(x_0\) is \(\int_{-x_0}^{x_0}\sqrt{1+\sinh^2 x}\,dx = 2\sinh x_0\). For an \(n\)-sided polygon with apothem 1, each side is \(2\tan(\pi/n)\), so \(\sinh x_0 = \tan(\pi/n)\). For the square, \(\sinh x_0 = 1\) and \(x_0 = \ln(1+\sqrt2) \approx 0.881\).</p>
      <h3>Why the triangle fails</h3>
      <p>In the dip between two pieces, the catenary's slope is \(\pm\sinh x_0 = \pm\tan(\pi/n)\): the road makes an angle there equal to the polygon's interior angle, \(\pi - 2\pi/n\). For \(n = 3\) the dip is 60°, but the wheel also has to swing its corner round without touching the walls of the dip as it approaches, and with such a sharp angle the vertex hits the next piece. From \(n = 4\) it fits. (Wagon and Hall, «Roads and wheels», 1994.)</p>
""",
    },
    "braquistocrona": {
        "es": r"""
      <h3>El tiempo de bajada</h3>
      <p>Mide \(y\) hacia abajo desde A. Sin rozamiento, la energía se conserva: \(\tfrac12 mv^2 = mgy\), así que \(v = \sqrt{2gy}\). El tiempo por una curva \(y(x)\) es \[T = \int \frac{ds}{v} = \int_0^{x_B} \frac{\sqrt{1 + y'^2}}{\sqrt{2g\,y}}\,dx.\] Hay que encontrar la función \(y(x)\) que hace mínima esta integral: un problema de cálculo de variaciones.</p>
      <h3>La idea de Johann Bernoulli: la luz</h3>
      <p>La luz que atraviesa capas de vidrio cada vez más «rápidas» sigue la ley de Snell, \(\sin\alpha / v = \text{constante}\), donde \(\alpha\) es el ángulo con la vertical. Bernoulli pensó la bola como un rayo de luz en un medio con velocidad \(\sqrt{2gy}\). Como \(\sin\alpha = 1/\sqrt{1+y'^2}\), queda \[y\,(1 + y'^2) = 2a,\] cuya solución es la cicloide \[x = a(t - \sin t),\qquad y = a(1 - \cos t).\]</p>
      <h3>La tautócrona</h3>
      <p>En la cicloide, la longitud de arco medida desde el fondo es \(s = 4a\sin(t/2)\) (con \(t\) contado desde el fondo) y la altura sobre el fondo es \(h = s^2/(8a)\). La componente de la gravedad a lo largo de la curva es \(-g\,dh/ds = -\frac{g}{4a}s\): un movimiento armónico simple, \(\ddot s = -\frac{g}{4a}s\), con periodo \(2\pi\sqrt{4a/g}\) que no depende de la amplitud. Llegar al fondo es un cuarto de periodo: \[t = \pi\sqrt{a/g}.\]</p>
      <h3>Huygens y los relojes</h3>
      <p>Un péndulo normal tarda un poco más en las oscilaciones grandes. Huygens (1673) hizo que el hilo se apoyara en dos «mejillas» con forma de cicloide: así la bola describe otra cicloide y el periodo es exactamente el mismo con cualquier amplitud.</p>
""",
        "ca": r"""
      <h3>El temps de baixada</h3>
      <p>Mesura \(y\) cap avall des d'A. Sense fregament, l'energia es conserva: \(\tfrac12 mv^2 = mgy\), així que \(v = \sqrt{2gy}\). El temps per una corba \(y(x)\) és \[T = \int \frac{ds}{v} = \int_0^{x_B} \frac{\sqrt{1 + y'^2}}{\sqrt{2g\,y}}\,dx.\] Cal trobar la funció \(y(x)\) que fa mínima aquesta integral: un problema de càlcul de variacions.</p>
      <h3>La idea de Johann Bernoulli: la llum</h3>
      <p>La llum que travessa capes de vidre cada vegada més «ràpides» segueix la llei de Snell, \(\sin\alpha / v = \text{constant}\), on \(\alpha\) és l'angle amb la vertical. Bernoulli va pensar la bola com un raig de llum en un medi amb velocitat \(\sqrt{2gy}\). Com que \(\sin\alpha = 1/\sqrt{1+y'^2}\), queda \[y\,(1 + y'^2) = 2a,\] la solució de la qual és la cicloide \[x = a(t - \sin t),\qquad y = a(1 - \cos t).\]</p>
      <h3>La tautòcrona</h3>
      <p>A la cicloide, la longitud d'arc mesurada des del fons és \(s = 4a\sin(t/2)\) (amb \(t\) comptat des del fons) i l'alçada sobre el fons és \(h = s^2/(8a)\). La component de la gravetat al llarg de la corba és \(-g\,dh/ds = -\frac{g}{4a}s\): un moviment harmònic simple, \(\ddot s = -\frac{g}{4a}s\), amb període \(2\pi\sqrt{4a/g}\) que no depèn de l'amplitud. Arribar al fons és un quart de període: \[t = \pi\sqrt{a/g}.\]</p>
      <h3>Huygens i els rellotges</h3>
      <p>Un pèndol normal triga una mica més en les oscil·lacions grans. Huygens (1673) va fer que el fil es recolzés en dues «galtes» amb forma de cicloide: així la bola descriu una altra cicloide i el període és exactament el mateix amb qualsevol amplitud.</p>
""",
        "en": r"""
      <h3>The time of descent</h3>
      <p>Measure \(y\) downwards from A. Without friction, energy is conserved: \(\tfrac12 mv^2 = mgy\), so \(v = \sqrt{2gy}\). The time along a curve \(y(x)\) is \[T = \int \frac{ds}{v} = \int_0^{x_B} \frac{\sqrt{1 + y'^2}}{\sqrt{2g\,y}}\,dx.\] We need the function \(y(x)\) that makes this integral as small as possible: a problem in the calculus of variations.</p>
      <h3>Johann Bernoulli's idea: light</h3>
      <p>Light crossing layers of glass that get ever «faster» obeys Snell's law, \(\sin\alpha / v = \text{constant}\), where \(\alpha\) is the angle with the vertical. Bernoulli treated the ball as a ray of light in a medium with speed \(\sqrt{2gy}\). Since \(\sin\alpha = 1/\sqrt{1+y'^2}\), this gives \[y\,(1 + y'^2) = 2a,\] whose solution is the cycloid \[x = a(t - \sin t),\qquad y = a(1 - \cos t).\]</p>
      <h3>The tautochrone</h3>
      <p>On the cycloid, the arc length measured from the bottom is \(s = 4a\sin(t/2)\) (with \(t\) counted from the bottom) and the height above the bottom is \(h = s^2/(8a)\). The component of gravity along the curve is \(-g\,dh/ds = -\frac{g}{4a}s\): simple harmonic motion, \(\ddot s = -\frac{g}{4a}s\), with period \(2\pi\sqrt{4a/g}\) independent of the amplitude. Reaching the bottom takes a quarter period: \[t = \pi\sqrt{a/g}.\]</p>
      <h3>Huygens and clocks</h3>
      <p>An ordinary pendulum takes slightly longer on large swings. Huygens (1673) made the string wrap against two cycloid-shaped «cheeks»: the bob then traces another cycloid and the period is exactly the same at any amplitude.</p>
""",
    },
    "solidos-platonicos": {
        "es": r"""
      <h3>La condición del vértice</h3>
      <p>El ángulo interior de un polígono regular de \(p\) lados es \(180^\circ(1 - 2/p)\). Si en cada vértice se juntan \(q \ge 3\) caras, para que haya esquina hace falta \[q\cdot 180^\circ\left(1 - \frac{2}{p}\right) &lt; 360^\circ \iff \frac{1}{p} + \frac{1}{q} > \frac{1}{2}.\] Con \(p, q \ge 3\), las únicas soluciones son \((3,3), (3,4), (4,3), (3,5), (5,3)\): tetraedro, octaedro, cubo, icosaedro y dodecaedro.</p>
      <h3>Con la fórmula de Euler</h3>
      <p>Cada cara tiene \(p\) aristas y cada arista está en dos caras: \(pC = 2A\). Cada vértice tiene \(q\) aristas y cada arista tiene dos vértices: \(qV = 2A\). Sustituyendo en \(V - A + C = 2\): \[\frac{1}{p} + \frac{1}{q} = \frac{1}{2} + \frac{1}{A}.\] Sale la misma desigualdad, y además da el número de aristas de cada sólido: por ejemplo, para \((5,3)\), \(\frac15 + \frac13 - \frac12 = \frac{1}{30}\), \(A = 30\).</p>
      <h3>El déficit angular de Descartes</h3>
      <p>En cada vértice falta \(360^\circ\) menos la suma de los ángulos de las caras. Descartes observó que en cualquier poliedro convexo la suma de todos los déficits es \(720^\circ\). En el cubo, 8 vértices con \(90^\circ\) de déficit: \(8\cdot 90^\circ = 720^\circ\). En el dodecaedro, \(20 \cdot 36^\circ = 720^\circ\). Es otra forma de la fórmula de Euler.</p>
      <h3>Duales</h3>
      <p>El dual cambia \((p, q)\) por \((q, p)\): intercambia vértices y caras y conserva las aristas. Por eso el cubo \((4,3)\) y el octaedro \((3,4)\) son duales, y el tetraedro \((3,3)\) es dual de sí mismo.</p>
""",
        "ca": r"""
      <h3>La condició del vèrtex</h3>
      <p>L'angle interior d'un polígon regular de \(p\) costats és \(180^\circ(1 - 2/p)\). Si a cada vèrtex s'hi ajunten \(q \ge 3\) cares, perquè hi hagi cantonada cal \[q\cdot 180^\circ\left(1 - \frac{2}{p}\right) &lt; 360^\circ \iff \frac{1}{p} + \frac{1}{q} > \frac{1}{2}.\] Amb \(p, q \ge 3\), les úniques solucions són \((3,3), (3,4), (4,3), (3,5), (5,3)\): tetràedre, octàedre, cub, icosàedre i dodecàedre.</p>
      <h3>Amb la fórmula d'Euler</h3>
      <p>Cada cara té \(p\) arestes i cada aresta és a dues cares: \(pC = 2A\). Cada vèrtex té \(q\) arestes i cada aresta té dos vèrtexs: \(qV = 2A\). Substituint a \(V - A + C = 2\): \[\frac{1}{p} + \frac{1}{q} = \frac{1}{2} + \frac{1}{A}.\] Surt la mateixa desigualtat, i a més dona el nombre d'arestes de cada sòlid: per exemple, per a \((5,3)\), \(\frac15 + \frac13 - \frac12 = \frac{1}{30}\), \(A = 30\).</p>
      <h3>El dèficit angular de Descartes</h3>
      <p>A cada vèrtex hi falten \(360^\circ\) menys la suma dels angles de les cares. Descartes va observar que en qualsevol poliedre convex la suma de tots els dèficits és \(720^\circ\). Al cub, 8 vèrtexs amb \(90^\circ\) de dèficit: \(8\cdot 90^\circ = 720^\circ\). Al dodecàedre, \(20 \cdot 36^\circ = 720^\circ\). És una altra forma de la fórmula d'Euler.</p>
      <h3>Duals</h3>
      <p>El dual canvia \((p, q)\) per \((q, p)\): intercanvia vèrtexs i cares i conserva les arestes. Per això el cub \((4,3)\) i l'octàedre \((3,4)\) són duals, i el tetràedre \((3,3)\) és dual de si mateix.</p>
""",
        "en": r"""
      <h3>The vertex condition</h3>
      <p>The interior angle of a regular \(p\)-gon is \(180^\circ(1 - 2/p)\). If \(q \ge 3\) faces meet at each vertex, a corner needs \[q\cdot 180^\circ\left(1 - \frac{2}{p}\right) &lt; 360^\circ \iff \frac{1}{p} + \frac{1}{q} > \frac{1}{2}.\] With \(p, q \ge 3\), the only solutions are \((3,3), (3,4), (4,3), (3,5), (5,3)\): tetrahedron, octahedron, cube, icosahedron and dodecahedron.</p>
      <h3>With Euler's formula</h3>
      <p>Each face has \(p\) edges and each edge lies on two faces: \(pF = 2E\). Each vertex has \(q\) edges and each edge has two vertices: \(qV = 2E\). Substituting into \(V - E + F = 2\): \[\frac{1}{p} + \frac{1}{q} = \frac{1}{2} + \frac{1}{E}.\] The same inequality appears, and it also gives each solid's number of edges: for example, for \((5,3)\), \(\frac15 + \frac13 - \frac12 = \frac{1}{30}\), \(E = 30\).</p>
      <h3>Descartes' angular defect</h3>
      <p>At each vertex, the defect is \(360^\circ\) minus the sum of the face angles. Descartes noticed that in any convex polyhedron the defects add up to \(720^\circ\). In the cube, 8 vertices with a \(90^\circ\) defect: \(8\cdot 90^\circ = 720^\circ\). In the dodecahedron, \(20 \cdot 36^\circ = 720^\circ\). It's another form of Euler's formula.</p>
      <h3>Duals</h3>
      <p>The dual swaps \((p, q)\) for \((q, p)\): it exchanges vertices and faces and keeps the edges. That's why the cube \((4,3)\) and the octahedron \((3,4)\) are duals, and the tetrahedron \((3,3)\) is its own dual.</p>
""",
    },
    "hipercubo": {
        "es": r"""
      <h3>Construcción por duplicación</h3>
      <p>El hipercubo de dimensión \(n\) es el conjunto \([0,1]^n\): los puntos con \(n\) coordenadas entre 0 y 1. Sus vértices son las \(2^n\) cadenas de ceros y unos. Para pasar de \(n-1\) a \(n\) se hace una copia desplazada en la dirección nueva y se une cada vértice con su copia.</p>
      <h3>Contar caras de cada dimensión</h3>
      <p>Una cara de dimensión \(k\) se obtiene eligiendo cuáles \(k\) coordenadas varían (\(\binom{n}{k}\) maneras) y fijando cada una de las otras \(n-k\) en 0 o en 1 (\(2^{n-k}\) maneras): \[f_k(n) = \binom{n}{k}\,2^{\,n-k}.\] Para \(n = 4\): 16 vértices, 32 aristas, 24 cuadrados, 8 cubos y 1 teseracto.</p>
      <h3>Una identidad</h3>
      <p>Sumando todas las caras con signo alterno, por el binomio de Newton, \[\sum_{k=0}^{n} (-1)^k \binom{n}{k} 2^{n-k} = (2-1)^n = 1.\] Quitando la cara de dimensión \(n\) (la figura entera, con signo \((-1)^n\)), el borde tiene característica de Euler \(1 - (-1)^n\): 2 si \(n\) es impar y 0 si es par. Para el cubo, \(8 - 12 + 6 = 2\); para el teseracto, \(16 - 32 + 24 - 8 = 0\).</p>
      <h3>Cómo se dibuja</h3>
      <p>Lo que se ve es una proyección: se gira el teseracto en un plano que incluye la cuarta coordenada \(w\) (por ejemplo \(x' = x\cos\theta - w\sin\theta\), \(w' = x\sin\theta + w\cos\theta\)) y después se proyecta en perspectiva desde un punto del eje \(w\). Los puntos con \(w\) más grande se dibujan más pequeños; al girar, el cubo de «dentro» y el de «fuera» se intercambian.</p>
""",
        "ca": r"""
      <h3>Construcció per duplicació</h3>
      <p>L'hipercub de dimensió \(n\) és el conjunt \([0,1]^n\): els punts amb \(n\) coordenades entre 0 i 1. Els seus vèrtexs són les \(2^n\) cadenes de zeros i uns. Per passar de \(n-1\) a \(n\) es fa una còpia desplaçada en la direcció nova i s'uneix cada vèrtex amb la seva còpia.</p>
      <h3>Comptar cares de cada dimensió</h3>
      <p>Una cara de dimensió \(k\) s'obté triant quines \(k\) coordenades varien (\(\binom{n}{k}\) maneres) i fixant cadascuna de les altres \(n-k\) a 0 o a 1 (\(2^{n-k}\) maneres): \[f_k(n) = \binom{n}{k}\,2^{\,n-k}.\] Per a \(n = 4\): 16 vèrtexs, 32 arestes, 24 quadrats, 8 cubs i 1 teseracte.</p>
      <h3>Una identitat</h3>
      <p>Sumant totes les cares amb signe altern, pel binomi de Newton, \[\sum_{k=0}^{n} (-1)^k \binom{n}{k} 2^{n-k} = (2-1)^n = 1.\] Traient la cara de dimensió \(n\) (la figura sencera, amb signe \((-1)^n\)), la vora té característica d'Euler \(1 - (-1)^n\): 2 si \(n\) és senar i 0 si és parell. Per al cub, \(8 - 12 + 6 = 2\); per al teseracte, \(16 - 32 + 24 - 8 = 0\).</p>
      <h3>Com es dibuixa</h3>
      <p>El que es veu és una projecció: es gira el teseracte en un pla que inclou la quarta coordenada \(w\) (per exemple \(x' = x\cos\theta - w\sin\theta\), \(w' = x\sin\theta + w\cos\theta\)) i després es projecta en perspectiva des d'un punt de l'eix \(w\). Els punts amb \(w\) més gran es dibuixen més petits; en girar, el cub «de dins» i el «de fora» s'intercanvien.</p>
""",
        "en": r"""
      <h3>Building by doubling</h3>
      <p>The \(n\)-dimensional hypercube is the set \([0,1]^n\): points with \(n\) coordinates between 0 and 1. Its vertices are the \(2^n\) strings of zeros and ones. To go from \(n-1\) to \(n\), make a copy shifted in the new direction and join each vertex to its copy.</p>
      <h3>Counting faces of each dimension</h3>
      <p>A \(k\)-dimensional face is obtained by choosing which \(k\) coordinates vary (\(\binom{n}{k}\) ways) and fixing each of the other \(n-k\) at 0 or 1 (\(2^{n-k}\) ways): \[f_k(n) = \binom{n}{k}\,2^{\,n-k}.\] For \(n = 4\): 16 vertices, 32 edges, 24 squares, 8 cubes and 1 tesseract.</p>
      <h3>An identity</h3>
      <p>Adding all the faces with alternating signs, by the binomial theorem, \[\sum_{k=0}^{n} (-1)^k \binom{n}{k} 2^{n-k} = (2-1)^n = 1.\] Removing the \(n\)-dimensional face (the whole figure, with sign \((-1)^n\)), the boundary has Euler characteristic \(1 - (-1)^n\): 2 if \(n\) is odd and 0 if it's even. For the cube, \(8 - 12 + 6 = 2\); for the tesseract, \(16 - 32 + 24 - 8 = 0\).</p>
      <h3>How it's drawn</h3>
      <p>What you see is a projection: the tesseract is rotated in a plane that includes the fourth coordinate \(w\) (for example \(x' = x\cos\theta - w\sin\theta\), \(w' = x\sin\theta + w\cos\theta\)) and then projected in perspective from a point on the \(w\) axis. Points with larger \(w\) are drawn smaller; as it turns, the «inner» and «outer» cubes swap places.</p>
""",
    },
    "lissajous": {
        "es": r"""
      <h3>Curvas de Lissajous</h3>
      <p>La curva \(x = \sin(at + \delta)\), \(y = \sin(bt)\) es periódica si \(a/b\) es racional. Si \(a/b = p/q\) con la fracción irreducible, el periodo común es \(2\pi/\gcd\) de las frecuencias y la curva se cierra. En una vuelta, \(x\) alcanza el valor 1 exactamente \(p\) veces y \(y\), \(q\) veces: por eso se cuentan los contactos con los bordes.</p>
      <p>Con \(a = b\) sale una elipse (una recta si \(\delta = 0\) y una circunferencia si \(\delta = 90^\circ\)). Con \(a : b = 2 : 1\) y \(\delta = 90^\circ\): \(x = \cos 2t = 1 - 2\sin^2 t = 1 - 2y^2\), una parábola.</p>
      <p>Si \(a/b\) es irracional, la curva no se cierra nunca y llena poco a poco todo el rectángulo.</p>
      <h3>El espirógrafo: hipotrocoides</h3>
      <p>Una rueda de radio \(r\) rueda por dentro de un anillo de radio \(R\), y el lápiz está a distancia \(d\) del centro de la rueda: \[x = (R - r)\cos t + d\cos\!\left(\frac{R - r}{r}\,t\right),\quad y = (R - r)\sin t - d\sin\!\left(\frac{R - r}{r}\,t\right).\] Los radios son proporcionales a los dientes. La curva se cierra cuando la rueda ha recorrido un número entero de veces el anillo y ha dado un número entero de vueltas sobre sí misma: el primer momento es cuando ha recorrido \(\mathrm{mcm}(R, r)\) dientes. Eso son \(\mathrm{mcm}(R,r)/R = r/\gcd(R,r)\) vueltas al anillo y \(R/\gcd(R,r)\) puntas.</p>
      <p>Con \(d = r\) (el lápiz en el borde de la rueda) la curva es una hipocicloide con puntas afiladas; con \(R = 2r\), un segmento recto.</p>
""",
        "ca": r"""
      <h3>Corbes de Lissajous</h3>
      <p>La corba \(x = \sin(at + \delta)\), \(y = \sin(bt)\) és periòdica si \(a/b\) és racional. Si \(a/b = p/q\) amb la fracció irreductible, la corba es tanca. En una volta, \(x\) arriba al valor 1 exactament \(p\) vegades i \(y\), \(q\) vegades: per això es compten els contactes amb les vores.</p>
      <p>Amb \(a = b\) surt una el·lipse (una recta si \(\delta = 0\) i una circumferència si \(\delta = 90^\circ\)). Amb \(a : b = 2 : 1\) i \(\delta = 90^\circ\): \(x = \cos 2t = 1 - 2\sin^2 t = 1 - 2y^2\), una paràbola.</p>
      <p>Si \(a/b\) és irracional, la corba no es tanca mai i omple a poc a poc tot el rectangle.</p>
      <h3>L'espirògraf: hipotrocoides</h3>
      <p>Una roda de radi \(r\) roda per dins d'un anell de radi \(R\), i el llapis és a distància \(d\) del centre de la roda: \[x = (R - r)\cos t + d\cos\!\left(\frac{R - r}{r}\,t\right),\quad y = (R - r)\sin t - d\sin\!\left(\frac{R - r}{r}\,t\right).\] Els radis són proporcionals a les dents. La corba es tanca quan la roda ha recorregut un nombre enter de vegades l'anell i ha fet un nombre enter de voltes sobre si mateixa: el primer moment és quan ha recorregut \(\mathrm{mcm}(R, r)\) dents. Això són \(\mathrm{mcm}(R,r)/R = r/\mathrm{mcd}(R,r)\) voltes a l'anell i \(R/\mathrm{mcd}(R,r)\) puntes.</p>
      <p>Amb \(d = r\) (el llapis a la vora de la roda) la corba és una hipocicloide amb puntes esmolades; amb \(R = 2r\), un segment recte.</p>
""",
        "en": r"""
      <h3>Lissajous curves</h3>
      <p>The curve \(x = \sin(at + \delta)\), \(y = \sin(bt)\) is periodic if \(a/b\) is rational. If \(a/b = p/q\) in lowest terms, the curve closes up. In one cycle, \(x\) reaches 1 exactly \(p\) times and \(y\), \(q\) times: that's why you count contacts with the edges.</p>
      <p>With \(a = b\) you get an ellipse (a line if \(\delta = 0\) and a circle if \(\delta = 90^\circ\)). With \(a : b = 2 : 1\) and \(\delta = 90^\circ\): \(x = \cos 2t = 1 - 2\sin^2 t = 1 - 2y^2\), a parabola.</p>
      <p>If \(a/b\) is irrational, the curve never closes and gradually fills the whole rectangle.</p>
      <h3>The spirograph: hypotrochoids</h3>
      <p>A wheel of radius \(r\) rolls inside a ring of radius \(R\), with the pen at distance \(d\) from the wheel's centre: \[x = (R - r)\cos t + d\cos\!\left(\frac{R - r}{r}\,t\right),\quad y = (R - r)\sin t - d\sin\!\left(\frac{R - r}{r}\,t\right).\] The radii are proportional to the numbers of teeth. The curve closes when the wheel has gone round the ring a whole number of times and turned a whole number of times on itself: the first time is after \(\mathrm{lcm}(R, r)\) teeth. That's \(\mathrm{lcm}(R,r)/R = r/\gcd(R,r)\) trips round the ring and \(R/\gcd(R,r)\) points.</p>
      <p>With \(d = r\) (the pen on the wheel's rim) the curve is a hypocycloid with sharp cusps; with \(R = 2r\), a straight segment.</p>
""",
    },
    "penrose": {
        "es": r"""
      <h3>Las piezas</h3>
      <p>El rombo grueso tiene ángulos \(72^\circ\) y \(108^\circ\); el fino, \(36^\circ\) y \(144^\circ\). Cada uno se parte en dos triángulos isósceles de Robinson, con lados en proporción \(\varphi = \frac{1+\sqrt5}{2}\): el «agudo» (\(36^\circ, 72^\circ, 72^\circ\)) y el «obtuso» (\(108^\circ, 36^\circ, 36^\circ\)).</p>
      <h3>La sustitución</h3>
      <p>Cada triángulo agudo se divide en dos agudos y un obtuso más pequeños, y cada obtuso, en un agudo y un obtuso, todos reducidos en un factor \(\varphi\). Si \(a_k\) y \(o_k\) cuentan triángulos agudos y obtusos tras \(k\) pasos, \[\begin{pmatrix}a_{k+1}\\ o_{k+1}\end{pmatrix} = \begin{pmatrix}2 & 1\\ 1 & 1\end{pmatrix}\begin{pmatrix}a_k\\ o_k\end{pmatrix}.\] Los autovalores de la matriz son \(\varphi^2\) y \(\varphi^{-2}\); el vector propio del mayor es \((\varphi, 1)\). Por eso \(a_k/o_k \to \varphi\), igual que los cocientes de Fibonacci.</p>
      <h3>Por qué no es periódico</h3>
      <p>Si el mosaico fuera periódico, se repetiría un paralelogramo con un número entero de piezas de cada tipo, y la proporción de gruesos y finos sería un número racional. Pero vale \(\varphi\), que es irracional. Luego no hay ninguna traslación que lo deje igual.</p>
      <h3>Repetición sin periodo</h3>
      <p>Aun así, cualquier trozo finito vuelve a aparecer infinitas veces, y a una distancia acotada de cualquier punto: el mosaico es <em>casi periódico</em>. Su patrón de difracción tiene puntos nítidos con simetría de orden 10, exactamente lo que vio Shechtman en sus cristales.</p>
""",
        "ca": r"""
      <h3>Les peces</h3>
      <p>El rombe gruixut té angles de \(72^\circ\) i \(108^\circ\); el prim, de \(36^\circ\) i \(144^\circ\). Cadascun es parteix en dos triangles isòsceles de Robinson, amb costats en proporció \(\varphi = \frac{1+\sqrt5}{2}\): l'«agut» (\(36^\circ, 72^\circ, 72^\circ\)) i l'«obtús» (\(108^\circ, 36^\circ, 36^\circ\)).</p>
      <h3>La substitució</h3>
      <p>Cada triangle agut es divideix en dos aguts i un obtús més petits, i cada obtús, en un agut i un obtús, tots reduïts en un factor \(\varphi\). Si \(a_k\) i \(o_k\) compten triangles aguts i obtusos després de \(k\) passos, \[\begin{pmatrix}a_{k+1}\\ o_{k+1}\end{pmatrix} = \begin{pmatrix}2 & 1\\ 1 & 1\end{pmatrix}\begin{pmatrix}a_k\\ o_k\end{pmatrix}.\] Els valors propis de la matriu són \(\varphi^2\) i \(\varphi^{-2}\); el vector propi del més gran és \((\varphi, 1)\). Per això \(a_k/o_k \to \varphi\), igual que els quocients de Fibonacci.</p>
      <h3>Per què no és periòdic</h3>
      <p>Si el mosaic fos periòdic, es repetiria un paral·lelogram amb un nombre enter de peces de cada tipus, i la proporció de gruixuts i prims seria un nombre racional. Però val \(\varphi\), que és irracional. Per tant no hi ha cap translació que el deixi igual.</p>
      <h3>Repetició sense període</h3>
      <p>Tot i així, qualsevol tros finit torna a aparèixer infinites vegades, i a una distància acotada de qualsevol punt: el mosaic és <em>quasiperiòdic</em>. El seu patró de difracció té punts nítids amb simetria d'ordre 10, exactament el que va veure Shechtman als seus cristalls.</p>
""",
        "en": r"""
      <h3>The pieces</h3>
      <p>The thick rhombus has angles \(72^\circ\) and \(108^\circ\); the thin one, \(36^\circ\) and \(144^\circ\). Each splits into two isosceles Robinson triangles, with sides in the ratio \(\varphi = \frac{1+\sqrt5}{2}\): the «acute» one (\(36^\circ, 72^\circ, 72^\circ\)) and the «obtuse» one (\(108^\circ, 36^\circ, 36^\circ\)).</p>
      <h3>The substitution</h3>
      <p>Each acute triangle divides into two smaller acute ones and one obtuse, and each obtuse into one acute and one obtuse, all scaled down by \(\varphi\). If \(a_k\) and \(o_k\) count acute and obtuse triangles after \(k\) steps, \[\begin{pmatrix}a_{k+1}\\ o_{k+1}\end{pmatrix} = \begin{pmatrix}2 & 1\\ 1 & 1\end{pmatrix}\begin{pmatrix}a_k\\ o_k\end{pmatrix}.\] The matrix's eigenvalues are \(\varphi^2\) and \(\varphi^{-2}\); the eigenvector of the larger is \((\varphi, 1)\). That's why \(a_k/o_k \to \varphi\), just like ratios of Fibonacci numbers.</p>
      <h3>Why it isn't periodic</h3>
      <p>If the tiling were periodic, a parallelogram with a whole number of pieces of each kind would repeat, and the ratio of thick to thin would be rational. But it is \(\varphi\), which is irrational. So no translation leaves it unchanged.</p>
      <h3>Repetition without a period</h3>
      <p>Even so, any finite patch appears again infinitely often, within a bounded distance of any point: the tiling is <em>quasiperiodic</em>. Its diffraction pattern has sharp spots with ten-fold symmetry, exactly what Shechtman saw in his crystals.</p>
""",
    },
    "superficies-minimas": {
        "es": r"""
      <h3>Energía y área</h3>
      <p>Una película de jabón tiene una energía proporcional a su área: \(E = 2\gamma A\), con \(\gamma\) la tensión superficial (el 2 es porque tiene dos caras). En equilibrio estable, la película tiene la menor área posible entre las que se apoyan en el mismo alambre. Matemáticamente, una superficie de área mínima tiene <em>curvatura media nula</em>: en cada punto, se curva lo mismo hacia un lado que hacia el otro, como una silla de montar.</p>
      <h3>Las leyes de Plateau</h3>
      <p>Joseph Plateau observó en 1873 que las películas solo se juntan de dos maneras: tres películas a lo largo de una línea, formando ángulos de \(120^\circ\), y cuatro de esas líneas en un punto, con ángulos de \(\arccos(-1/3) \approx 109{,}47^\circ\). Jean Taylor demostró en 1976 que son las únicas posibles en una superficie de área mínima.</p>
      <h3>Por qué 120°</h3>
      <p>Tres películas tiran de la línea común con la misma fuerza \(2\gamma\) por unidad de longitud. Tres fuerzas iguales solo se equilibran si forman ángulos de \(120^\circ\) entre ellas. Es el mismo motivo por el que en el árbol de Steiner los caminos se juntan de tres en tres a \(120^\circ\).</p>
      <h3>Pompas y presión</h3>
      <p>La ley de Young-Laplace da la presión dentro de una pompa de radio \(r\): \(\Delta P = 4\gamma / r\). La pequeña tiene más presión. Si dos pompas de radios \(r_1 &lt; r_2\) se juntan, la pared común es un casquete esférico de radio \[\frac{1}{r_{12}} = \frac{1}{r_1} - \frac{1}{r_2},\] que se abomba hacia la grande. Que esta «doble pompa» es la forma de menor área para dos volúmenes dados lo demostraron en 2002 Hutchings, Morgan, Ritoré y Ros.</p>
      <h3>Entre dos aros</h3>
      <p>La película entre dos aros iguales es un catenoide, la superficie que se obtiene girando una catenaria. Solo existe si los aros están lo bastante cerca: cuando la separación supera unas 1,33 veces el radio de los aros, no hay catenoide estable y la película se rompe en dos discos.</p>
""",
        "ca": r"""
      <h3>Energia i àrea</h3>
      <p>Una pel·lícula de sabó té una energia proporcional a la seva àrea: \(E = 2\gamma A\), amb \(\gamma\) la tensió superficial (el 2 és perquè té dues cares). En equilibri estable, la pel·lícula té la menor àrea possible entre les que es recolzen en el mateix filferro. Matemàticament, una superfície d'àrea mínima té <em>curvatura mitjana nul·la</em>: en cada punt, es corba el mateix cap a un costat que cap a l'altre, com una sella de muntar.</p>
      <h3>Les lleis de Plateau</h3>
      <p>Joseph Plateau va observar el 1873 que les pel·lícules només s'ajunten de dues maneres: tres pel·lícules al llarg d'una línia, formant angles de \(120^\circ\), i quatre d'aquestes línies en un punt, amb angles de \(\arccos(-1/3) \approx 109{,}47^\circ\). Jean Taylor va demostrar el 1976 que són les úniques possibles en una superfície d'àrea mínima.</p>
      <h3>Per què 120°</h3>
      <p>Tres pel·lícules estiren la línia comuna amb la mateixa força \(2\gamma\) per unitat de longitud. Tres forces iguals només s'equilibren si formen angles de \(120^\circ\) entre elles. És el mateix motiu pel qual a l'arbre de Steiner els camins s'ajunten de tres en tres a \(120^\circ\).</p>
      <h3>Bombolles i pressió</h3>
      <p>La llei de Young-Laplace dona la pressió dins d'una bombolla de radi \(r\): \(\Delta P = 4\gamma / r\). La petita té més pressió. Si dues bombolles de radis \(r_1 &lt; r_2\) s'ajunten, la paret comuna és un casquet esfèric de radi \[\frac{1}{r_{12}} = \frac{1}{r_1} - \frac{1}{r_2},\] que s'abomba cap a la gran. Que aquesta «doble bombolla» és la forma de menor àrea per a dos volums donats ho van demostrar el 2002 Hutchings, Morgan, Ritoré i Ros.</p>
      <h3>Entre dues anelles</h3>
      <p>La pel·lícula entre dues anelles iguals és un catenoide, la superfície que s'obté fent girar una catenària. Només existeix si les anelles són prou a prop: quan la separació supera unes 1,33 vegades el radi de les anelles, no hi ha catenoide estable i la pel·lícula es trenca en dos discos.</p>
""",
        "en": r"""
      <h3>Energy and area</h3>
      <p>A soap film has energy proportional to its area: \(E = 2\gamma A\), where \(\gamma\) is the surface tension (the 2 because it has two sides). In stable equilibrium, the film has the smallest area among those spanning the same wire. Mathematically, a minimal surface has <em>zero mean curvature</em>: at each point it curves as much one way as the other, like a saddle.</p>
      <h3>Plateau's laws</h3>
      <p>Joseph Plateau observed in 1873 that films meet in only two ways: three films along a line, at angles of \(120^\circ\), and four such lines at a point, at angles of \(\arccos(-1/3) \approx 109.47^\circ\). Jean Taylor proved in 1976 that these are the only possibilities for an area-minimising surface.</p>
      <h3>Why 120°</h3>
      <p>Three films pull on the common line with the same force \(2\gamma\) per unit length. Three equal forces only balance if they're at \(120^\circ\) to each other. It's the same reason why in a Steiner tree the paths meet three at a time at \(120^\circ\).</p>
      <h3>Bubbles and pressure</h3>
      <p>The Young-Laplace law gives the pressure inside a bubble of radius \(r\): \(\Delta P = 4\gamma / r\). The smaller one has more pressure. If two bubbles of radii \(r_1 &lt; r_2\) join, the shared wall is a spherical cap of radius \[\frac{1}{r_{12}} = \frac{1}{r_1} - \frac{1}{r_2},\] bulging into the larger one. That this «double bubble» is the least-area shape for two given volumes was proved in 2002 by Hutchings, Morgan, Ritoré and Ros.</p>
      <h3>Between two rings</h3>
      <p>The film between two equal rings is a catenoid, the surface made by spinning a catenary. It only exists if the rings are close enough: once the gap exceeds about 1.33 times the rings' radius, there's no stable catenoid and the film breaks into two discs.</p>
""",
    },
}

MES = {
    "reuleaux": [
        ("Triángulo de Reuleaux (Wikipedia)", "https://es.wikipedia.org/wiki/Tri%C3%A1ngulo_de_Reuleaux", "es"),
        ("Triangle de Reuleaux (Viquipèdia)", "https://ca.wikipedia.org/wiki/Triangle_de_Reuleaux", "ca"),
        ("Teorema de Blaschke-Lebesgue (Viquipèdia)", "https://ca.wikipedia.org/wiki/Teorema_de_Blaschke-Lebesgue", "ca"),
        ("Reuleaux triangle (Wikipedia)", "https://en.wikipedia.org/wiki/Reuleaux_triangle", "en"),
    ],
    "ruedas-cuadradas": [
        ("Catenaria (Wikipedia)", "https://es.wikipedia.org/wiki/Catenaria", "es"),
        ("Catenària (Viquipèdia)", "https://ca.wikipedia.org/wiki/Caten%C3%A0ria", "ca"),
        ("Square wheel (Wikipedia)", "https://en.wikipedia.org/wiki/Square_wheel", "en"),
    ],
    "braquistocrona": [
        ("Curva braquistócrona (Wikipedia)", "https://es.wikipedia.org/wiki/Curva_braquist%C3%B3crona", "es"),
        ("Braquistòcrona (Viquipèdia)", "https://ca.wikipedia.org/wiki/Braquist%C3%B2crona", "ca"),
        ("Tautòcrona (Viquipèdia)", "https://ca.wikipedia.org/wiki/Taut%C3%B2crona", "ca"),
        ("Brachistochrone curve (Wikipedia)", "https://en.wikipedia.org/wiki/Brachistochrone_curve", "en"),
    ],
    "solidos-platonicos": [
        ("Sólido platónico (Wikipedia)", "https://es.wikipedia.org/wiki/S%C3%B3lido_plat%C3%B3nico", "es"),
        ("Sòlid platònic (Viquipèdia)", "https://ca.wikipedia.org/wiki/S%C3%B2lid_plat%C3%B2nic", "ca"),
        ("Políedre dual (Viquipèdia)", "https://ca.wikipedia.org/wiki/Pol%C3%ADedre_dual", "ca"),
        ("Platonic solid (Wikipedia)", "https://en.wikipedia.org/wiki/Platonic_solid", "en"),
    ],
    "hipercubo": [
        ("Teseracto (Wikipedia)", "https://es.wikipedia.org/wiki/Teseracto", "es"),
        ("Polítop (Viquipèdia)", "https://ca.wikipedia.org/wiki/Pol%C3%ADtop", "ca"),
        ("Tesseract (Wikipedia)", "https://en.wikipedia.org/wiki/Tesseract", "en"),
    ],
    "lissajous": [
        ("Curva de Lissajous (Wikipedia)", "https://es.wikipedia.org/wiki/Curva_de_Lissajous", "es"),
        ("Corba de Lissajous (Viquipèdia)", "https://ca.wikipedia.org/wiki/Corba_de_Lissajous", "ca"),
        ("Hipotrocoide (Viquipèdia)", "https://ca.wikipedia.org/wiki/Hipotrocoide", "ca"),
        ("Lissajous curve (Wikipedia)", "https://en.wikipedia.org/wiki/Lissajous_curve", "en"),
    ],
    "penrose": [
        ("Teselado aperiódico (Wikipedia)", "https://es.wikipedia.org/wiki/Teselado_aperi%C3%B3dico", "es"),
        ("Tessel·lació (Viquipèdia)", "https://ca.wikipedia.org/wiki/Tessel%C2%B7laci%C3%B3", "ca"),
        ("Penrose tiling (Wikipedia)", "https://en.wikipedia.org/wiki/Penrose_tiling", "en"),
    ],
    "superficies-minimas": [
        ("Superficie mínima (Wikipedia)", "https://es.wikipedia.org/wiki/Superficie_m%C3%ADnima", "es"),
        ("Bombolla de sabó (Viquipèdia)", "https://ca.wikipedia.org/wiki/Bombolla_de_sab%C3%B3", "ca"),
        ("Geometria amb bombolles de sabó (Anton Aubanell, YouTube)", "https://www.youtube.com/watch?v=b9VPMeEHvo0", "ca"),
        ("Minimal surface (Wikipedia)", "https://en.wikipedia.org/wiki/Minimal_surface", "en"),
    ],
}

CLASSE = {}
