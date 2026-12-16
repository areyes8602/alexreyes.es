// ─── LA PILA DE BLOCS (voladís), al racó «Jocs i curiositats» (/docencia/juegos/voladizo/).
// Apilar blocs iguals a la vora d'una taula perquè el de dalt sobresurti tant com es pugui.
// L'òptim (un bloc per pis) sobresurt Hn/2, que creix sense límit.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { vol: 'Sobresale', max: 'Máximo con estos bloques', cau: k => `¡Se cae! El centro de gravedad de los ${k === 1 ? 'bloques de arriba' : k + ' bloques de arriba'} queda fuera del bloque que los aguanta.`, cauT: '¡Se cae de la mesa! El centro de gravedad de toda la pila queda fuera.', ok: 'Aguanta. Arrastra los bloques para que sobresalga más.', fora: 'El bloque de arriba ya está entero fuera de la mesa: ¡más de un bloque de vuelo!', opt: 'Es la pila óptima: cada bloque sobresale 1/2, 1/4, 1/6, 1/8… del de debajo.', blocs: 'Bloques' },
    ca: { vol: 'Sobresurt', max: 'Màxim amb aquests blocs', cau: k => `Cau! El centre de gravetat dels ${k === 1 ? 'blocs de dalt' : k + ' blocs de dalt'} queda fora del bloc que els aguanta.`, cauT: 'Cau de la taula! El centre de gravetat de tota la pila queda fora.', ok: 'Aguanta. Arrossega els blocs perquè sobresurti més.', fora: 'El bloc de dalt ja és sencer fora de la taula: més d\'un bloc de volada!', opt: 'És la pila òptima: cada bloc sobresurt 1/2, 1/4, 1/6, 1/8… del de sota.', blocs: 'Blocs' },
    en: { vol: 'Overhang', max: 'Best with these blocks', cau: k => `It falls! The centre of mass of the ${k} blocks above lies outside the block holding them.`, cauT: 'It falls off the table! The centre of mass of the whole stack lies outside.', ok: 'It holds. Drag the blocks to make it stick out further.', fora: 'The top block is now entirely beyond the table: more than one block of overhang!', opt: 'This is the best stack: each block sticks out 1/2, 1/4, 1/6, 1/8… past the one below.', blocs: 'Blocks' },
  };
  const TX = TT[L] || TT.es;
  // x[i]: vora esquerra del bloc i (0 = el de baix), blocs de llargada 1; la taula acaba a x = 0.
  function estable(x) {
    const n = x.length;
    for (let k = n - 1; k >= 1; k--) { let s = 0; for (let j = k; j < n; j++) s += x[j] + 0.5; const g = s / (n - k); if (g < x[k - 1] - 1e-9 || g > x[k - 1] + 1 + 1e-9) return k; }
    let s = 0; for (const v of x) s += v + 0.5; if (s / n > 1e-9) return 0;
    return -1;
  }
  const harm = n => { let s = 0; for (let k = 1; k <= n; k++) s += 1 / k; return s; };
  function optima(n) { const x = []; for (let i = 0; i < n; i++) { let r = 0; for (let k = n - i; k <= n; k++) r += 1 / (2 * k); x.push(r - 1); } return x; }
  if (typeof module !== 'undefined') { module.exports = { estable, optima, harm }; return; }

  const arrel = document.getElementById('voladis');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#vl-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 520;
  const E = { n: 4, x: null, arr: -1, dx: 0 };
  const dk = () => document.documentElement.dataset.theme === 'dark';
  const f = (v, k = 3) => v.toLocaleString(LOC, { maximumFractionDigits: k, minimumFractionDigits: k });
  const geo = () => { const H = Math.min(60, (CH - 80) / E.n), W = Math.min(260, H * 4.2); return { H, W, X0: CW * 0.42, Yb: CH - 40 }; };
  function recte() { E.x = Array(E.n).fill(-1); pinta(); }
  function pinta() {
    cx.clearRect(0, 0, CW, CH);
    const { H, W, X0, Yb } = geo(), st = estable(E.x), opt = optima(E.n).every((v, i) => Math.abs(v - E.x[i]) < 1e-6);
    cx.fillStyle = dk() ? '#5b4636' : '#c8a27a'; cx.fillRect(0, Yb, X0, CH - Yb); cx.fillStyle = dk() ? '#3b2d22' : '#9c7651'; cx.fillRect(0, Yb, X0, 6);
    cx.setLineDash([5, 5]); cx.strokeStyle = dk() ? '#777' : '#aaa'; cx.lineWidth = 1.5; cx.beginPath(); cx.moveTo(X0, 10); cx.lineTo(X0, Yb); cx.stroke(); cx.setLineDash([]);
    E.x.forEach((x, i) => {
      const caigut = st >= 0 && i >= st;
      cx.fillStyle = caigut ? '#e76f51' : `hsl(${165 + i * 12}, 45%, ${dk() ? 42 : 58}%)`; cx.strokeStyle = dk() ? '#111' : '#fff'; cx.lineWidth = 2;
      cx.fillRect(X0 + x * W, Yb - (i + 1) * H, W, H); cx.strokeRect(X0 + x * W, Yb - (i + 1) * H, W, H);
    });
    // Centre de gravetat dels blocs de damunt de cada pis.
    for (let k = 0; k < E.n; k++) { let s = 0; for (let j = k; j < E.n; j++) s += E.x[j] + 0.5; const g = s / (E.n - k); cx.fillStyle = dk() ? '#fff' : '#111'; cx.beginPath(); cx.arc(X0 + g * W, Yb - k * H, 4, 0, 2 * Math.PI); cx.fill(); }
    const vol = Math.max(...E.x.map(v => v + 1));
    $('#vl-dades').innerHTML = `<div><dt>${TX.vol}</dt><dd>${f(Math.max(0, E.x[E.n - 1] + 1))}</dd></div><div><dt>${TX.max}</dt><dd>${f(harm(E.n) / 2)} <span>= H<sub>${E.n}</sub>/2</span></dd></div>`;
    const m = $('#vl-msg');
    if (st > 0) { m.textContent = TX.cau(E.n - st); m.className = 'kb-msg'; }
    else if (st === 0) { m.textContent = TX.cauT; m.className = 'kb-msg'; }
    else { m.textContent = opt ? TX.opt + (vol > 1 ? ' ' + TX.fora : '') : E.x[E.n - 1] > 0 ? TX.fora : TX.ok; m.className = 'kb-msg ok'; }
  }
  const punt = ev => { const r = cv.getBoundingClientRect(); return [(ev.clientX - r.left) * CW / r.width, (ev.clientY - r.top) * CH / r.height]; };
  cv.addEventListener('pointerdown', ev => { const [x, y] = punt(ev), { H, W, X0, Yb } = geo(), i = Math.floor((Yb - y) / H); if (i < 0 || i >= E.n) return; const u = (x - X0) / W; if (u < E.x[i] || u > E.x[i] + 1) return; E.arr = i; E.dx = u - E.x[i]; cv.setPointerCapture(ev.pointerId); });
  cv.addEventListener('pointermove', ev => { if (E.arr < 0) return; const { W, X0 } = geo(), u = (punt(ev)[0] - X0) / W; E.x[E.arr] = Math.max(-1.5, Math.min(2, Math.round((u - E.dx) * 200) / 200)); pinta(); });
  cv.addEventListener('pointerup', () => { E.arr = -1; });
  arrel.querySelectorAll('button[data-n]').forEach(b => b.addEventListener('click', () => { E.n = +b.dataset.n; arrel.querySelectorAll('button[data-n]').forEach(x => { const on = x === b; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); }); recte(); }));
  $('#vl-opt').addEventListener('click', () => { E.x = optima(E.n); pinta(); });
  $('#vl-recte').addEventListener('click', recte);
  new MutationObserver(pinta).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  arrel.querySelector('button[data-n="4"]').classList.add('on');
  recte();
})();
