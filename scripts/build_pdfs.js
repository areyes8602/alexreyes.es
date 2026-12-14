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
  const leftover = await page.evaluate(transformDom, { mode, collection: job.collection });
  // KaTeX puede haber renderizado ya (onload del script); repasamos por si quedó algo sin pintar.
  await page.evaluate(() => {
    if (window.renderMathInElement) window.renderMathInElement(document.body, {
      delimiters: [{ left: '$$', right: '$$', display: true }, { left: '\\[', right: '\\]', display: true },
                   { left: '$', right: '$', display: false }, { left: '\\(', right: '\\)', display: false }],
      throwOnError: false,
    });
  });
  await page.addStyleTag({ content: PRINT_CSS });
  await page.emulateMedia({ media: 'print' });
  await page.evaluate(() => document.fonts.ready);
  await page.evaluate(() => Promise.all(Array.from(document.images).map(i => i.complete ? 1 :
    new Promise(r => { i.onload = i.onerror = r; }))));
  await page.waitForTimeout(400);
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
    format: 'A4', printBackground: false, preferCSSPageSize: false,
    margin: { top: '22mm', right: '16mm', bottom: '20mm', left: '16mm' },
    displayHeaderFooter: true,
    headerTemplate: headerTemplate(title, job.solutions ? mode : 'sin', job.lang),
    footerTemplate: footerTemplate(job.lang),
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
