// ─── BILLARS MATEMÀTICS, al racó «Jocs i curiositats» (/docencia/juegos/billares/).
// Una bola que rebota sense fregament en una taula rectangular, el·líptica o en forma
// d'estadi. A l'el·lipse, si passa per un focus, sempre torna a passar per l'altre;
// a l'estadi (Bunimovich), el moviment és caòtic.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { rebots: 'Rebotes', ajuda: 'Arrastra desde un punto de la mesa para lanzar la bola en esa dirección.', rect: 'En la mesa rectangular el ángulo nunca cambia: la bola solo recorre unas pocas direcciones, y si la pendiente no es una fracción acaba pasando cerca de todas partes.', elip: 'En la elipse, la bola queda siempre dentro de una zona limitada por otra elipse o hipérbola con los mismos focos (la «cáustica»).', focus: 'Ha pasado por un foco: rebote tras rebote vuelve a pasar por el otro, y la trayectoria se va pegando al eje mayor.', est: 'En el estadio, el movimiento es caótico: dos tiros casi iguales acaban separándose y la bola llena toda la mesa.' },
    ca: { rebots: 'Rebots', ajuda: 'Arrossega des d\'un punt de la taula per llançar la bola en aquella direcció.', rect: 'A la taula rectangular l\'angle no canvia mai: la bola només recorre unes poques direccions, i si el pendent no és una fracció acaba passant a prop de tot arreu.', elip: 'A l\'el·lipse, la bola queda sempre dins d\'una zona limitada per una altra el·lipse o hipèrbola amb els mateixos focus (la «càustica»).', focus: 'Ha passat per un focus: rebot rere rebot torna a passar per l\'altre, i la trajectòria es va enganxant a l\'eix major.', est: 'A l\'estadi, el moviment és caòtic: dos tirs gairebé iguals acaben separant-se i la bola omple tota la taula.' },
    en: { rebots: 'Bounces', ajuda: 'Drag from a point on the table to shoot the ball in that direction.', rect: 'On the rectangular table the angle never changes: the ball only travels in a few directions, and if the slope is not a fraction it ends up passing close to everywhere.', elip: 'In the ellipse, the ball always stays inside a region bounded by another ellipse or hyperbola with the same foci (the “caustic”).', focus: 'It went through a focus: bounce after bounce it passes through the other one, and the path hugs the major axis.', est: 'In the stadium, the motion is chaotic: two nearly equal shots drift apart and the ball fills the whole table.' },
  };
  const TX = TT[L] || TT.es;
  const A = 1.6, B = 1, C = Math.sqrt(A * A - B * B), LL = 0.6, R = 1;
  const dot = (u, v) => u[0] * v[0] + u[1] * v[1];
  // Següent xoc des de p en la direcció d (unitari): [punt, normal cap endins].
  function xoc(forma, p, d) {
    let best = Infinity, n = null;
    const prova = (t, nn) => { if (t > 1e-9 && t < best) { best = t; n = nn; } };
    if (forma === 'rect') {
      if (d[0]) { prova((A - p[0]) / d[0], [-1, 0]); prova((-A - p[0]) / d[0], [1, 0]); }
      if (d[1]) { prova((B - p[1]) / d[1], [0, -1]); prova((-B - p[1]) / d[1], [0, 1]); }
    } else if (forma === 'elip') {
      const a = d[0] * d[0] / (A * A) + d[1] * d[1] / (B * B), b = 2 * (p[0] * d[0] / (A * A) + p[1] * d[1] / (B * B)), c = p[0] * p[0] / (A * A) + p[1] * p[1] / (B * B) - 1;
      const t = (-b + Math.sqrt(Math.max(0, b * b - 4 * a * c))) / (2 * a), q = [p[0] + t * d[0], p[1] + t * d[1]], g = [q[0] / (A * A), q[1] / (B * B)], m = Math.hypot(...g);
      prova(t, [-g[0] / m, -g[1] / m]);
    } else {
      // Estadi: dos segments horitzontals i dues semicircumferències.
      for (const s of [1, -1]) { if (d[1]) { const t = (s * R - p[1]) / d[1], x = p[0] + t * d[0]; if (Math.abs(x) <= LL) prova(t, [0, -s]); } }
      for (const s of [1, -1]) {
        const o = [s * LL, 0], w = [p[0] - o[0], p[1] - o[1]], b = dot(w, d), c = dot(w, w) - R * R, disc = b * b - c;
        if (disc >= 0) for (const t of [-b + Math.sqrt(disc), -b - Math.sqrt(disc)]) { const q = [p[0] + t * d[0], p[1] + t * d[1]]; if (s * (q[0] - o[0]) >= -1e-12) prova(t, [-(q[0] - o[0]) / R, -(q[1] - o[1]) / R]); }
      }
    }
    return [[p[0] + best * d[0], p[1] + best * d[1]], n];
  }
  function cami(forma, p, d, k) {
    const P = [p]; let q = p, e = d;
    for (let i = 0; i < k; i++) { const [h, n] = xoc(forma, q, e); const s = 2 * dot(e, n); e = [e[0] - s * n[0], e[1] - s * n[1]]; const m = Math.hypot(...e); e = [e[0] / m, e[1] / m]; P.push(h); q = h; }
    return P;
  }
  // Distància d'un segment a un punt (per saber si passa per un focus).
  const distSeg = (a, b, p) => { const v = [b[0] - a[0], b[1] - a[1]], w = [p[0] - a[0], p[1] - a[1]], t = Math.max(0, Math.min(1, dot(v, w) / dot(v, v))); return Math.hypot(a[0] + t * v[0] - p[0], a[1] + t * v[1] - p[1]); };
  if (typeof module !== 'undefined') { module.exports = { cami, distSeg, C }; return; }

  const arrel = document.getElementById('billar');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#bl-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 560, S = 240, X0 = CW / 2, Y0 = CH / 2;
  const E = { f: 'elip', p: [-C, 0], d: [Math.cos(1.1), Math.sin(1.1)], k: 60, arr: null, anim: 0, rel: null, doble: false };
  const dk = () => document.documentElement.dataset.theme === 'dark';
  const P = q => [X0 + S * q[0], Y0 - S * q[1]];
  const dins = q => E.f === 'rect' ? Math.abs(q[0]) < A && Math.abs(q[1]) < B : E.f === 'elip' ? q[0] * q[0] / (A * A) + q[1] * q[1] / (B * B) < 1 : (Math.abs(q[0]) <= LL ? Math.abs(q[1]) < R : Math.hypot(Math.abs(q[0]) - LL, q[1]) < R);
  function taula() {
    cx.beginPath();
    if (E.f === 'rect') cx.rect(X0 - S * A, Y0 - S * B, 2 * S * A, 2 * S * B);
    else if (E.f === 'elip') cx.ellipse(X0, Y0, S * A, S * B, 0, 0, 2 * Math.PI);
    else { cx.arc(X0 + S * LL, Y0, S * R, -Math.PI / 2, Math.PI / 2); cx.arc(X0 - S * LL, Y0, S * R, Math.PI / 2, 3 * Math.PI / 2); cx.closePath(); }
    cx.fillStyle = dk() ? '#12392f' : '#e3f2ea'; cx.fill(); cx.strokeStyle = dk() ? '#7dd3b0' : '#1f6f50'; cx.lineWidth = 6; cx.stroke();
  }
  function pinta() {
    cx.clearRect(0, 0, CW, CH); taula();
    if (E.f === 'elip') for (const s of [-1, 1]) { const [x, y] = P([s * C, 0]); cx.fillStyle = dk() ? '#fbbf24' : '#b45309'; cx.beginPath(); cx.arc(x, y, 6, 0, 2 * Math.PI); cx.fill(); }
    const tira = (d, col, w) => {
      const Q = cami(E.f, E.p, d, E.k), n = Math.min(Q.length, Math.floor(E.anim) + 1);
      cx.strokeStyle = col; cx.lineWidth = w; cx.globalAlpha = E.k > 120 ? 0.5 : 0.85; cx.beginPath();
      for (let i = 0; i < n; i++) { const [x, y] = P(Q[i]); cx[i ? 'lineTo' : 'moveTo'](x, y); }
      cx.stroke(); cx.globalAlpha = 1; return Q;
    };
    const Q = tira(E.d, '#e76f51', 1.6);
    if (E.doble) { const a = Math.atan2(E.d[1], E.d[0]) + 0.002; tira([Math.cos(a), Math.sin(a)], '#2a9d8f', 1.6); }
    const [x, y] = P(E.p); cx.fillStyle = dk() ? '#fff' : '#111'; cx.beginPath(); cx.arc(x, y, 7, 0, 2 * Math.PI); cx.fill();
    if (E.arr) { const [a, b] = P(E.arr); cx.strokeStyle = dk() ? '#fff' : '#111'; cx.setLineDash([5, 5]); cx.lineWidth = 2; cx.beginPath(); cx.moveTo(x, y); cx.lineTo(a, b); cx.stroke(); cx.setLineDash([]); }
    const focus = E.f === 'elip' && Q.slice(1).some((q, i) => distSeg(Q[i], q, [C, 0]) < 0.003 || distSeg(Q[i], q, [-C, 0]) < 0.003);
    $('#bl-msg').textContent = E.f === 'rect' ? TX.rect : E.f === 'est' ? TX.est : focus ? TX.focus : TX.elip;
    $('#bl-dades').innerHTML = `<div><dt>${TX.rebots}</dt><dd>${Math.min(E.k, Math.floor(E.anim))}</dd></div>`;
    $('#bl-k-val').textContent = E.k;
  }
  function llança() { cancelAnimationFrame(E.rel); E.anim = 0; const f = () => { E.anim += Math.max(0.5, E.k / 120); pinta(); if (E.anim < E.k) E.rel = requestAnimationFrame(f); }; f(); }
  const punt = ev => { const r = cv.getBoundingClientRect(); return [((ev.clientX - r.left) * CW / r.width - X0) / S, -((ev.clientY - r.top) * CH / r.height - Y0) / S]; };
  cv.addEventListener('pointerdown', ev => { const q = punt(ev); if (!dins(q)) return; E.p = q; E.arr = q; cv.setPointerCapture(ev.pointerId); cancelAnimationFrame(E.rel); E.anim = 0; pinta(); });
  cv.addEventListener('pointermove', ev => { if (!E.arr) return; E.arr = punt(ev); pinta(); });
  cv.addEventListener('pointerup', () => { if (!E.arr) return; const v = [E.arr[0] - E.p[0], E.arr[1] - E.p[1]], m = Math.hypot(...v); E.arr = null; if (m > 0.02) E.d = [v[0] / m, v[1] / m]; llança(); });
  const marca = (sel, b) => arrel.querySelectorAll(sel).forEach(x => { const on = x === b; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); });
  arrel.querySelectorAll('button[data-f]').forEach(b => b.addEventListener('click', () => {
    E.f = b.dataset.f; arrel.dataset.f = E.f; marca('button[data-f]', b);
    E.p = E.f === 'elip' ? [-C, 0] : [-0.4, 0.15]; const a = E.f === 'rect' ? Math.atan(1 / Math.PI) : 1.1; E.d = [Math.cos(a), Math.sin(a)]; llança();
  }));
  $('#bl-k').addEventListener('input', () => { E.k = +$('#bl-k').value; E.anim = E.k; pinta(); });
  $('#bl-focus').addEventListener('click', () => { E.p = [-C, 0]; const a = 0.4 + Math.random() * 2.2; E.d = [Math.cos(a), Math.sin(a)]; llança(); });
  $('#bl-atzar').addEventListener('click', () => { let q; do { q = [(Math.random() * 2 - 1) * A, (Math.random() * 2 - 1) * B]; } while (!dins(q)); E.p = q; const a = Math.random() * 2 * Math.PI; E.d = [Math.cos(a), Math.sin(a)]; llança(); });
  $('#bl-doble').addEventListener('change', () => { E.doble = $('#bl-doble').checked; pinta(); });
  new MutationObserver(pinta).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  marca('button[data-f]', arrel.querySelector('button[data-f="elip"]')); arrel.dataset.f = 'elip';
  llança();
})();
