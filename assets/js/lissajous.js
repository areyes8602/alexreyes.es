// ─── LISSAJOUS I ESPIRÒGRAF, al racó «Jocs i curiositats» (/docencia/juegos/lissajous/).
// Dues maneres de dibuixar amb moviments circulars: les corbes de Lissajous
// (x = sin(a·t + δ), y = sin(b·t)) i l'espirògraf (una roda dentada que gira dins
// d'un anell). Totes dues es tanquen perquè els nombres són enters, i el mcd diu quan.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const TT = {
    es: { rao: 'Razón', tanca: 'Se cierra tras', voltes: n => n === 1 ? '1 vuelta' : `${n} vueltas`, petals: 'Puntas', voltesr: 'Vueltas de la rueda', mcd: 'm.c.d.' },
    ca: { rao: 'Raó', tanca: 'Es tanca després de', voltes: n => n === 1 ? '1 volta' : `${n} voltes`, petals: 'Puntes', voltesr: 'Voltes de la roda', mcd: 'm.c.d.' },
    en: { rao: 'Ratio', tanca: 'Closes after', voltes: n => n === 1 ? '1 turn' : `${n} turns`, petals: 'Points', voltesr: 'Turns of the wheel', mcd: 'gcd' },
  };
  const TX = TT[L] || TT.es;
  const mcd = (a, b) => b ? mcd(b, a % b) : a;
  // Espirògraf: anell de R dents, roda de r dents, llapis a d (0–1) del radi de la roda.
  const espiro = (R, r, d, t) => { const k = (R - r) / r; return [(R - r) * Math.cos(t) + d * r * Math.cos(k * t), (R - r) * Math.sin(t) - d * r * Math.sin(k * t)]; };
  if (typeof module !== 'undefined') { module.exports = { mcd, espiro }; return; }

  const arrel = document.getElementById('lissajous');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#lj-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 560;
  const capa = document.createElement('canvas'); capa.width = CW; capa.height = CH; const kx = capa.getContext('2d');
  const PAL = ['#2a9d8f', '#e76f51', '#2a5bd7', '#c57a12', '#8b5cf6', '#15803d'];
  const E = { tab: 'lis', t: 0, ant: null, col: 0 };
  const v = id => +$(id).value;

  function params() {
    if (E.tab === 'lis') { const a = v('#lj-a'), b = v('#lj-b'), g = mcd(a, b); return { a, b, g, tmax: 2 * Math.PI / g * 1 }; }
    const R = v('#es-R'), r = v('#es-r'), d = v('#es-d') / 100, g = mcd(R, r); return { R, r, d, g, tmax: 2 * Math.PI * r / g };
  }
  function punt(t) {
    const p = params();
    if (E.tab === 'lis') { const fi = v('#lj-f') * Math.PI / 180; return [CW / 2 + 250 * Math.sin(p.a * t + fi), CH / 2 - 250 * Math.sin(p.b * t)]; }
    const s = 260 / p.R, q = espiro(p.R, p.r, p.d, t); return [CW / 2 + s * q[0], CH / 2 - s * q[1]];
  }
  function reinicia(netejar) {
    E.t = 0; E.ant = null;
    if (netejar) { kx.clearRect(0, 0, CW, CH); E.col = 0; } else E.col = (E.col + 1) % PAL.length;
    const p = params();
    arrel.dataset.tab = E.tab;
    arrel.querySelectorAll('[data-tab]').forEach(b => { if (b === arrel) return; const on = b.dataset.tab === E.tab; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    if (E.tab === 'lis') {
      $('#lj-a-val').textContent = p.a; $('#lj-b-val').textContent = p.b; $('#lj-f-val').textContent = v('#lj-f') + '°';
      $('#lj-dades').innerHTML = `<div><dt>${TX.rao}</dt><dd>${p.a / p.g} : ${p.b / p.g}</dd></div><div><dt>${TX.mcd}(${p.a}, ${p.b})</dt><dd>${p.g}</dd></div>`;
    } else {
      $('#es-R-val').textContent = p.R; $('#es-r-val').textContent = p.r; $('#es-d-val').textContent = v('#es-d') + ' %';
      $('#lj-dades').innerHTML = `<div><dt>${TX.mcd}(${p.R}, ${p.r})</dt><dd>${p.g}</dd></div><div><dt>${TX.petals}</dt><dd>${p.R / p.g}</dd></div><div><dt>${TX.voltesr}</dt><dd>${p.r / p.g}</dd></div>`;
    }
  }
  function dibuixa() {
    const dk = document.documentElement.dataset.theme === 'dark';
    const p = params(), pas = p.tmax / (E.tab === 'lis' ? 600 : 220 * p.r / p.g);
    // Avança uns quants passos per fotograma i els afegeix a la capa del dibuix.
    kx.strokeStyle = PAL[E.col]; kx.lineWidth = 2; kx.lineCap = 'round';
    for (let i = 0; i < 8 && E.t <= p.tmax + 1e-9; i++) { const q = punt(E.t); if (E.ant) { kx.beginPath(); kx.moveTo(...E.ant); kx.lineTo(...q); kx.stroke(); } E.ant = q; E.t += pas; }
    cx.clearRect(0, 0, CW, CH);
    if (E.tab === 'esp') {
      // L'anell i la roda al seu lloc.
      const s = 260 / p.R, t = Math.min(E.t, p.tmax);
      cx.strokeStyle = dk ? '#555' : '#d4d4d4'; cx.lineWidth = 6; cx.beginPath(); cx.arc(CW / 2, CH / 2, 260, 0, 2 * Math.PI); cx.stroke();
      const c = [CW / 2 + s * (p.R - p.r) * Math.cos(t), CH / 2 - s * (p.R - p.r) * Math.sin(t)];
      cx.fillStyle = dk ? 'rgba(255,255,255,.08)' : 'rgba(0,0,0,.05)'; cx.strokeStyle = dk ? '#777' : '#bbb'; cx.lineWidth = 2;
      cx.beginPath(); cx.arc(c[0], c[1], s * p.r, 0, 2 * Math.PI); cx.fill(); cx.stroke();
      const q = punt(t); cx.beginPath(); cx.moveTo(...c); cx.lineTo(...q); cx.stroke();
    }
    cx.drawImage(capa, 0, 0);
    if (E.ant) { cx.fillStyle = PAL[E.col]; cx.beginPath(); cx.arc(E.ant[0], E.ant[1], 5, 0, 2 * Math.PI); cx.fill(); }
  }
  (function bucle() { if (!document.hidden) dibuixa(); requestAnimationFrame(bucle); })();
  // A Lissajous, cada canvi torna a començar; a l'espirògraf, el dibuix nou es fa damunt de l'anterior.
  arrel.addEventListener('input', ev => {
    if (ev.target.type !== 'range') return;
    if (E.tab === 'lis') reinicia(true);
    else { $('#es-R-val').textContent = v('#es-R'); $('#es-r-val').textContent = v('#es-r'); $('#es-d-val').textContent = v('#es-d') + ' %'; }
  });
  arrel.addEventListener('change', ev => { if (ev.target.type === 'range' && E.tab === 'esp') reinicia(false); });
  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button'); if (!b) return;
    if (b.dataset.tab) { E.tab = b.dataset.tab; reinicia(true); }
    else if (b.id === 'lj-esborra') reinicia(true);
  });
  reinicia(true);
})();
