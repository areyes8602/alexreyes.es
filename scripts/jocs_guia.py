"""Guia comuna de les pàgines de Jocs i curiositats (Àlex, 20/12/2026).

Cada pàgina que és a GUIA rep, a més del que ja tenia:
  · «Abans de començar»: targeta plegable d'un altre color, sota el títol.
  · «Prova-ho»: tres reptes graduats amb la resposta plegada, abans de l'explicació.
  · «A la vida real» i «Per saber-ne més», al final.
build_jocs.py ho injecta des de pagina(); una pàgina que no és a GUIA queda igual.
"""

ETIQUETES = {
    "es": {"abans": "Antes de empezar", "que": "De qué va", "descobriras": "Qué vas a descubrir", "mates": "Las matemáticas",
           "nivell": "Nivel y tiempo", "prova": "Prueba esto", "graus": ("Fácil", "Medio", "Difícil"), "resposta": "Ver la respuesta",
           "vida": "En la vida real", "mes": "Para saber más", "classe": "Para clase", "pdf_a": "Práctica de aula (PDF)", "pdf_s": "Soluciones (PDF)", "fons": "La explicación a fondo"},
    "ca": {"abans": "Abans de començar", "que": "De què va", "descobriras": "Què descobriràs", "mates": "Les matemàtiques",
           "nivell": "Nivell i temps", "prova": "Prova-ho", "graus": ("Fàcil", "Mitjà", "Difícil"), "resposta": "Veure la resposta",
           "vida": "A la vida real", "mes": "Per saber-ne més", "classe": "Per a classe", "pdf_a": "Pràctica d'aula (PDF)", "pdf_s": "Solucions (PDF)", "fons": "L'explicació a fons"},
    "en": {"abans": "Before you start", "que": "What it is", "descobriras": "What you'll discover", "mates": "The maths",
           "nivell": "Level and time", "prova": "Try this", "graus": ("Easy", "Medium", "Hard"), "resposta": "Show the answer",
           "vida": "In real life", "mes": "Find out more", "classe": "For the classroom", "pdf_a": "Classroom worksheet (PDF)", "pdf_s": "Solutions (PDF)", "fons": "The full explanation"},
}

