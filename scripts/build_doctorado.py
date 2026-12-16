#!/usr/bin/env python3
"""build_doctorado.py — La portada del doctorado en formato arxiu (es/ca/en).

Reescribe el <main> de doctorado/index.html, ca/doctorado/index.html y
en/doctorado/index.html: cabecera, franja de datos y un arxiu con el índice a
la izquierda (Paper 1, Paper 2, líneas de trabajo, publicaciones y charlas,
cronología, bibliografía y visualizaciones) y la ficha elegida a la derecha.
La elección va en la dirección (#paper-1) y la gestiona assets/js/divulgacio.js,
el mismo script que el arxiu de Divulgación.

La cronología de la ficha sale de assets/data/cronologia-doctorado.json (la
misma fuente que /doctorado/cronologia/). Edita los textos aquí y re-ejecuta.
"""
import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
CRONO = json.loads((REPO / "assets/data/cronologia-doctorado.json").read_text())
N_BIB = len(re.findall(r'class="bib-body"', (REPO / "doctorado/bibliografia/index.html").read_text()))

ARXIV = "https://arxiv.org/abs/2606.02621"
PDF = "/doctorado/papers/fibonacci-collatz/paper.pdf"
JAUME = "https://scholar.google.com/citations?user=1jJ7GscAAAAJ&amp;hl=es"
UPC = "https://doctorat.upc.edu/ca/programes/matematica-aplicada"

