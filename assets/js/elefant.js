// ─── L'ELEFANT QUE CAMINA RAMPA AVALL, al racó «Jocs i curiositats» (/docencia/juegos/elefante-rampa/).
// Un caminant passiu: sense motor ni molla, només la gravetat i una rampa. Model del
// «caminant més senzill» (Garcia, Chatterjee, Ruina i Coleman, 1998): una massa al maluc,
// dues cames sense massa, la de suport fa de pèndol invertit i l'altra de pèndol; a cada
// cop de taló es canvien els papers. Amb poca pendent fa passos iguals; amb més, alterna
// passos llargs i curts, després es torna caòtic i acaba caient.
(function () {
  'use strict';
  const L = (typeof document !== 'undefined' && document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { pend: 'Pendiente', passos: 'Pasos', llarg: 'Último paso', vel: 'Velocidad', igual: 'Anda con pasos iguales.', dos: 'Alterna un paso largo y uno corto.',
      caos: 'Los pasos ya no se repiten: es caótico.', cau: 'Se ha caído. Prueba otra pendiente o suéltalo otra vez.', pla: 'En llano pierde energía en cada paso y se para.', pas: 'paso', ang: 'ángulo de cada paso',
      diag: 'Ángulo de los pasos según la pendiente', calc: 'Calculando…' },
    ca: { pend: 'Pendent', passos: 'Passos', llarg: 'Últim pas', vel: 'Velocitat', igual: 'Camina amb passos iguals.', dos: 'Alterna un pas llarg i un de curt.',
      caos: 'Els passos ja no es repeteixen: és caòtic.', cau: 'Ha caigut. Prova un altre pendent o torna\'l a deixar anar.', pla: 'En pla perd energia a cada pas i s\'atura.', pas: 'pas', ang: 'angle de cada pas',
      diag: 'Angle dels passos segons el pendent', calc: 'Calculant…' },
    en: { pend: 'Slope', passos: 'Steps', llarg: 'Last step', vel: 'Speed', igual: 'It walks with equal steps.', dos: 'It alternates a long step and a short one.',
      caos: 'The steps no longer repeat: it is chaotic.', cau: 'It has fallen over. Try another slope or let it go again.', pla: 'On the flat it loses energy at every step and stops.', pas: 'step', ang: 'angle of each step',
      diag: 'Step angle against slope', calc: 'Calculating…' },
  };
  const TX = TT[L] || TT.es;

  // ── Model adimensional (cama = 1, g = 1). s = [θ, θ', φ, φ']: θ, cama de suport respecte
  // de la normal a la rampa; φ, angle entre les cames; γ, pendent (rad).
  function deriv(s, g) { const [th, w, ph, v] = s, a = Math.sin(th - g); return [w, a, v, a + w * w * Math.sin(ph) - Math.cos(th - g) * Math.sin(ph)]; }
  function rk(s, g, h) {
    const k1 = deriv(s, g), k2 = deriv(s.map((x, i) => x + h / 2 * k1[i]), g), k3 = deriv(s.map((x, i) => x + h / 2 * k2[i]), g), k4 = deriv(s.map((x, i) => x + h * k3[i]), g);
    return s.map((x, i) => x + h / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]));
  }
  const xoc = n => { const th = n[0], c = Math.cos(2 * th); return [-th, c * n[1], -2 * th, c * (1 - c) * n[1]]; };
  const taló = (a, b) => a[0] < -0.05 && a[2] - 2 * a[0] < 0 && b[2] - 2 * b[0] >= 0;
  // Avança h; si hi ha cop de taló dins de l'interval, el localitza per bisecció.
  function avança(s, g, h) {
    const n = rk(s, g, h);
    if (!taló(s, n)) return { s: n, pas: false };
    let lo = 0, hi = h;
    for (let i = 0; i < 30; i++) { const m = (lo + hi) / 2, q = rk(s, g, m); if (q[2] - 2 * q[0] >= 0) hi = m; else lo = m; }
    return { s: xoc(rk(s, g, hi)), pas: true, th: rk(s, g, hi)[0], resta: h - hi };
  }
  const caigut = s => Math.abs(s[0]) > 1.2 || (s[0] > 0.6 && s[1] > 0);
  function passos(g, n, s) {   // per al diagrama: n passos i els angles
    const out = []; s = s || [0.2, -0.2, 0.4, -0.2 * (1 - Math.cos(0.4))];
    for (let k = 0; k < n; k++) { let t = 0, r; do { r = avança(s, g, 0.01); s = r.s; t += 0.01; if (caigut(s) || t > 30) return { out, s: null }; } while (!r.pas); out.push(s[0]); }
    return { out, s };
  }
  function inici0(g) { let s = null; for (let gg = 0.004; gg < g; gg += 0.0005) { const r = passos(gg, 30, s && s.slice()); if (r.s) s = r.s; } return s; }
  if (typeof module !== 'undefined') { module.exports = { avança, passos, caigut, inici0 }; return; }

  const arrel = document.getElementById('elefant');
  if (!arrel) return;
  const $ = q => arrel.querySelector(q);
  const cv = $('#el-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 380;
  const gv = $('#el-gr'), gx = gv.getContext('2d'); const GW = gv.width = 900, GH = gv.height = 240;
  const f = (x, d) => x.toLocaleString(LOC, { maximumFractionDigits: d, minimumFractionDigits: d });
  const gam = () => +$('#el-g').value / 10000;
  // L'estat de partida: a prop del pas periòdic de cada pendent (s'acosta sol si és estable).
  // Es puja el pendent a poc a poc des d'un pas conegut, i l'estat queda sobre el pas de γ.
  const inici = g => {
    let s = null;
    for (let gg = 0.004; gg < g; gg += 0.0005) { const r = passos(gg, 30, s && s.slice()); if (r.s) s = r.s; }
    return s || [0.2, -0.2, 0.4, -0.2 * (1 - Math.cos(0.4))];
  };
  let E;
  function solta() { const g = gam(); E = { g, s: inici(g), peu: 0, t: 0, n: 0, hist: [], cau: false, mode: 'graf', diag: null }; }
  solta();

  function dibuixa() {
    const fosc = document.documentElement.dataset.theme === 'dark';
    cx.clearRect(0, 0, CW, CH);
    const S = 120, g = E.g, [th, , ph] = E.s;
    // Coordenades de la rampa (x avall per la rampa, y perpendicular) → pantalla.
    const hipR = [E.peu - Math.sin(th), Math.cos(th)];
    const cam = hipR[0];
    const P = ([x, y]) => { const X = (x - cam) * Math.cos(g) + y * Math.sin(g), Y = -(x - cam) * Math.sin(g) + y * Math.cos(g); return [CW / 2 + X * S, CH - 70 - Y * S]; };
    // La rampa, amb ratlles per veure que avança.
    cx.fillStyle = fosc ? '#8a6a46' : '#e6cfa8'; const a = P([cam - 5, 0]), b = P([cam + 5, 0]);
    cx.beginPath(); cx.moveTo(a[0], a[1]); cx.lineTo(b[0], b[1]); cx.lineTo(b[0], CH); cx.lineTo(a[0], CH); cx.closePath(); cx.fill();
    cx.strokeStyle = fosc ? '#6b5236' : '#c9ad80'; cx.lineWidth = 1;
    for (let k = Math.floor(cam - 5); k <= cam + 5; k += 0.5) { const p = P([k, 0]), q = P([k, -0.15]); cx.beginPath(); cx.moveTo(p[0], p[1]); cx.lineTo(q[0], q[1]); cx.stroke(); }
    const hip = P(hipR), peuS = P([E.peu, 0]), peuL = P([hipR[0] + Math.sin(th - ph), hipR[1] - Math.cos(th - ph)]);
    // Dues parelles de potes (davant i darrere): cada parella fa d'una cama del model.
    const D = 0.3 * S;
    const cama = (p, col) => { cx.strokeStyle = col; cx.lineWidth = 12; cx.lineCap = 'round'; for (const d of [-D, D]) { cx.beginPath(); cx.moveTo(hip[0] + d, hip[1]); cx.lineTo(p[0] + d, p[1]); cx.stroke(); } };
    cama(peuL, fosc ? '#9c7a52' : '#c8a676');
    // El cos: un disc de fusta amb l'orella, l'ull i la trompa (rodó com el de fusta).
    const ang = -g, R = 0.62 * S, C = [hip[0], hip[1] - R * 0.35];
    cx.save(); cx.translate(C[0], C[1]); cx.rotate(ang);
    cx.fillStyle = fosc ? '#d8bb8e' : '#e9d2a8'; cx.strokeStyle = fosc ? '#a98a5c' : '#c6a673'; cx.lineWidth = 2;
    cx.beginPath(); cx.arc(0, 0, R, 0, 2 * Math.PI); cx.fill(); cx.stroke();
    cx.fillStyle = fosc ? '#6e4b30' : '#7a5236'; cx.beginPath(); cx.ellipse(R * 0.12, -R * 0.1, R * 0.28, R * 0.5, 0.35, 0, 2 * Math.PI); cx.fill();
    cx.fillStyle = fosc ? '#d8bb8e' : '#e9d2a8'; cx.beginPath(); cx.moveTo(R * 0.72, R * 0.1); cx.quadraticCurveTo(R * 1.05, R * 0.35, R * 0.92, R * 1.05); cx.lineTo(R * 0.78, R * 1.02); cx.quadraticCurveTo(R * 0.82, R * 0.5, R * 0.62, R * 0.42); cx.closePath(); cx.fill(); cx.stroke();
    cx.fillStyle = '#222'; cx.beginPath(); cx.arc(R * 0.68, -R * 0.05, 3, 0, 2 * Math.PI); cx.fill();
    cx.strokeStyle = fosc ? '#bba27a' : '#b39466'; cx.lineWidth = 2; cx.beginPath(); cx.moveTo(-R * 0.98, 0); cx.quadraticCurveTo(-R * 1.2, R * 0.2, -R * 1.15, R * 0.45); cx.stroke();
    cx.restore();
    cama(peuS, fosc ? '#c7a679' : '#dcbb8a');
    cx.fillStyle = fosc ? '#ddd' : '#555'; cx.font = '14px system-ui, sans-serif'; cx.textAlign = 'left';
    cx.fillText(`${TX.pend}: ${f(g * 180 / Math.PI, 2)}° (${f(Math.tan(g) * 100, 2)} %)`, 16, 24);
  }
  function grafica() {
    const fosc = document.documentElement.dataset.theme === 'dark';
    gx.clearRect(0, 0, GW, GH);
    const ml = 56, mr = 12, mt = 26, mb = 30, W = GW - ml - mr, Hh = GH - mt - mb;
    gx.font = '13px system-ui, sans-serif'; gx.strokeStyle = fosc ? '#555' : '#ddd'; gx.fillStyle = fosc ? '#bbb' : '#666'; gx.lineWidth = 1;
    const Y = a => mt + Hh - (a - 0.1) / 0.18 * Hh;
    gx.beginPath(); for (const a of [0.1, 0.15, 0.2, 0.25]) { gx.moveTo(ml, Y(a)); gx.lineTo(ml + W, Y(a)); } gx.stroke();
    gx.textAlign = 'right'; for (const a of [0.1, 0.15, 0.2, 0.25]) gx.fillText(f(2 * a * 180 / Math.PI, 0) + '°', ml - 6, Y(a) + 4);
    gx.textAlign = 'left';
    if (E.mode === 'diag') {
      gx.fillText(TX.diag, ml, 16);
      const X = g => ml + g / 0.02 * W;
      gx.textAlign = 'center'; for (const g of [0, 0.005, 0.01, 0.015, 0.02]) gx.fillText(f(g * 180 / Math.PI, 2) + '°', X(g), GH - 10);
      if (!E.diag) { gx.fillText(TX.calc, ml + W / 2, mt + Hh / 2); return; }
      gx.fillStyle = fosc ? '#8fb3ff' : '#2a5bd7';
      for (const [g, a] of E.diag) gx.fillRect(X(g) - 0.8, Y(a) - 0.8, 1.6, 1.6);
      gx.strokeStyle = '#e76f51'; gx.lineWidth = 2; gx.beginPath(); gx.moveTo(X(E.g), mt); gx.lineTo(X(E.g), mt + Hh); gx.stroke();
      return;
    }
    gx.fillText(TX.ang, ml, 16);
    const h = E.hist.slice(-40), X = i => ml + (i + 0.5) / 40 * W;
    gx.fillStyle = fosc ? '#8fb3ff' : '#2a5bd7';
    h.forEach((a, i) => { gx.beginPath(); gx.arc(X(i), Y(a), 4, 0, 2 * Math.PI); gx.fill(); });
    gx.fillStyle = fosc ? '#bbb' : '#666'; gx.textAlign = 'center'; gx.fillText(TX.pas, ml + W / 2, GH - 10);
  }
  function estat() {
    const h = E.hist.slice(-12);
    let m = '';
    if (E.cau) m = E.g < 0.0005 ? TX.pla : TX.cau;
    else if (h.length >= 12) {
      const dif = k => h.slice(k).every((a, i) => Math.abs(a - h[i]) < 2e-3);
      m = dif(1) ? TX.igual : dif(2) ? TX.dos : TX.caos;
    }
    $('#el-msg').textContent = m;
    // A escala del joguet: cama de 6 cm, unitat de temps √(l/g) ≈ 0,078 s.
    const v = E.t > 0 ? E.peu * 6 / (E.t * Math.sqrt(0.06 / 9.81)) : 0;
    $('#el-dades').innerHTML = `<div><dt>${TX.passos}</dt><dd>${E.n}</dd></div><div><dt>${TX.llarg}</dt><dd>${E.hist.length ? f(2 * E.hist[E.hist.length - 1] * 180 / Math.PI, 1) + '°' : '–'}<span>${L === 'en' ? 'between legs' : L === 'ca' ? 'entre cames' : 'entre piernas'}</span></dd></div><div><dt>${TX.vel}</dt><dd>${f(v, 1)}<span>cm/s</span></dd></div>`;
  }
  function diagrama() {
    E.mode = 'diag'; E.diag = null; grafica();
    setTimeout(() => {
      const pts = []; let s = null;
      for (let g = 0.0005; g <= 0.0195; g += 0.0001) {
        const r = passos(g, 160, s && s.slice()); if (!r.s) { s = null; continue; }
        s = r.s; r.out.slice(-48).forEach(a => pts.push([g, a]));
      }
      E.diag = pts;
    }, 30);
  }
  let darrer = null, corre = true;
  (function bucle(ara) {
    if (!document.hidden && corre && !E.cau) {
      const dt = darrer ? Math.min(0.05, (ara - darrer) / 1000) : 0.016, n = Math.max(1, Math.round(dt * 14 / 0.01));
      for (let i = 0; i < n; i++) {
        const prev = E.s, r = avança(E.s, E.g, 0.01);
        if (r.pas) { E.peu += -2 * Math.sin(r.th); E.n++; E.hist.push(-r.th); }
        E.s = r.s; E.t += 0.01;
        if (caigut(E.s) || (E.s[0] > 0 && E.s[1] > 0 && prev[1] <= 0)) { E.cau = true; break; }
      }
      estat();
    }
    darrer = ara; dibuixa(); grafica();
    requestAnimationFrame(bucle);
  })();
  $('#el-g').addEventListener('input', () => { E.g = gam(); $('#el-g-val').textContent = f(E.g * 180 / Math.PI, 2) + '°'; });
  $('#el-solta').addEventListener('click', () => { const m = E.mode, d = E.diag; solta(); E.mode = m; E.diag = d; estat(); });
  $('#el-empeny').addEventListener('click', () => { if (!E.cau) E.s = [E.s[0], E.s[1] * 1.12, E.s[2], E.s[3]]; });
  $('#el-diag').addEventListener('click', () => { if (E.mode === 'diag') E.mode = 'graf'; else if (E.diag) E.mode = 'diag'; else diagrama(); });
  $('#el-g-val').textContent = f(gam() * 180 / Math.PI, 2) + '°';
  estat();
})();