# Per pàgina (slug) i idioma: que, descobriras, mates, nivell, reptes [(pregunta, resposta)×3], vida [frases], mes [(text, url)].
GUIA = {
    "teorema-pick": {
        "es": {
            "que": "Un polígono con los vértices en los puntos de una trama. Su área se puede calcular sin medir nada: basta contar puntos.",
            "descobriras": "Que dos números, los puntos de dentro y los del borde, bastan para saber el área de cualquier polígono así, por raro que sea.",
            "mates": "Áreas de polígonos, triángulos y rectángulos; una fórmula que se comprueba con muchos casos antes de creérsela.",
            "nivell": "1.º y 2.º de ESO · 10 minutos",
            "reptes": [
                ("Dibuja un triángulo sin ningún punto dentro y sin más puntos en el borde que sus tres vértices. ¿Cuánto mide su área?",
                 "Medio cuadradito: I = 0 y B = 3, así que A = 0 + 3/2 − 1 = 1/2. Todos los triángulos así tienen la misma área, por alargados que sean."),
                ("Construye un polígono de área 5 que no tenga ningún punto dentro.",
                 "Con I = 0 la fórmula da A = B/2 − 1, así que hacen falta B = 12 puntos en el borde. Por ejemplo, un rectángulo de 1 × 5: tiene 12 puntos en el borde, ninguno dentro y área 5."),
                ("¿Se puede dibujar un triángulo equilátero con los tres vértices en la trama?",
                 "No. Por Pick, el área de un triángulo de la trama es un número entero o la mitad de uno. Pero un equilátero de lado l tiene área (√3/4)·l², y l² es un entero (por Pitágoras): el área sería un número irracional. Las dos cosas no pueden pasar a la vez."),
            ],
            "vida": ["Para medir superficies en mapas y planos se usan plantillas transparentes con una trama de puntos: se cuentan los puntos que caen dentro y se multiplica por el área que representa cada uno. Es la misma idea, contar en lugar de medir."],
        },
        "ca": {
            "que": "Un polígon amb els vèrtexs als punts d'una trama. La seva àrea es pot calcular sense mesurar res: n'hi ha prou de comptar punts.",
            "descobriras": "Que dos nombres, els punts de dins i els de la vora, n'hi ha prou per saber l'àrea de qualsevol polígon així, per estrany que sigui.",
            "mates": "Àrees de polígons, triangles i rectangles; una fórmula que es comprova amb molts casos abans de creure-se-la.",
            "nivell": "1r i 2n d'ESO · 10 minuts",
            "reptes": [
                ("Dibuixa un triangle sense cap punt a dins i sense més punts a la vora que els tres vèrtexs. Quant fa la seva àrea?",
                 "Mig quadradet: I = 0 i B = 3, així que A = 0 + 3/2 − 1 = 1/2. Tots els triangles així tenen la mateixa àrea, per allargats que siguin."),
                ("Construeix un polígon d'àrea 5 que no tingui cap punt a dins.",
                 "Amb I = 0 la fórmula dona A = B/2 − 1, així que calen B = 12 punts a la vora. Per exemple, un rectangle d'1 × 5: té 12 punts a la vora, cap a dins i àrea 5."),
                ("Es pot dibuixar un triangle equilàter amb els tres vèrtexs a la trama?",
                 "No. Per Pick, l'àrea d'un triangle de la trama és un nombre enter o la meitat d'un. Però un equilàter de costat l té àrea (√3/4)·l², i l² és un enter (per Pitàgores): l'àrea seria un nombre irracional. Les dues coses no poden passar alhora."),
            ],
            "vida": ["Per mesurar superfícies en mapes i plànols es fan servir plantilles transparents amb una trama de punts: es compten els punts que hi cauen a dins i es multiplica per l'àrea que representa cadascun. És la mateixa idea, comptar en lloc de mesurar."],
        },
        "en": {
            "que": "A polygon with its corners on the points of a grid. You can work out its area without measuring anything: just count points.",
            "descobriras": "That two numbers, the points inside and the points on the boundary, are enough to know the area of any such polygon, however odd its shape.",
            "mates": "Areas of polygons, triangles and rectangles; a formula you test on many cases before you believe it.",
            "nivell": "1st and 2nd ESO · 10 minutes",
            "reptes": [
                ("Draw a triangle with no points inside and no boundary points other than its three corners. What is its area?",
                 "Half a square: I = 0 and B = 3, so A = 0 + 3/2 − 1 = 1/2. Every triangle like that has the same area, however long and thin it is."),
                ("Build a polygon with area 5 and no points inside.",
                 "With I = 0 the formula gives A = B/2 − 1, so you need B = 12 points on the boundary. For example, a 1 × 5 rectangle: 12 boundary points, none inside, area 5."),
                ("Can you draw an equilateral triangle with all three corners on the grid?",
                 "No. By Pick, the area of a grid triangle is a whole number or half of one. But an equilateral triangle with side l has area (√3/4)·l², and l² is a whole number (by Pythagoras), so the area would be irrational. Both can't be true."),
            ],
            "vida": ["To measure areas on maps and plans, surveyors use transparent sheets with a grid of dots: count the dots that fall inside and multiply by the area each dot stands for. Same idea: count instead of measure."],
        },
    },
    "simpson": {
        "es": {
            "que": "Dos tratamientos, dos grupos de pacientes. Uno gana en cada grupo por separado y, al juntarlos, gana el otro.",
            "descobriras": "Que un total puede decir lo contrario que sus partes, y que antes de comparar porcentajes hay que mirar cuántos casos hay en cada grupo.",
            "mates": "Porcentajes, fracciones y medias ponderadas: el total no es la media de los porcentajes.",
            "nivell": "3.º y 4.º de ESO, bachillerato · 15 minutos",
            "reptes": [
                ("En los cálculos renales, ¿qué tratamiento funciona mejor con los cálculos pequeños? ¿Y con los grandes? ¿Y en el total?",
                 "A gana en los pequeños (93 % frente a 87 %) y en los grandes (73 % frente a 69 %), pero B gana en el total (83 % frente a 78 %)."),
                ("En «El tuyo», pon 50 casos de cada opción en cada grupo. ¿Puede seguir pasando la paradoja?",
                 "No. Si las dos opciones tienen los mismos casos en cada grupo, cada total es la media de sus dos porcentajes, y quien gana en los dos grupos gana también en la media. La paradoja necesita grupos de tamaños distintos."),
                ("Un médico no sabe aún si tu cálculo es grande o pequeño. ¿Qué tratamiento debería elegir?",
                 "A. B gana en el total solo porque se usó sobre todo en los casos fáciles (cálculos pequeños). El tamaño del cálculo decide a la vez qué tratamiento se da y cómo sale, así que la comparación justa es dentro de cada grupo."),
            ],
            "vida": ["En 1973, en la Universidad de California en Berkeley, se admitía en total a más hombres que mujeres. Mirando cada departamento, en la mayoría las mujeres tenían una tasa igual o mayor: se habían presentado más a los departamentos con menos plazas.",
                     "Pasa en ensayos médicos, en notas medias de centros y en estadísticas de cualquier tipo: siempre que los grupos tienen tamaños muy distintos."],
        },
        "ca": {
            "que": "Dos tractaments, dos grups de pacients. Un guanya a cada grup per separat i, quan es posen junts, guanya l'altre.",
            "descobriras": "Que un total pot dir el contrari que les seves parts, i que abans de comparar percentatges cal mirar quants casos hi ha a cada grup.",
            "mates": "Percentatges, fraccions i mitjanes ponderades: el total no és la mitjana dels percentatges.",
            "nivell": "3r i 4t d'ESO, batxillerat · 15 minuts",
            "reptes": [
                ("En els càlculs renals, quin tractament funciona millor amb els càlculs petits? I amb els grans? I en el total?",
                 "A guanya en els petits (93 % davant del 87 %) i en els grans (73 % davant del 69 %), però B guanya en el total (83 % davant del 78 %)."),
                ("A «El teu», posa 50 casos de cada opció a cada grup. Pot continuar passant la paradoxa?",
                 "No. Si les dues opcions tenen els mateixos casos a cada grup, cada total és la mitjana dels seus dos percentatges, i qui guanya als dos grups guanya també en la mitjana. La paradoxa necessita grups de mides diferents."),
                ("Una metgessa encara no sap si el teu càlcul és gran o petit. Quin tractament hauria de triar?",
                 "A. B guanya en el total només perquè es va fer servir sobretot en els casos fàcils (càlculs petits). La mida del càlcul decideix alhora quin tractament es dona i com surt, així que la comparació justa és dins de cada grup."),
            ],
            "vida": ["El 1973, a la Universitat de Califòrnia a Berkeley, s'admetia en total més homes que dones. Mirant cada departament, en la majoria les dones tenien una taxa igual o més alta: s'havien presentat més als departaments amb menys places.",
                     "Passa en assajos mèdics, en notes mitjanes de centres i en estadístiques de tota mena: sempre que els grups tenen mides molt diferents."],
        },
        "en": {
            "que": "Two treatments, two groups of patients. One wins in each group separately and, put together, the other one wins.",
            "descobriras": "That a total can say the opposite of its parts, and that before comparing percentages you have to look at how many cases each group has.",
            "mates": "Percentages, fractions and weighted means: the total is not the average of the percentages.",
            "nivell": "3rd and 4th ESO, BTL · 15 minutes",
            "reptes": [
                ("With kidney stones, which treatment works better for small stones? And for large ones? And overall?",
                 "A wins for small stones (93 % against 87 %) and for large ones (73 % against 69 %), but B wins overall (83 % against 78 %)."),
                ("In «Yours», give each option 50 cases in each group. Can the paradox still happen?",
                 "No. If both options have the same number of cases in each group, each total is the average of its two percentages, and whoever wins in both groups also wins on average. The paradox needs groups of different sizes."),
                ("A doctor doesn't know yet whether your stone is large or small. Which treatment should she choose?",
                 "A. B only wins overall because it was used mostly on the easy cases (small stones). The size of the stone decides both which treatment is given and how it turns out, so the fair comparison is within each group."),
            ],
            "vida": ["In 1973 the University of California, Berkeley, admitted a higher share of men than women overall. Department by department, in most of them women were admitted at an equal or higher rate: they had applied more to the departments with fewer places.",
                     "It happens in medical trials, in school league tables and in statistics of every kind, whenever the groups have very different sizes."],
        },
    },
    "catenaria": {
        "es": {
            "que": "Una cadena colgada de dos puntos. Parece una parábola, pero no lo es: es otra curva, la catenaria.",
            "descobriras": "En qué se distinguen la catenaria y la parábola, y por qué un arco con forma de cadena colgada, puesto cabeza abajo, se aguanta solo.",
            "mates": "Funciones y gráficas; la función exponencial (cosh x = (eˣ + e⁻ˣ)/2); comparar dos curvas que se parecen mucho.",
            "nivell": "Para todos; la fórmula, bachillerato · 10 minutos",
            "reptes": [
                ("Con la cadena más corta, activa la parábola. ¿Se distinguen? ¿Y con la más larga?",
                 "Con la cadena corta casi coinciden: cuando cuelga poco, la catenaria y la parábola se parecen muchísimo. Con la larga se separan en los lados: la catenaria baja más recta cerca de los extremos y es más plana abajo."),
                ("Sube un extremo mucho más que el otro. ¿Hacia dónde se va el punto más bajo de la cadena?",
                 "Hacia el extremo más bajo. Si la cadena va bastante tensa, el punto más bajo llega a ser el propio extremo: la curva es un trozo de una catenaria cuyo fondo queda fuera."),
                ("Ponla cabeza abajo. ¿Por qué un arco con esta forma no necesita contrafuertes que lo sujeten por los lados?",
                 "Colgada, cada eslabón solo tira del siguiente a lo largo de la curva. Cabeza abajo pasa lo mismo al revés: cada piedra solo empuja a la siguiente a lo largo del arco, sin fuerzas que lo abran. Por eso trabaja solo a compresión, que es lo que mejor aguanta la piedra."),
            ],
            "vida": ["Gaudí diseñó la iglesia de la Colonia Güell colgando cordeles con saquitos de peso y mirando la maqueta cabeza abajo: así salían arcos y pilares que solo trabajan a compresión. La maqueta original no se conserva; en la Sagrada Família hay una reproducción.",
                     "Los arcos del desván de la Pedrera son catenarias. También lo son, aproximadamente, los cables de la luz entre dos torres."],
        },
        "ca": {
            "que": "Una cadena penjada de dos punts. Sembla una paràbola, però no ho és: és una altra corba, la catenària.",
            "descobriras": "En què es distingeixen la catenària i la paràbola, i per què un arc amb forma de cadena penjada, posat de cap per avall, s'aguanta sol.",
            "mates": "Funcions i gràfiques; la funció exponencial (cosh x = (eˣ + e⁻ˣ)/2); comparar dues corbes que s'assemblen molt.",
            "nivell": "Per a tothom; la fórmula, batxillerat · 10 minuts",
            "reptes": [
                ("Amb la cadena més curta, activa la paràbola. Es distingeixen? I amb la més llarga?",
                 "Amb la cadena curta gairebé coincideixen: quan penja poc, la catenària i la paràbola s'assemblen moltíssim. Amb la llarga se separen als costats: la catenària baixa més recta a prop dels extrems i és més plana a baix."),
                ("Puja un extrem molt més que l'altre. Cap on se'n va el punt més baix de la cadena?",
                 "Cap a l'extrem més baix. Si la cadena va prou tibada, el punt més baix arriba a ser el mateix extrem: la corba és un tros d'una catenària que té el fons fora."),
                ("Posa-la de cap per avall. Per què un arc amb aquesta forma no necessita contraforts que l'aguantin pels costats?",
                 "Penjada, cada baula només estira la següent al llarg de la corba. De cap per avall passa el mateix al revés: cada pedra només empeny la següent al llarg de l'arc, sense forces que l'obrin. Per això treballa només a compressió, que és el que millor aguanta la pedra."),
            ],
            "vida": ["Gaudí va dissenyar l'església de la Colònia Güell penjant cordills amb saquets de pes i mirant la maqueta de cap per avall: així sortien arcs i pilars que només treballen a compressió. La maqueta original no es conserva; a la Sagrada Família n'hi ha una reproducció.",
                     "Els arcs de les golfes de la Pedrera són catenàries. També ho són, aproximadament, els cables de la llum entre dues torres."],
        },
        "en": {
            "que": "A chain hanging from two points. It looks like a parabola, but it isn't: it's a different curve, the catenary.",
            "descobriras": "How the catenary and the parabola differ, and why an arch shaped like a hanging chain, turned upside down, stands up on its own.",
            "mates": "Functions and graphs; the exponential function (cosh x = (eˣ + e⁻ˣ)/2); comparing two curves that look very alike.",
            "nivell": "For everyone; the formula, BTL · 10 minutes",
            "reptes": [
                ("With the shortest chain, turn on the parabola. Can you tell them apart? And with the longest?",
                 "With the short chain they almost match: when it sags only a little, the catenary and the parabola are very close. With the long one they separate at the sides: the catenary drops more steeply near the ends and is flatter at the bottom."),
                ("Raise one end much higher than the other. Where does the lowest point of the chain go?",
                 "Towards the lower end. If the chain is fairly tight, the lowest point becomes the end itself: the curve is a piece of a catenary whose bottom lies outside it."),
                ("Turn it upside down. Why doesn't an arch with this shape need buttresses to hold it at the sides?",
                 "Hanging, each link only pulls the next one along the curve. Upside down the same happens in reverse: each stone only pushes the next one along the arch, with no forces trying to spread it. So it works only in compression, which is what stone handles best."),
            ],
            "vida": ["Gaudí designed the church of the Colònia Güell by hanging strings with little bags of weight and looking at the model upside down: that gave him arches and columns that work only in compression. The original model is lost; there is a reproduction at the Sagrada Família.",
                     "The arches in the attic of La Pedrera are catenaries. So, roughly, are power lines between two pylons."],
        },
    },
}


