#!/usr/bin/env node
// build_pdfs.js — PDF descargables de los apuntes y fichas de /aula/.
//
// Lee las páginas que llevan la barra <div data-pdf-toolbar> (la pone
// scripts/add_pdf_toolbar.py) y genera, junto a cada HTML:
//     <base>.pdf                  sin soluciones   (si la página tiene soluciones)
//     <base>-<soluciones>.pdf     con soluciones   (sufijo en el idioma de la página)
// Si la página no tiene soluciones, solo <base>.pdf.
//
// Uso:
//     node scripts/build_pdfs.js                 genera/actualiza lo que haya cambiado
//     node scripts/build_pdfs.js --check         lista PDFs que faltan o están desfasados (exit 1)
//     node scripts/build_pdfs.js --force         regenera todo
//     node scripts/build_pdfs.js aula/…/03-bayes.html [otro.html]   solo esas páginas
//     node scripts/build_pdfs.js --audit …       informa de restos de solución en el PDF «sin»
//     CONCURRENCY=4 KATEX_LOCAL_DIR=/ruta/katex/dist  (opcionales)
//
// Para no re-escribir cientos de binarios sin motivo (un PDF nunca sale idéntico
// byte a byte), assets/data/pdf-manifest.json guarda el hash del contenido de
// cada página y de los CSS; solo se regenera si ese hash cambia o falta un PDF.
// Requiere: npm install (playwright) y npx playwright install chromium.

const fs = require('fs');
const path = require('path');
const http = require('http');
const crypto = require('crypto');
const { chromium } = require('playwright');

const REPO = path.resolve(__dirname, '..');
const MANIFEST = path.join(REPO, 'assets/data/pdf-manifest.json');
const GENERATOR_VERSION = 5; // súbelo si cambias el render y quieres regenerar todo
const CONCURRENCY = parseInt(process.env.CONCURRENCY || '4', 10);
const KATEX_LOCAL_DIR = process.env.KATEX_LOCAL_DIR || '';
const YEAR = new Date().getFullYear();

const argv = process.argv.slice(2);
const FORCE = argv.includes('--force');
const CHECK = argv.includes('--check');
const AUDIT = argv.includes('--audit');
const only = argv.filter(a => !a.startsWith('--'));

const SUFFIX = { es: 'soluciones', ca: 'solucions', en: 'solutions' };
const FOOT = { es: p => `Página ${p}`, ca: p => `Pàgina ${p}`, en: p => `Page ${p}` };
const OF = { es: 'de', ca: 'de', en: 'of' };

// ─── utilidades ────────────────────────────────────────────────────────────
function walk(dir, out = []) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) walk(p, out);
    else if (e.name.endsWith('.html')) out.push(p);
  }
  return out;
}
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const sha = s => crypto.createHash('sha256').update(s).digest('hex').slice(0, 16);

// El hash ignora lo que cambia sin cambiar el contenido: ?v=timestamp de cache-busting,
// la propia barra de PDF y el selector de idioma/buscador que inyectan otros scripts.
function normalizedHtml(html) {
  return html
    .replace(/\?v=[0-9A-Za-z]+/g, '')
    .replace(/<!-- pdf-toolbar:start -->[\s\S]*?<!-- pdf-toolbar:end -->/g, '')
    .replace(/\n?<!-- diapos:start -->[\s\S]*?<!-- diapos:end -->/g, '');  // vista de diapositivas
}
function cssHash() {
  return sha(['style.css', 'assets/css/aula.css', 'assets/css/examenes.css']
    .map(f => fs.readFileSync(path.join(REPO, f), 'utf8')).join('\n'));
}

