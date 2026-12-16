#!/usr/bin/env python3
"""build_docencia_index.py — L'arxiu de /docencia/ (es, ca, en).

A l'esquerra, les matèries d'aquest curs, cadascuna amb la seva icona i el
curs curt a la dreta (sense capçaleres de curs, l'Àlex, 04/12/2026) i l'arxiu de cursos anteriors,
plegat. A la dreta, la triada: el resum d'avui (la unitat d'ara, el proper
examen, els deures i l'última classe, d'assets/js/materia.js) i, sobretot,
«Obre la matèria» (l'Àlex, 04/12/2026). Sense els cercadors: són dins de
cada matèria.

Reescriu només el bloc de l'arxiu i el seu script de cada /docencia/index.html,
entre àncores exactes; la resta de la pàgina (capçalera, barra, peu) no es toca.

Uso:
    python3 scripts/build_docencia_index.py
"""
import html
import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PAGINES = {"es": REPO / "docencia/index.html", "ca": REPO / "ca/docencia/index.html", "en": REPO / "en/docencia/index.html"}
PREFIX = {"es": "", "ca": "/ca", "en": "/en"}

# (grup, [(id, href, títol, sub, desc)]) — els textos per idioma.
CURSOS = [
    ({"es": "2.º ESO", "ca": "2n ESO", "en": "2nd ESO"}, [
        ("2eso", "/docencia/2eso/", {"es": "Matemáticas", "ca": "Matemàtiques", "en": "Mathematics"}, None,
         {"es": "Segundo de ESO — currículum LOMLOE en catalán.", "ca": "Segon d'ESO — currículum LOMLOE en català.", "en": "Second year of ESO — LOMLOE curriculum, taught in Catalan."}),
    ]),
    ({"es": "3.º ESO", "ca": "3r ESO", "en": "3rd ESO"}, [
        ("eso-3", "/docencia/eso-3/", {"es": "Matemáticas", "ca": "Matemàtiques", "en": "Mathematics"}, None,
         {"es": "Tercero de ESO — currículum LOMLOE en catalán.", "ca": "Tercer d'ESO — currículum LOMLOE en català.", "en": "Third year of ESO — LOMLOE curriculum, taught in Catalan."}),
    ]),
    ({"es": "4.º ESO", "ca": "4t ESO", "en": "4th ESO"}, [
        ("eso-4", "/docencia/eso-4/", {"es": "Matemáticas", "ca": "Matemàtiques", "en": "Mathematics"}, None,
         {"es": "Cuarto de ESO — currículum LOMLOE en catalán.", "ca": "Quart d'ESO — currículum LOMLOE en català.", "en": "Fourth year of ESO — LOMLOE curriculum, taught in Catalan."}),
    ]),
    ({"es": "1.º Bachillerato", "ca": "1r Batxillerat", "en": "1st Bachillerato"}, [
        ("ccss-1btl", "/docencia/ccss-1btl/", {"es": "Matemáticas Aplicadas a las CCSS", "ca": "Matemàtiques Aplicades a les CCSS", "en": "Applied Mathematics for Social Sciences"}, None,
         {"es": "Matemáticas Aplicadas a las Ciencias Sociales. Currículum LOMLOE.", "ca": "Matemàtiques Aplicades a les Ciències Socials. Currículum LOMLOE.", "en": "Applied Mathematics for the Social Sciences. LOMLOE curriculum."}),
    ]),
    ({"es": "2.º Bachillerato", "ca": "2n Batxillerat", "en": "2nd Bachillerato"}, [
        ("ib-ai", "/docencia/ib-ai/2025-2027/", {"es": "IB Mathematics AI", "ca": "IB Mathematics AI", "en": "IB Mathematics AI"}, {"es": "HL y SL · promoción 2025–27", "ca": "HL i SL · promoció 2025–27", "en": "HL and SL · cohort 2025–27"},
         {"es": "Applications &amp; Interpretation, niveles HL y SL. Promoción 2025–2027.", "ca": "Applications &amp; Interpretation, nivells HL i SL. Promoció 2025–2027.", "en": "Applications &amp; Interpretation, HL and SL levels. Cohort 2025–2027."}),
    ]),
    ({"es": "Competiciones", "ca": "Competicions", "en": "Competitions"}, [
        ("cangur", "/docencia/cangur/", {"es": "Copa &amp; Prova Cangur", "ca": "Copa &amp; Prova Cangur", "en": "Copa &amp; Prova Cangur"}, None,
         {"es": "Preparación para las competiciones matemáticas de la SCM: Copa Cangur y Prova Cangur.", "ca": "Preparació per a les competicions matemàtiques de la SCM: Copa Cangur i Prova Cangur.", "en": "Preparation for the SCM mathematics competitions: Copa Cangur and Prova Cangur."}),
    ]),
    # El racó de jocs i curiositats (l'Àlex, 15/12/2026): sota el Cangur i
    # sobre l'arxiu. Les pàgines, de scripts/build_jocs.py. El desc porta
    # enllaços (el full el pinta com a HTML): {p} és el prefix de l'idioma.
    ({"es": "Juegos y curiosidades", "ca": "Jocs i curiositats", "en": "Games and curiosities"}, [
        ("juegos", "/docencia/juegos/", {"es": "Juegos y curiosidades", "ca": "Jocs i curiositats", "en": "Games and curiosities"}, None,
         {"es": 'Juegos y curiosidades de matemáticas para la clase y para casa: <a href="{p}/docencia/juegos/cifras/">Cifras</a>, <a href="{p}/docencia/juegos/haz-24/">Haz 24</a>, <a href="{p}/docencia/juegos/contrarreloj/">Contrarreloj</a>, <a href="{p}/docencia/juegos/cadena/">Cadena</a>, <a href="{p}/docencia/juegos/estimacion/">Estimación</a>, <a href="{p}/docencia/juegos/piramide/">la pirámide de números</a>, <a href="{p}/docencia/juegos/ecuaciones/">ecuaciones con balanza y cerillas</a>, <a href="{p}/docencia/juegos/konigsberg/">los puentes de Königsberg</a>, <a href="{p}/docencia/juegos/monty-hall/">las tres puertas (Monty Hall)</a>, <a href="{p}/docencia/juegos/galton/">la máquina de Galton</a>, <a href="{p}/docencia/juegos/hanoi/">las torres de Hanói</a>, <a href="{p}/docencia/juegos/nim/">el Nim</a>, <a href="{p}/docencia/juegos/collatz/">Collatz</a>, <a href="{p}/docencia/juegos/cumpleanos/">la paradoja del cumpleaños</a>, <a href="{p}/docencia/juegos/buffon/">la aguja de Buffon</a> y <a href="{p}/docencia/juegos/caos/">el juego del caos</a>.',
          "ca": 'Jocs i curiositats de matemàtiques per a la classe i per a casa: <a href="{p}/docencia/juegos/cifras/">Xifres</a>, <a href="{p}/docencia/juegos/haz-24/">Fes 24</a>, <a href="{p}/docencia/juegos/contrarreloj/">Contrarellotge</a>, <a href="{p}/docencia/juegos/cadena/">Cadena</a>, <a href="{p}/docencia/juegos/estimacion/">Estimació</a>, <a href="{p}/docencia/juegos/piramide/">la piràmide de nombres</a>, <a href="{p}/docencia/juegos/ecuaciones/">equacions amb balança i llumins</a>, <a href="{p}/docencia/juegos/konigsberg/">els ponts de Königsberg</a>, <a href="{p}/docencia/juegos/monty-hall/">les tres portes (Monty Hall)</a>, <a href="{p}/docencia/juegos/galton/">la màquina de Galton</a>, <a href="{p}/docencia/juegos/hanoi/">les torres de Hanoi</a>, <a href="{p}/docencia/juegos/nim/">el Nim</a>, <a href="{p}/docencia/juegos/collatz/">Collatz</a>, <a href="{p}/docencia/juegos/cumpleanos/">la paradoxa de l\'aniversari</a>, <a href="{p}/docencia/juegos/buffon/">l\'agulla de Buffon</a> i <a href="{p}/docencia/juegos/caos/">el joc del caos</a>.',
          "en": 'Maths games and curiosities for class and for home: <a href="{p}/docencia/juegos/cifras/">Numbers</a>, <a href="{p}/docencia/juegos/haz-24/">Make 24</a>, <a href="{p}/docencia/juegos/contrarreloj/">Against the clock</a>, <a href="{p}/docencia/juegos/cadena/">Chain</a>, <a href="{p}/docencia/juegos/estimacion/">Estimation</a>, <a href="{p}/docencia/juegos/piramide/">the number pyramid</a>, <a href="{p}/docencia/juegos/ecuaciones/">equations with scales and matches</a>, <a href="{p}/docencia/juegos/konigsberg/">the bridges of Königsberg</a>, <a href="{p}/docencia/juegos/monty-hall/">the three doors (Monty Hall)</a>, <a href="{p}/docencia/juegos/galton/">the Galton board</a>, <a href="{p}/docencia/juegos/hanoi/">the towers of Hanoi</a>, <a href="{p}/docencia/juegos/nim/">Nim</a>, <a href="{p}/docencia/juegos/collatz/">Collatz</a>, <a href="{p}/docencia/juegos/cumpleanos/">the birthday paradox</a>, <a href="{p}/docencia/juegos/buffon/">Buffon\'s needle</a> and <a href="{p}/docencia/juegos/caos/">the chaos game</a>.'}),
    ]),
]
# El text del botó quan l'entrada no és una matèria.
OBRE = {"juegos": {"es": "Abrir los juegos", "ca": "Obre els jocs", "en": "Open the games"}}
ARXIU = [
    # L'Àlex no les fa servir (10/12/2026): fora del curs, a l'arxiu. Les
    # pàgines es mantenen (i /tutoria/ i el seu accés no canvien).
    ("projectes-2eso", "/docencia/projectes-2eso/", {"es": "Proyectos 2.º ESO", "ca": "Projectes 2n ESO", "en": "Projects 2nd ESO"}),
    ("tutoria-2eso", "/docencia/tutoria-2eso/", {"es": "Tutoría 2.º ESO", "ca": "Tutoria 2n ESO", "en": "Form tutor 2nd ESO"}),
    ("selectivitat", "/aula/selectivitat/", {"es": "Selectividad (PAU)", "ca": "Selectivitat (PAU)", "en": "University entrance (PAU)"}),
    ("eso-1", "/docencia/eso-1/", {"es": "Matemáticas 1.º ESO", "ca": "Matemàtiques 1r ESO", "en": "Maths 1st ESO"}),
    ("ccss-2btl", "/docencia/ccss-2btl/", {"es": "Mat. Aplicadas CCSS 2.º BTL", "ca": "Mat. Aplicades CCSS 2n BTL", "en": "Applied Maths Social Sciences 2nd BTL"}),
    ("cientific-1btl", "/docencia/cientific-1btl/", {"es": "Matemáticas 1.º BTL Científico", "ca": "Matemàtiques 1r BTL Científic", "en": "Mathematics 1st BTL Science"}),
    ("cientific-2btl", "/docencia/cientific-2btl/", {"es": "Matemáticas 2.º BTL Científico", "ca": "Matemàtiques 2n BTL Científic", "en": "Mathematics 2nd BTL Science"}),
]
TXT = {
    "es": {"curs": "Curso 2026–27", "arxiu": "Archivo", "open": "Abrir la materia", "back": "‹ Todas",
           "archived_p": "Material archivado: ya no se actualiza.", "nav": "Materias del curso 2026–27"},
    "ca": {"curs": "Curs 2026–27", "arxiu": "Arxiu", "open": "Obre la matèria", "back": "‹ Totes",
           "archived_p": "Material arxivat: ja no s'actualitza.", "nav": "Matèries del curs 2026–27"},
    "en": {"curs": "Academic year 2026–27", "arxiu": "Archive", "open": "Open the subject", "back": "‹ All",
           "archived_p": "Archived material: no longer updated.", "nav": "Subjects of 2026–27"},
}
# El curs de cada grup, curt: va a la dreta de cada entrada, un sol cop.
CURT = {
    "2n ESO": {"es": "2.º ESO", "ca": "2n ESO", "en": "2nd ESO"},
    "3r ESO": {"es": "3.º ESO", "ca": "3r ESO", "en": "3rd ESO"},
    "4t ESO": {"es": "4.º ESO", "ca": "4t ESO", "en": "4th ESO"},
    "1r Batxillerat": {"es": "1.º BTL", "ca": "1r BTL", "en": "1st BTL"},
    "2n Batxillerat": {"es": "2.º BTL", "ca": "2n BTL", "en": "2nd BTL"},
}
# Una icona per entrada, com a Aunova: separa les matèries a cop d'ull
# (l'Àlex, 04/12/2026). Les mateixes línies que les d'assets/js/materia.js.
ICONES = {
    "mates": '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 7h8M8 11.5h.01M12 11.5h.01M16 11.5h.01M8 15.5h.01M12 15.5h.01M16 15.5h.01"/>',
    "projectes": '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.6 10.8c.7.5 1.1 1.3 1.1 2.2h5c0-.9.4-1.7 1.1-2.2A6 6 0 0 0 12 3z"/>',
    "tutoria": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16 4.6a3.5 3.5 0 0 1 0 6.8M18 14.2a6.5 6.5 0 0 1 3.5 5.8"/>',
    "ib": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
    "pau": '<path d="m2 9 10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5M22 9v5"/>',
    "cangur": '<path d="M8 4h8v5a4 4 0 0 1-8 0z"/><path d="M8 6H5a3 3 0 0 0 3 4M16 6h3a3 3 0 0 1-3 4M12 13v4M8 21h8M9.5 17h5"/>',
    "arxiu": '<rect x="3" y="4" width="18" height="4" rx="1"/><path d="M5 8v12h14V8M10 12h4"/>',
    "jocs": '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 8h.01M16 8h.01M12 12h.01M8 16h.01M16 16h.01"/>',
}
# El nom a la pestanya del mòbil (l'Àlex, 10/12/2026: al mòbil totes deien
# «Matemàtiques» i no servien). El curs i, si cal, la matèria, curt.
MOBIL = {
    "2eso": {"es": "2.º ESO", "ca": "2n ESO", "en": "2nd ESO"},
    "eso-3": {"es": "3.º ESO", "ca": "3r ESO", "en": "3rd ESO"},
    "eso-4": {"es": "4.º ESO", "ca": "4t ESO", "en": "4th ESO"},
    "ccss-1btl": {"es": "1.º BTL CCSS", "ca": "1r BTL CCSS", "en": "1st BTL Soc. Sci."},
    "ib-ai": {"es": "IB AI", "ca": "IB AI", "en": "IB AI"},
    "cangur": {"es": "Cangur", "ca": "Cangur", "en": "Cangur"},
    "juegos": {"es": "Juegos", "ca": "Jocs", "en": "Games"},
}
ICONA = {"2eso": "mates", "eso-3": "mates", "eso-4": "mates", "ccss-1btl": "mates",
         "projectes-2eso": "projectes", "tutoria-2eso": "tutoria", "ib-ai": "ib",
         "selectivitat": "pau", "cangur": "cangur", "juegos": "jocs"}


