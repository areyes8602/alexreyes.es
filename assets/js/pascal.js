// ─── EL TRIANGLE DE PASCAL, al racó «Jocs i curiositats» (/docencia/juegos/triangulo-pascal/).
// Cada nombre és la suma dels dos de sobre. Pintant els múltiples d'un nombre surt el
// triangle de Sierpinski; tocant una casella es veuen els camins que hi arriben (C(n, k));
// i les diagonals suaus sumen els nombres de Fibonacci.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { fila: 'Fila', pos: 'Posición', val: 'Número', camins: n => `Hay ${n} caminos desde arriba hasta aquí bajando siempre a izquierda o derecha. Es el número combinatorio C(n, k): de n bajadas, eliges k hacia la derecha.`, mod: m => `En color, los números que no son múltiplos de ${m}.` + (m === 2 ? ' Sale el triángulo de Sierpinski.' : ''), fib: (k, s) => `La diagonal ${k + 1} suma ${s}: los números de Fibonacci.`, suma: n => `La fila ${n} suma 2^${n} = ${Math.pow(2, n).toLocaleString(LOC)}.`, ajuda: 'Toca un número para ver los caminos que llegan a él.' },
    ca: { fila: 'Fila', pos: 'Posició', val: 'Nombre', camins: n => `Hi ha ${n} camins des de dalt fins aquí baixant sempre a esquerra o dreta. És el nombre combinatori C(n, k): de n baixades, en tries k cap a la dreta.`, mod: m => `En color, els nombres que no són múltiples de ${m}.` + (m === 2 ? ' Surt el triangle de Sierpinski.' : ''), fib: (k, s) => `La diagonal ${k + 1} suma ${s}: els nombres de Fibonacci.`, suma: n => `La fila ${n} suma 2^${n} = ${Math.pow(2, n).toLocaleString(LOC)}.`, ajuda: 'Toca un nombre per veure els camins que hi arriben.' },
    en: { fila: 'Row', pos: 'Position', val: 'Number', camins: n => `There are ${n} paths from the top to here, always going down to the left or right. It is the binomial coefficient C(n, k): out of n steps down, you choose k to the right.`, mod: m => `In colour, the numbers that are not multiples of ${m}.` + (m === 2 ? ' The Sierpinski triangle appears.' : ''), fib: (k, s) => `Diagonal ${k + 1} adds up to ${s}: the Fibonacci numbers.`, suma: n => `Row ${n} adds up to 2^${n} = ${Math.pow(2, n).toLocaleString(LOC)}.`, ajuda: 'Tap a number to see the paths that reach it.' },
  };
  const TX = TT[L] || TT.es;
  // Amb BigInt, perquè a la fila 64 ja passen de 2^53.
  function triangle(n) { const T = [[1n]]; for (let i = 1; i < n; i++) { const a = T[i - 1], r = [1n]; for (let k = 1; k < i; k++) r.push(a[k - 1] + a[k]); r.push(1n); T.push(r); } return T; }
  const diag = (T, d) => { let s = 0n; for (let k = 0; 2 * k <= d && d - k < T.length; k++) s += T[d - k][k]; return s; };
  if (typeof module !== 'undefined') { module.exports = { triangle, diag }; return; }

  const arrel = document.getElementById('pascal');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#pc-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 600;
  const E = { n: 16, m: 0, sel: null, diag: -1 };
  const T = triangle(130);
  const dk = () => document.documentElement.dataset.theme === 'dark';
  const COL = ['#e76f51', '#2a9d8f', '#e9c46a', '#7c3aed', '#3b82f6', '#16a34a'];
  function geo() { const n = E.n, s = Math.min((CW - 20) / n, (CH - 20) / (n * 0.866)); return { n, s, h: s * 0.866, X0: CW / 2, Y0: 10 + s / 2 }; }
  const pos = (g, i, k) => [g.X0 + (k - i / 2) * g.s, g.Y0 + i * g.h];
  function pinta() {
    const g = geo(), d = dk(); cx.clearRect(0, 0, CW, CH);
    // Camins fins a la casella triada: casella (i, k) és al camí si i ≤ n, k ≤ K i i − k ≤ n − K.
    const sel = E.sel, enCami = (i, k) => sel && i <= sel[0] && k <= sel[1] && i - k <= sel[0] - sel[1];
    for (let i = 0; i < g.n; i++) for (let k = 0; k <= i; k++) {
      const [x, y] = pos(g, i, k), v = T[i][k];
      let fons = d ? '#2a2a2d' : '#f1efe8';
      if (E.m) { const r = Number(v % BigInt(E.m)); fons = r ? COL[(r - 1) % COL.length] : (d ? '#222' : '#fafafa'); }
      if (enCami(i, k)) fons = d ? '#21403a' : '#c9ece3';
      if (E.diag >= 0 && i + k === E.diag && 2 * k <= i) fons = '#e9c46a';
      if (sel && sel[0] === i && sel[1] === k) fons = '#0f766e';
      cx.fillStyle = fons; cx.beginPath(); cx.arc(x, y, g.s * 0.47, 0, 2 * Math.PI); cx.fill();
      if (g.s >= 26) {
        const t = v.toString(), fs = Math.min(g.s * 0.42, g.s * 1.45 / Math.max(2, t.length));
        cx.fillStyle = sel && sel[0] === i && sel[1] === k ? '#fff' : (d ? '#eee' : '#222'); cx.font = `600 ${fs}px system-ui, sans-serif`; cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.fillText(t, x, y + 1);
      }
    }
    const m = $('#pc-msg');
    if (sel) { const v = T[sel[0]][sel[1]]; $('#pc-dades').innerHTML = `<div><dt>${TX.fila}</dt><dd>${sel[0]}</dd></div><div><dt>${TX.pos}</dt><dd>${sel[1]}</dd></div><div><dt>${TX.val}</dt><dd>${v.toLocaleString(LOC)}</dd></div>`; m.textContent = TX.camins(v.toLocaleString(LOC)) + ' ' + TX.suma(sel[0]); }
    else if (E.diag >= 0) { $('#pc-dades').innerHTML = ''; m.textContent = TX.fib(E.diag, diag(T, E.diag).toLocaleString(LOC)); }
    else { $('#pc-dades').innerHTML = ''; m.textContent = E.m ? TX.mod(E.m) : TX.ajuda; }
    arrel.querySelectorAll('button[data-m]').forEach(b => { const on = +b.dataset.m === E.m; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    arrel.querySelectorAll('button[data-n]').forEach(b => { const on = +b.dataset.n === E.n; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
  }
  cv.addEventListener('pointerdown', ev => {
    const r = cv.getBoundingClientRect(), p = [(ev.clientX - r.left) * CW / r.width, (ev.clientY - r.top) * CH / r.height], g = geo();
    const i = Math.round((p[1] - g.Y0) / g.h), k = Math.round((p[0] - g.X0) / g.s + i / 2);
    if (i < 0 || i >= g.n || k < 0 || k > i) return;
    E.sel = E.sel && E.sel[0] === i && E.sel[1] === k ? null : [i, k]; E.diag = -1; pinta();
  });
  arrel.querySelectorAll('button[data-m]').forEach(b => b.addEventListener('click', () => { E.m = +b.dataset.m; E.sel = null; E.diag = -1; pinta(); }));
  arrel.querySelectorAll('button[data-n]').forEach(b => b.addEventListener('click', () => { E.n = +b.dataset.n; E.sel = null; E.diag = -1; pinta(); }));
  $('#pc-fib').addEventListener('click', () => { E.sel = null; E.m = 0; E.diag = (E.diag + 1) % Math.min(E.n, 16); pinta(); });
  new MutationObserver(pinta).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  pinta();
})();
