// ─── EL VIATJANT DE COMERÇ, al racó «Jocs i curiositats» (/docencia/juegos/viajante/).
// Posa ciutats i busca la ruta més curta que les visita totes i torna a l'inici. Amb poques
// ciutats es poden provar totes les rutes; amb moltes, només queden aproximacions.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { ciutats: 'Ciudades', rutes: 'Rutas posibles', llarg: 'Longitud', ajuda: 'Toca el mapa para añadir ciudades (hasta 12) y prueba los métodos.', veí: 'Vecino más cercano: rápido, pero suele dejar cruces y tramos largos al final.', opt: 'Mejorada deshaciendo cruces (2-opt): mucho mejor, aunque no siempre es la mejor.', forca: (k) => `La mejor de todas. Descartando cada ruta en cuanto ya es más larga que la mejor encontrada, ha bastado con completar ${k}.`, massa: 'Con más de 10 ciudades, probarlas todas ya tarda demasiado.', igual: '¡Coincide con la mejor!', poques: 'Hacen falta al menos 3 ciudades.' },
    ca: { ciutats: 'Ciutats', rutes: 'Rutes possibles', llarg: 'Llargada', ajuda: 'Toca el mapa per afegir ciutats (fins a 12) i prova els mètodes.', veí: 'Veí més proper: ràpid, però sol deixar encreuaments i trams llargs al final.', opt: 'Millorada desfent encreuaments (2-opt): molt millor, tot i que no sempre és la millor.', forca: (k) => `La millor de totes. Descartant cada ruta tan bon punt ja és més llarga que la millor trobada, n'hi ha hagut prou de completar-ne ${k}.`, massa: 'Amb més de 10 ciutats, provar-les totes ja triga massa.', igual: 'Coincideix amb la millor!', poques: 'Calen almenys 3 ciutats.' },
    en: { ciutats: 'Cities', rutes: 'Possible routes', llarg: 'Length', ajuda: 'Tap the map to add cities (up to 12) and try the methods.', veí: 'Nearest neighbour: fast, but it often leaves crossings and long legs at the end.', opt: 'Improved by undoing crossings (2-opt): much better, though not always the best.', forca: (k) => `The best of all. By dropping each route as soon as it is longer than the best found so far, only ${k} had to be completed.`, massa: 'With more than 10 cities, trying them all takes too long.', igual: 'It matches the best!', poques: 'You need at least 3 cities.' },
  };
  const TX = TT[L] || TT.es;
  const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]);
  const llargada = (C, r) => r.reduce((s, c, i) => s + dist(C[c], C[r[(i + 1) % r.length]]), 0);
  function veí(C) { const r = [0], usat = new Set([0]); while (r.length < C.length) { const u = r[r.length - 1]; let b = -1, bd = Infinity; C.forEach((c, i) => { if (!usat.has(i) && dist(C[u], c) < bd) { bd = dist(C[u], c); b = i; } }); r.push(b); usat.add(b); } return r; }
  function dosOpt(C, r0) {
    const r = r0.slice(), n = r.length; let millora = true;
    while (millora) { millora = false; for (let i = 0; i < n - 1; i++) for (let j = i + 2; j < n; j++) { if (i === 0 && j === n - 1) continue; const a = C[r[i]], b = C[r[i + 1]], c = C[r[j]], d = C[r[(j + 1) % n]]; if (dist(a, c) + dist(b, d) < dist(a, b) + dist(c, d) - 1e-9) { r.splice(i + 1, j - i, ...r.slice(i + 1, j + 1).reverse()); millora = true; } } }
    return r;
  }
  // Força bruta amb poda: la ciutat 0 fixa al principi.
  function forca(C) {
    const n = C.length, r = [0], usat = Array(n).fill(false); usat[0] = true; let best = Infinity, bestR = null, k = 0;
    (function rec(l) {
      if (l >= best) return;
      if (r.length === n) { k++; const t = l + dist(C[r[n - 1]], C[0]); if (t < best) { best = t; bestR = r.slice(); } return; }
      for (let i = 1; i < n; i++) if (!usat[i]) { usat[i] = true; r.push(i); rec(l + dist(C[r[r.length - 2]], C[i])); r.pop(); usat[i] = false; }
    })(0);
    return { r: bestR, k };
  }
  const fact = n => { let f = 1; for (let i = 2; i <= n; i++) f *= i; return f; };
  if (typeof module !== 'undefined') { module.exports = { veí, dosOpt, forca, llargada }; return; }

  const arrel = document.getElementById('viatjant');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#vj-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 520;
  const E = { C: [], r: null, met: null, millor: null, k: 0 };
  const dk = () => document.documentElement.dataset.theme === 'dark';
  const COL = { veí: '#e76f51', opt: '#3b82f6', forca: '#2a9d8f' };
  const f1 = v => (v / 100).toLocaleString(LOC, { maximumFractionDigits: 2, minimumFractionDigits: 2 });
  function pinta() {
    cx.clearRect(0, 0, CW, CH);
    if (E.r) { cx.strokeStyle = COL[E.met]; cx.lineWidth = 3.5; cx.lineJoin = 'round'; cx.beginPath(); E.r.forEach((c, i) => cx[i ? 'lineTo' : 'moveTo'](...E.C[c])); cx.closePath(); cx.stroke(); }
    E.C.forEach(([x, y], i) => { cx.fillStyle = i ? (dk() ? '#e2e8f0' : '#1e293b') : '#e9a400'; cx.beginPath(); cx.arc(x, y, 9, 0, 2 * Math.PI); cx.fill(); });
    const n = E.C.length, rutes = n >= 3 ? fact(n - 1) / 2 : 0;
    $('#vj-dades').innerHTML = `<div><dt>${TX.ciutats}</dt><dd>${n}</dd></div><div><dt>${TX.rutes}</dt><dd>${rutes.toLocaleString(LOC)} <span>(n − 1)!/2</span></dd></div>` + (E.r ? `<div><dt>${TX.llarg}</dt><dd>${f1(llargada(E.C, E.r))}</dd></div>` : '');
    $('#vj-forca').disabled = n > 10;
  }
  const missatge = (t, ok) => { $('#vj-msg').textContent = t; $('#vj-msg').className = 'kb-msg' + (ok ? ' ok' : ''); };
  function aplica(met) {
    if (E.C.length < 3) { missatge(TX.poques); return; }
    if (met === 'forca' && E.C.length > 10) { missatge(TX.massa); return; }
    E.met = met;
    if (met === 'veí') { E.r = veí(E.C); missatge(TX.veí); }
    else if (met === 'opt') { E.r = dosOpt(E.C, E.r || veí(E.C)); const b = E.C.length <= 10 ? forca(E.C) : null; missatge(TX.opt + (b && Math.abs(llargada(E.C, b.r) - llargada(E.C, E.r)) < 1e-6 ? ' ' + TX.igual : ''), true); }
    else { const b = forca(E.C); E.r = b.r; missatge(TX.forca(b.k.toLocaleString(LOC)), true); }
    pinta();
  }
  function atzar(n) { E.C = []; for (let i = 0; i < n; i++) E.C.push([60 + Math.random() * (CW - 120), 50 + Math.random() * (CH - 100)]); E.r = null; missatge(TX.ajuda); pinta(); }
  const punt = ev => { const r = cv.getBoundingClientRect(); return [(ev.clientX - r.left) * CW / r.width, (ev.clientY - r.top) * CH / r.height]; };
  cv.addEventListener('pointerdown', ev => { if (E.C.length >= 12) return; E.C.push(punt(ev)); E.r = null; missatge(TX.ajuda); pinta(); });
  $('#vj-vei').addEventListener('click', () => aplica('veí'));
  $('#vj-opt').addEventListener('click', () => aplica('opt'));
  $('#vj-forca').addEventListener('click', () => aplica('forca'));
  $('#vj-atzar').addEventListener('click', () => atzar(9));
  $('#vj-buida').addEventListener('click', () => { E.C = []; E.r = null; missatge(TX.ajuda); pinta(); });
  new MutationObserver(pinta).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  atzar(9);
})();
