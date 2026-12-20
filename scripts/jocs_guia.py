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
           "vida": "En la vida real", "mes": "Para saber más"},
    "ca": {"abans": "Abans de començar", "que": "De què va", "descobriras": "Què descobriràs", "mates": "Les matemàtiques",
           "nivell": "Nivell i temps", "prova": "Prova-ho", "graus": ("Fàcil", "Mitjà", "Difícil"), "resposta": "Veure la resposta",
           "vida": "A la vida real", "mes": "Per saber-ne més"},
    "en": {"abans": "Before you start", "que": "What it is", "descobriras": "What you'll discover", "mates": "The maths",
           "nivell": "Level and time", "prova": "Try this", "graus": ("Easy", "Medium", "Hard"), "resposta": "Show the answer",
           "vida": "In real life", "mes": "Find out more"},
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
            "mes": [("Teorema de Pick (Wikipedia)", "https://es.wikipedia.org/wiki/Teorema_de_Pick")],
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
            "mes": [("Teorema de Pick (Wikipedia, en castellà)", "https://es.wikipedia.org/wiki/Teorema_de_Pick")],
        },
        "en": {
            "que": "A polygon with its corners on the points of a grid. You can work out its area without measuring anything: just count points.",
            "descobriras": "That two numbers, the points inside and the points on the boundary, are enough to know the area of any such polygon, however odd its shape.",
            "mates": "Areas of polygons, triangles and rectangles; a formula you test on many cases before you believe it.",
            "nivell": "Years 7 and 8 · 10 minutes",
            "reptes": [
                ("Draw a triangle with no points inside and no boundary points other than its three corners. What is its area?",
                 "Half a square: I = 0 and B = 3, so A = 0 + 3/2 − 1 = 1/2. Every triangle like that has the same area, however long and thin it is."),
                ("Build a polygon with area 5 and no points inside.",
                 "With I = 0 the formula gives A = B/2 − 1, so you need B = 12 points on the boundary. For example, a 1 × 5 rectangle: 12 boundary points, none inside, area 5."),
                ("Can you draw an equilateral triangle with all three corners on the grid?",
                 "No. By Pick, the area of a grid triangle is a whole number or half of one. But an equilateral triangle with side l has area (√3/4)·l², and l² is a whole number (by Pythagoras), so the area would be irrational. Both can't be true."),
            ],
            "vida": ["To measure areas on maps and plans, surveyors use transparent sheets with a grid of dots: count the dots that fall inside and multiply by the area each dot stands for. Same idea: count instead of measure."],
            "mes": [("Pick's theorem (Wikipedia)", "https://en.wikipedia.org/wiki/Pick%27s_theorem"),
                    ("Proving Pick's Theorem (PBS Infinite Series)", "https://www.pbs.org/video/proving-picks-theorem-ejh5sm/")],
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
            "mes": [("Paradoja de Simpson (Wikipedia)", "https://es.wikipedia.org/wiki/Paradoja_de_Simpson")],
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
            "mes": [("Paradoxa de Simpson (Wikipedia, en castellà)", "https://es.wikipedia.org/wiki/Paradoja_de_Simpson")],
        },
        "en": {
            "que": "Two treatments, two groups of patients. One wins in each group separately and, put together, the other one wins.",
            "descobriras": "That a total can say the opposite of its parts, and that before comparing percentages you have to look at how many cases each group has.",
            "mates": "Percentages, fractions and weighted means: the total is not the average of the percentages.",
            "nivell": "Years 9 to 13 · 15 minutes",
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
            "mes": [("Simpson's paradox (Wikipedia)", "https://en.wikipedia.org/wiki/Simpson%27s_paradox")],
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
            "mes": [("Catenaria (Wikipedia)", "https://es.wikipedia.org/wiki/Catenaria"),
                    ("La maqueta polifunicular de Gaudí (Sagrada Família)", "https://sagradafamilia.org/es/-/la-basilica-firma-un-convenio-para-difundir-la-maqueta-polifunicular")],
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
            "mes": [("Catenària (Wikipedia, en castellà)", "https://es.wikipedia.org/wiki/Catenaria"),
                    ("La maqueta polifunicular de Gaudí (Sagrada Família)", "https://sagradafamilia.org/ca/-/la-basilica-firma-un-convenio-para-difundir-la-maqueta-polifunicular")],
        },
        "en": {
            "que": "A chain hanging from two points. It looks like a parabola, but it isn't: it's a different curve, the catenary.",
            "descobriras": "How the catenary and the parabola differ, and why an arch shaped like a hanging chain, turned upside down, stands up on its own.",
            "mates": "Functions and graphs; the exponential function (cosh x = (eˣ + e⁻ˣ)/2); comparing two curves that look very alike.",
            "nivell": "For everyone; the formula, Years 12 and 13 · 10 minutes",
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
            "mes": [("Catenary (Wikipedia)", "https://en.wikipedia.org/wiki/Catenary"),
                    ("Gaudí's polyfunicular model (Sagrada Família, in Spanish)", "https://sagradafamilia.org/es/-/la-basilica-firma-un-convenio-para-difundir-la-maqueta-polifunicular")],
        },
    },
}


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
    <script>(function(){{var d=document.currentScript.previousElementSibling,k="jc-guia:"+location.pathname.replace(/^\/(ca|en)\//,"/");try{{if(localStorage.getItem(k)==="0")d.open=false;d.addEventListener("toggle",function(){{localStorage.setItem(k,d.open?"1":"0");}});}}catch(e){{}}}})();</script>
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


def final(lang, g):
    e = ETIQUETES[lang]
    vida = "".join(f"\n      <p>{x}</p>" for x in g["vida"])
    mes = "".join(f'\n        <li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for t, u in g["mes"])
    return f"""
    <section class="jc-extra">
      <h2>{e["vida"]}</h2>{vida}
      <h2>{e["mes"]}</h2>
      <ul>{mes}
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
    return cos + final(lang, g)
