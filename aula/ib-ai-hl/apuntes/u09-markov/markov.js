/* Mini-apps dels apunts fixos de cadenes de Markov i valors propis (IB AI HL, U09 Matrius).
 *
 * Cada <div class="mini-app" data-app="…" data-c='{…}'> de la pàgina és una eina:
 *   cadena    → diagrama de transició, matriu T editable, estat inicial i n: s_n = Tⁿ s₀,
 *               barres de s_n, evolució de cada estat i estat estacionari.
 *   propios   → una matriu 2×2 i un vector v que s'arrossega: v i Mv; quan són paral·lels,
 *               v és un vector propi. Polinomi característic, valors i vectors propis.
 *   potencias → M = PDP⁻¹, Mⁿ = PDⁿP⁻¹ i s_n = c₁λ₁ⁿv₁ + c₂λ₂ⁿv₂ amb el gràfic de s_n.
 * La geometria del diagrama és la de grafos.js (U15), que s'ha de carregar abans
 * (window.GrafosALG). SVG propi, sense biblioteques; colors de apunts.css.
 * Els textos s'escriuen en castellà i es tradueixen a TR; en anglès, punt decimal.
 */
(function () {
  'use strict';
  var NS = 'http://www.w3.org/2000/svg';
  var LANG = (typeof document !== 'undefined' && (document.documentElement.lang || 'es').slice(0, 2)) || 'es';
  var TR = {
    ca: {
      'Matriz de transición': 'Matriu de transició', 'desde': 'des de', 'hacia': 'cap a', 'Estado inicial': 'Estat inicial',
      'Pasos': 'Passos', 'Estado estacionario': 'Estat estacionari', 'Suma de la columna': 'Suma de la columna',
      'Cada columna tiene que sumar 1.': 'Cada columna ha de sumar 1.', 'El estado inicial tiene que sumar 1.': "L'estat inicial ha de sumar 1.", 'El estado inicial no puede tener valores negativos.': "L'estat inicial no pot tenir valors negatius.",
      'Estado después de': 'Estat després de', 'pasos': 'passos', 'paso': 'pas', 'Evolución de cada estado': 'Evolució de cada estat',
      'La cadena es regular: tiende al estado estacionario sea cual sea el inicio.': "La cadena és regular: tendeix a l'estat estacionari sigui quin sigui l'inici.",
      'La cadena no es regular: puede no estabilizarse o depender del inicio.': "La cadena no és regular: pot no estabilitzar-se o dependre de l'inici.",
      'Restablecer': 'Restableix', 'Arrastra la punta de v.': 'Arrossega la punta de v.', 'Ejemplo': 'Exemple',
      'v es un vector propio': 'v és un vector propi', 'Polinomio característico': 'Polinomi característic',
      'Valores propios': 'Valors propis', 'Vectores propios': 'Vectors propis', 'no hay reales (complejos)': "no n'hi ha de reals (complexos)",
      'valor propio doble': 'valor propi doble', 'Estirar': 'Estirar', 'Markov': 'Màrkov', 'Rotación': 'Rotació', 'Cizalla': 'Cisallament', 'Simetría': 'Simetria',
      'v y Mv no son paralelos: v no es vector propio.': 'v i Mv no són paral·lels: v no és vector propi.',
      'Las rectas discontinuas son las direcciones propias.': 'Les rectes discontínues són les direccions pròpies.',
      'No se puede diagonalizar con valores propios reales distintos.': 'No es pot diagonalitzar amb valors propis reals diferents.',
      'Coeficientes del estado inicial': "Coeficients de l'estat inicial", 'tiende a': 'tendeix a', 'crece sin límite': 'creix sense límit',
      'El término con': 'El terme amb', 'se apaga': "s'apaga", 'No se ha podido cargar la mini-app.': "No s'ha pogut carregar la mini-app.",
      'componente': 'component', 'Potencia': 'Potència'
    },
    en: {
      'Matriz de transición': 'Transition matrix', 'desde': 'from', 'hacia': 'to', 'Estado inicial': 'Initial state',
      'Pasos': 'Steps', 'Estado estacionario': 'Steady state', 'Suma de la columna': 'Column sum',
      'Cada columna tiene que sumar 1.': 'Every column must add up to 1.', 'El estado inicial tiene que sumar 1.': 'The initial state must add up to 1.', 'El estado inicial no puede tener valores negativos.': 'The initial state cannot have negative values.',
      'Estado después de': 'State after', 'pasos': 'steps', 'paso': 'step', 'Evolución de cada estado': 'How each state evolves',
      'La cadena es regular: tiende al estado estacionario sea cual sea el inicio.': 'The chain is regular: it tends to the steady state whatever the start.',
      'La cadena no es regular: puede no estabilizarse o depender del inicio.': 'The chain is not regular: it may not settle, or may depend on the start.',
      'Restablecer': 'Reset', 'Arrastra la punta de v.': 'Drag the tip of v.', 'Ejemplo': 'Example',
      'v es un vector propio': 'v is an eigenvector', 'Polinomio característico': 'Characteristic polynomial',
      'Valores propios': 'Eigenvalues', 'Vectores propios': 'Eigenvectors', 'no hay reales (complejos)': 'no real ones (complex)',
      'valor propio doble': 'repeated eigenvalue', 'Estirar': 'Stretch', 'Markov': 'Markov', 'Rotación': 'Rotation', 'Cizalla': 'Shear', 'Simetría': 'Reflection',
      'v y Mv no son paralelos: v no es vector propio.': 'v and Mv are not parallel: v is not an eigenvector.',
      'Las rectas discontinuas son las direcciones propias.': 'The dashed lines are the eigen-directions.',
      'No se puede diagonalizar con valores propios reales distintos.': 'It cannot be diagonalised with distinct real eigenvalues.',
      'Coeficientes del estado inicial': 'Coefficients of the initial state', 'tiende a': 'tends to', 'crece sin límite': 'grows without bound',
      'El término con': 'The term with', 'se apaga': 'dies away', 'No se ha podido cargar la mini-app.': 'The mini-app could not be loaded.',
      'componente': 'component', 'Potencia': 'Power'
    }
  };
  function T(s) { var d = TR[LANG]; return d && d[s] !== undefined ? d[s] : s; }
  function fmt(x, d) {
    if (!isFinite(x)) return x > 0 ? '∞' : '−∞';
    if (d === undefined) d = 4;
    var s = Number(x).toFixed(d);
    if (s.indexOf('.') >= 0) s = s.replace(/0+$/, '').replace(/\.$/, '');
    if (s === '-0') s = '0';
    return s.replace('-', '−').replace('.', LANG === 'en' ? '.' : ',');
  }
  function num(v) {
    v = String(v === undefined || v === null ? '' : v).trim().replace(',', '.').replace('−', '-');
    if (v === '') return null;
    var n = Number(v);
    return isFinite(n) ? n : null;
  }

  // ─── Àlgebra (pura: també es prova amb node) ─────────────────────────────
  function mul(A, B) { return A.map(function (f) { return B[0].map(function (_, j) { return f.reduce(function (s, a, k) { return s + a * B[k][j]; }, 0); }); }); }
  function mulv(A, v) { return A.map(function (f) { return f.reduce(function (s, a, k) { return s + a * v[k]; }, 0); }); }
  function pot(A, n) { var R = A.map(function (f, i) { return f.map(function (_, j) { return i === j ? 1 : 0; }); }); for (var i = 0; i < n; i++) R = mul(R, A); return R; }
  // Resol A x = b per Gauss amb pivotatge; null si és singular.
  function resol(A, b) {
    var n = A.length, M = A.map(function (f, i) { return f.slice().concat([b[i]]); });
    for (var c = 0; c < n; c++) {
      var p = c; for (var r = c + 1; r < n; r++) if (Math.abs(M[r][c]) > Math.abs(M[p][c])) p = r;
      if (Math.abs(M[p][c]) < 1e-12) return null;
      var t = M[c]; M[c] = M[p]; M[p] = t;
      for (r = 0; r < n; r++) if (r !== c) { var f = M[r][c] / M[c][c]; for (var k = c; k <= n; k++) M[r][k] -= f * M[c][k]; }
    }
    return M.map(function (f, i) { return f[n] / f[i]; });
  }
  // Estat estacionari: (T − I)s = 0 amb la darrera equació canviada per Σs = 1.
  function estacionari(Tm) {
    var n = Tm.length, A = Tm.map(function (f, i) { return f.map(function (x, j) { return x - (i === j ? 1 : 0); }); }), b = A.map(function () { return 0; });
    A[n - 1] = A[n - 1].map(function () { return 1; }); b[n - 1] = 1;
    return resol(A, b);
  }
  // Regular: alguna potència amb tots els elements positius (n² − 2n + 2 n'hi ha prou).
  function regular(Tm) {
    var n = Tm.length, P = Tm, k = 1, lim = n * n - 2 * n + 2;
    for (; k <= lim; k++) { if (P.every(function (f) { return f.every(function (x) { return x > 1e-12; }); })) return true; P = mul(P, Tm); }
    return false;
  }
  // Valors i vectors propis d'una 2×2.
  function propis2(M) {
    var a = M[0][0], b = M[0][1], c = M[1][0], d = M[1][1], tr = a + d, det = a * d - b * c, disc = tr * tr - 4 * det;
    var r = { tr: tr, det: det, disc: disc, l: [], v: [] };
    if (disc < -1e-12) { r.complex = [tr / 2, Math.sqrt(-disc) / 2]; return r; }
    var s = Math.sqrt(Math.max(0, disc)), l = disc < 1e-12 ? [tr / 2] : [(tr + s) / 2, (tr - s) / 2];
    l.forEach(function (x) {
      var v;
      if (Math.abs(b) > 1e-12 || Math.abs(x - a) > 1e-12) v = [b, x - a];
      if (!v || (Math.abs(v[0]) < 1e-12 && Math.abs(v[1]) < 1e-12)) v = [x - d, c];
      if (Math.abs(v[0]) < 1e-12 && Math.abs(v[1]) < 1e-12) v = null; // M = λI: tots ho són
      r.l.push(x); r.v.push(v);
    });
    return r;
  }
  // Diagonalització 2×2 (valors propis reals diferents): P, D, P⁻¹.
  function diagonal(M) {
    var r = propis2(M);
    if (r.l.length !== 2 || !r.v[0] || !r.v[1]) return null;
    var v1 = bonic(r.v[0]), v2 = bonic(r.v[1]);
    var P = [[v1[0], v2[0]], [v1[1], v2[1]]], dP = P[0][0] * P[1][1] - P[0][1] * P[1][0];
    var Pi = [[P[1][1] / dP, -P[0][1] / dP], [-P[1][0] / dP, P[0][0] / dP]];
    return { l: r.l, v: [v1, v2], P: P, D: [[r.l[0], 0], [0, r.l[1]]], Pi: Pi };
  }
  // Un vector propi «bonic»: enters petits si es pot, primer component positiu.
  function bonic(v) {
    var m = Math.max(Math.abs(v[0]), Math.abs(v[1])), w = [v[0] / m, v[1] / m];
    for (var k = 1; k <= 12; k++) {
      var x = w.map(function (t) { return t * k; });
      var ok = x.every(function (t) { return Math.abs(t - Math.round(t)) < 1e-9; });
      if (ok) { w = x.map(Math.round); break; }
    }
    if (w[0] < 0 || (w[0] === 0 && w[1] < 0)) w = w.map(function (t) { return -t; });
    return w.map(function (t) { return t === 0 ? 0 : t; });
  }
  var ALG = { mul: mul, mulv: mulv, pot: pot, resol: resol, estacionari: estacionari, regular: regular, propis2: propis2, diagonal: diagonal, bonic: bonic };
  if (typeof module !== 'undefined' && module.exports) { module.exports = ALG; return; }

  // ─── DOM ─────────────────────────────────────────────────────────────────
  function el(tag, attrs, html) {
    var e = document.createElement(tag);
    for (var k in attrs || {}) e.setAttribute(k, attrs[k]);
    if (html !== undefined) e.innerHTML = html;
    return e;
  }
  function sv(tag, a, pare) { var e = document.createElementNS(NS, tag); for (var k in a) e.setAttribute(k, a[k]); if (pare) pare.appendChild(e); return e; }
  function txt(pare, x, y, t, cls, anc) { var e = sv('text', { x: x, y: y, 'class': cls || 'ch-txt', 'text-anchor': anc || 'middle' }, pare); e.textContent = t; return e; }
  function boto(cont, text, f) { var b = el('button', { type: 'button', 'class': 'btn btn-secondary ma-btn' }, text); b.addEventListener('click', f); cont.appendChild(b); return b; }
  // Lliscador amb l'etiqueta d'amplada fixa (no salta en arrossegar) i un redibuix per fotograma.
  function lliscador(cont, nom, min, max, pas, val, cb) {
    var w = el('label', { 'class': 'ma-ctl' }), lab = el('span', { 'class': 'ma-lab' });
    var inp = el('input', { type: 'range', min: min, max: max, step: pas, value: val, 'aria-label': nom });
    w.appendChild(lab); w.appendChild(inp); cont.appendChild(w);
    function text(v) { return nom + ' = <b>' + fmt(v, 2) + '</b>'; }
    lab.style.display = 'inline-block';
    var mx = 0; [min, max, val].forEach(function (m) { lab.innerHTML = text(m); mx = Math.max(mx, lab.getBoundingClientRect().width); });
    lab.style.minWidth = mx ? Math.ceil(mx + 2) + 'px' : (nom.length + 6) + 'ch';
    lab.innerHTML = text(val);
    var pendent = false;
    inp.addEventListener('input', function () {
      lab.innerHTML = text(Number(inp.value));
      if (pendent) return; pendent = true;
      requestAnimationFrame(function () { pendent = false; cb(); });
    });
    return { get v() { return Number(inp.value); }, set v(x) { inp.value = x; lab.innerHTML = text(Number(x)); }, el: inp };
  }
  function selector(cont, etiqueta, opcions, val, cb) {
    var lab = el('label', { 'class': 'ma-ctl ma-num' });
    lab.appendChild(el('span', { 'class': 'ma-lab' }, etiqueta));
    var s = el('select', {}, opcions.map(function (o, i) { return '<option value="' + i + '"' + (i === val ? ' selected' : '') + '>' + o + '</option>'; }).join(''));
    lab.appendChild(s); cont.appendChild(lab); s.addEventListener('change', cb);
    return s;
  }
  // Una matriu en HTML amb claudàtors; f(x, i, j) dona el contingut de cada casella.
  function matHTML(M, f, cls) {
    return '<table class="mk-mat' + (cls ? ' ' + cls : '') + '">' + M.map(function (fila, i) {
      return '<tr>' + fila.map(function (x, j) { return '<td>' + (f ? f(x, i, j) : fmt(x, 4)) + '</td>'; }).join('') + '</tr>';
    }).join('') + '</table>';
  }
  function colHTML(v, d) { return matHTML(v.map(function (x) { return [x]; }), function (x) { return fmt(x, d === undefined ? 4 : d); }); }
  function vecTxt(v, d) { return '(' + v.map(function (x) { return fmt(x, d === undefined ? 4 : d); }).join(LANG === 'en' ? ', ' : '; ') + ')'; }
  var COLORS = ['#4f46e5', '#d97706', '#059669', '#dc2626'];

  // Gràfic de línies: sèries [{y: [...], c: color, lim}] per a n = 0..N, amb la marca a n.
  function linies(svg, series, N, nmark, ymax) {
    var real = svg.getBoundingClientRect().width || 600, W = Math.max(300, Math.min(900, real)), H = 200, pl = 40, pr = 10, pt = 10, pb = 26;
    svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H); svg.innerHTML = '';
    var top = ymax || 1, sx = function (n) { return pl + n / N * (W - pl - pr); }, sy = function (y) { return H - pb - y / top * (H - pt - pb); };
    sv('line', { x1: pl, x2: W - pr, y1: sy(0), y2: sy(0), 'class': 'ch-eix' }, svg);
    var pasy = top <= 1 ? 0.25 : Math.pow(10, Math.floor(Math.log10(top / 2)));
    if (top / pasy > 6) pasy *= 2;
    for (var y = pasy; y <= top + 1e-9; y += pasy) { sv('line', { x1: pl, x2: W - pr, y1: sy(y), y2: sy(y), 'class': 'ch-guia' }, svg); txt(svg, pl - 5, sy(y) + 4, fmt(y, 2), 'ch-txt', 'end'); }
    txt(svg, pl - 5, sy(0) + 4, '0', 'ch-txt', 'end');
    var pasx = N <= 12 ? 1 : N <= 30 ? 5 : 10;
    for (var n = 0; n <= N; n += pasx) txt(svg, sx(n), H - pb + 15, String(n));
    sv('line', { x1: sx(nmark), x2: sx(nmark), y1: pt, y2: sy(0), 'class': 'ch-mitjana' }, svg);
    series.forEach(function (s) {
      if (s.lim !== undefined && isFinite(s.lim) && s.lim <= top) sv('line', { x1: pl, x2: W - pr, y1: sy(s.lim), y2: sy(s.lim), stroke: s.c, 'stroke-width': 1, 'stroke-dasharray': '5 4', opacity: 0.7 }, svg);
      var d = s.y.map(function (y, n) { return (n ? 'L' : 'M') + sx(n).toFixed(1) + ' ' + sy(Math.max(Math.min(y, top * 1.05), -top * 0.02)).toFixed(1); }).join('');
      sv('path', { d: d, fill: 'none', stroke: s.c, 'stroke-width': 2 }, svg);
      sv('circle', { cx: sx(nmark), cy: sy(Math.min(s.y[nmark], top * 1.05)), r: 4, fill: s.c }, svg);
    });
  }

  // Diagrama de transició amb la geometria de grafos.js: arestes j → i amb T[i][j] > 0.
  var POS = { 2: [[22, 50], [78, 50]], 3: [[50, 4], [12, 96], [88, 96]], 4: [[15, 10], [85, 10], [85, 90], [15, 90]] };
  function diagrama(svg, noms, Tm, pos) {
    var G = window.GrafosALG, n = noms.length, W = 600, H = 300;
    var P = (pos || POS[n]).map(function (p) { return [24 + p[0] / 100 * (W - 48), 22 + p[1] / 100 * (H - 44)]; }), E = [];
    for (var j = 0; j < n; j++) for (var i = 0; i < n; i++) if (Tm[i][j] > 1e-12) E.push([j, i, Tm[i][j]]);
    svg.innerHTML = '';
    if (!G) return;
    var geo = G.geometria(P, E, { pesos: true, fmt: function (x) { return fmt(x, 3); } }), c = geo.caixa;
    svg.setAttribute('viewBox', [c[0], c[1], c[2], c[3]].map(function (x) { return x.toFixed(1); }).join(' '));
    svg.style.maxWidth = Math.round(c[2] * 0.95) + 'px';
    var defs = sv('defs', {}, svg), mk = sv('marker', { id: 'mkfa', viewBox: '0 0 10 10', refX: 9, refY: 5, markerWidth: 7, markerHeight: 7, orient: 'auto-start-reverse' }, defs);
    sv('path', { d: 'M0 0L10 5L0 10z', 'class': 'gr-fletxa' }, mk);
    E.forEach(function (a, k) {
      var r = geo.arestes[k];
      sv('path', { d: r.d, 'class': 'gr-aresta', 'marker-end': 'url(#mkfa)' }, svg);
      var p = r.pes;
      if (p) { sv('rect', { x: p.x - p.w / 2, y: p.y - 10, width: p.w, height: 20, rx: 5, 'class': 'gr-pesfons' }, svg); txt(svg, p.x, p.y + 4, p.text, 'gr-pestxt'); }
    });
    P.forEach(function (p, i) {
      sv('circle', { cx: p[0], cy: p[1], r: 16, 'class': 'gr-vertex' }, svg);
      txt(svg, p[0], p[1] + 5, noms[i], 'gr-nom');
    });
  }

  var APPS = {};

  // ─── 1. Cadena de Markov ─────────────────────────────────────────────────
  APPS.cadena = function (arrel, c) {
    var noms = c.estados, n = noms.length, T0 = c.T.map(function (f) { return f.slice(); }), s00 = c.s0.slice();
    var total = c.total || 0; // > 0: el vector inicial són quantitats (persones, cotxes…)
    var Tm, s0;
    var dalt = el('div', { 'class': 'mk-dalt' });
    var svgD = sv('svg', { 'class': 'gr-svg mk-diag', role: 'img' });
    var dreta = el('div', { 'class': 'mk-taules' });
    dalt.appendChild(svgD); dalt.appendChild(dreta); arrel.appendChild(dalt);
    var ctl = el('div', { 'class': 'ma-ctls' }); arrel.appendChild(ctl);
    var nn = lliscador(ctl, 'n', 0, c.nmax || 20, 1, c.n === undefined ? 1 : c.n, pinta);
    boto(ctl, T('Restablecer'), function () { posa(); pinta(); });
    var svgB = sv('svg', { 'class': 'ma-svg', role: 'img' }); arrel.appendChild(svgB);
    var svgL = sv('svg', { 'class': 'ma-svg', role: 'img' });
    if (c.linies !== false) { arrel.appendChild(el('div', { 'class': 'mk-cap' }, T('Evolución de cada estado'))); arrel.appendChild(svgL); }
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); arrel.appendChild(out);
    // Taula de T (columna = des de) i de s₀, amb caselles si es pot editar.
    var tT = el('table', { 'class': 'ma-taula mk-t' }), tS = el('table', { 'class': 'ma-taula mk-t' });
    dreta.appendChild(el('div', { 'class': 'mk-cap' }, T('Matriz de transición') + ' <span class="mk-nota">(' + T('desde') + ' →, ' + T('hacia') + ' ↓)</span>'));
    dreta.appendChild(tT);
    dreta.appendChild(el('div', { 'class': 'mk-cap' }, T('Estado inicial') + ' s₀'));
    dreta.appendChild(tS);
    var inT = [], inS = [];
    function casella(v, ed) { return ed ? '<input type="text" inputmode="decimal" value="' + fmt(v, 4) + '">' : fmt(v, 4); }
    function construeix() {
      var ed = c.edita !== false;
      var h = '<tr><th></th>' + noms.map(function (x) { return '<th>' + x + '</th>'; }).join('') + '</tr>';
      for (var i = 0; i < n; i++) h += '<tr><th>' + noms[i] + '</th>' + Tm[i].map(function (x) { return '<td>' + casella(x, ed) + '</td>'; }).join('') + '</tr>';
      h += '<tr class="mk-suma"><th>Σ</th>' + noms.map(function () { return '<td></td>'; }).join('') + '</tr>';
      tT.innerHTML = h;
      tS.innerHTML = '<tr>' + noms.map(function (x) { return '<th>' + x + '</th>'; }).join('') + '</tr><tr>' + s0.map(function (x) { return '<td>' + casella(x, ed) + '</td>'; }).join('') + '</tr>';
      inT = tT.querySelectorAll('input'); inS = tS.querySelectorAll('input');
      [].forEach.call(inT, function (inp, k) { inp.addEventListener('input', function () { var v = num(inp.value); if (v !== null) Tm[Math.floor(k / n)][k % n] = v; pinta(); }); });
      [].forEach.call(inS, function (inp, k) { inp.addEventListener('input', function () { var v = num(inp.value); if (v !== null) s0[k] = v; pinta(); }); });
    }
    function posa() { Tm = T0.map(function (f) { return f.slice(); }); s0 = s00.slice(); construeix(); nn.v = c.n === undefined ? 1 : c.n; }
    function pinta() {
      var N = nn.v, ok = true, sumes = [];
      for (var j = 0; j < n; j++) { var s = 0; for (var i = 0; i < n; i++) s += Tm[i][j]; sumes.push(s); if (Math.abs(s - 1) > 1e-6 || Tm.some(function (f) { return f[j] < 0; })) ok = false; }
      [].forEach.call(tT.querySelectorAll('.mk-suma td'), function (td, j) { td.textContent = fmt(sumes[j], 4); td.className = Math.abs(sumes[j] - 1) > 1e-6 ? 'ma-mal' : ''; });
      var sumS = s0.reduce(function (a, b) { return a + b; }, 0);
      diagrama(svgD, noms, Tm, c.pos);
      if (!ok) { out.innerHTML = '<span class="ma-mal">' + T('Cada columna tiene que sumar 1.') + '</span>'; svgB.innerHTML = ''; svgL.innerHTML = ''; return; }
      if (s0.some(function (x) { return x < 0; })) { out.innerHTML = '<span class="ma-mal">' + T('El estado inicial no puede tener valores negativos.') + '</span>'; svgB.innerHTML = ''; svgL.innerHTML = ''; return; }
      if (!total && Math.abs(sumS - 1) > 1e-6) { out.innerHTML = '<span class="ma-mal">' + T('El estado inicial tiene que sumar 1.') + '</span>'; svgB.innerHTML = ''; svgL.innerHTML = ''; return; }
      var NM = Math.max(c.nmax || 20, N), hist = [s0];
      for (var k = 1; k <= NM; k++) hist.push(mulv(Tm, hist[k - 1]));
      var sn = hist[N], est = estacionari(Tm), reg = regular(Tm), escala = total ? sumS : 1;
      var estQ = est ? est.map(function (x) { return x * escala; }) : null;
      // Barres: s_n (índigo) i, amb contorn discontinu, l'estacionari.
      var real = svgB.getBoundingClientRect().width || 600, W = Math.max(300, Math.min(900, real)), H = 170, pl = 40, pb = 24, pt = 18;
      svgB.setAttribute('viewBox', '0 0 ' + W + ' ' + H); svgB.innerHTML = '';
      var top = Math.max.apply(null, sn.concat(estQ && reg ? estQ : []).concat([escala * 0.25])) * 1.12;
      var sy = function (y) { return H - pb - y / top * (H - pt - pb); }, amp = (W - pl - 10) / n;
      sv('line', { x1: pl, x2: W - 10, y1: sy(0), y2: sy(0), 'class': 'ch-eix' }, svgB);
      sn.forEach(function (y, i) {
        var x = pl + amp * (i + 0.5), w = Math.min(70, amp * 0.55);
        sv('rect', { x: x - w / 2, y: sy(y), width: w, height: Math.max(0, sy(0) - sy(y)), fill: COLORS[i % 4], opacity: 0.85 }, svgB);
        if (estQ && reg) sv('rect', { x: x - w / 2 - 4, y: sy(estQ[i]), width: w + 8, height: Math.max(0, sy(0) - sy(estQ[i])), fill: 'none', stroke: 'var(--text-soft)', 'stroke-dasharray': '5 3' }, svgB);
        txt(svgB, x, sy(estQ && reg ? Math.max(y, estQ[i]) : y) - 6, fmt(y, total ? 0 : 3), 'ch-txt ch-txt-on');
        txt(svgB, x, H - pb + 16, noms[i], 'ch-txt');
      });
      if (c.linies !== false) linies(svgL, sn.map(function (_, i) { return { y: hist.slice(0, NM + 1).map(function (h) { return h[i]; }), c: COLORS[i % 4], lim: estQ && reg ? estQ[i] : undefined }; }), NM, N, top);
      var o = T('Estado después de') + ' ' + N + ' ' + T(N === 1 ? 'paso' : 'pasos') + ': s<sub>' + N + '</sub> = T<sup>' + N + '</sup>s₀ = <b>' + vecTxt(sn, total ? 1 : 4) + '</b>';
      if (est) o += '<br>' + T('Estado estacionario') + ': s = ' + vecTxt(estQ, total ? 1 : 4) + ' <span class="mk-nota">(Ts = s, Σ = ' + fmt(escala, 2) + '; ' + (LANG === 'en' ? 'dashed bars' : LANG === 'ca' ? 'barres discontínues' : 'barras discontinuas') + ')</span>';
      o += '<br><span class="' + (reg ? 'ma-bien' : 'ma-mal') + '">' + T(reg ? 'La cadena es regular: tiende al estado estacionario sea cual sea el inicio.' : 'La cadena no es regular: puede no estabilizarse o depender del inicio.') + '</span>';
      out.innerHTML = o;
    }
    posa(); pinta();
  };

  // ─── 2. Valors i vectors propis: v i Mv ──────────────────────────────────
  var COMPTA = 0;
  var PRESETS = [
    ['Markov', [[0.8, 0.3], [0.2, 0.7]]], ['Estirar', [[3, 1], [0, 2]]], ['Simetría', [[0, 1], [1, 0]]], ['Rotación', [[0, -1], [1, 0]]], ['Cizalla', [[1, 1], [0, 1]]]
  ];
  APPS.propios = function (arrel, c) {
    var id = ++COMPTA, M0 = c.M || PRESETS[0][1], M = M0.map(function (f) { return f.slice(); }), v = (c.v || [1, 0.4]).slice(), R = c.R || 4;
    var ctl = el('div', { 'class': 'ma-ctls' }); arrel.appendChild(ctl);
    var tM = el('table', { 'class': 'ma-taula mk-t mk-m' }); ctl.appendChild(el('span', { 'class': 'ma-lab' }, 'M =')); ctl.appendChild(tM);
    var sel = selector(ctl, T('Ejemplo'), PRESETS.map(function (p) { return T(p[0]); }), -1, function () { M = PRESETS[+sel.value][1].map(function (f) { return f.slice(); }); omple(); pinta(); });
    var op0 = el('option', { value: '-1', selected: 'selected', disabled: 'disabled' }, '—'); sel.insertBefore(op0, sel.firstChild);
    var cos = el('div', { 'class': 'mk-dalt' }); arrel.appendChild(cos);
    var svg = sv('svg', { 'class': 'mk-plano', viewBox: '0 0 320 320', role: 'img' }); cos.appendChild(svg);
    var out = el('div', { 'class': 'ma-out mk-taules', 'aria-live': 'polite' }); cos.appendChild(out);
    function omple() {
      tM.innerHTML = M.map(function (f, i) { return '<tr>' + f.map(function (x, j) { return '<td><input type="text" inputmode="decimal" data-i="' + i + '" data-j="' + j + '" value="' + fmt(x, 4) + '"></td>'; }).join('') + '</tr>'; }).join('');
      [].forEach.call(tM.querySelectorAll('input'), function (inp) { inp.addEventListener('input', function () { var x = num(inp.value); if (x !== null) { M[+inp.dataset.i][+inp.dataset.j] = x; pinta(); } }); });
    }
    var S = 320, X = function (x) { return S / 2 + x / R * (S / 2 - 12); }, Y = function (y) { return S / 2 - y / R * (S / 2 - 12); };
    function fletxa(p, cls, nom, col) {
      var g = sv('g', {}, svg), x = X(p[0]), y = Y(p[1]), L = Math.hypot(x - S / 2, y - S / 2);
      if (L < 1) return g;
      var ux = (x - S / 2) / L, uy = (y - S / 2) / L, b = [x - ux * 9, y - uy * 9];
      sv('line', { x1: S / 2, y1: S / 2, x2: b[0], y2: b[1], stroke: col, 'stroke-width': 3 }, g);
      sv('path', { d: 'M' + x + ' ' + y + 'L' + (b[0] - uy * 5) + ' ' + (b[1] + ux * 5) + 'L' + (b[0] + uy * 5) + ' ' + (b[1] - ux * 5) + 'Z', fill: col }, g);
      var t = txt(g, x + ux * 14, y + uy * 14 + 4, nom, 'mk-vnom'); t.setAttribute('fill', col);
      return g;
    }
    var arrossega = false;
    function pinta() {
      svg.innerHTML = '';
      var cp = sv('clipPath', { id: 'mkclip' + id }, sv('defs', {}, svg)); sv('rect', { x: X(-R), y: Y(R), width: X(R) - X(-R), height: Y(-R) - Y(R) }, cp);
      var dins = sv('g', { 'clip-path': 'url(#mkclip' + id + ')' }, svg);
      for (var k = -R; k <= R; k++) {
        sv('line', { x1: X(k), x2: X(k), y1: Y(-R), y2: Y(R), 'class': k === 0 ? 'ch-eix' : 'ch-guia' }, dins);
        sv('line', { y1: Y(k), y2: Y(k), x1: X(-R), x2: X(R), 'class': k === 0 ? 'ch-eix' : 'ch-guia' }, dins);
      }
      var r = propis2(M);
      r.l.forEach(function (l, i) {
        var w = r.v[i]; if (!w) return;
        var m = Math.hypot(w[0], w[1]), u = [w[0] / m * R * 1.5, w[1] / m * R * 1.5];
        sv('line', { x1: X(-u[0]), y1: Y(-u[1]), x2: X(u[0]), y2: Y(u[1]), stroke: COLORS[2], 'stroke-width': 1.5, 'stroke-dasharray': '6 4' }, dins);
      });
      var Mv = mulv(M, v), cr = v[0] * Mv[1] - v[1] * Mv[0], nv = Math.hypot(v[0], v[1]), nm = Math.hypot(Mv[0], Mv[1]);
      var paral = nv > 0.05 && (nm < 1e-9 || Math.abs(cr) / (nv * nm) < 0.03);
      // Si Mv surt del pla, es dibuixa Mv/k (mateixa direcció) i es diu a l'etiqueta.
      var esc = Math.max(1, Math.ceil(nm / (R * 0.95)));
      fletxa([Mv[0] / esc, Mv[1] / esc], '', esc > 1 ? 'Mv/' + esc : 'Mv', paral ? COLORS[2] : COLORS[0]);
      fletxa(v, '', 'v', 'var(--text-soft)');
      var punta = sv('circle', { cx: X(v[0]), cy: Y(v[1]), r: 11, 'class': 'mk-agafa' }, svg);
      punta.addEventListener('pointerdown', function (e) { arrossega = true; svg.setPointerCapture && svg.setPointerCapture(e.pointerId); e.preventDefault(); });
      var o = 'v = ' + vecTxt(v, 2) + ', Mv = ' + vecTxt(Mv, 2) + '<br>';
      if (paral) { var lam = nm < 1e-9 ? 0 : (Mv[0] * v[0] + Mv[1] * v[1]) / (nv * nv); o += '<b class="ma-bien">' + T('v es un vector propio') + ': Mv = ' + fmt(lam, 2) + 'v</b>'; }
      else o += '<span>' + T('v y Mv no son paralelos: v no es vector propio.') + '</span>';
      o += '<br><br>' + T('Polinomio característico') + ':<br>det(M − λI) = λ²' + (Math.abs(r.tr) < 1e-12 ? '' : (r.tr >= 0 ? ' − ' : ' + ') + fmt(Math.abs(r.tr), 4) + 'λ') + (Math.abs(r.det) < 1e-12 ? '' : (r.det >= 0 ? ' + ' : ' − ') + fmt(Math.abs(r.det), 4));
      o += '<br>' + T('Valores propios') + ': ';
      if (r.complex) o += T('no hay reales (complejos)') + ': λ = ' + fmt(r.complex[0], 3) + ' ± ' + fmt(r.complex[1], 3) + 'i';
      else o += r.l.map(function (l, i) { return '<b>λ<sub>' + (i + 1) + '</sub> = ' + fmt(l, 4) + '</b>'; }).join(', ') + (r.l.length === 1 ? ' (' + T('valor propio doble') + ')' : '');
      if (!r.complex) o += '<br>' + T('Vectores propios') + ': ' + r.v.map(function (w, i) { return w ? 'λ<sub>' + (i + 1) + '</sub> → ' + vecTxt(bonic(w), 3) : '—'; }).join(', ');
      if (!r.complex && r.v.some(Boolean)) o += '<br><span class="mk-nota">' + T('Las rectas discontinuas son las direcciones propias.') + '</span>';
      o += '<br><span class="mk-nota">' + T('Arrastra la punta de v.') + '</span>';
      out.innerHTML = o;
    }
    function mou(e) {
      if (!arrossega) return;
      var pt = svg.createSVGPoint(); pt.x = e.clientX; pt.y = e.clientY;
      var q = pt.matrixTransform(svg.getScreenCTM().inverse());
      var x = (q.x - S / 2) / (S / 2 - 12) * R, y = -(q.y - S / 2) / (S / 2 - 12) * R;
      var m = Math.hypot(x, y), lim = R * 0.95;
      if (m > lim) { x *= lim / m; y *= lim / m; }
      // Imant: si gairebé és un vector propi, s'hi enganxa.
      propis2(M).v.forEach(function (w) {
        if (!w) return; var mw = Math.hypot(w[0], w[1]), u = [w[0] / mw, w[1] / mw], p = x * u[0] + y * u[1];
        if (Math.hypot(x - p * u[0], y - p * u[1]) < 0.12) { x = p * u[0]; y = p * u[1]; }
      });
      v = [Math.round(x * 100) / 100, Math.round(y * 100) / 100];
      pinta();
    }
    svg.addEventListener('pointermove', mou);
    svg.addEventListener('pointerup', function () { arrossega = false; });
    svg.addEventListener('pointercancel', function () { arrossega = false; });
    omple(); pinta();
  };

  // ─── 3. Diagonalització i potències ─────────────────────────────────────
  APPS.potencias = function (arrel, c) {
    var M = c.M, s0 = c.s0, noms = c.estados || ['x', 'y'];
    var ctl = el('div', { 'class': 'ma-ctls' }); arrel.appendChild(ctl);
    var nn = lliscador(ctl, 'n', 0, c.nmax || 20, 1, c.n === undefined ? 3 : c.n, pinta);
    var mats = el('div', { 'class': 'mk-mats' }); arrel.appendChild(mats);
    var svgL = sv('svg', { 'class': 'ma-svg', role: 'img' });
    if (s0) arrel.appendChild(svgL);
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); arrel.appendChild(out);
    var dg = diagonal(M);
    function pinta() {
      var N = nn.v;
      if (!dg) { mats.innerHTML = ''; out.innerHTML = '<span class="ma-mal">' + T('No se puede diagonalizar con valores propios reales distintos.') + '</span>'; return; }
      var Dn = [[Math.pow(dg.l[0], N), 0], [0, Math.pow(dg.l[1], N)]], Mn = mul(mul(dg.P, Dn), dg.Pi);
      var d = c.dec === undefined ? 4 : c.dec, f = function (x) { return fmt(x, d); };
      mats.innerHTML = '<span class="mk-eq">M<sup>' + N + '</sup> = P D<sup>' + N + '</sup> P<sup>−1</sup> =</span>' + matHTML(dg.P, function (x) { return fmt(x, 4); }) + matHTML(Dn, f) + matHTML(dg.Pi, function (x) { return fmt(x, 4); })
        + '<span class="mk-eq">=</span>' + matHTML(Mn, f);
      var o = 'λ<sub>1</sub> = ' + fmt(dg.l[0], 4) + ', v<sub>1</sub> = ' + vecTxt(dg.v[0], 3) + ' &nbsp;·&nbsp; λ<sub>2</sub> = ' + fmt(dg.l[1], 4) + ', v<sub>2</sub> = ' + vecTxt(dg.v[1], 3);
      if (s0) {
        var cc = mulv(dg.Pi, s0), NM = Math.max(c.nmax || 20, N), hist = [];
        for (var k = 0; k <= NM; k++) hist.push([0, 1].map(function (i) { return cc[0] * Math.pow(dg.l[0], k) * dg.v[0][i] + cc[1] * Math.pow(dg.l[1], k) * dg.v[1][i]; }));
        var lim = [0, 1].map(function (i) {
          var t = 0;
          [0, 1].forEach(function (q) { var l = dg.l[q]; if (Math.abs(l - 1) < 1e-9) t += cc[q] * dg.v[q][i]; else if (Math.abs(l) > 1 && Math.abs(cc[q]) > 1e-12) t = Infinity; });
          return t;
        });
        var top = Math.max.apply(null, hist.map(function (h) { return Math.max(h[0], h[1]); }).concat([1e-9])) * 1.1;
        linies(svgL, [0, 1].map(function (i) { return { y: hist.map(function (h) { return h[i]; }), c: COLORS[i], lim: lim[i] }; }), NM, N, top);
        o += '<br>' + T('Coeficientes del estado inicial') + ': s₀ = c<sub>1</sub>v<sub>1</sub> + c<sub>2</sub>v<sub>2</sub>, c<sub>1</sub> = ' + fmt(cc[0], 4) + ', c<sub>2</sub> = ' + fmt(cc[1], 4);
        var lp = function (l) { return l < 0 ? '(' + fmt(l, 4) + ')' : fmt(l, 4); };
        o += '<br>s<sub>' + N + '</sub> = ' + fmt(cc[0], 4) + '·' + lp(dg.l[0]) + '<sup>' + N + '</sup>' + vecTxt(dg.v[0], 3) + ' ' + (cc[1] < 0 ? '−' : '+') + ' ' + fmt(Math.abs(cc[1]), 4) + '·' + lp(dg.l[1]) + '<sup>' + N + '</sup>' + vecTxt(dg.v[1], 3) + ' = <b>' + vecTxt(hist[N], 4) + '</b>';
        var petit = Math.abs(dg.l[0]) < Math.abs(dg.l[1]) ? 0 : 1;
        if (Math.abs(dg.l[petit]) < 1) o += '<br>' + T('El término con') + ' λ = ' + fmt(dg.l[petit], 4) + ' ' + T('se apaga') + ': ' + fmt(Math.abs(dg.l[petit]), 4) + '<sup>' + N + '</sup> = ' + fmt(Math.pow(Math.abs(dg.l[petit]), N), 4) + '.';
        o += '<br>' + noms.map(function (nm, i) { return '<span style="color:' + COLORS[i] + '">■</span> ' + nm + ' ' + (isFinite(lim[i]) ? T('tiende a') + ' ' + fmt(lim[i], 4) : T('crece sin límite')); }).join(' &nbsp;·&nbsp; ');
      }
      out.innerHTML = o;
    }
    pinta();
  };

  var CSS = '.mk-dalt{display:flex;flex-wrap:wrap;gap:.5rem 1.5rem;align-items:center;justify-content:center}.mk-diag{flex:1 1 15rem;max-width:22rem;margin:0}'
    + '.mk-taules{flex:1 1 14rem}.mk-cap{font-size:.8rem;color:var(--text-faint);margin:.35rem 0 .15rem}.mk-nota{font-size:.82rem;color:var(--text-faint)}'
    + '.mk-t td{text-align:center}.mk-t input{width:3.8rem}.mk-m input{width:3.2rem}.mk-suma td{font-size:.82rem;color:var(--text-faint);text-align:center}.mk-suma td.ma-mal{color:var(--ap-compte-txt);font-weight:700}'
    + '.mk-plano{flex:0 1 320px;width:100%;max-width:320px;height:auto;touch-action:none;user-select:none;-webkit-user-select:none}.mk-agafa{fill:var(--ap-teoria);opacity:.18;cursor:grab}.mk-agafa:hover{opacity:.32}'
    + '.mk-vnom{font:600 13px var(--font,Inter,sans-serif)}'
    + '.mk-mats{display:flex;flex-wrap:wrap;align-items:center;gap:.35rem .5rem;margin:.3rem 0 .5rem;font-variant-numeric:tabular-nums}.mk-eq{font-size:.92rem;color:var(--text-soft)}'
    + '.mk-mat{border-collapse:separate;border-spacing:.5rem .1rem;border-left:2px solid var(--text-soft);border-right:2px solid var(--text-soft);border-radius:6px;font-size:.86rem}.mk-mat td{text-align:right;padding:0}'
    // Figures fixes dels enunciats (mateixes classes que grafos.js)
    + '.gr-svg{display:block;width:100%;height:auto;margin:.4rem auto}.gr-aresta{fill:none;stroke:var(--text-faint);stroke-width:2.2}.gr-fletxa{fill:var(--text-faint)}'
    + '.gr-vertex{fill:var(--bg);stroke:var(--text);stroke-width:2}.gr-nom{fill:var(--text);font:600 14px var(--font,Inter,sans-serif)}'
    + '.gr-pesfons{fill:var(--bg);stroke:var(--border-strong)}.gr-pestxt{fill:var(--text);font:500 12px var(--mono,monospace)}';

  function arrenca() {
    if (!document.getElementById('mk-css')) { var s = document.createElement('style'); s.id = 'mk-css'; s.textContent = CSS; document.head.appendChild(s); }
    document.querySelectorAll('.mini-app[data-app]').forEach(function (a) {
      var f = APPS[a.dataset.app];
      if (f) { try { f(a, JSON.parse(a.getAttribute('data-c') || '{}')); } catch (err) { a.textContent = T('No se ha podido cargar la mini-app.'); if (window.console) console.error(err); } }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', arrenca); else arrenca();
})();
