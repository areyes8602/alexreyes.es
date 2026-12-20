// Fa els PDF de les pràctiques d'aula de Jocs i curiositats a partir de l'HTML que
// escriu scripts/build_practiques.py a /tmp/practiques/ (feines.json).
// Ús: python3 scripts/build_practiques.py && node scripts/build_practiques.js
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const ARREL = path.resolve(__dirname, '..');
const ANY = new Date().getFullYear();
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
const peu = titol => `<style>.f{font-family:'Helvetica Neue',Helvetica,Arial,sans-serif;font-size:7.5pt;color:#64748b;flex:1;padding-top:2.2mm;border-top:0.6pt solid #e2e8f0;display:flex;justify-content:space-between;align-items:center}.p{background:#4338ca;color:#fff;border-radius:99px;padding:.4mm 2.4mm;font-weight:700;-webkit-print-color-adjust:exact}</style>
<div style="width:100%;padding:0 16mm;display:flex;box-sizing:border-box"><div class="f"><span>${esc(titol)} · &copy; ${ANY} Àlex Reyes</span><span class="p"><span class="pageNumber"></span> / <span class="totalPages"></span></span></div></div>`;

(async () => {
  const feines = JSON.parse(fs.readFileSync('/tmp/practiques/feines.json', 'utf8'));
  const nav = await chromium.launch();
  const pag = await nav.newPage();
  for (const f of feines) {
    await pag.goto('file://' + f.html);
    const desti = path.join(ARREL, f.pdf);
    fs.mkdirSync(path.dirname(desti), { recursive: true });
    await pag.pdf({ path: desti, format: 'A4', printBackground: true, displayHeaderFooter: true,
      headerTemplate: '<span></span>', footerTemplate: peu(f.titol),
      margin: { top: '14mm', right: '16mm', bottom: '18mm', left: '16mm' } });
    console.log('  ✓', f.pdf);
  }
  await nav.close();
})();
