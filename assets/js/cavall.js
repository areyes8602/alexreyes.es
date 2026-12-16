// ─── EL SALT DEL CAVALL, al racó «Jocs i curiositats» (/docencia/juegos/salto-caballo/).
// Passar amb el cavall per totes les caselles del tauler una sola vegada. Es juga a
// mà o es deixa acabar amb la regla de Warnsdorff (anar sempre a la casella amb menys
// sortides), amb tornada enrere si cal. En taulers senars, la paritat de colors mana.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const TT = {
    es: { fet: 'Casillas recorridas', sort: 'Saltos posibles ahora', ajuda: 'Toca una casilla para colocar el caballo. Después, salta a una de las casillas marcadas.', sense: (k, N) => `Sin salidas: has recorrido ${k} de ${N} casillas. Deshaz algún salto o deja que lo termine Warnsdorff.`, ok: 'Recorrido completo: el caballo ha pasado por todas las casillas.', tancat: ' Y además es cerrado: desde la última casilla se vuelve a la primera de un salto.', paritat: 'Desde aquí no hay recorrido: en un tablero impar hay una casilla más de un color, y el caballo cambia de color en cada salto. Hay que empezar en una casilla del color de las esquinas.', cap: 'No se ha encontrado ningún recorrido desde esta posición. Deshaz algunos saltos y vuelve a probar.' },
    ca: { fet: 'Caselles recorregudes', sort: 'Salts possibles ara', ajuda: 'Toca una casella per posar-hi el cavall. Després, salta a una de les caselles marcades.', sense: (k, N) => `Sense sortides: has recorregut ${k} de ${N} caselles. Desfés algun salt o deixa que l'acabi Warnsdorff.`, ok: 'Recorregut complet: el cavall ha passat per totes les caselles.', tancat: ' I a més és tancat: des de l\'última casella es torna a la primera d\'un salt.', paritat: 'Des d\'aquí no hi ha recorregut: en un tauler senar hi ha una casella més d\'un color, i el cavall canvia de color a cada salt. Cal començar en una casella del color de les cantonades.', cap: 'No s\'ha trobat cap recorregut des d\'aquesta posició. Desfés alguns salts i torna-ho a provar.' },
    en: { fet: 'Squares visited', sort: 'Possible jumps now', ajuda: 'Tap a square to place the knight. Then jump to one of the marked squares.', sense: (k, N) => `No way out: you have visited ${k} of ${N} squares. Undo a jump or let Warnsdorff finish it.`, ok: 'Complete tour: the knight has visited every square.', tancat: ' And it is closed: from the last square one jump takes you back to the first.', paritat: 'There is no tour from here: on an odd board one colour has one more square, and the knight changes colour on every jump. You must start on a square the colour of the corners.', cap: 'No tour was found from this position. Undo a few jumps and try again.' },
  };
  const TX = TT[L] || TT.es;
  const SALTS = [[1, 2], [2, 1], [2, -1], [1, -2], [-1, -2], [-2, -1], [-2, 1], [-1, 2]];
  const salts = (n, [r, c], vist) => SALTS.map(([a, b]) => [r + a, c + b]).filter(([x, y]) => x >= 0 && y >= 0 && x < n && y < n && !vist[x * n + y]);
  // Warnsdorff amb tornada enrere: les sortides s'ordenen per les seves sortides i, si empaten,
  // primer la més allunyada del centre.
  function acaba(n, cami, limit = 200000) {
    // Tres maneres de desempatar; si una s'encalla massa, es prova la següent.
    for (const k of [1, -1, 0]) { const P = prova(n, cami, limit / 3, k); if (P) return P; }
    return null;
  }
  function prova(n, cami, limit, desempat) {
    const vist = new Array(n * n).fill(false); cami.forEach(([r, c]) => { vist[r * n + c] = true; });
    const P = cami.slice(); let nodes = 0;
    function rec() {
      if (P.length === n * n) return true;
      if (++nodes > limit) return false;
      const op = salts(n, P[P.length - 1], vist).map(q => [q, salts(n, q, vist).length, -desempat * Math.hypot(q[0] - (n - 1) / 2, q[1] - (n - 1) / 2)]).sort((a, b) => a[1] - b[1] || a[2] - b[2]);
      for (const [q] of op) {
        vist[q[0] * n + q[1]] = true; P.push(q);
        if (rec()) return true;
        P.pop(); vist[q[0] * n + q[1]] = false;
      }
      return false;
    }
    return rec() ? P : null;
  }
  if (typeof module !== 'undefined') { module.exports = { acaba, salts }; return; }

  const arrel = document.getElementById('cavall');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#cv-cv'), cx = cv.getContext('2d'); const CW = cv.width = 640, CH = cv.height = 640;
  const E = { n: 8, P: [], anim: null, msg: null };
  const vistArr = () => { const v = new Array(E.n * E.n).fill(false); E.P.forEach(([r, c]) => { v[r * E.n + c] = true; }); return v; };
  function pinta() {
    const dk = document.documentElement.dataset.theme === 'dark', n = E.n, S = CW / n, vist = vistArr();
    cx.clearRect(0, 0, CW, CH);
    for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) {
      cx.fillStyle = (r + c) % 2 ? (dk ? '#3b3b3e' : '#c9b79c') : (dk ? '#57575b' : '#f0e6d4'); cx.fillRect(c * S, r * S, S, S);
      if (vist[r * n + c]) { cx.fillStyle = dk ? 'rgba(95,195,173,0.35)' : 'rgba(15,118,110,0.22)'; cx.fillRect(c * S, r * S, S, S); }
    }
    cx.strokeStyle = dk ? '#7dd3c0' : '#0f766e'; cx.lineWidth = 2.5; cx.beginPath();
    E.P.forEach(([r, c], i) => { const x = c * S + S / 2, y = r * S + S / 2; i ? cx.lineTo(x, y) : cx.moveTo(x, y); }); cx.stroke();
    cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.font = `600 ${Math.round(S * 0.3)}px system-ui, sans-serif`;
    E.P.forEach(([r, c], i) => { if (i === E.P.length - 1) return; cx.fillStyle = dk ? '#eee' : '#0b3b36'; cx.fillText(i + 1, c * S + S / 2, r * S + S / 2); });
    const ult = E.P[E.P.length - 1];
    if (ult) {
      const op = salts(n, ult, vist);
      op.forEach(([r, c]) => {
        cx.fillStyle = dk ? 'rgba(250,204,21,0.45)' : 'rgba(234,179,8,0.45)'; cx.fillRect(c * S + 3, r * S + 3, S - 6, S - 6);
        if ($('#cv-pistes').checked) { cx.fillStyle = dk ? '#fff' : '#713f12'; cx.font = `700 ${Math.round(S * 0.34)}px system-ui, sans-serif`; cx.fillText(salts(n, [r, c], vist).length - 0, c * S + S / 2, r * S + S / 2); }
      });
      const x = ult[1] * S + S / 2, y = ult[0] * S + S / 2;
      cx.fillStyle = dk ? '#f5f5f5' : '#1f2937'; cx.beginPath(); cx.arc(x, y, S * 0.34, 0, 2 * Math.PI); cx.fill();
      cx.fillStyle = dk ? '#1f2937' : '#fff'; cx.font = `700 ${Math.round(S * 0.34)}px system-ui, sans-serif`; cx.fillText(E.P.length, x, y + 1);
    }
  }
  function info() {
    const n = E.n, N = n * n, k = E.P.length, m = $('#cv-msg'), ult = E.P[k - 1];
    const op = ult ? salts(n, ult, vistArr()).length : '—';
    $('#cv-dades').innerHTML = `<div><dt>${TX.fet}</dt><dd>${k} / ${N}</dd></div><div><dt>${TX.sort}</dt><dd>${op}</dd></div>`;
    if (E.msg) { m.textContent = E.msg; m.className = 'kb-msg ko'; return; }
    if (k === N) {
      const [a, b] = E.P[0], tancat = SALTS.some(([x, y]) => ult[0] + x === a && ult[1] + y === b);
      m.textContent = TX.ok + (tancat ? TX.tancat : ''); m.className = 'kb-msg ok';
    } else if (k && !op) { m.textContent = TX.sense(k, N); m.className = 'kb-msg ko'; }
    else { m.textContent = TX.ajuda; m.className = 'kb-msg'; }
  }
  const tot = () => { pinta(); info(); };
  function para() { clearInterval(E.anim); E.anim = null; }
  cv.addEventListener('pointerdown', ev => {
    para(); E.msg = null;
    const r0 = cv.getBoundingClientRect(), S = CW / E.n, c = Math.floor((ev.clientX - r0.left) * CW / r0.width / S), r = Math.floor((ev.clientY - r0.top) * CH / r0.height / S);
    if (!E.P.length) { E.P = [[r, c]]; tot(); return; }
    if (salts(E.n, E.P[E.P.length - 1], vistArr()).some(q => q[0] === r && q[1] === c)) { E.P.push([r, c]); tot(); }
  });
  $('#cv-desfes').addEventListener('click', () => { para(); E.msg = null; E.P.pop(); tot(); });
  $('#cv-reinicia').addEventListener('click', () => { para(); E.msg = null; E.P = []; tot(); });
  $('#cv-pistes').addEventListener('change', pinta);
  $('#cv-warns').addEventListener('click', () => {
    para(); E.msg = null;
    const n = E.n; if (!E.P.length) E.P = [[0, 0]];
    const [r, c] = E.P[0];
    if (n % 2 && (r + c) % 2) { E.msg = TX.paritat; tot(); return; }
    // Si el camí d'ara no té sortida, es desfà fins que en tingui.
    let P = null, base = E.P.slice();
    while (base.length && !(P = acaba(n, base, 60000))) base.pop();
    if (!P) { E.msg = TX.cap; tot(); return; }
    E.P = base.slice(); tot();
    E.anim = setInterval(() => { if (E.P.length >= P.length) { para(); return; } E.P.push(P[E.P.length]); tot(); }, n > 6 ? 90 : 160);
  });
  arrel.querySelectorAll('button[data-n]').forEach(b => b.addEventListener('click', () => {
    para(); E.n = +b.dataset.n; E.P = []; E.msg = null;
    arrel.querySelectorAll('button[data-n]').forEach(x => { const on = x === b; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); });
    tot();
  }));
  arrel.querySelector('button[data-n="8"]').classList.add('on');
  new MutationObserver(pinta).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  tot();
})();
