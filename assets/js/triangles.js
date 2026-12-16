// ─── TRIANGLES QUE AMAGUEN SORPRESES, al racó «Jocs i curiositats».
// Dues pàgines amb el mateix triangle que s'arrossega:
//   /napoleon-morley/  els triangles equilàters de Napoleó i de Morley;
//   /recta-euler/      circumcentre, baricentre i ortocentre alineats, i la circumferència dels nou punts.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { costats: 'Lados del triángulo azul', angles: 'Sus ángulos', nap: 'Siempre equilátero, muevas como muevas los vértices.', HG: 'HG : GO', ON: 'N está en el punto medio de OH', R9: 'Radio de los nueve puntos : R', si: 'sí', recta: 'O, G y H siempre están en una recta: la recta de Euler.', equi: 'En un triángulo equilátero los cuatro puntos coinciden y no hay recta.' },
    ca: { costats: 'Costats del triangle blau', angles: 'Els seus angles', nap: 'Sempre equilàter, moguis com moguis els vèrtexs.', HG: 'HG : GO', ON: 'N és al punt mitjà d\'OH', R9: 'Radi dels nou punts : R', si: 'sí', recta: 'O, G i H sempre són en una recta: la recta d\'Euler.', equi: 'En un triangle equilàter els quatre punts coincideixen i no hi ha recta.' },
    en: { costats: 'Sides of the blue triangle', angles: 'Its angles', nap: 'Always equilateral, however you move the vertices.', HG: 'HG : GO', ON: 'N is the midpoint of OH', R9: 'Nine-point radius : R', si: 'yes', recta: 'O, G and H always lie on a line: the Euler line.', equi: 'In an equilateral triangle the four points coincide and there is no line.' },
  };
  const TX = TT[L] || TT.es;
  const f = (x, d = 1) => x.toLocaleString(LOC, { minimumFractionDigits: d, maximumFractionDigits: d });
  const re = (a, b) => [a[0] - b[0], a[1] - b[1]], su = (a, b) => [a[0] + b[0], a[1] + b[1]], pr = (a, k) => [a[0] * k, a[1] * k];
  const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]), mig = (a, b) => [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2];
  const rot = (v, t) => [v[0] * Math.cos(t) - v[1] * Math.sin(t), v[0] * Math.sin(t) + v[1] * Math.cos(t)];
  const cr = (a, b) => a[0] * b[1] - a[1] * b[0];
  const talls = (p, u, q, v) => { const d = cr(u, v); if (Math.abs(d) < 1e-12) return null; const t = cr(re(q, p), v) / d; return su(p, pr(u, t)); };
  const angle = (A, B, C) => { const u = re(B, A), v = re(C, A); return Math.acos(Math.max(-1, Math.min(1, (u[0] * v[0] + u[1] * v[1]) / (Math.hypot(...u) * Math.hypot(...v))))); };
  // Orientació del triangle (signe de l'àrea) per saber cap a on és «fora».
  const ori = (A, B, C) => Math.sign(cr(re(B, A), re(C, A))) || 1;
  // Vèrtex de l'equilàter sobre PQ, fora (s = 1) o dins (s = −1) del triangle.
  function equi(P, Q, o, s) { return su(P, rot(re(Q, P), -o * s * Math.PI / 3)); }
  function napoleo(A, B, C, s) {
    const o = ori(A, B, C);
    const X = [[B, C, A], [C, A, B], [A, B, C]].map(([P, Q]) => { const R = equi(P, Q, o, s); return { P, Q, R, c: [(P[0] + Q[0] + R[0]) / 3, (P[1] + Q[1] + R[1]) / 3] }; });
    return X;
  }
  function morley(A, B, C) {
    // Per al costat BC: el trisector de B més proper a BC talla el de C més proper a BC.
    const o = ori(A, B, C);
    const pt = (P, Q, R) => {
      const aP = angle(P, Q, R), aQ = angle(Q, P, R);
      const u = rot(re(Q, P), o * aP / 3), v = rot(re(P, Q), -o * aQ / 3);
      return talls(P, u, Q, v);
    };
    // A, B, C en sentit antihorari si o > 0: el gir cap a dins des de PQ cap a R depèn de l'orientació.
    return [pt(B, C, A), pt(C, A, B), pt(A, B, C)];
  }
  function centres(A, B, C) {
    const G = [(A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3];
    const d = 2 * (A[0] * (B[1] - C[1]) + B[0] * (C[1] - A[1]) + C[0] * (A[1] - B[1]));
    const n = p => p[0] * p[0] + p[1] * p[1];
    const O = [(n(A) * (B[1] - C[1]) + n(B) * (C[1] - A[1]) + n(C) * (A[1] - B[1])) / d, (n(A) * (C[0] - B[0]) + n(B) * (A[0] - C[0]) + n(C) * (B[0] - A[0])) / d];
    const H = su(su(A, B), re(C, pr(O, 2))); // H = A + B + C − 2·O
    const N = mig(O, H), R = dist(O, A);
    const peu = (P, Q, R2) => { const u = re(R2, Q), t = ((P[0] - Q[0]) * u[0] + (P[1] - Q[1]) * u[1]) / (u[0] * u[0] + u[1] * u[1]); return su(Q, pr(u, t)); };
    const nou = [mig(B, C), mig(C, A), mig(A, B), peu(A, B, C), peu(B, C, A), peu(C, A, B), mig(A, H), mig(B, H), mig(C, H)];
    return { G, O, H, N, R, nou };
  }
  if (typeof module !== 'undefined') { module.exports = { napoleo, morley, centres }; return; }

  const arrel = document.getElementById('napoleon-morley') || document.getElementById('recta-euler');
  if (!arrel) return;
  const EULER = arrel.id === 'recta-euler';
  const $ = s => arrel.querySelector(s);
  const cv = $('canvas'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 540;
  const E = { P: EULER ? [[330, 120], [210, 430], [690, 430]] : [[400, 190], [300, 360], [560, 370]], drag: -1, tab: 'nap', dins: false };
  const col = dk => ({ tri: dk ? '#e5e5e5' : '#111', blau: dk ? '#7aa7e0' : '#1d4ed8', tar: dk ? '#c57a12' : '#f4a261', verd: dk ? '#5fc3ad' : '#15803d', vm: '#dc2626', gris: dk ? '#666' : '#bbb' });
  const linia = (a, b, c, w = 1.5, dash) => { cx.strokeStyle = c; cx.lineWidth = w; cx.setLineDash(dash || []); cx.beginPath(); cx.moveTo(...a); cx.lineTo(...b); cx.stroke(); cx.setLineDash([]); };
  const poli = (Q, fill, stroke, w = 2, alfa = 1) => { cx.beginPath(); Q.forEach((q, i) => i ? cx.lineTo(...q) : cx.moveTo(...q)); cx.closePath(); if (fill) { cx.globalAlpha = alfa; cx.fillStyle = fill; cx.fill(); cx.globalAlpha = 1; } if (stroke) { cx.strokeStyle = stroke; cx.lineWidth = w; cx.stroke(); } };
  const punt = (p, c, r = 5, t) => { cx.fillStyle = c; cx.beginPath(); cx.arc(p[0], p[1], r, 0, 2 * Math.PI); cx.fill(); if (t) { cx.font = '600 16px system-ui, sans-serif'; cx.fillText(t, p[0] + 8, p[1] - 8); } };
  function pinta() {
    const dk = document.documentElement.dataset.theme === 'dark', C = col(dk), [A, B, Cc] = E.P;
    cx.clearRect(0, 0, CW, CH);
    if (!EULER && E.tab === 'nap') {
      const X = napoleo(A, B, Cc, E.dins ? -1 : 1);
      poli([A, B, Cc], dk ? '#333' : '#f1f1f1', C.tri, 2.5);
      for (const x of X) { poli([x.P, x.Q, x.R], C.tar, C.tar, 1.5, 0.35); punt(x.c, C.blau, 4); }
      poli(X.map(x => x.c), C.blau, C.blau, 3, 0.2);
      const L3 = [dist(X[0].c, X[1].c), dist(X[1].c, X[2].c), dist(X[2].c, X[0].c)];
      dades(L3, X.map(x => x.c));
    } else if (!EULER) {
      const M = morley(A, B, Cc);
      poli([A, B, Cc], dk ? '#333' : '#f1f1f1', C.tri, 2.5);
      // Trisectors de cada vèrtex fins als punts de Morley.
      const V = [A, B, Cc];
      [[1, 2], [2, 0], [0, 1]].forEach(([i, j], m) => { linia(V[i], M[m], C.gris, 1.3); linia(V[j], M[m], C.gris, 1.3); });
      poli(M, C.blau, C.blau, 3, 0.25);
      M.forEach(p => punt(p, C.blau, 4));
      const L3 = [dist(M[0], M[1]), dist(M[1], M[2]), dist(M[2], M[0])];
      dades(L3, M);
    } else {
      const K = centres(A, B, Cc), op = id => $(id) && $(id).checked;
      if (op('#re-cerc')) { cx.strokeStyle = C.gris; cx.lineWidth = 1.2; cx.beginPath(); cx.arc(K.O[0], K.O[1], K.R, 0, 2 * Math.PI); cx.stroke(); }
      poli([A, B, Cc], dk ? '#333' : '#f6f6f6', C.tri, 2.5);
      if (op('#re-alt')) { [[A, K.nou[3]], [B, K.nou[4]], [Cc, K.nou[5]]].forEach(([p, q]) => { linia(p, q, C.tar, 1.4); linia(q, K.H, C.tar, 1, [4, 4]); }); }
      if (op('#re-med')) { [[A, K.nou[0]], [B, K.nou[1]], [Cc, K.nou[2]]].forEach(([p, q]) => linia(p, q, C.verd, 1.4)); }
      if (op('#re-mtz')) { K.nou.slice(0, 3).forEach(m => { const u = re(m, K.O), n = Math.hypot(...u) || 1; linia(K.O, su(m, pr(u, 40 / n)), C.blau, 1.2, [6, 4]); }); }
      const d = re(K.H, K.O), n = Math.hypot(...d);
      if (n > 1) linia(su(K.O, pr(d, -2000 / n)), su(K.O, pr(d, 2000 / n)), C.vm, 2.5);
      if (op('#re-nou')) { cx.strokeStyle = C.blau; cx.lineWidth = 2; cx.beginPath(); cx.arc(K.N[0], K.N[1], K.R / 2, 0, 2 * Math.PI); cx.stroke(); K.nou.forEach(p => punt(p, C.blau, 4.5)); }
      cx.fillStyle = dk ? '#fff' : '#111';
      punt(K.O, C.blau, 6, 'O'); punt(K.G, C.verd, 6, 'G'); punt(K.H, C.tar, 6, 'H'); if (op('#re-nou')) punt(K.N, C.blau, 5, 'N');
      const go = dist(K.G, K.O), hg = dist(K.H, K.G);
      $('#tr-dades').innerHTML = `<div><dt>${TX.HG}</dt><dd>${go > 0.5 ? f(hg / go, 2) + ' : 1' : '—'}</dd></div><div><dt>${TX.ON}</dt><dd>${TX.si}</dd></div><div><dt>${TX.R9}</dt><dd>1 : 2</dd></div>`;
      $('#tr-msg').textContent = n > 1 ? TX.recta : TX.equi;
    }
    E.P.forEach((p, i) => { cx.fillStyle = dk ? '#fff' : '#111'; cx.beginPath(); cx.arc(p[0], p[1], 9, 0, 2 * Math.PI); cx.fill(); cx.font = '700 17px system-ui, sans-serif'; cx.fillText('ABC'[i], p[0] + 12, p[1] + (i ? 18 : -10)); });
  }
  function dades(L3, Q) {
    const k = 100 / dist(E.P[1], E.P[2]); // el costat BC fa 100 unitats
    const a = [0, 1, 2].map(i => angle(Q[i], Q[(i + 1) % 3], Q[(i + 2) % 3]) * 180 / Math.PI);
    $('#tr-dades').innerHTML = `<div><dt>${TX.costats}</dt><dd>${L3.map(x => f(x * k)).join(' · ')}</dd></div><div><dt>${TX.angles}</dt><dd>${a.map(x => f(x, 1) + '°').join(' · ')}</dd></div>`;
    $('#tr-msg').textContent = TX.nap;
  }
  const pt = ev => { const r = cv.getBoundingClientRect(); return [(ev.clientX - r.left) * CW / r.width, (ev.clientY - r.top) * CH / r.height]; };
  cv.addEventListener('pointerdown', ev => { const p = pt(ev); let m = 50; E.drag = -1; E.P.forEach((q, i) => { const d = dist(p, q); if (d < m) { m = d; E.drag = i; } }); if (E.drag >= 0) cv.setPointerCapture(ev.pointerId); });
  cv.addEventListener('pointermove', ev => { if (E.drag < 0) return; const p = pt(ev); E.P[E.drag] = [Math.max(20, Math.min(CW - 20, p[0])), Math.max(20, Math.min(CH - 20, p[1]))]; pinta(); });
  cv.addEventListener('pointerup', () => { E.drag = -1; });
  function marca() {
    arrel.dataset.tab = E.tab;
    arrel.querySelectorAll('button[data-tab]').forEach(b => { const on = b.dataset.tab === E.tab; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
  }
  arrel.querySelectorAll('button[data-tab]').forEach(b => b.addEventListener('click', () => { E.tab = b.dataset.tab; marca(); pinta(); }));
  arrel.querySelectorAll('input[type=checkbox]').forEach(c => c.addEventListener('change', () => { E.dins = !!($('#nm-dins') && $('#nm-dins').checked); pinta(); }));
  new MutationObserver(pinta).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  marca(); pinta();
})();
