// ─── FALSOS POSITIUS (teorema de Bayes), al racó «Jocs i curiositats» (/docencia/juegos/falsos-positivos/).
// Mil persones, una prova que s'equivoca poc i una malaltia rara: la majoria dels positius
// són falsos. Es pot repetir la prova als positius i veure com puja la confiança.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { mp: 'Enfermos con positivo', mn: 'Enfermos con negativo', sp: 'Sanos con positivo', sn: 'Sanos con negativo', pos: 'Dan positivo', vpp: 'Enfermos entre los positivos',
      msg: (p, m, v) => `De las ${p.toLocaleString(LOC)} personas que dan positivo, ${m.toLocaleString(LOC)} están enfermas de verdad: ${v}.`, cap: 'Nadie da positivo.', ronda: r => r > 1 ? `Prueba repetida ${r - 1} ${r === 2 ? 'vez' : 'veces'} a los que dieron positivo.` : '' },
    ca: { mp: 'Malalts amb positiu', mn: 'Malalts amb negatiu', sp: 'Sans amb positiu', sn: 'Sans amb negatiu', pos: 'Donen positiu', vpp: 'Malalts entre els positius',
      msg: (p, m, v) => `De les ${p.toLocaleString(LOC)} persones que donen positiu, ${m.toLocaleString(LOC)} estan malaltes de debò: ${v}.`, cap: 'Ningú no dona positiu.', ronda: r => r > 1 ? `Prova repetida ${r - 1} ${r === 2 ? 'vegada' : 'vegades'} als que van donar positiu.` : '' },
    en: { mp: 'Ill, tested positive', mn: 'Ill, tested negative', sp: 'Healthy, tested positive', sn: 'Healthy, tested negative', pos: 'Test positive', vpp: 'Ill among the positives',
      msg: (p, m, v) => `Of the ${p.toLocaleString(LOC)} people who test positive, ${m.toLocaleString(LOC)} are really ill: ${v}.`, cap: 'Nobody tests positive.', ronda: r => r > 1 ? `Test repeated ${r - 1} ${r === 2 ? 'time' : 'times'} on those who tested positive.` : '' },
  };
  const TX = TT[L] || TT.es;
  // Valor predictiu positiu: P(malalt | positiu).
  const vpp = (p, s, e) => (p * s) / (p * s + (1 - p) * (1 - e));
  // Recompte esperat en una població de N.
  function recompte(N, p, s, e) {
    const m = Math.round(N * p), mp = Math.round(m * s), sp = Math.round((N - m) * (1 - e));
    return { m, mp, mn: m - mp, sp, sn: N - m - sp };
  }
  if (typeof module !== 'undefined') { module.exports = { vpp, recompte }; return; }

  const arrel = document.getElementById('bayes');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#by-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 380;
  const PREV = [0.001, 0.002, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.3, 0.5];
  const E = { pi: 3, s: 90, e: 95, r: 1, nomesPos: false };
  const dk = () => document.documentElement.dataset.theme === 'dark';
  const pc = (x, d = 1) => (100 * x).toLocaleString(LOC, { maximumFractionDigits: d }) + ' %';
  const COL = { mp: '#d62828', mn: '#f4a3a3', sp: '#f4a261', sn: null };
  function prevActual() { let p = PREV[E.pi]; for (let i = 1; i < E.r; i++) p = vpp(p, E.s / 100, E.e / 100); return p; }
  function pinta() {
    const N = 1000, p = prevActual(), s = E.s / 100, e = E.e / 100, c = recompte(N, p, s, e);
    // Ordre: malalts positius, malalts negatius, sans positius, sans negatius.
    const tipus = [].concat(Array(c.mp).fill('mp'), Array(c.mn).fill('mn'), Array(c.sp).fill('sp'), Array(c.sn).fill('sn'));
    cx.clearRect(0, 0, CW, CH);
    const COLS = 50, ROWS = 20, G = Math.min((CW - 20) / COLS, (CH - 20) / ROWS), X0 = (CW - G * COLS) / 2, Y0 = (CH - G * ROWS) / 2, rr = G * 0.36;
    const gris = dk() ? '#4a4a4a' : '#d4d4d4';
    tipus.forEach((t, i) => {
      const x = X0 + (i % COLS + 0.5) * G, y = Y0 + (Math.floor(i / COLS) + 0.5) * G, pos = t === 'mp' || t === 'sp';
      cx.globalAlpha = E.nomesPos && !pos ? 0.15 : 1;
      cx.beginPath(); cx.arc(x, y, rr, 0, 2 * Math.PI);
      if (t === 'sn') { cx.fillStyle = gris; cx.fill(); }
      else if (t === 'mn') { cx.strokeStyle = COL.mp; cx.lineWidth = 2; cx.stroke(); }
      else { cx.fillStyle = COL[t]; cx.fill(); }
    });
    cx.globalAlpha = 1;
    const P = c.mp + c.sp, v = P ? c.mp / P : 0;
    const ll = (col, t, n, cerc) => `<div><dt><span class="by-l${cerc ? ' by-o' : ''}" style="${cerc ? 'border-color' : 'background'}:${col}"></span>${t}</dt><dd>${n.toLocaleString(LOC)}</dd></div>`;
    $('#by-dades').innerHTML = ll(COL.mp, TX.mp, c.mp) + ll(COL.mp, TX.mn, c.mn, true) + ll(COL.sp, TX.sp, c.sp) + ll(gris, TX.sn, c.sn) +
      `<div><dt>${TX.vpp}</dt><dd>${P ? pc(v, 0) : '—'} <span>Bayes: ${pc(vpp(p, s, e), 1)}</span></dd></div>`;
    $('#by-msg').textContent = (P ? TX.msg(P, c.mp, pc(v, 0)) : TX.cap) + (E.r > 1 ? ' ' + TX.ronda(E.r) : '');
    $('#by-p-val').textContent = pc(PREV[E.pi], 1); $('#by-s-val').textContent = E.s + ' %'; $('#by-e-val').textContent = pc(E.e / 100, 1);
    $('#by-repeteix').disabled = E.r >= 4 || !P;
  }
  const nou = () => { E.r = 1; pinta(); };
  $('#by-p').addEventListener('input', () => { E.pi = +$('#by-p').value; nou(); });
  $('#by-s').addEventListener('input', () => { E.s = +$('#by-s').value; nou(); });
  $('#by-e').addEventListener('input', () => { E.e = +$('#by-e').value / 10; nou(); });
  $('#by-repeteix').addEventListener('click', () => { E.r++; pinta(); });
  $('#by-torna').addEventListener('click', nou);
  $('#by-pos').addEventListener('change', () => { E.nomesPos = $('#by-pos').checked; pinta(); });
  new MutationObserver(pinta).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  pinta();
})();
