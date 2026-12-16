// ─── L'HOTEL DE HILBERT I LA DIAGONAL DE CANTOR, al racó «Jocs i curiositats» (/docencia/juegos/hotel-hilbert/).
// Un hotel amb infinites habitacions, ple, on sempre hi cap algú més: un hoste,
// un autobús infinit o infinits autobusos. I la diagonal de Cantor, que fabrica un
// nombre que no és a cap llista: hi ha infinits més grans que d'altres.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const TT = {
    es: { u: 'Cada huésped pasa a la habitación siguiente (n → n + 1). La 1 queda libre para el nuevo.', bus: 'Cada huésped pasa al doble de su número (n → 2n). Quedan libres todas las impares, infinitas, para los del autobús.', busos: 'Todos se reparten por diagonales: el huésped n del autobús b va a la habitación (b + n − 1)(b + n)/2 + b + 1. Así cada uno tiene su habitación y ninguna se repite.', ple: 'El hotel está lleno: cada habitación tiene un huésped.', hab: 'Habitación', nou: k => `El número nuevo empieza 0,${k}… y es distinto del de la fila n en la cifra n.`, fi: 'Por eso no está en la lista. Da igual la lista: siempre hay un número que se escapa. Los decimales no se pueden numerar: es un infinito más grande.', fila: 'Fila', regla: 'Regla: si la cifra de la diagonal es 5 se pone 4; si no, se pone 5.' },
    ca: { u: 'Cada hoste passa a l\'habitació següent (n → n + 1). La 1 queda lliure per al nou.', bus: 'Cada hoste passa al doble del seu número (n → 2n). Queden lliures totes les senars, infinites, per als de l\'autobús.', busos: 'Tots es reparteixen per diagonals: l\'hoste n de l\'autobús b va a l\'habitació (b + n − 1)(b + n)/2 + b + 1. Així cadascú té la seva habitació i cap no es repeteix.', ple: 'L\'hotel és ple: cada habitació té un hoste.', hab: 'Habitació', nou: k => `El nombre nou comença 0,${k}… i és diferent del de la fila n a la xifra n.`, fi: 'Per això no és a la llista. Tant se val la llista: sempre hi ha un nombre que s\'escapa. Els decimals no es poden numerar: és un infinit més gran.', fila: 'Fila', regla: 'Regla: si la xifra de la diagonal és 5 s\'hi posa 4; si no, s\'hi posa 5.' },
    en: { u: 'Every guest moves to the next room (n → n + 1). Room 1 is free for the newcomer.', bus: 'Every guest moves to double their number (n → 2n). All the odd rooms, infinitely many, are free for the bus.', busos: 'Everyone is placed along diagonals: guest n of bus b goes to room (b + n − 1)(b + n)/2 + b + 1. So each one gets a room and no room is used twice.', ple: 'The hotel is full: every room has a guest.', hab: 'Room', nou: k => `The new number starts 0.${k}… and differs from row n in digit n.`, fi: 'So it is not on the list. Any list will do: there is always a number that escapes. The decimals cannot be numbered: it is a bigger infinity.', fila: 'Row', regla: 'Rule: if the diagonal digit is 5, write 4; otherwise, write 5.' },
  };
  const TX = TT[L] || TT.es;
  const SEP = L === 'en' ? '.' : ',';
  const COL = ['#2a9d8f', '#e76f51', '#e9c46a', '#8ecae6', '#b392ac', '#f4a261', '#90be6d'];
  const LLETRA = ' ABCDEFGHIJKLMNOPQRSTUVWXYZ';
  const parell = (b, n) => { const s = b + n - 1; return s * (s + 1) / 2 + b + 1; };
  if (typeof module !== 'undefined') { module.exports = { parell }; return; }

  const arrel = document.getElementById('hilbert');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#hh-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 330;
  const R = 30, FILES = 3, PER = 10, BW = 78, BH = 70, X0 = (CW - PER * BW) / 2 + 4, Y0 = 20;
  // Els hostes es guarden per habitació (fins a 30 visibles) amb la posició d'origen per animar.
  let H = [], anim = null, nBus = 0;
  const pos = r => { const i = r - 1, f = Math.floor(i / PER), c = i % PER; return [X0 + c * BW, Y0 + f * (BH + 30)]; };
  function reinicia() { H = Array.from({ length: R }, (_, i) => ({ r: i + 1, de: i + 1, b: 0, n: i + 1 })); nBus = 0; $('#hh-msg').textContent = TX.ple; pinta(1); }
  function mou(fn, nous) {
    // fn: habitació vella → nova. nous: llista [{b, n, r}] dels que arriben.
    const tots = [];
    for (const h of H) { const r = fn(h.r); if (r <= R) tots.push({ ...h, de: h.r, r }); }
    for (const x of nous) if (x.r <= R) tots.push({ ...x, de: 0 });
    H = tots; const t0 = performance.now();
    if (anim) cancelAnimationFrame(anim);
    const pas = ara => { const t = Math.min(1, (ara - t0) / 1600); pinta(t); if (t < 1) anim = requestAnimationFrame(pas); };
    anim = requestAnimationFrame(pas);
  }
  function pinta(t) {
    const dk = document.documentElement.dataset.theme === 'dark', e = t * t * (3 - 2 * t);
    cx.clearRect(0, 0, CW, CH);
    cx.font = '12px system-ui, sans-serif'; cx.textAlign = 'center';
    for (let r = 1; r <= R; r++) { const [x, y] = pos(r); cx.strokeStyle = dk ? '#555' : '#c8c8c8'; cx.lineWidth = 1.5; cx.strokeRect(x, y, BW - 8, BH); cx.fillStyle = dk ? '#aaa' : '#666'; cx.fillText(`${r}`, x + (BW - 8) / 2, y + BH + 14); }
    cx.fillText('…', X0 + PER * BW + 2, Y0 + 2 * (BH + 30) + BH / 2);
    for (const h of H) {
      const [x1, y1] = pos(h.r), [x0, y0] = h.de ? pos(h.de) : [x1, -BH];
      const x = x0 + (x1 - x0) * e, y = y0 + (y1 - y0) * e;
      cx.fillStyle = COL[h.b % COL.length]; cx.beginPath(); cx.arc(x + (BW - 8) / 2, y + BH / 2 - 4, 20, 0, 2 * Math.PI); cx.fill();
      cx.fillStyle = '#fff'; cx.font = '600 14px system-ui, sans-serif'; cx.fillText(`${h.b ? LLETRA[h.b] : ''}${h.n}`, x + (BW - 8) / 2, y + BH / 2 + 1);
      cx.font = '12px system-ui, sans-serif';
    }
    cx.textAlign = 'left';
  }
  $('#hh-u').addEventListener('click', () => { nBus = Math.min(nBus + 1, 18); mou(r => r + 1, [{ b: nBus, n: 1, r: 1 }]); $('#hh-msg').textContent = TX.u; });
  $('#hh-bus').addEventListener('click', () => { nBus = Math.min(nBus + 1, 18); const b = nBus; mou(r => 2 * r, Array.from({ length: R }, (_, k) => ({ b, n: k + 1, r: 2 * k + 1 }))); $('#hh-msg').textContent = TX.bus; });
  $('#hh-busos').addEventListener('click', () => {
    // Els que ja hi són fan d'«autobús 0»: l'hoste de l'habitació n és el número n.
    const ara = H.slice().sort((a, b) => a.r - b.r);
    const nous = [];
    for (let b = 1; b <= 8; b++) for (let n = 1; n <= R; n++) nous.push({ b: Math.min(nBus + b, 26), n, r: parell(b, n) });
    H = ara; mou(r => parell(0, r), nous.filter(x => x.r <= R)); nBus = Math.min(nBus + 8, 18);
    $('#hh-msg').textContent = TX.busos;
  });
  $('#hh-reinicia').addEventListener('click', reinicia);

  // ── Cantor
  const N = 8, D = 12;
  let M = [], k = 0;
  function novaLlista() { M = Array.from({ length: N }, () => Array.from({ length: D }, () => Math.floor(Math.random() * 10))); k = 0; pintaC(); }
  function pintaC() {
    let h = '<tbody>';
    M.forEach((fila, i) => { h += `<tr><th>${TX.fila} ${i + 1}</th><td class="cn-num">0${SEP}${fila.map((d, j) => j === i ? `<b class="${j < k ? 'cn-on' : 'cn-d'}">${d}</b>` : `<span>${d}</span>`).join('')}…</td></tr>`; });
    const nou = M.slice(0, k).map((f, i) => (f[i] === 5 ? 4 : 5));
    h += `<tr class="cn-nou"><th>?</th><td class="cn-num">0${SEP}${nou.map(d => `<b>${d}</b>`).join('')}${k < N ? '<span class="cn-buit">' + '_'.repeat(N - k) + '</span>' : ''}…</td></tr></tbody>`;
    $('#cn-taula').innerHTML = h;
    $('#cn-msg').textContent = k ? (k < N ? TX.nou(nou.join('')) : TX.fi) : TX.regla;
    $('#cn-pas').disabled = k >= N;
  }
  $('#cn-pas').addEventListener('click', () => { if (k < N) { k++; pintaC(); } });
  $('#cn-nova').addEventListener('click', novaLlista);

  function marca(tab) {
    arrel.dataset.tab = tab;
    arrel.querySelectorAll('button[data-tab]').forEach(b => { const on = b.dataset.tab === tab; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
  }
  arrel.querySelectorAll('button[data-tab]').forEach(b => b.addEventListener('click', () => marca(b.dataset.tab)));
  new MutationObserver(() => pinta(1)).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  marca('hotel'); reinicia(); novaLlista();
})();
