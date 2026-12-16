// ─── EL PROBLEMA DEL SOFÀ, al racó «Jocs i curiositats» (/docencia/juegos/problema-sofa/).
// Quin és el sofà d'àrea més gran que pot girar la cantonada d'un passadís d'amplada 1?
// Es veuen el quadrat (1), el semicercle (π/2) i el de Hammersley (π/2 + 2/π) passant.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { area: 'Área', quad: 'Un cuadrado de lado 1 pasa sin girar, pero no aprovecha nada la esquina.', semi: 'Medio círculo de radio 1: gira alrededor de la esquina de dentro. Área π/2 ≈ 1,571.', ham: 'El sofá de Hammersley (1968): dos cuartos de círculo separados por un bloque con un agujero semicircular, por donde pasa la esquina mientras gira. Área π/2 + 2/π ≈ 2,207.', gerver: 'El de Gerver (1992) es un poco más grande, 2,2195, con un borde hecho de 18 trozos de curva.' },
    ca: { area: 'Àrea', quad: 'Un quadrat de costat 1 passa sense girar, però no aprofita gens la cantonada.', semi: 'Mig cercle de radi 1: gira al voltant de la cantonada de dins. Àrea π/2 ≈ 1,571.', ham: 'El sofà de Hammersley (1968): dos quarts de cercle separats per un bloc amb un forat semicircular, per on passa la cantonada mentre gira. Àrea π/2 + 2/π ≈ 2,207.', gerver: 'El de Gerver (1992) és una mica més gran, 2,2195, amb una vora feta de 18 trossos de corba.' },
    en: { area: 'Area', quad: 'A unit square gets through without turning, but makes no use of the corner.', semi: 'Half a disc of radius 1: it turns about the inner corner. Area π/2 ≈ 1.571.', ham: 'Hammersley\'s sofa (1968): two quarter discs separated by a block with a semicircular hole, which the corner passes through as it turns. Area π/2 + 2/π ≈ 2.207.', gerver: 'Gerver\'s (1992) is slightly bigger, 2.2195, with a boundary made of 18 pieces of curve.' },
  };
  const TX = TT[L] || TT.es;
  const RH = 2 / Math.PI;
  // Contorn de cada sofà al seu sistema: la vora plana a y = 0 i el cos a sota (fins a y = −1).
  function contorn(nom) {
    const P = [], arc = (c, r, a0, a1, n = 40) => { for (let i = 0; i <= n; i++) { const t = a0 + (a1 - a0) * i / n; P.push([c[0] + r * Math.cos(t), c[1] + r * Math.sin(t)]); } };
    if (nom === 'quad') return [[-0.5, 0], [0.5, 0], [0.5, -1], [-0.5, -1]];
    if (nom === 'semi') { arc([0, 0], 1, 0, -Math.PI); return P; }
    // Hammersley: vora de dalt, forat, vora de dalt, quart dret, base, quart esquerre.
    P.push([-RH - 1, 0]); arc([0, 0], RH, Math.PI, 2 * Math.PI); P.push([RH + 1, 0]); arc([RH, 0], 1, 0, -Math.PI / 2); arc([-RH, 0], 1, -Math.PI / 2, -Math.PI);
    return P;
  }
  const area = pts => { let s = 0; for (let i = 0; i < pts.length; i++) { const a = pts[i], b = pts[(i + 1) % pts.length]; s += a[0] * b[1] - b[0] * a[1]; } return Math.abs(s) / 2; };
  // Posició al llarg del moviment u ∈ [0, 3]: entra, gira i surt.
  function moviment(nom, u) {
    const r = nom === 'ham' ? RH : 0;
    if (nom === 'quad') return u < 1.5 ? { o: [0.5 - 2.4 * (1 - u / 1.5), 1], th: 0 } : { o: [0.5, 1 + 3 * (u - 1.5) / 1.5], th: 0 };
    if (u <= 1) return { o: [-r - 2.2 * (1 - u), 1], th: 0 };
    if (u <= 2) { const th = (u - 1) * Math.PI / 2; return { o: [-r * Math.cos(th), 1 + r * Math.sin(th)], th }; }
    return { o: [0, 1 + r + 3 * (u - 2)], th: Math.PI / 2 };
  }
  const mundi = (nom, u) => { const { o, th } = moviment(nom, u), c = Math.cos(th), s = Math.sin(th); return contorn(nom).map(([x, y]) => [o[0] + c * x - s * y, o[1] + s * x + c * y]); };
  // El sofà no pot sortir del passadís: {y ∈ [0,1], x ≤ 1} ∪ {x ∈ [0,1], y ≥ 0}.
  const dins = ([x, y]) => (y >= -1e-6 && y <= 1 + 1e-6 && x <= 1 + 1e-6) || (x >= -1e-6 && x <= 1 + 1e-6 && y >= -1e-6);
  if (typeof module !== 'undefined') { module.exports = { contorn, area, mundi, dins }; return; }

  const arrel = document.getElementById('sofa');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#so-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 560, S = 105, X0 = 560, Y0 = 470;
  const E = { s: 'ham', u: 0, rel: null, ult: 0 };
  const dk = () => document.documentElement.dataset.theme === 'dark';
  const P = ([x, y]) => [X0 + S * x, Y0 - S * y];
  function pinta() {
    cx.clearRect(0, 0, CW, CH);
    // El passadís en forma de L.
    cx.fillStyle = dk() ? '#1e293b' : '#eef2f7'; cx.beginPath(); [[-6, 0], [1, 0], [1, 6], [0, 6], [0, 1], [-6, 1]].forEach((q, i) => { const [x, y] = P(q); cx[i ? 'lineTo' : 'moveTo'](x, y); }); cx.closePath(); cx.fill();
    cx.strokeStyle = dk() ? '#94a3b8' : '#334155'; cx.lineWidth = 5; cx.beginPath();
    [[-6, 0], [1, 0], [1, 6]].forEach((q, i) => { const [x, y] = P(q); cx[i ? 'lineTo' : 'moveTo'](x, y); });
    [[-6, 1], [0, 1], [0, 6]].forEach((q, i) => { const [x, y] = P(q); cx[i ? 'lineTo' : 'moveTo'](x, y); }); cx.stroke();
    const pts = mundi(E.s, E.u);
    cx.fillStyle = 'rgba(231,111,81,0.85)'; cx.strokeStyle = dk() ? '#fff' : '#7c2d12'; cx.lineWidth = 2; cx.beginPath(); pts.forEach((q, i) => { const [x, y] = P(q); cx[i ? 'lineTo' : 'moveTo'](x, y); }); cx.closePath(); cx.fill(); cx.stroke();
    const [ix, iy] = P([0, 1]); cx.fillStyle = dk() ? '#fbbf24' : '#b45309'; cx.beginPath(); cx.arc(ix, iy, 5, 0, 2 * Math.PI); cx.fill();
    // L'àrea exacta (el contorn dibuixat és una aproximació amb trossos rectes).
    const A = { quad: 1, semi: Math.PI / 2, ham: Math.PI / 2 + 2 / Math.PI }[E.s];
    $('#so-dades').innerHTML = `<div><dt>${TX.area}</dt><dd>${A.toLocaleString(LOC, { maximumFractionDigits: 3, minimumFractionDigits: 3 })}</dd></div>`;
    $('#so-msg').textContent = TX[E.s] + (E.s === 'ham' ? ' ' + TX.gerver : '');
    $('#so-u').value = Math.round(E.u * 100);
  }
  function para() { cancelAnimationFrame(E.rel); E.rel = null; $('#so-play').textContent = $('#so-play').dataset.juga; }
  function bucle(ts) { if (E.ult) E.u += (ts - E.ult) / 1000 * 0.45; E.ult = ts; if (E.u >= 3) { E.u = 3; pinta(); para(); return; } pinta(); E.rel = requestAnimationFrame(bucle); }
  $('#so-play').addEventListener('click', () => { if (E.rel) { para(); return; } if (E.u >= 3) E.u = 0; E.ult = 0; E.rel = requestAnimationFrame(bucle); $('#so-play').textContent = $('#so-play').dataset.atura; });
  $('#so-u').addEventListener('input', () => { para(); E.u = +$('#so-u').value / 100; pinta(); });
  arrel.querySelectorAll('button[data-s]').forEach(b => b.addEventListener('click', () => { E.s = b.dataset.s; arrel.querySelectorAll('button[data-s]').forEach(x => { const on = x === b; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); }); para(); E.u = 0; pinta(); }));
  new MutationObserver(pinta).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  arrel.querySelector('button[data-s="ham"]').classList.add('on');
  pinta();
})();