function parseToolbar(html) {
  const m = html.match(/<div class="pdf-toolbar"[^>]*data-pdf-toolbar[^>]*>/);
  if (!m) return null;
  const attr = n => (m[0].match(new RegExp(`${n}="([^"]*)"`)) || [])[1];
  const lang = (html.match(/<html[^>]*\blang="([a-z]{2})/i) || [])[1] || 'es';
  return {
    base: attr('data-pdf-base'),
    solutions: attr('data-pdf-solutions') === '1',
    collection: attr('data-pdf-collection') === '1',
    lang: ['es', 'ca', 'en'].includes(lang) ? lang : 'es',
  };
}

// ─── servidor estático ─────────────────────────────────────────────────────
function serve() {
  const types = {
    '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'application/javascript',
    '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg',
    '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.pdf': 'application/pdf', '.woff2': 'font/woff2',
    '.woff': 'font/woff', '.ttf': 'font/ttf', '.txt': 'text/plain',
  };
  return new Promise(resolve => {
    const server = http.createServer((req, res) => {
      let u = decodeURIComponent(req.url.split('?')[0]);
      if (u.endsWith('/')) u += 'index.html';
      const f = path.join(REPO, u);
      if (!f.startsWith(REPO)) { res.writeHead(403); return res.end(); }
      fs.readFile(f, (err, data) => {
        if (err) { res.writeHead(404); return res.end('not found'); }
        res.writeHead(200, { 'Content-Type': types[path.extname(f).toLowerCase()] || 'application/octet-stream' });
        res.end(data);
      });
    });
    server.listen(0, '127.0.0.1', () => resolve(server));
  });
}

// ─── CSS de impresión (sobre el propio @media print del sitio) ─────────────
const PRINT_CSS = `
  @page { size: A4; }
  /* Fuente de sistema: las web fonts (Inter variable) Chromium las incrusta como Type 3, que pesa el doble
     y se copia/busca peor. Las fórmulas siguen en KaTeX. */
  :root { --font: 'Helvetica Neue', Helvetica, Arial, sans-serif; --mono: Menlo, 'Courier New', monospace; }
  html, body { background: #fff !important; color: #111 !important; }
  body { font-size: 10.5pt !important; line-height: 1.5 !important; }
  nav, footer, .breadcrumb, .libro-nav, .pdf-toolbar, .lang-sw, .nav-hamburger, .theme-btn,
  .skip-link, .curso-banner-wrap, .curso-banner, .gs-fab, .gs-ov, .exam-nav, .solution-toggle,
  .info-cta, .subject-notice, .fitxa-toolbar, main button, main input[type=range], main select { display: none !important; }
  main { padding: 0 !important; }
  .container { padding: 0 !important; max-width: 100% !important; margin: 0 !important; }
  .exam-header { margin-bottom: 0.8rem !important; }
  /* el sitio fuerza un salto tras cada .question-block para los exámenes; aquí no */
  .question-block { page-break-after: auto !important; break-after: auto !important;
                    border: none !important; padding: 0 !important; background: none !important; }
  .seccion-aula, .apunt-section { break-inside: auto; }
  h1, h2, h3, h4 { break-after: avoid; }
  .katex-display, .math-block, figure, svg, img, table, .def-box, .example-box, .ejemplo,
  .apartado-sol, .exercise-head { break-inside: avoid; }
  img, svg { max-width: 100% !important; height: auto; }
  ol.apartados { list-style: none !important; padding-left: 0.4rem !important; margin: 0.3rem 0 !important; }
  summary { list-style: none !important; }
  summary::-webkit-details-marker { display: none !important; }
  summary::before { display: none !important; content: none !important; }
  details { border: none !important; background: none !important; }
  details[open] { background: none !important; }
  .apart > details, .apart > .apart-stmt { padding: 0 !important; }
  .apart-stmt { display: flex; align-items: baseline; gap: 0.5rem; padding: 0.3rem 0.5rem;
                font-size: 0.95rem; }
  .apart-stmt .letter { font-family: var(--mono, monospace); font-size: 0.84rem; color: #444; }
  .apart-solution, .solucion-cuerpo, .solution { overflow: visible !important; }
  /* examenes.css impide partir .solution y lo enmarca en negro: aquí puede partirse y el marco es suave */
  .solution { break-inside: auto !important; page-break-inside: auto !important;
              border: 1px solid #c9c9c9 !important; border-radius: 6px !important; }
  details { margin: 0 !important; }
  /* el aviso legal IBO sí viaja en el PDF (style.css lo oculta al imprimir) */
  .ibo-disclaimer { display: block !important; font-size: 8pt !important; color: #555 !important;
                    margin-top: 1.2rem; border-top: 1px solid #ccc; padding-top: 0.5rem; }
  a { color: inherit !important; text-decoration: none !important; }
  * { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
`;

// ─── formato propio de «Llistat d'exercicis» ──────────────────────────────
// Las páginas con ejercicios .exercise (llistats, fitxes) no se imprimen como copia de la web:
// cabecera de ficha (curso · unidad, título, Nom/Grup/Data o «Solucions»), leyenda de niveles,
// bandas de sección, número en círculo y apartados en columnas cuando son cortos.
const LIST_CSS = `
  body.pdf-llistat { font-size: 10.5pt !important; }
  body.pdf-llistat .exam-header { display: none !important; }
  body.pdf-llistat p.niveles { display: none !important; }
  .ll-cap { border: 1.5px solid #4338ca; border-radius: 8px; padding: 0.55rem 0.9rem 0.6rem; margin: 0 0 0.9rem;
            break-inside: avoid; }
  .ll-cap .ll-curs { display: flex; justify-content: space-between; align-items: center;
            font-size: 8.5pt; letter-spacing: 0.04em; text-transform: uppercase; color: #4338ca; font-weight: 700; }
  .ll-cap .ll-marca { text-transform: none; letter-spacing: 0.01em; font-size: 9pt; }
  .ll-cap .ll-tipus { background: #4338ca; color: #fff; border-radius: 999px; padding: 0.05rem 0.6rem;
            font-size: 7.5pt; letter-spacing: 0.06em; }
  .ll-cap .ll-tipus.sol { background: #15803d; }
  .ll-cap h1 { font-size: 17pt !important; margin: 0.2rem 0 0.1rem !important; line-height: 1.2 !important; color: #111 !important; }
  .ll-cap .ll-dades { display: grid; grid-template-columns: 3fr 1fr 1fr; gap: 1.2rem; margin-top: 0.55rem;
            font-size: 9pt; color: #333; }
  .ll-cap .ll-dades span { border-bottom: 1px solid #999; padding-bottom: 0.1rem; }
  .ll-llegenda { font-size: 8.5pt; color: #555; margin: 0 0 0.6rem; display: flex; gap: 1.1rem; flex-wrap: wrap; }
  .ll-llegenda b { font-weight: 600; }
  body.pdf-llistat .ll-h { font-family: var(--font) !important; font-size: 11pt !important; font-weight: 700 !important; color: #3730a3 !important;
            background: #eef2ff !important; border: none !important; border-left: 4px solid #4338ca !important;
            padding: 0.32rem 0.65rem !important; margin: 1.7rem 0 0.8rem !important; border-radius: 0 4px 4px 0;
            break-after: avoid; }
  body.pdf-llistat .exercise { margin: 0.5rem 0 0.7rem !important; break-inside: avoid;
            border: none !important; padding: 0 !important; background: none !important; }
  body.pdf-llistat .exercise.llarg { break-inside: auto; }
  body.pdf-llistat .exercise-head, body.pdf-llistat .exercise > p:first-of-type { break-after: avoid; }
  body.pdf-llistat .exercise-head { display: flex !important; align-items: center !important; gap: 0.5rem !important;
            margin: 0 0 0.2rem !important; flex-wrap: nowrap !important; }
  body.pdf-llistat .exercise-head .num { display: inline-flex !important; align-items: center; justify-content: center;
            width: 1.55rem; height: 1.55rem; min-width: 1.55rem; border-radius: 50%; background: #15803d !important;
            color: #fff !important; font-weight: 700; font-size: 9pt; padding: 0 !important; border: none !important;
            font-family: inherit !important; }
  body.pdf-llistat .exercise-head .ttl { font-weight: 700 !important; font-size: 10.5pt !important; color: #111 !important;
            flex: 1; text-transform: none !important; letter-spacing: 0 !important; }
  body.pdf-llistat .exercise-head:has(.ll-enun) { align-items: flex-start !important; }
  body.pdf-llistat .exercise-head .ttl.ll-enun { font-weight: 400 !important; padding-top: 0.12rem; line-height: 1.5; }
  body.pdf-llistat .exercise-head .nivel { background: none !important; padding: 0 !important; font-size: 9pt !important;
            letter-spacing: 0.1em; font-weight: 400 !important; }
  body.pdf-llistat .exercise-head .nivel.n1 { color: #15803d !important; }
  body.pdf-llistat .exercise-head .nivel.n2 { color: #b45309 !important; }
  body.pdf-llistat .exercise-head .nivel.n3 { color: #b91c1c !important; }
  body.pdf-llistat .exercise > .statement-wrap,
  body.pdf-llistat .exercise > .sol-unwrapped:not(.apart *) { margin-left: 2.05rem !important; }
  body.pdf-llistat .exercise > .apart:not(:has(.apart-stmt)) { margin-left: 2.05rem !important; }
  body.pdf-llistat .exercise > p { margin: 0.15rem 0 0.3rem 2.05rem !important; }
  body.pdf-llistat .exercise > figure, body.pdf-llistat .exercise > .fr-fig { margin-left: 2.05rem !important; }
  body.pdf-llistat .apart { margin: 0.12rem 0 !important; break-inside: avoid; }
  body.pdf-llistat .apart-stmt { padding: 0.12rem 0.3rem !important; }
  body.pdf-llistat .apart-stmt .letter { font-family: inherit !important; font-weight: 700; color: #15803d !important;
            font-size: 9.5pt !important; min-width: 1.1rem; }
  .ll-aparts { display: grid; column-gap: 1.2rem; row-gap: 0.15rem; margin: 0.1rem 0 0.1rem 1.75rem; }
  .ll-aparts.c1 { grid-template-columns: 1fr; }
  .ll-aparts.c2 { grid-template-columns: 1fr 1fr; }
  .ll-aparts.c3 { grid-template-columns: 1fr 1fr 1fr; }
  .ll-aparts.c4 { grid-template-columns: 1fr 1fr 1fr 1fr; }
  body.pdf-llistat .apartado-sol { margin: 0.2rem 0 0.35rem !important; break-inside: avoid; }
  body.pdf-llistat .apartado-sol h4 { font-size: 9.5pt !important; font-weight: 700 !important; margin: 0 0 0.1rem !important; color: #15803d !important; }
  body.pdf-llistat .apartado-sol h4 .letter { font-family: inherit !important; color: #15803d !important; }
  body.pdf-llistat .sol-unwrapped .math-block { background: none !important; border: none !important; padding: 0.1rem 0 !important;
            margin: 0.1rem 0 !important; box-shadow: none !important; }
  /* figuras con viewBox sin ancho: que no desborden la página (Chrome encogería todo el PDF) */
  body.pdf-llistat main svg[viewBox]:not(.katex svg) { max-width: 100% !important; max-height: 6.5cm !important; width: auto !important; }
  body.pdf-llistat .exercise, body.pdf-llistat .sol-unwrapped, body.pdf-llistat .apart { min-width: 0; }
  /* versión con soluciones: la resolución en un recuadro suave y el resultado en negrita */
  body.pdf-llistat .sol-unwrapped { background: #f6f7f9 !important; border-left: 2px solid #94a3b8;
            border-radius: 0 4px 4px 0; padding: 0.15rem 0.6rem 0.2rem !important; margin: 0.05rem 0 0.25rem 1.5rem;
            font-size: 9.5pt; color: #333; }
  body.pdf-llistat .sol-unwrapped .apart-solution { padding: 0 !important; font-size: 9.5pt !important; }
  body.pdf-llistat .sol-unwrapped p { margin: 0.12rem 0 !important; }
  body.pdf-llistat :is(.apart-solution .final, .ex-final) { font-weight: 700; color: #111 !important; background: none !important;
            border: none !important; padding: 0 !important; margin: 0.1rem 0 0 !important;
            display: flex !important; gap: 0.35em; align-items: baseline; flex-wrap: wrap; }
  body.pdf-llistat .ex-final > p { margin: 0 !important; font-weight: 700 !important; }
  body.pdf-llistat :is(.apart-solution .final, .ex-final)::before { content: '→ ' !important; display: inline !important; color: #15803d !important;
            font-size: 10pt !important; letter-spacing: 0 !important; margin: 0 !important; }
`;

// Antes de transformDom: lleva los otros dos formatos de lista de la web al de .exercise/.apart,
// para que todas las listas salgan igual en papel.
//  · 1r BTL (.seccion-aula > h2 + .ejercicio con .ejercicio-cuerpo y details > .solucion-cuerpo):
//    cada sección es un ejercicio y cada .ejercicio un apartado.
//  · Ejercicios de clase (article.classe-exercise con ol de apartados y una solución conjunta).
function normalizeList() {
  const q = (sel, r = document) => Array.from(r.querySelectorAll(sel));
  const mk = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; };
  q('.seccion-aula').forEach(sec => {
    const ejs = q(':scope > .ejercicio', sec);
    if (!ejs.length) return;
    const h2 = sec.querySelector(':scope > h2');
    sec.classList.add('exercise');
    if (h2) {
      const num = h2.querySelector('.num');
      const n = num ? num.textContent.trim() : '';
      if (num) num.remove();
      const head = mk('div', 'exercise-head', `<span class="num">${n}</span><span class="ttl"></span>`);
      head.querySelector('.ttl').innerHTML = h2.innerHTML.trim();
      h2.replaceWith(head);
    }
    q(':scope > .section-intro', sec).forEach(p => p.classList.remove('section-intro'));
    ejs.forEach(ej => {
      const numEl = ej.querySelector('.ejercicio-header .num');
      const letter = (numEl ? numEl.textContent.trim() : '').replace(/^\d+/, '') || '';
      const cos = ej.querySelector('.ejercicio-cuerpo');
      const sol = ej.querySelector('details .solucion-cuerpo');
      const ap = mk('div', 'apart');
      const det = mk('details');
      const sum = mk('summary', null, `<span class="letter">${letter ? letter + ')' : ''}</span> <span class="stmt"></span>`);
      if (cos) { const st = sum.querySelector('.stmt'); while (cos.firstChild) st.appendChild(cos.firstChild);
                 st.querySelectorAll(':scope > p').forEach((p, i, all) => { if (all.length === 1 || !p.classList.length) p.outerHTML = `<span>${p.innerHTML}</span>`; }); }
      det.appendChild(sum);
      if (sol) { const as = mk('div', 'apart-solution'); while (sol.firstChild) as.appendChild(sol.firstChild); det.appendChild(as); }
      ap.appendChild(det);
      ej.replaceWith(ap);
    });
  });
  q('article.classe-exercise').forEach(art => {
    art.classList.add('exercise');
    // la solución conjunta: su rótulo («Solució pas a pas») no va al papel
    q(':scope > .apart > details', art).forEach(d => {
      d.classList.add('solucion');
      const sm = d.querySelector(':scope > summary');
      if (sm) sm.textContent = '';
    });
    const wrap = art.querySelector(':scope > .statement-wrap');
    const ol = wrap && wrap.querySelector('ol');
    if (!ol) return;
    const lis = q(':scope > li', ol);
    const aparts = lis.map((li, i) => {
      const lt = li.querySelector('.letter');
      const letter = lt ? lt.textContent.trim() : String.fromCharCode(97 + i) + ')';
      if (lt) lt.remove();
      const ap = mk('div', 'apart');
      const st = mk('div', 'apart-stmt', `<span class="letter">${letter}</span> <span class="stmt"></span>`);
      const inner = li.querySelector(':scope > .stmt');
      st.querySelector('.stmt').innerHTML = (inner ? inner.innerHTML : li.innerHTML).trim();
      ap.appendChild(st);
      return ap;
    });
    let after = wrap;
    aparts.forEach(a => { after.after(a); after = a; });
    ol.remove();
    if (!wrap.textContent.trim()) wrap.remove();
  });
  // ejercicio sin título: el enunciado sube al lado del número
  q('.exercise > .exercise-head').forEach(h => {
    const t = h.querySelector('.ttl');
    if (t && t.textContent.trim()) return;
    const nx = h.nextElementSibling;
    if (!nx || nx.tagName !== 'P') return;
    if (t) t.remove();
    const sp = document.createElement('span');
    sp.className = 'ttl ll-enun';
    sp.innerHTML = nx.innerHTML;
    h.appendChild(sp);
    nx.remove();
  });
  // los títulos de bloque sueltos (h2 fuera de un ejercicio) van como banda de sección
  q('article h2').forEach(h => { if (!h.closest('.exercise')) h.classList.add('ll-h'); });
}

// Se ejecuta en la página tras transformDom: monta la cabecera de ficha y la leyenda.
function listHeader({ mode, lang }) {
  if (!document.querySelector('.exercise .exercise-head')) return false;
  document.body.classList.add('pdf-llistat');
  // ejercicio sin título cuyo único apartado no tiene letra: ese enunciado va junto al número
  document.querySelectorAll('.exercise > .exercise-head').forEach(h => {
    if (h.querySelector('.ttl')) return;
    const aps = Array.from(h.parentNode.querySelectorAll(':scope > .apart'));
    if (aps.length !== 1 || h.nextElementSibling !== aps[0]) return;
    const st = aps[0].querySelector(':scope > .apart-stmt');
    if (!st || (st.querySelector('.letter') || { textContent: '' }).textContent.trim()) return;
    const sp = document.createElement('span');
    sp.className = 'ttl ll-enun';
    const inner = st.querySelector('.stmt') || st;
    sp.innerHTML = inner.innerHTML;
    h.appendChild(sp);
    st.remove();
  });
  const T = {
    ca: { tipus: "Llistat d'exercicis", sol: 'Solucions', nom: 'Nom i cognoms', grup: 'Grup', data: 'Data',
          n: ['directe', 'combina passos', 'problema o raonament'], niv: 'Nivell' },
    es: { tipus: 'Lista de ejercicios', sol: 'Soluciones', nom: 'Nombre y apellidos', grup: 'Grupo', data: 'Fecha',
          n: ['directo', 'combina pasos', 'problema o razonamiento'], niv: 'Nivel' },
    en: { tipus: 'Exercise list', sol: 'Solutions', nom: 'Name', grup: 'Group', data: 'Date',
          n: ['direct', 'several steps', 'problem or reasoning'], niv: 'Level' },
  }[lang] || null;
  const t = T || { tipus: '', sol: 'Solucions', nom: 'Nom', grup: 'Grup', data: 'Data', n: ['', '', ''], niv: '' };
  const hdr = document.querySelector('.exam-header');
  const curs = (hdr && hdr.querySelector('.section-label') || {}).textContent || '';
  const tag = (hdr && hdr.querySelector('.tag') || {}).textContent || t.tipus;
  const h1 = ((hdr && hdr.querySelector('h1')) || document.querySelector('h1') || {}).textContent || '';
  const esc = x => x.replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));
  const cap = document.createElement('div');
  cap.className = 'll-cap';
  cap.innerHTML = `<div class="ll-curs"><span><b class="ll-marca">alexreyes.es</b> · ${esc(curs.trim())}</span>` +
    (mode === 'con' ? `<span class="ll-tipus sol">${esc(t.sol)}</span>` : `<span class="ll-tipus">${esc(tag.trim())}</span>`) +
    `</div><h1>${esc(h1.trim())}</h1>` +
    (mode === 'sin' ? `<div class="ll-dades"><span>${t.nom}:</span><span>${t.grup}:</span><span>${t.data}:</span></div>` : '');
  const leg = document.createElement('div');
  leg.className = 'll-llegenda';
  if (document.querySelector('.exercise-head .nivel')) {
    leg.innerHTML = ['●○○', '●●○', '●●●'].map((d, i) => `<span><b>${d}</b> ${t.niv} ${i + 1}: ${t.n[i]}</span>`).join('');
  }
  const anchor = hdr || document.querySelector('article') || document.body.firstChild;
  anchor.parentNode.insertBefore(cap, anchor);
  if (leg.innerHTML) cap.after(leg);
  return { curs: curs.trim(), titol: h1.trim(), sol: t.sol };
}

