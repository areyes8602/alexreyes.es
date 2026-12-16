// ─── EL RATTLEBACK (la pedra celta), al racó «Jocs i curiositats» (/docencia/juegos/rattleback/).
// Un mig el·lipsoide que rodola sense lliscar sobre la taula. Com que els eixos de
// la massa estan una mica girats respecte dels de la forma, en un sentit gira bé i
// en l'altre comença a balancejar-se i torna enrere. Model: sòlid rígid que
// rodola sense lliscar (equacions al sistema del cos), integrat amb RK4.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { horari: 'Gira en sentido horario', antihorari: 'Gira en sentido antihorario', balanc: 'Se balancea', quiet: 'Quieto', voltes: 'vueltas/s',
      canvi: n => n === 1 ? 'Ha cambiado de sentido.' : `Ha cambiado de sentido ${n} veces.`, gir: 'giro', bal: 'balanceo', t: 'tiempo (s)' },
    ca: { horari: 'Gira en sentit horari', antihorari: 'Gira en sentit antihorari', balanc: 'Es balanceja', quiet: 'Quiet', voltes: 'voltes/s',
      canvi: n => n === 1 ? 'Ha canviat de sentit.' : `Ha canviat de sentit ${n} vegades.`, gir: 'gir', bal: 'balanceig', t: 'temps (s)' },
    en: { horari: 'Spinning clockwise', antihorari: 'Spinning anticlockwise', balanc: 'Rocking', quiet: 'At rest', voltes: 'turns/s',
      canvi: n => n === 1 ? 'It has reversed.' : `It has reversed ${n} times.`, gir: 'spin', bal: 'rocking', t: 'time (s)' },
  };
  const TX = TT[L] || TT.es;

  // ── Vectors i quaternions.
  const ad = (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]], re = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
  const es = (s, a) => [s * a[0], s * a[1], s * a[2]], pe = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  const vx = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const mv = (M, v) => [pe(M[0], v), pe(M[1], v), pe(M[2], v)];
  const det = m => m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0]) + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]);
  const resol = (M, b) => { const D = det(M); return [0, 1, 2].map(i => det(M.map((r, j) => r.map((x, k) => k === i ? b[j] : x))) / D); };
  // q = [w, x, y, z]: del cos a l'espai.
  function qmat(q) {
    const [w, x, y, z] = q;
    return [[1 - 2 * (y * y + z * z), 2 * (x * y - w * z), 2 * (x * z + w * y)], [2 * (x * y + w * z), 1 - 2 * (x * x + z * z), 2 * (y * z - w * x)], [2 * (x * z - w * y), 2 * (y * z + w * x), 1 - 2 * (x * x + y * y)]];
  }
  const qdot = (q, w) => { const [a, b, c, d] = q; return [0.5 * (-b * w[0] - c * w[1] - d * w[2]), 0.5 * (a * w[0] + c * w[2] - d * w[1]), 0.5 * (a * w[1] + d * w[0] - b * w[2]), 0.5 * (a * w[2] + b * w[1] - c * w[0])]; };

  // ── Tres rattlebacks: semieixos a, b, c (m), angle δ entre la massa i la forma,
  // factors d'inèrcia i fregament de l'aire. Tots prefereixen el sentit horari.
  const TIPUS = {
    celta: { a: 0.1, b: 0.03, c: 0.01, delta: -0.08, f: [5, 1, 1], damp: 0.03, color: [176, 112, 58] },
    tortuga: { a: 0.07, b: 0.03, c: 0.012, delta: -0.2, f: [3, 1, 1], damp: 0.03, color: [92, 128, 84] },
    doble: { a: 0.1, b: 0.03, c: 0.01, delta: 0.04, f: [1, 1, 1], damp: 0.01, color: [84, 104, 160] },
  };
  function model(p) {
    const g = 9.81, A = [p.a * p.a, p.b * p.b, p.c * p.c];
    const I0 = [(p.b * p.b + p.c * p.c) / 5, (p.a * p.a + p.c * p.c) / 5, (p.a * p.a + p.b * p.b) / 5].map((x, i) => x * p.f[i]);
    const cs = Math.cos(p.delta), sn = Math.sin(p.delta), Rz = [[cs, -sn, 0], [sn, cs, 0], [0, 0, 1]];
    const I = [0, 1, 2].map(i => [0, 1, 2].map(j => Rz[i][0] * I0[0] * Rz[j][0] + Rz[i][1] * I0[1] * Rz[j][1] + Rz[i][2] * I0[2] * Rz[j][2]));
    // Punt de contacte de l'el·lipsoide amb la taula quan «avall» és d (al cos).
    const contacte = d => { const Ad = [A[0] * d[0], A[1] * d[1], A[2] * d[2]]; return es(1 / Math.sqrt(pe(d, Ad)), Ad); };
    function deriv(st) {
      const R = qmat(st.q), w = st.w, d = [-R[2][0], -R[2][1], -R[2][2]];
      const r = contacte(d), dd = vx(d, w), e = 1e-6;
      const rp = es(1 / e, re(contacte(ad(d, es(e, dd))), r)); // com es mou el punt de contacte pel cos
      const M = [0, 1, 2].map(i => [0, 1, 2].map(j => I[i][j] + (i === j ? pe(r, r) : 0) - r[i] * r[j]));
      let b = es(-1, vx(w, mv(I, w)));
      b = re(b, vx(r, ad(ad(vx(w, rp), vx(w, vx(w, r))), es(g, d))));
      return { q: qdot(st.q, w), w: re(resol(M, b), es(p.damp, w)) };
    }
    function pas(st, h) {
      const s = (x, k, c) => ({ q: x.q.map((v, i) => v + c * k.q[i]), w: x.w.map((v, i) => v + c * k.w[i]) });
      const k1 = deriv(st), k2 = deriv(s(st, k1, h / 2)), k3 = deriv(s(st, k2, h / 2)), k4 = deriv(s(st, k3, h));
      const q = st.q.map((v, i) => v + h / 6 * (k1.q[i] + 2 * k2.q[i] + 2 * k3.q[i] + k4.q[i])), n = Math.hypot(...q);
      return { q: q.map(v => v / n), w: st.w.map((v, i) => v + h / 6 * (k1.w[i] + 2 * k2.w[i] + 2 * k3.w[i] + k4.w[i])) };
    }
    return { pas, contacte };
  }
  const inici = w => { const q = [Math.cos(0.004), Math.sin(0.004), Math.sin(0.002), 0], n = Math.hypot(...q); return { q: q.map(v => v / n), w }; };
  // Velocitat de gir al voltant de la vertical (rad/s): positiva, sentit antihorari vist des de dalt.
  const girZ = st => mv(qmat(st.q), st.w)[2];
  if (typeof module !== 'undefined') { module.exports = { TIPUS, model, inici, girZ }; return; }

  const arrel = document.getElementById('rattleback');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#rb-cv'), cx = cv.getContext('2d'), CW = cv.width, CH = cv.height;
  const gr = $('#rb-gr'), gx = gr.getContext('2d'), GW = gr.width, GH = gr.height;
  const E = { tipus: 'celta', st: null, m: null, t: 0, hist: [], canvis: 0, signe: 0, yaw: 0.5, viu: false, ultim: 0 };

  function posa(tipus) {
    E.tipus = tipus; E.m = model(TIPUS[tipus]); E.st = inici([0, 0, 0]); E.t = 0; E.hist = []; E.canvis = 0; E.signe = 0; E.viu = false;
    arrel.querySelectorAll('[data-tipus]').forEach(b => { const on = b.dataset.tipus === tipus; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    pinta();
  }
  function empeny(w) {
    // Cada empenta comença des de quiet (així es veu bé què fa cada cosa).
    E.st = inici(w); E.t = 0; E.hist = []; E.env = 0; E.canvis = 0; E.signe = Math.sign(w[2]) * (Math.abs(w[2]) > 0.3 ? 1 : 0);
    if (!E.viu) { E.viu = true; E.ultim = performance.now(); requestAnimationFrame(bucle); }
  }
  function bucle(ara) {
    if (!E.viu) return;
    const dt = Math.min(0.05, (ara - E.ultim) / 1000); E.ultim = ara;
    const n = Math.round(dt / 0.001);
    for (let i = 0; i < n; i++) E.st = E.m.pas(E.st, 0.001);
    E.t += n * 0.001;
    const R = qmat(E.st.q), ws = mv(R, E.st.w), wz = ws[2], bal = Math.hypot(ws[0], ws[1]);
    E.env = Math.max(bal, (E.env || 0) * Math.exp(-n * 0.001 / 0.4)); E.hist.push([E.t, wz, E.env]); if (E.hist.length > 2000) E.hist.shift();
    if (Math.abs(wz) > 0.3) { const s = Math.sign(wz); if (E.signe && s !== E.signe) E.canvis++; E.signe = s; }
    if (Math.hypot(...E.st.w) < 0.04 || E.t > 90) E.viu = false;
    pinta();
    if (E.viu) requestAnimationFrame(bucle);
  }

  // ── Dibuix: el mig el·lipsoide (la part de sota és corba, la de dalt plana) sobre la taula.
  const NU = 40, NV = 7, S = 2600;
  function dibuixa() {
    const fosc = document.documentElement.dataset.theme === 'dark';
    const p = TIPUS[E.tipus], R = qmat(E.st.q), d = [-R[2][0], -R[2][1], -R[2][2]];
    const zG = -mv(R, E.m.contacte(d))[2];
    const cy = Math.cos(E.yaw), sy = Math.sin(E.yaw), el = 0.5, ce = Math.cos(el), se = Math.sin(el);
    const X0 = CW / 2, Y0 = CH * 0.55;
    const proj = P => { const yr = P[0] * sy + P[1] * cy; return [X0 + S * (P[0] * cy - P[1] * sy), Y0 - S * (P[2] * ce + yr * se), yr * ce - P[2] * se]; };
    const mon = b => { const w = mv(R, b); return [w[0], w[1], w[2] + zG]; };
    cx.clearRect(0, 0, CW, CH);
    // La taula: uns cercles concèntrics.
    cx.strokeStyle = fosc ? '#444' : '#d9d6cc'; cx.lineWidth = 1;
    for (const rr of [0.06, 0.12, 0.18]) { cx.beginPath(); for (let i = 0; i <= 64; i++) { const a = i / 64 * 2 * Math.PI, P = proj([rr * Math.cos(a), rr * Math.sin(a), 0]); i ? cx.lineTo(P[0], P[1]) : cx.moveTo(P[0], P[1]); } cx.stroke(); }
    // L'ombra.
    cx.fillStyle = fosc ? 'rgba(0,0,0,.45)' : 'rgba(0,0,0,.12)'; cx.beginPath();
    for (let i = 0; i <= 48; i++) { const a = i / 48 * 2 * Math.PI, w = mv(R, [p.a * Math.cos(a), p.b * Math.sin(a), 0]), P = proj([w[0], w[1], 0]); i ? cx.lineTo(P[0], P[1]) : cx.moveTo(P[0], P[1]); }
    cx.fill();
    const llum = [-0.4, -0.5, 0.77];
    const to = (n, k) => { const c = Math.max(0, pe(n, llum)) * 0.65 + 0.35; return `rgb(${p.color.map(v => Math.round(Math.min(255, v * c * k))).join(',')})`; };
    const pt = (u, v) => [p.a * Math.cos(u) * Math.cos(v), p.b * Math.sin(u) * Math.cos(v), p.c * Math.sin(v)];
    const items = [];
    for (let i = 0; i < NU; i++) for (let j = 0; j < NV; j++) {
      const u0 = i / NU * 2 * Math.PI, u1 = (i + 1) / NU * 2 * Math.PI, v0 = -Math.PI / 2 + j / NV * Math.PI / 2, v1 = -Math.PI / 2 + (j + 1) / NV * Math.PI / 2;
      const Q = [pt(u0, v0), pt(u1, v0), pt(u1, v1), pt(u0, v1)].map(b => proj(mon(b)));
      const um = (u0 + u1) / 2, vm = (v0 + v1) / 2, b = pt(um, vm), n = mv(R, [b[0] / (p.a * p.a), b[1] / (p.b * p.b), b[2] / (p.c * p.c)]), nn = Math.hypot(...n);
      items.push({ Q, z: (Q[0][2] + Q[1][2] + Q[2][2] + Q[3][2]) / 4, col: to(es(1 / nn, n), 1) });
    }
    items.sort((x, y) => y.z - x.z);
    for (const it of items) { cx.beginPath(); it.Q.forEach((P, i) => i ? cx.lineTo(P[0], P[1]) : cx.moveTo(P[0], P[1])); cx.closePath(); cx.fillStyle = it.col; cx.fill(); cx.strokeStyle = it.col; cx.lineWidth = 0.7; cx.stroke(); }
    // La tapa plana, amb una ratlla al llarg de l'eix llarg i un punt a una punta (per veure el gir).
    const tapa = [];
    for (let i = 0; i <= NU; i++) { const u = i / NU * 2 * Math.PI; tapa.push(proj(mon(pt(u, 0)))); }
    cx.beginPath(); tapa.forEach((P, i) => i ? cx.lineTo(P[0], P[1]) : cx.moveTo(P[0], P[1])); cx.closePath();
    cx.fillStyle = to(mv(R, [0, 0, 1]), 1.12); cx.fill();
    cx.strokeStyle = fosc ? '#222' : '#5a4632'; cx.lineWidth = 1.5; cx.stroke();
    const A1 = proj(mon([-0.85 * p.a, 0, 0])), A2 = proj(mon([0.85 * p.a, 0, 0])), P3 = proj(mon([0.7 * p.a, 0, 0]));
    cx.beginPath(); cx.moveTo(A1[0], A1[1]); cx.lineTo(A2[0], A2[1]); cx.stroke();
    cx.fillStyle = fosc ? '#f2f2f2' : '#fff'; cx.beginPath(); cx.arc(P3[0], P3[1], 6, 0, 2 * Math.PI); cx.fill(); cx.stroke();
  }
  // ── La gràfica: gir (voltes/s) i balanceig al llarg del temps.
  function grafica() {
    const fosc = document.documentElement.dataset.theme === 'dark';
    gx.clearRect(0, 0, GW, GH);
    const ml = 46, mr = 10, mt = 12, mb = 26, W = GW - ml - mr, H = GH - mt - mb;
    const T = Math.max(20, E.t), t0 = Math.max(0, T - 30), T1 = t0 + Math.max(20, Math.min(30, T));
    const ymax = 1.2, X = t => ml + (t - t0) / (T1 - t0) * W, Y = v => mt + H / 2 - v / ymax * H / 2;
    gx.strokeStyle = fosc ? '#555' : '#ccc'; gx.lineWidth = 1; gx.font = '13px system-ui, sans-serif'; gx.fillStyle = fosc ? '#bbb' : '#666';
    gx.beginPath(); gx.moveTo(ml, Y(0)); gx.lineTo(ml + W, Y(0)); gx.moveTo(ml, mt); gx.lineTo(ml, mt + H); gx.stroke();
    gx.textAlign = 'right'; for (const v of [-1, 0, 1]) gx.fillText(v.toLocaleString(LOC), ml - 6, Y(v) + 4);
    gx.textAlign = 'center'; for (let t = Math.ceil(t0 / 5) * 5; t <= T1; t += 5) gx.fillText(t, X(t), GH - 8);
    const linia = (k, col, f) => { gx.strokeStyle = col; gx.lineWidth = 2; gx.beginPath(); let pri = true; for (const h of E.hist) { if (h[0] < t0) continue; const P = [X(h[0]), Y(f(h[k]))]; pri ? gx.moveTo(...P) : gx.lineTo(...P); pri = false; } gx.stroke(); };
    // Al gràfic, el sentit horari va amunt.
    linia(1, fosc ? '#8fb3ff' : '#2a5bd7', v => -v / (2 * Math.PI));
    linia(2, fosc ? '#f0b45a' : '#c57a12', v => v / (2 * Math.PI));
    gx.textAlign = 'left';
    gx.fillStyle = fosc ? '#8fb3ff' : '#2a5bd7'; gx.fillText(TX.gir + ' (↻ ' + TX.voltes + ')', ml + 8, mt + 12);
    gx.fillStyle = fosc ? '#f0b45a' : '#c57a12'; gx.fillText(TX.bal, ml + 8, mt + 28);
  }
  function pinta() {
    dibuixa(); grafica();
    const h = E.hist[E.hist.length - 1];
    let txt = TX.quiet;
    if (h) {
      const v = Math.abs(h[1]) / (2 * Math.PI);
      if (Math.abs(h[1]) > 0.3) txt = (h[1] < 0 ? TX.horari : TX.antihorari) + ' · ' + v.toLocaleString(LOC, { maximumFractionDigits: 2, minimumFractionDigits: 2 }) + ' ' + TX.voltes;
      else if (h[2] > 0.3) txt = TX.balanc;
    }
    $('#rb-estat').textContent = txt;
    $('#rb-msg').textContent = E.canvis ? TX.canvi(E.canvis) : '';
  }

  // Girar la vista arrossegant.
  let ant = null;
  cv.addEventListener('pointerdown', ev => { ant = ev.clientX; cv.setPointerCapture(ev.pointerId); });
  cv.addEventListener('pointermove', ev => { if (ant === null) return; E.yaw += (ev.clientX - ant) * 0.01; ant = ev.clientX; if (!E.viu) dibuixa(); });
  cv.addEventListener('pointerup', () => { ant = null; });

  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button'); if (!b) return;
    if (b.dataset.tipus) posa(b.dataset.tipus);
    else if (b.id === 'rb-horari') empeny([0, 0, -4]);
    else if (b.id === 'rb-antihorari') empeny([0, 0, 4]);
    else if (b.id === 'rb-toc') empeny([0, 3, 0]);
    else if (b.id === 'rb-costat') empeny([3, 0, 0]);
    else if (b.id === 'rb-atura') { E.viu = false; posa(E.tipus); }
  });
  posa('celta');
})();
