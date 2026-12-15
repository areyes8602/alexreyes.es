// ─── ELS PONTS DE KÖNIGSBERG I ELS CAMINS D'EULER, al racó «Jocs i
// curiositats» (/docencia/juegos/konigsberg/). Es prova de passar per tots els
// ponts (o arestes) un sol cop: sobre el mapa o sobre el graf. Després, Euler:
// es pot si hi ha 0 o 2 vèrtexs de grau senar (i el graf és connex). Hi ha
// més reptes i un mode per afegir vèrtexs i arestes (p. ex. un pont més).
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const TT = {
    es: {
      inici: 'Toca una orilla o la isla para empezar.', iniciG: 'Toca un vértice para empezar.',
      creua: (f, t) => `Has cruzado ${f} de ${t}. Elige el siguiente.`,
      fet: m => m ? '¡Lo has conseguido! Has cruzado todos los puentes una sola vez.' : '¡Lo has conseguido! Has recorrido todas las aristas una sola vez.',
      tornat: '¡Y has vuelto al punto de partida: es un circuito!',
      encallat: (f, t) => `Te has quedado sin salida: llevas ${f} de ${t}. Deshaz o vuelve a empezar.`,
      ponts: 'puentes', arestes: 'aristas',
      euler0: 'Todos los vértices tienen grado par: se puede, y se acaba donde se empieza (circuito de Euler). Empieza donde quieras.',
      euler2: (a, b) => `Hay exactamente dos vértices de grado impar (${a} y ${b}): se puede, empezando en uno y acabando en el otro (camino de Euler).`,
      eulerN: k => `Hay ${k} vértices de grado impar: no se puede. Para que se pueda, tiene que haber 0 o 2.`,
      noConnex: 'El grafo no es conexo: no se puede pasar por todas las aristas.',
      buit: 'Añade vértices y aristas en el modo «Construir».',
      edita: 'Toca un espacio vacío para poner un vértice y dos vértices para unirlos con una arista.',
      editaSel: 'Ahora toca el otro vértice.',
      grau: 'grado',
    },
    ca: {
      inici: "Toca una riba o l'illa per començar.", iniciG: 'Toca un vèrtex per començar.',
      creua: (f, t) => `Has creuat ${f} de ${t}. Tria el següent.`,
      fet: m => m ? 'Ho has aconseguit! Has creuat tots els ponts un sol cop.' : 'Ho has aconseguit! Has recorregut totes les arestes un sol cop.',
      tornat: "I has tornat al punt de partida: és un circuit!",
      encallat: (f, t) => `T'has quedat sense sortida: en portes ${f} de ${t}. Desfés o torna a començar.`,
      ponts: 'ponts', arestes: 'arestes',
      euler0: "Tots els vèrtexs tenen grau parell: es pot, i s'acaba on es comença (circuit d'Euler). Comença on vulguis.",
      euler2: (a, b) => `Hi ha exactament dos vèrtexs de grau senar (${a} i ${b}): es pot, començant en un i acabant a l'altre (camí d'Euler).`,
      eulerN: k => `Hi ha ${k} vèrtexs de grau senar: no es pot. Perquè es pugui, n'hi ha d'haver 0 o 2.`,
      noConnex: 'El graf no és connex: no es pot passar per totes les arestes.',
      buit: 'Afegeix vèrtexs i arestes en el mode «Construeix».',
      edita: 'Toca un espai buit per posar un vèrtex i dos vèrtexs per unir-los amb una aresta.',
      editaSel: "Ara toca l'altre vèrtex.",
      grau: 'grau',
    },
    en: {
      inici: 'Tap a bank or the island to start.', iniciG: 'Tap a vertex to start.',
      creua: (f, t) => `You have crossed ${f} of ${t}. Pick the next one.`,
      fet: m => m ? 'You did it! You crossed every bridge exactly once.' : 'You did it! You travelled along every edge exactly once.',
      tornat: 'And you are back where you started: it is a circuit!',
      encallat: (f, t) => `You are stuck: ${f} of ${t} done. Undo or start again.`,
      ponts: 'bridges', arestes: 'edges',
      euler0: 'Every vertex has even degree: it can be done, and you finish where you start (Euler circuit). Start anywhere.',
      euler2: (a, b) => `There are exactly two vertices of odd degree (${a} and ${b}): it can be done, starting at one and finishing at the other (Euler path).`,
      eulerN: k => `There are ${k} vertices of odd degree: it can't be done. For it to work there must be 0 or 2.`,
      noConnex: 'The graph is not connected: you cannot cover every edge.',
      buit: 'Add vertices and edges in “Build” mode.',
      edita: 'Tap an empty spot to place a vertex, and two vertices to join them with an edge.',
      editaSel: 'Now tap the other vertex.',
      grau: 'degree',
    },
  };
  const TX = TT[L] || TT.es;
  const arrel = document.getElementById('konigsberg');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const svg = $('#kb-svg');
  const NS = 'http://www.w3.org/2000/svg';

  // ─── Els reptes. Coordenades sobre un llenç de 600 × 400.
  const KB_V = { A: [300, 60], B: [300, 340], C: [190, 200], D: [470, 200] };
  const KB_E = [['A', 'C'], ['A', 'C'], ['B', 'C'], ['B', 'C'], ['C', 'D'], ['A', 'D'], ['B', 'D']];
  // On és cada pont sobre el mapa (per a les mateixes arestes, en ordre).
  const KB_PONTS = [[170, 130, 'v'], [270, 130, 'v'], [170, 270, 'v'], [270, 270, 'v'], [350, 200, 'h'], [480, 130, 'v'], [480, 270, 'v']];
  const KB_TERRA = { A: [300, 55], B: [300, 345], C: [225, 200], D: [485, 200] };
  const cercle = (n, r, cx, cy, ini) => Array.from({ length: n }, (_, i) => [cx + r * Math.cos(ini + 2 * Math.PI * i / n), cy + r * Math.sin(ini + 2 * Math.PI * i / n)]);
  const nomV = i => String.fromCharCode(65 + i);
  function deLlista(punts, arestes) {
    const v = {}; punts.forEach((p, i) => { v[nomV(i)] = p; });
    return { v, e: arestes.map(([a, b]) => [nomV(a), nomV(b)]) };
  }
  const REPTES = {
    konigsberg: () => ({ v: { ...KB_V }, e: KB_E.map(x => x.slice()), mapa: true }),
    konigsberg8: () => ({ v: { ...KB_V }, e: KB_E.map(x => x.slice()).concat([['A', 'B']]) }),
    casa: () => deLlista([[200, 340], [400, 340], [400, 190], [200, 190], [300, 70]], [[0, 1], [1, 2], [2, 3], [3, 0], [0, 2], [1, 3], [2, 4], [3, 4]]),
    estrella: () => { const p = cercle(5, 150, 300, 205, -Math.PI / 2); const e = []; for (let i = 0; i < 5; i++) for (let j = i + 1; j < 5; j++) e.push([i, j]); return deLlista(p, e); },
    quadrat: () => deLlista([[170, 70], [430, 70], [430, 330], [170, 330]], [[0, 1], [1, 2], [2, 3], [3, 0], [0, 2], [1, 3]]),
    graella: () => { const p = []; for (let f = 0; f < 3; f++) for (let c = 0; c < 3; c++) p.push([170 + 130 * c, 70 + 130 * f]); const e = []; for (let f = 0; f < 3; f++) for (let c = 0; c < 3; c++) { const i = 3 * f + c; if (c < 2) e.push([i, i + 1]); if (f < 2) e.push([i, i + 3]); } return deLlista(p, e); },
    buit: () => ({ v: {}, e: [] }),
  };

  const E = { repte: 'konigsberg', g: null, vista: 'mapa', cami: [], inici: null, actual: null, graus: false, edita: false, sel: null, euler: '' };
  function carrega(id) {
    E.repte = id; E.g = REPTES[id](); E.vista = E.g.mapa ? 'mapa' : 'graf'; E.edita = id === 'buit'; E.sel = null;
    reinicia();
  }
  function reinicia() { E.cami = []; E.inici = null; E.actual = null; E.euler = ''; dibuixa(); }

  const usada = i => E.cami.includes(i);
  const altre = (i, v) => E.g.e[i][0] === v ? E.g.e[i][1] : E.g.e[i][0];
  const toca = (i, v) => E.g.e[i][0] === v || E.g.e[i][1] === v;
  const lliures = v => E.g.e.map((_, i) => i).filter(i => !usada(i) && toca(i, v));
  function grau(v) { return E.g.e.reduce((s, [a, b]) => s + (a === v) + (b === v), 0); }

  function triaVertex(v) {
    if (E.edita) return editaVertex(v);
    if (E.inici == null) { E.inici = E.actual = v; return dibuixa(); }
    const ll = lliures(E.actual).filter(i => altre(i, E.actual) === v);
    if (ll.length) creua(ll[0]);
  }
  function creua(i) {
    if (E.edita || E.actual == null || usada(i) || !toca(i, E.actual)) return;
    E.cami.push(i); E.actual = altre(i, E.actual);
    dibuixa();
  }
  function desfes() {
    if (E.edita) { // treu l'última aresta o, si no n'hi ha, l'últim vèrtex
      if (E.g.e.length) E.g.e.pop();
      else { const ks = Object.keys(E.g.v); if (ks.length) delete E.g.v[ks[ks.length - 1]]; }
      E.sel = null; return dibuixa();
    }
    if (!E.cami.length) { E.inici = E.actual = null; return dibuixa(); }
    const i = E.cami.pop(); E.actual = altre(i, E.actual); dibuixa();
  }

  // ─── El mode «Construir».
  function editaVertex(v) {
    if (E.sel == null) { E.sel = v; return dibuixa(); }
    if (E.sel !== v) E.g.e.push([E.sel, v]);
    E.sel = null; E.cami = []; E.inici = E.actual = null; dibuixa();
  }
  function editaBuit(x, y) {
    let i = 0; while (E.g.v[nomV(i)]) i++;
    if (i >= 26) return;
    E.g.v[nomV(i)] = [x, y]; E.sel = null; dibuixa();
  }

  // ─── Euler: els graus i la connexió de les arestes.
  function veredicte() {
    const vs = Object.keys(E.g.v), amb = vs.filter(v => grau(v) > 0);
    if (!E.g.e.length) return TX.buit;
    const vist = new Set([amb[0]]), pila = [amb[0]];
    while (pila.length) { const v = pila.pop(); E.g.e.forEach(([a, b]) => { const w = a === v ? b : b === v ? a : null; if (w && !vist.has(w)) { vist.add(w); pila.push(w); } }); }
    if (amb.some(v => !vist.has(v))) return TX.noConnex;
    const senars = vs.filter(v => grau(v) % 2);
    if (!senars.length) return TX.euler0;
    if (senars.length === 2) return TX.euler2(nom(senars[0]), nom(senars[1]));
    return TX.eulerN(senars.length);
  }
  const nom = v => v;

  // ─── Dibuixar.
  function el(tag, at, pare) { const e = document.createElementNS(NS, tag); for (const k in at) e.setAttribute(k, at[k]); (pare || svg).appendChild(e); return e; }
  // Les arestes repetides entre dos vèrtexs es corben cap a costats diferents.
  function corbes() {
    const grups = {};
    E.g.e.forEach(([a, b], i) => { const k = [a, b].sort().join('|'); (grups[k] = grups[k] || []).push(i); });
    const c = [];
    Object.values(grups).forEach(ids => ids.forEach((i, m) => {
      const [a, b] = E.g.e[i], [x1, y1] = E.g.v[a], [x2, y2] = E.g.v[b];
      const s = a < b ? 1 : -1; // el mateix costat per a A→C que per a C→A
      const off = (m - (ids.length - 1) / 2) * 46 * s;
      const len = Math.hypot(x2 - x1, y2 - y1) || 1, nx = -(y2 - y1) / len, ny = (x2 - x1) / len;
      const mx = (x1 + x2) / 2 + nx * off, my = (y1 + y2) / 2 + ny * off;
      c[i] = { d: `M${x1},${y1} Q${2 * mx - (x1 + x2) / 2},${2 * my - (y1 + y2) / 2} ${x2},${y2}`, mx, my };
    }));
    return c;
  }

  function dibuixa() {
    svg.innerHTML = '';
    arrel.dataset.vista = E.vista;
    arrel.classList.toggle('kb-edita', E.edita);
    const total = E.g.e.length, fets = E.cami.length;
    const pot = E.actual != null ? lliures(E.actual) : [];
    if (E.vista === 'mapa') dibuixaMapa(pot); else dibuixaGraf(pot);
    // El missatge.
    let msg, ok = false, ko = false;
    if (E.edita) msg = E.sel ? TX.editaSel : TX.edita;
    else if (!total) msg = TX.buit;
    else if (E.inici == null) msg = E.vista === 'mapa' ? TX.inici : TX.iniciG;
    else if (fets === total) { msg = TX.fet(E.vista === 'mapa') + (E.actual === E.inici ? ' ' + TX.tornat : ''); ok = true; }
    else if (!pot.length) { msg = TX.encallat(fets, total); ko = true; }
    else msg = TX.creua(fets, total);
    $('#kb-msg').textContent = msg;
    $('#kb-msg').className = 'kb-msg' + (ok ? ' ok' : ko ? ' ko' : '');
    $('#kb-euler').textContent = E.euler;
    $('#kb-vista').hidden = !E.g.mapa;
    arrel.querySelectorAll('[data-vista]').forEach(b => { const on = b.dataset.vista === E.vista; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    $('#kb-graus').checked = E.graus;
    $('#kb-construeix').classList.toggle('on', E.edita);
    $('#kb-construeix').setAttribute('aria-pressed', E.edita);
    $('#kb-construeix').disabled = E.vista === 'mapa';
    $('#kb-desfes').disabled = E.edita ? !(E.g.e.length || Object.keys(E.g.v).length) : E.inici == null;
    $('#kb-repte').value = E.repte;
  }

  function dibuixaMapa(pot) {
    el('rect', { x: 0, y: 0, width: 600, height: 400, class: 'kb-terra' });
    // L'aigua: dos braços de llevant a ponent, el canal entre l'illa i la terra
    // de l'est, i el riu ja ajuntat a l'oest de l'illa.
    const aigua = 'M0,110 H600 V150 H370 V250 H600 V290 H0 Z M120,150 V250 H330 V150 Z';
    el('path', { d: aigua, class: 'kb-aigua', 'fill-rule': 'evenodd' });
    Object.entries(KB_TERRA).forEach(([v, [x, y]]) => {
      const g = el('g', { class: 'kb-zona' + (v === E.actual ? ' actual' : ''), 'data-v': v, tabindex: 0, role: 'button', 'aria-label': v });
      const [w, h] = v === 'C' ? [150, 70] : v === 'D' ? [150, 70] : [520, 70];
      el('rect', { x: x - w / 2, y: y - h / 2, width: w, height: h, rx: 14, class: 'kb-zona-fons' }, g);
      el('text', { x, y: y + 9, class: 'kb-lletra' }, g).textContent = v + (E.graus ? ` · ${grau(v)}` : '');
    });
    KB_PONTS.forEach(([x, y, o], i) => {
      const cls = 'kb-pont' + (usada(i) ? ' usat' : '') + (pot.includes(i) ? ' pot' : '');
      const g = el('g', { class: cls, 'data-e': i, tabindex: 0, role: 'button', 'aria-label': String(i + 1) });
      const [w, h] = o === 'v' ? [24, 62] : [62, 24];
      el('rect', { x: x - w / 2 - 10, y: y - h / 2 - 6, width: w + 20, height: h + 12, class: 'kb-tap' }, g);
      el('rect', { x: x - w / 2, y: y - h / 2, width: w, height: h, rx: 5, class: 'kb-pont-fons' }, g);
      if (usada(i)) el('text', { x, y: y + 5, class: 'kb-ordre' }, g).textContent = E.cami.indexOf(i) + 1;
    });
    if (E.actual) { const [x, y] = KB_TERRA[E.actual]; el('circle', { cx: x + (E.actual === 'A' || E.actual === 'B' ? 60 : 0), cy: y - 20, r: 9, class: 'kb-tu' }); }
  }

  function dibuixaGraf(pot) {
    const c = corbes();
    E.g.e.forEach((_, i) => {
      const cls = 'kb-aresta' + (usada(i) ? ' usat' : '') + (pot.includes(i) ? ' pot' : '');
      const g = el('g', { class: cls, 'data-e': i });
      el('path', { d: c[i].d, class: 'kb-tap' }, g);
      el('path', { d: c[i].d, class: 'kb-linia' }, g);
      if (usada(i)) {
        el('circle', { cx: c[i].mx, cy: c[i].my, r: 11, class: 'kb-ordre-fons' }, g);
        el('text', { x: c[i].mx, y: c[i].my + 4, class: 'kb-ordre' }, g).textContent = E.cami.indexOf(i) + 1;
      }
    });
    Object.entries(E.g.v).forEach(([v, [x, y]]) => {
      const d = grau(v);
      const cls = 'kb-vertex' + (v === E.actual ? ' actual' : '') + (v === E.sel ? ' sel' : '') + (E.graus && d % 2 ? ' senar' : '');
      const g = el('g', { class: cls, 'data-v': v, tabindex: 0, role: 'button', 'aria-label': v });
      el('circle', { cx: x, cy: y, r: 20, class: 'kb-v-fons' }, g);
      el('text', { x, y: y + 6, class: 'kb-lletra' }, g).textContent = v;
      if (E.graus) el('text', { x: x + 27, y: y - 18, class: 'kb-grau' }, g).textContent = d;
    });
  }

  // ─── Tocs.
  svg.addEventListener('click', ev => {
    const e = ev.target.closest('[data-e]'), v = ev.target.closest('[data-v]');
    if (v) return triaVertex(v.dataset.v);
    if (e) {
      if (E.edita) return;
      const i = +e.dataset.e;
      if (E.inici == null) return; // primer es tria on es comença
      return creua(i);
    }
    if (E.edita) {
      const pt = svg.createSVGPoint(); pt.x = ev.clientX; pt.y = ev.clientY;
      const p = pt.matrixTransform(svg.getScreenCTM().inverse());
      editaBuit(Math.round(p.x), Math.round(p.y));
    }
  });
  svg.addEventListener('keydown', ev => { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); ev.target.dispatchEvent(new MouseEvent('click', { bubbles: true })); } });
  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button'); if (!b || b.disabled) return;
    if (b.dataset.vista) { E.vista = b.dataset.vista; dibuixa(); }
    else if (b.id === 'kb-desfes') desfes();
    else if (b.id === 'kb-reinicia') reinicia();
    else if (b.id === 'kb-pot') { E.euler = veredicte(); E.graus = true; dibuixa(); }
    else if (b.id === 'kb-construeix') { E.edita = !E.edita; E.g.mapa = false; E.sel = null; E.cami = []; E.inici = E.actual = null; E.euler = ''; dibuixa(); }
  });
  $('#kb-graus').addEventListener('change', ev => { E.graus = ev.target.checked; dibuixa(); });
  $('#kb-repte').addEventListener('change', ev => carrega(ev.target.value));
  carrega('konigsberg');
})();
