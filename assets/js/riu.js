// ─── EL LLOP, LA CABRA I LA COL, al racó «Jocs i curiositats» (/docencia/juegos/lobo-cabra-col/).
// El barquer ha de passar el riu amb un llop, una cabra i una col, i a la barca
// només hi cap una cosa. Cada estat és qui és a cada riba (4 bits); sota el joc es
// dibuixa el graf dels 10 estats possibles, amb el camí que s'ha fet.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const TT = {
    es: { noms: ['Barquero', 'Lobo', 'Cabra', 'Col'], esq: 'Orilla izquierda', dre: 'Orilla derecha', barca: 'Barca', buida: 'vacía', viatges: 'Viajes', min: 'Mínimo', ajuda: 'Toca algo de la orilla del barquero para subirlo a la barca (cabe una sola cosa) y pulsa «Cruzar».', llop: 'El lobo se ha comido la cabra. Deshaz el viaje.', col: 'La cabra se ha comido la col. Deshaz el viaje.', fi: n => n === 7 ? '¡Todos al otro lado en 7 viajes, el mínimo!' : `¡Todos al otro lado! En ${n} viajes; se puede en 7.`, graf: 'Los 10 estados posibles. Cada línea es un viaje. Tu camino, en color.' },
    ca: { noms: ['Barquer', 'Llop', 'Cabra', 'Col'], esq: 'Riba esquerra', dre: 'Riba dreta', barca: 'Barca', buida: 'buida', viatges: 'Viatges', min: 'Mínim', ajuda: 'Toca alguna cosa de la riba del barquer per pujar-la a la barca (només n\'hi cap una) i prem «Creua».', llop: 'El llop s\'ha menjat la cabra. Desfés el viatge.', col: 'La cabra s\'ha menjat la col. Desfés el viatge.', fi: n => n === 7 ? 'Tots a l\'altra banda en 7 viatges, el mínim!' : `Tots a l'altra banda! En ${n} viatges; es pot fer en 7.`, graf: 'Els 10 estats possibles. Cada línia és un viatge. El teu camí, en color.' },
    en: { noms: ['Boatman', 'Wolf', 'Goat', 'Cabbage'], esq: 'Left bank', dre: 'Right bank', barca: 'Boat', buida: 'empty', viatges: 'Crossings', min: 'Minimum', ajuda: 'Tap something on the boatman\'s bank to put it in the boat (only one fits) and press “Cross”.', llop: 'The wolf has eaten the goat. Undo the crossing.', col: 'The goat has eaten the cabbage. Undo the crossing.', fi: n => n === 7 ? 'Everyone across in 7 crossings, the minimum!' : `Everyone across! In ${n} crossings; it can be done in 7.`, graf: 'The 10 possible states. Each line is a crossing. Your path, in colour.' },
  };
  const TX = TT[L] || TT.es;
  // Bits: 8 barquer, 4 llop, 2 cabra, 1 col. Un bit a 1 vol dir riba dreta.
  const BIT = [8, 4, 2, 1], COL = ['#475569', '#7c6f64', '#e9a23b', '#4d9a4d'];
  const costat = (s, b) => (s & b) ? 1 : 0;
  function perill(s) {
    const f = costat(s, 8), c = costat(s, 2);
    if (c !== f && costat(s, 4) === c) return 'llop';
    if (c !== f && costat(s, 1) === c) return 'col';
    return null;
  }
  const valids = Array.from({ length: 16 }, (_, s) => s).filter(s => !perill(s));
  const veins = s => [0, 4, 2, 1].filter(b => !b || costat(s, b) === costat(s, 8)).map(b => s ^ 8 ^ b);
  function bfs(a, b) {
    const ant = { [a]: -1 }, q = [a];
    while (q.length) { const s = q.shift(); if (s === b) break; for (const t of veins(s)) if (!perill(t) && !(t in ant)) { ant[t] = s; q.push(t); } }
    const cami = []; for (let s = b; s !== -1; s = ant[s]) cami.unshift(s); return cami;
  }
  if (typeof module !== 'undefined') { module.exports = { perill, valids, veins, bfs }; return; }

  const arrel = document.getElementById('riu');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const E = { s: 0, barca: 0, hist: [0], perdut: null };
  function pintaEscena() {
    const f = costat(E.s, 8), perdut = E.perdut;
    ['#rc-e', '#rc-d'].forEach((id, banda) => {
      const el = $(id); el.innerHTML = '';
      BIT.forEach((b, i) => {
        if (costat(E.s, b) !== banda || (E.barca === b && !perdut)) return;
        if (b === 8 && !perdut) return;
        const bt = document.createElement('button'); bt.type = 'button'; bt.className = 'rc-it'; bt.style.setProperty('--c', COL[i]);
        bt.innerHTML = `<i></i>${TX.noms[i]}`;
        bt.disabled = b === 8 || banda !== f || !!perdut;
        bt.addEventListener('click', () => { E.barca = b; pinta(); });
        el.appendChild(bt);
      });
    });
    const bc = $('#rc-barca'); bc.dataset.costat = f; bc.innerHTML = '';
    if (!perdut) {
      [8, E.barca].filter(Boolean).forEach(b => {
        const i = BIT.indexOf(b), bt = document.createElement('button'); bt.type = 'button'; bt.className = 'rc-it'; bt.style.setProperty('--c', COL[i]);
        bt.innerHTML = `<i></i>${TX.noms[i]}`; bt.disabled = b === 8;
        bt.addEventListener('click', () => { E.barca = 0; pinta(); });
        bc.appendChild(bt);
      });
    }
    $('#rc-creua').disabled = !!perdut || E.s === 15;
    $('#rc-desfes').disabled = E.hist.length < 2;
  }
  // El graf: cada estat vàlid a la columna de la seva distància a l'inici.
  const cv = $('#rc-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 300;
  const dist = {}; { const q = [0]; dist[0] = 0; while (q.length) { const s = q.shift(); for (const t of veins(s)) if (!perill(t) && !(t in dist)) { dist[t] = dist[s] + 1; q.push(t); } } }
  const POS = {}; { const per = {}; valids.forEach(s => (per[dist[s]] = per[dist[s]] || []).push(s)); Object.entries(per).forEach(([d, ss]) => ss.forEach((s, k) => { POS[s] = [70 + d * 108, CH / 2 + (ss.length === 1 ? 0 : (k ? 70 : -70))]; })); }
  function node(s, on, act) {
    const dk = document.documentElement.dataset.theme === 'dark', [x, y] = POS[s], w = 64, h = 40;
    cx.fillStyle = act ? (dk ? '#21403a' : '#d9f2ec') : (dk ? '#1d1d1f' : '#fff');
    cx.strokeStyle = act ? (dk ? '#5fc3ad' : '#0f766e') : on ? (dk ? '#7dd3c0' : '#15803d') : (dk ? '#555' : '#bbb');
    cx.lineWidth = act ? 3.5 : 2; cx.beginPath(); cx.roundRect(x - w / 2, y - h / 2, w, h, 8); cx.fill(); cx.stroke();
    cx.strokeStyle = '#8ecae6'; cx.lineWidth = 3; cx.beginPath(); cx.moveTo(x, y - h / 2 + 4); cx.lineTo(x, y + h / 2 - 4); cx.stroke();
    BIT.forEach((b, i) => { const dx = costat(s, b) ? 16 : -16, dy = -12 + i * 8; cx.fillStyle = COL[i]; cx.beginPath(); cx.arc(x + dx + (i % 2 ? 5 : -5), y + dy + 2, 5, 0, 2 * Math.PI); cx.fill(); });
  }
  function pintaGraf() {
    const dk = document.documentElement.dataset.theme === 'dark';
    cx.clearRect(0, 0, CW, CH);
    const fet = new Set(); for (let i = 1; i < E.hist.length; i++) { const a = E.hist[i - 1], b = E.hist[i]; if (!perill(a) && !perill(b)) fet.add(Math.min(a, b) + '-' + Math.max(a, b)); }
    for (const s of valids) for (const t of veins(s)) if (t > s && !perill(t)) {
      const on = fet.has(s + '-' + t); cx.strokeStyle = on ? (dk ? '#7dd3c0' : '#15803d') : (dk ? '#444' : '#d4d4d4'); cx.lineWidth = on ? 5 : 2.5;
      cx.beginPath(); cx.moveTo(...POS[s]); cx.lineTo(...POS[t]); cx.stroke();
    }
    const vist = new Set(E.hist);
    for (const s of valids) node(s, vist.has(s), s === E.s && !E.perdut);
  }
  function pinta() {
    pintaEscena(); pintaGraf();
    const n = E.hist.length - 1, m = $('#rc-msg');
    $('#rc-dades').innerHTML = `<div><dt>${TX.viatges}</dt><dd>${n}</dd></div><div><dt>${TX.min}</dt><dd>7</dd></div>`;
    if (E.perdut) { m.textContent = TX[E.perdut]; m.className = 'kb-msg ko'; }
    else if (E.s === 15) { m.textContent = TX.fi(n); m.className = 'kb-msg ok'; }
    else { m.textContent = TX.ajuda; m.className = 'kb-msg'; }
  }
  function creua(b) {
    if (E.perdut || E.s === 15) return;
    E.s = E.s ^ 8 ^ (b === undefined ? E.barca : b); E.barca = 0; E.hist.push(E.s); E.perdut = perill(E.s); pinta();
  }
  $('#rc-creua').addEventListener('click', () => creua());
  $('#rc-desfes').addEventListener('click', () => { if (E.hist.length < 2) return; E.hist.pop(); E.s = E.hist[E.hist.length - 1]; E.perdut = perill(E.s); E.barca = 0; pinta(); });
  let anim = null;
  $('#rc-reinicia').addEventListener('click', () => { clearInterval(anim); E.s = 0; E.barca = 0; E.hist = [0]; E.perdut = null; pinta(); });
  $('#rc-solucio').addEventListener('click', () => {
    clearInterval(anim); E.s = 0; E.barca = 0; E.hist = [0]; E.perdut = null; pinta();
    const c = bfs(0, 15); let i = 1;
    anim = setInterval(() => { if (i >= c.length) { clearInterval(anim); return; } creua((c[i] ^ c[i - 1]) & 7); i++; }, 900);
  });
  $('#rc-graf-t').textContent = TX.graf;
  new MutationObserver(pintaGraf).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  pinta();
})();
