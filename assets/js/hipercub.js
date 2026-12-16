// ─── L'HIPERCUB, al racó «Jocs i curiositats» (/docencia/juegos/hipercubo/).
// Segment, quadrat, cub i tesseracte: es dibuixa la seva ombra en perspectiva (de 4D a 3D
// i de 3D a la pantalla). En 4D pot girar en plans que no existeixen al nostre espai.
// Cada direcció té el seu color, i una taula compta vèrtexs, arestes, cares i cubs.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const TT = {
    es: { dim: 'Dimensión', noms: ['Punto', 'Segmento', 'Cuadrado', 'Cubo', 'Teseracto'], cols: ['Vértices', 'Aristas', 'Caras', 'Cubos', 'Teseractos'] },
    ca: { dim: 'Dimensió', noms: ['Punt', 'Segment', 'Quadrat', 'Cub', 'Tesseracte'], cols: ['Vèrtexs', 'Arestes', 'Cares', 'Cubs', 'Tesseractes'] },
    en: { dim: 'Dimension', noms: ['Point', 'Segment', 'Square', 'Cube', 'Tesseract'], cols: ['Vertices', 'Edges', 'Faces', 'Cubes', 'Tesseracts'] },
  };
  const TX = TT[L] || TT.es;
  const comb = (n, k) => { let r = 1; for (let i = 1; i <= k; i++) r = r * (n - k + i) / i; return r; };
  // Nombre de cares de dimensió k d'un hipercub de dimensió d: C(d, k)·2^(d − k).
  const cares = (d, k) => comb(d, k) * 2 ** (d - k);
  if (typeof module !== 'undefined') { module.exports = { cares }; return; }

  const arrel = document.getElementById('hipercub');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#hc-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 500;
  const COL = ['#e76f51', '#2a9d8f', '#e9c46a', '#8b5cf6'];
  const E = { d: 4, yaw: 0.5, pitch: 0.35, a4: 0, b4: 0, gir4: true, gir3: true };

  function dibuixa() {
    const dk = document.documentElement.dataset.theme === 'dark';
    cx.clearRect(0, 0, CW, CH);
    const d = E.d, V = [];
    for (let m = 0; m < 2 ** d; m++) V.push([0, 1, 2, 3].map(i => i < d ? ((m >> i) & 1 ? 1 : -1) : 0));
    // Gir en els plans x–w i y–z... (el de x–w només té sentit amb 4 dimensions).
    const rot = p => {
      let [x, y, z, w] = p;
      const c1 = Math.cos(E.a4), s1 = Math.sin(E.a4); [x, w] = [x * c1 - w * s1, x * s1 + w * c1];
      const c2 = Math.cos(E.b4), s2 = Math.sin(E.b4); [z, w] = [z * c2 - w * s2, z * s2 + w * c2];
      return [x, y, z, w];
    };
    const Q = V.map(p => {
      let [x, y, z, w] = d === 4 ? rot(p) : p;
      const k4 = 2.6 / (3.2 - w * 0.9); x *= k4; y *= k4; z *= k4;
      const cy = Math.cos(E.yaw), sy = Math.sin(E.yaw), cp = Math.cos(E.pitch), sp = Math.sin(E.pitch);
      const X = x * cy - y * sy, Y = x * sy + y * cy, y2 = Y * cp - z * sp, z2 = Y * sp + z * cp;
      const k = 170 * 4 / (6 - y2);
      return [CW / 2 + X * k, CH / 2 - z2 * k, y2, w];
    });
    const arestes = [];
    for (let a = 0; a < V.length; a++) for (let i = 0; i < d; i++) { const b = a ^ (1 << i); if (b > a) arestes.push([a, b, i]); }
    arestes.sort((p, q) => (Q[q[0]][2] + Q[q[1]][2]) - (Q[p[0]][2] + Q[p[1]][2]));
    for (const [a, b, i] of arestes) { cx.strokeStyle = COL[i]; cx.lineWidth = 3; cx.globalAlpha = 0.9; cx.beginPath(); cx.moveTo(Q[a][0], Q[a][1]); cx.lineTo(Q[b][0], Q[b][1]); cx.stroke(); }
    cx.globalAlpha = 1;
    for (const q of Q) { cx.fillStyle = dk ? '#eee' : '#222'; cx.beginPath(); cx.arc(q[0], q[1], 3 + (d === 4 ? (q[3] + 1) * 1.5 : 1.5), 0, 2 * Math.PI); cx.fill(); }
  }
  function taula() {
    let h = `<thead><tr><th>${TX.dim}</th>${TX.cols.map(c => `<th>${c}</th>`).join('')}</tr></thead><tbody>`;
    for (let d = 0; d <= 4; d++) h += `<tr class="${d === E.d ? 'on' : ''}"><th>${d} · ${TX.noms[d]}</th>${[0, 1, 2, 3, 4].map(k => `<td>${k <= d ? cares(d, k) : ''}</td>`).join('')}</tr>`;
    $('#hc-taula').innerHTML = h + '</tbody>';
    arrel.querySelectorAll('[data-d]').forEach(b => { const on = +b.dataset.d === E.d; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    $('#hc-4d').disabled = E.d < 4;
  }
  let ant = null;
  cv.addEventListener('pointerdown', ev => { ant = [ev.clientX, ev.clientY]; E.gir3 = false; cv.setPointerCapture(ev.pointerId); });
  cv.addEventListener('pointermove', ev => { if (!ant) return; E.yaw += (ev.clientX - ant[0]) * 0.01; E.pitch = Math.max(-1.4, Math.min(1.4, E.pitch + (ev.clientY - ant[1]) * 0.01)); ant = [ev.clientX, ev.clientY]; dibuixa(); });
  cv.addEventListener('pointerup', () => { ant = null; });
  (function bucle() {
    if (!document.hidden) { if (E.gir4 && E.d === 4) { E.a4 += 0.008; E.b4 += 0.005; } if (E.gir3) E.yaw += 0.003; dibuixa(); }
    requestAnimationFrame(bucle);
  })();
  arrel.addEventListener('click', ev => { const b = ev.target.closest('button'); if (b && b.dataset.d) { E.d = +b.dataset.d; taula(); dibuixa(); } });
  $('#hc-4d').addEventListener('change', ev => { E.gir4 = ev.target.checked; });
  taula();
})();
