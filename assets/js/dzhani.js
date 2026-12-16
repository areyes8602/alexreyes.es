// ─── L'EFECTE DZHANIBÉKOV, al racó «Jocs i curiositats» (/docencia/juegos/efecto-dzhanibekov/).
// Un llibre (una capsa de costats 3, 2 i 1) que gira lliure a l'espai. Al voltant de l'eix
// llarg o del curt gira estable; al voltant de l'intermedi, de tant en tant fa mitja volta.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { voltes: 'Volteretas', t: 'Tiempo', est: 'Gira alrededor de este eje de forma estable: la pequeña perturbación inicial no crece.', ines: 'Alrededor del eje intermedio el giro es inestable: cada cierto tiempo el libro da media vuelta, aunque nadie lo toque.', graf: 'Giro alrededor de cada eje (en el sistema del libro)', eixos: ['largo', 'intermedio', 'corto'] },
    ca: { voltes: 'Tombarelles', t: 'Temps', est: 'Gira al voltant d\'aquest eix de manera estable: la petita pertorbació inicial no creix.', ines: 'Al voltant de l\'eix intermedi el gir és inestable: cada cert temps el llibre fa mitja volta, encara que ningú no el toqui.', graf: 'Gir al voltant de cada eix (en el sistema del llibre)', eixos: ['llarg', 'intermedi', 'curt'] },
    en: { voltes: 'Flips', t: 'Time', est: 'It spins steadily about this axis: the small initial wobble does not grow.', ines: 'About the intermediate axis the spin is unstable: every so often the book turns half over, though nobody touches it.', graf: 'Spin about each axis (in the book\'s frame)', eixos: ['long', 'intermediate', 'short'] },
  };
  const TX = TT[L] || TT.es;
  // Capsa de costats 3 (x), 2 (y) i 1 (z): I ∝ (b²+c², a²+c², a²+b²) = (5, 10, 13).
  const D = [3, 2, 1], I = [5, 10, 13];
  const euler = w => [(I[1] - I[2]) * w[1] * w[2] / I[0], (I[2] - I[0]) * w[2] * w[0] / I[1], (I[0] - I[1]) * w[0] * w[1] / I[2]];
  function rk4(w, h) {
    const k1 = euler(w), k2 = euler(w.map((x, i) => x + h / 2 * k1[i])), k3 = euler(w.map((x, i) => x + h / 2 * k2[i])), k4 = euler(w.map((x, i) => x + h * k3[i]));
    return w.map((x, i) => x + h / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]));
  }
  // Compta els canvis de signe de la component del gir de l'eix triat.
  function simula(eix, T, h = 0.002) { let w = [0.05, 0.05, 0.05]; w[eix] = 3; let v = 0, s = Math.sign(w[eix]); for (let t = 0; t < T; t += h) { w = rk4(w, h); const n = Math.sign(w[eix]); if (n !== s) { v++; s = n; } } return v; }
  if (typeof module !== 'undefined') { module.exports = { rk4, simula, I }; return; }

  const arrel = document.getElementById('dzhani');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#dz-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 440;
  const gv = $('#dz-graf'), gx = gv.getContext('2d'); const GW = gv.width = 900, GH = gv.height = 170;
  const E = { eix: 1, w: null, R: null, t: 0, v: 0, s: 1, hist: [], rel: null };
  const COLS = ['#e76f51', '#2a9d8f', '#7c3aed'];
  const dk = () => document.documentElement.dataset.theme === 'dark';
  const mul = (A, B) => A.map(r => [0, 1, 2].map(j => r[0] * B[0][j] + r[1] * B[1][j] + r[2] * B[2][j]));
  // Rotació d'angle |v| al voltant de v (Rodrigues).
  function rot(v) {
    const a = Math.hypot(...v); if (a < 1e-12) return [[1, 0, 0], [0, 1, 0], [0, 0, 1]];
    const [x, y, z] = v.map(c => c / a), c = Math.cos(a), s = Math.sin(a), C = 1 - c;
    return [[c + x * x * C, x * y * C - z * s, x * z * C + y * s], [y * x * C + z * s, c + y * y * C, y * z * C - x * s], [z * x * C - y * s, z * y * C + x * s, c + z * z * C]];
  }
  function inicia() { E.w = [0.05, 0.05, 0.05]; E.w[E.eix] = 3; E.R = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]; E.t = 0; E.v = 0; E.s = 1; E.hist = []; pinta(); }
  function pas() {
    for (let i = 0; i < 20; i++) {
      const h = 0.002; E.w = rk4(E.w, h); E.R = mul(E.R, rot(E.w.map(c => c * h))); E.t += h;
      const n = Math.sign(E.w[E.eix]); if (n !== E.s) { E.v++; E.s = n; }
    }
    E.hist.push(E.w.slice()); if (E.hist.length > 600) E.hist.shift();
    pinta();
  }
  // Vista: l'eix del moment angular (fix a l'espai) cap amunt i una mica inclinat.
  const V = (() => { const a = 0.45; return [[1, 0, 0], [0, Math.cos(a), -Math.sin(a)], [0, Math.sin(a), Math.cos(a)]]; })();
  function pinta() {
    cx.clearRect(0, 0, CW, CH);
    // La base de l'espai: l'eix inicial de gir apunta cap amunt a la pantalla.
    const B = E.eix === 0 ? [[0, 1, 0], [0, 0, 1], [1, 0, 0]] : E.eix === 1 ? [[0, 0, 1], [1, 0, 0], [0, 1, 0]] : [[1, 0, 0], [0, 1, 0], [0, 0, 1]];
    const T = mul(V, mul(B, E.R)), S = 70;
    const pr = p => { const q = [0, 1, 2].map(i => T[i][0] * p[0] + T[i][1] * p[1] + T[i][2] * p[2]); return [CW / 2 + S * q[0], CH / 2 - S * q[2], q[1]]; };
    const h = D.map(d => d / 2), cares = [];
    for (let ax = 0; ax < 3; ax++) for (const sg of [-1, 1]) {
      const u = (ax + 1) % 3, v = (ax + 2) % 3, pts = [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([a, b]) => { const p = [0, 0, 0]; p[ax] = sg * h[ax]; p[u] = a * h[u]; p[v] = b * h[v]; return pr(p); });
      cares.push({ pts, z: pts.reduce((s, p) => s + p[2], 0) / 4, col: COLS[ax], sg });
    }
    // Eix fix de l'espai (on apuntava el gir al principi).
    cx.setLineDash([6, 6]); cx.strokeStyle = dk() ? '#888' : '#aaa'; cx.lineWidth = 2; cx.beginPath(); cx.moveTo(CW / 2, 20); cx.lineTo(CW / 2, CH - 20); cx.stroke(); cx.setLineDash([]);
    cares.sort((a, b) => a.z - b.z).forEach(c => {
      cx.beginPath(); c.pts.forEach((p, i) => cx[i ? 'lineTo' : 'moveTo'](p[0], p[1])); cx.closePath();
      cx.fillStyle = c.col; cx.globalAlpha = c.sg > 0 ? 0.95 : 0.6; cx.fill(); cx.globalAlpha = 1; cx.strokeStyle = dk() ? '#111' : '#fff'; cx.lineWidth = 2; cx.stroke();
    });
    // Gràfica de les tres components del gir.
    gx.clearRect(0, 0, GW, GH);
    gx.strokeStyle = dk() ? '#444' : '#ddd'; gx.lineWidth = 1; gx.beginPath(); gx.moveTo(0, GH / 2); gx.lineTo(GW, GH / 2); gx.stroke();
    [0, 1, 2].forEach(k => { gx.strokeStyle = COLS[k]; gx.lineWidth = k === E.eix ? 3 : 1.5; gx.beginPath(); E.hist.forEach((w, i) => gx[i ? 'lineTo' : 'moveTo'](i * GW / 600, GH / 2 - w[k] / 3.2 * (GH / 2 - 8))); gx.stroke(); });
    $('#dz-dades').innerHTML = `<div><dt>${TX.t}</dt><dd>${E.t.toLocaleString(LOC, { maximumFractionDigits: 1, minimumFractionDigits: 1 })} s</dd></div><div><dt>${TX.voltes}</dt><dd>${E.v}</dd></div>`;
    $('#dz-msg').textContent = E.eix === 1 ? TX.ines : TX.est;
    $('#dz-llegenda').innerHTML = TX.graf + ': ' + [0, 1, 2].map(k => `<span class="sf-l" style="border-color:${COLS[k]}"></span>${TX.eixos[k]}`).join(' ');
  }
  function para() { clearInterval(E.rel); E.rel = null; }
  arrel.querySelectorAll('button[data-eix]').forEach(b => b.addEventListener('click', () => { E.eix = +b.dataset.eix; arrel.querySelectorAll('button[data-eix]').forEach(x => { const on = x === b; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); }); inicia(); }));
  $('#dz-play').addEventListener('click', () => { if (E.rel) { para(); $('#dz-play').textContent = $('#dz-play').dataset.juga; } else { E.rel = setInterval(pas, 20); $('#dz-play').textContent = $('#dz-play').dataset.atura; } });
  $('#dz-reinicia').addEventListener('click', inicia);
  new MutationObserver(pinta).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  arrel.querySelector('button[data-eix="1"]').classList.add('on');
  inicia();
  E.rel = setInterval(pas, 20); $('#dz-play').textContent = $('#dz-play').dataset.atura;
})();
