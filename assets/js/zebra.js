// ─── EL TRENCACLOSQUES D'EINSTEIN, al racó «Jocs i curiositats» (/docencia/juegos/einstein/).
// Cases en fila, cadascuna amb un color, una persona, una mascota… i unes pistes. Els reptes
// es generen aquí mateix: una solució a l'atzar i pistes fins que la solució és única, i
// després es treuen les que sobren. El solucionador prova permutacions amb retrocés.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const cap = s => s.charAt(0).toUpperCase() + s.slice(1);
  const NOMS = ['Ana', 'Bruno', 'Carla', 'David', 'Elena'];
  const TT = {
    es: {
      atr: ['Color', 'Nombre', 'Mascota', 'Bebida', 'Deporte'], casa: 'Casa',
      curt: [['Roja', 'Verde', 'Azul', 'Amarilla', 'Blanca'], NOMS, ['Perro', 'Gato', 'Pez', 'Pájaro', 'Conejo'], ['Agua', 'Leche', 'Té', 'Café', 'Zumo'], ['Fútbol', 'Tenis', 'Natación', 'Ajedrez', 'Baloncesto']],
      col: ['roja', 'verde', 'azul', 'amarilla', 'blanca'], mas: ['el perro', 'el gato', 'el pez', 'el pájaro', 'el conejo'], beg: ['agua', 'leche', 'té', 'café', 'zumo'],
      esp: ['juega al fútbol', 'juega al tenis', 'hace natación', 'juega al ajedrez', 'juega al baloncesto'],
      ord: ['primera', 'segunda', 'tercera', 'cuarta', 'quinta'],
      inici: 'Rellena la tabla con las pistas. Toca una pista para tacharla cuando ya la hayas usado.', mal: k => k === 1 ? 'Hay 1 casilla que no cuadra.' : `Hay ${k} casillas que no cuadran.`, bo: '¡Resuelto! Todas las casillas cuadran.', bobuit: k => `De momento todo cuadra. Faltan ${k} casillas.`, pista: 'Pista: una casilla rellenada con su valor.',
      imp: 'Imprimir este reto', valors: 'Valores posibles', sol: 'Solución', nom: 'Nombre y apellidos', ins: 'Cada casa tiene un valor distinto de cada fila. Usa las pistas para completar la tabla.',
    },
    ca: {
      atr: ['Color', 'Nom', 'Mascota', 'Beguda', 'Esport'], casa: 'Casa',
      curt: [['Vermella', 'Verda', 'Blava', 'Groga', 'Blanca'], NOMS, ['Gos', 'Gat', 'Peix', 'Ocell', 'Conill'], ['Aigua', 'Llet', 'Te', 'Cafè', 'Suc'], ['Futbol', 'Tennis', 'Natació', 'Escacs', 'Bàsquet']],
      col: ['vermella', 'verda', 'blava', 'groga', 'blanca'], mas: ['el gos', 'el gat', 'el peix', 'l\'ocell', 'el conill'], beg: ['aigua', 'llet', 'te', 'cafè', 'suc'],
      esp: ['juga a futbol', 'juga a tennis', 'fa natació', 'juga a escacs', 'juga a bàsquet'],
      ord: ['primera', 'segona', 'tercera', 'quarta', 'cinquena'],
      inici: 'Omple la taula amb les pistes. Toca una pista per ratllar-la quan ja l\'hagis fet servir.', mal: k => k === 1 ? 'Hi ha 1 casella que no quadra.' : `Hi ha ${k} caselles que no quadren.`, bo: 'Resolt! Totes les caselles quadren.', bobuit: k => `De moment tot quadra. Falten ${k} caselles.`, pista: 'Pista: una casella omplerta amb el seu valor.',
      imp: 'Imprimir aquest repte', valors: 'Valors possibles', sol: 'Solució', nom: 'Nom i cognoms', ins: 'Cada casa té un valor diferent de cada fila. Fes servir les pistes per completar la taula.',
    },
    en: {
      atr: ['Colour', 'Name', 'Pet', 'Drink', 'Sport'], casa: 'House',
      curt: [['Red', 'Green', 'Blue', 'Yellow', 'White'], NOMS, ['Dog', 'Cat', 'Fish', 'Bird', 'Rabbit'], ['Water', 'Milk', 'Tea', 'Coffee', 'Juice'], ['Football', 'Tennis', 'Swimming', 'Chess', 'Basketball']],
      col: ['red', 'green', 'blue', 'yellow', 'white'], mas: ['the dog', 'the cat', 'the fish', 'the bird', 'the rabbit'], beg: ['water', 'milk', 'tea', 'coffee', 'juice'],
      esp: ['plays football', 'plays tennis', 'swims', 'plays chess', 'plays basketball'], espNo: ['does not play football', 'does not play tennis', 'does not swim', 'does not play chess', 'does not play basketball'],
      ord: ['first', 'second', 'third', 'fourth', 'fifth'],
      inici: 'Fill in the table using the clues. Tap a clue to cross it out once you have used it.', mal: k => k === 1 ? '1 cell does not fit.' : `${k} cells do not fit.`, bo: 'Solved! Every cell fits.', bobuit: k => `Everything fits so far. ${k} cells to go.`, pista: 'Clue: one cell filled in with its value.',
      imp: 'Print this puzzle', valors: 'Possible values', sol: 'Solution', nom: 'Name', ins: 'Each house has a different value in every row. Use the clues to complete the table.',
    },
  };
  const TX = TT[L] || TT.es;
  // ── Les frases de cada pista, per idioma. a = [atribut, valor].
  const PRI = [4, 0, 1, 2, 3];                 // ordre per fer de subjecte: nom, mascota, beguda, esport, color
  const pr = a => PRI[a[0]];
  const F = {
    es: {
      pred: ([t, v]) => [`vive en la casa ${TX.col[v]}`, `se llama ${NOMS[v]}`, `tiene ${TX.mas[v]}`, `bebe ${TX.beg[v]}`, TX.esp[v]][t],
      neg: a => 'no ' + F.es.pred(a),
      subj: a => a[0] === 1 ? NOMS[a[1]] : a[0] === 0 ? `quien vive en la casa ${TX.col[a[1]]}` : 'quien ' + F.es.pred(a),
      de: a => 'de ' + (a[0] === 1 ? NOMS[a[1]] : a[0] === 0 ? `la casa ${TX.col[a[1]]}` : 'quien ' + F.es.pred(a)),
      deCasa: a => 'de ' + (a[0] === 0 ? `la casa ${TX.col[a[1]]}` : a[0] === 1 ? `la casa de ${NOMS[a[1]]}` : 'la casa de quien ' + F.es.pred(a)),
      posCol: (c, k) => `La casa ${TX.col[c]} es la ${TX.ord[k]}.`, pos: (s, k) => `${s} vive en la ${TX.ord[k]} casa.`,
      esq: (s, d) => `${s} vive justo a la izquierda ${d}.`, esqCol: (c, d) => `La casa ${TX.col[c]} está justo a la izquierda ${d}.`, dreCol: (s, c) => `${s} vive justo a la derecha de la casa ${TX.col[c]}.`,
      cost: (s, d) => `${s} vive al lado ${d}.`, costCol: (c, d) => `La casa ${TX.col[c]} está al lado ${d}.`,
    },
    ca: {
      pred: ([t, v]) => [`viu a la casa ${TX.col[v]}`, `es diu ${NOMS[v]}`, `té ${TX.mas[v]}`, `beu ${TX.beg[v]}`, TX.esp[v]][t],
      neg: a => 'no ' + F.ca.pred(a),
      subj: a => a[0] === 1 ? NOMS[a[1]] : a[0] === 0 ? `qui viu a la casa ${TX.col[a[1]]}` : 'qui ' + F.ca.pred(a),
      d: x => /^[aeiouàèéíòóú]/i.test(x) ? 'd\'' + x : 'de ' + x,
      de: a => F.ca.d(a[0] === 1 ? NOMS[a[1]] : a[0] === 0 ? `la casa ${TX.col[a[1]]}` : 'qui ' + F.ca.pred(a)),
      deCasa: a => 'de ' + (a[0] === 0 ? `la casa ${TX.col[a[1]]}` : a[0] === 1 ? 'la casa ' + F.ca.d(NOMS[a[1]]) : 'la casa de qui ' + F.ca.pred(a)),
      posCol: (c, k) => `La casa ${TX.col[c]} és la ${TX.ord[k]}.`, pos: (s, k) => `${s} viu a la ${TX.ord[k]} casa.`,
      esq: (s, d) => `${s} viu just a l'esquerra ${d}.`, esqCol: (c, d) => `La casa ${TX.col[c]} és just a l'esquerra ${d}.`, dreCol: (s, c) => `${s} viu just a la dreta de la casa ${TX.col[c]}.`,
      cost: (s, d) => `${s} viu al costat ${d}.`, costCol: (c, d) => `La casa ${TX.col[c]} és al costat ${d}.`,
    },
    en: {
      pred: ([t, v]) => [`lives in the ${TX.col[v]} house`, `is called ${NOMS[v]}`, `has ${TX.mas[v]}`, `drinks ${TX.beg[v]}`, TX.esp[v]][t],
      neg: ([t, v]) => [`does not live in the ${TX.col[v]} house`, `is not called ${NOMS[v]}`, `does not have ${TX.mas[v]}`, `does not drink ${TX.beg[v]}`, (TX.espNo || [])[v]][t],
      subj: ([t, v]) => [`the person in the ${TX.col[v]} house`, NOMS[v], `the person with ${TX.mas[v]}`, `the person who drinks ${TX.beg[v]}`, `the person who ${TX.esp[v]}`][t],
      de: a => 'of ' + (a[0] === 0 ? `the ${TX.col[a[1]]} house` : F.en.subj(a)),
      deCasa: a => 'of ' + (a[0] === 0 ? `the ${TX.col[a[1]]} house` : a[0] === 1 ? `${NOMS[a[1]]}'s house` : 'the house of ' + F.en.subj(a)),
      posCol: (c, k) => `The ${TX.col[c]} house is the ${TX.ord[k]} one.`, pos: (s, k) => `${s} lives in the ${TX.ord[k]} house.`,
      esq: (s, d) => `${s} lives immediately to the left ${d}.`, esqCol: (c, d) => `The ${TX.col[c]} house is immediately to the left ${d}.`, dreCol: (s, c) => `${s} lives immediately to the right of the ${TX.col[c]} house.`,
      cost: (s, d) => `${s} lives next to ${d.replace(/^of /, '')}.`, costCol: (c, d) => `The ${TX.col[c]} house is next to ${d.replace(/^of /, '')}.`,
    },
  };
  const FL = F[L] || F.es;
  function frase(p) {
    let { t, a, b } = p;
    if (t === 'pos') return a[0] === 0 ? FL.posCol(a[1], p.k) : FL.pos(cap(FL.subj(a)), p.k);
    if (t === 'igual' || t === 'no') { if (pr(b) < pr(a)) [a, b] = [b, a]; return cap(FL.subj(a)) + ' ' + (t === 'igual' ? FL.pred(b) : FL.neg(b)) + '.'; }
    if (t === 'esq') {
      if (a[0] === 0 && b[0] !== 0) return FL.dreCol(cap(FL.subj(b)), a[1]);
      if (a[0] === 0) return FL.esqCol(a[1], FL.deCasa(b));
      return FL.esq(cap(FL.subj(a)), FL.de(b));
    }
    if (a[0] === 0 && b[0] !== 0) [a, b] = [b, a];
    if (a[0] === 0) return FL.costCol(a[1], FL.deCasa(b));
    return FL.cost(cap(FL.subj(a)), FL.de(b));
  }
  // ── Atzar amb llavor, per poder repetir un repte.
  function rng(s) { return () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
  const barreja = (a, r) => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  function perms(n) { const r = []; const f = (a, u) => { if (a.length === n) { r.push(a.slice()); return; } for (let i = 0; i < n; i++) if (!u[i]) { u[i] = 1; a.push(i); f(a, u); a.pop(); u[i] = 0; } }; f([], []); return r; }
  // ── Solucionador. pos[t][v] = casa del valor v de l'atribut t. Compta solucions fins a «lim».
  function compta(n, pistes, lim = 2) {
    const P = perms(n), pos = [], perAtr = Array.from({ length: n }, () => []);
    for (const p of pistes) { const m = Math.max(p.a[0], p.b ? p.b[0] : 0); perAtr[m].push(p); }
    let c = 0;
    const ok = p => {
      const ha = pos[p.a[0]][p.a[1]];
      if (p.t === 'pos') return ha === p.k;
      const hb = pos[p.b[0]][p.b[1]];
      if (p.t === 'igual') return ha === hb; if (p.t === 'no') return ha !== hb;
      if (p.t === 'esq') return hb === ha + 1; return Math.abs(ha - hb) === 1;
    };
    const f = t => {
      if (t === n) { c++; return; }
      for (const pm of P) { pos[t] = pm; if (perAtr[t].every(ok)) { f(t + 1); if (c >= lim) return; } }
    };
    f(0); return c;
  }
  function genera(n, llavor) {
    const r = rng(llavor), P = perms(n);
    const sol = Array.from({ length: n }, () => P[Math.floor(r() * P.length)]);
    const casa = (t, v) => sol[t][v], val = (t, h) => sol[t].indexOf(h);
    const pool = [];
    for (let t = 0; t < n; t++) for (let u = t + 1; u < n; u++) for (let h = 0; h < n; h++) {
      pool.push({ t: 'igual', a: [t, val(t, h)], b: [u, val(u, h)], w: 3 });
      const h2 = (h + 1 + Math.floor(r() * (n - 1))) % n; pool.push({ t: 'no', a: [t, val(t, h)], b: [u, val(u, h2)], w: 1 });
    }
    for (let t = 0; t < n; t++) for (let v = 0; v < n; v++) pool.push({ t: 'pos', a: [t, v], k: casa(t, v), w: 0.6 });
    for (let t = 0; t < n; t++) for (let u = 0; u < n; u++) for (let h = 0; h < n - 1; h++) {
      pool.push({ t: 'esq', a: [t, val(t, h)], b: [u, val(u, h + 1)], w: 1.2 });
      pool.push(r() < 0.5 ? { t: 'cost', a: [t, val(t, h)], b: [u, val(u, h + 1)], w: 1.2 } : { t: 'cost', a: [u, val(u, h + 1)], b: [t, val(t, h)], w: 1.2 });
    }
    const ord = pool.map(p => [Math.pow(r(), 1 / p.w), p]).sort((x, y) => y[0] - x[0]).map(x => x[1]);
    let pistes = [];
    for (const p of ord) { pistes.push(p); if (pistes.length >= n && compta(n, pistes) === 1) break; }
    for (const p of barreja(pistes.slice(), r)) { const sense = pistes.filter(q => q !== p); if (compta(n, sense) === 1) pistes = sense; }
    return { n, sol, pistes: barreja(pistes, r) };
  }
  if (typeof module !== 'undefined') { module.exports = { genera, compta, frase }; return; }

  const arrel = document.getElementById('zebra');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const E = { n: 4, rep: null, fix: [] };
  function nou() {
    E.rep = genera(E.n, Math.floor(Math.random() * 1e9)); E.fix = [];
    const n = E.n;
    let h = `<thead><tr><th></th>${Array.from({ length: n }, (_, i) => `<th>${TX.casa} ${i + 1}</th>`).join('')}</tr></thead><tbody>`;
    for (let t = 0; t < n; t++) {
      h += `<tr><th scope="row">${TX.atr[t]}</th>`;
      for (let c = 0; c < n; c++) h += `<td><select data-t="${t}" data-c="${c}" aria-label="${TX.atr[t]}, ${TX.casa} ${c + 1}"><option value=""></option>${TX.curt[t].slice(0, n).map((x, v) => `<option value="${v}">${x}</option>`).join('')}</select></td>`;
      h += '</tr>';
    }
    $('#zb-taula').innerHTML = h + '</tbody>';
    $('#zb-pistes').innerHTML = E.rep.pistes.map(p => `<li tabindex="0">${frase(p)}</li>`).join('');
    arrel.querySelectorAll('#zb-pistes li').forEach(li => { const f = () => li.classList.toggle('fet'); li.addEventListener('click', f); li.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); f(); } }); });
    arrel.querySelectorAll('#zb-taula select').forEach(s => s.addEventListener('change', () => { s.classList.remove('mal'); $('#zb-msg').textContent = ''; }));
    $('#zb-msg').textContent = TX.inici; $('#zb-msg').className = 'kb-msg';
  }
  const correcte = (t, c) => E.rep.sol[t].indexOf(c);
  $('#zb-comprova').addEventListener('click', () => {
    let mal = 0, buit = 0;
    arrel.querySelectorAll('#zb-taula select').forEach(s => {
      const t = +s.dataset.t, c = +s.dataset.c;
      if (s.value === '') { buit++; return; }
      const ok = +s.value === correcte(t, c); s.classList.toggle('mal', !ok); if (!ok) mal++;
    });
    const m = $('#zb-msg');
    if (mal) { m.textContent = TX.mal(mal); m.className = 'kb-msg'; } else if (buit) { m.textContent = TX.bobuit(buit); m.className = 'kb-msg'; } else { m.textContent = TX.bo; m.className = 'kb-msg ok'; }
  });
  $('#zb-pista').addEventListener('click', () => {
    const c = [...arrel.querySelectorAll('#zb-taula select')].filter(s => s.value === '' || +s.value !== correcte(+s.dataset.t, +s.dataset.c));
    if (!c.length) return;
    const s = c[Math.floor(Math.random() * c.length)]; s.value = correcte(+s.dataset.t, +s.dataset.c); s.classList.remove('mal'); s.classList.add('dada');
    $('#zb-msg').textContent = TX.pista; $('#zb-msg').className = 'kb-msg';
  });
  $('#zb-nou').addEventListener('click', nou);
  // Imprimir el repte: un full amb la taula buida, els valors i les pistes, i la solució al
  // full següent. Es munta a #zb-paper (fill del body) i el CSS d'impressió amaga la resta.
  const bImp = document.createElement('button');
  bImp.type = 'button'; bImp.className = 'btn btn-secondary'; bImp.id = 'zb-imp'; bImp.textContent = TX.imp;
  $('#zb-nou').after(bImp);
  const esc = x => String(x).replace(/&/g, '&amp;').replace(/</g, '&lt;');
  bImp.addEventListener('click', () => {
    const n = E.n, sol = E.rep.sol;
    const cap = `<tr><th></th>${Array.from({ length: n }, (_, i) => `<th>${TX.casa} ${i + 1}</th>`).join('')}</tr>`;
    const buida = cap + TX.atr.slice(0, n).map(a => `<tr><th>${a}</th>${'<td></td>'.repeat(n)}</tr>`).join('');
    const plena = cap + TX.atr.slice(0, n).map((a, t) => `<tr><th>${a}</th>${Array.from({ length: n }, (_, c) => `<td>${TX.curt[t][sol[t].indexOf(c)]}</td>`).join('')}</tr>`).join('');
    const vals = TX.atr.slice(0, n).map((a, t) => `<li><b>${a}:</b> ${TX.curt[t].slice(0, n).join(', ')}</li>`).join('');
    const tit = esc(document.querySelector('h1') ? document.querySelector('h1').textContent : '');
    let paper = document.getElementById('zb-paper');
    if (!paper) { paper = document.createElement('div'); paper.id = 'zb-paper'; document.body.appendChild(paper); }
    paper.innerHTML = `<div class="zp-cap"><span>alexreyes.es</span><h1>${tit}</h1><p class="zp-nom">${TX.nom}:</p></div>
      <p>${TX.ins}</p><table class="zp-t">${buida}</table><h2>${TX.valors}</h2><ul>${vals}</ul>
      <h2>${esc(arrel.querySelector('.zb-col h2').textContent)}</h2><ol>${E.rep.pistes.map(p => `<li>${frase(p)}</li>`).join('')}</ol>
      <div class="zp-sol"><h2>${TX.sol}</h2><table class="zp-t">${plena}</table></div>`;
    document.body.classList.add('zb-imprimint');
    const treu = () => { document.body.classList.remove('zb-imprimint'); window.removeEventListener('afterprint', treu); };
    window.addEventListener('afterprint', treu);
    window.print();
  });
  arrel.querySelectorAll('button[data-n]').forEach(b => b.addEventListener('click', () => {
    E.n = +b.dataset.n; arrel.querySelectorAll('button[data-n]').forEach(x => { const on = x === b; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); }); nou();
  }));
  arrel.querySelector('button[data-n="4"]').classList.add('on');
  nou();
})();