def ic(nom):
    return ('<svg class="arx-ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONES[nom]}</svg>')


INICI_ARX = '    <div class="arx" id="arx">'
FI_ARX = '      <section class="arx-p" id="arx-p" aria-live="polite"></section>\n    </div>'
INICI_JS = "<script>\n// ─── L'ARXIU de /docencia/"
FI_JS = "})();\n</script>"


def href(lang, h):
    # L'idioma de la pàgina, si la matèria en té (la Selectivitat és a /aula/, d'un sol idioma).
    return h if h.startswith("/aula/") else PREFIX[lang] + h


def nav(lang):
    t = TXT[lang]
    out = [INICI_ARX, f'      <div class="arx-l sense-num" id="arx-l" role="navigation" aria-label="{t["nav"]}">',
           f'        <p class="dc-curs">{t["curs"]}</p>']
    # Sense capçaleres de curs: cada entrada porta la seva icona i, a la
    # dreta, el curs curt. L'arxiu de cursos anteriors, plegat al final.
    for grup, items in CURSOS:
        curt = CURT.get(grup["ca"], {}).get(lang, "")
        for code, h, tt, sub, desc in items:
            cur = f'<span class="arx-cur">{curt}</span>' if curt else ''
            mob = f'<span class="arx-mob">{MOBIL[code][lang]}</span>' if code in MOBIL else ''
            ds = f' data-sub="{html.escape(sub[lang], quote=True)}"' if sub else ''
            if code in OBRE:
                ds += f' data-obre="{html.escape(OBRE[code][lang], quote=True)}"'
            out.append(f'        <a class="arx-i" href="{href(lang, h)}" data-id="{code}" data-mena="assig" data-grup="{html.escape(grup[lang])}"{ds} '
                       f'data-desc="{html.escape(desc[lang].replace("{p}", PREFIX[lang]), quote=True)}"><span class="arx-it">{ic(ICONA[code])}<span class="arx-tt">{tt[lang]}</span>{mob}{cur}</span></a>')
    out.append(f'        <details class="dc-arxiu" id="dc-arxiu"><summary class="arx-g">{t["arxiu"]}</summary>')
    for code, h, tt in ARXIU:
        out.append(f'          <a class="arx-i" href="{href(lang, h)}" data-id="{code}" data-mena="arxiu" data-grup="{html.escape(t["arxiu"])}" '
                   f'data-desc="{html.escape(t["archived_p"], quote=True)}"><span class="arx-it">{ic("arxiu")}<span class="arx-tt">{tt[lang]}</span></span></a>')
    out.append('        </details>')
    out.append('      </div>')
    out.append(FI_ARX)
    return "\n".join(out)


