// ─── ÒRBITES I LLEIS DE KEPLER, al racó «Jocs i curiositats» (/docencia/juegos/orbitas-kepler/).
// Es llança un planeta al voltant d'un sol i se segueix la gravetat de Newton. Surt una
// el·lipse amb el sol en un focus, i el radi escombra àrees iguals en temps iguals.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { ajuda: 'Arrastra desde el planeta para lanzarlo: la flecha es su velocidad.', elip: 'Una elipse con el Sol en un foco (primera ley). Los sectores de colores se barren en el mismo tiempo y tienen la misma área (segunda ley).', esc: 'Va demasiado deprisa: escapa y no vuelve (una hipérbola).', cau: 'Ha caído sobre el Sol.', exc: 'Excentricidad', per: 'Periodo', a: 'Semieje mayor', t3: 'T² / a³', area: 'Área de cada sector', escapa: 'escapa' },
    ca: { ajuda: 'Arrossega des del planeta per llançar-lo: la fletxa és la seva velocitat.', elip: 'Una el·lipse amb el Sol en un focus (primera llei). Els sectors de colors s\'escombren en el mateix temps i tenen la mateixa àrea (segona llei).', esc: 'Va massa de pressa: s\'escapa i no torna (una hipèrbola).', cau: 'Ha caigut sobre el Sol.', exc: 'Excentricitat', per: 'Període', a: 'Semieix major', t3: 'T² / a³', area: 'Àrea de cada sector', escapa: 's\'escapa' },
    en: { ajuda: 'Drag from the planet to launch it: the arrow is its velocity.', elip: 'An ellipse with the Sun at one focus (first law). The coloured sectors are swept in the same time and have the same area (second law).', esc: 'It is too fast: it escapes and never comes back (a hyperbola).', cau: 'It fell into the Sun.', exc: 'Eccentricity', per: 'Period', a: 'Semi-major axis', t3: 'T² / a³', area: 'Area of each sector', escapa: 'escapes' },
  };
  const TX = TT[L] || TT.es;
  const GM = 1;
  // Elements de l'òrbita a partir de posició i velocitat (pla).
  function elements(p, v) {
    const r = Math.hypot(...p), en = (v[0] * v[0] + v[1] * v[1]) / 2 - GM / r, h = p[0] * v[1] - p[1] * v[0];
    const ex = v[1] * h / GM - p[0] / r, ey = -v[0] * h / GM - p[1] / r, e = Math.hypot(ex, ey);
    const a = en < 0 ? -GM / (2 * en) : Infinity, T = en < 0 ? 2 * Math.PI * Math.sqrt(a * a * a / GM) : Infinity;
    return { en, h, e, a, T };
  }
  function pas(s, dt) {
    // Verlet de velocitat: conserva bé l'energia en òrbites tancades.
    const acc = ([x, y]) => { const r3 = Math.pow(x * x + y * y, 1.5); return [-GM * x / r3, -GM * y / r3]; };
    const a0 = acc(s.p), p = [s.p[0] + s.v[0] * dt + 0.5 * a0[0] * dt * dt, s.p[1] + s.v[1] * dt + 0.5 * a0[1] * dt * dt], a1 = acc(p);
    return { p, v: [s.v[0] + 0.5 * (a0[0] + a1[0]) * dt, s.v[1] + 0.5 * (a0[1] + a1[1]) * dt] };
  }
  if (typeof module !== 'undefined') { module.exports = { elements, pas }; return; }

  const arrel = document.getElementById('kepler');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#kp2-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 560, S = 120, X0 = CW * 0.58, Y0 = CH / 2;
  const E = { s: null, ini: [1.6, 0], v0: [0, 0.6], tr: [], sect: [], t: 0, rel: null, arr: null, fi: null };
  const COLS = ['#e76f51', '#2a9d8f', '#e9c46a', '#7c3aed', '#3b82f6', '#f472b6'];
  const dk = () => document.documentElement.dataset.theme === 'dark';
  const P = q => [X0 + S * q[0], Y0 - S * q[1]];
  const f = (v, k) => v.toLocaleString(LOC, { maximumFractionDigits: k, minimumFractionDigits: k });
  function llança() {
    cancelAnimationFrame(E.rel); E.s = { p: E.ini.slice(), v: E.v0.slice() }; E.tr = [E.ini.slice()]; E.sect = []; E.t = 0; E.fi = null;
    const el = elements(E.s.p, E.s.v); E.dT = isFinite(el.T) ? el.T / 12 : 1.2; E.seg = 0; E.cur = [E.ini.slice()];
    const bucle = () => {
      for (let i = 0; i < 40; i++) {
        E.s = pas(E.s, 0.002); E.t += 0.002; E.seg += 0.002; E.cur.push(E.s.p.slice());
        if (E.seg >= E.dT) { E.sect.push(E.cur); E.cur = [E.s.p.slice()]; E.seg = 0; if (E.sect.length > 12) E.sect.shift(); }
        const r = Math.hypot(...E.s.p); if (r < 0.08) { E.fi = 'cau'; break; } if (r > 9) { E.fi = 'esc'; break; }
      }
      E.tr.push(E.s.p.slice()); if (E.tr.length > 3000) E.tr.shift();
      pinta(); if (!E.fi) E.rel = requestAnimationFrame(bucle);
    };
    bucle();
  }
  const areaSect = pts => { let s = 0; for (let i = 1; i < pts.length; i++) s += pts[i - 1][0] * pts[i][1] - pts[i][0] * pts[i - 1][1]; return Math.abs(s) / 2; };
  function pinta() {
    cx.fillStyle = dk() ? '#050a14' : '#0f172a'; cx.fillRect(0, 0, CW, CH);
    E.sect.forEach((pts, i) => { cx.fillStyle = COLS[i % COLS.length] + '66'; cx.beginPath(); const [a, b] = P([0, 0]); cx.moveTo(a, b); pts.forEach(q => { const [x, y] = P(q); cx.lineTo(x, y); }); cx.closePath(); cx.fill(); });
    cx.strokeStyle = 'rgba(226,232,240,0.7)'; cx.lineWidth = 1.5; cx.beginPath(); E.tr.forEach((q, i) => { const [x, y] = P(q); cx[i ? 'lineTo' : 'moveTo'](x, y); }); cx.stroke();
    const [sx, sy] = P([0, 0]), g = cx.createRadialGradient(sx, sy, 2, sx, sy, 28); g.addColorStop(0, '#fff7c2'); g.addColorStop(0.4, '#fbbf24'); g.addColorStop(1, 'rgba(251,191,36,0)'); cx.fillStyle = g; cx.beginPath(); cx.arc(sx, sy, 28, 0, 2 * Math.PI); cx.fill();
    const q = E.arr ? E.ini : E.s.p, [px, py] = P(q); cx.fillStyle = '#60a5fa'; cx.beginPath(); cx.arc(px, py, 8, 0, 2 * Math.PI); cx.fill();
    const v = E.arr ? E.v0 : null;
    if (v) { const [ax, ay] = P([E.ini[0] + v[0] * 1.5, E.ini[1] + v[1] * 1.5]); cx.strokeStyle = '#f8fafc'; cx.lineWidth = 2.5; cx.beginPath(); cx.moveTo(px, py); cx.lineTo(ax, ay); cx.stroke(); }
    const el = elements(E.ini, E.v0), ar = E.sect.length ? areaSect(E.sect[E.sect.length - 1]) : 0;
    $('#kp2-dades').innerHTML = `<div><dt>${TX.exc}</dt><dd>${f(el.e, 2)}</dd></div>` + (isFinite(el.T) ? `<div><dt>${TX.a}</dt><dd>${f(el.a, 2)}</dd></div><div><dt>${TX.per}</dt><dd>${f(el.T, 2)}</dd></div><div><dt>${TX.t3}</dt><dd>${f(el.T * el.T / Math.pow(el.a, 3), 3)} <span>= 4π²</span></dd></div><div><dt>${TX.area}</dt><dd>${ar ? f(ar, 3) : '—'} <span>= T·h/24 = ${f(el.T * Math.abs(el.h) / 24, 3)}</span></dd></div>` : `<div><dt>${TX.per}</dt><dd>${TX.escapa}</dd></div>`);
    $('#kp2-msg').textContent = E.arr ? TX.ajuda : E.fi === 'cau' ? TX.cau : !isFinite(el.T) ? TX.esc : TX.elip;
  }
  const punt = ev => { const r = cv.getBoundingClientRect(); return [((ev.clientX - r.left) * CW / r.width - X0) / S, -((ev.clientY - r.top) * CH / r.height - Y0) / S]; };
  cv.addEventListener('pointerdown', ev => { const q = punt(ev); if (Math.hypot(...q) < 0.25) return; cancelAnimationFrame(E.rel); E.ini = q; E.arr = q; E.v0 = [0, 0]; cv.setPointerCapture(ev.pointerId); pinta(); });
  cv.addEventListener('pointermove', ev => { if (!E.arr) return; const q = punt(ev); E.v0 = [(q[0] - E.ini[0]) / 1.5, (q[1] - E.ini[1]) / 1.5]; pinta(); });
  cv.addEventListener('pointerup', () => { if (!E.arr) return; E.arr = null; llança(); });
  const PRE = { circ: [[1.6, 0], [0, Math.sqrt(1 / 1.6)]], elip: [[1.6, 0], [0, 0.55]], exc: [[2.2, 0], [0, 0.25]], esc: [[1.6, 0], [0, 1.2]] };
  arrel.querySelectorAll('button[data-pre]').forEach(b => b.addEventListener('click', () => { [E.ini, E.v0] = PRE[b.dataset.pre].map(x => x.slice()); llança(); }));
  llança();
})();
