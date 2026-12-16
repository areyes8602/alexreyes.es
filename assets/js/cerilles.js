// ─── LES ESCURADENTS, al racó «Jocs i curiositats» (/docencia/juegos/cerillas/).
// Una igualtat feta amb llumins, com les xifres d'un rellotge digital, que és falsa.
// Cal moure 1 o 2 llumins perquè sigui certa. Els reptes es fabriquen sols: es parteix
// d'una igualtat certa i es mouen llumins fins a una de falsa que no s'arregli amb menys.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const TT = {
    es: { moguts: 'Cerillas movidas', ajuda: k => `La igualdad es falsa. Mueve ${k === 1 ? '1 cerilla' : '2 cerillas'} para que sea cierta: toca una cerilla para cogerla y un hueco para dejarla. El signo = no se toca.`, mes: k => `Solo puedes mover ${k === 1 ? '1 cerilla' : '2 cerillas'}. Devuelve alguna a su sitio.`, encara: 'Así todavía no es cierta. Sigue probando.', mal: 'Así no se lee bien algún número o signo.', ok: '¡Correcto! Ahora la igualdad es cierta.', sol: 'Una solución: en rojo, de dónde salen las cerillas; en verde, adónde van.', mano: 'Tienes una cerilla en la mano: tócale un hueco.' },
    ca: { moguts: 'Llumins moguts', ajuda: k => `La igualtat és falsa. Mou ${k === 1 ? '1 llumí' : '2 llumins'} perquè sigui certa: toca un llumí per agafar-lo i un forat per deixar-lo. El signe = no es toca.`, mes: k => `Només pots moure ${k === 1 ? '1 llumí' : '2 llumins'}. Torna'n algun al seu lloc.`, encara: 'Així encara no és certa. Continua provant.', mal: 'Així algun nombre o signe no es llegeix bé.', ok: 'Correcte! Ara la igualtat és certa.', sol: 'Una solució: en vermell, d\'on surten els llumins; en verd, on van.', mano: 'Tens un llumí a la mà: toca-li un forat.' },
    en: { moguts: 'Matches moved', ajuda: k => `The equation is false. Move ${k === 1 ? '1 match' : '2 matches'} to make it true: tap a match to pick it up and a gap to put it down. The = sign stays.`, mes: k => `You may only move ${k === 1 ? '1 match' : '2 matches'}. Put one back.`, encara: 'It is not true yet. Keep trying.', mal: 'Some number or sign cannot be read like this.', ok: 'Correct! The equation is true now.', sol: 'A solution: in red, where the matches come from; in green, where they go.', mano: 'You are holding a match: tap a gap.' },
  };
  const TX = TT[L] || TT.es;
  // Segments a b c d e f g (bits 0–6), com un rellotge digital.
  const DIG = ['abcdef', 'bc', 'abdeg', 'abcdg', 'bcfg', 'acdfg', 'acdefg', 'abc', 'abcdefg', 'abcdfg']
    .map(s => [...s].reduce((m, ch) => m | 1 << 'abcdefg'.indexOf(ch), 0));
  const DE = {}; DIG.forEach((m, d) => { DE[m] = d; });
  // Una configuració: [A(7), op(2: horitzontal, vertical), B(7), C1(7), (C2(7))] en bits.
  const nd = c => (c.length - 2) / 7;
  function llegeix(c) {
    const dig = i => DE[c.slice(i, i + 7).reduce((m, b, k) => m | (b << k), 0)];
    const A = dig(0), h = c[7], v = c[8], B = dig(9), C = c.length > 16 ? [dig(16), dig(23)] : [dig(16)];
    const op = h && v ? '+' : h && !v ? '-' : null;
    if (A === undefined || B === undefined || C.some(x => x === undefined) || !op || (C.length === 2 && C[0] === 0)) return null;
    return { A, op, B, C: C.length === 2 ? C[0] * 10 + C[1] : C[0] };
  }
  const certa = c => { const r = llegeix(c); return !!r && (r.op === '+' ? r.A + r.B : r.A - r.B) === r.C; };
  const bits = m => Array.from({ length: 7 }, (_, k) => (m >> k) & 1);
  function construeix(A, op, B, C) {
    const cs = C >= 10 ? [Math.floor(C / 10), C % 10] : [C];
    return [...bits(DIG[A]), 1, op === '+' ? 1 : 0, ...bits(DIG[B]), ...cs.flatMap(d => bits(DIG[d]))];
  }
  function mous(c) {
    const out = [];
    for (let i = 0; i < c.length; i++) if (c[i]) for (let j = 0; j < c.length; j++) if (!c[j]) { const n = c.slice(); n[i] = 0; n[j] = 1; out.push(n); }
    return out;
  }
  const dist = (a, b) => a.reduce((s, x, i) => s + (x !== b[i]), 0) / 2;
  function solucions(c, k) {
    let front = [c]; const vist = new Set([c.join('')]), sols = [];
    for (let p = 1; p <= k; p++) {
      const nou = [];
      for (const x of front) for (const y of mous(x)) { const s = y.join(''); if (vist.has(s)) continue; vist.add(s); nou.push(y); if (certa(y) && dist(y, c) === p) sols.push({ c: y, p }); }
      front = nou;
    }
    return sols;
  }
  function genera(k, rnd = Math.random) {
    for (let it = 0; it < 500; it++) {
      const op = rnd() < 0.5 ? '+' : '-', A = Math.floor(rnd() * 10), B = Math.floor(rnd() * 10), C = op === '+' ? A + B : A - B;
      if (C < 0) continue;
      const base = construeix(A, op, B, C);
      let front = [base]; const vist = new Set([base.join('')]);
      for (let p = 0; p < k; p++) { const nou = []; for (const x of front) for (const y of mous(x)) { const s = y.join(''); if (!vist.has(s)) { vist.add(s); nou.push(y); } } front = nou; }
      const cand = front.filter(y => llegeix(y) && !certa(y) && dist(y, base) === k);
      for (let t = 0; t < 20 && cand.length; t++) {
        const y = cand.splice(Math.floor(rnd() * cand.length), 1)[0];
        const s = solucions(y, k); if (s.length && s.every(x => x.p === k)) return y;
      }
    }
    return null;
  }
  if (typeof module !== 'undefined') { module.exports = { llegeix, certa, construeix, genera, solucions, dist }; return; }

  const arrel = document.getElementById('cerilles');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#cr-cv'), cx = cv.getContext('2d'); const CW = cv.width = 760, CH = cv.height = 250;
  const E = { k: 1, ini: null, c: null, mano: -1, sol: null };
  // Geometria de cada forat: [x1, y1, x2, y2]. També els dos llumins fixos del =.
  function forats() {
    const n = nd(E.c), dw = 64, dh = 140, y0 = 55, amples = [100, 90, 100, 90].concat(Array(n - 2).fill(100));
    const tot = amples.reduce((a, b) => a + b, 0), x0 = (CW - tot) / 2 + 18; let x = x0; const F = [], fix = [];
    const digit = X => { const s = [[0, 0, 1, 0], [1, 0, 1, .5], [1, .5, 1, 1], [0, 1, 1, 1], [0, .5, 0, 1], [0, 0, 0, .5], [0, .5, 1, .5]]; s.forEach(([a, b, c, d]) => F.push([X + a * dw, y0 + b * dh, X + c * dw, y0 + d * dh])); };
    const mid = y0 + dh / 2;
    digit(x); x += 100;
    F.push([x + 4, mid, x + 60, mid], [x + 32, mid - 28, x + 32, mid + 28]); x += 90;
    digit(x); x += 100;
    fix.push([x + 4, mid - 13, x + 60, mid - 13], [x + 4, mid + 13, x + 60, mid + 13]); x += 90;
    for (let i = 2; i < n; i++) { digit(x); x += 100; }
    return { F, fix };
  }
  function llumi(s, col, fusta, dk) {
    const [x1, y1, x2, y2] = s, l = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / l, uy = (y2 - y1) / l, g = 5;
    const a = [x1 + ux * g, y1 + uy * g], b = [x2 - ux * g, y2 - uy * g];
    cx.lineCap = 'round'; cx.strokeStyle = col || fusta; cx.lineWidth = 9; cx.beginPath(); cx.moveTo(...a); cx.lineTo(...b); cx.stroke();
    cx.fillStyle = dk ? '#f87171' : '#c0392b'; cx.beginPath(); cx.arc(b[0], b[1], 6.5, 0, 2 * Math.PI); cx.fill();
  }
  function pinta() {
    const dk = document.documentElement.dataset.theme === 'dark', { F, fix } = forats(), fusta = dk ? '#d9b26f' : '#c9953f';
    cx.clearRect(0, 0, CW, CH);
    F.forEach((s, i) => {
      const ple = E.c[i] && i !== E.mano;
      if (!ple) { cx.strokeStyle = dk ? 'rgba(255,255,255,0.08)' : 'rgba(0,0,0,0.07)'; cx.lineWidth = 9; cx.lineCap = 'round'; cx.beginPath(); cx.moveTo(s[0], s[1]); cx.lineTo(s[2], s[3]); cx.stroke(); }
      if (E.sol) {
        if (E.ini[i] && !E.sol[i]) { cx.setLineDash([6, 6]); cx.strokeStyle = '#dc2626'; cx.lineWidth = 4; cx.beginPath(); cx.moveTo(s[0], s[1]); cx.lineTo(s[2], s[3]); cx.stroke(); cx.setLineDash([]); }
        if (E.sol[i]) llumi(s, !E.ini[i] ? '#16a34a' : null, fusta, dk);
        return;
      }
      if (ple) llumi(s, null, fusta, dk);
      if (i === E.mano) { cx.strokeStyle = '#2563eb'; cx.lineWidth = 3; cx.setLineDash([5, 5]); cx.beginPath(); cx.moveTo(s[0], s[1]); cx.lineTo(s[2], s[3]); cx.stroke(); cx.setLineDash([]); }
    });
    fix.forEach(s => llumi(s, null, fusta, dk));
  }
  function info(extra) {
    const d = dist(E.c, E.ini), m = $('#cr-msg');
    $('#cr-dades').innerHTML = `<div><dt>${TX.moguts}</dt><dd>${E.sol ? E.k : d} / ${E.k}</dd></div>`;
    let t = TX.ajuda(E.k), c = '';
    if (E.sol) t = TX.sol;
    else if (E.mano >= 0) t = TX.mano;
    else if (certa(E.c)) { t = TX.ok; c = 'ok'; }
    else if (d > E.k) { t = TX.mes(E.k); c = 'ko'; }
    else if (d === E.k) { t = llegeix(E.c) ? TX.encara : TX.mal; c = 'ko'; }
    m.textContent = extra || t; m.className = 'kb-msg ' + c;
  }
  function nou() { E.ini = genera(E.k); E.c = E.ini.slice(); E.mano = -1; E.sol = null; pinta(); info(); }
  cv.addEventListener('pointerdown', ev => {
    if (E.sol || certa(E.c)) return;
    const r = cv.getBoundingClientRect(), p = [(ev.clientX - r.left) * CW / r.width, (ev.clientY - r.top) * CH / r.height];
    const { F } = forats(); let best = -1, md = 24;
    F.forEach((s, i) => { const vx = s[2] - s[0], vy = s[3] - s[1], l = vx * vx + vy * vy, t = Math.max(0, Math.min(1, ((p[0] - s[0]) * vx + (p[1] - s[1]) * vy) / l)), d = Math.hypot(p[0] - s[0] - t * vx, p[1] - s[1] - t * vy); if (d < md) { md = d; best = i; } });
    if (best < 0) return;
    if (E.mano < 0) { if (E.c[best]) E.mano = best; }
    else if (best === E.mano) E.mano = -1;
    else if (!E.c[best]) { E.c[E.mano] = 0; E.c[best] = 1; E.mano = -1; }
    else E.mano = best;
    pinta(); info();
  });
  $('#cr-nou').addEventListener('click', nou);
  $('#cr-reinicia').addEventListener('click', () => { E.c = E.ini.slice(); E.mano = -1; E.sol = null; pinta(); info(); });
  $('#cr-sol').addEventListener('click', () => { if (E.sol) { E.sol = null; } else { const s = solucions(E.ini, E.k); E.sol = s.length ? s[0].c : null; } pinta(); info(); });
  arrel.querySelectorAll('button[data-k]').forEach(b => b.addEventListener('click', () => {
    E.k = +b.dataset.k;
    arrel.querySelectorAll('button[data-k]').forEach(x => { const on = x === b; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); });
    nou();
  }));
  arrel.querySelector('button[data-k="1"]').classList.add('on');
  new MutationObserver(pinta).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  nou();
})();