# L'explicació a fons (Àlex, 20/12/2026: «una explicació matemàtica i física de qualitat»), per pàgina i idioma.
# HTML amb KaTeX: \( \) en línia i \[ \] destacada.
FONS = {
"teorema-pick": {
"es": r"""
<h3>Lo que dice</h3>
<p>Si un polígono sin agujeros tiene los vértices en puntos de la trama, con \(I\) puntos dentro y \(B\) en el borde, su área es</p>
\[A = I + \frac{B}{2} - 1.\]
<p>La demostración tiene cuatro pasos: ver que la fórmula se comporta como el área al pegar figuras, comprobarla en rectángulos, pasar a triángulos rectángulos y después a cualquier triángulo y a cualquier polígono.</p>
<h3>1. La fórmula suma como el área</h3>
<p>Llamemos \(f(P) = I + \tfrac{B}{2} - 1\). Pegamos dos polígonos \(P_1\) y \(P_2\) por un lado común que pasa por \(k\) puntos de la trama, contando los dos extremos. Los \(k-2\) puntos de en medio dejan de ser de borde y pasan a ser de dentro, y los dos extremos siguen en el borde pero se contaban dos veces:</p>
\[I = I_1 + I_2 + (k-2), \qquad B = B_1 + B_2 - 2k + 2.\]
<p>Sustituyendo,</p>
\[f(P) = I_1 + I_2 + k - 2 + \frac{B_1 + B_2}{2} - k + 1 - 1 = f(P_1) + f(P_2).\]
<p>Así que \(f\) se suma al pegar y, por lo mismo, se resta al quitar un trozo. Basta comprobar la fórmula en piezas sencillas.</p>
<h3>2. Rectángulos</h3>
<p>Un rectángulo de \(a \times b\) con los lados sobre la trama tiene \(I = (a-1)(b-1)\) y \(B = 2(a+b)\):</p>
\[f = ab - a - b + 1 + a + b - 1 = ab.\]
<h3>3. Triángulos rectángulos y cualquier triángulo</h3>
<p>La diagonal parte el rectángulo en dos triángulos rectángulos iguales. Como \(f\) suma, \(2f(T) = ab\) y \(f(T) = ab/2\), que es su área. Cualquier triángulo de la trama se obtiene de su rectángulo circunscrito quitándole como mucho tres triángulos rectángulos (y a veces un rectángulo): como \(f\) también resta, vale para todos los triángulos.</p>
<h3>4. Cualquier polígono</h3>
<p>Todo polígono se puede partir en triángulos con los vértices en los suyos, uniendo vértices por diagonales interiores. Pegando los triángulos uno a uno, la fórmula se cumple para el polígono entero.</p>
<h3>Cuándo deja de valer</h3>
<p>Con agujeros falla: un polígono con \(h\) agujeros cumple \(A = I + \tfrac{B}{2} - 1 + h\) (cada agujero «se lleva» un \(-1\)). Y en el espacio no hay nada parecido: el tetraedro de Reeve, con vértices \((0,0,0)\), \((1,0,0)\), \((0,1,0)\) y \((1,1,r)\), no tiene ningún punto de la trama aparte de sus vértices y su volumen es \(r/6\), tan grande como se quiera. Contar puntos no basta para saber el volumen.</p>
""",
"ca": r"""
<h3>Què diu</h3>
<p>Si un polígon sense forats té els vèrtexs en punts de la trama, amb \(I\) punts a dins i \(B\) a la vora, la seva àrea és</p>
\[A = I + \frac{B}{2} - 1.\]
<p>La demostració té quatre passos: veure que la fórmula es comporta com l'àrea quan s'enganxen figures, comprovar-la en rectangles, passar a triangles rectangles i després a qualsevol triangle i a qualsevol polígon.</p>
<h3>1. La fórmula suma com l'àrea</h3>
<p>Diguem \(f(P) = I + \tfrac{B}{2} - 1\). Enganxem dos polígons \(P_1\) i \(P_2\) per un costat comú que passa per \(k\) punts de la trama, comptant-ne els dos extrems. Els \(k-2\) punts del mig deixen de ser de la vora i passen a ser de dins, i els dos extrems continuen a la vora però es comptaven dues vegades:</p>
\[I = I_1 + I_2 + (k-2), \qquad B = B_1 + B_2 - 2k + 2.\]
<p>Substituint,</p>
\[f(P) = I_1 + I_2 + k - 2 + \frac{B_1 + B_2}{2} - k + 1 - 1 = f(P_1) + f(P_2).\]
<p>Així, \(f\) se suma quan s'enganxa i, pel mateix motiu, es resta quan es treu un tros. N'hi ha prou de comprovar la fórmula en peces senzilles.</p>
<h3>2. Rectangles</h3>
<p>Un rectangle d'\(a \times b\) amb els costats sobre la trama té \(I = (a-1)(b-1)\) i \(B = 2(a+b)\):</p>
\[f = ab - a - b + 1 + a + b - 1 = ab.\]
<h3>3. Triangles rectangles i qualsevol triangle</h3>
<p>La diagonal parteix el rectangle en dos triangles rectangles iguals. Com que \(f\) suma, \(2f(T) = ab\) i \(f(T) = ab/2\), que és la seva àrea. Qualsevol triangle de la trama s'obté del seu rectangle circumscrit traient-ne com a molt tres triangles rectangles (i de vegades un rectangle): com que \(f\) també resta, val per a tots els triangles.</p>
<h3>4. Qualsevol polígon</h3>
<p>Tot polígon es pot partir en triangles amb els vèrtexs en els seus, unint vèrtexs per diagonals interiors. Enganxant els triangles un a un, la fórmula es compleix per al polígon sencer.</p>
<h3>Quan deixa de valer</h3>
<p>Amb forats falla: un polígon amb \(h\) forats compleix \(A = I + \tfrac{B}{2} - 1 + h\) (cada forat «s'emporta» un \(-1\)). I a l'espai no hi ha res semblant: el tetràedre de Reeve, amb vèrtexs \((0,0,0)\), \((1,0,0)\), \((0,1,0)\) i \((1,1,r)\), no té cap punt de la trama a part dels vèrtexs i el seu volum és \(r/6\), tan gran com es vulgui. Comptar punts no n'hi ha prou per saber el volum.</p>
""",
"en": r"""
<h3>What it says</h3>
<p>If a polygon without holes has its corners on grid points, with \(I\) points inside and \(B\) on the boundary, its area is</p>
\[A = I + \frac{B}{2} - 1.\]
<p>The proof takes four steps: show that the formula behaves like area when shapes are glued together, check it on rectangles, then on right triangles, then on any triangle and any polygon.</p>
<h3>1. The formula adds up like area</h3>
<p>Write \(f(P) = I + \tfrac{B}{2} - 1\). Glue two polygons \(P_1\) and \(P_2\) along a common side that passes through \(k\) grid points, counting both ends. The \(k-2\) points in the middle stop being boundary points and become interior ones, and the two ends stay on the boundary but were counted twice:</p>
\[I = I_1 + I_2 + (k-2), \qquad B = B_1 + B_2 - 2k + 2.\]
<p>Substituting,</p>
\[f(P) = I_1 + I_2 + k - 2 + \frac{B_1 + B_2}{2} - k + 1 - 1 = f(P_1) + f(P_2).\]
<p>So \(f\) adds when you glue and, for the same reason, subtracts when you cut a piece off. It is enough to check the formula on simple pieces.</p>
<h3>2. Rectangles</h3>
<p>An \(a \times b\) rectangle with its sides on the grid has \(I = (a-1)(b-1)\) and \(B = 2(a+b)\):</p>
\[f = ab - a - b + 1 + a + b - 1 = ab.\]
<h3>3. Right triangles and any triangle</h3>
<p>The diagonal splits the rectangle into two equal right triangles. Since \(f\) adds, \(2f(T) = ab\) and \(f(T) = ab/2\), which is its area. Any grid triangle is its bounding rectangle minus at most three right triangles (and sometimes a rectangle): since \(f\) also subtracts, it holds for every triangle.</p>
<h3>4. Any polygon</h3>
<p>Every polygon can be cut into triangles with corners at its own corners, by joining them with interior diagonals. Gluing the triangles back one by one, the formula holds for the whole polygon.</p>
<h3>When it stops working</h3>
<p>It fails with holes: a polygon with \(h\) holes satisfies \(A = I + \tfrac{B}{2} - 1 + h\) (each hole “takes” a \(-1\)). And in space there is nothing like it: Reeve's tetrahedron, with corners \((0,0,0)\), \((1,0,0)\), \((0,1,0)\) and \((1,1,r)\), contains no grid points other than its corners, yet its volume is \(r/6\), as large as you like. Counting points does not tell you the volume.</p>
""",
},
"simpson": {
"es": r"""
<h3>El total es una media ponderada</h3>
<p>Si una opción tiene \(s_1\) éxitos de \(n_1\) casos en el grupo 1 y \(s_2\) de \(n_2\) en el grupo 2, su porcentaje total es</p>
\[\frac{s_1 + s_2}{n_1 + n_2} = w\,p_1 + (1-w)\,p_2, \qquad p_i = \frac{s_i}{n_i}, \quad w = \frac{n_1}{n_1 + n_2}.\]
<p>El total no es la media de \(p_1\) y \(p_2\): es un punto del segmento entre los dos, más cerca del grupo que tiene más casos. Y cada opción tiene su propio peso \(w\).</p>
<h3>Los números de los cálculos renales</h3>
<p>El tratamiento A se usó en 87 cálculos pequeños de 350 (\(w_A = 0{,}25\)) y el B en 270 de 350 (\(w_B = 0{,}77\)):</p>
\[A:\ 0{,}25 \cdot 93{,}1 + 0{,}75 \cdot 73{,}0 \approx 78{,}0\ \%, \qquad B:\ 0{,}77 \cdot 86{,}7 + 0{,}23 \cdot 68{,}8 \approx 82{,}6\ \%.\]
<p>A gana en los dos grupos, pero su total está cerca de su porcentaje en los cálculos grandes (los difíciles) y el de B, cerca de su porcentaje en los pequeños. Los segmentos se solapan y el orden se invierte.</p>
<h3>Cuándo no puede pasar</h3>
<p>Si las dos opciones tienen el mismo peso, \(w_A = w_B = w\), entonces de \(p_1^A > p_1^B\) y \(p_2^A > p_2^B\) sale</p>
\[w\,p_1^A + (1-w)\,p_2^A > w\,p_1^B + (1-w)\,p_2^B,\]
<p>y quien gana en cada grupo gana en el total. Por eso los ensayos clínicos reparten a los pacientes al azar: así los grupos quedan con proporciones parecidas en cada tratamiento.</p>
<h3>¿Qué comparación es la buena?</h3>
<p>Las matemáticas dicen que las dos cuentas son correctas; cuál responde a la pregunta depende de cómo se relacionan las variables. En los cálculos renales, el tamaño del cálculo influye a la vez en el tratamiento que se elige y en el resultado (es una variable de confusión): hay que comparar dentro de cada grupo, y A es mejor.</p>
<p>Si el grupo fuera una consecuencia del tratamiento (por ejemplo, la tensión arterial medida después de tomarlo), separar por grupos escondería parte del efecto y la comparación buena sería el total. Judea Pearl lo explica con diagramas causales: los datos solos no deciden, hace falta saber qué causa qué.</p>
""",
"ca": r"""
<h3>El total és una mitjana ponderada</h3>
<p>Si una opció té \(s_1\) èxits d'\(n_1\) casos al grup 1 i \(s_2\) d'\(n_2\) al grup 2, el seu percentatge total és</p>
\[\frac{s_1 + s_2}{n_1 + n_2} = w\,p_1 + (1-w)\,p_2, \qquad p_i = \frac{s_i}{n_i}, \quad w = \frac{n_1}{n_1 + n_2}.\]
<p>El total no és la mitjana de \(p_1\) i \(p_2\): és un punt del segment entre tots dos, més a prop del grup que té més casos. I cada opció té el seu propi pes \(w\).</p>
<h3>Els nombres dels càlculs renals</h3>
<p>El tractament A es va fer servir en 87 càlculs petits de 350 (\(w_A = 0{,}25\)) i el B en 270 de 350 (\(w_B = 0{,}77\)):</p>
\[A:\ 0{,}25 \cdot 93{,}1 + 0{,}75 \cdot 73{,}0 \approx 78{,}0\ \%, \qquad B:\ 0{,}77 \cdot 86{,}7 + 0{,}23 \cdot 68{,}8 \approx 82{,}6\ \%.\]
<p>A guanya als dos grups, però el seu total és a prop del seu percentatge en els càlculs grans (els difícils) i el de B, a prop del seu percentatge en els petits. Els segments se solapen i l'ordre s'inverteix.</p>
<h3>Quan no pot passar</h3>
<p>Si les dues opcions tenen el mateix pes, \(w_A = w_B = w\), aleshores de \(p_1^A > p_1^B\) i \(p_2^A > p_2^B\) surt</p>
\[w\,p_1^A + (1-w)\,p_2^A > w\,p_1^B + (1-w)\,p_2^B,\]
<p>i qui guanya a cada grup guanya en el total. Per això els assajos clínics reparteixen els pacients a l'atzar: així els grups queden amb proporcions semblants a cada tractament.</p>
<h3>Quina comparació és la bona?</h3>
<p>Les matemàtiques diuen que tots dos comptes són correctes; quin respon la pregunta depèn de com es relacionen les variables. En els càlculs renals, la mida del càlcul influeix alhora en el tractament que es tria i en el resultat (és una variable de confusió): cal comparar dins de cada grup, i A és millor.</p>
<p>Si el grup fos una conseqüència del tractament (per exemple, la tensió arterial mesurada després de prendre'l), separar per grups amagaria part de l'efecte i la comparació bona seria el total. Judea Pearl ho explica amb diagrames causals: les dades soles no decideixen, cal saber què causa què.</p>
""",
"en": r"""
<h3>The total is a weighted mean</h3>
<p>If an option has \(s_1\) successes out of \(n_1\) cases in group 1 and \(s_2\) out of \(n_2\) in group 2, its overall rate is</p>
\[\frac{s_1 + s_2}{n_1 + n_2} = w\,p_1 + (1-w)\,p_2, \qquad p_i = \frac{s_i}{n_i}, \quad w = \frac{n_1}{n_1 + n_2}.\]
<p>The total is not the average of \(p_1\) and \(p_2\): it is a point on the segment between them, closer to the group with more cases. And each option has its own weight \(w\).</p>
<h3>The kidney stone numbers</h3>
<p>Treatment A was used on 87 small stones out of 350 (\(w_A = 0.25\)) and B on 270 out of 350 (\(w_B = 0.77\)):</p>
\[A:\ 0.25 \cdot 93.1 + 0.75 \cdot 73.0 \approx 78.0\ \%, \qquad B:\ 0.77 \cdot 86.7 + 0.23 \cdot 68.8 \approx 82.6\ \%.\]
<p>A wins in both groups, but its total sits close to its rate on large stones (the hard cases) and B's close to its rate on small ones. The segments overlap and the order flips.</p>
<h3>When it cannot happen</h3>
<p>If both options have the same weight, \(w_A = w_B = w\), then from \(p_1^A > p_1^B\) and \(p_2^A > p_2^B\) we get</p>
\[w\,p_1^A + (1-w)\,p_2^A > w\,p_1^B + (1-w)\,p_2^B,\]
<p>so whoever wins in each group wins overall. That is why clinical trials assign patients at random: the groups end up in similar proportions for each treatment.</p>
<h3>Which comparison is the right one?</h3>
<p>The maths says both calculations are correct; which one answers the question depends on how the variables are related. With kidney stones, the size of the stone affects both the treatment chosen and the outcome (it is a confounder): you compare within each group, and A is better.</p>
<p>If the group were a consequence of the treatment (say, blood pressure measured after taking it), splitting by group would hide part of the effect and the right comparison would be the total. Judea Pearl explains this with causal diagrams: the data alone don't decide, you need to know what causes what.</p>
""",
},
"catenaria": {
"es": r"""
<h3>Las fuerzas sobre un trozo de cadena</h3>
<p>Toma el trozo de cadena que va desde el punto más bajo hasta un punto cualquiera, de longitud \(s\). La cadena tiene una masa \(\lambda\) por metro, así que ese trozo pesa \(\lambda g s\). Sobre él actúan tres fuerzas: su peso, la tensión \(T_0\) en el punto más bajo, que es horizontal, y la tensión \(T\) en el otro extremo, que va en la dirección de la cadena (forma un ángulo \(\theta\) con la horizontal). Como está quieto, se equilibran:</p>
\[T\cos\theta = T_0, \qquad T\sin\theta = \lambda g s.\]
<p>Dividiendo, la pendiente de la cadena en ese punto es</p>
\[y' = \tan\theta = \frac{s}{a}, \qquad a = \frac{T_0}{\lambda g}.\]
<p>El número \(a\) tiene unidades de longitud: es la tensión del punto más bajo medida en metros de cadena. Con la cadena tensa, \(a\) es grande y la curva, plana.</p>
<h3>La ecuación y su solución</h3>
<p>Al avanzar \(dx\), la cadena crece \(ds = \sqrt{1 + y'^2}\,dx\). Derivando \(y' = s/a\):</p>
\[y'' = \frac{1}{a}\sqrt{1 + y'^2}.\]
<p>Con \(u = y'\) se separan las variables: \(\dfrac{du}{\sqrt{1+u^2}} = \dfrac{dx}{a}\), y como una primitiva de la izquierda es \(\operatorname{arsinh} u\) y en el punto más bajo \(u = 0\),</p>
\[y' = \sinh\frac{x}{a}, \qquad y = a\cosh\frac{x}{a}, \qquad \cosh t = \frac{e^t + e^{-t}}{2}.\]
<p>Dos consecuencias bonitas: la longitud de cadena desde el fondo es \(s = a\sinh(x/a)\), y la tensión en cada punto es \(T = T_0\cosh(x/a) = \lambda g\,y\). La tensión en un punto es justo el peso de un trozo de cadena que colgara desde allí hasta la recta \(y = 0\).</p>
<h3>Por qué se parece tanto a una parábola</h3>
<p>Desarrollando, \(\cosh t = 1 + \dfrac{t^2}{2} + \dfrac{t^4}{24} + \cdots\), así que cerca del fondo</p>
\[y \approx a + \frac{x^2}{2a},\]
<p>una parábola. La diferencia aparece con el término \(t^4\), cuando la cadena cuelga mucho. La parábola también sale de la física, pero de otra carga: es la forma del cable de un puente colgante, que aguanta un tablero con el mismo peso por cada metro en horizontal. La catenaria lleva el mismo peso por cada metro de cadena.</p>
<h3>El arco: la misma cuenta, al revés</h3>
<p>En la cadena, cada eslabón tira del siguiente en la dirección de la curva: solo hay tracción, nada que la doble. Si se le da la vuelta, las fuerzas cambian de sentido y cada piedra empuja a la siguiente en la dirección del arco: solo hay compresión. La línea por donde pasan las fuerzas coincide con el eje del arco, que no tiende a doblarse ni a abrirse. Robert Hooke lo escribió en 1675 en forma de anagrama latino: «como cuelga el hilo flexible, así, invertido, se sostendrá el arco rígido».</p>
""",
"ca": r"""
<h3>Les forces sobre un tros de cadena</h3>
<p>Pren el tros de cadena que va del punt més baix fins a un punt qualsevol, de longitud \(s\). La cadena té una massa \(\lambda\) per metre, així que aquest tros pesa \(\lambda g s\). Hi actuen tres forces: el seu pes, la tensió \(T_0\) al punt més baix, que és horitzontal, i la tensió \(T\) a l'altre extrem, que va en la direcció de la cadena (forma un angle \(\theta\) amb l'horitzontal). Com que està quiet, s'equilibren:</p>
\[T\cos\theta = T_0, \qquad T\sin\theta = \lambda g s.\]
<p>Dividint, el pendent de la cadena en aquest punt és</p>
\[y' = \tan\theta = \frac{s}{a}, \qquad a = \frac{T_0}{\lambda g}.\]
<p>El nombre \(a\) té unitats de longitud: és la tensió del punt més baix mesurada en metres de cadena. Amb la cadena tibada, \(a\) és gran i la corba, plana.</p>
<h3>L'equació i la seva solució</h3>
<p>En avançar \(dx\), la cadena creix \(ds = \sqrt{1 + y'^2}\,dx\). Derivant \(y' = s/a\):</p>
\[y'' = \frac{1}{a}\sqrt{1 + y'^2}.\]
<p>Amb \(u = y'\) se separen les variables: \(\dfrac{du}{\sqrt{1+u^2}} = \dfrac{dx}{a}\), i com que una primitiva de l'esquerra és \(\operatorname{arsinh} u\) i al punt més baix \(u = 0\),</p>
\[y' = \sinh\frac{x}{a}, \qquad y = a\cosh\frac{x}{a}, \qquad \cosh t = \frac{e^t + e^{-t}}{2}.\]
<p>Dues conseqüències boniques: la longitud de cadena des del fons és \(s = a\sinh(x/a)\), i la tensió a cada punt és \(T = T_0\cosh(x/a) = \lambda g\,y\). La tensió en un punt és just el pes d'un tros de cadena que pengés des d'allà fins a la recta \(y = 0\).</p>
<h3>Per què s'assembla tant a una paràbola</h3>
<p>Desenvolupant, \(\cosh t = 1 + \dfrac{t^2}{2} + \dfrac{t^4}{24} + \cdots\), així que a prop del fons</p>
\[y \approx a + \frac{x^2}{2a},\]
<p>una paràbola. La diferència apareix amb el terme \(t^4\), quan la cadena penja molt. La paràbola també surt de la física, però d'una altra càrrega: és la forma del cable d'un pont penjant, que aguanta un tauler amb el mateix pes per cada metre en horitzontal. La catenària porta el mateix pes per cada metre de cadena.</p>
<h3>L'arc: el mateix compte, al revés</h3>
<p>A la cadena, cada baula estira la següent en la direcció de la corba: només hi ha tracció, res que la doblegui. Si se li dona la volta, les forces canvien de sentit i cada pedra empeny la següent en la direcció de l'arc: només hi ha compressió. La línia per on passen les forces coincideix amb l'eix de l'arc, que no tendeix a doblegar-se ni a obrir-se. Robert Hooke ho va escriure el 1675 en forma d'anagrama llatí: «com penja el fil flexible, així, invertit, s'aguantarà l'arc rígid».</p>
""",
"en": r"""
<h3>The forces on a piece of chain</h3>
<p>Take the piece of chain from the lowest point to any other point, of length \(s\). The chain has mass \(\lambda\) per metre, so that piece weighs \(\lambda g s\). Three forces act on it: its weight, the tension \(T_0\) at the lowest point, which is horizontal, and the tension \(T\) at the other end, which points along the chain (at an angle \(\theta\) to the horizontal). Since it is at rest, they balance:</p>
\[T\cos\theta = T_0, \qquad T\sin\theta = \lambda g s.\]
<p>Dividing, the slope of the chain at that point is</p>
\[y' = \tan\theta = \frac{s}{a}, \qquad a = \frac{T_0}{\lambda g}.\]
<p>The number \(a\) is a length: the tension at the lowest point measured in metres of chain. With a tight chain, \(a\) is large and the curve is flat.</p>
<h3>The equation and its solution</h3>
<p>Moving along by \(dx\), the chain grows by \(ds = \sqrt{1 + y'^2}\,dx\). Differentiating \(y' = s/a\):</p>
\[y'' = \frac{1}{a}\sqrt{1 + y'^2}.\]
<p>With \(u = y'\) the variables separate: \(\dfrac{du}{\sqrt{1+u^2}} = \dfrac{dx}{a}\), and since an antiderivative of the left side is \(\operatorname{arsinh} u\) and \(u = 0\) at the lowest point,</p>
\[y' = \sinh\frac{x}{a}, \qquad y = a\cosh\frac{x}{a}, \qquad \cosh t = \frac{e^t + e^{-t}}{2}.\]
<p>Two nice consequences: the length of chain from the bottom is \(s = a\sinh(x/a)\), and the tension at each point is \(T = T_0\cosh(x/a) = \lambda g\,y\). The tension at a point is exactly the weight of a piece of chain hanging from there down to the line \(y = 0\).</p>
<h3>Why it looks so much like a parabola</h3>
<p>Expanding, \(\cosh t = 1 + \dfrac{t^2}{2} + \dfrac{t^4}{24} + \cdots\), so near the bottom</p>
\[y \approx a + \frac{x^2}{2a},\]
<p>a parabola. The difference comes from the \(t^4\) term, when the chain sags a lot. The parabola also comes from physics, but from a different load: it is the shape of the cable of a suspension bridge, which carries a deck with the same weight per metre measured horizontally. The catenary carries the same weight per metre of chain.</p>
<h3>The arch: the same sum, upside down</h3>
<p>In the chain, each link pulls the next one along the curve: there is only tension, nothing that bends it. Turn it over and the forces reverse, so each stone pushes the next one along the arch: there is only compression. The line the forces follow is the centre line of the arch, which has no tendency to bend or spread. Robert Hooke wrote it in 1675 as a Latin anagram: “as hangs the flexible line, so but inverted will stand the rigid arch”.</p>
""",
},
}


