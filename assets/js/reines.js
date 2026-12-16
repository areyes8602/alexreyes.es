// ─── LES VUIT REINES, al racó «Jocs i curiositats» (/docencia/juegos/ocho-reinas/).
// Posar n reines en un tauler n×n sense que cap n'ataqui una altra. Dues vistes:
// jugar (es marquen les caselles atacades) i mirar com treballa la tornada enrere
// (backtracking) fila a fila, pas a pas, comptant les solucions que troba.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { reines: 'Reinas', atacs: 'Parejas que se atacan', trobades: 'Soluciones que has encontrado', total: 'Soluciones en total', passos: 'Pasos', sols: 'Soluciones encontradas', ajuda: n => `Toca una casilla para poner o quitar una reina. Coloca ${n} sin que ninguna ataque a otra (ni en fila, ni en columna, ni en diagonal).`, ok: (k, t) => `¡Solución! Llevas ${k} de ${t} distintas.`, ja: 'Esta solución ya la habías encontrado. Busca otra.', prova: (r, c) => `Fila ${r + 1}: pruebo la columna ${c + 1}…`, ko: 'atacada, siguiente columna.', bo: 'libre: pongo la reina y paso a la fila siguiente.', torna: 'No cabe en ninguna columna: vuelvo atrás y muevo la reina de la fila anterior.', sol: k => `¡Solución n.º ${k}!`, fi: t => `Terminado: ha probado todas las posibilidades y hay ${t} soluciones.` },
    ca: { reines: 'Reines', atacs: 'Parelles que s\'ataquen', trobades: 'Solucions que has trobat', total: 'Solucions en total', passos: 'Passos', sols: 'Solucions trobades', ajuda: n => `Toca una casella per posar o treure una reina. Col·loca'n ${n} sense que cap n'ataqui una altra (ni en fila, ni en columna, ni en diagonal).`, ok: (k, t) => `Solució! En portes ${k} de ${t} diferents.`, ja: 'Aquesta solució ja l\'havies trobada. Busca\'n una altra.', prova: (r, c) => `Fila ${r + 1}: provo la columna ${c + 1}…`, ko: 'atacada, columna següent.', bo: 'lliure: hi poso la reina i passo a la fila següent.', torna: 'No hi cap a cap columna: torno enrere i moc la reina de la fila anterior.', sol: k => `Solució núm. ${k}!`, fi: t => `Acabat: ha provat totes les possibilitats i hi ha ${t} solucions.` },
    en: { reines: 'Queens', atacs: 'Pairs attacking each other', trobades: 'Solutions you have found', total: 'Solutions in total', passos: 'Steps', sols: 'Solutions found', ajuda: n => `Tap a square to place or remove a queen. Place ${n} so that none attacks another (not in a row, a column or a diagonal).`, ok: (k, t) => `Solution! You have ${k} of ${t} different ones.`, ja: 'You had already found this solution. Look for another.', prova: (r, c) => `Row ${r + 1}: trying column ${c + 1}…`, ko: 'attacked, next column.', bo: 'free: I place the queen and move to the next row.', torna: 'It fits in no column: I go back and move the queen in the previous row.', sol: k => `Solution no. ${k}!`, fi: t => `Finished: it has tried every possibility and there are ${t} solutions.` },
  };
  const TX = TT[L] || TT.es;
  const ataca = (a, b) => a[0] === b[0] || a[1] === b[1] || Math.abs(a[0] - b[0]) === Math.abs(a[1] - b[1]);
  function compta(n) {
    let t = 0; const q = [];
    (function rec(r) { if (r === n) { t++; return; } for (let c = 0; c < n; c++) if (q.every((cc, rr) => cc !== c && Math.abs(cc - c) !== r - rr)) { q.push(c); rec(r + 1); q.pop(); } })(0);
    return t;
  }
  // El recorregut, com una seqüència d'esdeveniments per poder-lo ensenyar pas a pas.
  function* recorre(n) {
    const q = [];
    function* rec(r) {
      if (r === n) { yield { t: 'sol', q: q.slice() }; return; }
      for (let c = 0; c < n; c++) {
        const ok = q.every((cc, rr) => cc !== c && Math.abs(cc - c) !== r - rr);
        yield { t: 'prova', r, c, ok, q: q.slice() };
        if (ok) { q.push(c); yield* rec(r + 1); q.pop(); }
      }
      if (r > 0) yield { t: 'torna', q: q.slice() };
    }
    yield* rec(0); yield { t: 'fi', q: [] };
  }
  if (typeof module !== 'undefined') { module.exports = { compta, recorre, ataca }; return; }

  const arrel = document.getElementById('reines');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#rn-cv'), cx = cv.getContext('2d'); const CW = cv.width = 640, CH = cv.height = 640;
  const TOT = {}; const total = n => TOT[n] || (TOT[n] = compta(n));
  const E = { n: 8, tab: 'juga', Q: [], vistes: new Set(), gen: null, ev: null, passos: 0, sols: 0, rel: null };
  function corona(x, y, s, col) {
    cx.fillStyle = col; cx.beginPath();
    cx.moveTo(x - s * 0.38, y + s * 0.28); cx.lineTo(x - s * 0.44, y - s * 0.22); cx.lineTo(x - s * 0.2, y + 0.02 * s); cx.lineTo(x, y - s * 0.34);
    cx.lineTo(x + s * 0.2, y + 0.02 * s); cx.lineTo(x + s * 0.44, y - s * 0.22); cx.lineTo(x + s * 0.38, y + s * 0.28); cx.closePath(); cx.fill();
    cx.fillRect(x - s * 0.38, y + s * 0.3, s * 0.76, s * 0.1);
  }
  function pinta() {
    const dk = document.documentElement.dataset.theme === 'dark', n = E.n, S = CW / n;
    cx.clearRect(0, 0, CW, CH);
    let Q, prova = null;
    if (E.tab === 'juga') Q = E.Q; else { Q = E.ev ? E.ev.q.map((c, r) => [r, c]) : []; if (E.ev && E.ev.t === 'prova') prova = E.ev; }
    for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) {
      const at = E.tab === 'juga' && Q.some(q => ataca(q, [r, c]) && !(q[0] === r && q[1] === c));
      cx.fillStyle = (r + c) % 2 ? (dk ? '#3b3b3e' : '#c9b79c') : (dk ? '#57575b' : '#f0e6d4'); cx.fillRect(c * S, r * S, S, S);
      if (at) { cx.fillStyle = 'rgba(220,38,38,0.22)'; cx.fillRect(c * S, r * S, S, S); }
    }
    if (prova) { cx.fillStyle = prova.ok ? 'rgba(22,163,74,0.45)' : 'rgba(220,38,38,0.45)'; cx.fillRect(prova.c * S, prova.r * S, S, S); }
    Q.forEach(q => {
      const mal = E.tab === 'juga' && Q.some(p => p !== q && ataca(p, q));
      corona(q[1] * S + S / 2, q[0] * S + S / 2, S * 0.9, mal ? '#dc2626' : (dk ? '#f5f5f5' : '#1f2937'));
    });
  }
  const clau = Q => Q.slice().sort((a, b) => a[0] - b[0]).map(q => q[1]).join(',');
  function infoJoc() {
    const n = E.n, Q = E.Q; let at = 0;
    for (let i = 0; i < Q.length; i++) for (let j = i + 1; j < Q.length; j++) if (ataca(Q[i], Q[j])) at++;
    const sol = Q.length === n && !at, m = $('#rn-msg');
    let ja = false; if (sol) { const k = clau(Q); ja = E.vistes.has(k); E.vistes.add(k); }
    $('#rn-dades').innerHTML = `<div><dt>${TX.reines}</dt><dd>${Q.length} / ${n}</dd></div><div><dt>${TX.atacs}</dt><dd>${at}</dd></div><div><dt>${TX.trobades}</dt><dd>${E.vistes.size}</dd></div><div><dt>${TX.total}</dt><dd>${total(n).toLocaleString(LOC)}</dd></div>`;
    if (sol) { m.textContent = ja ? TX.ja : TX.ok(E.vistes.size, total(n)); m.className = 'kb-msg ok'; }
    else { m.textContent = TX.ajuda(n); m.className = 'kb-msg'; }
  }
  function infoBt() {
    const ev = E.ev, m = $('#rn-msg');
    $('#rn-dades').innerHTML = `<div><dt>${TX.passos}</dt><dd>${E.passos.toLocaleString(LOC)}</dd></div><div><dt>${TX.sols}</dt><dd>${E.sols} / ${total(E.n)}</dd></div>`;
    m.className = 'kb-msg' + (ev && ev.t === 'sol' ? ' ok' : '');
    m.textContent = !ev ? '' : ev.t === 'prova' ? `${TX.prova(ev.r, ev.c)} ${ev.ok ? TX.bo : TX.ko}` : ev.t === 'torna' ? TX.torna : ev.t === 'sol' ? TX.sol(E.sols) : TX.fi(total(E.n));
  }
  function pas() {
    if (!E.gen) E.gen = recorre(E.n);
    const r = E.gen.next(); if (r.done) return false;
    E.ev = r.value; E.passos++; if (E.ev.t === 'sol') E.sols++;
    pinta(); infoBt(); return E.ev.t !== 'fi';
  }
  function para() { clearTimeout(E.rel); E.rel = null; $('#rn-juga').classList.remove('on'); }
  function corre() {
    const v = +$('#rn-vel').value, ms = [600, 250, 80, 20, 1][v - 1];
    const bucle = () => {
      let segueix = true;
      if (v === 5) { for (let i = 0; i < 40 && segueix; i++) { segueix = pas(); if (E.ev.t === 'sol') break; } } else segueix = pas();
      if (segueix) E.rel = setTimeout(bucle, E.ev.t === 'sol' ? Math.max(ms, 700) : ms); else para();
    };
    bucle();
  }
  function reinicia() { para(); E.Q = []; E.gen = null; E.ev = null; E.passos = 0; E.sols = 0; pinta(); E.tab === 'juga' ? infoJoc() : infoBt(); }
  function marca() {
    arrel.dataset.tab = E.tab;
    arrel.querySelectorAll('button[data-tab]').forEach(b => { const on = b.dataset.tab === E.tab; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    arrel.querySelectorAll('button[data-n]').forEach(b => { const on = +b.dataset.n === E.n; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
  }
  arrel.querySelectorAll('button[data-tab]').forEach(b => b.addEventListener('click', () => { E.tab = b.dataset.tab; marca(); reinicia(); }));
  arrel.querySelectorAll('button[data-n]').forEach(b => b.addEventListener('click', () => { E.n = +b.dataset.n; E.vistes = new Set(); marca(); reinicia(); }));
  cv.addEventListener('pointerdown', ev => {
    if (E.tab !== 'juga') return;
    const r0 = cv.getBoundingClientRect(), S = CW / E.n, c = Math.floor((ev.clientX - r0.left) * CW / r0.width / S), r = Math.floor((ev.clientY - r0.top) * CH / r0.height / S);
    const i = E.Q.findIndex(q => q[0] === r && q[1] === c);
    if (i >= 0) E.Q.splice(i, 1); else E.Q.push([r, c]);
    pinta(); infoJoc();
  });
  $('#rn-buida').addEventListener('click', reinicia);
  $('#rn-pas').addEventListener('click', () => { para(); pas(); });
  $('#rn-juga').addEventListener('click', () => { if (E.rel) { para(); return; } $('#rn-juga').classList.add('on'); corre(); });
  $('#rn-vel').addEventListener('input', () => { if (E.rel) { para(); $('#rn-juga').classList.add('on'); corre(); } });
  new MutationObserver(pinta).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  marca(); reinicia();
})();
