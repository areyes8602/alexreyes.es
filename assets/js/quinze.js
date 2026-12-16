// ─── EL PUZLE DEL 15, al racó «Jocs i curiositats» (/docencia/juegos/puzzle-15/).
// Fitxes que llisquen dins d'un quadre de 3×3 o 4×4. La paritat de la permutació
// més la distància del forat al seu lloc no canvia mai de paritat: per això la meitat
// de les posicions no tenen solució, com la de Sam Loyd, amb el 14 i el 15 girats.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const TT = {
    es: { mov: 'Movimientos', par: 'Paridad de la permutación', parell: 'par', senar: 'impar', forat: 'Distancia del hueco a su sitio', res: '¿Tiene solución?', si: 'Sí', no: 'No', guanya: n => `¡Resuelto en ${n} movimientos!`, loyd: (a, b) => `La trampa de Sam Loyd: todo en orden menos el ${a} y el ${b}, cambiados. Inténtalo: no se puede.`, imp: 'Esta posición no tiene solución: por mucho que muevas, la suma de las dos paridades sigue siendo impar.', ajuda: 'Toca una ficha de la fila o la columna del hueco para deslizarla. Con el teclado, las flechas.', nou: 'Posición barajada. Siempre tiene solución: se baraja con movimientos de verdad.' },
    ca: { mov: 'Moviments', par: 'Paritat de la permutació', parell: 'parell', senar: 'senar', forat: 'Distància del forat al seu lloc', res: 'Té solució?', si: 'Sí', no: 'No', guanya: n => `Resolt en ${n} moviments!`, loyd: (a, b) => `El parany de Sam Loyd: tot en ordre menys el ${a} i el ${b}, canviats. Prova-ho: no es pot.`, imp: 'Aquesta posició no té solució: per molt que moguis, la suma de les dues paritats continua sent senar.', ajuda: 'Toca una fitxa de la fila o la columna del forat per fer-la lliscar. Amb el teclat, les fletxes.', nou: 'Posició barrejada. Sempre té solució: es barreja amb moviments de veritat.' },
    en: { mov: 'Moves', par: 'Parity of the permutation', parell: 'even', senar: 'odd', forat: 'Distance from the gap to its place', res: 'Solvable?', si: 'Yes', no: 'No', guanya: n => `Solved in ${n} moves!`, loyd: (a, b) => `Sam Loyd's trap: everything in order except ${a} and ${b}, swapped. Try it: it cannot be done.`, imp: 'This position has no solution: however you move, the sum of the two parities stays odd.', ajuda: 'Tap a tile in the row or column of the gap to slide it. On a keyboard, use the arrows.', nou: 'Shuffled position. It is always solvable: it is shuffled with real moves.' },
  };
  const TX = TT[L] || TT.es;
  // Paritat de la permutació, comptant el forat (0) com la peça n·n.
  function paritat(T) {
    const a = T.map(x => x || T.length); let inv = 0;
    for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length; j++) if (a[i] > a[j]) inv++;
    return inv % 2;
  }
  const distForat = (T, w) => { const i = T.indexOf(0); return (w - 1 - Math.floor(i / w)) + (w - 1 - i % w); };
  const resoluble = (T, w) => (paritat(T) + distForat(T, w)) % 2 === 0;
  // Barreja amb moviments legals: sempre resoluble.
  function barreja(w, n, rnd = Math.random) {
    const T = Array.from({ length: w * w }, (_, i) => (i + 1) % (w * w)); let ant = -1;
    for (let k = 0; k < n; k++) {
      const f = T.indexOf(0), r = Math.floor(f / w), c = f % w, v = [];
      if (r > 0) v.push(f - w); if (r < w - 1) v.push(f + w); if (c > 0) v.push(f - 1); if (c < w - 1) v.push(f + 1);
      const op = v.filter(x => x !== ant), j = op[Math.floor(rnd() * op.length)];
      T[f] = T[j]; T[j] = 0; ant = f;
    }
    return T;
  }
  if (typeof module !== 'undefined') { module.exports = { paritat, resoluble, barreja }; return; }

  const arrel = document.getElementById('quinze');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#qz-cv'), cx = cv.getContext('2d'); const CW = cv.width = 600, CH = cv.height = 600;
  const E = { w: 4, T: [], mov: 0, fet: false, anim: null, desp: {} };
  const resolt = () => E.T.every((x, i) => x === (i + 1) % E.T.length);
  function nova(T, msg) { E.T = T; E.mov = 0; E.fet = false; E.desp = {}; pinta(); info(msg); }
  function info(msg) {
    const p = paritat(E.T), d = distForat(E.T, E.w), r = resoluble(E.T, E.w);
    $('#qz-dades').innerHTML = `<div><dt>${TX.mov}</dt><dd>${E.mov}</dd></div><div><dt>${TX.par}</dt><dd>${p ? TX.senar : TX.parell}</dd></div><div><dt>${TX.forat}</dt><dd>${d} <span>(${d % 2 ? TX.senar : TX.parell})</span></dd></div><div><dt>${TX.res}</dt><dd>${r ? TX.si : TX.no}</dd></div>`;
    const m = $('#qz-msg');
    if (E.fet) { m.textContent = TX.guanya(E.mov); m.className = 'kb-msg ok'; }
    else if (msg) { m.textContent = msg; m.className = 'kb-msg' + (r ? '' : ' ko'); }
    else if (!r) { m.textContent = TX.imp; m.className = 'kb-msg ko'; }
    else { m.textContent = TX.ajuda; m.className = 'kb-msg'; }
  }
  function pinta() {
    const dk = document.documentElement.dataset.theme === 'dark', w = E.w, S = CW / w, g = 6;
    cx.clearRect(0, 0, CW, CH);
    cx.fillStyle = dk ? '#1d1d1f' : '#efeee9'; cx.fillRect(0, 0, CW, CH);
    cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.font = `700 ${Math.round(S * 0.42)}px system-ui, sans-serif`;
    E.T.forEach((x, i) => {
      if (!x) return;
      const d = E.desp[x] || [0, 0], X = (i % w) * S + d[0] * S, Y = Math.floor(i / w) * S + d[1] * S, bo = x === i + 1;
      cx.fillStyle = bo ? (dk ? '#2f6f63' : '#0f766e') : (dk ? '#3a4a5a' : '#475569');
      cx.beginPath(); cx.roundRect(X + g, Y + g, S - 2 * g, S - 2 * g, 12); cx.fill();
      cx.fillStyle = '#fff'; cx.fillText(x, X + S / 2, Y + S / 2 + 2);
    });
  }
  // Mou la fitxa i (i, si és a la mateixa fila o columna, totes les del mig).
  function mou(i) {
    if (E.fet) return;
    const w = E.w, f = E.T.indexOf(0), rf = Math.floor(f / w), cf = f % w, ri = Math.floor(i / w), ci = i % w;
    if (i === f || (ri !== rf && ci !== cf)) return;
    const pas = ri === rf ? (ci > cf ? 1 : -1) : (ri > rf ? w : -w), dx = ri === rf ? -Math.sign(ci - cf) : 0, dy = ri === rf ? 0 : -Math.sign(ri - rf);
    const moguts = []; let k = f;
    while (k !== i) { const n = k + pas; E.T[k] = E.T[n]; E.T[n] = 0; moguts.push(E.T[k]); k = n; E.mov++; }
    // Animació curta: cada fitxa mou surt d'una casella enrere.
    const t0 = performance.now(); if (E.anim) cancelAnimationFrame(E.anim);
    const anim = ara => {
      const t = Math.min(1, (ara - t0) / 110), e = 1 - t;
      E.desp = {}; moguts.forEach(x => { E.desp[x] = [-dx * e, -dy * e]; });
      pinta(); if (t < 1) E.anim = requestAnimationFrame(anim); else { E.desp = {}; pinta(); }
    };
    E.anim = requestAnimationFrame(anim);
    E.fet = resolt(); info();
  }
  cv.addEventListener('pointerdown', ev => {
    const r = cv.getBoundingClientRect(), x = (ev.clientX - r.left) * CW / r.width, y = (ev.clientY - r.top) * CH / r.height, S = CW / E.w;
    mou(Math.floor(y / S) * E.w + Math.floor(x / S));
  });
  cv.tabIndex = 0;
  cv.addEventListener('keydown', ev => {
    const w = E.w, f = E.T.indexOf(0), r = Math.floor(f / w), c = f % w;
    const d = { ArrowLeft: c < w - 1 ? f + 1 : -1, ArrowRight: c > 0 ? f - 1 : -1, ArrowUp: r < w - 1 ? f + w : -1, ArrowDown: r > 0 ? f - w : -1 }[ev.key];
    if (d === undefined) return; ev.preventDefault(); if (d >= 0) mou(d);
  });
  const marca = () => arrel.querySelectorAll('button[data-n]').forEach(b => { const on = +b.dataset.n === E.w; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
  arrel.querySelectorAll('button[data-n]').forEach(b => b.addEventListener('click', () => { E.w = +b.dataset.n; marca(); nova(barreja(E.w, 400), TX.nou); }));
  $('#qz-barreja').addEventListener('click', () => nova(barreja(E.w, 400), TX.nou));
  $('#qz-loyd').addEventListener('click', () => {
    const T = Array.from({ length: E.w * E.w }, (_, i) => (i + 1) % (E.w * E.w)), n = E.T.length - 2;
    [T[n], T[n - 1]] = [T[n - 1], T[n]]; nova(T, TX.loyd(n, n + 1));
  });
  new MutationObserver(pinta).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  marca(); nova(barreja(4, 400), TX.ajuda);
})();
