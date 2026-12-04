#!/usr/bin/env python3
"""build_docencia_index.py — L'arxiu de /docencia/ (es, ca, en).

A l'esquerra, les matèries d'aquest curs agrupades per curs (el curs surt un
sol cop, com a l'índex de matèries d'Aunova) i l'arxiu de cursos anteriors,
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
        ("projectes-2eso", "/docencia/projectes-2eso/", {"es": "Proyectos", "ca": "Projectes", "en": "Projects"}, None,
         {"es": "Segundo de ESO — trabajo por proyectos interdisciplinares.", "ca": "Segon d'ESO — treball per projectes interdisciplinaris.", "en": "Second year of ESO — interdisciplinary project-based work."}),
        ("tutoria-2eso", "/docencia/tutoria-2eso/", {"es": "Tutoría", "ca": "Tutoria", "en": "Form tutor"}, {"es": "Grupo E", "ca": "Grup E", "en": "Group E"},
         {"es": "Tutoría del grupo 2n ESO E — acción tutorial y acompañamiento.", "ca": "Tutoria del grup 2n ESO E — acció tutorial i acompanyament.", "en": "Form tutor for group 2n ESO E — tutorial and pastoral work."}),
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
        ("ib-ai", "/docencia/ib-ai/", {"es": "IB Mathematics AI", "ca": "IB Mathematics AI", "en": "IB Mathematics AI"}, {"es": "HL y SL · promoción 2025–27", "ca": "HL i SL · promoció 2025–27", "en": "HL and SL · cohort 2025–27"},
         {"es": "Applications &amp; Interpretation, niveles HL y SL. Promoción 2025–2027.", "ca": "Applications &amp; Interpretation, nivells HL i SL. Promoció 2025–2027.", "en": "Applications &amp; Interpretation, HL and SL levels. Cohort 2025–2027."}),
        ("selectivitat", "/aula/selectivitat/", {"es": "Selectividad (PAU)", "ca": "Selectivitat (PAU)", "en": "University entrance (PAU)"}, None,
         {"es": "Exámenes de PAU de Matemáticas y de Matemáticas Aplicadas a las CCSS, resueltos y comentados problema a problema.", "ca": "Exàmens de PAU de Matemàtiques i de Matemàtiques Aplicades a les CCSS, resolts i comentats problema a problema.", "en": "PAU university-entrance exams in Mathematics and in Applied Mathematics for the Social Sciences, fully solved and commented."}),
    ]),
    ({"es": "Competiciones", "ca": "Competicions", "en": "Competitions"}, [
        ("cangur", "/docencia/cangur/", {"es": "Copa &amp; Prova Cangur", "ca": "Copa &amp; Prova Cangur", "en": "Copa &amp; Prova Cangur"}, None,
         {"es": "Preparación para las competiciones matemáticas de la SCM: Copa Cangur y Prova Cangur.", "ca": "Preparació per a les competicions matemàtiques de la SCM: Copa Cangur i Prova Cangur.", "en": "Preparation for the SCM mathematics competitions: Copa Cangur and Prova Cangur."}),
    ]),
]
ARXIU = [
    ("eso-1", "/docencia/eso-1/", {"es": "Matemáticas 1.º ESO", "ca": "Matemàtiques 1r ESO", "en": "Maths 1st ESO"}),
    ("ccss-2btl", "/docencia/ccss-2btl/", {"es": "Mat. Aplicadas CCSS 2.º BTL", "ca": "Mat. Aplicades CCSS 2n BTL", "en": "Applied Maths Social Sciences 2nd BTL"}),
    ("cientific-1btl", "/docencia/cientific-1btl/", {"es": "Matemáticas 1.º BTL Científico", "ca": "Matemàtiques 1r BTL Científic", "en": "Mathematics 1st BTL Science"}),
    ("cientific-2btl", "/docencia/cientific-2btl/", {"es": "Matemáticas 2.º BTL Científico", "ca": "Matemàtiques 2n BTL Científic", "en": "Mathematics 2nd BTL Science"}),
]
TXT = {
    "es": {"curs": "Curso 2026–27", "arxiu": "Archivo de cursos anteriores", "open": "Abrir la materia", "back": "‹ Todas",
           "archived_p": "Material de un curso anterior.", "nav": "Materias del curso 2026–27"},
    "ca": {"curs": "Curs 2026–27", "arxiu": "Arxiu de cursos anteriors", "open": "Obre la matèria", "back": "‹ Totes",
           "archived_p": "Material d'un curs anterior.", "nav": "Matèries del curs 2026–27"},
    "en": {"curs": "Academic year 2026–27", "arxiu": "Archive of previous years", "open": "Open the subject", "back": "‹ All",
           "archived_p": "Material from a previous year.", "nav": "Subjects of 2026–27"},
}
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
    for grup, items in CURSOS:
        out.append(f'        <div class="arx-g">{grup[lang]}</div>')
        for code, h, tt, sub, desc in items:
            s = f'<span class="arx-is">{sub[lang]}</span>' if sub else ''
            out.append(f'        <a class="arx-i" href="{href(lang, h)}" data-id="{code}" data-mena="assig" data-grup="{html.escape(grup[lang])}" '
                       f'data-desc="{html.escape(desc[lang], quote=True)}"><span class="arx-it"><span class="arx-tt">{tt[lang]}</span></span>{s}</a>')
    out.append(f'        <details class="dc-arxiu" id="dc-arxiu"><summary class="arx-g">{t["arxiu"]}</summary>')
    for code, h, tt in ARXIU:
        out.append(f'          <a class="arx-i" href="{href(lang, h)}" data-id="{code}" data-mena="arxiu" data-grup="{html.escape(t["arxiu"])}" '
                   f'data-desc="{html.escape(t["archived_p"], quote=True)}"><span class="arx-it"><span class="arx-tt">{tt[lang]}</span></span></a>')
    out.append('        </details>')
    out.append('      </div>')
    out.append(FI_ARX)
    return "\n".join(out)


def script(lang):
    lb = json.dumps({"open": TXT[lang]["open"], "back": TXT[lang]["back"]}, ensure_ascii=False)
    return """<script>
// ─── L'ARXIU de /docencia/ (scripts/build_docencia_index.py): les matèries del
// curs a l'esquerra, agrupades per curs, i a la dreta la triada amb el resum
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
    const titol = e.querySelector('.arx-tt').innerHTML, sub = e.querySelector('.arx-is');
    // El resum d'avui, si la matèria té unitats o agenda.
    let resum = '';
    const us = EST.unitats && EST.unitats[code];
    if (window.Materia && e.dataset.mena === 'assig' && us) {
      const ara = (us.find(u => u.ara) || {}).num;
      resum = Materia.resum({ codi: code, units: us, ara });
    }
    full.innerHTML = `<div class="arx-pag">
      <button class="arx-torna" type="button">${LB.back}</button>
      <span class="section-label">${esc(e.dataset.grup)}</span>
      <div class="arx-cap"><h2>${titol}${sub ? ` <span class="dc-sub">${sub.innerHTML}</span>` : ''}</h2></div>
      <p class="arx-desc">${e.dataset.desc}</p>
      <p class="dc-obre"><a class="btn btn-primary" href="${esc(href)}">${LB.open} →</a></p>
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