# Per saber-ne més: els mateixos enlaços a les tres versions, cadascun amb l'etiqueta del seu idioma
# (Àlex, 20/12/2026). (títol en l'idioma del recurs, url, idioma). Primer surten els de l'idioma de la pàgina.
MES = {
    "teorema-pick": [
        ("Teorema de Pick (Wikipedia)", "https://es.wikipedia.org/wiki/Teorema_de_Pick", "es"),
        ("La característica d'Euler. La fórmula de Pick (Fes Matemàtiques!, UAB)", "https://www.uab.cat/Document/FM_Pick.pdf", "ca"),
        ("Pick's theorem (Wikipedia)", "https://en.wikipedia.org/wiki/Pick%27s_theorem", "en"),
        ("Proving Pick's Theorem (PBS Infinite Series)", "https://www.pbs.org/video/proving-picks-theorem-ejh5sm/", "en"),
    ],
    "simpson": [
        ("La paradoja de Simpson (revista Suma, 2012)", "https://revistasuma.fespm.es/sites/revistasuma.fespm.es/IMG/pdf/71/019-026.pdf", "es"),
        ("Paradoja de Simpson (Wikipedia)", "https://es.wikipedia.org/wiki/Paradoja_de_Simpson", "es"),
        ("Simpson's paradox (Wikipedia)", "https://en.wikipedia.org/wiki/Simpson%27s_paradox", "en"),
        ("Simpson's Paradox (Stanford Encyclopedia of Philosophy)", "https://plato.stanford.edu/entries/paradox-simpson/", "en"),
    ],
    "catenaria": [
        ("Catenaria (Wikipedia)", "https://es.wikipedia.org/wiki/Catenaria", "es"),
        ("La maqueta polifunicular de Gaudí (Sagrada Família)", "https://sagradafamilia.org/es/-/la-basilica-firma-un-convenio-para-difundir-la-maqueta-polifunicular", "es"),
        ("Catenària (Viquipèdia)", "https://ca.wikipedia.org/wiki/Caten%C3%A0ria", "ca"),
        ("La maqueta polifunicular de Gaudí (Sagrada Família)", "https://sagradafamilia.org/ca/-/la-basilica-firma-un-convenio-para-difundir-la-maqueta-polifunicular", "ca"),
        ("Catenary (Wikipedia)", "https://en.wikipedia.org/wiki/Catenary", "en"),
    ],
}


