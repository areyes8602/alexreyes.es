// ─── LA FÓRMULA D'EULER, al racó «Jocs i curiositats» (/docencia/juegos/formula-euler/).
// Un poliedre convex fet de semiespais: tallar-li una punta afegeix un pla, i els
// vèrtexs, les arestes i les cares es tornen a comptar de zero. V − A + C sempre
// dona 2. Al tor (un poliedre amb forat) dona 0.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const TT = {
    es: { V: 'Vértices', A: 'Aristas', C: 'Caras', eu: 'V − A + C', tall: (k, dv, da, dc) => `Al cortar una punta donde se juntaban ${k} aristas: ${dv} vértices, ${da} aristas y ${dc} cara. Lo que se suma y lo que se resta se compensan.`, tor: 'En un poliedro con un agujero, V − A + C vale 0. El número depende de la forma, no del tamaño ni de los cortes: es un invariante topológico.', toca: 'Toca un vértice para cortar esa punta.' },
    ca: { V: 'Vèrtexs', A: 'Arestes', C: 'Cares', eu: 'V − A + C', tall: (k, dv, da, dc) => `En tallar una punta on s'ajuntaven ${k} arestes: ${dv} vèrtexs, ${da} arestes i ${dc} cara. El que se suma i el que es resta es compensen.`, tor: 'En un poliedre amb un forat, V − A + C val 0. El nombre depèn de la forma, no de la mida ni dels talls: és un invariant topològic.', toca: 'Toca un vèrtex per tallar aquella punta.' },
    en: { V: 'Vertices', A: 'Edges', C: 'Faces', eu: 'V − E + F', tall: (k, dv, da, dc) => `Cutting off a corner where ${k} edges met: ${dv} vertices, ${da} edges and ${dc} face. What is added and what is taken away cancel out.`, tor: 'On a polyhedron with a hole, V − E + F is 0. The number depends on the shape, not on its size or the cuts: it is a topological invariant.', toca: 'Tap a vertex to cut off that corner.' },
  };
  const TX = TT[L] || TT.es;
  const pe = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  const vx = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const re = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
  const norm = a => { const n = Math.hypot(...a); return a.map(x => x / n); };
  const EPS = 1e-7;
  // Plans n·x ≤ d. Torna vèrtexs, cares (índexs ordenats) i arestes.
  function poliedre(Pl) {
    const V = [];
    for (let i = 0; i < Pl.length; i++) for (let j = i + 1; j < Pl.length; j++) for (let k = j + 1; k < Pl.length; k++) {
      const a = Pl[i], b = Pl[j], c = Pl[k], bc = vx(b.n, c.n), det = pe(a.n, bc);
      if (Math.abs(det) < 1e-9) continue;
      const ca = vx(c.n, a.n), ab = vx(a.n, b.n);
      const p = [0, 1, 2].map(t => (a.d * bc[t] + b.d * ca[t] + c.d * ab[t]) / det);
      if (Pl.some(q => pe(q.n, p) > q.d + 1e-6)) continue;
      if (V.some(w => Math.hypot(...re(w, p)) < 1e-6)) continue;
      V.push(p);
    }
    const F = [];
    Pl.forEach((q, pi) => {
      const ids = V.map((v, i) => [v, i]).filter(([v]) => Math.abs(pe(q.n, v) - q.d) < 1e-6).map(x => x[1]);
      if (ids.length < 3) return;
      const c = ids.reduce((s, i) => s.map((x, t) => x + V[i][t] / ids.length), [0, 0, 0]);
      const u = norm(re(V[ids[0]], c)), w = vx(q.n, u);
      ids.sort((i, j) => { const a = re(V[i], c), b = re(V[j], c); return Math.atan2(pe(a, w), pe(a, u)) - Math.atan2(pe(b, w), pe(b, u)); });
      F.push({ ids, n: q.n, pi });
    });
    const A = new Set();
    for (const f of F) f.ids.forEach((i, k) => { const j = f.ids[(k + 1) % f.ids.length]; A.add(i < j ? `${i}-${j}` : `${j}-${i}`); });
    return { V, F, A: [...A].map(s => s.split('-').map(Number)) };
  }
  const INI = {
    cub: () => [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]].map(n => ({ n, d: 1 })),
    tetra: () => [[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]].map(n => ({ n: norm(n), d: 0.6 })),
    octa: () => [-1, 1].flatMap(a => [-1, 1].flatMap(b => [-1, 1].map(c => ({ n: norm([a, b, c]), d: 0.8 })))),
    prisma: () => Array.from({ length: 6 }, (_, k) => ({ n: [Math.cos(k * Math.PI / 3), Math.sin(k * Math.PI / 3), 0], d: 1 })).concat([{ n: [0, 0, 1], d: 1 }, { n: [0, 0, -1], d: 1 }]),
  };
  // Tall d'una punta: pla perpendicular a la direcció del centre, prou a prop perquè no arribi als veïns.
  function talla(Pl, P, vi) {
    const v = P.V[vi], c = P.V.reduce((s, w) => s.map((x, t) => x + w[t] / P.V.length), [0, 0, 0]), n = norm(re(v, c));
    const veins = P.A.filter(e => e.includes(vi)).map(e => P.V[e[0] === vi ? e[1] : e[0]]);
    const dmin = Math.min(...veins.map(w => pe(n, re(v, w))));
    return { Pl: Pl.concat([{ n, d: pe(n, v) - 0.3 * dmin }]), k: veins.length };
  }
  // Tor fet de 4 × 4 quadrilàters (secció quadrada que gira al voltant de l'eix).
  function tor() {
    const V = [], F = [], R = 1, r = 0.42, m = 4, s = 4;
    for (let i = 0; i < m; i++) for (let j = 0; j < s; j++) {
      const th = 2 * Math.PI * i / m + Math.PI / 4, ph = 2 * Math.PI * j / s + Math.PI / 4;
      V.push([(R + r * Math.cos(ph) * Math.SQRT2) * Math.cos(th), (R + r * Math.cos(ph) * Math.SQRT2) * Math.sin(th), r * Math.sin(ph) * Math.SQRT2]);
    }
    const id = (i, j) => ((i + m) % m) * s + ((j + s) % s);
    for (let i = 0; i < m; i++) for (let j = 0; j < s; j++) F.push({ ids: [id(i, j), id(i + 1, j), id(i + 1, j + 1), id(i, j + 1)] });
    const A = new Set(); for (const f of F) f.ids.forEach((a, k) => { const b = f.ids[(k + 1) % 4]; A.add(a < b ? `${a}-${b}` : `${b}-${a}`); });
    return { V, F, A: [...A].map(x => x.split('-').map(Number)) };
  }
  if (typeof module !== 'undefined') { module.exports = { poliedre, INI, talla, tor }; return; }

  const arrel = document.getElementById('formula-euler');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#fe-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 480;
  const E = { s: 'cub', Pl: INI.cub(), P: null, yaw: 0.7, pitch: 0.5, Q: [] };
  function proj(p) {
    const cy = Math.cos(E.yaw), sy = Math.sin(E.yaw), cp = Math.cos(E.pitch), sp = Math.sin(E.pitch);
    const x = p[0] * cy - p[1] * sy, y = p[0] * sy + p[1] * cy, z = p[2];
    const y2 = y * cp - z * sp, z2 = y * sp + z * cp, S = 150;
    return [CW / 2 + x * S, CH / 2 - z2 * S, y2];
  }
  function rotN(p) {
    const cy = Math.cos(E.yaw), sy = Math.sin(E.yaw), cp = Math.cos(E.pitch), sp = Math.sin(E.pitch);
    const x = p[0] * cy - p[1] * sy, y = p[0] * sy + p[1] * cy, z = p[2];
    return [x, y * cp - z * sp, y * sp + z * cp];
  }
  function pinta() {
    const dk = document.documentElement.dataset.theme === 'dark', P = E.P;
    cx.clearRect(0, 0, CW, CH);
    const Q = E.Q = P.V.map(proj);
    const ord = P.F.map(f => ({ f, z: f.ids.reduce((s, i) => s + Q[i][2], 0) / f.ids.length })).sort((a, b) => b.z - a.z);
    const n0 = INI[E.s] ? INI[E.s]().length : 1e9, visible = new Set();
    for (const { f } of ord) {
      // Normal girada: si mira cap a l'observador, la cara es veu (els convexos s'omplen opacs).
      const r = f.n ? rotN(f.n) : null, davant = !r || r[1] < 0;
      if (E.s !== 'tor' && !davant) continue;
      f.ids.forEach(i => visible.add(i));
      const tall = f.pi !== undefined && f.pi >= n0;
      cx.beginPath(); f.ids.forEach((i, k) => k ? cx.lineTo(Q[i][0], Q[i][1]) : cx.moveTo(Q[i][0], Q[i][1])); cx.closePath();
      const llum = r ? 0.55 + 0.45 * Math.max(0, -r[1] * 0.7 + r[2] * 0.5) : 0.8;
      cx.fillStyle = tall ? (dk ? '#c57a12' : '#f4a261') : (dk ? '#2b6f60' : '#2a9d8f');
      cx.globalAlpha = E.s === 'tor' ? 0.72 : 1; cx.fill();
      if (r) { cx.globalAlpha = 1 - llum; cx.fillStyle = '#000'; cx.fill(); }
      cx.globalAlpha = 1;
      cx.strokeStyle = dk ? '#e5e5e5' : '#123'; cx.lineWidth = 1.5; cx.stroke();
    }
    E.vis = visible;
    Q.forEach((q, i) => { if (!visible.has(i)) return; cx.fillStyle = dk ? '#fff' : '#111'; cx.beginPath(); cx.arc(q[0], q[1], 4, 0, 2 * Math.PI); cx.fill(); });
    const v = P.V.length, a = P.A.length, c = P.F.length;
    $('#fe-dades').innerHTML = `<div><dt>${TX.V}</dt><dd>${v}</dd></div><div><dt>${TX.A}</dt><dd>${a}</dd></div><div><dt>${TX.C}</dt><dd>${c}</dd></div><div><dt>${TX.eu}</dt><dd>${v} − ${a} + ${c} = ${v - a + c}</dd></div>`;
  }
  function refes(msg) { E.P = E.s === 'tor' ? tor() : poliedre(E.Pl); pinta(); $('#fe-msg').textContent = msg || (E.s === 'tor' ? TX.tor : TX.toca); }
  function tallaV(vi) {
    if (E.s === 'tor' || E.P.V.length > 120) return;
    const r = talla(E.Pl, E.P, vi); E.Pl = r.Pl; const P0 = E.P; E.P = poliedre(E.Pl);
    const dv = E.P.V.length - P0.V.length, da = E.P.A.length - P0.A.length, dc = E.P.F.length - P0.F.length, sg = x => (x >= 0 ? '+' : '−') + Math.abs(x);
    pinta(); $('#fe-msg').textContent = TX.tall(r.k, sg(dv), sg(da), sg(dc));
  }
  let ant = null, mogut = 0;
  const punt = ev => { const r = cv.getBoundingClientRect(); return [(ev.clientX - r.left) * CW / r.width, (ev.clientY - r.top) * CH / r.height]; };
  cv.addEventListener('pointerdown', ev => { ant = [ev.clientX, ev.clientY]; mogut = 0; cv.setPointerCapture(ev.pointerId); });
  cv.addEventListener('pointermove', ev => { if (!ant) return; const dx = ev.clientX - ant[0], dy = ev.clientY - ant[1]; mogut += Math.abs(dx) + Math.abs(dy); E.yaw += dx * 0.01; E.pitch = Math.max(-1.4, Math.min(1.4, E.pitch + dy * 0.01)); ant = [ev.clientX, ev.clientY]; pinta(); });
  cv.addEventListener('pointerup', ev => {
    ant = null; if (mogut > 6) return;
    const p = punt(ev); let m = 30, vi = -1; E.Q.forEach((q, i) => { const d = Math.hypot(q[0] - p[0], q[1] - p[1]); if (d < m && E.vis.has(i)) { m = d; vi = i; } });
    if (vi >= 0) tallaV(vi);
  });
  $('#fe-atzar').addEventListener('click', () => { if (E.s !== 'tor') tallaV(Math.floor(Math.random() * E.P.V.length)); });
  $('#fe-reinicia').addEventListener('click', () => { E.Pl = E.s === 'tor' ? [] : INI[E.s](); refes(); });
  function marca() { arrel.querySelectorAll('[data-s]').forEach(b => { const on = b.dataset.s === E.s; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); }); $('#fe-atzar').disabled = E.s === 'tor'; }
  arrel.querySelectorAll('[data-s]').forEach(b => b.addEventListener('click', () => { E.s = b.dataset.s; E.Pl = E.s === 'tor' ? [] : INI[E.s](); marca(); refes(); }));
  new MutationObserver(pinta).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  marca(); refes();
})();