// Con el CSS de impresión ya aplicado: agrupa los apartados de cada ejercicio en una rejilla de
// 1–4 columnas según la anchura natural de su enunciado; si hay soluciones, la columna es una.
function listGrid({ mode }) {
  const W = (document.querySelector('.exercise') || document.body).getBoundingClientRect().width || 670;
  document.querySelectorAll('.exercise').forEach(ex => {
    const aparts = Array.from(ex.querySelectorAll(':scope > .apart')).filter(a => a.querySelector(':scope > .apart-stmt'));
    if (!aparts.length) return;
    // con figuras o tablas, una columna; con soluciones, como mucho dos
    const fig = aparts.some(a => a.querySelector('img, figure, table, .fr-fig'));
    const n = aparts.length;
    const opts = fig ? [1] : (mode === 'sin' ? [4, 3, 2, 1] : [2, 1]).filter(c => c <= n || c === 1);
    const grid = document.createElement('div');
    aparts[0].before(grid);
    aparts.forEach(a => grid.appendChild(a));
    // si algún enunciado se parte en dos líneas con esas columnas, una columna menos
    const parteix = () => Array.from(grid.querySelectorAll(':scope > .apart')).some(ap => {
      const st = ap.querySelector('.apart-stmt');
      if (!st) return false;
      const cell = ap.getBoundingClientRect().width;
      const prev = st.style.cssText;
      st.style.display = 'inline-flex'; st.style.whiteSpace = 'nowrap';
      const w = st.getBoundingClientRect().width;
      st.style.cssText = prev;
      return w > cell + 1;
    });
    let cols = 1;
    for (const c of opts) {
      grid.className = 'll-aparts c' + c;
      if (c === 1 || !parteix()) { cols = c; break; }
    }
    // 5 o 6 apartados en 4 columnas quedan cojos: mejor 3
    if (cols === 4 && n % 4 && n % 4 < 3 && n < 8) cols = 3;
    grid.className = 'll-aparts c' + cols;
    // con soluciones el ejercicio puede partirse entre páginas (si no, quedan medias páginas en blanco)
    if (mode === 'con' || ex.getBoundingClientRect().height > 520) ex.classList.add('llarg');
  });
}

