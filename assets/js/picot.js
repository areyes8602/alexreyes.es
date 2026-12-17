// ─── EL PIOT (el picot que baixa per la barra), al racó «Jocs i curiositats»
// (/docencia/juegos/pajaro-carpintero/). Un picot unit amb una molla a un anell que
// envolta una barra amb una mica de joc. Quan el picot es balanceja prou, l'anell
// s'inclina i s'encalla; quan torna a passar pel mig, l'anell queda lliure i cau un
// tros. A cada encallada, part de l'energia de la caiguda passa al balanceig: és una
// oscil·lació autoexcitada (enganxa i rellisca). Model simplificat per fases.
(function () {
  'use strict';
  const L = (typeof document !== 'undefined' && document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { pic: 'Picotazos', ritme: 'Picotazos por segundo', vel: 'Velocidad de bajada', t: 'Tiempo', alt: 'altura (cm)', ang: 'balanceo',
      baixa: 'Baja picoteando.', avall: 'Ha llegado abajo. Súbelo otra vez.', encallat: 'Se ha quedado atascado: con tan poca holgura el anillo no se suelta.',
      rellisca: 'Con tanta holgura casi no se frena: baja resbalando.', quiet: 'Súbelo y dale un empujoncito.' },
    ca: { pic: 'Cops de bec', ritme: 'Cops de bec per segon', vel: 'Velocitat de baixada', t: 'Temps', alt: 'alçada (cm)', ang: 'balanceig',
      baixa: 'Baixa picant.', avall: 'Ha arribat a baix. Torna\'l a pujar.', encallat: 'S\'ha quedat encallat: amb tan poc joc l\'anell no es deixa anar.',
      rellisca: 'Amb tant de joc gairebé no es frena: baixa relliscant.', quiet: 'Puja\'l i dona-li una empenteta.' },
    en: { pic: 'Pecks', ritme: 'Pecks per second', vel: 'Speed down the pole', t: 'Time', alt: 'height (cm)', ang: 'rocking',
      baixa: 'It pecks its way down.', avall: 'It has reached the bottom. Lift it up again.', encallat: 'It has jammed: with so little play the sleeve never comes loose.',
      rellisca: 'With so much play it hardly brakes: it slides down.', quiet: 'Lift it up and give it a little push.' },
  };
  const TX = TT[L] || TT.es;

  // ── El model. z: alçada de l'anell (m); th: angle del picot respecte de l'anell (rad,
  // positiu = el cap cap a la barra); w = th'. L'anell està encallat (lock) quan |th| ≥ thj
  // (el joc del forat); si no, cau amb una mica de fregament. El bec toca la barra a th = thb.
  const ALT = 0.40;
  function nou(par) { return { z: ALT, vz: 0, th: 0.25, w: 0, lock: true, t: 0, picades: 0, ultima: 0, par }; }
  function pas(E, dt) {
    const p = E.par, W2 = (2 * Math.PI * p.f) ** 2;
    let ev = null;
    if (E.z <= 0) { E.z = 0; E.vz = 0; E.lock = true; }
    E.w += (-W2 * E.th - p.gam * E.w) * dt; E.th += E.w * dt;
    if (E.th >= p.thb && E.w > 0) { E.th = p.thb; E.w = -p.e * E.w; E.picades++; E.ultima = E.t; ev = 'pic'; }
    if (Math.abs(E.th) < p.thj && E.z > 0) {
      E.lock = false; E.vz -= 9.81 * p.g * dt; E.z += E.vz * dt;
    } else if (!E.lock) {
      // L'anell s'encalla de cop: el picot rep una empenta en el sentit en què ja es movia.
      E.lock = true; E.w += p.kap * (-E.vz) * Math.sign(E.w); E.vz = 0;
    }
    E.t += dt; return ev;
  }
  if (typeof module !== 'undefined') { module.exports = { nou, pas }; return; }

  const arrel = document.getElementById('picot');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#pk-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 460;
  const gv = $('#pk-gr'), gx = gv.getContext('2d'); const GW = gv.width = 900, GH = gv.height = 220;
  const par = () => ({ f: +$('#pk-molla').value, gam: 3, e: 0.6, thb: 0.32, thj: 0.02 * +$('#pk-joc').value, kap: 35, g: 1 });
  let E = nou(par()), hist = [], corrent = false, so = null;

  function toc() {
    if (!$('#pk-so').checked) return;
    try {
      so = so || new (window.AudioContext || window.webkitAudioContext)();
      const o = so.createOscillator(), g = so.createGain(), t = so.currentTime;
      o.type = 'triangle'; o.frequency.setValueAtTime(1400, t); o.frequency.exponentialRampToValueAtTime(500, t + 0.03);
      g.gain.setValueAtTime(0.25, t); g.gain.exponentialRampToValueAtTime(0.001, t + 0.05);
      o.connect(g).connect(so.destination); o.start(t); o.stop(t + 0.06);
    } catch (e) { /* sense so */ }
  }

  // ── El dibuix: la barra, la base, l'anell i el picot (girat th al voltant de la molla).
  const PX = 450, Y0 = 400, Y1 = 40, YZ = z => Y0 - 20 - z / ALT * (Y0 - Y1 - 60);
  function dibuixa() {
    const fosc = document.documentElement.dataset.theme === 'dark';
    cx.clearRect(0, 0, CW, CH);
    // Base de fusta i pom de dalt.
    cx.fillStyle = fosc ? '#b08a5e' : '#d9b98c';
    cx.beginPath(); cx.ellipse(PX, Y0 + 14, 70, 16, 0, 0, 2 * Math.PI); cx.fill();
    cx.fillRect(PX - 70, Y0 - 6, 140, 20);
    cx.fillStyle = fosc ? '#c9a678' : '#e8cfa6'; cx.beginPath(); cx.ellipse(PX, Y0 - 6, 70, 16, 0, 0, 2 * Math.PI); cx.fill();
    cx.strokeStyle = fosc ? '#bbb' : '#666'; cx.lineWidth = 3; cx.beginPath(); cx.moveTo(PX, Y0 - 6); cx.lineTo(PX, Y1 + 20); cx.stroke();
    cx.fillStyle = '#1f6f78'; cx.beginPath(); cx.arc(PX, Y1 + 8, 12, 0, 2 * Math.PI); cx.fill(); cx.beginPath(); cx.arc(PX, Y1 + 24, 9, 0, 2 * Math.PI); cx.fill();
    // L'anell, una mica inclinat quan està encallat.
    const y = YZ(E.z), inc = E.lock ? Math.sign(E.th || 1) * 0.12 : 0;
    cx.save(); cx.translate(PX, y); cx.rotate(inc);
    cx.fillStyle = '#e9d84a'; cx.strokeStyle = '#a99a1a'; cx.lineWidth = 1.5;
    cx.fillRect(-13, -12, 26, 24); cx.strokeRect(-13, -12, 26, 24);
    cx.restore();
    // La molla, de l'anell al picot.
    const hx = PX - 55, hy = y;
    cx.strokeStyle = fosc ? '#ccc' : '#555'; cx.lineWidth = 1.6; cx.beginPath(); cx.moveTo(PX - 13, y);
    for (let i = 1; i <= 9; i++) cx.lineTo(PX - 13 - i * 4, y + (i % 2 ? -4 : 4));
    cx.lineTo(hx, hy); cx.stroke();
    // El picot (coordenades locals: x cap a la barra, y amunt).
    cx.save(); cx.translate(hx, hy); cx.rotate(E.th); cx.scale(1.4, 1.4);
    const P = (x, yy) => [x, -yy];
    cx.fillStyle = '#16161a';
    cx.beginPath(); cx.ellipse(...P(-16, -16), 17, 34, -0.35, 0, 2 * Math.PI); cx.fill();
    cx.beginPath(); cx.arc(...P(-10, 24), 15, 0, 2 * Math.PI); cx.fill();
    cx.fillStyle = '#f2e14b'; cx.beginPath(); cx.moveTo(...P(-2, 31)); cx.lineTo(...P(30, 34)); cx.lineTo(...P(-1, 20)); cx.closePath(); cx.fill();
    cx.fillStyle = '#fff'; cx.beginPath(); cx.arc(...P(-7, 29), 3, 0, 2 * Math.PI); cx.fill();
    cx.fillStyle = '#16161a'; cx.beginPath(); cx.arc(...P(-6.5, 29), 1.3, 0, 2 * Math.PI); cx.fill();
    cx.restore();
    // Un esclat petit al bec just després de picar.
    if (E.t - E.ultima < 0.04 && E.picades) {
      cx.strokeStyle = '#e76f51'; cx.lineWidth = 2; cx.beginPath();
      const bx = PX + 4, by = y - 47.6 * Math.cos(E.th) + 42 * Math.sin(E.th);
      for (const a of [-0.6, 0, 0.6]) { cx.moveTo(bx, by); cx.lineTo(bx + 14 * Math.cos(a), by + 14 * Math.sin(a)); }
      cx.stroke();
    }
    // Regle de l'alçada.
    cx.fillStyle = fosc ? '#bbb' : '#666'; cx.font = '13px system-ui, sans-serif'; cx.textAlign = 'right';
    cx.strokeStyle = fosc ? '#555' : '#ccc'; cx.lineWidth = 1;
    for (let c = 0; c <= 40; c += 10) { const yy = YZ(c / 100); cx.beginPath(); cx.moveTo(PX + 60, yy); cx.lineTo(PX + 72, yy); cx.stroke(); cx.textAlign = 'left'; cx.fillText(c + ' cm', PX + 78, yy + 4); }
  }

  const TMAX = 8;
  function grafica() {
    const fosc = document.documentElement.dataset.theme === 'dark';
    gx.clearRect(0, 0, GW, GH);
    const ml = 50, mr = 12, mt = 12, mb = 26, W = GW - ml - mr, H = GH - mt - mb;
    const t0 = Math.max(0, E.t - TMAX), X = t => ml + (t - t0) / TMAX * W;
    const Yz = z => mt + H * 0.55 - z / ALT * H * 0.55, Ya = a => mt + H * 0.8 - a / 0.45 * H * 0.2;
    gx.strokeStyle = fosc ? '#555' : '#ddd'; gx.lineWidth = 1; gx.font = '13px system-ui, sans-serif'; gx.fillStyle = fosc ? '#bbb' : '#666';
    gx.beginPath(); for (const z of [0, 0.2, 0.4]) { gx.moveTo(ml, Yz(z)); gx.lineTo(ml + W, Yz(z)); } gx.stroke();
    gx.textAlign = 'right'; for (const z of [0, 20, 40]) gx.fillText(z, ml - 6, Yz(z / 100) + 4);
    gx.textAlign = 'center'; for (let t = Math.ceil(t0); t <= t0 + TMAX; t++) gx.fillText(t + ' s', X(t), GH - 8);
    const linia = (k, col, f) => { gx.strokeStyle = col; gx.lineWidth = 2; gx.beginPath(); let ini = false; for (const h of hist) { if (h[0] < t0) continue; const p = [X(h[0]), f(h[k])]; ini ? gx.lineTo(...p) : gx.moveTo(...p); ini = true; } gx.stroke(); };
    linia(2, fosc ? '#f0b45a' : '#d08a1a', Ya);
    linia(1, fosc ? '#8fb3ff' : '#2a5bd7', Yz);
    gx.textAlign = 'left';
    gx.fillStyle = fosc ? '#8fb3ff' : '#2a5bd7'; gx.fillText(TX.alt, ml + 8, mt + 14);
    gx.fillStyle = fosc ? '#f0b45a' : '#d08a1a'; gx.fillText(TX.ang, ml + 8, mt + H * 0.6 + 4);
  }
  const f = (x, d) => x.toLocaleString(LOC, { maximumFractionDigits: d, minimumFractionDigits: d });
  function dades() {
    const rec = hist.filter(h => h[0] > E.t - 3), dur = rec.length ? E.t - rec[0][0] : 0;
    const ritme = dur > 0.5 ? (E.picades - rec[0][3]) / dur : 0, vel = dur > 0.5 ? (rec[0][1] - E.z) / dur * 100 : 0;
    $('#pk-dades').innerHTML = `<div><dt>${TX.pic}</dt><dd>${E.picades}</dd></div><div><dt>${TX.ritme}</dt><dd>${f(ritme, 1)}</dd></div><div><dt>${TX.vel}</dt><dd>${f(vel, 1)}<span>cm/s</span></dd></div><div><dt>${TX.t}</dt><dd>${f(E.t, 1)}<span>s</span></dd></div>`;
    let m = TX.baixa;
    if (!corrent && E.t === 0) m = TX.quiet;
    else if (E.z <= 0) m = TX.avall;
    else if (E.t > 1.5 && E.t - E.ultima > 1.5 && E.lock) m = TX.encallat;
    else if (E.t > 1.5 && E.t - E.ultima > 1.5) m = TX.rellisca;
    $('#pk-msg').textContent = m;
  }
  let darrer = null;
  (function bucle(ara) {
    if (!document.hidden && corrent) {
      const dtr = darrer ? Math.min(0.05, (ara - darrer) / 1000) : 0.016;
      const n = Math.round(dtr / 1e-4);
      for (let i = 0; i < n; i++) { if (pas(E, 1e-4) === 'pic') toc(); if (i % 40 === 0) hist.push([E.t, E.z, E.th, E.picades]); }
      while (hist.length && hist[0][0] < E.t - TMAX - 1) hist.shift();
      if (E.z <= 0 && Math.abs(E.w) < 0.05) corrent = false;
    }
    darrer = ara; dibuixa(); grafica(); dades();
    requestAnimationFrame(bucle);
  })();
  $('#pk-puja').addEventListener('click', () => { E = nou(par()); hist = []; corrent = true; });
  $('#pk-pausa').addEventListener('click', () => { if (E.z > 0) corrent = !corrent; });
  for (const id of ['#pk-joc', '#pk-molla']) $(id).addEventListener('input', () => { E.par = par(); etiq(); });
  function etiq() { $('#pk-joc-val').textContent = $('#pk-joc').value; $('#pk-molla-val').textContent = $('#pk-molla').value + ' Hz'; }
  etiq();
})();
