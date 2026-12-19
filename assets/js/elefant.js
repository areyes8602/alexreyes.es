// ─── EL CAMINANT DE LA RAMPA, al racó «Jocs i curiositats» (/docencia/juegos/elefante-rampa/).
// La joguina de fusta de l'Àlex: un disc (l'elefant) que baixa sol una rampa de 5 cm d'alt i
// 35 cm d'horitzontal (uns 8,1°). Té dos peus, un DARRERE de l'altre: el de davant és fix al
// cos i el de darrere penja d'un eix i es balanceja lliure. Les soles són taulons amb la cara
// de sota una mica corbada.
// Model pla (de perfil) amb contactes tous: q = [Ox, Oy, φ, ψ], on O és l'eix de la pota
// solta, φ l'angle del cos (amb el peu de davant) i ψ el de la pota solta. Angles en sentit
// horari (+ = cap endavant), x rampa avall i y normal a la rampa; cm, g, s.
// Cada punt de les soles que entra a la rampa fa una força de molla i amortidor normal i un
// fregament de Coulomb regularitzat; l'eix té un topall (la placa toca la ranura del disc).
// Els paràmetres són FIXOS: amb aquests la joguina camina sola, com al vídeo.
(function () {
  'use strict';
  const GR = 981, GAM = Math.atan(5 / 35), LRAMPA = 35 / Math.cos(GAM);
  // Mesures de la joguina (cm, g). Soles: [x inicial, x final, altura del punt més baix, radi].
  const PAR = {
    M: 60, m: 6.88, IB: 1200, gB: [0.70, 5.09], gR: [0, -1.92],
    F: [1.04, 4.84, -2.74, 11.0], Rr: [-1.60, 1.32, -2.74, 3.95],
    k: 1.2e7, c: 14735, dmax: 0.2236, dmin: -0.5203, ks: 3e6, cs: 2e3, mu: 0.4, eps: 0.02, n: 12,
  };
  const H = 2e-5;
  function rot(t, v) { const c = Math.cos(t), s = Math.sin(t); return [v[0] * c + v[1] * s, -v[0] * s + v[1] * c]; }
  function rotp(t, v) { const c = Math.cos(t), s = Math.sin(t); return [-v[0] * s + v[1] * c, -v[0] * c - v[1] * s]; }
  // Punts d'una sola en arc: extrems xa..xb, punt més baix a y0, centre a (xm, y0 + rho).
  function sola(xa, xb, y0, rho, n) {
    const xm = (xa + xb) / 2, cy = y0 + rho, pts = [];
    for (let i = 0; i <= n; i++) { const x = xa + (xb - xa) * i / n, dx = x - xm; pts.push([x, cy - Math.sqrt(rho * rho - dx * dx)]); }
    return pts;
  }
  function model() {
    const P = Object.assign({}, PAR);
    P.IR = P.m * (3 * 3 + 1.2 * 1.2) / 12;
    P.sF = sola(P.F[0], P.F[1], P.F[2], P.F[3], P.n);
    P.sR = sola(P.Rr[0], P.Rr[1], P.Rr[2], P.Rr[3], P.n);
    P.g = [GR * Math.sin(GAM), -GR * Math.cos(GAM)];
    return P;
  }
  function solve4(A, b) {
    const M = A.map((r, i) => r.concat([b[i]])), n = 4;
    for (let c = 0; c < n; c++) {
      let p = c; for (let i = c + 1; i < n; i++) if (Math.abs(M[i][c]) > Math.abs(M[p][c])) p = i;
      const t = M[c]; M[c] = M[p]; M[p] = t;
      for (let i = c + 1; i < n; i++) { const k = M[i][c] / M[c][c]; for (let j = c; j <= n; j++) M[i][j] -= k * M[c][j]; }
    }
    const x = [0, 0, 0, 0];
    for (let i = n - 1; i >= 0; i--) { let s = M[i][n]; for (let j = i + 1; j < n; j++) s -= M[i][j] * x[j]; x[i] = s / M[i][i]; }
    return x;
  }
  function acc(P, q, qd, info) {
    const [, oy, ph, ps] = q, w1 = qd[2], w2 = qd[3];
    const aB = rotp(ph, P.gB), aR = rotp(ps, P.gR);
    const D = [[P.M + P.m, 0, P.M * aB[0], P.m * aR[0]], [0, P.M + P.m, P.M * aB[1], P.m * aR[1]], [0, 0, 0, 0], [0, 0, 0, 0]];
    D[2][0] = D[0][2]; D[2][1] = D[1][2]; D[2][2] = P.IB + P.M * (aB[0] * aB[0] + aB[1] * aB[1]);
    D[3][0] = D[0][3]; D[3][1] = D[1][3]; D[3][3] = P.IR + P.m * (aR[0] * aR[0] + aR[1] * aR[1]);
    const hB = rot(ph, P.gB), hR = rot(ps, P.gR);
    const fB = [P.M * (P.g[0] + hB[0] * w1 * w1), P.M * (P.g[1] + hB[1] * w1 * w1)];
    const fR = [P.m * (P.g[0] + hR[0] * w2 * w2), P.m * (P.g[1] + hR[1] * w2 * w2)];
    const Q = [fB[0] + fR[0], fB[1] + fR[1], fB[0] * aB[0] + fB[1] * aB[1], fR[0] * aR[0] + fR[1] * aR[1]];
    // Topall de l'eix: la pota solta no pot girar més enllà de dmax (ni de dmin) respecte del cos.
    const dl = ps - ph, dw = w2 - w1;
    let tau = 0;
    if (dl > P.dmax) tau = -P.ks * (dl - P.dmax) - P.cs * dw;
    else if (dl < P.dmin) tau = -P.ks * (dl - P.dmin) - P.cs * dw;
    Q[3] += tau; Q[2] -= tau;
    let nF = 0, nR = 0;
    const cont = (pts, th, w, k) => {
      for (const p of pts) {
        const r = rot(th, p), y = oy + r[1];
        if (y >= 0) continue;
        const rp = rotp(th, p), vx = qd[0] + rp[0] * w, vy = qd[1] + rp[1] * w;
        let fn = -P.k * y - P.c * vy; if (fn < 0) fn = 0;
        const ft = -P.mu * fn * Math.tanh(vx / P.eps);
        Q[0] += ft; Q[1] += fn; Q[k] += ft * rp[0] + fn * rp[1];
        if (k === 2) nF += fn; else nR += fn;
      }
    };
    cont(P.sF, ph, w1, 2); cont(P.sR, ps, w2, 3);
    if (info) { info.nF = nF; info.nR = nR; }
    return solve4(D, Q);
  }
  // Euler semiimplícit (simplèctic): estable amb molles tan dures si el pas és petit.
  function pas(P, s) {
    const a = acc(P, s.q, s.qd, s.info);
    for (let i = 0; i < 4; i++) s.qd[i] += H * a[i];
    for (let i = 0; i < 4; i++) s.q[i] += H * s.qd[i];
    s.t += H;
  }
  // Posa la joguina a x0 de la rampa, inclinada ph0, amb el punt més baix tocant.
  function inici(P, x0, ph0) {
    let mn = Infinity; for (const p of P.sF) mn = Math.min(mn, rot(ph0, p)[1]); for (const p of P.sR) mn = Math.min(mn, rot(ph0, p)[1]);
    return { q: [x0, -mn, ph0, ph0], qd: [0, 0, 0, 0], t: 0, info: {} };
  }
  if (typeof module !== 'undefined') { module.exports = { model, pas, inici, PAR, GAM, LRAMPA }; return; }

  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { cam: 'Anda: se mece sobre el pie de delante mientras el de detrás pasa por el aire, y luego al revés.', para: 'Se ha parado. Dale un empujoncito.', quiet: 'Está quieto en la rampa. Dale un empujoncito o suéltalo otra vez.',
      baix: 'Ha llegado abajo. Vuelve a soltarlo arriba.', cau: 'Se ha caído. Vuelve a soltarlo.', fix: 'pie fijo', solt: 'pie suelto', cm: 'centro de masas',
      passos: 'Pasos', vel: 'Velocidad media', dist: 'Recorrido', rampa: 'Rampa: 5 cm de alto y 35 cm de largo (8,1°)', graf: 'Inclinación del cuerpo', aire: 'pie de delante en el aire', s: 's' },
    ca: { cam: 'Camina: es gronxa sobre el peu de davant mentre el de darrere passa per l\'aire, i després al revés.', para: 'S\'ha aturat. Fes-li una empenteta.', quiet: 'Està quiet a la rampa. Fes-li una empenteta o torna\'l a deixar anar.',
      baix: 'Ha arribat a baix. Torna\'l a deixar anar a dalt.', cau: 'Ha caigut. Torna\'l a deixar anar.', fix: 'peu fix', solt: 'peu solt', cm: 'centre de masses',
      passos: 'Passos', vel: 'Velocitat mitjana', dist: 'Recorregut', rampa: 'Rampa: 5 cm d\'alt i 35 cm de llarg (8,1°)', graf: 'Inclinació del cos', aire: 'peu de davant a l\'aire', s: 's' },
    en: { cam: 'It walks: it rocks on the front foot while the back one swings through the air, and then the other way round.', para: 'It has stopped. Give it a little push.', quiet: 'It is standing still on the ramp. Give it a little push or let it go again.',
      baix: 'It has reached the bottom. Let it go again from the top.', cau: 'It has fallen over. Let it go again.', fix: 'fixed foot', solt: 'loose foot', cm: 'centre of mass',
      passos: 'Steps', vel: 'Average speed', dist: 'Distance', rampa: 'Ramp: 5 cm high and 35 cm long (8.1°)', graf: 'Tilt of the body', aire: 'front foot in the air', s: 's' },
  };
  const TX = TT[L] || TT.es;
  const arrel = document.getElementById('elefant');
  if (!arrel) return;
  const $ = q => arrel.querySelector(q);
  const cv = $('#el-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900; let CH = 460, S = 18, K = 1, MOBIL = false;
  // Amb la pantalla ampla es veu tota la rampa; en una d'estreta, la càmera segueix la joguina de més a prop.
  function mida() { MOBIL = (cv.clientWidth || 900) < 620; CH = cv.height = MOBIL ? 820 : 460; S = MOBIL ? 34 : 18; K = MOBIL ? 2 : 1; cv.style.aspectRatio = CW + ' / ' + CH; }
  mida();
  const gv = $('#el-gr'), gx = gv.getContext('2d'); const GW = gv.width = 900, GH = gv.height = 200;
  const f = (x, d) => x.toLocaleString(LOC, { maximumFractionDigits: d, minimumFractionDigits: d });
  const P = model();
  const X0 = 2.2;
  let E;
  function solta() { E = { s: inici(P, X0, 0.1), n: 0, aire: false, hist: [], fi: '', tPas: 0 }; }
  solta();
  window.addEventListener('resize', () => { mida(); dibuixa(); });

  // Del marc d'un sòlid (O, angle th) al marc de la rampa i al món (X a la dreta, Y amunt,
  // origen al capdamunt de la rampa).
  const aRampa = (th, p) => { const r = rot(th, p); return [E.s.q[0] + r[0], E.s.q[1] + r[1]]; };
  const aMon = ([x, y]) => [x * Math.cos(GAM) + y * Math.sin(GAM), -x * Math.sin(GAM) + y * Math.cos(GAM)];
  let cam = [0, 0];
  const pant = ([X, Y]) => [cam[0] + X * S, cam[1] - Y * S];
  function camera() {
    if (!MOBIL) { cam = [6 * S + 30, 60 + 14 * S]; return; }
    const o = aMon(E.s.q);
    cam = [CW / 2 - (o[0] + 1.5) * S, CH * 0.64 + o[1] * S];
  }
  function dibuixa() {
    const fosc = document.documentElement.dataset.theme === 'dark';
    camera();
    cx.clearRect(0, 0, CW, CH);
    const ph = E.s.q[2], ps = E.s.q[3];
    const poli = (pts, ple, vora) => { cx.beginPath(); pts.forEach((q, i) => { const r = pant(q); i ? cx.lineTo(r[0], r[1]) : cx.moveTo(r[0], r[1]); }); cx.closePath(); cx.fillStyle = ple; cx.fill(); if (vora) { cx.strokeStyle = vora; cx.lineWidth = 1.5 * K; cx.stroke(); } };
    const cos = (th, pts) => pts.map(p => aMon(aRampa(th, p)));
    // ── La rampa: el tauló, la plataforma de 5 cm a dalt i el terra.
    const terra = -LRAMPA * Math.sin(GAM), dalt = [0, 0], baix = [35, terra], gr = 0.9;
    const fusta = fosc ? ['#c9a77a', '#8f6f48'] : ['#e8cf9f', '#b8935e'], fosca = fosc ? ['#9a7a52', '#6e5434'] : ['#cfae78', '#9c784a'];
    cx.fillStyle = fosc ? '#3a342c' : '#efe9df';
    const t0 = pant([-60, terra]), t1 = pant([100, terra]); cx.fillRect(t0[0], t0[1], t1[0] - t0[0], CH);
    cx.strokeStyle = fosc ? '#776a58' : '#b9ab95'; cx.lineWidth = 2 * K; cx.beginPath(); cx.moveTo(t0[0], t0[1]); cx.lineTo(t1[0], t1[1]); cx.stroke();
    poli([[-8, 0], [0.4, 0], [0.4, terra], [-8, terra]], fosc ? '#5e4831' : '#c9a873', fosc ? '#4a3826' : '#b8935e');
    poli([dalt, baix, [35 - gr / Math.tan(GAM), terra], [0, -gr]], fosc ? '#7d6243' : '#e2c899', fosc ? '#5e4831' : '#b8935e');
    // ── La pota solta (darrere del disc): placa que puja fins a l'eix i el tauló de peu.
    const solR = P.sR, tR = solR.map(p => [p[0], p[1] + 0.7]).reverse();
    poli(cos(ps, [[-0.55, 0.6], [0.55, 0.6], [0.55, P.Rr[2] + 0.6], [-0.55, P.Rr[2] + 0.6]]), fosca[0], fosca[1]);
    poli(cos(ps, solR.concat(tR)), fosca[0], fosca[1]);
    // ── La pota fixa: la placa entra al disc i el tauló de peu va davant de l'altre.
    const solF = P.sF, tF = solF.map(p => [p[0], p[1] + 0.7]).reverse(), xm = (P.F[0] + P.F[1]) / 2;
    poli(cos(ph, [[xm - 0.6, 2.2], [xm + 0.6, 2.2], [xm + 0.6, P.F[2] + 0.6], [xm - 0.6, P.F[2] + 0.6]]), fusta[0], fusta[1]);
    poli(cos(ph, solF.concat(tF)), fusta[0], fusta[1]);
    // ── El cos: el disc de fusta amb l'orella de noguera, l'ull, la trompa i la cua.
    const c0 = aMon(aRampa(ph, [0.7, 5.1])), pc = pant(c0), Rd = 5.4 * S, ang = ph + GAM;
    cx.save(); cx.translate(pc[0], pc[1]); cx.rotate(ang);
    cx.strokeStyle = fosc ? '#6e5434' : '#a8875a'; cx.lineWidth = 2 * K;
    cx.beginPath(); cx.moveTo(-Rd * 0.96, Rd * 0.05); cx.quadraticCurveTo(-Rd * 1.18, Rd * 0.2, -Rd * 1.12, Rd * 0.48); cx.stroke();
    cx.fillStyle = fusta[0]; cx.strokeStyle = fusta[1]; cx.lineWidth = 2 * K;
    cx.beginPath(); cx.arc(0, 0, Rd, 0, 2 * Math.PI); cx.fill(); cx.stroke();
    cx.strokeStyle = fosc ? 'rgba(0,0,0,.18)' : 'rgba(150,110,60,.18)'; cx.lineWidth = 1.2 * K;
    for (const k of [0.35, 0.6, 0.82]) { cx.beginPath(); cx.ellipse(-Rd * 0.1, Rd * 0.05, Rd * k, Rd * k * 0.8, 0.4, 0, 2 * Math.PI); cx.stroke(); }
    cx.fillStyle = fosc ? '#5a3c27' : '#7a5236';
    cx.beginPath(); cx.ellipse(Rd * 0.12, -Rd * 0.18, Rd * 0.3, Rd * 0.48, 0.45, 0, 2 * Math.PI); cx.fill();
    cx.fillStyle = fusta[0]; cx.strokeStyle = fusta[1];
    cx.beginPath(); cx.moveTo(Rd * 0.8, Rd * 0.05); cx.quadraticCurveTo(Rd * 1.2, Rd * 0.45, Rd * 1.05, Rd * 0.95); cx.lineTo(Rd * 0.88, Rd * 0.93); cx.quadraticCurveTo(Rd * 0.95, Rd * 0.55, Rd * 0.62, Rd * 0.32); cx.closePath(); cx.fill(); cx.stroke();
    cx.fillStyle = '#222'; cx.beginPath(); cx.arc(Rd * 0.66, -Rd * 0.2, 3.5 * K, 0, 2 * Math.PI); cx.fill();
    cx.restore();
    // ── L'eix de la pota solta, que es veu travessant el disc.
    const ox = pant(aMon(E.s.q));
    cx.fillStyle = fosc ? '#eee' : '#5b4630'; cx.beginPath(); cx.arc(ox[0], ox[1], 4.5 * K, 0, 2 * Math.PI); cx.fill();
    // ── El centre de masses de tota la joguina.
    const mB = aRampa(ph, P.gB), mR = aRampa(ps, P.gR), cm = pant(aMon([(P.M * mB[0] + P.m * mR[0]) / (P.M + P.m), (P.M * mB[1] + P.m * mR[1]) / (P.M + P.m)]));
    cx.fillStyle = fosc ? '#fff' : '#111'; cx.strokeStyle = fosc ? '#111' : '#fff'; cx.lineWidth = 2.5 * K;
    cx.beginPath(); cx.arc(cm[0], cm[1], 6 * K, 0, 2 * Math.PI); cx.fill(); cx.stroke();
    // ── Llegenda.
    cx.font = (14 * K) + 'px system-ui, sans-serif'; cx.textAlign = 'left'; cx.textBaseline = 'middle';
    let x = 16 * K; const y0 = 22 * K, y1 = y0 + 24 * K;
    cx.fillStyle = fosc ? '#ddd' : '#555'; cx.fillText(TX.rampa, x, y0);
    const mostra = (ple, vora, t) => { cx.fillStyle = ple; cx.strokeStyle = vora; cx.lineWidth = 1.5 * K; cx.fillRect(x, y1 - 6 * K, 22 * K, 12 * K); cx.strokeRect(x, y1 - 6 * K, 22 * K, 12 * K); cx.fillStyle = fosc ? '#ddd' : '#333'; cx.fillText(t, x + 30 * K, y1); x += 30 * K + cx.measureText(t).width + 22 * K; };
    mostra(fusta[0], fusta[1], TX.fix); mostra(fosca[0], fosca[1], TX.solt);
    cx.fillStyle = fosc ? '#fff' : '#111'; cx.beginPath(); cx.arc(x + 6 * K, y1, 6 * K, 0, 2 * Math.PI); cx.fill();
    cx.fillStyle = fosc ? '#ddd' : '#333'; cx.fillText(TX.cm, x + 18 * K, y1);
    cx.textBaseline = 'alphabetic';
  }
  // Gràfica: com es gronxa el cos (angle φ) els darrers 4 s, amb franges quan el peu de davant és a l'aire.
  function grafica() {
    const fosc = document.documentElement.dataset.theme === 'dark';
    gx.clearRect(0, 0, GW, GH);
    const ml = 56, mr = 12, mt = 26, mb = 28, W = GW - ml - mr, Hh = GH - mt - mb, AM = 12, TW = 4;
    gx.font = '13px system-ui, sans-serif'; gx.strokeStyle = fosc ? '#555' : '#ddd'; gx.fillStyle = fosc ? '#bbb' : '#666'; gx.lineWidth = 1;
    const Y = a => mt + Hh / 2 - a / AM * Hh / 2;
    gx.beginPath(); for (const a of [-10, -5, 0, 5, 10]) { gx.moveTo(ml, Y(a)); gx.lineTo(ml + W, Y(a)); } gx.stroke();
    gx.textAlign = 'right'; for (const a of [-10, 0, 10]) gx.fillText(f(a, 0) + '°', ml - 6, Y(a) + 4);
    gx.textAlign = 'left'; gx.fillText(TX.graf, ml, 16);
    const h = E.hist; if (!h.length) return;
    const tf = h[h.length - 1][0], X = t => ml + W - (tf - t) / TW * W;
    gx.fillStyle = fosc ? 'rgba(143,179,255,.16)' : 'rgba(42,91,215,.10)';
    let ini = null;
    for (const [t, , a] of h) { if (a && ini === null) ini = t; if (!a && ini !== null) { gx.fillRect(X(ini), mt, X(t) - X(ini), Hh); ini = null; } }
    if (ini !== null) gx.fillRect(X(ini), mt, X(tf) - X(ini), Hh);
    gx.strokeStyle = fosc ? '#8fb3ff' : '#2a5bd7'; gx.lineWidth = 2; gx.beginPath();
    h.forEach(([t, p], i) => { const xx = X(t), yy = Y(p * 180 / Math.PI); i ? gx.lineTo(xx, yy) : gx.moveTo(xx, yy); }); gx.stroke();
    const ll = ml + W - gx.measureText(TX.aire).width - 30;
    gx.fillStyle = fosc ? 'rgba(143,179,255,.3)' : 'rgba(42,91,215,.18)'; gx.fillRect(ll, 8, 14, 12);
    gx.fillStyle = fosc ? '#bbb' : '#666'; gx.fillText(TX.aire, ll + 20, 16);
  }
  function estat() {
    const s = E.s, recorre = s.q[0] - X0;
    let m = E.fi;
    if (!m) m = E.n === 0 ? (s.t > 1.5 ? TX.quiet : '') : (s.t - E.tPas > 2 ? TX.para : TX.cam);
    $('#el-msg').textContent = m;
    $('#el-msg').classList.toggle('ok', m === TX.cam);
    const v = s.t > 0.5 ? recorre / s.t : 0;
    $('#el-dades').innerHTML = `<div><dt>${TX.passos}</dt><dd>${E.n}</dd></div><div><dt>${TX.dist}</dt><dd>${f(Math.max(0, recorre), 1)}<span>cm</span></dd></div><div><dt>${TX.vel}</dt><dd>${f(Math.max(0, v), 2)}<span>cm/s</span></dd></div>`;
  }
  let darrer = null;
  (function bucle(ara) {
    if (!document.hidden && !E.fi) {
      const dt = darrer ? Math.min(0.05, (ara - darrer) / 1000) : 0.016, n = Math.round(dt / H);
      const s = E.s;
      for (let i = 0; i < n; i++) {
        pas(P, s);
        const aire = s.info.nF === 0;
        if (aire && !E.aire) { E.n++; E.tPas = s.t; }
        E.aire = aire;
        if (i % 200 === 0) { E.hist.push([s.t, s.q[2], aire]); }
        if (Math.abs(s.q[2]) > 0.7 || s.q[1] > 8) { E.fi = TX.cau; break; }
        if (s.q[0] + P.F[1] > LRAMPA - 0.3) { E.fi = TX.baix; break; }
      }
      while (E.hist.length && E.hist[0][0] < s.t - 4.2) E.hist.shift();
      estat();
    }
    darrer = ara; dibuixa(); grafica();
    requestAnimationFrame(bucle);
  })();
  $('#el-solta').addEventListener('click', () => { solta(); estat(); });
  // L'empenteta: un cop de dits a l'esquena, que inclina el cos cap endavant.
  $('#el-empeny').addEventListener('click', () => { if (E.fi === TX.cau) return; if (E.fi === TX.baix) { solta(); return; } E.s.qd[2] += 0.8; E.tPas = E.s.t; });
  estat();
})();
