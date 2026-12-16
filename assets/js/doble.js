// ─── EL PÈNDOL DOBLE, al racó «Jocs i curiositats» (/docencia/juegos/pendulo-doble/).
// Dos pèndols dobles que comencen gairebé igual (una diferència de mil·lèsimes de grau) i
// que al cap de pocs segons es mouen de manera completament diferent: caos determinista.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { t: 'Tiempo', dif: 'Diferencia al empezar', sep: 'Separación ahora', ini: 'Arrastra la bola de abajo para elegir dónde empieza y pulsa «Soltar».', igual: 'Los dos péndulos van juntos… de momento.', sep2: 'Ya no se parecen en nada: una diferencia minúscula al principio se ha hecho enorme.', petit: 'Con ángulos pequeños casi no hay caos: los dos siguen juntos mucho rato.', solta: 'Soltar', atura: 'Parar' },
    ca: { t: 'Temps', dif: 'Diferència en començar', sep: 'Separació ara', ini: 'Arrossega la bola de baix per triar on comença i prem «Deixa anar».', igual: 'Els dos pèndols van junts… de moment.', sep2: 'Ja no s\'assemblen gens: una diferència minúscula al principi s\'ha fet enorme.', petit: 'Amb angles petits gairebé no hi ha caos: tots dos segueixen junts molta estona.', solta: 'Deixa anar', atura: 'Atura' },
    en: { t: 'Time', dif: 'Difference at the start', sep: 'Separation now', ini: 'Drag the lower bob to choose where it starts and press “Release”.', igual: 'The two pendulums move together… for now.', sep2: 'They look nothing alike now: a tiny difference at the start has become huge.', petit: 'With small angles there is hardly any chaos: they stay together for a long time.', solta: 'Release', atura: 'Stop' },
  };
  const TX = TT[L] || TT.es;
  const G = 9.81, L1 = 1, L2 = 1, M1 = 1, M2 = 1;
  // Equacions del pèndol doble (masses i longituds iguals): estat [a1, a2, w1, w2].
  function deriv([a1, a2, w1, w2]) {
    const d = a1 - a2, den = 2 * M1 + M2 - M2 * Math.cos(2 * d);
    const dw1 = (-G * (2 * M1 + M2) * Math.sin(a1) - M2 * G * Math.sin(a1 - 2 * a2) - 2 * Math.sin(d) * M2 * (w2 * w2 * L2 + w1 * w1 * L1 * Math.cos(d))) / (L1 * den);
    const dw2 = (2 * Math.sin(d) * (w1 * w1 * L1 * (M1 + M2) + G * (M1 + M2) * Math.cos(a1) + w2 * w2 * L2 * M2 * Math.cos(d))) / (L2 * den);
    return [w1, w2, dw1, dw2];
  }
  function rk4(s, h) {
    const k1 = deriv(s), k2 = deriv(s.map((x, i) => x + h / 2 * k1[i])), k3 = deriv(s.map((x, i) => x + h / 2 * k2[i])), k4 = deriv(s.map((x, i) => x + h * k3[i]));
    return s.map((x, i) => x + h / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]));
  }
  const energia = ([a1, a2, w1, w2]) => 0.5 * (M1 + M2) * L1 * L1 * w1 * w1 + 0.5 * M2 * L2 * L2 * w2 * w2 + M2 * L1 * L2 * w1 * w2 * Math.cos(a1 - a2) - (M1 + M2) * G * L1 * Math.cos(a1) - M2 * G * L2 * Math.cos(a2);
  if (typeof module !== 'undefined') { module.exports = { rk4, energia }; return; }

  const arrel = document.getElementById('doble');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#pd2-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 560;
  const X0 = CW / 2, Y0 = 250, S = 140;
  const E = { a1: 2.2, a2: 2.6, eps: 0.001, P: null, t: 0, rel: null, rastre: [[], []], arr: false };
  const COL = ['#e76f51', '#2a9d8f'];
  const dk = () => document.documentElement.dataset.theme === 'dark';
  const pos = s => { const x1 = X0 + S * Math.sin(s[0]), y1 = Y0 + S * Math.cos(s[0]); return [x1, y1, x1 + S * Math.sin(s[1]), y1 + S * Math.cos(s[1])]; };
  function reinicia() { para(); E.P = [[E.a1, E.a2, 0, 0], [E.a1, E.a2 + E.eps * Math.PI / 180, 0, 0]]; E.t = 0; E.rastre = [[], []]; pinta(); }
  function pinta() {
    cx.clearRect(0, 0, CW, CH);
    E.rastre.forEach((r, k) => { cx.strokeStyle = COL[k]; cx.globalAlpha = 0.35; cx.lineWidth = 1.5; cx.beginPath(); r.forEach((p, i) => cx[i ? 'lineTo' : 'moveTo'](p[0], p[1])); cx.stroke(); });
    cx.globalAlpha = 1;
    E.P.forEach((s, k) => {
      const [x1, y1, x2, y2] = pos(s);
      cx.strokeStyle = dk() ? '#ddd' : '#333'; cx.lineWidth = 2.5; cx.globalAlpha = k ? 0.8 : 1; cx.beginPath(); cx.moveTo(X0, Y0); cx.lineTo(x1, y1); cx.lineTo(x2, y2); cx.stroke();
      cx.fillStyle = COL[k]; for (const [x, y] of [[x1, y1], [x2, y2]]) { cx.beginPath(); cx.arc(x, y, 11, 0, 2 * Math.PI); cx.fill(); }
    });
    cx.globalAlpha = 1; cx.fillStyle = dk() ? '#ddd' : '#333'; cx.beginPath(); cx.arc(X0, Y0, 5, 0, 2 * Math.PI); cx.fill();
    const [, , ax, ay] = pos(E.P[0]), [, , bx, by] = pos(E.P[1]), d = Math.hypot(ax - bx, ay - by) / S;
    const f = (x, k) => x.toLocaleString(LOC, { maximumFractionDigits: k, minimumFractionDigits: k });
    $('#pd2-dades').innerHTML = `<div><dt>${TX.t}</dt><dd>${f(E.t, 1)} s</dd></div><div><dt>${TX.dif}</dt><dd>${f(E.eps, 3)}°</dd></div><div><dt>${TX.sep}</dt><dd>${f(d, 2)} m</dd></div>`;
    const m = $('#pd2-msg'), gran = Math.abs(E.a1) > 1 || Math.abs(E.a2) > 1;
    m.textContent = !E.t ? TX.ini : d > 0.5 ? TX.sep2 : gran ? TX.igual : TX.petit;
    $('#pd2-solta').textContent = E.rel ? TX.atura : TX.solta;
  }
  function para() { clearInterval(E.rel); E.rel = null; }
  function pas() {
    for (let i = 0; i < 8; i++) { E.P = E.P.map(s => rk4(s, 0.0025)); }
    E.t += 0.02;
    E.P.forEach((s, k) => { const p = pos(s); E.rastre[k].push([p[2], p[3]]); if (E.rastre[k].length > 400) E.rastre[k].shift(); });
    pinta();
  }
  $('#pd2-solta').addEventListener('click', () => { if (E.rel) { para(); pinta(); return; } E.rel = setInterval(pas, 20); pinta(); });
  $('#pd2-reinicia').addEventListener('click', reinicia);
  arrel.querySelectorAll('button[data-e]').forEach(b => b.addEventListener('click', () => { E.eps = +b.dataset.e; arrel.querySelectorAll('button[data-e]').forEach(x => { const on = x === b; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); }); reinicia(); }));
  const punt = ev => { const r = cv.getBoundingClientRect(); return [(ev.clientX - r.left) * CW / r.width, (ev.clientY - r.top) * CH / r.height]; };
  cv.addEventListener('pointerdown', ev => { const p = punt(ev), [, , x2, y2] = pos(E.P[0]); if (Math.hypot(p[0] - x2, p[1] - y2) < 40) { E.arr = true; para(); cv.setPointerCapture(ev.pointerId); } });
  cv.addEventListener('pointermove', ev => {
    if (!E.arr) return;
    // Cinemàtica inversa: les dues barres arriben al punt (si cal, s'escurça fins on arriben).
    let [x, y] = punt(ev); x -= X0; y -= Y0; let r = Math.hypot(x, y); if (r > 2 * S - 1) { x *= (2 * S - 1) / r; y *= (2 * S - 1) / r; r = 2 * S - 1; }
    const fi = Math.atan2(x, y), al = Math.acos(r / (2 * S));
    E.a1 = fi + al; E.a2 = fi - al; E.P = [[E.a1, E.a2, 0, 0], [E.a1, E.a2 + E.eps * Math.PI / 180, 0, 0]]; E.t = 0; E.rastre = [[], []]; pinta();
  });
  cv.addEventListener('pointerup', () => { E.arr = false; });
  new MutationObserver(pinta).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  arrel.querySelector('button[data-e="0.001"]').classList.add('on');
  reinicia();
})();
