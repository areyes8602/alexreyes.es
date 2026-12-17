// ─── EL CAMINANT DE LA RAMPA, al racó «Jocs i curiositats» (/docencia/juegos/elefante-rampa/).
// Una joguina de fusta (l'elefant, però pot ser qualsevol figura) que baixa un pla inclinat
// sense motor. Una pota va fixa al cos i l'altra penja d'un eix i es balanceja sola. Els peus
// són arcs de circumferència que rodolen sense lliscar sobre la rampa: el que mana és on és
// el centre de curvatura d'aquest arc respecte del centre de masses.
// Model pla (de perfil): dues barres articulades al maluc; la del cos porta la massa del cos
// (a a1 del maluc), la solta té massa m2 a a2. Fase de suport: el peu que recolza rodola;
// cop de peu: es conserva el moment respecte del punt de contacte nou i es canvien els papers.
// Equacions de Lagrange deduïdes amb sympy (cama = 1, g = 1, angles des de la normal a la rampa).
(function () {
  'use strict';
  const L = (typeof document !== 'undefined' && document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { nom: (d, sota) => `El centro de masas está ${d} cm ${sota ? 'por debajo' : 'por encima'} del centro de curvatura${sota ? ': aunque esté debajo, si el margen es pequeño o el paso no encaja, también puede caer' : ''}.`, pend: 'Pendiente', passos: 'Pasos', llarg: 'Último paso', vel: 'Velocidad', cm: 'centro de masas', cc: 'centro de curvatura', entre: 'entre patas',
      igual: 'Anda con pasos iguales.', dos: 'Alterna un paso largo y uno corto: una pata es distinta de la otra.', caos: 'Los pasos ya no se repiten: es caótico.',
      cau: 'Se ha caído. Prueba otros valores o suéltalo otra vez.', para: 'Se ha parado: pierde más energía en cada pisada de la que gana bajando.',
      sota: d => `El centro de masas está ${d} cm por debajo del centro de curvatura: como un tentetieso, si lo inclinas vuelve.`,
      sobre: d => `El centro de masas está ${d} cm por encima del centro de curvatura: es un péndulo invertido y se cae con facilidad.`,
      pas: 'paso', ang: 'ángulo de cada paso', diag: 'Ángulo de los pasos según la pendiente (con los pies y el peso de ahora)', calc: 'Calculando…' },
    ca: { nom: (d, sota) => `El centre de masses és ${d} cm ${sota ? 'per sota' : 'per sobre'} del centre de curvatura${sota ? ': encara que sigui a sota, si el marge és petit o el pas no encaixa, també pot caure' : ''}.`, pend: 'Pendent', passos: 'Passos', llarg: 'Últim pas', vel: 'Velocitat', cm: 'centre de masses', cc: 'centre de curvatura', entre: 'entre potes',
      igual: 'Camina amb passos iguals.', dos: 'Alterna un pas llarg i un de curt: una pota és diferent de l\'altra.', caos: 'Els passos ja no es repeteixen: és caòtic.',
      cau: 'Ha caigut. Prova altres valors o torna\'l a deixar anar.', para: 'S\'ha aturat: perd més energia a cada trepitjada de la que guanya baixant.',
      sota: d => `El centre de masses és ${d} cm per sota del centre de curvatura: com un ninot que no cau, si l'inclines torna.`,
      sobre: d => `El centre de masses és ${d} cm per sobre del centre de curvatura: és un pèndol invertit i cau amb facilitat.`,
      pas: 'pas', ang: 'angle de cada pas', diag: 'Angle dels passos segons el pendent (amb els peus i el pes d\'ara)', calc: 'Calculant…' },
    en: { nom: (d, sota) => `The centre of mass is ${d} cm ${sota ? 'below' : 'above'} the centre of curvature${sota ? ': even below it, if the margin is small or the step does not fit, it can still fall' : ''}.`, pend: 'Slope', passos: 'Steps', llarg: 'Last step', vel: 'Speed', cm: 'centre of mass', cc: 'centre of curvature', entre: 'between legs',
      igual: 'It walks with equal steps.', dos: 'It alternates a long step and a short one: one leg is different from the other.', caos: 'The steps no longer repeat: it is chaotic.',
      cau: 'It has fallen over. Try other values or let it go again.', para: 'It has stopped: each footfall loses more energy than going down gives it.',
      sota: d => `The centre of mass is ${d} cm below the centre of curvature: like a roly-poly toy, if you tilt it, it comes back.`,
      sobre: d => `The centre of mass is ${d} cm above the centre of curvature: it is an upside-down pendulum and falls over easily.`,
      pas: 'step', ang: 'angle of each step', diag: 'Step angle against slope (with the current feet and weight)', calc: 'Calculating…' },
  };
  const TX = TT[L] || TT.es;
  const CAMA = 6;   // cm: la llargada de la pota de la joguina

  // ── Paràmetres: rho (radi dels peus), a1 (centre de masses del cos sota el maluc), m2 (pota solta).
  // legs[0] = el cos amb la seva pota, legs[1] = la pota solta: [massa, distància al maluc, inèrcia].
  function params(rho, hcm, m2, gam) { return { rho, gam, legs: [[1, 1 - hcm, 0.02], [m2, 0.6, 0.01 * m2]] }; }
  function coefs(s, P, st) {
    const [t1, w1, t2, w2] = s, A = P.legs[st], B = P.legs[1 - st], r = P.rho, g = P.gam;
    const m1 = A[0], a1 = A[1], I1 = A[2], m2 = B[0], a2 = B[1], I2 = B[2], q = 1 - r, S = Math.sin, C = Math.cos;
    return { t1, w1, t2, w2, r, g, m1, a1, I1, m2, a2, I2, q, S, C };
  }
  function deriv(s, P, st) {
    const { t1, w1, t2, w2, r, g, m1, a1, I1, m2, a2, I2, q, S, C } = coefs(s, P, st);
    const M11 = I1 + m1 * ((a1 - q) ** 2 * S(t1) ** 2 + (-a1 * C(t1) + r + q * C(t1)) ** 2) + m2 * (q * q * S(t1) ** 2 + (r + q * C(t1)) ** 2);
    const M12 = -a2 * m2 * (C(t1 - t2) + r * C(t2) - r * C(t1 - t2)), M22 = I2 + a2 * a2 * m2;
    const f1 = -a1 * m1 * S(g + t1) - a1 * m1 * r * w1 * w1 * S(t1) + a2 * m2 * w2 * w2 * S(t1 - t2) - a2 * m2 * r * w2 * w2 * S(t2) - a2 * m2 * r * w2 * w2 * S(t1 - t2)
      + (m1 + m2) * S(g + t1) + (m1 + m2) * r * S(g) - (m1 + m2) * r * S(g + t1) + (m1 + m2) * r * (1 - r) * w1 * w1 * S(t1);
    const f2 = a2 * m2 * (-S(g + t2) - w1 * w1 * q * S(t1 - t2));
    const det = M11 * M22 - M12 * M12;
    return [w1, (f1 * M22 - f2 * M12) / det, w2, (M11 * f2 - M12 * f1) / det];
  }
  function rk(s, P, st, h) {
    const k1 = deriv(s, P, st), k2 = deriv(s.map((x, i) => x + h / 2 * k1[i]), P, st), k3 = deriv(s.map((x, i) => x + h / 2 * k2[i]), P, st), k4 = deriv(s.map((x, i) => x + h * k3[i]), P, st);
    return s.map((x, i) => x + h / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]));
  }
  // Sistema lineal petit (eliminació de Gauss amb pivot).
  function resol(A, b) {
    const n = b.length, M = A.map((f, i) => f.concat([b[i]]));
    for (let c = 0; c < n; c++) {
      let p = c; for (let i = c + 1; i < n; i++) if (Math.abs(M[i][c]) > Math.abs(M[p][c])) p = i;
      [M[c], M[p]] = [M[p], M[c]];
      for (let i = c + 1; i < n; i++) { const k = M[i][c] / M[c][c]; for (let j = c; j <= n; j++) M[i][j] -= k * M[c][j]; }
    }
    const x = new Array(n).fill(0);
    for (let i = n - 1; i >= 0; i--) { let s = M[i][n]; for (let j = i + 1; j < n; j++) s -= M[i][j] * x[j]; x[i] = s / M[i][i]; }
    return x;
  }
  // Cop de peu: el peu que es balancejava toca a terra i es queda rodolant; es canvien els papers.
  function impacte(s, P, st) {
    const { t1, w1, t2, w2, r, m1, a1, I1, m2, a2, I2, q, S, C } = coefs(s, P, st), M = m1 + m2;
    const Hv = [(r + q * C(t1)) * w1, -q * S(t1) * w1], qd = [Hv[0], Hv[1], w1, w2];
    const De = [[M, 0, -a1 * m1 * C(t1), -a2 * m2 * C(t2)], [0, M, a1 * m1 * S(t1), a2 * m2 * S(t2)], [-a1 * m1 * C(t1), a1 * m1 * S(t1), I1 + a1 * a1 * m1, 0], [-a2 * m2 * C(t2), a2 * m2 * S(t2), 0, I2 + a2 * a2 * m2]];
    const J = [[1, 0, 0, -r - q * C(t2)], [0, 1, 0, q * S(t2)]];
    const K = [], b = [];
    for (let i = 0; i < 4; i++) { K.push(De[i].concat([-J[0][i], -J[1][i]])); b.push(De[i].reduce((a, v, j) => a + v * qd[j], 0)); }
    for (let i = 0; i < 2; i++) { K.push(J[i].concat([0, 0])); b.push(0); }
    const x = resol(K, b);
    return [t2, x[3], t1, x[2]];
  }
  const creua = (a, b) => b[0] > 0.02 && b[2] < -0.02 && (a[0] + a[2]) * (b[0] + b[2]) <= 0;
  // Avança h; si hi ha cop de peu dins de l'interval, el troba per bisecció.
  function avança(s, P, st, h) {
    const n = rk(s, P, st, h);
    if (!creua(s, n)) return { s: n, pas: false };
    let lo = 0, hi = h;
    for (let i = 0; i < 30; i++) { const m = (lo + hi) / 2, q = rk(s, P, st, m); if ((q[0] + q[2]) * (s[0] + s[2]) <= 0) hi = m; else lo = m; }
    const p = rk(s, P, st, hi);
    return { s: impacte(p, P, st), pas: true, pre: p, resta: h - hi };
  }
  const caigut = s => Math.abs(s[0]) > 1.2 || Math.abs(s[2] - s[0]) > 2.2;
  const INICI = [-0.15, 0.15, 0.15, 0];
  function passos(P, n, s0) {
    const out = []; let s = (s0 || INICI).slice(), st = 0;
    for (let k = 0; k < n; k++) {
      let t = 0, r;
      do { r = avança(s, P, st, 0.01); s = r.s; t += 0.01; if (caigut(s) || t > 25) return { out, s: null }; } while (!r.pas);
      out.push(r.pre[0]); st = 1 - st;
    }
    return { out, s, st };
  }
  if (typeof module !== 'undefined') { module.exports = { params, avança, passos, impacte, deriv }; return; }

  const arrel = document.getElementById('elefant');
  if (!arrel) return;
  const $ = q => arrel.querySelector(q);
  const cv = $('#el-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900; let CH = 400, S = 170, K = 1;
  // En pantalles estretes el llenç es fa més alt i el caminant més gros, perquè es vegi.
  function mida() { const m = (cv.clientWidth || 900) < 620; CH = cv.height = m ? 760 : 440; S = m ? 280 : 165; K = m ? 2 : 1; cv.style.aspectRatio = CW + ' / ' + CH; }
  mida(); window.addEventListener('resize', () => { mida(); if (E) dibuixa(); });
  const gv = $('#el-gr'), gx = gv.getContext('2d'); const GW = gv.width = 900, GH = gv.height = 240;
  const f = (x, d) => x.toLocaleString(LOC, { maximumFractionDigits: d, minimumFractionDigits: d });
  const val = id => +$(id).value;
  const llegeix = () => params(val('#el-r') / 100, val('#el-h') / 100, val('#el-m') / 100, val('#el-g') / 1000);
  let E;
  function solta() { const P = llegeix(); E = { P, s: INICI.slice(), st: 0, x0: 0, t: 0, tp: 0, n: 0, hist: [], cau: false, para: false, mode: E ? E.mode : 'graf', diag: null, xi: null }; }
  solta();
  function etiquetes() {
    $('#el-g-val').textContent = f(val('#el-g') / 1000 * 180 / Math.PI, 1) + '°';
    $('#el-r-val').textContent = f(val('#el-r') / 100 * CAMA, 1) + ' cm';
    $('#el-h-val').textContent = f(val('#el-h') / 100 * CAMA, 1) + ' cm';
    $('#el-m-val').textContent = f(val('#el-m'), 0) + ' %';
  }
  // Posicions (al marc de la rampa) a partir de l'estat.
  function geom() {
    const P = E.P, r = P.rho, q = 1 - r, [t1, , t2] = E.s;
    const C1 = [E.x0 + r * t1, r], H = [C1[0] + q * Math.sin(t1), C1[1] + q * Math.cos(t1)];
    const tA = E.st === 0 ? t1 : t2, tB = E.st === 0 ? t2 : t1;
    const u = t => [Math.sin(t), Math.cos(t)];
    const A = P.legs[0], B = P.legs[1], pA = [H[0] - A[1] * u(tA)[0], H[1] - A[1] * u(tA)[1]], pB = [H[0] - B[1] * u(tB)[0], H[1] - B[1] * u(tB)[1]];
    const cm = [(A[0] * pA[0] + B[0] * pB[0]) / (A[0] + B[0]), (A[0] * pA[1] + B[0] * pB[1]) / (A[0] + B[0])];
    return { H, C1, tA, tB, cm, r, q };
  }
  function dibuixa() {
    const fosc = document.documentElement.dataset.theme === 'dark';
    cx.clearRect(0, 0, CW, CH);
    const g = E.P.gam, G = geom(), cam = G.H[0];
    const P = ([x, y]) => { const X = (x - cam) * Math.cos(g) + y * Math.sin(g), Y = -(x - cam) * Math.sin(g) + y * Math.cos(g); return [CW / 2 + X * S, CH - 70 * K - Y * S]; };
    const u = t => [Math.sin(t), Math.cos(t)];
    // Un punt donat al marc d'un sòlid girat t (x endavant, y amunt) a partir d'un origen o.
    const loc = (o, t, bx, by) => [o[0] + bx * Math.cos(t) + by * Math.sin(t), o[1] - bx * Math.sin(t) + by * Math.cos(t)];
    const poli = (pts, ple, vora) => { cx.beginPath(); pts.forEach((q, i) => { const r = P(q); i ? cx.lineTo(r[0], r[1]) : cx.moveTo(r[0], r[1]); }); cx.closePath(); cx.fillStyle = ple; cx.fill(); if (vora) { cx.strokeStyle = vora; cx.lineWidth = 1.5 * K; cx.stroke(); } };
    // Una pota com la de la joguina: una placa del maluc fins al peu i un tac que fa de peu,
    // amb la sola en arc de radi rho al voltant del centre de curvatura.
    function pota(t, ple, vora) {
      const c = [G.H[0] - G.q * u(t)[0], G.H[1] - G.q * u(t)[1]], r = G.r;
      const amp = Math.min(0.75, 0.3 / r), sola = [];
      for (let i = 0; i <= 20; i++) { const a = t - amp + 2 * amp * i / 20; sola.push([c[0] - r * Math.sin(a), c[1] - r * Math.cos(a)]); }
      const peu = [c[0] - r * u(t)[0], c[1] - r * u(t)[1]];
      poli([loc(G.H, t, -0.09, 0.02), loc(G.H, t, 0.09, 0.02), loc(peu, t, 0.08, 0.2), loc(peu, t, -0.08, 0.2)], ple, vora);
      const ta = loc(sola[20], t, 0.02, 0.17), tb = loc(sola[0], t, -0.02, 0.17);
      poli(sola.concat([ta, tb]), ple, vora);
    }
    const fusta = fosc ? ['#c9a77a', '#8f6f48'] : ['#e8cf9f', '#b8935e'], fosca = fosc ? ['#9a7a52', '#6e5434'] : ['#cfae78', '#9c784a'];
    // La pota solta, a l'altra banda del cos: la rampa la tapa si el peu passa arran de terra
    // (a la joguina de veritat es balanceja de costat i el peu s'aixeca).
    pota(G.tB, fosca[0], fosca[1]);
    const a0 = P([cam - 8, 0]), a1 = P([cam + 8, 0]), gruix = 34 * K;
    cx.fillStyle = fosc ? '#7d6243' : '#e2c899';
    cx.beginPath(); cx.moveTo(a0[0], a0[1]); cx.lineTo(a1[0], a1[1]); cx.lineTo(a1[0], a1[1] + gruix); cx.lineTo(a0[0], a0[1] + gruix); cx.closePath(); cx.fill();
    cx.fillStyle = fosc ? '#5e4831' : '#c9a873';
    cx.beginPath(); cx.moveTo(a0[0], a0[1] + gruix); cx.lineTo(a1[0], a1[1] + gruix); cx.lineTo(a1[0], CH); cx.lineTo(a0[0], CH); cx.closePath(); cx.fill();
    cx.strokeStyle = fosc ? '#5e4831' : '#c9a873'; cx.lineWidth = 1;
    for (let k = Math.floor(cam - 8); k <= cam + 8; k += 0.5) { const q = P([k, 0]); cx.beginPath(); cx.moveTo(q[0], q[1] + 4 * K); cx.lineTo(q[0], q[1] + gruix - 4 * K); cx.stroke(); }
    // El cos: un disc de fusta (com l'elefant de la foto) solidari amb la pota fixa.
    // La pota fixa va a aquesta banda però per darrere del disc: del cos només en surt el peu.
    const tA = G.tA, cen = loc(G.H, tA, 0, 0.16), Rr = 0.62 * S, pc = P(cen), ang = tA - g;
    pota(tA, fusta[0], fusta[1]);
    cx.save(); cx.translate(pc[0], pc[1]); cx.rotate(ang);
    cx.strokeStyle = fosc ? '#6e5434' : '#a8875a'; cx.lineWidth = 2 * K;
    cx.beginPath(); cx.moveTo(-Rr * 0.95, -Rr * 0.05); cx.quadraticCurveTo(-Rr * 1.25, Rr * 0.15, -Rr * 1.2, Rr * 0.45); cx.stroke();
    cx.fillStyle = fusta[0]; cx.strokeStyle = fusta[1]; cx.lineWidth = 2 * K;
    cx.beginPath(); cx.arc(0, 0, Rr, 0, 2 * Math.PI); cx.fill(); cx.stroke();
    cx.strokeStyle = fosc ? 'rgba(0,0,0,.18)' : 'rgba(150,110,60,.18)'; cx.lineWidth = 1.2 * K;
    for (const k of [0.35, 0.6, 0.82]) { cx.beginPath(); cx.ellipse(-Rr * 0.1, Rr * 0.05, Rr * k, Rr * k * 0.8, 0.4, 0, 2 * Math.PI); cx.stroke(); }
    cx.fillStyle = fosc ? '#5a3c27' : '#7a5236';
    cx.beginPath(); cx.ellipse(Rr * 0.18, -Rr * 0.2, Rr * 0.28, Rr * 0.5, 0.45, 0, 2 * Math.PI); cx.fill();
    cx.fillStyle = fusta[0]; cx.strokeStyle = fusta[1];
    cx.beginPath(); cx.moveTo(Rr * 0.78, Rr * 0.1); cx.quadraticCurveTo(Rr * 1.08, Rr * 0.5, Rr * 0.95, Rr * 1.02); cx.lineTo(Rr * 0.8, Rr * 1.0); cx.quadraticCurveTo(Rr * 0.85, Rr * 0.6, Rr * 0.6, Rr * 0.35); cx.closePath(); cx.fill(); cx.stroke();
    cx.fillStyle = '#222'; cx.beginPath(); cx.arc(Rr * 0.68, -Rr * 0.18, 3.5 * K, 0, 2 * Math.PI); cx.fill();
    cx.restore();
    const hip = P(G.H);
    cx.fillStyle = fosc ? '#eee' : '#5b4630'; cx.beginPath(); cx.arc(hip[0], hip[1], 5 * K, 0, 2 * Math.PI); cx.fill();
    // El centre de curvatura del peu que recolza (creu blava) i el centre de masses (punt negre).
    const cc = P(G.C1), cm = P(G.cm);
    cx.strokeStyle = 'rgba(37,99,235,.45)'; cx.lineWidth = 1.2 * K; cx.setLineDash([4 * K, 5 * K]); cx.beginPath(); cx.arc(cc[0], cc[1], G.r * S, 0, 2 * Math.PI); cx.stroke(); cx.setLineDash([]);
    const k9 = 10 * K; cx.strokeStyle = '#2563eb'; cx.lineWidth = 3.5 * K; cx.beginPath(); cx.moveTo(cc[0] - k9, cc[1]); cx.lineTo(cc[0] + k9, cc[1]); cx.moveTo(cc[0], cc[1] - k9); cx.lineTo(cc[0], cc[1] + k9); cx.stroke();
    cx.fillStyle = fosc ? '#fff' : '#111'; cx.strokeStyle = fosc ? '#111' : '#fff'; cx.lineWidth = 2.5 * K;
    cx.beginPath(); cx.arc(cm[0], cm[1], 7 * K, 0, 2 * Math.PI); cx.fill(); cx.stroke();
    // Llegenda a dalt, fora del dibuix.
    cx.font = (14 * K) + 'px system-ui, sans-serif'; cx.textAlign = 'left'; cx.textBaseline = 'middle';
    const y0 = 24 * K;
    cx.fillStyle = fosc ? '#ddd' : '#555'; cx.fillText(`${TX.pend}: ${f(g * 180 / Math.PI, 1)}° (${f(Math.tan(g) * 100, 1)} %)`, 16 * K, y0);
    let x = 16 * K; const y1 = y0 + 24 * K;
    cx.fillStyle = fosc ? '#fff' : '#111'; cx.beginPath(); cx.arc(x + 6 * K, y1, 6 * K, 0, 2 * Math.PI); cx.fill();
    cx.fillStyle = fosc ? '#ddd' : '#333'; cx.fillText(TX.cm, x + 18 * K, y1); x += 18 * K + cx.measureText(TX.cm).width + 22 * K;
    cx.strokeStyle = '#2563eb'; cx.lineWidth = 3 * K; cx.beginPath(); cx.moveTo(x, y1); cx.lineTo(x + 14 * K, y1); cx.moveTo(x + 7 * K, y1 - 7 * K); cx.lineTo(x + 7 * K, y1 + 7 * K); cx.stroke();
    cx.fillStyle = '#2563eb'; cx.fillText(TX.cc, x + 22 * K, y1);
    cx.textBaseline = 'alphabetic';
  }
  function grafica() {
    const fosc = document.documentElement.dataset.theme === 'dark';
    gx.clearRect(0, 0, GW, GH);
    const ml = 56, mr = 12, mt = 26, mb = 30, W = GW - ml - mr, Hh = GH - mt - mb, AM = 0.5;
    gx.font = '13px system-ui, sans-serif'; gx.strokeStyle = fosc ? '#555' : '#ddd'; gx.fillStyle = fosc ? '#bbb' : '#666'; gx.lineWidth = 1;
    const Y = a => mt + Hh - a / AM * Hh, marques = [0, 0.1, 0.2, 0.3, 0.4, 0.5];
    gx.beginPath(); for (const a of marques) { gx.moveTo(ml, Y(a)); gx.lineTo(ml + W, Y(a)); } gx.stroke();
    gx.textAlign = 'right'; for (const a of marques) gx.fillText(f(2 * a * 180 / Math.PI, 0) + '°', ml - 6, Y(a) + 4);
    gx.textAlign = 'left';
    if (E.mode === 'diag') {
      gx.fillText(TX.diag, ml, 16);
      const X = g => ml + g / 0.1 * W;
      gx.textAlign = 'center'; for (const g of [0, 0.02, 0.04, 0.06, 0.08, 0.1]) gx.fillText(f(g * 180 / Math.PI, 1) + '°', X(g), GH - 10);
      if (!E.diag) { gx.fillText(TX.calc, ml + W / 2, mt + Hh / 2); return; }
      gx.fillStyle = fosc ? '#8fb3ff' : '#2a5bd7';
      for (const [g, a] of E.diag) if (a < AM) gx.fillRect(X(g) - 1, Y(a) - 1, 2, 2);
      gx.strokeStyle = '#e76f51'; gx.lineWidth = 2; gx.beginPath(); gx.moveTo(X(E.P.gam), mt); gx.lineTo(X(E.P.gam), mt + Hh); gx.stroke();
      return;
    }
    gx.fillText(TX.ang, ml, 16);
    const h = E.hist.slice(-40), X = i => ml + (i + 0.5) / 40 * W;
    gx.fillStyle = fosc ? '#8fb3ff' : '#2a5bd7';
    h.forEach((a, i) => { gx.beginPath(); gx.arc(X(i), Y(Math.min(a, AM)), 4, 0, 2 * Math.PI); gx.fill(); });
    gx.fillStyle = fosc ? '#bbb' : '#666'; gx.textAlign = 'center'; gx.fillText(TX.pas, ml + W / 2, GH - 10);
  }
  function estat() {
    const h = E.hist.slice(-12), A = E.P.legs[0], B = E.P.legs[1];
    let m = '';
    if (E.cau) m = TX.cau;
    else if (E.para) m = TX.para;
    else if (h.length >= 12) {
      const dif = k => h.slice(k).every((a, i) => Math.abs(a - h[i]) < 3e-3);
      m = dif(1) ? TX.igual : dif(2) ? TX.dos : TX.caos;
    }
    // Centre de masses dret (cames verticals) respecte del centre de curvatura, a l'altura rho.
    const hc = (A[0] * (1 - A[1]) + B[0] * (1 - B[1])) / (A[0] + B[0]), d = (E.P.rho - hc) * CAMA;
    const pos = E.cau ? TX.nom(f(Math.abs(d), 1), d >= 0) : (d >= 0 ? TX.sota : TX.sobre)(f(Math.abs(d), 1));
    $('#el-msg').textContent = (m ? m + ' ' : '') + pos;
    $('#el-msg').classList.toggle('ok', d >= 0 && !E.cau);
    // A escala de la joguina: unitat de temps √(l/g).
    const v = E.t > 0 ? (geom().H[0] - E.xi) * CAMA / (E.t * Math.sqrt(CAMA / 100 / 9.81)) : 0;
    $('#el-dades').innerHTML = `<div><dt>${TX.passos}</dt><dd>${E.n}</dd></div><div><dt>${TX.llarg}</dt><dd>${E.hist.length ? f(2 * E.hist[E.hist.length - 1] * 180 / Math.PI, 1) + '°' : '–'}<span>${TX.entre}</span></dd></div><div><dt>${TX.vel}</dt><dd>${f(Math.max(0, v), 1)}<span>cm/s</span></dd></div>`;
  }
  function diagrama() {
    E.mode = 'diag'; E.diag = null; grafica();
    const P0 = E.P;
    setTimeout(() => {
      const pts = []; let s = null;
      for (let g = 0; g <= 0.1; g += 0.001) {
        const P = params(P0.rho, 1 - P0.legs[0][1], P0.legs[1][0], g);
        const r = passos(P, 60, s); if (!r.s) { s = null; continue; }
        s = r.st === 0 ? r.s : null; r.out.slice(-24).forEach(a => pts.push([g, a]));
      }
      E.diag = pts; grafica();
    }, 30);
  }
  let darrer = null;
  (function bucle(ara) {
    if (!document.hidden && !E.cau && !E.para) {
      if (E.xi === null) E.xi = geom().H[0];
      const dt = darrer ? Math.min(0.05, (ara - darrer) / 1000) : 0.016, n = Math.max(1, Math.round(dt * 3 / 0.01));
      for (let i = 0; i < n; i++) {
        const r = avança(E.s, E.P, E.st, 0.01);
        if (r.pas) {
          // El peu nou: el seu centre de curvatura passa a ser el de suport.
          const [t1, , t2] = r.pre, q = 1 - E.P.rho, H = [E.x0 + E.P.rho * t1 + q * Math.sin(t1)], c2 = H[0] - q * Math.sin(t2);
          E.x0 = c2 - E.P.rho * t2; E.st = 1 - E.st; E.n++; E.hist.push(r.pre[0]); E.tp = 0;
        }
        E.s = r.s; E.t += 0.01; E.tp += 0.01;
        if (caigut(E.s)) { E.cau = true; break; }
        if (E.tp > 25) { E.para = true; break; }
      }
      estat();
    }
    darrer = ara; dibuixa(); grafica();
    requestAnimationFrame(bucle);
  })();
  ['#el-g', '#el-r', '#el-h', '#el-m'].forEach(id => $(id).addEventListener('input', () => {
    etiquetes();
    if (id === '#el-g') { E.P = llegeix(); if (E.mode === 'diag') grafica(); }
    else { const m = E.mode; solta(); E.mode = 'graf'; if (m === 'diag') diagrama(); estat(); }
  }));
  $('#el-solta').addEventListener('click', () => { const m = E.mode, d = E.diag; solta(); E.mode = m; E.diag = d; estat(); });
  $('#el-empeny').addEventListener('click', () => { if (!E.cau) { E.para = false; E.tp = 0; E.s = [E.s[0], E.s[1] + 0.06, E.s[2], E.s[3]]; } });
  $('#el-diag').addEventListener('click', () => { if (E.mode === 'diag') E.mode = 'graf'; else if (E.diag) E.mode = 'diag'; else diagrama(); });
  etiquetes(); estat();
})();
