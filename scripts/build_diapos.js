#!/usr/bin/env node
// build_diapos.js — PDF de diapositivas de los apuntes (vista de presentación).
//
// Procesa las páginas que llevan el bloque <!-- diapos:start --> (lo pone
// scripts/add_diapos.py): abre cada una con ?diapos=pdf, donde
// assets/js/diapositivas.js monta todas las diapositivas (1280×720) con las
// soluciones abiertas, y las imprime en el PDF que dice su data-pdf.
//
// Uso:
//     node scripts/build_diapos.js                 genera lo que haya cambiado
//     node scripts/build_diapos.js --force         todo
//     node scripts/build_diapos.js --check         lista los que faltan o están desfasados (exit 1)
//     node scripts/build_diapos.js aula/…/index.html [otro]
//     KATEX_LOCAL_DIR=/ruta/katex/dist  CONCURRENCY=4   (opcionales)
//
// assets/data/diapos-manifest.json guarda un hash de la página y del CSS/JS de
// la vista: solo se regenera si cambia (un PDF nunca sale igual byte a byte).

const fs = require('fs');
const path = require('path');
const http = require('http');
const crypto = require('crypto');
const { chromium } = require('playwright');

const REPO = path.resolve(__dirname, '..');
const MANIFEST = path.join(REPO, 'assets/data/diapos-manifest.json');
const VERSIO = 1; // súbela si cambias el render y quieres regenerar todo
const CONCURRENCY = parseInt(process.env.CONCURRENCY || '4', 10);
const KATEX_LOCAL_DIR = process.env.KATEX_LOCAL_DIR || '';
const argv = process.argv.slice(2);
const FORCE = argv.includes('--force');
const CHECK = argv.includes('--check');
const only = argv.filter(a => !a.startsWith('--'));

const sha = s => crypto.createHash('sha256').update(s).digest('hex').slice(0, 16);
const CT = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'application/javascript',
  '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.webp': 'image/webp',
  '.woff2': 'font/woff2', '.woff': 'font/woff', '.ttf': 'font/ttf', '.json': 'application/json' };

function walk(dir, out = []) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    if (e.name === 'node_modules' || e.name.startsWith('.')) continue;
    const p = path.join(dir, e.name);
    if (e.isDirectory()) walk(p, out);
    else if (e.name.endsWith('.html')) out.push(p);
  }
  return out;
}
function comuns() {
  return sha(['style.css', 'assets/css/aula.css', 'assets/css/examenes.css', 'assets/css/apunts.css',
    'assets/css/diapositivas.css', 'assets/js/diapositivas.js']
    .map(f => fs.readFileSync(path.join(REPO, f), 'utf8')).join('\n') + VERSIO);
}
function feina(file, base) {
  const html = fs.readFileSync(file, 'utf8');
  const m = html.match(/<!-- diapos:start -->.*?data-pdf="([^"]+)".*?<!-- diapos:end -->/s);
  if (!m) return null;
  const rel = path.relative(REPO, file);
  return { file, rel, url: '/' + rel.replace(/index\.html$/, ''), pdf: path.join(REPO, m[1]),
    hash: sha(html.replace(/\?v=[0-9A-Za-z]+/g, '') + base) };
}
function serve() {
  return new Promise(ok => {
    const s = http.createServer((req, res) => {
      let u = decodeURIComponent(req.url.split('?')[0].split('#')[0]);
      let f = path.join(REPO, u);
      if (!f.startsWith(REPO)) { res.writeHead(403); return res.end(); }
      if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, 'index.html');
      if (!fs.existsSync(f)) { res.writeHead(404); return res.end(); }
      res.writeHead(200, { 'Content-Type': CT[path.extname(f)] || 'application/octet-stream' });
      fs.createReadStream(f).pipe(res);
    });
    s.listen(0, '127.0.0.1', () => ok(s));
  });
}

async function imprimeix(ctx, base, j) {
  const page = await ctx.newPage();
  if (KATEX_LOCAL_DIR) {
    await page.route('**/cdn.jsdelivr.net/npm/katex@0.16.9/dist/**', route => {
      const f = path.join(KATEX_LOCAL_DIR, route.request().url().split('/dist/')[1].split('?')[0]);
      if (fs.existsSync(f)) return route.fulfill({ status: 200, contentType: CT[path.extname(f)] || 'application/octet-stream', body: fs.readFileSync(f) });
      return route.continue();
    });
  }
  // El PDF usa la letra del sistema (como build_pdfs.js): Inter no hace falta.
  await page.route('**/fonts.googleapis.com/**', r => r.fulfill({ status: 200, contentType: 'text/css', body: '' }));
  await page.goto(base + j.url + '?diapos=pdf', { waitUntil: 'load', timeout: 60000 });
  await page.waitForSelector('html[data-diapos]', { timeout: 180000 });
  const n = await page.evaluate(() => +document.documentElement.getAttribute('data-diapos'));
  const err = await page.evaluate(() => document.querySelectorAll('.katex-error').length);
  const bytes = await page.pdf({ width: '1280px', height: '720px', printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
  fs.writeFileSync(j.pdf, bytes);
  await page.close();
  return { n, err };
}

function desa(man) {
  const ord = Object.fromEntries(Object.keys(man).sort().map(k => [k, man[k]]));
  fs.writeFileSync(MANIFEST, JSON.stringify(ord, null, 1) + '\n');
}

(async () => {
  const base0 = comuns();
  const files = only.length ? only.map(f => path.resolve(REPO, f)) : ['aula', 'ca/aula', 'en/aula'].flatMap(d => fs.existsSync(path.join(REPO, d)) ? walk(path.join(REPO, d)) : []);
  const man = fs.existsSync(MANIFEST) ? JSON.parse(fs.readFileSync(MANIFEST, 'utf8')) : {};
  const jobs = files.map(f => feina(f, base0)).filter(Boolean);
  const pend = jobs.filter(j => FORCE || only.length || man[j.rel] !== j.hash || !fs.existsSync(j.pdf));
  if (CHECK) {
    pend.forEach(j => console.log('falta o desfasado:', path.relative(REPO, j.pdf)));
    process.exit(pend.length ? 1 : 0);
  }
  console.log(`${jobs.length} páginas con diapositivas, ${pend.length} por generar`);
  if (!pend.length) return;
  const server = await serve();
  const base = `http://127.0.0.1:${server.address().port}`;
  const browser = await chromium.launch();
  let i = 0, mal = 0;
  async function obrer() {
    while (i < pend.length) {
      const j = pend[i++];
      try {
        // Un context nou per pàgina: lang-persist.js desa l'idioma de la primera i
        // redirigiria les altres a la seva versió (tots els PDF sortirien iguals).
        const ctx = await browser.newContext({ viewport: { width: 1280, height: 720 } });
        let r;
        try { r = await imprimeix(ctx, base, j); } finally { await ctx.close(); }
        man[j.rel] = j.hash;
        desa(man);  // a cada página: si se corta a medias, no se repite lo hecho
        console.log(`  ${path.relative(REPO, j.pdf)}  ${r.n} diapositivas${r.err ? `  ⚠ ${r.err} .katex-error` : ''}`);
      } catch (e) { mal++; console.error(`  ✗ ${j.rel}: ${e.message.split('\n')[0]}`); }
    }
  }
  await Promise.all(Array.from({ length: CONCURRENCY }, obrer));
  await browser.close(); server.close();
  desa(man);
  if (mal) process.exit(1);
})();