// ─── manipulación del DOM (se ejecuta dentro de la página) ─────────────────
// mode: 'sin' (quita soluciones) | 'con' (despliega todo).
function transformDom({ mode, collection }) {
  const SOL_SEL = '.apart-solution, .solucion-cuerpo, .solution, .apartado-sol';
  const SOL_TEXT = /soluci|resoluci|solution/i;
  const q = (s, r = document) => Array.from(r.querySelectorAll(s));

  // Avisos que mandan pulsar el ▶ no tienen sentido en papel.
  q('p, li, .note, .section-intro').forEach(n => {
    if (n.isConnected && /▶/.test(n.textContent) && n.textContent.length < 260 && !n.querySelector('p, li, details')) n.remove();
  });

  // ¿Es el summary un simple rótulo («Veure la solució», «Solució pas a pas»…) y no un enunciado?
  const GENERIC = /^\s*(mostrar|mostra|veure|ver|show|see|display)\b.{0,60}$|^\s*(soluci[óo]n?|resoluci[óo]n?|solution|resolution)\b.{0,40}$/i;
  const isLabel = sum => GENERIC.test((sum.textContent || '').replace(/[\s\u00a0]+/g, ' ').trim());
  const hasText = sum => !!(sum.textContent || '').replace(/[\s\u00a0]+/g, '');

  const isSolutionDetails = d => {
    if (d.classList.contains('previs')) return false;
    if (d.classList.contains('solucion')) return true;
    if (d.querySelector(SOL_SEL)) return true;
    const s = d.querySelector(':scope > summary');
    return !!(s && SOL_TEXT.test(s.textContent));
  };

  if (mode === 'sin') {
    q('details').forEach(d => {
      if (!d.isConnected) return;
      if (!isSolutionDetails(d)) { d.setAttribute('open', ''); return; }
      const sum = d.querySelector(':scope > summary');
      if (sum && hasText(sum) && !isLabel(sum)) {
        // El enunciado vive en el summary (patrón 1r BTL CCSS): lo dejamos como texto fijo.
        const div = document.createElement('div');
        div.className = 'apart-stmt';
        while (sum.firstChild) div.appendChild(sum.firstChild);
        d.replaceWith(div);
      } else {
        d.remove();
      }
    });
    q('.solution-toggle, [data-toggles]').forEach(e => e.remove());
    // .solution de tarjetas de ejercicio (botón negro + bloque oculto)
    q('.exercise-card .solution, .solution[hidden]').forEach(e => e.remove());
    // restos con la solución dentro de un contenedor que ya no tiene nada
    q('.apart').forEach(a => { if (!a.textContent.trim() && !a.querySelector('img,svg')) a.remove(); });
  } else {
    q('details').forEach(d => {
      d.setAttribute('open', '');
      if (!isSolutionDetails(d)) return;
      const sum = d.querySelector(':scope > summary');
      if (!sum) return;
      if (hasText(sum) && !isLabel(sum)) {
        // enunciado en el summary: lo dejamos como texto fijo, la solución queda debajo
        const div = document.createElement('div');
        div.className = 'apart-stmt';
        while (sum.firstChild) div.appendChild(sum.firstChild);
        d.parentNode.insertBefore(div, d);
      }
      sum.remove(); // «Mostrar solución» no pinta nada en papel
      // sin summary, <details> pinta un «Details» de serie: lo sustituimos por un div
      const body = document.createElement('div');
      body.className = 'sol-unwrapped';
      while (d.firstChild) body.appendChild(d.firstChild);
      d.replaceWith(body);
    });
    q('.solution[hidden]').forEach(e => { e.hidden = false; e.removeAttribute('hidden'); });
    q('.solution').forEach(e => { e.style.display = 'block'; e.style.visibility = 'visible'; });
    q('.solution-toggle, [data-toggles]').forEach(e => e.remove());
  }
  return q(SOL_SEL).filter(e => e.offsetParent !== null || getComputedStyle(e).display !== 'none').length;
}

