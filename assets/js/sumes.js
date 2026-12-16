// ─── SUMES SENSE PARAULES, al racó «Jocs i curiositats» (/docencia/juegos/sumas-sin-palabras/).
// Quatre fórmules que es veuen en un dibuix: els senars fan quadrats, dues escales fan
// un rectangle, els cubs omplen un quadrat i les meitats omplen la unitat.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const f = (x, d = 0) => x.toLocaleString(LOC, { minimumFractionDigits: d, maximumFractionDigits: d });
  const TT = {
    es: { suma: 'Suma', formula: 'Fórmula', falta: 'Lo que falta para 1', senars: n => `Cada número impar es una «L» que rodea el cuadrado anterior. ${n} impares forman un cuadrado de ${n} × ${n}.`, tri: n => `Dos escaleras iguales encajan en un rectángulo de ${n} × ${n + 1}. Cada escalera es la mitad.`, cubs: n => `Cada «L» tiene k³ cuadraditos (k cuadrados de k × k). Juntas forman un cuadrado de lado 1 + 2 + … + ${n}.`, geo: 'Cada trozo es la mitad del que queda. Nunca se pasa de 1, pero se acerca tanto como quieras.' },
    ca: { suma: 'Suma', formula: 'Fórmula', falta: 'El que falta per a 1', senars: n => `Cada nombre senar és una «L» que envolta el quadrat anterior. ${n} senars formen un quadrat de ${n} × ${n}.`, tri: n => `Dues escales iguals encaixen en un rectangle de ${n} × ${n + 1}. Cada escala n'és la meitat.`, cubs: n => `Cada «L» té k³ quadradets (k quadrats de k × k). Juntes formen un quadrat de costat 1 + 2 + … + ${n}.`, geo: 'Cada tros és la meitat del que queda. No passa mai d\'1, però s\'hi acosta tant com vulguis.' },
    en: { suma: 'Sum', formula: 'Formula', falta: 'Still missing to reach 1', senars: n => `Each odd number is an “L” around the previous square. ${n} odd numbers make a ${n} × ${n} square.`, tri: n => `Two equal staircases fit into a ${n} × ${n + 1} rectangle. Each staircase is half of it.`, cubs: n => `Each “L” has k³ small squares (k squares of k × k). Together they make a square of side 1 + 2 + … + ${n}.`, geo: 'Each piece is half of what is left. It never goes past 1, but it gets as close as you like.' },
  };
  const TX = TT[L] || TT.es;
  const COL = ['#2a9d8f', '#e76f51', '#e9c46a', '#8ecae6', '#b392ac', '#f4a261', '#90be6d', '#577590', '#f28482', '#84a59d', '#cdb4db', '#bde0fe'];
  const arrel = document.getElementById('sumes');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#ss-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 520;
  const E = { tab: 'senars', n: 5, juga: null };
  const caixa = (x, y, w, h, c, dk) => { cx.fillStyle = c; cx.fillRect(x, y, w, h); cx.strokeStyle = dk ? '#111' : '#fff'; cx.lineWidth = 1.5; cx.strokeRect(x, y, w, h); };
  function pinta() {
    const dk = document.documentElement.dataset.theme === 'dark', n = E.n;
    cx.clearRect(0, 0, CW, CH);
    $('#ss-n-val').textContent = n;
    let suma = '', form = '', msg = '';
    if (E.tab === 'senars') {
      const s = Math.min(46, (CH - 40) / n), x0 = (CW - s * n) / 2, y0 = (CH - s * n) / 2;
      for (let k = 1; k <= n; k++) for (let i = 0; i < k; i++) for (let j = 0; j < k; j++) if (i === k - 1 || j === k - 1) caixa(x0 + i * s, y0 + (n - 1 - j) * s, s, s, COL[(k - 1) % COL.length], dk);
      suma = Array.from({ length: n }, (_, k) => 2 * k + 1).join(' + ') + ` = ${n * n}`; form = `${n}² = ${n * n}`; msg = TX.senars(n);
    } else if (E.tab === 'tri') {
      const s = Math.min(46, (CH - 40) / (n + 1), (CW - 40) / n), x0 = (CW - s * n) / 2, y0 = (CH - s * (n + 1)) / 2;
      for (let i = 0; i < n; i++) for (let j = 0; j < n + 1; j++) caixa(x0 + i * s, y0 + j * s, s, s, j <= i ? COL[0] : COL[1], dk);
      suma = Array.from({ length: n }, (_, k) => k + 1).join(' + ') + ` = ${n * (n + 1) / 2}`; form = `${n} · ${n + 1} / 2 = ${n * (n + 1) / 2}`; msg = TX.tri(n);
    } else if (E.tab === 'cubs') {
      const T = n * (n + 1) / 2, s = (CH - 40) / T, x0 = (CW - s * T) / 2, y0 = 20;
      let t0 = 0;
      for (let k = 1; k <= n; k++) {
        const t1 = t0 + k, c = COL[(k - 1) % COL.length];
        // La «L» entre el quadrat de costat t0 i el de costat t1, partida en blocs de k × k.
        for (let a = 0; a < t1; a += k) for (let b = 0; b < t1; b += k) if (a >= t0 || b >= t0) caixa(x0 + a * s, y0 + (T - b - k) * s, k * s, k * s, c, dk);
        t0 = t1;
      }
      suma = Array.from({ length: n }, (_, k) => `${k + 1}³`).join(' + ') + ` = ${f(T * T)}`; form = `(1 + … + ${n})² = ${T}² = ${f(T * T)}`; msg = TX.cubs(n);
    } else {
      const S = CH - 40, x0 = (CW - S) / 2, y0 = 20; let x = x0, y = y0, w = S, h = S, tot = 0;
      for (let k = 1; k <= n; k++) {
        const c = COL[(k - 1) % COL.length];
        if (k % 2) { caixa(x, y, w / 2, h, c, dk); x += w / 2; w /= 2; } else { caixa(x, y, w, h / 2, c, dk); y += h / 2; h /= 2; }
        tot += 1 / 2 ** k;
      }
      cx.strokeStyle = dk ? '#ddd' : '#333'; cx.lineWidth = 2; cx.strokeRect(x0, y0, S, S);
      const t = Array.from({ length: Math.min(n, 5) }, (_, k) => `1/${2 ** (k + 1)}`).join(' + ');
      suma = `${t}${n > 5 ? ' + …' : ''} = ${f(tot, Math.min(8, n))}`; form = `1 − 1/${f(2 ** n)}`; msg = TX.geo;
      $('#ss-dades').innerHTML = `<div><dt>${TX.suma}</dt><dd>${suma}</dd></div><div><dt>${TX.falta}</dt><dd>1/${f(2 ** n)}</dd></div>`;
      $('#ss-msg').textContent = msg; return;
    }
    $('#ss-dades').innerHTML = `<div><dt>${TX.suma}</dt><dd>${suma}</dd></div><div><dt>${TX.formula}</dt><dd>${form}</dd></div>`;
    $('#ss-msg').textContent = msg;
  }
  function marca() {
    arrel.dataset.tab = E.tab;
    arrel.querySelectorAll('button[data-tab]').forEach(b => { const on = b.dataset.tab === E.tab; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    const r = $('#ss-n'); r.max = E.tab === 'geo' ? 12 : E.tab === 'cubs' ? 7 : 10; if (E.n > +r.max) E.n = +r.max; r.value = E.n;
  }
  arrel.querySelectorAll('button[data-tab]').forEach(b => b.addEventListener('click', () => { E.tab = b.dataset.tab; marca(); pinta(); }));
  $('#ss-n').addEventListener('input', () => { E.n = +$('#ss-n').value; pinta(); });
  $('#ss-juga').addEventListener('click', () => {
    if (E.juga) return; E.n = 1; $('#ss-n').value = 1; pinta();
    E.juga = setInterval(() => { if (E.n >= +$('#ss-n').max) { clearInterval(E.juga); E.juga = null; return; } E.n++; $('#ss-n').value = E.n; pinta(); }, 700);
  });
  new MutationObserver(pinta).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  marca(); pinta();
})();
