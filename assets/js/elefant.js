// ─── EL CAMINANT DE LA RAMPA, al racó «Jocs i curiositats» (/docencia/juegos/elefante-rampa/).
// La joguina de fusta de l'Àlex: un elefant (un disc) que baixa sol una rampa de 5 cm d'alt i
// 35 cm d'horitzontal (uns 8,1°). Té dos peus, un DARRERE de l'altre: el de davant és fix al
// cos i el de darrere penja d'un eix que és gairebé al centre de masses del cos i es balanceja
// lliure. Les dues soles són trossos d'UN mateix arc: quan els peus es toquen formen una sola
// sola corbada, amb un sol centre de curvatura (molt per sobre del cos: no és el centre del disc).
// El peu solt no pot passar endavant del fix (hi xoca: és el «tic tac») i enrere té un topall.
// Així ho descriuen Ucke (Lauftiere, 2012) per a l'ànec que camina i Leine, Glocker i Van Campen
// (J. Vibration and Control, 2003): 0 ≤ ψ − φ ≤ φ_f.
// Model pla (de perfil) amb contactes tous: q = [Ox, Oy, φ, ψ], on O és l'eix de la pota
// solta, φ l'angle del cos (amb el peu de davant) i ψ el de la pota solta. Angles en sentit
// horari (+ = cap endavant), x rampa avall i y normal a la rampa; cm, g, s.
// Cada punt de les soles que entra a la rampa fa una força de molla i amortidor normal i un
// fregament de Coulomb regularitzat. Els paràmetres són FIXOS: amb aquests camina sol a 8,1°
// (i amb 6° fa uns passos i s'atura), com la de veritat, que ve ajustada per a la seva rampa.
// Ajustat a les fotos amb regle i als vídeos de l'Àlex. Cada peu fa 3,4 cm, les soles tenen un
// radi de 8,6 cm (el disc en fa 5) i els peus se separen com a molt 1 cm. L'eix és gairebé al
// centre de masses del cos, uns 0,8 cm DARRERE del tall entre els peus: per això, quiet, descansa
// prop del tall i no damunt del peu de davant. El pas: roda enrere amb els peus junts; a la zona
// final del peu solt el cos, per inèrcia, continua girant enrere sobre l'eix i els peus se
// separen fins al topall (tic); torna endavant amb els peus separats, el peu fix aterra un
// centímetre més avall, el solt queda a l'aire i la gravetat el porta contra el fix (tac).
// Un pas cada 0,91 s i 1,8 cm/s (al vídeo: 0,92 s, amb dos tics per pas, i ~1,8 cm/s); el cos
// va de 28° enrere a 15° endavant.
(function () {
  'use strict';
  const GR = 981, GAM = Math.atan(5 / 35), LRAMPA = 35 / Math.cos(GAM);
  // Mesures (cm, g). ARC = [cx, cy, R]: centre i radi de l'arc de les soles, al marc de l'eix.
  // L'arc és partit en DUES MEITATS IGUALS pel punt més baix: cada peu n'agafa un angle AL.
  const PAR = {
    M: 84, m: 10.065, IB: 1102.9626, IR: 30.195, gB: [-0.0313, -0.2352], gR: [-1.4096, -4.0947],
    ARC: [0.8094, 2.3137, 8.594], AL: 0.3964,
    // la punta de la trompa: només toca la rampa si s'inclina massa endavant (de seguretat)
    TROMPA: [5.8094, -4.3803], DISC: [-0.0406, -0.2803, 5],
    k: 1.2e7, c: 17749.1112, dmax: 0.1455, dmin: 0, ks: 3e7, cs: 6002.9813, cs0: 1.5e5, mu: 0.25, eps: 0.02, n: 12,
  };
  const H = 2e-5;
  function rot(t, v) { const c = Math.cos(t), s = Math.sin(t); return [v[0] * c + v[1] * s, -v[0] * s + v[1] * c]; }
  function rotp(t, v) { const c = Math.cos(t), s = Math.sin(t); return [-v[0] * s + v[1] * c, -v[0] * c - v[1] * s]; }
  // Punts d'una sola: el tros de l'arc ARC entre els angles a i b (0 = el punt més baix, + endavant).
  function arcPt(A, t) { return [A[0] + A[2] * Math.sin(t), A[1] - A[2] * Math.cos(t)]; }
  function sola(A, a, b, n) { const pts = []; for (let i = 0; i <= n; i++) pts.push(arcPt(A, a + (b - a) * i / n)); return pts; }
  function model() {
    const P = Object.assign({}, PAR);
    P.sF = sola(P.ARC, 0, P.AL, P.n).concat([P.TROMPA]);
    P.sR = sola(P.ARC, -P.AL, 0, P.n);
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
    // El peu solt xoca amb el fix (ψ − φ = 0) i enrere té un topall (ψ − φ = dmax). El xoc entre
    // els peus és molt amortit (cs0): piquen i es queden junts, sense rebotar, com al vídeo.
    const dl = ps - ph, dw = w2 - w1;
    let tau = 0;
    if (dl > P.dmax) tau = -P.ks * (dl - P.dmax) - P.cs * dw;
    else if (dl < P.dmin) tau = -P.ks * (dl - P.dmin) - P.cs0 * dw;
    Q[3] += tau; Q[2] -= tau;
    let nF = 0, nR = 0, iF = 0, iR = 0;
    const cont = (pts, th, w, k) => {
      for (let i = 0; i < pts.length; i++) {
        const p = pts[i], r = rot(th, p), y = oy + r[1];
        if (y >= 0) continue;
        const rp = rotp(th, p), vx = qd[0] + rp[0] * w, vy = qd[1] + rp[1] * w;
        let fn = -P.k * y - P.c * vy; if (fn < 0) fn = 0;
        const ft = -P.mu * fn * Math.tanh(vx / P.eps);
        Q[0] += ft; Q[1] += fn; Q[k] += ft * rp[0] + fn * rp[1];
        if (k === 2) { if (i < P.n + 1) { nF += fn; iF += fn * i; } } else { nR += fn; iR += fn * i; }
      }
    };
    cont(P.sF, ph, w1, 2); cont(P.sR, ps, w2, 3);
    // iF, iR: per on toca cada sola, de 0 (darrere) a 1 (davant)
    if (info) { info.nF = nF; info.nR = nR; info.iF = nF > 0 ? iF / nF / P.n : -1; info.iR = nR > 0 ? iR / nR / P.n : -1; }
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
    es: { cam: 'Anda: se mece adelante y atrás, y a cada paso el pie suelto alcanza al fijo y choca con él (tic tac).', para: 'Se ha parado. Vuelve a soltarlo.', quiet: 'Está quieto en la rampa. Vuelve a soltarlo.',
      baix: 'Ha llegado abajo. Vuelve a soltarlo arriba.', cau: 'Se ha caído. Vuelve a soltarlo.', fix: 'pie fijo', solt: 'pie suelto', cm: 'centro de masas', cc: 'centro de curvatura de los pies',
      passos: 'Pasos', vel: 'Velocidad media', dist: 'Recorrido', rampa: 'Rampa: 5 cm de alto y 35 cm de largo (8,1°)', graf: 'Inclinación del cuerpo', g1a: 'adelante', g1b: 'atrás', g2: 'Hueco entre los pies', g3: 'Punto de la suela que toca la rampa', punta: 'punta', tall: 'corte', talo: 'talón', sep: 'pies separados', ex: ['<b>Arriba</b>, cuánto se inclina el cuerpo hacia delante o hacia atrás.', '<b>En medio</b>, el hueco entre los dos pies: se abre hasta el tope (tic) al final del vaivén hacia atrás y se cierra de golpe (tac) cuando el pie suelto alcanza al fijo.', '<b>Abajo</b>, el punto de las suelas que toca la rampa: va y viene entre la punta del pie fijo y el talón del pie suelto. Los pies se separan cuando el apoyo llega al talón del pie suelto (franjas azules) y siguen separados mientras vuelve hacia delante, hasta que el pie fijo aterriza. Solo en esas franjas avanza el juguete.'], s: 's', lenta: 'Cámara lenta', normal: 'Velocidad normal', so1: 'Quitar sonido', so0: 'Activar sonido' },
    ca: { cam: 'Camina: es gronxa endavant i enrere, i a cada pas el peu solt atrapa el fix i hi xoca (tic-tac).', para: 'S\'ha aturat. Torna\'l a deixar anar.', quiet: 'Està quiet a la rampa. Torna\'l a deixar anar.',
      baix: 'Ha arribat a baix. Torna\'l a deixar anar a dalt.', cau: 'Ha caigut. Torna\'l a deixar anar.', fix: 'peu fix', solt: 'peu solt', cm: 'centre de masses', cc: 'centre de curvatura dels peus',
      passos: 'Passos', vel: 'Velocitat mitjana', dist: 'Recorregut', rampa: 'Rampa: 5 cm d\'alt i 35 cm de llarg (8,1°)', graf: 'Inclinació del cos', g1a: 'endavant', g1b: 'enrere', g2: 'Forat entre els peus', g3: 'Punt de la sola que toca la rampa', punta: 'punta', tall: 'tall', talo: 'taló', sep: 'peus separats', ex: ['<b>A dalt</b>, quant s\'inclina el cos endavant o enrere.', '<b>Al mig</b>, el forat entre els dos peus: s\'obre fins al topall (tic) al final del vaivé enrere i es tanca de cop (tac) quan el peu solt atrapa el fix.', '<b>A baix</b>, el punt de les soles que toca la rampa: va i ve entre la punta del peu fix i el taló del peu solt. Els peus se separen quan el suport arriba al taló del peu solt (franges blaves) i continuen separats mentre torna endavant, fins que el peu fix aterra. Només en aquestes franges avança la joguina.'], s: 's', lenta: 'Càmera lenta', normal: 'Velocitat normal', so1: 'Treure el so', so0: 'Activar el so' },
    en: { cam: 'It walks: it rocks back and forth, and at each step the loose foot catches up with the fixed one and hits it (tick-tock).', para: 'It has stopped. Let it go again.', quiet: 'It is standing still on the ramp. Let it go again.',
      baix: 'It has reached the bottom. Let it go again from the top.', cau: 'It has fallen over. Let it go again.', fix: 'fixed foot', solt: 'loose foot', cm: 'centre of mass', cc: 'centre of curvature of the feet',
      passos: 'Steps', vel: 'Average speed', dist: 'Distance', rampa: 'Ramp: 5 cm high and 35 cm long (8.1°)', graf: 'Tilt of the body', g1a: 'forward', g1b: 'back', g2: 'Gap between the feet', g3: 'Point of the sole touching the ramp', punta: 'toe', tall: 'split', talo: 'heel', sep: 'feet apart', ex: ['<b>Top</b>: how far the body tilts forward or back.', '<b>Middle</b>: the gap between the two feet. It opens up to the stop (tick) at the end of the backward swing and snaps shut (tock) when the loose foot catches up with the fixed one.', '<b>Bottom</b>: the point of the soles touching the ramp. It goes back and forth between the toe of the fixed foot and the heel of the loose one. The feet separate when the support reaches the heel of the loose foot (blue bands) and stay apart while it comes forward again, until the fixed foot lands. The toy only advances in those bands.'], s: 's', lenta: 'Slow motion', normal: 'Normal speed', so1: 'Sound off', so0: 'Sound on' },
  };
  const TX = TT[L] || TT.es;
  const arrel = document.getElementById('elefant');
  if (!arrel) return;
  const $ = q => arrel.querySelector(q);
  const cv = $('#el-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900; let CH = 460, S = 18, K = 1, MOBIL = false;
  // Amb la pantalla ampla es veu tota la rampa; en una d'estreta, la càmera segueix la joguina de més a prop.
  function mida() { MOBIL = (cv.clientWidth || 900) < 620; CH = cv.height = MOBIL ? 820 : 640; S = MOBIL ? 34 : 18; K = MOBIL ? 2 : 1; cv.style.aspectRatio = CW + ' / ' + CH; }
  mida();
  const gv = $('#el-gr'), gx = gv.getContext('2d'); const GW = gv.width = 900; let GH = 200, KG = 1, GP = 120;
  // Les gràfiques: tres franges amb el mateix eix de temps. Al mòbil, lletra i franges més grans.
  function midaG() { KG = MOBIL ? 2.2 : 1; GP = MOBIL ? 230 : 120; GH = gv.height = Math.round(34 * KG + 3 * (26 * KG + GP + 12 * KG)); gv.style.aspectRatio = GW + ' / ' + GH; }
  midaG();
  const expl = document.createElement('ul'); expl.className = 'ef-expl'; expl.style.cssText = 'margin:.8rem 0 0;padding-left:1.2rem;font-size:.95rem;line-height:1.5';
  expl.innerHTML = TX.ex.map(t => '<li>' + t + '</li>').join(''); gv.after(expl);
  const f = (x, d) => x.toLocaleString(LOC, { maximumFractionDigits: d, minimumFractionDigits: d });
  const P = model();
  const X0 = 2.8;
  let E;
  function solta() { E = { s: inici(P, X0, 0.1), n: 0, aire: false, hist: [], cops: [], fi: '', tPas: 0, xPas: X0 - 1 }; }
  solta();
  window.addEventListener('resize', () => { mida(); midaG(); dibuixa(); });

  // Del marc d'un sòlid (O, angle th) al marc de la rampa i al món (X a la dreta, Y amunt,
  // origen al capdamunt de la rampa).
  const aRampa = (th, p) => { const r = rot(th, p); return [E.s.q[0] + r[0], E.s.q[1] + r[1]]; };
  const aMon = ([x, y]) => [x * Math.cos(GAM) + y * Math.sin(GAM), -x * Math.sin(GAM) + y * Math.cos(GAM)];
  let cam = [0, 0];
  const pant = ([X, Y]) => [cam[0] + X * S, cam[1] - Y * S];
  function camera() {
    if (!MOBIL) { cam = [6 * S + 30, 80 + 25 * S]; return; }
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
    const solR = P.sR, tR = solR.map(p => [p[0], p[1] + 0.85]).reverse(), xr = solR[6][0], yb = solR[6][1] + 0.6;
    poli(cos(ps, [[-0.55, 0.6], [0.55, 0.6], [xr + 0.55, yb], [xr - 0.55, yb]]), fosca[0], fosca[1]);
    poli(cos(ps, solR.concat(tR)), fosca[0], fosca[1]);
    // ── La pota fixa: la placa entra al disc i el tauló de peu va just davant de l'altre.
    const solF = P.sF.slice(0, -1), tF = solF.map(p => [p[0], p[1] + 0.85]).reverse(), xm = solF[6][0], yf = solF[6][1] + 0.6;
    poli(cos(ph, [[xm - 0.6, P.DISC[1] - 3], [xm + 0.6, P.DISC[1] - 3], [xm + 0.6, yf], [xm - 0.6, yf]]), fusta[0], fusta[1]);
    poli(cos(ph, solF.concat(tF)), fusta[0], fusta[1]);
    // ── El cos: el disc de fusta (gairebé centrat a l'eix) amb l'orella, l'ull, la trompa i la cua.
    const c0 = aMon(aRampa(ph, [P.DISC[0], P.DISC[1]])), pc = pant(c0), Rd = P.DISC[2] * S, ang = ph + GAM;
    cx.save(); cx.translate(pc[0], pc[1]); cx.rotate(ang);
    cx.strokeStyle = fosc ? '#6e5434' : '#a8875a'; cx.lineWidth = 2 * K;
    cx.beginPath(); cx.moveTo(-Rd * 0.96, Rd * 0.05); cx.quadraticCurveTo(-Rd * 1.18, Rd * 0.2, -Rd * 1.12, Rd * 0.48); cx.stroke();
    cx.fillStyle = fusta[0]; cx.strokeStyle = fusta[1]; cx.lineWidth = 2 * K;
    cx.beginPath(); cx.arc(0, 0, Rd, 0, 2 * Math.PI); cx.fill(); cx.stroke();
    cx.strokeStyle = fosc ? 'rgba(0,0,0,.18)' : 'rgba(150,110,60,.18)'; cx.lineWidth = 1.2 * K;
    for (const k of [0.35, 0.6, 0.82]) { cx.beginPath(); cx.ellipse(-Rd * 0.1, Rd * 0.05, Rd * k, Rd * k * 0.8, 0.4, 0, 2 * Math.PI); cx.stroke(); }
    cx.fillStyle = fosc ? '#5a3c27' : '#7a5236';
    cx.beginPath(); cx.ellipse(-Rd * 0.05, -Rd * 0.22, Rd * 0.3, Rd * 0.46, 0.45, 0, 2 * Math.PI); cx.fill();
    cx.fillStyle = fusta[0]; cx.strokeStyle = fusta[1];
    cx.beginPath(); cx.moveTo(Rd * 0.8, Rd * 0.05); cx.quadraticCurveTo(Rd * 1.24, Rd * 0.35, Rd * 1.17, Rd * 0.82); cx.lineTo(Rd * 1.01, Rd * 0.80); cx.quadraticCurveTo(Rd * 1.0, Rd * 0.45, Rd * 0.62, Rd * 0.32); cx.closePath(); cx.fill(); cx.stroke();
    cx.fillStyle = '#222'; cx.beginPath(); cx.arc(Rd * 0.62, -Rd * 0.25, 3.5 * K, 0, 2 * Math.PI); cx.fill();
    cx.restore();
    // ── L'arc de les soles i el seu centre de curvatura (al marc del cos): quan els peus es toquen,
    // les dues soles cauen damunt d'aquest arc.
    const blau = '#2563eb', A = P.ARC, arcp = [];
    for (let i = 0; i <= 40; i++) arcp.push(pant(aMon(aRampa(ph, arcPt(A, 1.6 * P.AL * (i - 20) / 20)))));
    cx.strokeStyle = 'rgba(37,99,235,.55)'; cx.lineWidth = 1.5 * K; cx.setLineDash([5 * K, 5 * K]);
    cx.beginPath(); arcp.forEach((q, i) => i ? cx.lineTo(q[0], q[1]) : cx.moveTo(q[0], q[1])); cx.stroke();
    let cc = pant(aMon(aRampa(ph, [A[0], A[1]])));
    const fora = cc[1] < 110 * K; if (fora) cc = [cc[0], 110 * K];
    const peu = arcp[20]; cx.beginPath(); cx.moveTo(peu[0], peu[1]); cx.lineTo(cc[0], cc[1]); cx.stroke(); cx.setLineDash([]);
    const k9 = 9 * K; cx.strokeStyle = blau; cx.lineWidth = 3 * K;
    if (fora) { cx.beginPath(); cx.moveTo(cc[0] - k9, cc[1] + k9); cx.lineTo(cc[0], cc[1]); cx.lineTo(cc[0] + k9, cc[1] + k9); cx.stroke(); }
    else { cx.beginPath(); cx.moveTo(cc[0] - k9, cc[1]); cx.lineTo(cc[0] + k9, cc[1]); cx.moveTo(cc[0], cc[1] - k9); cx.lineTo(cc[0], cc[1] + k9); cx.stroke(); }
    // ── L'eix de la pota solta, que es veu travessant el disc.
    const ox = pant(aMon(E.s.q));
    cx.fillStyle = fosc ? '#eee' : '#5b4630'; cx.beginPath(); cx.arc(ox[0], ox[1], 4.5 * K, 0, 2 * Math.PI); cx.fill();
    // ── El centre de masses de tota la joguina.
    const mB = aRampa(ph, P.gB), mR = aRampa(ps, P.gR), cm = pant(aMon([(P.M * mB[0] + P.m * mR[0]) / (P.M + P.m), (P.M * mB[1] + P.m * mR[1]) / (P.M + P.m)]));
    cx.fillStyle = fosc ? '#fff' : '#111'; cx.strokeStyle = fosc ? '#111' : '#fff'; cx.lineWidth = 2.5 * K;
    cx.beginPath(); cx.arc(cm[0], cm[1], 6 * K, 0, 2 * Math.PI); cx.fill(); cx.stroke();
    // ── Llegenda.
    cx.font = (14 * K) + 'px system-ui, sans-serif'; cx.textAlign = 'left'; cx.textBaseline = 'middle';
    let x = 16 * K, y1 = 46 * K; const y0 = 22 * K;
    cx.fillStyle = fosc ? '#ddd' : '#555'; cx.fillText(TX.rampa, x, y0);
    const mostra = (ple, vora, t) => { cx.fillStyle = ple; cx.strokeStyle = vora; cx.lineWidth = 1.5 * K; cx.fillRect(x, y1 - 6 * K, 22 * K, 12 * K); cx.strokeRect(x, y1 - 6 * K, 22 * K, 12 * K); cx.fillStyle = fosc ? '#ddd' : '#333'; cx.fillText(t, x + 30 * K, y1); x += 30 * K + cx.measureText(t).width + 22 * K; };
    mostra(fusta[0], fusta[1], TX.fix); mostra(fosca[0], fosca[1], TX.solt);
    cx.fillStyle = fosc ? '#fff' : '#111'; cx.beginPath(); cx.arc(x + 6 * K, y1, 6 * K, 0, 2 * Math.PI); cx.fill();
    cx.fillStyle = fosc ? '#ddd' : '#333'; cx.fillText(TX.cm, x + 18 * K, y1); x += 18 * K + cx.measureText(TX.cm).width + 22 * K;
    if (x + 30 * K + cx.measureText(TX.cc).width > CW - 16 * K) { x = 16 * K; y1 += 26 * K; }
    cx.strokeStyle = blau; cx.lineWidth = 3 * K; cx.beginPath(); cx.moveTo(x, y1); cx.lineTo(x + 14 * K, y1); cx.moveTo(x + 7 * K, y1 - 7 * K); cx.lineTo(x + 7 * K, y1 + 7 * K); cx.stroke();
    cx.fillStyle = blau; cx.fillText(TX.cc, x + 22 * K, y1);
    cx.textBaseline = 'alphabetic';
  }
  // Gràfiques dels darrers segons, amb franges blaves quan els peus estan separats:
  // 1) la inclinació del cos; 2) el forat entre els peus, amb els cops (tic, tac);
  // 3) per quin punt de les soles toca la rampa (del taló del peu solt a la punta del fix).
  const HEIX = PAR.ARC[2] - PAR.ARC[1], LPEU = PAR.AL * PAR.ARC[2];
  function grafica() {
    const fosc = document.documentElement.dataset.theme === 'dark';
    gx.clearRect(0, 0, GW, GH);
    const ml = 78 * KG, mr = 10 * KG, W = GW - ml - mr, TW = MOBIL ? 3 : 4, tit = 26 * KG, sepv = 12 * KG, top = 34 * KG;
    const gris = fosc ? '#bbb' : '#555', ratlla = fosc ? '#555' : '#ddd', blau = fosc ? '#8fb3ff' : '#2a5bd7';
    const h = E.hist, tf = h.length ? h[h.length - 1][0] : 0, X = t => ml + W - (tf - t) / TW * W;
    gx.font = (13 * KG) + 'px system-ui, sans-serif'; gx.textBaseline = 'middle';
    // llegenda de les franges
    gx.fillStyle = fosc ? 'rgba(143,179,255,.3)' : 'rgba(42,91,215,.18)'; gx.fillRect(ml, top / 2 - 7 * KG, 18 * KG, 14 * KG);
    gx.fillStyle = gris; gx.textAlign = 'left'; gx.fillText(TX.sep, ml + 26 * KG, top / 2);
    const cF = fosc ? '#e8cf9f' : '#b8935e', cR = fosc ? '#a07a48' : '#7a5a34';
    let lx = ml + 26 * KG + gx.measureText(TX.sep).width + 22 * KG;
    for (const [c, t] of [[cF, TX.fix], [cR, TX.solt]]) { gx.fillStyle = c; gx.fillRect(lx, top / 2 - 7 * KG, 18 * KG, 14 * KG); gx.fillStyle = gris; gx.fillText(t, lx + 26 * KG, top / 2); lx += 26 * KG + gx.measureText(t).width + 22 * KG; }
    const retalla = k => { gx.save(); gx.beginPath(); gx.rect(ml, top + k * (tit + GP + sepv) + tit, W, GP); gx.clip(); };
    const franja = (k, titol, marques, lo, hi) => {
      const y0 = top + k * (tit + GP + sepv) + tit, Y = v => y0 + GP - (v - lo) / (hi - lo) * GP;
      gx.fillStyle = fosc ? '#eee' : '#222'; gx.textAlign = 'left'; gx.font = '600 ' + (14 * KG) + 'px system-ui, sans-serif'; gx.fillText(titol, ml, y0 - tit / 2);
      gx.font = (12 * KG) + 'px system-ui, sans-serif';
      gx.fillStyle = fosc ? 'rgba(143,179,255,.16)' : 'rgba(42,91,215,.10)';
      let ini = null; const xi = t => Math.max(ml, X(t));
      for (const e of h) { if (e[2] && ini === null) ini = e[0]; if (!e[2] && ini !== null) { if (X(e[0]) > ml) gx.fillRect(xi(ini), y0, X(e[0]) - xi(ini), GP); ini = null; } }
      if (ini !== null) gx.fillRect(xi(ini), y0, X(tf) - xi(ini), GP);
      gx.strokeStyle = ratlla; gx.lineWidth = 1; gx.fillStyle = gris; gx.textAlign = 'right';
      for (const [v, t] of marques) { gx.beginPath(); gx.moveTo(ml, Y(v)); gx.lineTo(ml + W, Y(v)); gx.stroke(); gx.fillText(t, ml - 6 * KG, Y(v)); }
      gx.strokeRect(ml, y0, W, GP);
      return Y;
    };
    const g = 180 / Math.PI;
    // 1) inclinació del cos
    let Y = franja(0, TX.graf, [[30, TX.g1a], [0, '0°'], [-30, TX.g1b]], -42, 42);
    retalla(0); gx.strokeStyle = blau; gx.lineWidth = 2 * KG; gx.beginPath();
    h.forEach((e, i) => { const xx = X(e[0]), yy = Y(e[1] * g); i ? gx.lineTo(xx, yy) : gx.moveTo(xx, yy); }); gx.stroke(); gx.restore();
    // 2) forat entre els peus (cm) i els cops
    Y = franja(1, TX.g2, [[1, f(1, 0) + ' cm'], [0.5, f(0.5, 1)], [0, '0']], -0.12, 1.3);
    retalla(1); gx.strokeStyle = blau; gx.lineWidth = 2 * KG; gx.beginPath();
    h.forEach((e, i) => { const xx = X(e[0]), yy = Y(e[3]); i ? gx.lineTo(xx, yy) : gx.moveTo(xx, yy); }); gx.stroke(); gx.restore();
    gx.fillStyle = fosc ? '#eee' : '#222'; gx.textAlign = 'center'; gx.font = '600 ' + (12 * KG) + 'px system-ui, sans-serif';
    for (const [t, junts] of E.cops) { const xx = X(t); if (xx < ml + 14 * KG || xx > ml + W - 14 * KG) continue; gx.fillText(junts ? 'tac' : 'tic', xx, junts ? Y(0.22) : Y(1.16)); }
    // 3) punt de suport a les soles: de -LPEU (taló del peu solt) a +LPEU (punta del peu fix)
    Y = franja(2, TX.g3, [[LPEU, TX.punta], [0, TX.tall], [-LPEU, TX.talo]], -LPEU * 1.18, LPEU * 1.18);
    const r3 = 2.2 * KG; retalla(2);
    for (const e of h) { if (e[4] === null) continue; gx.fillStyle = e[5] ? cF : cR; gx.fillRect(X(e[0]) - r3 / 2, Y(e[4]) - r3, r3, 2 * r3); }
    gx.restore();
    gx.textBaseline = 'alphabetic';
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
  let darrer = null, LENTA = false;
  // Càmera lenta (4 vegades més a poc a poc, com els vídeos a 120 fps): per veure bé el pas.
  const bl = document.createElement('button'); bl.type = 'button'; bl.className = 'btn btn-secondary'; bl.id = 'el-lenta';
  bl.textContent = TX.lenta; bl.setAttribute('aria-pressed', 'false');
  bl.addEventListener('click', () => { LENTA = !LENTA; bl.setAttribute('aria-pressed', String(LENTA)); bl.textContent = LENTA ? TX.normal : TX.lenta; });
  $('#el-solta').after(' ', bl);
  // El so dels xocs entre els peus: un cop sec de fusta (soroll filtrat que s'apaga en 40 ms).
  // El navegador només deixa sonar després d'un toc: per això el so comença apagat i s'activa
  // amb el botó. Al mòbil (iOS) el Web Audio calla amb l'interruptor de silenci: es demana la
  // sessió d'àudio «playback» i, on no n'hi ha, es deixa sonant un <audio> mut, que fa el mateix.
  let SO = false, actx = null, tSo = -1, mut = null;
  const bs = document.createElement('button'); bs.type = 'button'; bs.className = 'btn btn-secondary'; bs.id = 'el-so';
  bs.textContent = TX.so0; bs.setAttribute('aria-pressed', 'false');
  function silenciWav() {
    const n = 2205, b = new Uint8Array(44 + n), dv = new DataView(b.buffer), w = (o, t) => { for (let i = 0; i < t.length; i++) b[o + i] = t.charCodeAt(i); };
    w(0, 'RIFF'); dv.setUint32(4, 36 + n, true); w(8, 'WAVEfmt '); dv.setUint32(16, 16, true); dv.setUint16(20, 1, true); dv.setUint16(22, 1, true);
    dv.setUint32(24, 22050, true); dv.setUint32(28, 22050, true); dv.setUint16(32, 1, true); dv.setUint16(34, 8, true); w(36, 'data'); dv.setUint32(40, n, true);
    b.fill(128, 44); return URL.createObjectURL(new Blob([b], { type: 'audio/wav' }));
  }
  function engega() {
    const AC = window.AudioContext || window.webkitAudioContext; if (!AC) return;
    try { if (navigator.audioSession) navigator.audioSession.type = 'playback'; } catch (e) { /* no hi és */ }
    if (!actx) actx = new AC();
    if (actx.state !== 'running') actx.resume();
    if (!mut) { mut = document.createElement('audio'); mut.src = silenciWav(); mut.loop = true; mut.setAttribute('playsinline', ''); }
    const pr = mut.play(); if (pr && pr.catch) pr.catch(() => {});
    cop(true, 1, true);
  }
  bs.addEventListener('click', () => {
    SO = !SO; bs.setAttribute('aria-pressed', String(SO)); bs.textContent = SO ? TX.so1 : TX.so0;
    if (SO) engega(); else if (mut) mut.pause();
  });
  bl.after(' ', bs);
  // junts = true: el peu solt pica contra el fix (més agut); false: arriba al topall de darrere.
  function cop(junts, forca, prova) {
    if (!SO || !actx || (!prova && actx.state !== 'running')) return;
    const n = Math.floor(actx.sampleRate * 0.05), buf = actx.createBuffer(1, n, actx.sampleRate), d = buf.getChannelData(0);
    for (let i = 0; i < n; i++) d[i] = (Math.random() * 2 - 1) * Math.exp(-i / (actx.sampleRate * 0.008));
    const src = actx.createBufferSource(); src.buffer = buf;
    const fl = actx.createBiquadFilter(); fl.type = 'bandpass'; fl.frequency.value = junts ? 1900 : 1300; fl.Q.value = 4;
    const g = actx.createGain(); g.gain.value = Math.min(1, 0.25 + 0.5 * forca);
    src.connect(fl); fl.connect(g); g.connect(actx.destination); src.start();
  }
  (function bucle(ara) {
    if (!document.hidden && !E.fi) {
      const dt = darrer ? Math.min(0.05, (ara - darrer) / 1000) : 0.016, n = Math.round(dt / H / (LENTA ? 4 : 1));
      const s = E.s;
      for (let i = 0; i < n; i++) {
        const dl0 = s.q[3] - s.q[2];
        pas(P, s);
        const dl1 = s.q[3] - s.q[2], dw = Math.abs(s.qd[3] - s.qd[2]);
        if (s.t - tSo > 0.2 && dw > 1 && ((dl0 > 0 && dl1 <= 0) || (dl0 < P.dmax && dl1 >= P.dmax))) { tSo = s.t; E.cops.push([s.t, dl1 <= 0]); cop(dl1 <= 0, dw / 6); }
        const aire = s.info.nF === 0;
        if (aire && !E.aire && s.q[0] - E.xPas > 0.3) { E.n++; E.tPas = s.t; E.xPas = s.q[0]; }
        E.aire = aire;
        if (i % 200 === 0) {
          const I = s.info, dv = I.nF >= I.nR, toca = I.nF + I.nR > 0;
          E.hist.push([s.t, s.q[2], dl1 > 0.25 * P.dmax, dl1 * HEIX, toca ? (dv ? I.iF * LPEU : (I.iR - 1) * LPEU) : null, dv]);
        }
        if (Math.abs(s.q[2]) > 0.9 || s.q[1] > 8) { E.fi = TX.cau; break; }
        if (s.q[0] + P.TROMPA[0] > LRAMPA + 0.5) { E.fi = TX.baix; break; }
      }
      while (E.hist.length && E.hist[0][0] < s.t - 4.2) E.hist.shift();
      while (E.cops.length && E.cops[0][0] < s.t - 4.2) E.cops.shift();
      estat();
    }
    darrer = ara; dibuixa(); grafica();
    requestAnimationFrame(bucle);
  })();
  $('#el-solta').addEventListener('click', () => { solta(); tSo = -1; estat(); });
  estat();
})();