async function collectCollection(page) {
  // Índice de una colección de clase: juntamos aquí todos los ejercicios enlazados.
  await page.evaluate(async () => {
    const list = document.querySelector('.ej-list');
    if (!list) return;
    const hrefs = Array.from(list.querySelectorAll('a')).map(a => a.getAttribute('href'));
    const holder = document.createElement('div');
    for (const h of hrefs) {
      const html = await fetch(h).then(r => r.text());
      const doc = new DOMParser().parseFromString(html, 'text/html');
      const art = doc.querySelector('article');
      if (!art) continue;
      doc.querySelectorAll('head style').forEach(st => {
        if (!Array.from(document.head.querySelectorAll('style')).some(x => x.textContent === st.textContent)) {
          document.head.appendChild(document.importNode(st, true));
        }
      });
      art.querySelectorAll('.classe-back').forEach(a => a.remove());
      const wrap = document.createElement('section');
      wrap.style.cssText = 'margin: 0 0 1.2rem; break-inside: auto;';
      wrap.appendChild(document.importNode(art, true));
      holder.appendChild(wrap);
    }
    list.replaceWith(holder);
    if (window.renderMathInElement) {
      window.renderMathInElement(holder, {
        delimiters: [{ left: '$$', right: '$$', display: true }, { left: '\\[', right: '\\]', display: true },
                     { left: '$', right: '$', display: false }, { left: '\\(', right: '\\)', display: false }],
        throwOnError: false,
      });
    }
  });
}