def enllacos(lang, slug):
    ordre = [lang] + [l for l in ("es", "ca", "en") if l != lang]
    ll = sorted(MES.get(slug, []), key=lambda x: ordre.index(x[2]))
    return "".join(f'\n        <li><span class="jc-llengua">{l.upper()}</span> <a href="{u}" target="_blank" rel="noopener" hreflang="{l}">{t}</a></li>' for t, u, l in ll)


def _slug(path):
    """De /docencia/juegos/<slug>/ treu <slug>; si no és una pàgina de joc, None."""
    parts = [p for p in path.strip("/").split("/") if p]
    return parts[2] if len(parts) == 3 and parts[:2] == ["docencia", "juegos"] else None


def targeta(lang, g):
    e = ETIQUETES[lang]
    files = "".join(f'\n        <div><dt>{e[k]}</dt><dd>{g[k]}</dd></div>' for k in ("que", "descobriras", "mates", "nivell"))
    return f"""
    <details class="jc-guia" open data-guia>
      <summary>{e["abans"]}</summary>
      <dl>{files}
      </dl>
    </details>
    <script>(function(){{var d=document.currentScript.previousElementSibling,k="jc-guia:"+location.pathname.replace(/^\\/(ca|en)\\//,"/");try{{if(localStorage.getItem(k)==="0")d.open=false;d.addEventListener("toggle",function(){{localStorage.setItem(k,d.open?"1":"0");}});}}catch(e){{}}}})();</script>
"""


