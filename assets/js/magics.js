// ─── ELS QUADRATS MÀGICS, al racó «Jocs i curiositats» (/docencia/juegos/cuadrados-magicos/).
// Quatre vistes: omplir el 3×3 amb l'1 al 9 (constant 15), el mètode siamès per a
// costats senars, el quadrat de Dürer (34) i el de la Sagrada Família (33), amb tots
// els grups de quatre caselles que donen la constant.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { ajuda: 'Toca una casilla y después un número. Cada número va una sola vez. Todas las filas, columnas y diagonales tienen que sumar 15.', ok: k => `¡Cuadrado mágico! Llevas ${k} de los 8 que hay (todos son giros y simetrías del mismo).`, ja: 'Este ya lo habías encontrado. Hay 8: busca otro girándolo o reflejándolo.', const: 'Constante', pas: n => `Número ${n}`, siam: 'Empieza en el centro de la fila de arriba. Cada número va una casilla arriba y a la derecha (si se sale, entra por el otro lado); si está ocupada, va justo debajo del anterior.', fi: 'Terminado: todas las filas, columnas y diagonales suman lo mismo.', grup: (i, n) => `Grupo ${i} de ${n}`, du: 'Alberto Durero lo grabó en «Melancolía I» (1514): la fecha está en la fila de abajo. Pulsa «Siguiente grupo» para ver los grupos de cuatro casillas que suman 34.', sf: 'Josep Maria Subirachs lo esculpió en la fachada de la Pasión de la Sagrada Família. La constante es 33. Repite el 10 y el 14, y le faltan el 12 y el 16.', grups4: 'Grupos de 4 que suman', totals: 'Grupos de cualquier tamaño' },
    ca: { ajuda: 'Toca una casella i després un número. Cada número hi va una sola vegada. Totes les files, columnes i diagonals han de sumar 15.', ok: k => `Quadrat màgic! En portes ${k} dels 8 que hi ha (tots són girs i simetries del mateix).`, ja: 'Aquest ja l\'havies trobat. N\'hi ha 8: busca\'n un altre girant-lo o reflectint-lo.', const: 'Constant', pas: n => `Número ${n}`, siam: 'Comença al centre de la fila de dalt. Cada número va una casella amunt i a la dreta (si surt, entra per l\'altra banda); si és ocupada, va just a sota de l\'anterior.', fi: 'Acabat: totes les files, columnes i diagonals sumen el mateix.', grup: (i, n) => `Grup ${i} de ${n}`, du: 'Albrecht Dürer el va gravar a «Melancolia I» (1514): la data és a la fila de baix. Prem «Grup següent» per veure els grups de quatre caselles que sumen 34.', sf: 'Josep Maria Subirachs el va esculpir a la façana de la Passió de la Sagrada Família. La constant és 33. Repeteix el 10 i el 14, i li falten el 12 i el 16.', grups4: 'Grups de 4 que sumen', totals: 'Grups de qualsevol mida' },
    en: { ajuda: 'Tap a square and then a number. Each number goes in once. Every row, column and diagonal must add up to 15.', ok: k => `Magic square! You have ${k} of the 8 there are (all rotations and reflections of the same one).`, ja: 'You had already found this one. There are 8: find another by rotating or reflecting it.', const: 'Constant', pas: n => `Number ${n}`, siam: 'Start in the middle of the top row. Each number goes one square up and to the right (if it leaves the square, it comes in on the other side); if that square is taken, it goes just below the previous one.', fi: 'Finished: every row, column and diagonal adds up to the same.', grup: (i, n) => `Group ${i} of ${n}`, du: 'Albrecht Dürer engraved it in “Melencolia I” (1514): the date is in the bottom row. Press “Next group” to see the groups of four squares that add up to 34.', sf: 'Josep Maria Subirachs carved it on the Passion façade of the Sagrada Família. The constant is 33. It repeats 10 and 14, and 12 and 16 are missing.', grups4: 'Groups of 4 adding up to', totals: 'Groups of any size' },
  };
  const TX = TT[L] || TT.es;
  const DURER = [16, 3, 2, 13, 5, 10, 11, 8, 9, 6, 7, 12, 4, 15, 14, 1];
  const SUBI = [1, 14, 14, 4, 11, 7, 6, 9, 8, 10, 10, 5, 13, 2, 3, 15];
  const linies = n => {
    const r = []; for (let i = 0; i < n; i++) { r.push([...Array(n)].map((_, j) => i * n + j)); r.push([...Array(n)].map((_, j) => j * n + i)); }
    r.push([...Array(n)].map((_, j) => j * n + j)); r.push([...Array(n)].map((_, j) => j * n + n - 1 - j)); return r;
  };
  function siames(n) {
    const Q = new Array(n * n).fill(0), ordre = []; let r = 0, c = (n - 1) / 2;
    for (let k = 1; k <= n * n; k++) {
      Q[r * n + c] = k; ordre.push(r * n + c);
      const r2 = (r - 1 + n) % n, c2 = (c + 1) % n;
      if (Q[r2 * n + c2]) r = (r + 1) % n; else { r = r2; c = c2; }
    }
    return { Q, ordre };
  }
  // Els grups de 4 caselles que sumen k: primer els que es veuen (files, columnes…).
  function grups(q, k) {
    const g = [];
    for (let a = 0; a < 16; a++) for (let b = a + 1; b < 16; b++) for (let c = b + 1; c < 16; c++) for (let d = c + 1; d < 16; d++) if (q[a] + q[b] + q[c] + q[d] === k) g.push([a, b, c, d]);
    const vistos = [...linies(4), [0, 3, 12, 15], [5, 6, 9, 10], [0, 1, 4, 5], [2, 3, 6, 7], [8, 9, 12, 13], [10, 11, 14, 15]].map(x => x.slice().sort((p, q2) => p - q2).join());
    const pes = x => { const i = vistos.indexOf(x.join()); return i < 0 ? 99 : i; };
    return g.sort((x, y) => pes(x) - pes(y));
  }
  function totsSubconjunts(q, k) { let n = 0; for (let s = 1; s < 1 << q.length; s++) { let t = 0; for (let i = 0; i < q.length; i++) if (s >> i & 1) t += q[i]; if (t === k) n++; } return n; }
  if (typeof module !== 'undefined') { module.exports = { siames, grups, linies, totsSubconjunts, DURER, SUBI }; return; }

  const arrel = document.getElementById('magics');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const E = { tab: 'lo', Q: new Array(9).fill(0), sel: -1, vistos: new Set(), n: 3, k: 0, rel: null, g: 0 };
  function graella(el, n, vals, opts = {}) {
    el.style.setProperty('--n', n); el.innerHTML = '';
    vals.forEach((v, i) => {
      const b = document.createElement(opts.clic ? 'button' : 'span'); if (opts.clic) b.type = 'button';
      b.className = 'mg-c' + (opts.on && opts.on.includes(i) ? ' on' : '') + (i === opts.sel ? ' sel' : '') + (opts.nou === i ? ' nou' : '');
      b.textContent = v || ''; if (opts.clic) b.addEventListener('click', () => opts.clic(i));
      el.appendChild(b);
    });
  }
  // ── 3×3
  function pintaLo() {
    graella($('#mg-lo'), 3, E.Q, { clic: i => { E.sel = i; pintaLo(); }, sel: E.sel });
    const s = linies(3).map(l => l.reduce((t, i) => t + E.Q[i], 0)), ple = E.Q.every(Boolean);
    $('#mg-sumes').innerHTML = s.map((x, i) => `<span class="${x === 15 ? 'ok' : ''}">${['F1', 'C1', 'F2', 'C2', 'F3', 'C3', '↘', '↙'][i]} = ${x}</span>`).join('');
    const m = $('#mg-msg'), magic = ple && s.every(x => x === 15);
    if (magic) { const k = E.Q.join(); const ja = E.vistos.has(k); E.vistos.add(k); m.textContent = ja ? TX.ja : TX.ok(E.vistos.size); m.className = 'kb-msg ok'; }
    else { m.textContent = TX.ajuda; m.className = 'kb-msg'; }
    $('#mg-teclat').querySelectorAll('button').forEach(b => { const v = +b.dataset.v; b.classList.toggle('usat', v > 0 && E.Q.includes(v)); });
  }
  $('#mg-teclat').querySelectorAll('button').forEach(b => b.addEventListener('click', () => {
    if (E.sel < 0) return; const v = +b.dataset.v;
    if (v) { const j = E.Q.indexOf(v); if (j >= 0) E.Q[j] = 0; }
    E.Q[E.sel] = v; E.sel = E.Q.indexOf(0); pintaLo();
  }));
  $('#mg-buida').addEventListener('click', () => { E.Q.fill(0); E.sel = 0; pintaLo(); });
  // ── Mètode siamès
  function pintaSi() {
    const { Q, ordre } = siames(E.n), vis = Q.map((v, i) => ordre.indexOf(i) < E.k ? v : 0);
    graella($('#mg-si'), E.n, vis, { nou: E.k ? ordre[E.k - 1] : -1 });
    const m = $('#mg-si-msg'), C = E.n * (E.n * E.n + 1) / 2;
    $('#mg-si-dades').innerHTML = `<div><dt>${TX.const}</dt><dd>${C}</dd></div><div><dt>n²</dt><dd>${E.k} / ${E.n * E.n}</dd></div>`;
    m.textContent = E.k === E.n * E.n ? TX.fi : TX.siam; m.className = 'kb-msg' + (E.k === E.n * E.n ? ' ok' : '');
  }
  const para = () => { clearInterval(E.rel); E.rel = null; };
  $('#mg-si-pas').addEventListener('click', () => { para(); if (E.k < E.n * E.n) E.k++; pintaSi(); });
  $('#mg-si-juga').addEventListener('click', () => { para(); if (E.k >= E.n * E.n) E.k = 0; E.rel = setInterval(() => { E.k++; pintaSi(); if (E.k >= E.n * E.n) para(); }, E.n > 5 ? 180 : 450); });
  arrel.querySelectorAll('button[data-n]').forEach(b => b.addEventListener('click', () => {
    para(); E.n = +b.dataset.n; E.k = 0;
    arrel.querySelectorAll('button[data-n]').forEach(x => { const on = x === b; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); });
    pintaSi();
  }));
  // ── Dürer i Sagrada Família
  const G = { du: grups(DURER, 34), sf: grups(SUBI, 33) }, TOTS = {};
  function pintaQ() {
    const t = E.tab, q = t === 'du' ? DURER : SUBI, k = t === 'du' ? 34 : 33, g = G[t];
    graella($('#mg-q'), 4, q, { on: g[E.g] });
    if (!TOTS[t]) TOTS[t] = totsSubconjunts(q, k);
    $('#mg-q-dades').innerHTML = `<div><dt>${TX.const}</dt><dd>${k}</dd></div><div><dt>${TX.grups4} ${k}</dt><dd>${g.length}</dd></div><div><dt>${TX.totals}</dt><dd>${TOTS[t].toLocaleString(LOC)}</dd></div>`;
    $('#mg-q-msg').textContent = `${TX.grup(E.g + 1, g.length)}: ${g[E.g].map(i => q[i]).join(' + ')} = ${k}`;
    $('#mg-q-txt').textContent = t === 'du' ? TX.du : TX.sf;
  }
  $('#mg-q-seg').addEventListener('click', () => { E.g = (E.g + 1) % G[E.tab].length; pintaQ(); });
  $('#mg-q-ant').addEventListener('click', () => { E.g = (E.g - 1 + G[E.tab].length) % G[E.tab].length; pintaQ(); });
  function marca() {
    arrel.dataset.tab = E.tab;
    arrel.querySelectorAll('button[data-tab]').forEach(b => { const on = b.dataset.tab === E.tab; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    para();
    if (E.tab === 'lo') pintaLo(); else if (E.tab === 'si') pintaSi(); else { E.g = 0; pintaQ(); }
  }
  arrel.querySelectorAll('button[data-tab]').forEach(b => b.addEventListener('click', () => { E.tab = b.dataset.tab; marca(); }));
  arrel.querySelector('button[data-n="3"]').classList.add('on');
  E.sel = 0; marca();
})();
