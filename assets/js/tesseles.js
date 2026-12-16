// ─── TESSEL·LACIONS A LA MANERA D'ESCHER, al racó «Jocs i curiositats»
// (/docencia/juegos/teselaciones/). Es parteix d'un quadrat o d'un hexàgon i es
// deformen les vores arrossegant-ne els punts: el que es treu d'una vora
// apareix a la vora oposada (una translació), i per això la peça continua
// omplint el pla sense forats ni encavalcaments.
(function () {
  'use strict';
  const arrel = document.getElementById('tesseles');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#ts-cv'), cx = cv.getContext('2d');
  const CW = 900, CH = 560; cv.width = CW; cv.height = CH;
  const PAL = { 2: ['#2a9d8f', '#e9c46a'], 3: ['#2a9d8f', '#e9c46a', '#f4a261'] };
  const E = { forma: 'quadrat', vores: [], drag: null, nets: true };

  // La forma base: vèrtexs, vores base (de a a b), la translació de cada una i
  // com es recorre la vora de la peça (vora base k, desplaçada o no, i el sentit).
  function forma() {
    if (E.forma === 'quadrat') {
      const S = 120;
      const A = [0, 0], B = [S, 0], C = [S, S], D = [0, S];
      return { S, base: [[A, B, [0, S]], [A, D, [S, 0]]], cami: [[0, 0, 1], [1, 1, 1], [0, 1, -1], [1, 0, -1]],
        xarxa: [[S, 0], [0, S]], color: (i, j) => ((i + j) % 2 + 2) % 2, n: 2, centre: [S / 2, S / 2] };
    }
    const R = 72, V = [0, 1, 2, 3, 4, 5].map(k => [R * Math.cos(k * Math.PI / 3), R * Math.sin(k * Math.PI / 3)]);
    const T = k => [-V[(k + 1) % 6][0] - V[k][0], -V[(k + 1) % 6][1] - V[k][1]];
    return { base: [0, 1, 2].map(k => [V[k], V[k + 1], T(k)]),
      cami: [[0, 0, 1], [1, 0, 1], [2, 0, 1], [0, 1, -1], [1, 1, -1], [2, 1, -1]],
      xarxa: [T(0), T(1)], color: (i, j) => (((i - j) % 3) + 3) % 3, n: 3, centre: [0, 0] };
  }
  // Cada vora base guarda els seus punts de control en coordenades absolutes.
  function recta(F) { return F.base.map(([a, b]) => [1 / 3, 2 / 3].map(t => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t])); }
  function atzar(F) {
    return F.base.map(([a, b]) => {
      const d = [b[0] - a[0], b[1] - a[1]], n = [-d[1], d[0]];
      return [1 / 3, 2 / 3].map(t => { const s = (Math.random() - 0.5) * 0.45; return [a[0] + d[0] * t + n[0] * s, a[1] + d[1] * t + n[1] * s]; });
    });
  }
  // El contorn de la peça, punt a punt.
  function contorn(F) {
    const pts = [];
    for (const [k, despl, sentit] of F.cami) {
      const [a, b, T] = F.base[k], t = despl ? T : [0, 0];
      let l = [a, ...E.vores[k], b].map(p => [p[0] + t[0], p[1] + t[1]]);
      if (sentit < 0) l = l.reverse();
      pts.push(...l.slice(0, -1));
    }
    return pts;
  }
  let F = forma();
  function origen() { return [CW / 2 - F.centre[0], CH / 2 - F.centre[1]]; }
  function dibuixa() {
    const fosc = document.documentElement.dataset.theme === 'dark';
    cx.fillStyle = fosc ? '#1c1c1c' : '#fff'; cx.fillRect(0, 0, CW, CH);
    const pts = contorn(F), [ox, oy] = origen(), [u, v] = F.xarxa, pal = PAL[F.n];
    for (let i = -9; i <= 9; i++) for (let j = -9; j <= 9; j++) {
      const dx = ox + i * u[0] + j * v[0], dy = oy + i * u[1] + j * v[1];
      if (dx < -260 || dx > CW + 260 || dy < -260 || dy > CH + 260) continue;
      cx.beginPath(); pts.forEach((p, n) => n ? cx.lineTo(p[0] + dx, p[1] + dy) : cx.moveTo(p[0] + dx, p[1] + dy)); cx.closePath();
      cx.fillStyle = pal[F.color(i, j)]; cx.globalAlpha = i === 0 && j === 0 ? 1 : 0.82; cx.fill(); cx.globalAlpha = 1;
      cx.strokeStyle = fosc ? '#111' : '#333'; cx.lineWidth = i === 0 && j === 0 ? 2.5 : 1; cx.stroke();
    }
    if (!E.nets) return;
    // Els punts que es poden arrossegar, a la peça del centre: els de cada vora i la seva còpia.
    F.base.forEach(([, , T], k) => E.vores[k].forEach(p => {
      for (const t of [[0, 0], T]) {
        cx.beginPath(); cx.arc(ox + p[0] + t[0], oy + p[1] + t[1], 7, 0, 2 * Math.PI);
        cx.fillStyle = '#fff'; cx.fill(); cx.strokeStyle = '#047857'; cx.lineWidth = 2.5; cx.stroke();
      }
    }));
  }
  const pos = ev => { const r = cv.getBoundingClientRect(); return [(ev.clientX - r.left) / r.width * CW, (ev.clientY - r.top) / r.height * CH]; };
  cv.addEventListener('pointerdown', ev => {
    const [x, y] = pos(ev), [ox, oy] = origen();
    let m = 22, tria = null;
    F.base.forEach(([, , T], k) => E.vores[k].forEach((p, i) => [[0, 0], T].forEach(t => {
      const d = Math.hypot(ox + p[0] + t[0] - x, oy + p[1] + t[1] - y); if (d < m) { m = d; tria = { k, i, t }; }
    })));
    if (tria) { E.drag = tria; cv.setPointerCapture(ev.pointerId); ev.preventDefault(); }
  });
  cv.addEventListener('pointermove', ev => {
    if (!E.drag) return;
    const [x, y] = pos(ev), [ox, oy] = origen(), { k, i, t } = E.drag;
    E.vores[k][i] = [x - ox - t[0], y - oy - t[1]]; dibuixa();
  });
  cv.addEventListener('pointerup', () => { E.drag = null; });
  function posa(nova) {
    F = forma();
    E.vores = nova === 'recta' ? recta(F) : atzar(F);
    arrel.querySelectorAll('[data-forma]').forEach(b => { const on = b.dataset.forma === E.forma; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    dibuixa();
  }
  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button'); if (!b) return;
    if (b.dataset.forma) { E.forma = b.dataset.forma; posa('atzar'); }
    else if (b.id === 'ts-atzar') posa('atzar');
    else if (b.id === 'ts-recta') posa('recta');
  });
  $('#ts-nets').addEventListener('change', ev => { E.nets = !ev.target.checked; dibuixa(); });
  posa('atzar');
})();