function headerTemplate(title, mode, lang) {
  const tag = mode === 'con' ? ` · ${SUFFIX[lang]}` : '';
  return `<style>.h{font-family:-apple-system,'Inter',sans-serif;font-size:8pt;color:#555;width:100%;padding:0 16mm;
    box-sizing:border-box;display:flex;justify-content:space-between}.h b{color:#111}</style>
    <div class="h"><b>alexreyes.es</b><span>${esc(title)}${esc(tag)}</span></div>`;
}
// Pie propio de las listas: fino, con la página en una pastilla índigo.
function listFooterTemplate(info, mode, lang) {
  const tag = mode === 'con' ? ` · ${info.sol}` : '';
  return `<style>.f{font-family:'Helvetica Neue',Helvetica,Arial,sans-serif;font-size:7.5pt;color:#64748b;flex:1;padding-top:2.2mm;border-top:0.6pt solid #e2e8f0;display:flex;justify-content:space-between;
    align-items:center}.p{background:#4338ca;color:#fff;border-radius:99px;padding:.4mm 2.4mm;font-weight:700;
    -webkit-print-color-adjust:exact}</style>
    <div style="width:100%;padding:0 16mm;display:flex;box-sizing:border-box"><div class="f"><span>${esc(info.titol)}${esc(tag)} · &copy; ${YEAR} Àlex Reyes</span>
    <span class="p"><span class="pageNumber"></span> / <span class="totalPages"></span></span></div></div>`;
}
function footerTemplate(lang) {
  return `<style>.f{font-family:-apple-system,'Inter',sans-serif;font-size:8pt;color:#555;width:100%;padding:0 16mm;
    box-sizing:border-box;display:flex;justify-content:space-between}</style>
    <div class="f"><span>&copy; ${YEAR} Àlex Reyes · alexreyes.es</span>
    <span>${lang === 'en' ? 'Page' : (lang === 'ca' ? 'Pàgina' : 'Página')} <span class="pageNumber"></span> ${OF[lang]} <span class="totalPages"></span></span></div>`;
}

