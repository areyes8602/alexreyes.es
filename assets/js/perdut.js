// ─── EL QUADRAT QUE FALTA, al racó «Jocs i curiositats» (/docencia/juegos/cuadrado-perdido/).
// Dues paradoxes de peces que es recol·loquen i sembla que perden o guanyen un quadradet:
// el triangle de Curry (13 × 5) i el quadrat de Fibonacci que «passa» de 64 a 65.
// El truc és que la diagonal no és recta: els pendents són gairebé iguals, però no.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { canvia: 'Cambiar', peces: 'Área de las piezas', fig: 'Área de la figura', forat: 'Hueco', A: 'Pendientes 3/8 = 0,375 y 2/5 = 0,4: la «hipotenusa» se dobla un poco hacia dentro y la figura tiene 32 cuadraditos, no 32,5.', B: 'Ahora los pendientes van al revés y la «hipotenusa» se dobla hacia fuera: la figura mide 33 y por eso cabe el hueco.', Q: (c, a) => `Un cuadrado de ${c} × ${c}: ${a} cuadraditos.`, R: (w, h, a, d) => `Un rectángulo de ${w} × ${h} = ${a}. ` + (d > 0 ? `Sobra 1: en la diagonal queda una rendija muy fina en forma de rombo.` : `Falta 1: en la diagonal las piezas se solapan un poco.`), cass: (a, b, c) => `${b} · ${b + c} − ${c}² = ${b * (b + c) - c * c}. Siempre sale ±1 con tres números de Fibonacci seguidos (identidad de Cassini).` },
    ca: { canvia: 'Canvia', peces: 'Àrea de les peces', fig: 'Àrea de la figura', forat: 'Forat', A: 'Pendents 3/8 = 0,375 i 2/5 = 0,4: la «hipotenusa» es doblega una mica cap endins i la figura té 32 quadradets, no 32,5.', B: 'Ara els pendents van al revés i la «hipotenusa» es doblega cap enfora: la figura fa 33 i per això hi cap el forat.', Q: (c, a) => `Un quadrat de ${c} × ${c}: ${a} quadradets.`, R: (w, h, a, d) => `Un rectangle de ${w} × ${h} = ${a}. ` + (d > 0 ? `En sobra 1: a la diagonal queda una escletxa molt fina en forma de rombe.` : `En falta 1: a la diagonal les peces se superposen una mica.`), cass: (a, b, c) => `${b} · ${b + c} − ${c}² = ${b * (b + c) - c * c}. Sempre surt ±1 amb tres nombres de Fibonacci seguits (identitat de Cassini).` },
    en: { canvia: 'Switch', peces: 'Area of the pieces', fig: 'Area of the figure', forat: 'Hole', A: 'Slopes 3/8 = 0.375 and 2/5 = 0.4: the “hypotenuse” bends slightly inwards and the figure has 32 unit squares, not 32.5.', B: 'Now the slopes are the other way round and the “hypotenuse” bends outwards: the figure measures 33, which is why the hole fits.', Q: (c, a) => `A ${c} × ${c} square: ${a} unit squares.`, R: (w, h, a, d) => `A ${w} × ${h} rectangle = ${a}. ` + (d > 0 ? `One too many: along the diagonal there is a very thin diamond-shaped gap.` : `One short: along the diagonal the pieces overlap slightly.`), cass: (a, b, c) => `${b} · ${b + c} − ${c}² = ${b * (b + c) - c * c}. It is always ±1 with three consecutive Fibonacci numbers (Cassini's identity).` },
  };
  const TX = TT[L] || TT.es;
  const area = P => Math.abs(P.reduce((s, p, i) => { const q = P[(i + 1) % P.length]; return s + p[0] * q[1] - q[0] * p[1]; }, 0)) / 2;
  const mou = (P, dx, dy) => P.map(([x, y]) => [x + dx, y + dy]);
  // Curry: [color, polígon a la posició A, polígon a la B] (unitats de quadradet, y amunt).
  const G = [[0, 0], [5, 0], [5, 1], [3, 1], [3, 2], [0, 2]], O = [[3, 0], [5, 0], [5, 2], [0, 2], [0, 1], [3, 1]];
  const CURRY = [
    ['#e76f51', [[0, 0], [8, 0], [8, 3]], [[5, 2], [13, 2], [13, 5]]],
    ['#2a9d8f', [[8, 3], [13, 3], [13, 5]], [[0, 0], [5, 0], [5, 2]]],
    ['#e9c46a', mou(G, 8, 0), mou(G, 5, 0)],
    ['#8ab17d', mou(O, 8, 1), mou(O, 8, 0)],
  ];
  // Fibonacci a, b, c (c = a + b): quadrat c×c → rectangle (b + c)×b.
  function fibo(a, b, c) {
    const W = b + c, H = b;
    return [
      ['#e76f51', [[0, 0], [c, 0], [c, a]], [[0, 0], [c, 0], [c, a]]],
      ['#f4a261', [[c, a], [0, a], [0, 0]], [[W, H], [W - c, H], [W - c, H - a]]],
      ['#2a9d8f', [[0, a], [b, a], [a, c], [0, c]], [[W, 0], [W, b], [c, a], [c, 0]]],
      ['#8ab17d', [[c, c], [a, c], [b, a], [c, a]], [[0, b], [0, 0], [b, b - a], [b, b]]],
    ];
  }
  // Moviment rígid entre dues posicions de la mateixa peça: gir al voltant del centre i translació.
  function entre(P, Q, t) {
    const cen = X => [X.reduce((s, p) => s + p[0], 0) / X.length, X.reduce((s, p) => s + p[1], 0) / X.length];
    const cp = cen(P), cq = cen(Q);
    let th = Math.atan2(Q[1][1] - Q[0][1], Q[1][0] - Q[0][0]) - Math.atan2(P[1][1] - P[0][1], P[1][0] - P[0][0]);
    while (th > Math.PI) th -= 2 * Math.PI; while (th < -Math.PI) th += 2 * Math.PI;
    const a = th * t, c = Math.cos(a), s = Math.sin(a), o = [cp[0] + (cq[0] - cp[0]) * t, cp[1] + (cq[1] - cp[1]) * t];
    return P.map(([x, y]) => { const u = x - cp[0], v = y - cp[1]; return [o[0] + c * u - s * v, o[1] + s * u + c * v]; });
  }
  if (typeof module !== 'undefined') { module.exports = { area, CURRY, fibo, entre }; return; }

  const arrel = document.getElementById('perdut');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#pd-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 440;
  const FIB = { 5: [2, 3, 5], 8: [3, 5, 8], 13: [5, 8, 13] };
  const E = { tab: 'cu', f: 8, t: 0, dir: 0, anim: null };
  const peces = () => E.tab === 'cu' ? CURRY : fibo(...FIB[E.f]);
  function pinta() {
    const dk = document.documentElement.dataset.theme === 'dark', P = peces(), e = E.t * E.t * (3 - 2 * E.t);
    let Wm, Hm;
    if (E.tab === 'cu') { Wm = 13; Hm = 5; } else { const [, b, c] = FIB[E.f]; Wm = b + c; Hm = c; }
    const S = Math.min((CW - 60) / Wm, (CH - 50) / Hm), X0 = (CW - Wm * S) / 2, Y0 = CH - 25;
    const T = ([x, y]) => [X0 + x * S, Y0 - y * S];
    cx.clearRect(0, 0, CW, CH);
    cx.strokeStyle = dk ? '#333' : '#e5e5e5'; cx.lineWidth = 1;
    for (let x = 0; x <= Wm; x++) { cx.beginPath(); cx.moveTo(...T([x, 0])); cx.lineTo(...T([x, Hm])); cx.stroke(); }
    for (let y = 0; y <= Hm; y++) { cx.beginPath(); cx.moveTo(...T([0, y])); cx.lineTo(...T([Wm, y])); cx.stroke(); }
    for (const [col, A, B] of P) {
      const Q = entre(A, B, e);
      cx.globalAlpha = 0.85; cx.fillStyle = col; cx.beginPath(); Q.forEach((p, i) => i ? cx.lineTo(...T(p)) : cx.moveTo(...T(p))); cx.closePath(); cx.fill();
      cx.globalAlpha = 1; cx.strokeStyle = dk ? '#111' : '#333'; cx.lineWidth = 2; cx.stroke();
      if (E.tab === 'cu' && A.length > 3) {
        // Les peces en L, amb la quadrícula de quadradets.
        cx.save(); cx.clip(); cx.strokeStyle = 'rgba(0,0,0,0.25)'; cx.lineWidth = 1;
        const [ox, oy] = [Q[0][0] - A[0][0] + 0, Q[0][1] - A[0][1]];
        for (let x = -1; x <= 14; x++) { cx.beginPath(); cx.moveTo(...T([x + (ox % 1), -1])); cx.lineTo(...T([x + (ox % 1), 7])); cx.stroke(); }
        for (let y = -1; y <= 7; y++) { cx.beginPath(); cx.moveTo(...T([-1, y + (oy % 1)])); cx.lineTo(...T([14, y + (oy % 1)])); cx.stroke(); }
        cx.restore();
      }
    }
    if ($('#pd-recta').checked && (E.t === 0 || E.t === 1)) {
      cx.strokeStyle = dk ? '#fff' : '#111'; cx.lineWidth = 2; cx.setLineDash([7, 5]); cx.beginPath();
      if (E.tab === 'cu') { cx.moveTo(...T([0, 0])); cx.lineTo(...T([13, 5])); }
      else if (E.t === 1) { const [, b, c] = FIB[E.f]; cx.moveTo(...T([0, 0])); cx.lineTo(...T([b + c, b])); }
      cx.stroke(); cx.setLineDash([]);
    }
    if (E.tab === 'cu' && E.t === 1) { cx.fillStyle = dk ? '#fff' : '#111'; cx.font = '700 22px system-ui, sans-serif'; cx.textAlign = 'center'; cx.fillText('?', ...T([10.5, 0.3])); }
    info();
  }
  function info() {
    const f = n => n.toLocaleString(LOC), m = $('#pd-msg');
    if (E.t !== 0 && E.t !== 1) return;
    if (E.tab === 'cu') {
      const fig = E.t ? 33 : 32;
      $('#pd-dades').innerHTML = `<div><dt>${TX.peces}</dt><dd>12 + 5 + 8 + 7 = 32</dd></div><div><dt>${TX.fig}</dt><dd>${f(fig)}</dd></div><div><dt>13 × 5 / 2</dt><dd>${f(32.5)}</dd></div>`;
      m.textContent = E.t ? TX.B : TX.A;
    } else {
      const [a, b, c] = FIB[E.f], q = c * c, r = b * (b + c);
      $('#pd-dades').innerHTML = `<div><dt>${c} × ${c}</dt><dd>${q}</dd></div><div><dt>${b + c} × ${b}</dt><dd>${r}</dd></div>`;
      m.textContent = (E.t ? TX.R(b + c, b, r, r - q) : TX.Q(c, q)) + ' ' + TX.cass(a, b, c);
    }
    m.className = 'kb-msg';
  }
  function canvia() {
    const de = E.t, a = de < 0.5 ? 1 : 0, t0 = performance.now(); if (E.anim) cancelAnimationFrame(E.anim);
    const pas = ara => { const k = Math.min(1, (ara - t0) / 1600); E.t = de + (a - de) * k; if (k === 1) E.t = a; pinta(); if (k < 1) E.anim = requestAnimationFrame(pas); };
    E.anim = requestAnimationFrame(pas);
  }
  $('#pd-canvia').addEventListener('click', canvia);
  $('#pd-recta').addEventListener('change', pinta);
  function marca() {
    arrel.dataset.tab = E.tab;
    arrel.querySelectorAll('button[data-tab]').forEach(b => { const on = b.dataset.tab === E.tab; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    arrel.querySelectorAll('button[data-f]').forEach(b => { const on = +b.dataset.f === E.f; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
  }
  arrel.querySelectorAll('button[data-tab]').forEach(b => b.addEventListener('click', () => { if (E.anim) cancelAnimationFrame(E.anim); E.tab = b.dataset.tab; E.t = 0; marca(); pinta(); }));
  arrel.querySelectorAll('button[data-f]').forEach(b => b.addEventListener('click', () => { if (E.anim) cancelAnimationFrame(E.anim); E.f = +b.dataset.f; E.t = 0; marca(); pinta(); }));
  new MutationObserver(pinta).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  marca(); pinta();
})();