def reptes(lang, g):
    e = ETIQUETES[lang]
    items = []
    for grau, (preg, resp) in zip(e["graus"], g["reptes"]):
        items.append(f"""        <li><span class="jc-grau">{grau}</span> {preg}
          <details><summary>{e["resposta"]}</summary><p>{resp}</p></details></li>""")
    return f"""
    <section class="jc-prova">
      <h2>{e["prova"]}</h2>
      <ol>
{chr(10).join(items)}
      </ol>
    </section>
"""


KATEX = """
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css" integrity="sha384-n8MVd4RsNIU0tAv4ct0nTaAbDJwPJzDEaqSD1odI+WdtXRGWt2kTvGFasHpSy3SV" crossorigin="anonymous">
    <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js" integrity="sha384-XjKyOOlGwcjNTAIQHIpgOno0Hl1YQqzUOEleOLALmuqehneUG+vnGctmUb0ZY0l8" crossorigin="anonymous"></script>
    <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js" integrity="sha384-+VBxd3r6XgURycqtZ117nYw44OOcIax56Z4dCRWbxyPt0Koah1uHoK0o4+/RRE05" crossorigin="anonymous" onload="document.querySelectorAll('.jc-fons').forEach(function(e){renderMathInElement(e,{delimiters:[{left:'\\\\[',right:'\\\\]',display:true},{left:'\\\\(',right:'\\\\)',display:false}],throwOnError:false});})"></script>
"""


