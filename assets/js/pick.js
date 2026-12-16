// ─── EL TEOREMA DE PICK, al racó «Jocs i curiositats» (/docencia/juegos/teorema-pick/).
// Un polígon amb els vèrtexs sobre una trama de punts. L'àrea es calcula amb la
// fórmula de la sabata i es compara amb I + B/2 − 1, comptant els punts de dins (I)
// i els de la vora (B). Els vèrtexs s'arrosseguen; tocar un punt n'afegeix un.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { I: 'Puntos de dentro (I)', B: 'Puntos del borde (B)', pick: 'I + B/2 − 1', area: 'Área (cuadraditos)', ok: 'Coinciden. Prueba otra forma: siempre coinciden.', creu: 'Los lados se cruzan: así no es un polígono simple y la fórmula no vale. Mueve un vértice.', ajuda: 'Arrastra los vértices. Toca un punto de la trama para añadir un vértice; toca un vértice para quitarlo.' },
    ca: { I: 'Punts de dins (I)', B: 'Punts de la vora (B)', pick: 'I + B/2 − 1', area: 'Àrea (quadradets)', ok: 'Coincideixen. Prova una altra forma: sempre coincideixen.', creu: 'Els costats es creuen: així no és un polígon simple i la fórmula no val. Mou un vèrtex.', ajuda: 'Arrossega els vèrtexs. Toca un punt de la trama per afegir un vèrtex; toca un vèrtex per treure\'l.' },
    en: { I: 'Points inside (I)', B: 'Points on the boundary (B)', pick: 'I + B/2 − 1', area: 'Area (unit squares)', ok: 'They match. Try another shape: they always match.', creu: 'The sides cross: this is not a simple polygon and the formula does not apply. Move a vertex.', ajuda: 'Drag the vertices. Tap a grid point to add a vertex; tap a vertex to remove it.' },
  };
  const TX = TT[L] || TT.es;
  const f = (x, d = 1) => x.toLocaleString(LOC, { minimumFractionDigits: d, maximumFractionDigits: d });
  const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) [a, b] = [b, a % b]; return a; };
  const area = P => Math.abs(P.reduce((s, p, i) => { const q = P[(i + 1) % P.length]; return s + p[0] * q[1] - q[0] * p[1]; }, 0)) / 2;
  const vora = P => P.reduce((s, p, i) => { const q = P[(i + 1) % P.length]; return s + gcd(q[0] - p[0], q[1] - p[1]); }, 0);
  const sobre = (P, x, y) => P.some((p, i) => { const q = P[(i + 1) % P.length]; return (q[0] - p[0]) * (y - p[1]) - (q[1] - p[1]) * (x - p[0]) === 0 && Math.min(p[0], q[0]) <= x && x <= Math.max(p[0], q[0]) && Math.min(p[1], q[1]) <= y && y <= Math.max(p[1], q[1]); });
  function dins(P, x, y) { let c = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) { const a = P[i], b = P[j]; if ((a[1] > y) !== (b[1] > y) && x < (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]) + a[0]) c = !c; } return c; }
  function interiors(P, W, H) { let n = 0; for (let x = 0; x <= W; x++) for (let y = 0; y <= H; y++) if (!sobre(P, x, y) && dins(P, x, y)) n++; return n; }
  function creuat(P) {
    const n = P.length, cr = (a, b, c) => (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]);
    for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
      if (j === i + 1 || (i === 0 && j === n - 1)) continue;
      const a = P[i], b = P[(i + 1) % n], c = P[j], d = P[(j + 1) % n];
      const d1 = cr(c, d, a), d2 = cr(c, d, b), d3 = cr(a, b, c), d4 = cr(a, b, d);
      if (((d1 > 0) !== (d2 > 0)) && ((d3 > 0) !== (d4 > 0)) && d1 && d2 && d3 && d4) return true;
      if (!d1 && sobre([c, d], a[0], a[1]) || !d3 && sobre([a, b], c[0], c[1])) return true;
    }
    return new Set(P.map(p => p.join())).size < n;
  }
  if (typeof module !== 'undefined') { module.exports = { area, vora, interiors, creuat }; return; }

  const arrel = document.getElementById('pick');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#pk-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 540;
  const W = 16, H = 9, S = 52, X0 = (CW - W * S) / 2, Y0 = (CH - H * S) / 2;
  const FORMES = [[[2, 1], [9, 2], [6, 7]], [[1, 1], [7, 1], [7, 4], [11, 4], [11, 8], [3, 8], [3, 5], [1, 5]], [[3, 2], [8, 1], [13, 3], [14, 7], [9, 8], [6, 6], [2, 7]]];
  const E = { P: FORMES[0].map(p => p.slice()), drag: -1, mogut: 0, k: 0 };
  const P2 = p => [X0 + p[0] * S, Y0 + (H - p[1]) * S];
  function pinta() {
    const dk = document.documentElement.dataset.theme === 'dark', P = E.P, cr = creuat(P);
    cx.clearRect(0, 0, CW, CH);
    cx.beginPath(); P.forEach((p, i) => { const q = P2(p); i ? cx.lineTo(...q) : cx.moveTo(...q); }); cx.closePath();
    cx.fillStyle = cr ? (dk ? '#5a2a2a' : '#fde2e2') : (dk ? '#21403a' : '#d9f2ec'); cx.fill();
    cx.strokeStyle = cr ? '#dc2626' : (dk ? '#5fc3ad' : '#0f766e'); cx.lineWidth = 3; cx.stroke();
    for (let x = 0; x <= W; x++) for (let y = 0; y <= H; y++) {
      const q = P2([x, y]), b = sobre(P, x, y), d = !b && dins(P, x, y);
      cx.fillStyle = b ? '#e76f51' : d ? (dk ? '#7dd3c0' : '#15803d') : (dk ? '#555' : '#c7c7c7');
      cx.beginPath(); cx.arc(q[0], q[1], b || d ? 6 : 3.5, 0, 2 * Math.PI); cx.fill();
    }
    for (const p of P) { const q = P2(p); cx.strokeStyle = dk ? '#fff' : '#111'; cx.lineWidth = 2.5; cx.beginPath(); cx.arc(q[0], q[1], 11, 0, 2 * Math.PI); cx.stroke(); }
    const A = area(P), B = vora(P), I = interiors(P, W, H);
    $('#pk-dades').innerHTML = `<div><dt>${TX.I}</dt><dd>${I}</dd></div><div><dt>${TX.B}</dt><dd>${B}</dd></div><div><dt>${TX.pick}</dt><dd>${f(I + B / 2 - 1)}</dd></div><div><dt>${TX.area}</dt><dd>${f(A)}</dd></div>`;
    const m = $('#pk-msg'); m.textContent = cr ? TX.creu : TX.ok; m.className = 'kb-msg ' + (cr ? 'ko' : 'ok');
  }
  const punt = ev => { const r = cv.getBoundingClientRect(); return [(ev.clientX - r.left) * CW / r.width, (ev.clientY - r.top) * CH / r.height]; };
  const reixa = p => [Math.max(0, Math.min(W, Math.round((p[0] - X0) / S))), Math.max(0, Math.min(H, Math.round(H - (p[1] - Y0) / S)))];
  cv.addEventListener('pointerdown', ev => {
    const p = punt(ev); E.mogut = 0; E.drag = -1; let m = 26;
    E.P.forEach((q, i) => { const r = P2(q), d = Math.hypot(r[0] - p[0], r[1] - p[1]); if (d < m) { m = d; E.drag = i; } });
    cv.setPointerCapture(ev.pointerId);
  });
  cv.addEventListener('pointermove', ev => {
    if (E.drag < 0) return; const g = reixa(punt(ev)), q = E.P[E.drag];
    if (g[0] !== q[0] || g[1] !== q[1]) { E.P[E.drag] = g; E.mogut++; pinta(); }
  });
  cv.addEventListener('pointerup', ev => {
    const g = reixa(punt(ev));
    if (E.drag >= 0) { if (!E.mogut && E.P.length > 3) { E.P.splice(E.drag, 1); pinta(); } E.drag = -1; return; }
    if (E.P.some(q => q[0] === g[0] && q[1] === g[1])) return;
    // S'afegeix al costat on menys allarga el contorn.
    let best = 0, cost = 1e9; const d = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]);
    E.P.forEach((a, i) => { const b = E.P[(i + 1) % E.P.length], c = d(a, g) + d(g, b) - d(a, b); if (c < cost) { cost = c; best = i; } });
    E.P.splice(best + 1, 0, g); pinta();
  });
  $('#pk-altra').addEventListener('click', () => { E.k = (E.k + 1) % FORMES.length; E.P = FORMES[E.k].map(p => p.slice()); pinta(); });
  $('#pk-ajuda').textContent = TX.ajuda;
  new MutationObserver(pinta).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  pinta();
})();