// ─── render de una variante ────────────────────────────────────────────────
async function render(browser, baseUrl, job, mode) {
  const ctx = await browser.newContext({ colorScheme: 'light' });
  await ctx.addInitScript(() => { try { localStorage.setItem('theme', 'light'); } catch (e) {} });
  const page = await ctx.newPage();
  if (KATEX_LOCAL_DIR) {
    await page.route('**/cdn.jsdelivr.net/npm/katex@0.16.9/dist/**', route => {
      const f = path.join(KATEX_LOCAL_DIR, route.request().url().split('/dist/')[1]);
      if (fs.existsSync(f)) {
        const ext = path.extname(f);
        const ct = { '.css': 'text/css', '.js': 'application/javascript', '.woff2': 'font/woff2' }[ext] || 'application/octet-stream';
        return route.fulfill({ status: 200, contentType: ct, body: fs.readFileSync(f) });
      }
      return route.continue();
    });
  }
  const warnings = [];
  page.on('pageerror', e => warnings.push('pageerror: ' + e.message));
  await page.goto(baseUrl + job.url, { waitUntil: 'networkidle', timeout: 60000 });
  await page.evaluate(() => document.documentElement.setAttribute('data-theme', 'light'));
  await page.waitForFunction(() => typeof window.renderMathInElement === 'function', { timeout: 20000 })
    .catch(() => warnings.push('KaTeX no cargó'));
  if (job.collection) await collectCollection(page);
  // Formato de lista solo para las listas de ejercicios (/ejercicios/), no para apuntes ni exámenes.
  const esLlista = /\/ejercicios\//.test(job.url);
  if (esLlista) await page.evaluate(normalizeList);
  const leftover = await page.evaluate(transformDom, { mode, collection: job.collection });
  // KaTeX puede haber renderizado ya (onload del script); repasamos por si quedó algo sin pintar.
  await page.evaluate(() => {
    if (window.renderMathInElement) window.renderMathInElement(document.body, {
      delimiters: [{ left: '$$', right: '$$', display: true }, { left: '\\[', right: '\\]', display: true },
                   { left: '$', right: '$', display: false }, { left: '\\(', right: '\\)', display: false }],
      throwOnError: false,
    });
  });
  const isList = esLlista ? await page.evaluate(listHeader, { mode, lang: job.lang }) : false;
  await page.addStyleTag({ content: PRINT_CSS });
  if (isList) await page.addStyleTag({ content: LIST_CSS });
  await page.emulateMedia({ media: 'print' });
  await page.evaluate(() => document.fonts.ready);
  await page.evaluate(() => Promise.all(Array.from(document.images).map(i => i.complete ? 1 :
    new Promise(r => { i.onload = i.onerror = r; }))));
  await page.waitForTimeout(400);
  // la rejilla se mide con las fuentes ya cargadas (KaTeX cambia los anchos)
  if (isList) {
    // medimos con el ancho real de la caja de impresión: A4 menos márgenes = 178 mm ≈ 673 px
    await page.setViewportSize({ width: 673, height: 1000 });
    await page.waitForTimeout(150);
    await page.evaluate(listGrid, { mode });
  }
  // Control de calidad: TeX sin renderizar o errores de KaTeX
  const q = await page.evaluate(() => {
    const raw = [];
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    let n;
    while ((n = w.nextNode())) {
      const el = n.parentElement;
      if (!el || el.closest('script,style,noscript,.katex,.katex-html,code,pre,textarea')) continue;
      if (/\$[^$\n]{1,80}\$|\\\(|\\\[/.test(n.textContent)) raw.push(n.textContent.trim().slice(0, 60));
    }
    return { raw: raw.slice(0, 3), katexErr: document.querySelectorAll('.katex-error').length,
             title: document.title };
  });
  if (q.raw.length) warnings.push('TeX sin renderizar: ' + JSON.stringify(q.raw));
  if (q.katexErr) warnings.push(`${q.katexErr} .katex-error`);
  if (AUDIT && mode === 'sin' && job.solutions && leftover) warnings.push(`audit: ${leftover} restos de solución visibles`);
  const title = q.title.replace(/\s*[—·|-]\s*alexreyes\.es\s*$/i, '').trim();
  const bytes = await page.pdf({
    format: 'A4', printBackground: !!isList, preferCSSPageSize: false,
    margin: isList ? { top: '14mm', right: '16mm', bottom: '18mm', left: '16mm' }
                   : { top: '22mm', right: '16mm', bottom: '20mm', left: '16mm' },
    displayHeaderFooter: true,
    // en las listas no hay cabecera repetida: la ficha de la primera página hace de cabecera
    headerTemplate: isList ? '<span></span>' : headerTemplate(title, job.solutions ? mode : 'sin', job.lang),
    footerTemplate: isList ? listFooterTemplate(isList, mode, job.lang) : footerTemplate(job.lang),
  });
  await ctx.close();
  return { bytes, warnings };
}

// ─── principal ─────────────────────────────────────────────────────────────
async function main() {
  const manifest = fs.existsSync(MANIFEST) ? JSON.parse(fs.readFileSync(MANIFEST, 'utf8')) : {};
  const cssH = cssHash();

  let files;
  if (only.length) files = only.map(f => path.resolve(f));
  else files = ['aula', 'ca/aula', 'en/aula'].flatMap(r => fs.existsSync(path.join(REPO, r)) ? walk(path.join(REPO, r)) : []);

  const jobs = [];
  for (const f of files.sort()) {
    const html = fs.readFileSync(f, 'utf8');
    if (!html.includes('data-pdf-toolbar')) continue;
    const tb = parseToolbar(html);
    if (!tb) continue;
    const rel = path.relative(REPO, f).split(path.sep).join('/');
    const dir = path.dirname(f);
    const outs = [{ mode: 'sin', file: path.join(dir, `${tb.base}.pdf`) }];
    if (tb.solutions) outs.push({ mode: 'con', file: path.join(dir, `${tb.base}-${SUFFIX[tb.lang]}.pdf`) });
    let hash = sha(normalizedHtml(html) + '|' + GENERATOR_VERSION + '|' + cssH);
    if (tb.collection) { // el PDF depende también de los ejercicios enlazados
      const parts = fs.readdirSync(dir).filter(n => /\.html$/.test(n) && n !== 'index.html').sort()
        .map(n => normalizedHtml(fs.readFileSync(path.join(dir, n), 'utf8')));
      hash = sha(hash + parts.join('\n'));
    }
    const stale = FORCE || manifest[rel]?.hash !== hash || outs.some(o => !fs.existsSync(o.file));
    jobs.push({ rel, url: '/' + rel, tb, ...tb, outs, hash, stale });
  }

  const todo = jobs.filter(j => j.stale || only.length);
  console.log(`${jobs.length} páginas con barra de PDF · ${todo.length} por generar`);
  if (CHECK) {
    todo.forEach(j => console.log('  desfasado/falta:', j.rel));
    process.exit(todo.length ? 1 : 0);
  }
  if (!todo.length) return;

  const server = await serve();
  const baseUrl = `http://127.0.0.1:${server.address().port}`;
  const browser = await chromium.launch();
  let done = 0, failed = [], warned = 0, bytesTotal = 0;
  const queue = todo.slice();

  async function worker() {
    while (queue.length) {
      const job = queue.shift();
      try {
        const sizes = [];
        for (const o of job.outs) {
          const { bytes, warnings } = await render(browser, baseUrl, job, o.mode);
          fs.writeFileSync(o.file, bytes);
          sizes.push(`${path.basename(o.file)} ${(bytes.length / 1024).toFixed(0)}KB`);
          bytesTotal += bytes.length;
          if (warnings.length) { warned++; console.log(`  ⚠ ${job.rel} [${o.mode}] ${warnings.join(' · ')}`); }
        }
        manifest[job.rel] = { hash: job.hash };
        done++;
        console.log(`[${done}/${todo.length}] ${job.rel} → ${sizes.join(', ')}`);
      } catch (e) {
        failed.push(job.rel);
        console.log(`  ✗ ${job.rel}: ${e.message.split('\n')[0]}`);
      }
    }
  }
  await Promise.all(Array.from({ length: Math.max(1, CONCURRENCY) }, worker));
  await browser.close();
  server.close();

  // Entradas de páginas que ya no llevan barra → fuera del manifest
  const live = new Set(jobs.map(j => j.rel));
  for (const k of Object.keys(manifest)) if (!live.has(k) && !only.length) delete manifest[k];
  const sorted = Object.fromEntries(Object.entries(manifest).sort(([a], [b]) => a.localeCompare(b)));
  fs.mkdirSync(path.dirname(MANIFEST), { recursive: true });
  fs.writeFileSync(MANIFEST, JSON.stringify(sorted, null, 1) + '\n');

  console.log(`\nHecho: ${done} páginas, ${(bytesTotal / 1024 / 1024).toFixed(1)} MB, ${warned} avisos, ${failed.length} fallos`);
  if (failed.length) { console.log(failed.map(f => '  - ' + f).join('\n')); process.exit(1); }
}

main().catch(e => { console.error(e); process.exit(1); });
