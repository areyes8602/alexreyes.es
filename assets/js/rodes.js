// ─── RODES QUADRADES, al racó «Jocs i curiositats» (/docencia/juegos/ruedas-cuadradas/).
// Una roda poligonal regular roda sense lliscar sobre un camí fet de catenàries
// invertides, y = −r·cosh(x/r), i el seu eix es manté sempre a la mateixa alçada.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { eix: 'Altura del eje', cons: 'siempre la misma', tram: 'Cada tramo del camino', costat: 'Lado de la rueda', sense: 'Sin el camino adecuado, el eje da saltos.' },
    ca: { eix: "Alçada de l'eix", cons: 'sempre la mateixa', tram: 'Cada tram del camí', costat: 'Costat de la roda', sense: "Sense el camí adequat, l'eix fa salts." },
    en: { eix: 'Height of the axle', cons: 'always the same', tram: 'Each piece of road', costat: 'Side of the wheel', sense: 'Without the right road, the axle jumps.' },
  };
  const TX = TT[L] || TT.es;
  const f = (x, d) => x.toLocaleString(LOC, { maximumFractionDigits: d, minimumFractionDigits: d });

  // Roda de n costats amb radi inscrit r. Recorregut S (longitud d'arc del camí) →
  // centre de la roda i angle girat. Cada tram: x ∈ [−r·asinh(tan(π/n)), +…].
  // Vèrtexs de la roda (en el seu sistema, amb un costat horitzontal a sota).
  const vertexs = (n, r) => [...Array(n)].map((_, i) => { const a = -Math.PI / 2 + Math.PI / n + i * 2 * Math.PI / n, R = r / Math.cos(Math.PI / n); return [R * Math.cos(a), R * Math.sin(a)]; });
  // Posició del centre i angle girat després de recórrer S. Amb camí: el punt de contacte
  // és (s, −r) al sistema de la roda i la roda està girada −atan(s/r). Sense camí
  // (terra pla a y = −r): la roda bascula sobre un vèrtex.
  function estat(n, r, S, cami) {
    const Lt = 2 * r * Math.tan(Math.PI / n), D = 2 * r * Math.asinh(Math.tan(Math.PI / n));
    if (cami) {
      const k = Math.round(S / Lt), s = S - k * Lt;
      return { c: [k * D + r * Math.asinh(s / r), 0], ang: -Math.atan(s / r) - k * 2 * Math.PI / n };
    }
    const k = Math.floor(S / Lt), u = (S - k * Lt) / Lt, a = Math.PI / n - u * 2 * Math.PI / n, Rc = r / Math.cos(Math.PI / n);
    return { c: [k * Lt + Lt / 2 - Rc * Math.sin(a), -r + Rc * Math.cos(a)], ang: -(k + u) * 2 * Math.PI / n };
  }
  // Comprovació: el vèrtex o el punt de contacte toca el camí.
  function comprova(n, r, S) {
    const { c, ang } = estat(n, r, S, true), Lt = 2 * r * Math.tan(Math.PI / n), k = Math.round(S / Lt), s = S - k * Lt;
    const fi = ang + k * 2 * Math.PI / n, co = Math.cos(fi), sn = Math.sin(fi), p = [c[0] + s * co + r * sn, c[1] + s * sn - r * co];
    const D = 2 * r * Math.asinh(Math.tan(Math.PI / n)), kk = Math.round(p[0] / D), y = -r * Math.cosh((p[0] - kk * D) / r);
    return [c[1], p[1] - y];
  }
  if (typeof module !== 'undefined') { module.exports = { estat, comprova, vertexs }; return; }

  const arrel = document.getElementById('rodes');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#rq-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 420;
  const E = { n: 4, S: 0, viu: true, cami: true, rastre: [] };
  const R0 = 1;

  function dibuixa() {
    const d = document.documentElement.dataset.theme === 'dark';
    cx.clearRect(0, 0, CW, CH);
    const n = E.n, r = R0, S = 70, Y0 = 150;
    const Lt = 2 * r * Math.tan(Math.PI / n), D = 2 * r * Math.asinh(Math.tan(Math.PI / n));
    const { c, ang } = estat(n, r, E.S, E.cami);
    const despl = c[0] * S - CW / 2; // la càmera segueix la roda
    const P = (x, y) => [x * S - despl, Y0 - y * S];
    // El camí.
    cx.fillStyle = d ? '#3a3631' : '#e8e2d6'; cx.strokeStyle = d ? '#bfa27a' : '#8a6a3c'; cx.lineWidth = 2;
    cx.beginPath(); cx.moveTo(0, CH);
    const xa = (despl - 20) / S, xb = (despl + CW + 20) / S;
    for (let x = xa; x <= xb; x += 0.01) {
      let y;
      if (E.cami) { const k = Math.round(x / D), u = x - k * D; y = -r * Math.cosh(u / r); } else y = -r;
      const p = P(x, y); cx.lineTo(p[0], p[1]);
    }
    cx.lineTo(CW, CH); cx.closePath(); cx.fill(); cx.stroke();
    // La línia de l'eix (horitzontal).
    cx.setLineDash([6, 6]); cx.strokeStyle = d ? '#777' : '#bbb'; cx.lineWidth = 1; const e0 = P(0, 0); cx.beginPath(); cx.moveTo(0, e0[1]); cx.lineTo(CW, e0[1]); cx.stroke(); cx.setLineDash([]);
    // Rastre de l'eix.
    const pc = P(c[0], c[1]); E.rastre.push([c[0], c[1]]); if (E.rastre.length > 500) E.rastre.shift();
    cx.strokeStyle = d ? '#f0b45a' : '#c2410c'; cx.lineWidth = 2; cx.beginPath(); E.rastre.forEach(([x, y], i) => { const p = P(x, y); i ? cx.lineTo(p[0], p[1]) : cx.moveTo(p[0], p[1]); }); cx.stroke();
    // El carro: una plataforma damunt l'eix.
    cx.fillStyle = d ? '#4b5563' : '#475569'; cx.fillRect(pc[0] - 90, pc[1] - 110, 180, 26);
    cx.fillRect(pc[0] - 4, pc[1] - 86, 8, 86);
    // La roda.
    const V = vertexs(n, r), co = Math.cos(ang), sn = Math.sin(ang);
    cx.beginPath(); V.forEach(([x, y], i) => { const p = P(c[0] + x * co - y * sn, c[1] + x * sn + y * co); i ? cx.lineTo(p[0], p[1]) : cx.moveTo(p[0], p[1]); }); cx.closePath();
    cx.fillStyle = d ? '#3c8f7c' : '#2a9d8f'; cx.fill(); cx.strokeStyle = d ? '#d7f0ea' : '#14524a'; cx.lineWidth = 2.5; cx.stroke();
    // Un radi marcat per veure el gir.
    const m = P(c[0] + 0.8 * co, c[1] + 0.8 * sn); cx.beginPath(); cx.moveTo(pc[0], pc[1]); cx.lineTo(m[0], m[1]); cx.stroke();
    cx.fillStyle = d ? '#eee' : '#fff'; cx.beginPath(); cx.arc(pc[0], pc[1], 6, 0, 2 * Math.PI); cx.fill(); cx.stroke();
  }
  function dades() {
    const n = E.n, r = R0;
    $('#rq-dades').innerHTML = `<div><dt>${TX.costat}</dt><dd>${f(2 * r * Math.tan(Math.PI / n), 3)}</dd></div><div><dt>${TX.tram}</dt><dd>y = −cosh x</dd></div><div><dt>${TX.eix}</dt><dd>${E.cami ? TX.cons : '—'}</dd></div>`;
    $('#rq-msg').textContent = E.cami ? '' : TX.sense;
    arrel.querySelectorAll('[data-n]').forEach(b => { const on = +b.dataset.n === n; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
  }
  function bucle() { if (E.viu && !document.hidden) { E.S += 0.02; dibuixa(); } requestAnimationFrame(bucle); }
  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button'); if (!b) return;
    if (b.dataset.n) { E.n = +b.dataset.n; E.S = 0; E.rastre = []; dades(); }
    else if (b.id === 'rq-pausa') { E.viu = !E.viu; b.classList.toggle('on', !E.viu); }
  });
  $('#rq-cami').addEventListener('change', ev => { E.cami = ev.target.checked; E.S = 0; E.rastre = []; dades(); });
  dades(); requestAnimationFrame(bucle);
})();