# Iconos de línea del índice (mismo trazo que el resto de arxius).
def ic(path):
    return ('<svg class="arx-ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + path + '</svg>')

IC = {
    "paper-1": ic('<path d="M14 3H6a1 1 0 0 0-1 1v16a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/>'),
    "paper-2": ic('<path d="M4 20h4L19 9a2.8 2.8 0 0 0-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>'),
    "lineas": ic('<circle cx="6" cy="6" r="2"/><circle cx="18" cy="6" r="2"/><circle cx="6" cy="18" r="2"/><circle cx="18" cy="18" r="2"/><path d="M8 6h8M6 8v8M18 8v8M8 18h8"/>'),
    "publicaciones": ic('<path d="M3 21h18M6 18V10M10 18V10M14 18V10M18 18V10M12 3l9 5H3z"/>'),
    "cronologia": ic('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
    "bibliografia": ic('<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 21a2 2 0 0 1 2-2h13v2z"/>'),
    "visualizaciones": ic('<path d="M3 3v18h18"/><path d="M7 15l4-5 3 3 5-7"/>'),
}

T = {
"es": {
  "p": "/", "crumb": "Inicio", "here": "Doctorado", "slabel": "Investigación doctoral",
  "h1": "Conjetura de Collatz y dinámica simbólica",
  "intro": "Estudio la conjetura de Collatz combinando teoría de números y dinámica simbólica. La idea central es codificar las órbitas del mapa acelerado $T$ como palabras sobre un alfabeto finito y como caminos en un grafo dirigido módulo 6: cada entero se traduce en una sucesión de símbolos y cada iteración, en una transición admisible del grafo. Así, una pregunta aritmética se convierte en el estudio de un sistema simbólico —un <em>subshift</em> de tipo finito—, donde el grafo de transiciones, sus componentes fuertemente conexas y las palabras admisibles producen resultados exactos. La dirección a largo plazo es caracterizar por completo los ciclos de $T$ y de sus generalizaciones $T_D$ desde esta lente simbólica.",
  "datos": [("Programa", f'<a href="{UPC}" target="_blank" rel="noopener">Matemática Aplicada &mdash; UPC</a>'),
            ("Director", f'<a href="{JAUME}" target="_blank" rel="noopener">Dr. Jaume Franch</a>'),
            ("Periodo", 'Abril 2026 &ndash; 2033 <span style="color:var(--text-faint)">(prev.)</span>'),
            ("Área", "Teoría de números &middot; Dinámica simbólica"),
            ("Estado", "Paper 1 en arXiv &middot; preparando el Paper 2")],
  "nav": "Secciones del doctorado", "g1": "Investigación", "g2": "Recorrido y recursos", "torna": "‹ Todo",
  "items": {"paper-1": ("Paper 1", "arXiv · v4"), "paper-2": ("Paper 2", "en preparación"),
            "lineas": ("Líneas de trabajo", "4"), "publicaciones": ("Publicaciones y charlas", "1"),
            "cronologia": ("Cronología", "2026–2033"), "bibliografia": ("Bibliografía", str(N_BIB)),
            "visualizaciones": ("Visualizaciones", "")},
  "p1_lab": "Paper 1 · preprint", "p1_meta": "Manuel-Alejandro Reyes Jiménez &middot; math.NT &middot; 25 páginas",
  "p1_res": "Demuestra que para cada $m\\ge1$, exactamente $F(m+1)$ enteros impares en $\\{1,\\ldots,2^m\\}$ tienen una órbita bajo $T$ que evita la clase de residuos $4\\pmod{6}$ durante los pasos $2,\\ldots,m$, donde $F(m+1)$ es el $(m+1)$-ésimo número de Fibonacci; la proporción decae a ritmo $(\\varphi/2)^m$. La demostración usa el grafo dirigido $G$ de transiciones de Collatz módulo 6 y su única componente fuertemente conexa absorbente.",
  "h_res": "Resultados principales",
  "res": [("Teorema 1", "Teorema de Fibonacci", "Exactamente $F(m+1)$ enteros impares en $\\{1,\\ldots,2^m\\}$ tienen trayectoria que evita el residuo $4\\pmod{6}$ en los pasos $2,\\ldots,m$. La proporción decae como $(\\varphi/2)^m \\to 0$."),
          ("Teorema 2", "Biyección $\\Psi_m$", "Construcción explícita de una biyección entre $\\{1,\\ldots,6\\cdot2^m\\}$ y los caminos dirigidos de $m$ aristas en el grafo $G$ mod 6."),
          ("Corolario", "Ciclos y residuo 2", "Todo ciclo positivo de $T$ debe visitar $2\\pmod{6}$. Por la identidad de conservación de flujo en $G$, esto supone más del 18&thinsp;% de los pasos de cualquier ciclo.")],
  "h_ver": "Versiones en arXiv",
  "ver": [("v1", "28 mayo 2026", "Primera versión"), ("v2", "5 junio 2026", "Revisión"), ("v3", "25 septiembre 2026", "Revisión"), ("v4", "4 diciembre 2026", "Versión actual &middot; 25 páginas, 1 figura")],
  "b_pag": "Página del paper", "b_pdf": "PDF",
  "p2_lab": "Paper 2 · en preparación", "p2_meta": f'<a href="{JAUME}" target="_blank" rel="noopener">Jaume Franch</a> y Manuel-Alejandro Reyes Jiménez &middot; math.NT',
  "p2_res": "Estudia los ciclos positivos del mapa de Collatz acelerado $T$ que nunca visitan la clase de residuos $4\\pmod{6}$: los ciclos cuya palabra de paridad no tiene dos ceros consecutivos y que, por tanto, se descomponen en bloques. Es un primer paso hacia la conjetura de que la órbita de todo entero $n&gt;2$ visita el residuo $4$ módulo $6$ (línea 3).",
  "p2_estado": "Borrador: trabajo conjunto con el Dr. Jaume Franch, aún no publicado.",
  "lin_lab": "Investigación", "lin_h": "Líneas de trabajo", "lin_desc": "Los cuatro frentes del proyecto. Todos parten de la misma codificación simbólica de las órbitas.",
  "lin": [("Línea 1", "Codificación simbólico-modular", "Biyecciones $\\Phi_m$ (binaria) y $\\Psi_m$ (mod 6), grafo $G$ mod 6 y sus componentes fuertemente conexas. Base estructural de todo el proyecto."),
          ("Línea 2", "Crecimiento de fibras y acoplamientos fuertes", "Dicotomía de crecimiento de fibras controlada por $h_m(n)$, inyección canónica entre fibras trasladadas y reducción de la conjetura al peso de Hamming."),
          ("Línea 3", "Conjetura $h_m = 4$ y descenso", "El residuo 4 mod 6 como firma modular de todo acoplamiento fuerte. Lema de descenso e implicaciones para la unicidad de ciclos."),
          ("Línea 4", "Collatz generalizado y ciclos", "Familia $T_D$ para $D$ impar, correspondencia universal rotación–ciclo y fórmula de collar de Moreau para contar ciclos de longitud $m$ y peso $s$.")],
  "pub_lab": "Recorrido", "pub_h": "Publicaciones y charlas", "h_pre": "Preprints", "h_cong": "Congresos y seminarios",
  "pub_1": "Preprint, arXiv:2606.02621 [math.NT], v4, 2026",
  "cong": "Las participaciones en congresos y seminarios aparecerán aquí a medida que sucedan.",
  "cro_lab": "Recorrido", "cro_h": "Cronología", "cro_desc": "Los hitos del doctorado, que hago a tiempo parcial, en paralelo a la docencia, con un horizonte de siete años (2026–2033) ampliable hasta 2035.",
  "cro_b": "Ver la línea del tiempo completa", "cro_url": "/doctorado/cronologia/",
  "bib_lab": "Recursos", "bib_h": "Bibliografía", "bib_desc": f"Las {N_BIB} referencias del proyecto, con filtros por tema y tipo y un enlace a cada fuente.",
  "bib_b": "Abrir la bibliografía", "bib_url": "/doctorado/bibliografia/",
  "vis_lab": "Recursos", "vis_h": "Visualizaciones", "vis_desc": "Explora la codificación binaria y mod 6 de las órbitas de Collatz: las biyecciones $\\Phi_m$ y $\\Psi_m$, su periodicidad y antisimetría y la fórmula cerrada de $T^m(n)$.",
  "vis_b": "Abrir las visualizaciones", "vis_url": "/doctorado/visualizaciones/",
  "pag_url": "/doctorado/papers/fibonacci-collatz/",
},
"ca": {
  "p": "/ca/", "crumb": "Inici", "here": "Doctorat", "slabel": "Recerca doctoral",
  "h1": "Conjectura de Collatz i dinàmica simbòlica",
  "intro": "Estudio la conjectura de Collatz combinant teoria de nombres i dinàmica simbòlica. La idea central és codificar les òrbites del mapa accelerat $T$ com a paraules sobre un alfabet finit i com a camins en un graf dirigit mòdul 6: cada enter es tradueix en una successió de símbols i cada iteració, en una transició admissible del graf. Així, una pregunta aritmètica es converteix en l'estudi d'un sistema simbòlic —un <em>subshift</em> de tipus finit—, on el graf de transicions, les seves components fortament connexes i les paraules admissibles produeixen resultats exactes. La direcció a llarg termini és caracteritzar del tot els cicles de $T$ i de les seves generalitzacions $T_D$ des d'aquesta mirada simbòlica.",
  "datos": [("Programa", f'<a href="{UPC}" target="_blank" rel="noopener">Matemàtica Aplicada &mdash; UPC</a>'),
            ("Director", f'<a href="{JAUME}" target="_blank" rel="noopener">Dr. Jaume Franch</a>'),
            ("Període", 'Abril 2026 &ndash; 2033 <span style="color:var(--text-faint)">(prev.)</span>'),
            ("Àrea", "Teoria de nombres &middot; Dinàmica simbòlica"),
            ("Estat", "Paper 1 a arXiv &middot; preparant el Paper 2")],
  "nav": "Seccions del doctorat", "g1": "Recerca", "g2": "Recorregut i recursos", "torna": "‹ Tot",
  "items": {"paper-1": ("Paper 1", "arXiv · v4"), "paper-2": ("Paper 2", "en preparació"),
            "lineas": ("Línies de treball", "4"), "publicaciones": ("Publicacions i xerrades", "1"),
            "cronologia": ("Cronologia", "2026–2033"), "bibliografia": ("Bibliografia", str(N_BIB)),
            "visualizaciones": ("Visualitzacions", "")},
  "p1_lab": "Paper 1 · preprint", "p1_meta": "Manuel-Alejandro Reyes Jiménez &middot; math.NT &middot; 25 pàgines",
  "p1_res": "Demostra que per a cada $m\\ge1$, exactament $F(m+1)$ enters senars a $\\{1,\\ldots,2^m\\}$ tenen una òrbita sota $T$ que evita la classe de residus $4\\pmod{6}$ durant els passos $2,\\ldots,m$, on $F(m+1)$ és el $(m+1)$-è nombre de Fibonacci; la proporció decau a ritme $(\\varphi/2)^m$. La demostració fa servir el graf dirigit $G$ de transicions de Collatz mòdul 6 i la seva única component fortament connexa absorbent.",
  "h_res": "Resultats principals",
  "res": [("Teorema 1", "Teorema de Fibonacci", "Exactament $F(m+1)$ enters senars a $\\{1,\\ldots,2^m\\}$ tenen trajectòria que evita el residu $4\\pmod{6}$ als passos $2,\\ldots,m$. La proporció decau com $(\\varphi/2)^m \\to 0$."),
          ("Teorema 2", "Bijecció $\\Psi_m$", "Construcció explícita d'una bijecció entre $\\{1,\\ldots,6\\cdot2^m\\}$ i els camins dirigits de $m$ arestes en el graf $G$ mod 6."),
          ("Corol·lari", "Cicles i residu 2", "Tot cicle positiu de $T$ ha de visitar $2\\pmod{6}$. Per la identitat de conservació de flux a $G$, això representa més del 18&thinsp;% dels passos de qualsevol cicle.")],
  "h_ver": "Versions a arXiv",
  "ver": [("v1", "28 maig 2026", "Primera versió"), ("v2", "5 juny 2026", "Revisió"), ("v3", "25 setembre 2026", "Revisió"), ("v4", "4 desembre 2026", "Versió actual &middot; 25 pàgines, 1 figura")],
  "b_pag": "Pàgina del paper", "b_pdf": "PDF",
  "p2_lab": "Paper 2 · en preparació", "p2_meta": f'<a href="{JAUME}" target="_blank" rel="noopener">Jaume Franch</a> i Manuel-Alejandro Reyes Jiménez &middot; math.NT',
  "p2_res": "Estudia els cicles positius del mapa de Collatz accelerat $T$ que no visiten mai la classe de residus $4\\pmod{6}$: els cicles la paraula de paritat dels quals no té dos zeros consecutius i que, per tant, es descomponen en blocs. És un primer pas cap a la conjectura que l'òrbita de tot enter $n&gt;2$ visita el residu $4$ mòdul $6$ (línia 3).",
  "p2_estado": "Esborrany: treball conjunt amb el Dr. Jaume Franch, encara no publicat.",
  "lin_lab": "Recerca", "lin_h": "Línies de treball", "lin_desc": "Els quatre fronts del projecte. Tots parteixen de la mateixa codificació simbòlica de les òrbites.",
  "lin": [("Línia 1", "Codificació simbòlico-modular", "Bijeccions $\\Phi_m$ (binària) i $\\Psi_m$ (mod 6), graf $G$ mod 6 i les seves components fortament connexes. Base estructural de tot el projecte."),
          ("Línia 2", "Creixement de fibres i acoblaments forts", "Dicotomia de creixement de fibres controlada per $h_m(n)$, injecció canònica entre fibres traslladades i reducció de la conjectura al pes de Hamming."),
          ("Línia 3", "Conjectura $h_m = 4$ i descens", "El residu 4 mod 6 com a signatura modular de tot acoblament fort. Lema de descens i implicacions per a la unicitat dels cicles."),
          ("Línia 4", "Collatz generalitzat i cicles", "Família $T_D$ per a $D$ senar, correspondència universal rotació–cicle i fórmula de collar de Moreau per comptar cicles de longitud $m$ i pes $s$.")],
  "pub_lab": "Recorregut", "pub_h": "Publicacions i xerrades", "h_pre": "Preprints", "h_cong": "Congressos i seminaris",
  "pub_1": "Preprint, arXiv:2606.02621 [math.NT], v4, 2026",
  "cong": "Les participacions en congressos i seminaris apareixeran aquí a mesura que vagin passant.",
  "cro_lab": "Recorregut", "cro_h": "Cronologia", "cro_desc": "Les fites del doctorat, que faig a temps parcial, en paral·lel a la docència, amb un horitzó de set anys (2026–2033) ampliable fins al 2035.",
  "cro_b": "Veure la línia del temps sencera", "cro_url": "/ca/doctorado/cronologia/",
  "bib_lab": "Recursos", "bib_h": "Bibliografia", "bib_desc": f"Les {N_BIB} referències del projecte, amb filtres per tema i tipus i un enllaç a cada font.",
  "bib_b": "Obre la bibliografia", "bib_url": "/ca/doctorado/bibliografia/",
  "vis_lab": "Recursos", "vis_h": "Visualitzacions", "vis_desc": "Explora la codificació binària i mod 6 de les òrbites de Collatz: les bijeccions $\\Phi_m$ i $\\Psi_m$, la seva periodicitat i antisimetria i la fórmula tancada de $T^m(n)$.",
  "vis_b": "Obre les visualitzacions", "vis_url": "/ca/doctorado/visualizaciones/",
  "pag_url": "/ca/doctorado/papers/fibonacci-collatz/",
},
"en": {
  "p": "/en/", "crumb": "Home", "here": "PhD", "slabel": "Doctoral research",
  "h1": "Collatz conjecture and symbolic dynamics",
  "intro": "I study the Collatz conjecture by combining number theory and symbolic dynamics. The central idea is to encode the orbits of the accelerated map $T$ as words over a finite alphabet and as paths in a directed graph modulo 6: each integer becomes a sequence of symbols and each iteration an admissible transition of the graph. An arithmetic question thus turns into the study of a symbolic system —a <em>subshift of finite type</em>—, where the transition graph, its strongly connected components and the admissible words yield exact results. The long-term goal is to fully characterize the cycles of $T$ and of its generalizations $T_D$ through this symbolic lens.",
  "datos": [("Programme", f'<a href="{UPC}" target="_blank" rel="noopener">Applied Mathematics &mdash; UPC</a>'),
            ("Advisor", f'<a href="{JAUME}" target="_blank" rel="noopener">Dr. Jaume Franch</a>'),
            ("Period", 'April 2026 &ndash; 2033 <span style="color:var(--text-faint)">(est.)</span>'),
            ("Area", "Number theory &middot; Symbolic dynamics"),
            ("Status", "Paper 1 on arXiv &middot; preparing Paper 2")],
  "nav": "PhD sections", "g1": "Research", "g2": "Path and resources", "torna": "‹ All",
  "items": {"paper-1": ("Paper 1", "arXiv · v4"), "paper-2": ("Paper 2", "in preparation"),
            "lineas": ("Research lines", "4"), "publicaciones": ("Publications and talks", "1"),
            "cronologia": ("Timeline", "2026–2033"), "bibliografia": ("Bibliography", str(N_BIB)),
            "visualizaciones": ("Visualizations", "")},
  "p1_lab": "Paper 1 · preprint", "p1_meta": "Manuel-Alejandro Reyes Jiménez &middot; math.NT &middot; 25 pages",
  "p1_res": "Proves that for each $m\\ge1$, exactly $F(m+1)$ odd integers in $\\{1,\\ldots,2^m\\}$ have an orbit under $T$ that avoids the residue class $4\\pmod{6}$ during steps $2,\\ldots,m$, where $F(m+1)$ is the $(m+1)$-th Fibonacci number; the proportion decays at rate $(\\varphi/2)^m$. The proof uses the directed graph $G$ of Collatz transitions modulo 6 and its unique absorbing strongly connected component.",
  "h_res": "Main results",
  "res": [("Theorem 1", "Fibonacci theorem", "Exactly $F(m+1)$ odd integers in $\\{1,\\ldots,2^m\\}$ have trajectories avoiding residue $4\\pmod{6}$ at steps $2,\\ldots,m$. The proportion decays as $(\\varphi/2)^m \\to 0$."),
          ("Theorem 2", "Bijection $\\Psi_m$", "Explicit construction of a bijection between $\\{1,\\ldots,6\\cdot2^m\\}$ and the directed paths of $m$ edges in the graph $G$ mod 6."),
          ("Corollary", "Cycles and residue 2", "Every positive cycle of $T$ must visit $2\\pmod{6}$. By the flow conservation identity on $G$, this accounts for more than 18&thinsp;% of the steps in any cycle.")],
  "h_ver": "Versions on arXiv",
  "ver": [("v1", "28 May 2026", "First version"), ("v2", "5 June 2026", "Revision"), ("v3", "25 September 2026", "Revision"), ("v4", "4 December 2026", "Current version &middot; 25 pages, 1 figure")],
  "b_pag": "Paper page", "b_pdf": "PDF",
  "p2_lab": "Paper 2 · in preparation", "p2_meta": f'<a href="{JAUME}" target="_blank" rel="noopener">Jaume Franch</a> and Manuel-Alejandro Reyes Jiménez &middot; math.NT',
  "p2_res": "Studies the positive cycles of the accelerated Collatz map $T$ that never visit the residue class $4\\pmod{6}$: the cycles whose parity word has no two consecutive zeros and therefore splits into blocks. It is a first step towards the conjecture that the orbit of every integer $n&gt;2$ visits the residue $4$ modulo $6$ (line 3).",
  "p2_estado": "Draft: joint work with Dr. Jaume Franch, not yet published.",
  "lin_lab": "Research", "lin_h": "Research lines", "lin_desc": "The four fronts of the project. All of them start from the same symbolic encoding of the orbits.",
  "lin": [("Line 1", "Symbolic–modular encoding", "Bijections $\\Phi_m$ (binary) and $\\Psi_m$ (mod 6), graph $G$ mod 6 and its strongly connected components. Structural backbone of the whole project."),
          ("Line 2", "Fiber growth and strong couplings", "Fiber-growth dichotomy controlled by $h_m(n)$, canonical injection between translated fibers, and reduction of the conjecture to Hamming weight."),
          ("Line 3", "Conjecture $h_m = 4$ and descent", "Residue 4 mod 6 as the modular signature of every strong coupling. Descent lemma and its implications for the uniqueness of cycles."),
          ("Line 4", "Generalized Collatz and cycles", "Family $T_D$ for odd $D$, universal rotation–cycle correspondence, and Moreau's necklace formula for counting cycles of length $m$ and weight $s$.")],
  "pub_lab": "Path", "pub_h": "Publications and talks", "h_pre": "Preprints", "h_cong": "Conferences and seminars",
  "pub_1": "Preprint, arXiv:2606.02621 [math.NT], v4, 2026",
  "cong": "Conference and seminar talks will appear here as they happen.",
  "cro_lab": "Path", "cro_h": "Timeline", "cro_desc": "The milestones of the PhD, which I carry out part-time, alongside my teaching, over a seven-year horizon (2026–2033) extendable to 2035.",
  "cro_b": "See the full timeline", "cro_url": "/en/doctorado/cronologia/",
  "bib_lab": "Resources", "bib_h": "Bibliography", "bib_desc": f"The {N_BIB} references of the project, with filters by topic and type and a link to each source.",
  "bib_b": "Open the bibliography", "bib_url": "/en/doctorado/bibliografia/",
  "vis_lab": "Resources", "vis_h": "Visualizations", "vis_desc": "Explore the binary and mod 6 encoding of Collatz orbits: the bijections $\\Phi_m$ and $\\Psi_m$, their periodicity and antisymmetry, and the closed formula for $T^m(n)$.",
  "vis_b": "Open the visualizations", "vis_url": "/en/doctorado/visualizaciones/",
  "pag_url": "/en/doctorado/papers/fibonacci-collatz/",
},
}

TITOL_P1 = "A Fibonacci theorem for Collatz trajectories via modular graph structure"
TITOL_P2 = "Collatz cycles avoiding the residue 4 mod 6: one and two long blocks"
G1 = ["paper-1", "paper-2", "lineas"]
G2 = ["publicaciones", "cronologia", "bibliografia", "visualizaciones"]


def entrada(t, k):
    nom, sub = t["items"][k]
    return (f'        <a class="arx-i" href="#{k}" data-id="{k}"><span class="arx-it">{IC[k]}'
            f'<span class="arx-tt">{nom}</span>' + (f'<span class="arx-n">{sub}</span>' if sub else '') + '</span></a>')


def files(rows):
    """Filas sin enlace: etiqueta a la izquierda, título y texto a la derecha."""
    out = ['          <ul class="doc-files">']
    for k, tit, txt in rows:
        cap = f'<span class="doc-ft">{tit}</span>' if tit else ""
        out.append(f'            <li><span class="doc-fk">{k}</span><span class="doc-fc">{cap}<span class="doc-fx">{txt}</span></span></li>')
    out.append('          </ul>')
    return "\n".join(out)


def full(k, t, lab, h2, cos):
    return (f'        <div class="arx-pag dv-pan" id="{k}" data-id="{k}">\n'
            f'          <button class="arx-torna" type="button">{t["torna"]}</button>\n'
            f'          <span class="section-label">{lab}</span>\n'
            f'          <div class="arx-cap"><h2>{h2}</h2></div>\n{cos}\n        </div>')


def botons(*bs):
    parts = []
    for i, (txt, url, ext) in enumerate(bs):
        cls = "btn btn-primary" if i == 0 else "btn btn-secondary"
        extra = ' target="_blank" rel="noopener"' if ext else ""
        parts.append(f'<a class="{cls}" href="{url}"{extra}>{txt}</a>')
    return '          <div class="doc-bots">' + "".join(parts) + '</div>'


def main_html(lang):
    t = T[lang]
    p1 = "\n".join([
        f'          <p class="doc-meta">{t["p1_meta"]}</p>',
        f'          <p class="arx-desc">{t["p1_res"]}</p>',
        botons((t["b_pag"], t["pag_url"], False), ("arXiv:2606.02621", ARXIV, True), (t["b_pdf"], PDF, False)),
        f'          <h3 class="arx-h3">{t["h_res"]}</h3>', files(t["res"]),
        f'          <h3 class="arx-h3">{t["h_ver"]}</h3>', files([(v, d, n) for v, d, n in t["ver"]]),
    ])
    p2 = "\n".join([
        f'          <p class="doc-meta">{t["p2_meta"]}</p>',
        f'          <p class="arx-desc">{t["p2_res"]}</p>',
        f'          <p class="doc-nota">{t["p2_estado"]}</p>',
    ])
    lin = f'          <p class="arx-desc">{t["lin_desc"]}</p>\n' + files(t["lin"])
    pub = "\n".join([
        f'          <h3 class="arx-h3">{t["h_pre"]}</h3>',
        '          <ul class="arx-llista">',
        f'            <li><a href="{t["pag_url"]}"><span><span class="arx-lt">{TITOL_P1}</span>'
        f'<span class="arx-ls">Manuel-Alejandro Reyes Jiménez &middot; {t["pub_1"]}</span></span><span class="arx-fl">›</span></a></li>',
        '          </ul>',
        f'          <h3 class="arx-h3">{t["h_cong"]}</h3>',
        f'          <p class="arx-buit">{t["cong"]}</p>',
    ])
    hitos = [(h["date"][lang], "", h["text"][lang]) for h in CRONO["hitos"]]
    cro = f'          <p class="arx-desc">{t["cro_desc"]}</p>\n' + files(hitos) + "\n" + botons((t["cro_b"], t["cro_url"], False))
    bib = f'          <p class="arx-desc">{t["bib_desc"]}</p>\n' + botons((t["bib_b"], t["bib_url"], False))
    vis = f'          <p class="arx-desc">{t["vis_desc"]}</p>\n' + botons((t["vis_b"], t["vis_url"], False))

    fulls = [
        full("paper-1", t, t["p1_lab"], TITOL_P1, p1),
        full("paper-2", t, t["p2_lab"], TITOL_P2, p2),
        full("lineas", t, t["lin_lab"], t["lin_h"], lin),
        full("publicaciones", t, t["pub_lab"], t["pub_h"], pub),
        full("cronologia", t, t["cro_lab"], t["cro_h"], cro),
        full("bibliografia", t, t["bib_lab"], t["bib_h"], bib),
        full("visualizaciones", t, t["vis_lab"], t["vis_h"], vis),
    ]
    datos = "\n".join(f'      <div class="info-card"><div class="info-card-label">{a}</div><div class="info-card-value" style="font-size:0.88rem">{b}</div></div>' for a, b in t["datos"])
    nav = "\n".join([f'        <p class="arx-g">{t["g1"]}</p>'] + [entrada(t, k) for k in G1]
                    + [f'        <p class="arx-g">{t["g2"]}</p>'] + [entrada(t, k) for k in G2])
    return f'''<main id="main">
  <div class="container ample" style="padding-top:2.2rem;padding-bottom:5rem">

    <div class="breadcrumb">
      <a href="{t["p"]}">{t["crumb"]}</a>
      <span class="sep">/</span>
      <span class="current">{t["here"]}</span>
    </div>

    <div class="page-header">
      <span class="section-label">{t["slabel"]}</span>
      <h1 style="margin:0.3rem 0 0.6rem">{t["h1"]}</h1>
      <p style="font-size:1rem;color:var(--text-soft)">{t["intro"]}</p>
    </div>

    <div class="info-grid">
{datos}
    </div>

    <div class="arx doc-arx" id="arx">
      <div class="arx-l sense-num" id="arx-l" role="navigation" aria-label="{t["nav"]}">
{nav}
      </div>
      <section class="arx-p" id="arx-p" aria-live="polite">
{chr(10).join(fulls)}
      </section>
    </div>
  </div>
</main>'''


PATHS = {"es": "doctorado/index.html", "ca": "ca/doctorado/index.html", "en": "en/doctorado/index.html"}
# El mismo JS que el arxiu de Divulgación (#arx, .arx-i, .dv-pan).
JS = '<script defer src="/assets/js/divulgacio.js?v=202612191800"></script>\n'

for lang, rel in PATHS.items():
    f = REPO / rel
    s = f.read_text()
    i, j = s.index('<main id="main">'), s.index('</main>') + len('</main>')
    s = s[:i] + main_html(lang) + s[j:]
    s = re.sub(r'<script defer src="/assets/js/divulgacio\.js\?v=\d+"></script>\n', '', s)
    ancla = '<script defer src="/assets/js/search.js'
    assert s.count(ancla) == 1, rel
    s = s.replace(ancla, JS + ancla)
    f.write_text(s)
    print("✓", rel)
