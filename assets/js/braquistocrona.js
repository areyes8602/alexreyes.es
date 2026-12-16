// ─── LA BRAQUISTÒCRONA, al racó «Jocs i curiositats» (/docencia/juegos/braquistocrona/).
// Cursa de boles que llisquen sense fregament d'A a B per una recta, un arc de cercle,
// una cicloide i una corba que dibuixa l'usuari: guanya la cicloide. I la tautòcrona:
// a la cicloide, boles deixades a alçades diferents arriben alhora al fons.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { noms: { recta: 'Recta', cercle: 'Arco de circunferencia', cicl: 'Cicloide', propia: 'Tu curva' }, temps: 'Tiempo', pos: 'Puesto', curva: 'Curva', mai: 'no llega (sube por encima de A)', dibuixa: 'Dibuja una curva de A a B sobre el lienzo.', tauto: 'Las tres bolas llegan al fondo a la vez, en', lenta: 'Animación a cámara lenta (×2)' },
    ca: { noms: { recta: 'Recta', cercle: 'Arc de circumferència', cicl: 'Cicloide', propia: 'La teva corba' }, temps: 'Temps', pos: 'Posició', curva: 'Corba', mai: "no hi arriba (puja per sobre d'A)", dibuixa: "Dibuixa una corba d'A a B sobre el llenç.", tauto: 'Les tres boles arriben al fons alhora, en', lenta: 'Animació a càmera lenta (×2)' },
    en: { noms: { recta: 'Straight line', cercle: 'Circular arc', cicl: 'Cycloid', propia: 'Your curve' }, temps: 'Time', pos: 'Place', curva: 'Curve', mai: 'never arrives (it rises above A)', dibuixa: 'Draw a curve from A to B on the canvas.', tauto: 'The three balls reach the bottom together, in', lenta: 'Animation in slow motion (×2)' },
  };
  const TX = TT[L] || TT.es;
  const G = 9.81, A_ = 1, LX = Math.PI * A_, HY = 2 * A_; // B = (π·a, −2a), a = 1 m
  const f = (x, d) => x.toLocaleString(LOC, { maximumFractionDigits: d, minimumFractionDigits: d });

  function corbes() {
    const N = 600, C = {};
    C.recta = [...Array(N + 1)].map((_, i) => [LX * i / N, -HY * i / N]);
    const c = (LX * LX + HY * HY) / (2 * LX); let tb = Math.atan2(-HY, LX - c); if (tb < Math.PI) tb += 2 * Math.PI;
    C.cercle = [...Array(N + 1)].map((_, i) => { const t = Math.PI + (tb - Math.PI) * i / N; return [c + c * Math.cos(t), c * Math.sin(t)]; });
    C.cicl = [...Array(N + 1)].map((_, i) => { const t = Math.PI * i / N; return [A_ * (t - Math.sin(t)), -A_ * (1 - Math.cos(t))]; });
    return C;
  }
  // Temps acumulat al llarg d'una poligonal (moviment uniformement accelerat a cada tram).
  function temps(P) {
    const T = [0];
    for (let i = 1; i < P.length; i++) {
      const v1 = Math.sqrt(2 * G * Math.max(0, -P[i - 1][1])), v2 = Math.sqrt(2 * G * Math.max(0, -P[i][1])), ds = Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]);
      if (v1 + v2 < 1e-9) { if (ds > 1e-9) return null; T.push(T[i - 1]); continue; }
      if (P[i][1] > 1e-6) return null;
      T.push(T[i - 1] + 2 * ds / (v1 + v2));
    }
    return T;
  }
  if (typeof module !== 'undefined') { module.exports = { corbes, temps }; return; }

  const arrel = document.getElementById('braquistocrona');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#bq-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 460;
  const COL = { recta: '#2a5bd7', cercle: '#c57a12', cicl: '#15803d', propia: '#9333ea' };
  const C = corbes();
  const E = { mode: 'cursa', T: {}, t: 0, viu: false, dib: false, prop: null };
  for (const k in C) E.T[k] = temps(C[k]);
  // Escala: x de 0 a π, y de 0 a −2 (cursa) o de 0 a 2π (tautòcrona).
  const vista = () => E.mode === 'cursa' ? { S: 180, X0: 160, Y0: 30 } : { S: 120, X0: 70, Y0: 70 };
  const P = (x, y) => { const v = vista(); return [v.X0 + v.S * x, v.Y0 - v.S * y]; };
  const inv = (px, py) => { const v = vista(); return [(px - v.X0) / v.S, -(py - v.Y0) / v.S]; };

  function posicio(Pts, T, t) {
    if (!T) return Pts[0];
    if (t >= T[T.length - 1]) return Pts[Pts.length - 1];
    let lo = 0, hi = T.length - 1; while (hi - lo > 1) { const m = (lo + hi) >> 1; if (T[m] <= t) lo = m; else hi = m; }
    const u = (t - T[lo]) / (T[hi] - T[lo] || 1); return [Pts[lo][0] + u * (Pts[hi][0] - Pts[lo][0]), Pts[lo][1] + u * (Pts[hi][1] - Pts[lo][1])];
  }
  function bola(p, col) { const q = P(...p); cx.fillStyle = col; cx.beginPath(); cx.arc(q[0], q[1], 9, 0, 2 * Math.PI); cx.fill(); cx.strokeStyle = '#fff'; cx.lineWidth = 2; cx.stroke(); }
  function linia(Pts, col, w) { cx.strokeStyle = col; cx.lineWidth = w; cx.beginPath(); Pts.forEach((p, i) => { const q = P(...p); i ? cx.lineTo(q[0], q[1]) : cx.moveTo(q[0], q[1]); }); cx.stroke(); }

  function dibuixa() {
    const d = document.documentElement.dataset.theme === 'dark';
    cx.clearRect(0, 0, CW, CH);
    cx.font = '15px system-ui, sans-serif'; cx.fillStyle = d ? '#ddd' : '#333';
    if (E.mode === 'cursa') {
      const ks = ['recta', 'cercle', 'cicl'].concat(E.prop ? ['propia'] : []);
      for (const k of ks) linia(k === 'propia' ? E.prop : C[k], COL[k], 3);
      const a = P(0, 0), b = P(LX, -HY); cx.fillText('A', a[0] - 22, a[1] + 5); cx.fillText('B', b[0] + 12, b[1] + 5);
      for (const k of ks) bola(posicio(k === 'propia' ? E.prop : C[k], E.T[k], E.t), COL[k]);
      if (E.dib && E.traç) linia(E.traç, COL.propia, 3);
    } else {
      // Bol de cicloide (un arc sencer, de cap per avall).
      const arc = [...Array(401)].map((_, i) => { const t = 2 * Math.PI * i / 400; return [A_ * (t - Math.sin(t)), -A_ * (1 - Math.cos(t))]; });
      linia(arc, d ? '#9ca3af' : '#475569', 4);
      const w = Math.sqrt(G / (4 * A_));
      [0.35, 1.1, 2.0].forEach((t0, i) => {
        const s0 = 4 * A_ * Math.cos(t0 / 2), s = s0 * Math.cos(w * E.t), th = 2 * Math.acos(Math.max(-1, Math.min(1, s / (4 * A_))));
        bola([A_ * (th - Math.sin(th)), -A_ * (1 - Math.cos(th))], ['#2a5bd7', '#c57a12', '#15803d'][i]);
      });
    }
  }
  function taula() {
    if (E.mode !== 'cursa') { $('#bq-temps').innerHTML = ''; $('#bq-msg').textContent = `${TX.tauto} ${f(Math.PI * Math.sqrt(A_ / G), 3)} s.`; return; }
    const ks = ['recta', 'cercle', 'cicl'].concat(E.prop ? ['propia'] : []);
    const fi = k => E.T[k] ? E.T[k][E.T[k].length - 1] : Infinity;
    ks.sort((a, b) => fi(a) - fi(b));
    $('#bq-temps').innerHTML = `<thead><tr><th>${TX.pos}</th><th>${TX.curva}</th><th>${TX.temps}</th></tr></thead><tbody>` + ks.map((k, i) => `<tr><td>${i + 1}</td><td><span class="pr-pt" style="background:${COL[k]}"></span> ${TX.noms[k]}</td><td>${isFinite(fi(k)) ? f(fi(k), 3) + ' s' : TX.mai}</td></tr>`).join('') + '</tbody>';
    $('#bq-msg').textContent = E.dib ? TX.dibuixa : '';
  }
  let t0 = 0;
  function bucle(ara) {
    if (!E.viu) return;
    E.t = (ara - t0) / 1000 / 2; // càmera lenta ×2
    const max = E.mode === 'cursa' ? Math.max(...Object.values(E.T).filter(Boolean).map(T => T[T.length - 1])) + 0.3 : 12;
    if (E.t > max) { E.viu = false; E.t = E.mode === 'cursa' ? max : 0; }
    dibuixa(); if (E.viu) requestAnimationFrame(bucle);
  }
  function corre() { E.t = 0; t0 = performance.now(); if (!E.viu) { E.viu = true; requestAnimationFrame(bucle); } }
  function mode(m) {
    E.mode = m; E.viu = false; E.t = 0; E.dib = false;
    arrel.querySelectorAll('[data-mode]').forEach(b => { const on = b.dataset.mode === m; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    $('#bq-dibuixa').hidden = m !== 'cursa';
    taula(); dibuixa();
  }
  // Dibuixar una corba pròpia: d'A cap a B, arrossegant.
  const punt = ev => { const r = cv.getBoundingClientRect(); return inv((ev.clientX - r.left) * CW / r.width, (ev.clientY - r.top) * CH / r.height); };
  cv.addEventListener('pointerdown', ev => { if (!E.dib) return; E.traç = [[0, 0], punt(ev)]; cv.setPointerCapture(ev.pointerId); dibuixa(); });
  cv.addEventListener('pointermove', ev => { if (!E.dib || !E.traç) return; const p = punt(ev); const q = E.traç[E.traç.length - 1]; if (Math.hypot(p[0] - q[0], p[1] - q[1]) > 0.02) E.traç.push(p); dibuixa(); });
  cv.addEventListener('pointerup', () => {
    if (!E.dib || !E.traç) return;
    const pts = E.traç.concat([[LX, -HY]]), dens = [];
    for (let i = 1; i < pts.length; i++) { const a = pts[i - 1], b = pts[i], n = Math.max(1, Math.ceil(Math.hypot(b[0] - a[0], b[1] - a[1]) / 0.01)); for (let j = 0; j < n; j++) dens.push([a[0] + (b[0] - a[0]) * j / n, a[1] + (b[1] - a[1]) * j / n]); }
    dens.push([LX, -HY]); E.prop = dens; E.T.propia = temps(dens); E.dib = false; E.traç = null; taula(); corre();
  });
  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button'); if (!b) return;
    if (b.dataset.mode) mode(b.dataset.mode);
    else if (b.id === 'bq-corre') corre();
    else if (b.id === 'bq-dibuixa') { E.dib = true; E.viu = false; E.t = 0; taula(); dibuixa(); }
  });
  $('#bq-lenta').textContent = TX.lenta;
  mode('cursa');
})();
