// ─── LA CONJECTURA DE COLLATZ, al racó «Jocs i curiositats» (/docencia/juegos/collatz/).
// Si n és parell, n/2; si és senar, 3n + 1. Es dibuixa la trajectòria d'un
// nombre (el temps de vol i l'altura màxima) i, a més, el temps de vol de tots
// els nombres fins a N, amb els rècords. Es calcula amb BigInt perquè les
// altures se n'anirien de Number. L'idioma surt de <html lang>.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { mal: 'Escribe un número natural entre 1 y 10¹⁵.', cami: (n, p) => `${n} llega a 1 en ${p} pasos.`, recs: 'Récords de tiempo de vuelo', num: 'número', pasos: 'pasos', mes: n => `y ${n} más…`, eix: 'paso' },
    ca: { mal: 'Escriu un nombre natural entre 1 i 10¹⁵.', cami: (n, p) => `${n} arriba a 1 en ${p} passos.`, recs: 'Rècords de temps de vol', num: 'nombre', pasos: 'passos', mes: n => `i ${n} més…`, eix: 'pas' },
    en: { mal: 'Type a whole number between 1 and 10¹⁵.', cami: (n, p) => `${n} reaches 1 in ${p} steps.`, recs: 'Flight-time records', num: 'number', pasos: 'steps', mes: n => `and ${n} more…`, eix: 'step' },
  };
  const TX = TT[L] || TT.es;
  const arrel = document.getElementById('collatz');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const fmt = x => BigInt(x).toLocaleString(LOC);

  function trajectoria(n) { const s = [n]; while (n !== 1n) { n = n % 2n ? 3n * n + 1n : n / 2n; s.push(n); } return s; }
  function vol(n) { let p = 0; while (n !== 1) { n = n % 2 ? 3 * n + 1 : n / 2; p++; } return p; }

  function colors() {
    const cs = getComputedStyle(arrel), v = (k, d) => cs.getPropertyValue(k).trim() || d;
    return { acc: v('--accent-ink', '#047857'), linia: v('--accent-line', '#a7f3d0'), feble: v('--text-faint', '#999'), vora: v('--border', '#e8e8e8'), punt: '#6366f1', rec: '#c2410c' };
  }
  function llenç(c) {
    const dpr = window.devicePixelRatio || 1, w = c.clientWidth, h = c.clientHeight;
    if (c.width !== Math.round(w * dpr)) { c.width = Math.round(w * dpr); c.height = Math.round(h * dpr); }
    const x = c.getContext('2d'); x.setTransform(dpr, 0, 0, dpr, 0, 0); x.clearRect(0, 0, w, h);
    x.font = '11px Inter, sans-serif'; return [x, w, h];
  }
  const curt = v => v >= 1e9 ? v.toExponential(1) : Math.round(v).toLocaleString(LOC);

  let actual = 27n;
  function mostra() {
    const txt = $('#cz-n').value.replace(/[\s.,]/g, '');
    if (!/^\d+$/.test(txt) || BigInt(txt) < 1n || BigInt(txt) > 10n ** 15n) { $('#cz-msg').textContent = TX.mal; return; }
    actual = BigInt(txt);
    const s = trajectoria(actual), max = s.reduce((a, b) => b > a ? b : a, 0n);
    $('#cz-msg').textContent = TX.cami(fmt(actual), s.length - 1);
    $('#cz-passos').textContent = s.length - 1;
    $('#cz-max').textContent = fmt(max);
    const MAX = 120;
    $('#cz-seq').innerHTML = s.slice(0, MAX).map((v, i) => `<span class="${v % 2n ? 'senar' : ''}${v === max ? ' cim' : ''}">${fmt(v)}</span>`).join('') + (s.length > MAX ? `<span class="mes">${TX.mes(s.length - MAX)}</span>` : '');
    dibuixaTraj(s.map(Number), Number(max));
  }
  function dibuixaTraj(s, max) {
    const [x, w, h] = llenç($('#cz-traj')), C = colors();
    const m = { e: 54, d: 10, t: 10, b: 22 }, W = w - m.e - m.d, H = h - m.t - m.b;
    const log = $('#cz-log').checked;
    const f = v => log ? Math.log10(v) : v, top = f(max) || 1;
    const X = i => m.e + W * i / Math.max(1, s.length - 1), Y = v => m.t + H * (1 - f(v) / top);
    x.strokeStyle = C.vora; x.fillStyle = C.feble;
    for (let k = 0; k <= 4; k++) { const v = log ? 10 ** (top * k / 4) : max * k / 4, y = m.t + H * (1 - k / 4); x.beginPath(); x.moveTo(m.e, y); x.lineTo(m.e + W, y); x.stroke(); x.fillText(curt(v), 2, y + 4); }
    x.fillText(`${TX.eix} ${s.length - 1}`, m.e + W - 50, h - 5);
    x.strokeStyle = C.acc; x.lineWidth = 2; x.beginPath();
    s.forEach((v, i) => i ? x.lineTo(X(i), Y(v)) : x.moveTo(X(i), Y(v))); x.stroke();
    if (s.length < 200) { x.fillStyle = C.acc; s.forEach((v, i) => { x.beginPath(); x.arc(X(i), Y(v), 2.5, 0, 7); x.fill(); }); }
  }
  // El temps de vol de 1 a N, amb els rècords (els que passen tots els anteriors).
  function nuvol() {
    const N = +$('#cz-fins').value, [x, w, h] = llenç($('#cz-nuvol')), C = colors();
    const vs = new Array(N + 1); let maxV = 0; const recs = [];
    for (let n = 1; n <= N; n++) { vs[n] = vol(n); if (vs[n] > maxV) { maxV = vs[n]; recs.push(n); } }
    const m = { e: 34, d: 10, t: 10, b: 22 }, W = w - m.e - m.d, H = h - m.t - m.b;
    const X = n => m.e + W * (n - 1) / (N - 1), Y = v => m.t + H * (1 - v / maxV);
    x.strokeStyle = C.vora; x.fillStyle = C.feble;
    for (let k = 0; k <= 4; k++) { const y = m.t + H * k / 4; x.beginPath(); x.moveTo(m.e, y); x.lineTo(m.e + W, y); x.stroke(); x.fillText(Math.round(maxV * (1 - k / 4)), 2, y + 4); }
    x.fillText(N.toLocaleString(LOC), m.e + W - 40, h - 5); x.fillText('1', m.e, h - 5);
    x.fillStyle = C.punt; x.globalAlpha = N > 5000 ? 0.35 : 0.6;
    const r = N > 5000 ? 0.9 : 1.6;
    for (let n = 1; n <= N; n++) x.fillRect(X(n) - r, Y(vs[n]) - r, 2 * r, 2 * r);
    x.globalAlpha = 1; x.fillStyle = C.rec;
    recs.forEach(n => { x.beginPath(); x.arc(X(n), Y(vs[n]), 3.5, 0, 7); x.fill(); });
    $('#cz-recs').innerHTML = `<caption>${TX.recs}</caption><thead><tr><th>${TX.num}</th><th>${TX.pasos}</th></tr></thead><tbody>` +
      recs.slice(-8).reverse().map(n => `<tr><td><button type="button" class="cz-enll" data-n="${n}">${n.toLocaleString(LOC)}</button></td><td>${vs[n]}</td></tr>`).join('') + '</tbody>';
  }

  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button'); if (!b) return;
    if (b.id === 'cz-mira') mostra();
    else if (b.id === 'cz-ant' || b.id === 'cz-seg') { const n = actual + (b.id === 'cz-seg' ? 1n : -1n); if (n >= 1n) { $('#cz-n').value = n; mostra(); } }
    else if (b.id === 'cz-atzar') { $('#cz-n').value = 1 + Math.floor(Math.random() * 9999); mostra(); }
    else if (b.dataset.n) { $('#cz-n').value = b.dataset.n; mostra(); $('#cz-n').scrollIntoView({ block: 'center', behavior: 'smooth' }); }
  });
  $('#cz-n').addEventListener('keydown', ev => { if (ev.key === 'Enter') mostra(); });
  $('#cz-log').addEventListener('change', mostra);
  $('#cz-fins').addEventListener('change', nuvol);
  window.addEventListener('resize', () => { mostra(); nuvol(); });
  mostra(); nuvol();
})();