def fons(lang, html):
    e = ETIQUETES[lang]
    return f"""
    <details class="dn-regles jc-fons">
      <summary>{e["fons"]}</summary>
{html}
    </details>
""" + KATEX


# La pràctica d'aula en PDF (scripts/build_practiques.py): què és, per pàgina i idioma.
PDF = {"es": ("practica-aula", "soluciones"), "ca": ("practica-aula", "solucions"), "en": ("classroom-worksheet", "solutions")}
CLASSE = {
    "teorema-pick": {
        "es": "Una sesión de 1.º o 2.º de ESO para descubrir la fórmula en lugar de recibirla: contar puntos en figuras dibujadas, buscar la regla con tablas, retos sobre la trama y una figura con agujero donde la fórmula falla.",
        "ca": "Una sessió d'1r o 2n d'ESO per descobrir la fórmula en lloc de rebre-la: comptar punts en figures dibuixades, buscar la regla amb taules, reptes sobre la trama i una figura amb forat on la fórmula falla.",
        "en": "One lesson for 1st and 2nd ESO to discover the formula instead of being given it: count points on drawn shapes, find the rule with tables, challenges on the grid and a shape with a hole where the formula fails.",
    },
    "simpson": {
        "es": "Una sesión de 4.º de ESO o bachillerato: calcular los porcentajes del estudio de los cálculos renales, ver el total como media ponderada, un caso de baloncesto, construir una paradoja propia y discutir qué comparación es la justa.",
        "ca": "Una sessió de 4t d'ESO o batxillerat: calcular els percentatges de l'estudi dels càlculs renals, veure el total com a mitjana ponderada, un cas de bàsquet, construir una paradoxa pròpia i discutir quina comparació és la justa.",
        "en": "One lesson for 4th ESO or BTL: work out the percentages from the kidney stone study, see the total as a weighted mean, a basketball case, build a paradox of your own and discuss which comparison is fair.",
    },
}


