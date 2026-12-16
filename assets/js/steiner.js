// ─── SUPERFÍCIES MÍNIMES, al racó «Jocs i curiositats» (/docencia/juegos/superficies-minimas/).
// Dues coses que fa una pel·lícula de sabó: unir uns pobles amb el camí més curt (arbre de
// Steiner, amb angles de 120°) i la catenoide entre dos anells, que es trenca quan els anells
// se separen massa.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { mst: 'Uniendo solo pueblos', st: 'Con puntos de Steiner', estalvi: 'Ahorro', sep: 'Separación entre aros', area: 'Área de la pompa', discs: 'Área de los dos discos', trenca: 'Los aros están demasiado separados: la pompa se rompe y quedan dos discos planos.', meta: 'La pompa aguanta, aunque dos discos tendrían menos área: está a punto de romperse.', ok: 'La pompa toma la forma de una catenoide, la superficie de área mínima entre los dos aros.' },
    ca: { mst: 'Unint només pobles', st: 'Amb punts de Steiner', estalvi: 'Estalvi', sep: 'Separació entre anells', area: 'Àrea de la bombolla', discs: 'Àrea dels dos discos', trenca: 'Els anells estan massa separats: la bombolla es trenca i queden dos discos plans.', meta: 'La bombolla aguanta, tot i que dos discos tindrien menys àrea: és a punt de trencar-se.', ok: "La bombolla pren la forma d'una catenoide, la superfície d'àrea mínima entre els dos anells." },
    en: { mst: 'Joining towns only', st: 'With Steiner points', estalvi: 'Saving', sep: 'Distance between rings', area: 'Area of the film', discs: 'Area of the two discs', trenca: 'The rings are too far apart: the film breaks and two flat discs remain.', meta: 'The film holds, although two discs would have less area: it is about to break.', ok: 'The film takes the shape of a catenoid, the surface of least area between the two rings.' },
  };
  const TX = TT[L] || TT.es;
  const f = (x, d) => x.toLocaleString(LOC, { maximumFractionDigits: d, minimumFractionDigits: d });
  const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]);
  // Mediana geomètrica de tres punts (Weiszfeld), amb un punt inicial.
  function weber(P, x) {
    for (let it = 0; it < 60; it++) {
      let sx = 0, sy = 0, sw = 0;
      for (const p of P) { const d = Math.max(dist(p, x), 1e-9); sx += p[0] / d; sy += p[1] / d; sw += 1 / d; }
      x = [sx / sw, sy / sw];
    }
    return x;
  }
  function mst(P) {
    const n = P.length, dins = [0], E = []; let tot = 0;
    while (dins.length < n) {
      let m = Infinity, a = -1, b = -1;
      for (const i of dins) for (let j = 0; j < n; j++) if (!dins.includes(j) && dist(P[i], P[j]) < m) { m = dist(P[i], P[j]); a = i; b = j; }
      dins.push(b); E.push([P[a], P[b]]); tot += m;
    }
    return { E, tot, S: [] };
  }
  // Arbre de Steiner per a 3 o 4 pobles (topologies completes, que es degeneren soles si cal).
  function steiner(P) {
    let millor = mst(P);
    if (P.length === 3) {
      const ang = i => { const a = P[i], b = P[(i + 1) % 3], c = P[(i + 2) % 3]; const u = [b[0] - a[0], b[1] - a[1]], v = [c[0] - a[0], c[1] - a[1]]; return Math.acos((u[0] * v[0] + u[1] * v[1]) / (Math.hypot(...u) * Math.hypot(...v))); };
      if ([0, 1, 2].every(i => ang(i) < 2 * Math.PI / 3)) {
        const s = weber(P, [(P[0][0] + P[1][0] + P[2][0]) / 3, (P[0][1] + P[1][1] + P[2][1]) / 3]);
        const tot = P.reduce((t, p) => t + dist(p, s), 0);
        if (tot < millor.tot) millor = { E: P.map(p => [p, s]), tot, S: [s] };
      }
      return millor;
    }
    // Quatre pobles: ordenats al voltant del centre, les dues maneres d'aparellar-los.
    const c = [P.reduce((s, p) => s + p[0], 0) / 4, P.reduce((s, p) => s + p[1], 0) / 4];
    const Q = P.slice().sort((a, b) => Math.atan2(a[1] - c[1], a[0] - c[0]) - Math.atan2(b[1] - c[1], b[0] - c[0]));
    for (const [a, b, d, e] of [[0, 1, 2, 3], [1, 2, 3, 0]]) {
      let s1 = [(Q[a][0] + Q[b][0] + c[0]) / 3, (Q[a][1] + Q[b][1] + c[1]) / 3], s2 = [(Q[d][0] + Q[e][0] + c[0]) / 3, (Q[d][1] + Q[e][1] + c[1]) / 3];
      for (let it = 0; it < 80; it++) { s1 = weber([Q[a], Q[b], s2], s1); s2 = weber([Q[d], Q[e], s1], s2); }
      const tot = dist(Q[a], s1) + dist(Q[b], s1) + dist(s1, s2) + dist(Q[d], s2) + dist(Q[e], s2);
      if (tot < millor.tot - 1e-9) millor = { E: [[Q[a], s1], [Q[b], s1], [s1, s2], [Q[d], s2], [Q[e], s2]], tot, S: [s1, s2] };
    }
    return millor;
  }
  // Catenoide entre dos anells de radi 1 separats h: 1 = c·cosh(h/(2c)); la solució gran o null.
  function catenoide(h) {
    let lo = 0.05, hi = 1, g = c => c * Math.cosh(h / (2 * c)) - 1;
    // g té un mínim; busquem la solució més gran (c més proper a 1).
    let cm = lo, gm = Infinity; for (let c = 0.02; c <= 1; c += 0.001) { const v = g(c); if (v < gm) { gm = v; cm = c; } }
    if (gm > 0) return null;
    lo = cm; hi = 1; for (let i = 0; i < 60; i++) { const m = (lo + hi) / 2; if (g(m) < 0) lo = m; else hi = m; }
    return (lo + hi) / 2;
  }
  if (typeof module !== 'undefined') { module.exports = { steiner, mst, catenoide }; return; }

  const arrel = document.getElementById('superficies');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#sf-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 500;
  const INI = { 3: [[220, 380], [680, 380], [450, 90]], 4: [[230, 110], [670, 110], [670, 400], [230, 400]] };
  const E = { tab: 'steiner', n: 4, P: INI[4].map(p => p.slice()), drag: -1 };

  function pintaSteiner() {
    const dk = document.documentElement.dataset.theme === 'dark';
    cx.clearRect(0, 0, CW, CH);
    const M = mst(E.P), S = steiner(E.P);
    cx.setLineDash([7, 7]); cx.strokeStyle = dk ? '#777' : '#b5b5b5'; cx.lineWidth = 3;
    for (const [a, b] of M.E) { cx.beginPath(); cx.moveTo(...a); cx.lineTo(...b); cx.stroke(); }
    cx.setLineDash([]); cx.strokeStyle = dk ? '#5fc3ad' : '#15803d'; cx.lineWidth = 5;
    for (const [a, b] of S.E) { cx.beginPath(); cx.moveTo(...a); cx.lineTo(...b); cx.stroke(); }
    for (const s of S.S) { cx.fillStyle = dk ? '#5fc3ad' : '#15803d'; cx.beginPath(); cx.arc(s[0], s[1], 7, 0, 2 * Math.PI); cx.fill(); cx.font = '13px system-ui, sans-serif'; const dr = s[0] > CW / 2 + 5; cx.textAlign = dr ? 'right' : 'left'; cx.fillText('120°', s[0] + (dr ? -10 : 10), s[1] - 10); cx.textAlign = 'left'; }
    for (const p of E.P) { cx.fillStyle = dk ? '#f4a261' : '#c2410c'; cx.beginPath(); cx.arc(p[0], p[1], 13, 0, 2 * Math.PI); cx.fill(); cx.strokeStyle = '#fff'; cx.lineWidth = 3; cx.stroke(); }
    const u = 100 / 440; // 440 px = 100 km (només per donar nombres)
    $('#sf-dades').innerHTML = `<div><dt><span class="sf-l sf-l-m"></span>${TX.mst}</dt><dd>${f(M.tot * u, 1)} km</dd></div><div><dt><span class="sf-l sf-l-s"></span>${TX.st}</dt><dd>${f(S.tot * u, 1)} km</dd></div><div><dt>${TX.estalvi}</dt><dd>${f(100 * (1 - S.tot / M.tot), 1)} %</dd></div>`;
    $('#sf-msg').textContent = '';
  }
  function pintaBombolla() {
    const dk = document.documentElement.dataset.theme === 'dark';
    cx.clearRect(0, 0, CW, CH);
    const h = +$('#sf-h').value / 100, c = catenoide(h), S = 170, X0 = CW / 2, Y0 = CH / 2;
    $('#sf-h-val').textContent = f(h, 2);
    const anell = x => { cx.strokeStyle = dk ? '#ddd' : '#475569'; cx.lineWidth = 4; cx.beginPath(); cx.ellipse(X0 + x * S, Y0, 0.28 * S, S, 0, 0, 2 * Math.PI); cx.stroke(); };
    if (c) {
      // Perfil r(z) = c·cosh(z/c), amb el·lipses per veure-la en 3D.
      cx.fillStyle = dk ? 'rgba(143,179,255,.18)' : 'rgba(42,91,215,.12)'; cx.strokeStyle = dk ? 'rgba(143,179,255,.8)' : 'rgba(42,91,215,.7)'; cx.lineWidth = 2;
      cx.beginPath();
      for (let i = 0; i <= 60; i++) { const z = -h / 2 + h * i / 60; cx.lineTo(X0 + z * S, Y0 - c * Math.cosh(z / c) * S); }
      for (let i = 60; i >= 0; i--) { const z = -h / 2 + h * i / 60; cx.lineTo(X0 + z * S, Y0 + c * Math.cosh(z / c) * S); }
      cx.closePath(); cx.fill(); cx.stroke();
      for (let i = 1; i < 6; i++) { const z = -h / 2 + h * i / 6, r = c * Math.cosh(z / c); cx.beginPath(); cx.ellipse(X0 + z * S, Y0, 0.28 * S * r, S * r, 0, -Math.PI / 2, Math.PI / 2); cx.stroke(); }
    } else {
      cx.fillStyle = dk ? 'rgba(143,179,255,.25)' : 'rgba(42,91,215,.15)';
      for (const x of [-h / 2, h / 2]) { cx.beginPath(); cx.ellipse(X0 + x * S, Y0, 0.28 * S, S, 0, 0, 2 * Math.PI); cx.fill(); }
    }
    anell(-h / 2); anell(h / 2);
    const Ad = 2 * Math.PI, Ac = c ? Math.PI * c * (h + c * Math.sinh(h / c)) : null;
    $('#sf-dades').innerHTML = `<div><dt>${TX.sep}</dt><dd>${f(h, 2)}</dd></div><div><dt>${TX.area}</dt><dd>${Ac ? f(Ac, 2) : '—'}</dd></div><div><dt>${TX.discs}</dt><dd>${f(Ad, 2)}</dd></div>`;
    $('#sf-msg').textContent = !c ? TX.trenca : Ac > Ad ? TX.meta : TX.ok;
  }
  function pinta() {
    arrel.dataset.tab = E.tab;
    arrel.querySelectorAll('[data-tab]').forEach(b => { if (b === arrel) return; const on = b.dataset.tab === E.tab; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    arrel.querySelectorAll('[data-n]').forEach(b => { const on = +b.dataset.n === E.n; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    E.tab === 'steiner' ? pintaSteiner() : pintaBombolla();
  }
  const punt = ev => { const r = cv.getBoundingClientRect(); return [(ev.clientX - r.left) * CW / r.width, (ev.clientY - r.top) * CH / r.height]; };
  cv.addEventListener('pointerdown', ev => { if (E.tab !== 'steiner') return; const p = punt(ev); let m = 40; E.P.forEach((q, i) => { const d = dist(p, q); if (d < m) { m = d; E.drag = i; } }); if (E.drag >= 0) cv.setPointerCapture(ev.pointerId); });
  cv.addEventListener('pointermove', ev => { if (E.drag < 0) return; const p = punt(ev); E.P[E.drag] = [Math.max(15, Math.min(CW - 15, p[0])), Math.max(15, Math.min(CH - 15, p[1]))]; pinta(); });
  cv.addEventListener('pointerup', () => { E.drag = -1; });
  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button'); if (!b) return;
    if (b.dataset.tab) { E.tab = b.dataset.tab; pinta(); }
    else if (b.dataset.n) { E.n = +b.dataset.n; E.P = INI[E.n].map(p => p.slice()); pinta(); }
  });
  $('#sf-h').addEventListener('input', pinta);
  pinta();
})();
