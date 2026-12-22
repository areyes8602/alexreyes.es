#!/usr/bin/env node
// build_cos3d.js — dibuixa els cossos en 3D dins del HTML.
//
// Cada <div class="c3" data-c3='{…}' data-aria="…"></div> rep a dins el seu SVG, fet amb el mateix
// motor que el fa girar al navegador (assets/js/cos3d.js): la figura es veu sense JavaScript i
// als PDF. L'especificació és la del data-c3 (es descriu a dalt d'assets/js/cos3d.js).
// També hi posa el CSS i el JS del visor. Idempotent: es torna a dibuixar sempre des de data-c3.
//
// Ús:  node scripts/build_cos3d.js              totes les pàgines
//      node scripts/build_cos3d.js fitxer.html …   només aquestes
//      node scripts/build_cos3d.js --check      diu quines no estan al dia (surt amb 1)
const fs = require('fs'), path = require('path'), crypto = require('crypto');
const { aText } = require('../assets/js/cos3d.js');
const ARREL = path.resolve(__dirname, '..');
const CHECK = process.argv.includes('--check');
let fitxers = process.argv.slice(2).filter(a => !a.startsWith('--'));
function camina(d, out) {
  for (const e of fs.readdirSync(d, { withFileTypes: true })) {
    if (e.name === 'node_modules' || e.name.startsWith('.')) continue;
    const p = path.join(d, e.name);
    if (e.isDirectory()) camina(p, out); else if (e.name.endsWith('.html')) out.push(p);
  }
  return out;
}
if (!fitxers.length) fitxers = camina(ARREL, []);
const des = s => s.replace(/&#39;/g, "'").replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
// Les pàgines que fan servir el visor el carreguen al <head>; la versió surt del contingut.
const APPS = /\/(poliedres|revolucio)\.js/;
const ver = f => crypto.createHash('sha256').update(fs.readFileSync(path.join(ARREL, f))).digest('hex').slice(0, 10);
const CAP = `<link rel="stylesheet" href="/assets/css/cos3d.css?v=${ver('assets/css/cos3d.css')}">\n<script defer src="/assets/js/cos3d.js?v=${ver('assets/js/cos3d.js')}"></script>\n`;
let n = 0, canvis = [];
for (const f of fitxers) {
  const s = fs.readFileSync(f, 'utf8'); if (!s.includes('data-c3=') && !APPS.test(s)) continue;
  let i = 0;
  let t = s.replace(/<div class="c3([^"]*)" data-c3='([^']*)'( data-aria="([^"]*)")?>(?:<svg class="c3-svg"[\s\S]*?<\/svg>)?<\/div>/g, (_, cl, js, a, aria) => {
    n++; return `<div class="c3${cl}" data-c3='${js}'${a || ''}>${aText(JSON.parse(des(js)), des(aria || ''), 'c3g' + (i++))}</div>`;
  });
  t = t.replace(/<link rel="stylesheet" href="\/assets\/css\/cos3d\.css[^>]*>\n<script defer src="\/assets\/js\/cos3d\.js[^>]*><\/script>\n/, '').replace('</head>', CAP + '</head>');
  if (t !== s) { canvis.push(path.relative(ARREL, f)); if (!CHECK) fs.writeFileSync(f, t); }
}
console.log(`${n} cossos; ${canvis.length} pàgines ${CHECK ? 'desfasades' : 'escrites'}`);
if (CHECK && canvis.length) { console.log(canvis.join('\n')); process.exit(1); }