def classe(lang, slug):
    t = CLASSE.get(slug, {}).get(lang)
    if not t:
        return ""
    e = ETIQUETES[lang]
    base, suf = PDF[lang]
    return f"""
      <h2>{e["classe"]}</h2>
      <p>{t}</p>
      <p class="jc-pdfs"><a class="btn btn-secondary" href="{base}.pdf" download>{e["pdf_a"]}</a> <a class="btn btn-secondary" href="{base}-{suf}.pdf" download>{e["pdf_s"]}</a></p>"""


def final(lang, g, slug=""):
    e = ETIQUETES[lang]
    cl = classe(lang, slug)
    vida = "".join(f"\n      <p>{x}</p>" for x in g["vida"])
    mes = enllacos(lang, slug)
    return f"""
    <section class="jc-extra">
{cl}
      <h2>{e["vida"]}</h2>{vida}
      <h2>{e["mes"]}</h2>
      <ul class="jc-mes">{mes}
      </ul>
    </section>
"""


def aplica(lang, path, cos):
    """Afegeix la guia a una pàgina de joc si és a GUIA; si no, torna el cos igual."""
    g = GUIA.get(_slug(path) or "", {}).get(lang)
    if not g:
        return cos
    cap = cos.find('class="page-header dn-cap"')
    fi = cos.find("</div>", cap) + len("</div>") if cap >= 0 else 0
    cos = cos[:fi] + targeta(lang, g) + cos[fi:]
    plec = cos.find('\n    <details class="dn-regles">')
    cos = (cos[:plec] + reptes(lang, g) + cos[plec:]) if plec >= 0 else cos + reptes(lang, g)
    h = FONS.get(_slug(path), {}).get(lang)
    return cos + (fons(lang, h) if h else "") + final(lang, g, _slug(path))


# Les seccions es completen en mòduls a part (un per secció del hub).
for _m in ("guia_calc", "guia_acert1", "guia_acert2", "guia_estr", "guia_geo1", "guia_geo2", "guia_teo", "guia_num1", "guia_num2", "guia_fis1", "guia_fis2"):
    _mod = __import__(_m)
    GUIA.update(_mod.GUIA)
    FONS.update(_mod.FONS)
    MES.update(_mod.MES)
    CLASSE.update(getattr(_mod, "CLASSE", {}))
for _m in ("practiques_prob", "practiques_num", "practiques_jocs", "practiques_geo"):
    CLASSE.update(__import__(_m).CLASSE)