def script(lang):
    lb = json.dumps({"open": TXT[lang]["open"], "back": TXT[lang]["back"]}, ensure_ascii=False)
    return """<script>
// ─── L'ARXIU de /docencia/ (scripts/build_docencia_index.py): les matèries del
// curs a l'esquerra, amb icona i curs, i a la dreta la triada amb el resum
// d'avui (assets/js/materia.js) i «Obre la matèria». L'índex són enllaços
// normals (sense JS porten a la matèria); amb JS obren el full. La triada va a
// l'adreça (#ccss-1btl).
(function(){
  const LB = %s;
  const arx = document.getElementById('arx'), nav = document.getElementById('arx-l'), full = document.getElementById('arx-p');
  const EST = { unitats: null };
  const esc = s => String(s||'').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const entrades = [...nav.querySelectorAll('.arx-i')];

  function pinta() {
    const h = decodeURIComponent(location.hash.slice(1));
    const e = entrades.find(x => x.dataset.id === h) || entrades[0];
    entrades.forEach(x => x.classList.toggle('on', x === e));
    if (e.dataset.mena === 'arxiu') document.getElementById('dc-arxiu').open = true;
    const href = e.getAttribute('href'), code = e.dataset.id;
    const titol = e.querySelector('.arx-tt').innerHTML, sub = e.dataset.sub;
    // El resum d'avui, si la matèria té unitats o agenda.
    let resum = '';
    const us = EST.unitats && EST.unitats[code];
    if (window.Materia && e.dataset.mena === 'assig' && us) {
      const ara = (us.find(u => u.ara) || {}).num;
      // Cada tram del mapa del curs porta a la seva unitat dins la matèria
      // (l'IB, a la promoció: «2025-2027/#id»; la resta, «#u04»).
      const unitHref = n => { const x = us.find(v => v.num === n) || {}; return href + (x.ruta ? x.ruta.replace(/^[^#]*/, '') : '#u' + n); };
      resum = Materia.resum({ codi: code, units: us, ara, unitHref, calHref: href + '#calendari' });
    }
    full.innerHTML = `<div class="arx-pag">
      <button class="arx-torna" type="button">${LB.back}</button>
      <span class="section-label">${esc(e.dataset.grup)}</span>
      <div class="arx-cap dc-cap"><h2><a href="${esc(href)}">${titol}</a>${sub ? ` <span class="dc-sub">${esc(sub)}</span>` : ''}</h2>
        <a class="btn btn-tonal dc-obre" href="${esc(href)}">${esc(e.dataset.obre || LB.open)}<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a></div>
      ${resum ? '' : `<p class="arx-desc">${e.dataset.desc}</p>`}
      ${resum}
    </div>`;
    full.querySelector('.arx-torna').addEventListener('click', () => {
      arx.classList.remove('dins');
      history.replaceState(null, '', location.pathname + location.search);
      arx.scrollIntoView({ block: 'start' });
    });
  }

  nav.addEventListener('click', ev => {
    const a = ev.target.closest('.arx-i');
    if (!a || ev.metaKey || ev.ctrlKey || ev.shiftKey || ev.button) return;
    ev.preventDefault();
    history.replaceState(null, '', '#' + a.dataset.id);
    arx.classList.add('dins');
    pinta();
    if (window.matchMedia('(max-width: 760px)').matches) arx.scrollIntoView({ block: 'start' });
  });
  window.addEventListener('hashchange', pinta);
  if (location.hash) arx.classList.add('dins');
  pinta();

  fetch('/assets/data/docencia-unitats.json', { cache: 'no-cache' })
    .then(r => r.ok ? r.json() : Promise.reject(r.status))
    .then(d => { EST.unitats = d; if (window.Materia) Materia.carrega(pinta); else pinta(); })
    .catch(err => { EST.unitats = {}; pinta(); console.error('unitats:', err); });
""" % lb + FI_JS


def main():
    for lang, p in PAGINES.items():
        s = p.read_text(encoding="utf-8")
        i, j = s.index(INICI_ARX), s.index(FI_ARX) + len(FI_ARX)
        assert s.count(INICI_ARX) == 1 and s.count(FI_ARX) == 1
        s = s[:i] + nav(lang) + s[j:]
        i = s.index(INICI_JS)
        j = s.index(FI_JS, i) + len(FI_JS)
        s = s[:i] + script(lang) + s[j:]
        if '/assets/js/materia.js' not in s:
            s = s.replace(INICI_JS.split("\n")[0] + "\n// ─── L'ARXIU de /docencia/",
                          '<script src="/assets/js/materia.js"></script>\n' + INICI_JS, 1)
        # La introducció arriba fins al final de la pàgina (no es talla a mitja pantalla).
        s = re.sub(r'(<div class="page-header">.*?<p style="[^"]*?);?max-width:42rem', r'\1', s, count=1, flags=re.S)
        p.write_text(s, encoding="utf-8")
        print(f"  ✓ {p.relative_to(REPO)}")


if __name__ == "__main__":
    main()
