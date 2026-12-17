/* Mini-apps de la teoria d'una unitat de 2n ESO (la capçalera és comuna a totes).
 *
 * Cada mini-app és un <div class="mini-app" data-app="…"> de la pàgina; aquí es
 * construeixen els controls i la gràfica (SVG propi, sense biblioteques), amb
 * les mateixes utilitats que equacions.js de 3r ESO. Els textos són en català,
 * castellà o anglès segons <html lang>. Les fórmules que canvien es tornen a
 * passar per KaTeX (km).
 */
(function () {
  'use strict';
  var NS = 'http://www.w3.org/2000/svg';
  var EN = (document.documentElement.lang || '').slice(0, 2) === 'en';
  var ES = (document.documentElement.lang || '').slice(0, 2) === 'es';
  var LOC = EN ? 'en-US' : (ES ? 'es-ES' : 'ca-ES');
  // El text en l'idioma de la pàgina: T('català', 'English', 'castellano').
  function T(ca, en, es) { return EN ? en : (ES && es !== undefined ? es : ca); }

  // ─── Utilitats ───────────────────────────────────────────────────────────
  function fmt(x, d) {
    if (!isFinite(x)) return x > 0 ? '+∞' : '−∞';
    var r = Math.round(x * Math.pow(10, d === undefined ? 2 : d)) / Math.pow(10, d === undefined ? 2 : d);
    if (Object.is(r, -0)) r = 0;
    var s = EN ? String(r) : String(r).replace('.', ',');
    return s.replace('-', '−');
  }
  function el(tag, attrs, html) {
    var e = document.createElement(tag);
    for (var k in (attrs || {})) e.setAttribute(k, attrs[k]);
    if (html !== undefined) e.innerHTML = html;
    return e;
  }
  // Un control lliscant amb l'etiqueta i el valor a la vista.
  function lliscador(pare, nom, min, max, pas, val, cb, salta0) {
    var w = el('label', { 'class': 'ma-ctl' });
    var lab = el('span', { 'class': 'ma-lab' });
    var inp = el('input', { type: 'range', min: min, max: max, step: pas, value: val, 'aria-label': nom });
    w.appendChild(lab); w.appendChild(inp); pare.appendChild(w);
    function valor() {
      var v = parseFloat(inp.value);
      if (salta0 && v === 0) { v = pas * 1; inp.value = v; }
      return v;
    }
    function text(v) { return nom + ' = <b>' + fmt(v, 2) + '</b>'; }
    // L'etiqueta té sempre l'amplada del valor més llarg: si canviés d'amplada mentre
    // s'arrossega, el lliscador es mouria sota el cursor i el valor saltaria endavant i enrere.
    lab.style.display = 'inline-block';
    var mx = 0, mostres = [min, max, val, min + pas, max - pas, -Math.abs(max) - pas];
    mostres.forEach(function (m) { lab.innerHTML = text(m); mx = Math.max(mx, lab.getBoundingClientRect().width); });
    lab.style.minWidth = mx ? Math.ceil(mx + 2) + 'px' : (String(nom).replace(/<[^>]*>/g, '').length + 9) + 'ch';
    function llegeix() { var v = valor(); lab.innerHTML = text(v); return v; }
    // Un sol redibuix per fotograma: arrossegant de pressa arriben molts «input» seguits.
    var pendent = false;
    inp.addEventListener('input', function () {
      llegeix();
      if (pendent) return;
      pendent = true;
      requestAnimationFrame(function () { pendent = false; cb(); });
    });
    llegeix();
    return { get v() { return valor(); }, set: function (x) { inp.value = x; llegeix(); } };
  }
  function seleccio(pare, nom, opcions, cb) {
    var w = el('label', { 'class': 'ma-ctl' });
    w.appendChild(el('span', { 'class': 'ma-lab' }, nom));
    var s = el('select');
    opcions.forEach(function (o, i) { s.appendChild(el('option', { value: i }, o)); });
    w.appendChild(s); pare.appendChild(w);
    s.addEventListener('change', cb);
    return s;
  }

  // ─── El pla cartesià ─────────────────────────────────────────────────────
  // Pla(svg, {x0,x1,y0,y1}): eixos amb quadrícula; corba(f), punt, recta…
  function Pla(svg, o) {
    var W = o.W || 400, H = o.H || 300;
    svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    var p = 18;
    var sx = function (x) { return p + (x - o.x0) / (o.x1 - o.x0) * (W - 2 * p); };
    var sy = function (y) { return H - p - (y - o.y0) / (o.y1 - o.y0) * (H - 2 * p); };
    function add(tag, a, pare) { var e = document.createElementNS(NS, tag); for (var k in a) e.setAttribute(k, a[k]); (pare || svg).appendChild(e); return e; }
    // Les corbes es retallen al marc de la quadrícula.
    Pla.n = (Pla.n || 0) + 1; var idc = 'plclip' + Pla.n;
    var cp = add('clipPath', { id: idc }); add('rect', { x: sx(o.x0), y: sy(o.y1), width: sx(o.x1) - sx(o.x0), height: sy(o.y0) - sy(o.y1) }, cp);
    function text(x, y, t, cls, anchor) { var e = add('text', { x: x, y: y, 'class': cls || 'ch-txt', 'text-anchor': anchor || 'middle' }); e.textContent = t; return e; }
    var tx = o.tx || 1, ty = o.ty || 1;
    for (var x = Math.ceil(o.x0 / tx) * tx; x <= o.x1 + 1e-9; x += tx) add('line', { x1: sx(x), y1: sy(o.y0), x2: sx(x), y2: sy(o.y1), 'class': 'ch-guia' });
    for (var y = Math.ceil(o.y0 / ty) * ty; y <= o.y1 + 1e-9; y += ty) add('line', { x1: sx(o.x0), y1: sy(y), x2: sx(o.x1), y2: sy(y), 'class': 'ch-guia' });
    var ex = Math.min(Math.max(0, o.y0), o.y1), ey = Math.min(Math.max(0, o.x0), o.x1);
    add('line', { x1: sx(o.x0), y1: sy(ex), x2: sx(o.x1), y2: sy(ex), 'class': 'ch-eix' });
    add('line', { x1: sx(ey), y1: sy(o.y0), x2: sx(ey), y2: sy(o.y1), 'class': 'ch-eix' });
    var lx = o.lx || tx * (o.x1 - o.x0 > 14 * tx ? 2 : 1), ly = o.ly || ty * (o.y1 - o.y0 > 14 * ty ? 2 : 1);
    for (x = Math.ceil(o.x0 / lx) * lx; x <= o.x1 + 1e-9; x += lx) if (Math.abs(x) > 1e-9) text(sx(x), sy(ex) + 12, fmt(x, 2));
    for (y = Math.ceil(o.y0 / ly) * ly; y <= o.y1 + 1e-9; y += ly) if (Math.abs(y) > 1e-9) text(sx(ey) - 4, sy(y) + 4, fmt(y, 2), 'ch-txt', 'end');
    var api = {
      sx: sx, sy: sy, add: add, text: text,
      // Una corba y = f(x); es talla on salta (asímptotes) o surt molt del marc.
      corba: function (f, cls, a, b) {
        a = a === undefined ? o.x0 : a; b = b === undefined ? o.x1 : b;
        var d = '', n = 500, prev = null, marge = (o.y1 - o.y0) * 2;
        for (var i = 0; i <= n; i++) {
          var x = a + (b - a) * i / n, y = f(x);
          var ok = isFinite(y) && y > o.y0 - marge && y < o.y1 + marge;
          if (ok && prev !== null && Math.abs(y - prev) > (o.y1 - o.y0)) ok = false, prev = null;
          if (!ok) { prev = null; continue; }
          d += (prev === null ? 'M' : 'L') + sx(x).toFixed(1) + ',' + sy(y).toFixed(1);
          prev = y;
        }
        if (d) add('path', { d: d, 'class': cls || 'ch-corba', 'clip-path': 'url(#' + idc + ')' });
      },
      // Una corba donada per punts (per a les que no són funció).
      cami: function (pts, cls) {
        var d = pts.map(function (q, i) { return (i ? 'L' : 'M') + sx(q[0]).toFixed(1) + ',' + sy(q[1]).toFixed(1); }).join('');
        add('path', { d: d, 'class': cls || 'ch-corba' });
      },
      punt: function (x, y, etiq, obert, cls, sota) {
        if (x < o.x0 || x > o.x1 || y < o.y0 || y > o.y1) return;
        add('circle', { cx: sx(x), cy: sy(y), r: 4, 'class': obert ? 'ch-punt-obert' : (cls || 'fe-punt') });
        if (etiq) text(sx(x) + 6, sy(y) + (sota ? 16 : -7), etiq, 'ch-txt ch-txt-on', 'start');
      },
      vertical: function (x, cls) { if (x >= o.x0 && x <= o.x1) add('line', { x1: sx(x), y1: sy(o.y0), x2: sx(x), y2: sy(o.y1), 'class': cls || 'fe-asim' }); },
      horitzontal: function (y, cls) { if (y >= o.y0 && y <= o.y1) add('line', { x1: sx(o.x0), y1: sy(y), x2: sx(o.x1), y2: sy(y), 'class': cls || 'fe-asim' }); },
      segment: function (x1, y1, x2, y2, cls) { add('line', { x1: sx(x1), y1: sy(y1), x2: sx(x2), y2: sy(y2), 'class': cls || 'fe-seg' }); }
    };
    return api;
  }
  function interval(a, b, ta, tb) { return (ta ? '[' : '(') + fmt(a) + ', ' + fmt(b) + (tb ? ']' : ')'); }

  // Torna a passar KaTeX per un tros de la mini-app que ha canviat.
  function km(e) {
    if (window.renderMathInElement) window.renderMathInElement(e, { delimiters: [{ left: '$$', right: '$$', display: true }, { left: '$', right: '$', display: false }], throwOnError: false });
  }
  function boto(pare, text, cb) {
    var b = el('button', { type: 'button', 'class': 'btn btn-secondary ma-btn' }, text);
    b.addEventListener('click', cb); pare.appendChild(b); return b;
  }
  function rand(a, b) { return a + Math.floor(Math.random() * (b - a + 1)); }
  function randNo0(a, b) { var v = 0; while (v === 0) v = rand(a, b); return v; }
  function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { var t = a % b; a = b; b = t; } return a || 1; }
  function lcm(a, b) { return Math.abs(a * b) / gcd(a, b); }

  // ─── Fraccions exactes (per a la balança) ────────────────────────────────
  function Q(n, d) { d = d === undefined ? 1 : d; if (d < 0) { n = -n; d = -d; } var g = gcd(n, d); return { n: n / g, d: d / g }; }
  function qs(a, b) { return Q(a.n * b.d + b.n * a.d, a.d * b.d); }
  function qm(a, b) { return Q(a.n * b.n, a.d * b.d); }
  function qdiv(a, b) { return Q(a.n * b.d, a.d * b.n); }
  function qtex(q) { var s = q.d === 1 ? String(Math.abs(q.n)) : '\\tfrac{' + Math.abs(q.n) + '}{' + q.d + '}'; return (q.n < 0 ? '-' : '') + s; }
  // L'expressió ax + b en LaTeX.
  function lin(a, b, v) {
    v = v || 'x'; var s = '';
    if (a.n !== 0) s = (a.n === a.d ? '' : (a.n === -a.d ? '-' : qtex(a))) + v;
    if (b.n !== 0) s += (s ? (b.n > 0 ? '+' : '-') + qtex(Q(Math.abs(b.n), b.d)) : qtex(b));
    return s || '0';
  }
  // Un enter amb el signe davant (per escriure + 3 o − 3 dins d'una expressió).
  function sg(v) { return v < 0 ? '-' + Math.abs(v) : '+' + v; }
  function coefx(a, v) { v = v || 'x'; return a === 1 ? v : (a === -1 ? '-' + v : a + v); }
  function termx(a, v) { v = v || 'x'; return a === 1 ? '+' + v : (a === -1 ? '-' + v : sg(a) + v); }
  // ─── Probabilitat: utilitats ──────────────────────────────────────────
  var SEP = EN ? '.' : '{,}';
  var COLS = { V: '#f87171', B: '#60a5fa', Vd: '#4ade80', G: '#facc15' };
  function frac(n, d) {
    var g = gcd(n, d), a = n / g, b = d / g;
    var s = '\\dfrac{' + n + '}{' + d + '}';
    if (n === 0) return s + '=0';
    if (g > 1) s += '=' + (b === 1 ? a : '\\dfrac{' + a + '}{' + b + '}');
    return s;
  }
  function dec(n, d, k) { return fmt(n / d, k === undefined ? 4 : k).replace(',', SEP); }
  // P en fracció, decimal i percentatge, com a classe.
  function triple(n, d) {
    var exacte = Math.abs(n / d * 10000 - Math.round(n / d * 10000)) < 1e-9;
    return frac(n, d) + (exacte ? '=' : '\\approx ') + dec(n, d) + (exacte ? '=' : '\\approx ') + fmt(100 * n / d, 2).replace(',', SEP) + '\\,\\%';
  }
  function claus(xs) { return xs.length ? '\\{' + xs.join(',') + '\\}' : '\\varnothing'; }
  function svgEl(w, h, aria, cos) { return '<svg viewBox="0 0 ' + w + ' ' + h + '" width="' + w + '" style="max-width:100%" role="img" aria-label="' + aria + '">' + cos + '</svg>'; }
  function txt(x, y, s, o) { o = o || {}; return '<text x="' + x + '" y="' + y + '" text-anchor="' + (o.a || 'middle') + '" font-size="' + (o.s || 15) + '"' + (o.w ? ' font-weight="' + o.w + '"' : '') + ' fill="' + (o.c || 'currentColor') + '">' + s + '</text>'; }
  // Una fila de boles numerades; les de «dins» es marquen amb un anell.
  function fila(E, dins, colorDe) {
    var w = 20 + E.length * 40, o = '';
    E.forEach(function (x, i) {
      var cx = 30 + i * 40, on = dins.indexOf(x) >= 0;
      o += '<circle cx="' + cx + '" cy="30" r="16" fill="' + (colorDe ? colorDe(x) : '#e2e8f0') + '" stroke="' + (on ? '#16a34a' : '#334155') + '" stroke-width="' + (on ? 4 : 1.5) + '"' + (on ? '' : ' fill-opacity="0.45"') + '/>';
      o += txt(cx, 35, x, { s: 14, w: 600, c: '#1e293b' });
    });
    return svgEl(w, 60, '', o);
  }

  // ─── Les urnes i els daus dels apartats ───────────────────────────────
  // Urna de classe: boles de l'1 al 10; de l'1 al 5 vermelles, 6-8 blaves, 9-10 verdes.
  var U10 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
  function colorU(x) { return x <= 5 ? COLS.V : (x <= 8 ? COLS.B : COLS.Vd); }
  var DAU = [1, 2, 3, 4, 5, 6];
  function esPrimer(x) { if (x < 2) return false; for (var p = 2; p * p <= x; p++) if (x % p === 0) return false; return true; }
  function EVENTS(urna) {
    var L = [
      [T('treure parell', 'getting an even number', 'sacar par'), function (x) { return x % 2 === 0; }],
      [T('treure senar', 'getting an odd number', 'sacar impar'), function (x) { return x % 2 === 1; }],
      [T('treure múltiple de 3', 'getting a multiple of 3', 'sacar múltiplo de 3'), function (x) { return x % 3 === 0; }],
      [T('treure un nombre primer', 'getting a prime number', 'sacar un número primo'), esPrimer],
      [T('treure més de 4', 'getting more than 4', 'sacar más de 4'), function (x) { return x > 4; }],
      [T('treure menys de 3', 'getting less than 3', 'sacar menos de 3'), function (x) { return x < 3; }],
      [T('treure un 5', 'getting a 5', 'sacar un 5'), function (x) { return x === 5; }],
      [T('treure menys de 20', 'getting less than 20', 'sacar menos de 20'), function () { return true; }],
      [T('treure un nombre negatiu', 'getting a negative number', 'sacar un número negativo'), function () { return false; }]
    ];
    if (urna) L.splice(4, 0,
      [T('treure bola vermella', 'getting a red ball', 'sacar bola roja'), function (x) { return x <= 5; }],
      [T('treure bola blava', 'getting a blue ball', 'sacar bola azul'), function (x) { return x >= 6 && x <= 8; }],
      [T('treure bola verda', 'getting a green ball', 'sacar bola verde'), function (x) { return x >= 9; }],
      [T('treure més de 7', 'getting more than 7', 'sacar más de 7'), function (x) { return x > 7; }]);
    return L;
  }

  // ─── 1. Experiments i espai mostral ───────────────────────────────────
  function appEspai(box) {
    var EXP = [
      [T('Llançar una moneda', 'Toss a coin', 'Lanzar una moneda'), ['C', 'X']],
      [T('Llançar un dau', 'Roll a dice', 'Lanzar un dado'), ['1', '2', '3', '4', '5', '6']],
      [T('Fer girar una ruleta de 8 sectors', 'Spin an 8-sector spinner', 'Girar una ruleta de 8 sectores'), ['1', '2', '3', '4', '5', '6', '7', '8']],
      [T('Treure una bola del got i mirar el color', 'Take a ball from the cup and look at its colour', 'Sacar una bola del vaso y mirar el color'), [T('blau', 'blue', 'azul'), T('vermell', 'red', 'rojo'), T('groc', 'yellow', 'amarillo')]],
      [T('Treure una bola del got distingint cada bola', 'Take a ball from the cup telling each ball apart', 'Sacar una bola del vaso distinguiendo cada bola'), ['B_1', 'B_2', 'V_1', 'V_2', 'V_3', 'G_1'].map(function (s) { return EN ? s.replace('V_', 'R_').replace('G_', 'Y_') : (ES ? s.replace('V_', 'R_').replace('G_', 'A_') : s); })],
      [T('Llançar dues monedes', 'Toss two coins', 'Lanzar dos monedas'), ['CC', 'CX', 'XC', 'XX']],
      [T('Treure una carta i mirar el pal', 'Draw a card and look at the suit', 'Sacar una carta y mirar el palo'), [T('oros', 'coins', 'oros'), T('copes', 'cups', 'copas'), T('espases', 'swords', 'espadas'), T('bastos', 'clubs', 'bastos')]]
    ];
    if (EN) EXP.forEach(function (e) { e[1] = e[1].map(function (s) { return s.replace(/C/g, 'H').replace(/X/g, 'T'); }); });
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var s = seleccio(c, T('Experiment', 'Experiment', 'Experimento'), EXP.map(function (e) { return e[0]; }), function () { surt = null; dib(); });
    var surt = null;
    boto(c, T('Fes l\'experiment', 'Do the experiment', 'Haz el experimento'), function () { var E = EXP[+s.value][1]; surt = E[rand(0, E.length - 1)]; dib(); });
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function nom(x) { return /^[A-Za-z]+(_\d)?$/.test(x) && x.length <= 3 || /^\d+$/.test(x) ? x : '\\text{' + x + '}'; }
    function dib() {
      var E = EXP[+s.value][1];
      var h = '<p class="ma-gran">$E=\\{' + E.map(function (x) { return x === surt ? '\\textcolor{#16a34a}{\\mathbf{' + nom(x) + '}}' : nom(x); }).join(',\\ ') + '\\}$</p>';
      h += '<p>' + T('Té ', 'It has ', 'Tiene ') + '$\\#E=' + E.length + '$ ' + T('resultats possibles. ', 'possible outcomes. ', 'resultados posibles. ') +
        T('És <strong>aleatori</strong>: abans de fer-lo no podem saber quin sortirà.', 'It is <strong>random</strong>: before doing it we cannot know which one will come out.', 'Es <strong>aleatorio</strong>: antes de hacerlo no podemos saber cuál saldrá.') + '</p>';
      h += '<p class="ma-nota">' + (surt ? T('Ha sortit ', 'The result was ', 'Ha salido ') + '$' + nom(surt) + '$. ' + T('Torna-ho a provar: pot sortir un altre resultat.', 'Try again: another outcome may come out.', 'Vuelve a probarlo: puede salir otro resultado.')
        : T('Prem «Fes l\'experiment» per veure un resultat.', 'Press «Do the experiment» to see an outcome.', 'Pulsa «Haz el experimento» para ver un resultado.')) + '</p>';
      out.innerHTML = h; km(out);
    }
    dib();
  }

  // ─── 2. Esdeveniments: conjunt, cardinal, tipus i contrari ────────────
  function appEsdeveniment(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var EX = [[T('Un dau', 'A dice', 'Un dado'), DAU, null], [T('La urna de l\'1 al 10', 'The urn from 1 to 10', 'La urna del 1 al 10'), U10, colorU]];
    var ex = seleccio(c, T('Experiment', 'Experiment', 'Experimento'), EX.map(function (e) { return e[0]; }), omple);
    var c2 = el('div', { 'class': 'ma-ctls' }); box.appendChild(c2);
    var sa = null, sb = null, LS = null;
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function omple() {
      c2.innerHTML = '';
      LS = EVENTS(+ex.value === 1);
      sa = seleccio(c2, '$A$ =', LS.map(function (e) { return e[0]; }), dib);
      sb = seleccio(c2, T('i compara\'l amb $B$ =', 'and compare it with $B$ =', 'y compáralo con $B$ ='), LS.map(function (e) { return e[0]; }), dib);
      sb.value = 2; km(c2); dib();
    }
    function tipus(A, E) {
      if (!A.length) return T('<strong>impossible</strong>: no té cap resultat', '<strong>impossible</strong>: it has no outcomes', '<strong>imposible</strong>: no tiene ningún resultado');
      if (A.length === E.length) return T('<strong>segur</strong>: té tots els resultats', '<strong>certain</strong>: it has every outcome', '<strong>seguro</strong>: tiene todos los resultados');
      return A.length === 1 ? T('<strong>elemental</strong>: un sol resultat', '<strong>elementary</strong>: a single outcome', '<strong>elemental</strong>: un solo resultado')
        : T('<strong>compost</strong>: més d\'un resultat', '<strong>compound</strong>: more than one outcome', '<strong>compuesto</strong>: más de un resultado');
    }
    function dib() {
      var e = EX[+ex.value], E = e[1];
      var A = E.filter(LS[+sa.value][1]), B = E.filter(LS[+sb.value][1]);
      var nA = E.filter(function (x) { return A.indexOf(x) < 0; }), AB = A.filter(function (x) { return B.indexOf(x) >= 0; });
      var h = fila(E, A, e[2]);
      h += '<p class="ma-gran">$A=' + claus(A) + '\\qquad \\#A=' + A.length + '$</p>';
      h += '<p>' + T('És un esdeveniment ', 'It is an ', 'Es un suceso ') + tipus(A, E) + '.</p>';
      h += '<p>' + T('El contrari, «no ', 'Its complement, «not ', 'El contrario, «no ') + LS[+sa.value][0] + '»: $\\overline{A}=' + claus(nA) + '$.</p>';
      h += '<p>$B=' + claus(B) + '$. ' + (AB.length ? T('$A$ i $B$ són <strong>compatibles</strong>: tenen en comú ', '$A$ and $B$ are <strong>compatible</strong>: they share ', '$A$ y $B$ son <strong>compatibles</strong>: tienen en común ') + '$' + claus(AB) + '$.'
        : T('$A$ i $B$ són <strong>incompatibles</strong>: no tenen cap resultat en comú.', '$A$ and $B$ are <strong>mutually exclusive</strong>: they share no outcome.', '$A$ y $B$ son <strong>incompatibles</strong>: no tienen ningún resultado en común.')) + '</p>';
      out.innerHTML = h; km(out);
    }
    omple();
  }

  // ─── 3 i 5. Diagrama de Venn: unió, intersecció, contrari (i les fórmules) ─
  var nVenn = 0;
  function vennSvg(A, B, E, marca) {
    nVenn++; var k = 'mvn' + nVenn, sh = 'fill="#a78bfa" fill-opacity="0.45"', o = '';
    var nA = A.filter(function (x) { return B.indexOf(x) < 0; }), AB = A.filter(function (x) { return B.indexOf(x) >= 0; });
    var nB = B.filter(function (x) { return A.indexOf(x) < 0; }), F = E.filter(function (x) { return A.indexOf(x) < 0 && B.indexOf(x) < 0; });
    o += '<defs><clipPath id="' + k + 'a"><circle cx="135" cy="108" r="72"/></clipPath><clipPath id="' + k + 'b"><circle cx="215" cy="108" r="72"/></clipPath>' +
      '<mask id="' + k + 'm"><rect width="340" height="210" fill="white"/><circle cx="' + (marca === 'cB' ? 215 : 135) + '" cy="108" r="72" fill="black"/></mask></defs>';
    if (marca === 'u') o += '<circle cx="135" cy="108" r="72" ' + sh + '/><circle cx="215" cy="108" r="72" ' + sh + '/>';
    if (marca === 'i') o += '<circle cx="215" cy="108" r="72" ' + sh + ' clip-path="url(#' + k + 'a)"/>';
    if (marca === 'cA' || marca === 'cB') o += '<rect x="4" y="4" width="332" height="202" rx="10" ' + sh + ' mask="url(#' + k + 'm)"/>';
    o += '<rect x="4" y="4" width="332" height="202" rx="10" fill="none" stroke="currentColor" stroke-width="1.5"/>' + txt(16, 26, 'E', { s: 16, a: 'start' });
    o += '<circle cx="135" cy="108" r="72" fill="#60a5fa" fill-opacity="0.12" stroke="#2563eb" stroke-width="2"/><circle cx="215" cy="108" r="72" fill="#f87171" fill-opacity="0.12" stroke="#dc2626" stroke-width="2"/>';
    o += txt(84, 40, 'A', { s: 17, w: 600, c: '#2563eb' }) + txt(256, 40, 'B', { s: 17, w: 600, c: '#dc2626' });
    function pila(cx, xs, maxc) {
      var r = '';
      if (xs.length > (maxc || 4)) { var m = Math.ceil(xs.length / 2); return pila(cx - 13, xs.slice(0, m), 99) + pila(cx + 13, xs.slice(m), 99); }
      xs.forEach(function (x, i) { r += txt(cx, 114 - (xs.length - 1) * 11 + i * 22, x, { s: 16 }); });
      return r;
    }
    o += pila(100, nA) + pila(175, AB) + pila(250, nB);
    if (F.length) o += txt(326, 196, F.join(', '), { s: 15, a: 'end' });
    return svgEl(340, 210, T('Diagrama de Venn', 'Venn diagram', 'Diagrama de Venn'), o);
  }
  function appVenn(box) {
    var formula = box.getAttribute('data-ops') === 'formula';
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var EX = [[T('La urna de l\'1 al 10', 'The urn from 1 to 10', 'La urna del 1 al 10'), U10, true], [T('Un dau', 'A dice', 'Un dado'), DAU, false]];
    var ex = seleccio(c, T('Experiment', 'Experiment', 'Experimento'), EX.map(function (e) { return e[0]; }), omple);
    var op = formula ? null : seleccio(c, T('Operació', 'Operation', 'Operación'), ['A ∪ B', 'A ∩ B', 'Ā', 'B̄'], dib);
    var c2 = el('div', { 'class': 'ma-ctls' }); box.appendChild(c2);
    var sa, sb, LS;
    var fig = el('div', { 'class': 'fr-fig' }); box.appendChild(fig);
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function omple() {
      c2.innerHTML = ''; LS = EVENTS(EX[+ex.value][2]).slice(0, -2);
      sa = seleccio(c2, '$A$ =', LS.map(function (e) { return e[0]; }), dib);
      sb = seleccio(c2, '$B$ =', LS.map(function (e) { return e[0]; }), dib);
      sb.value = 2; km(c2); dib();
    }
    function dib() {
      var E = EX[+ex.value][1], n = E.length;
      var A = E.filter(LS[+sa.value][1]), B = E.filter(LS[+sb.value][1]);
      var U = E.filter(function (x) { return A.indexOf(x) >= 0 || B.indexOf(x) >= 0; }), I = A.filter(function (x) { return B.indexOf(x) >= 0; });
      var h = '<p>$A=' + claus(A) + '\\qquad B=' + claus(B) + '$</p>';
      if (!formula) {
        var k = +op.value, R, nomR, marca, frase;
        if (k === 0) { R = U; nomR = 'A\\cup B'; marca = 'u'; frase = T('els que són a $A$ <strong>o</strong> a $B$ (o als dos)', 'the outcomes in $A$ <strong>or</strong> in $B$ (or both)', 'los que están en $A$ <strong>o</strong> en $B$ (o en los dos)'); }
        else if (k === 1) { R = I; nomR = 'A\\cap B'; marca = 'i'; frase = T('els que són a $A$ <strong>i</strong> a $B$ alhora', 'the outcomes in $A$ <strong>and</strong> in $B$ at the same time', 'los que están en $A$ <strong>y</strong> en $B$ a la vez'); }
        else if (k === 2) { R = E.filter(function (x) { return A.indexOf(x) < 0; }); nomR = '\\overline{A}'; marca = 'cA'; frase = T('els que <strong>no</strong> són a $A$', 'the outcomes <strong>not</strong> in $A$', 'los que <strong>no</strong> están en $A$'); }
        else { R = E.filter(function (x) { return B.indexOf(x) < 0; }); nomR = '\\overline{B}'; marca = 'cB'; frase = T('els que <strong>no</strong> són a $B$', 'the outcomes <strong>not</strong> in $B$', 'los que <strong>no</strong> están en $B$'); }
        fig.innerHTML = vennSvg(A, B, E, marca);
        h += '<p class="ma-gran">$' + nomR + '=' + claus(R) + '$</p><p>' + T('La part pintada: ', 'The shaded part: ', 'La parte coloreada: ') + frase + '.' +
          (k === 1 ? ' ' + (I.length ? T('Són <strong>compatibles</strong>.', 'They are <strong>compatible</strong>.', 'Son <strong>compatibles</strong>.') : T('No en tenen cap: són <strong>incompatibles</strong>.', 'There are none: they are <strong>mutually exclusive</strong>.', 'No tienen ninguno: son <strong>incompatibles</strong>.')) : '') + '</p>';
      } else {
        fig.innerHTML = vennSvg(A, B, E, 'u');
        h += '<p class="ma-gran">$P(A\\cup B)=P(A)+P(B)-P(A\\cap B)=\\dfrac{' + A.length + '}{' + n + '}+\\dfrac{' + B.length + '}{' + n + '}-\\dfrac{' + I.length + '}{' + n + '}=' + frac(U.length, n) + '$</p>';
        h += '<p>' + T('Comptant directament: $A\\cup B=', 'Counting directly: $A\\cup B=', 'Contando directamente: $A\\cup B=') + claus(U) + '$, ' + U.length + T(' de ', ' out of ', ' de ') + n + '. ' +
          T('Es resta $P(A\\cap B)$ perquè ', 'We subtract $P(A\\cap B)$ because ', 'Se resta $P(A\\cap B)$ porque ') + '$' + claus(I) + '$ ' + T('s\'ha comptat dues vegades.', 'was counted twice.', 'se ha contado dos veces.') +
          (I.length ? '' : ' ' + T('Aquí són incompatibles i no cal restar res.', 'Here they are mutually exclusive and there is nothing to subtract.', 'Aquí son incompatibles y no hay que restar nada.')) + '</p>';
        h += '<p>$P(\\overline{A})=1-P(A)=1-\\dfrac{' + A.length + '}{' + n + '}=' + frac(n - A.length, n) + '$</p>';
      }
      out.innerHTML = h; km(out);
    }
    omple();
  }

  // ─── 4. Regla de Laplace amb una urna ─────────────────────────────────
  function appLaplace(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var NOMS = [[T('Vermelles', 'Red', 'Rojas'), 'V', 'num'], [T('Blaves', 'Blue', 'Azules'), 'B', 'den'], [T('Verdes', 'Green', 'Verdes'), 'Vd', 'num'], [T('Grogues', 'Yellow', 'Amarillas'), 'G', 'den']];
    var ini = [3, 2, 4, 1];
    var st = NOMS.map(function (nm, i) {
      var w = el('label', { 'class': 'ma-ctl' });
      w.appendChild(el('span', { 'class': 'ma-lab' }, '<span style="display:inline-block;width:.8em;height:.8em;border-radius:50%;background:' + COLS[nm[1]] + ';margin-right:.3em"></span>' + nm[0]));
      var inp = el('input', { type: 'number', min: 0, max: 10, value: ini[i], style: 'width:3.4rem' });
      inp.addEventListener('input', dib); w.appendChild(inp); c.appendChild(w); return inp;
    });
    var c2 = el('div', { 'class': 'ma-ctls' }); box.appendChild(c2);
    var EV = [T('treure vermella', 'a red ball', 'sacar roja'), T('treure blava', 'a blue ball', 'sacar azul'), T('treure verda', 'a green ball', 'sacar verde'), T('treure groga', 'a yellow ball', 'sacar amarilla'),
      T('no treure vermella', 'not a red ball', 'no sacar roja'), T('treure vermella o blava', 'a red or a blue ball', 'sacar roja o azul'), T('treure lila', 'a purple ball', 'sacar lila')];
    var ev = seleccio(c2, T('Esdeveniment', 'Event', 'Suceso'), EV, dib);
    var fig = el('div', { 'class': 'fr-fig' }); box.appendChild(fig);
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function dib() {
      var n = st.map(function (i) { return Math.max(0, Math.min(10, Math.round(+i.value || 0))); }), tot = n[0] + n[1] + n[2] + n[3];
      var boles = []; n.forEach(function (k, i) { for (var j = 0; j < k; j++) boles.push(NOMS[i][1]); });
      var pf = 10, W = 30 + pf * 36, files = Math.max(1, Math.ceil(boles.length / pf)), H = 24 + files * 36, o = '';
      o += '<path d="M8,6 L8,' + (H - 6) + ' Q8,' + (H - 2) + ' 12,' + (H - 2) + ' L' + (W - 12) + ',' + (H - 2) + ' Q' + (W - 8) + ',' + (H - 2) + ' ' + (W - 8) + ',' + (H - 6) + ' L' + (W - 8) + ',6" fill="none" stroke="currentColor" stroke-width="2.5"/>';
      var k = +ev.value, fav = function (cl) { return k < 4 ? cl === NOMS[k][1] : (k === 4 ? cl !== 'V' : (k === 5 ? cl === 'V' || cl === 'B' : false)); };
      boles.forEach(function (cl, i) {
        var f = Math.floor(i / pf), j = i % pf, on = fav(cl);
        o += '<circle cx="' + (33 + j * 36) + '" cy="' + (H - 22 - f * 36) + '" r="14" fill="' + COLS[cl] + '" stroke="' + (on ? '#166534' : '#334155') + '" stroke-width="' + (on ? 3.5 : 1.2) + '"/>';
      });
      fig.innerHTML = svgEl(W, H, T('Urna', 'Urn', 'Urna'), o);
      if (!tot) { out.innerHTML = '<p>' + T('Posa alguna bola a la urna.', 'Put some balls in the urn.', 'Pon alguna bola en la urna.') + '</p>'; return; }
      var f = boles.filter(fav).length;
      var h = '<p>' + T('Casos possibles: ', 'Possible outcomes: ', 'Casos posibles: ') + '$\\#E=' + tot + '$. ' + T('Casos favorables (amb l\'anell verd): ', 'Favourable outcomes (green ring): ', 'Casos favorables (con el anillo verde): ') + '$\\#A=' + f + '$.</p>';
      h += '<p class="ma-gran">$P(A)=\\dfrac{\\#A}{\\#E}=' + triple(f, tot) + '$</p>';
      h += '<p class="ma-nota">' + (f === 0 ? T('$P=0$: és un esdeveniment impossible.', '$P=0$: it is an impossible event.', '$P=0$: es un suceso imposible.')
        : f === tot ? T('$P=1$: és un esdeveniment segur.', '$P=1$: it is a certain event.', '$P=1$: es un suceso seguro.')
          : T('Sempre surt entre $0$ i $1$: com més a prop d\'$1$, més probable.', 'It is always between $0$ and $1$: the closer to $1$, the more likely.', 'Siempre sale entre $0$ y $1$: cuanto más cerca de $1$, más probable.')) + '</p>';
      out.innerHTML = h; km(out);
    }
    dib();
  }

  // ─── 6. Diagrama d'arbre per comptar els resultats ────────────────────
  function appArbre(box) {
    var M = EN ? ['H', 'T'] : ['C', 'X'], D6 = ['1', '2', '3', '4', '5', '6'];
    function n(c, l) { return l.split('').filter(function (x) { return x === c; }).length; }
    var CA = M[0], XX = M[1];
    var EXP = [
      [T('Dues monedes', 'Two coins', 'Dos monedas'), [M, M], [
        [T('dues cares', 'two heads', 'dos caras'), function (l) { return n(CA, l) === 2; }],
        [T('exactament una cara', 'exactly one head', 'exactamente una cara'), function (l) { return n(CA, l) === 1; }],
        [T('almenys una cara', 'at least one head', 'al menos una cara'), function (l) { return n(CA, l) >= 1; }],
        [T('cap cara', 'no heads', 'ninguna cara'), function (l) { return n(CA, l) === 0; }]]],
      [T('Tres monedes', 'Three coins', 'Tres monedas'), [M, M, M], [
        [T('tres cares', 'three heads', 'tres caras'), function (l) { return n(CA, l) === 3; }],
        [T('exactament dues cares', 'exactly two heads', 'exactamente dos caras'), function (l) { return n(CA, l) === 2; }],
        [T('almenys una creu', 'at least one tail', 'al menos una cruz'), function (l) { return n(XX, l) >= 1; }],
        [T('més cares que creus', 'more heads than tails', 'más caras que cruces'), function (l) { return n(CA, l) > n(XX, l); }],
        [T('la primera i la darrera iguals', 'first and last the same', 'la primera y la última iguales'), function (l) { return l[0] === l[2]; }]]],
      [T('Una moneda i un dau', 'A coin and a dice', 'Una moneda y un dado'), [M, D6], [
        [T('cara i un 6', 'heads and a 6', 'cara y un 6'), function (l) { return l === CA + '6'; }],
        [T('cara i parell', 'heads and an even number', 'cara y par'), function (l) { return l[0] === CA && +l[1] % 2 === 0; }],
        [T('un nombre més gran que 4', 'a number greater than 4', 'un número mayor que 4'), function (l) { return +l[1] > 4; }],
        [T('creu o un 6', 'tails or a 6', 'cruz o un 6'), function (l) { return l[0] === XX || l[1] === '6'; }]]],
      [T('Menú: 2 primers i 3 segons', 'Menu: 2 starters and 3 mains', 'Menú: 2 primeros y 3 segundos'), [[T('S', 'S', 'S'), 'A'], ['P', 'Q', 'L']], [
        [T('amanida (A)', 'salad (A)', 'ensalada (A)'), function (l) { return l[0] === 'A'; }],
        [T('sopa i peix (S, P)', 'soup and fish (S, P)', 'sopa y pescado (S, P)'), function (l) { return l === 'SP'; }],
        [T('no triar pollastre (Q)', 'not choosing chicken (Q)', 'no elegir pollo (Q)'), function (l) { return l[1] !== 'Q'; }]]]
    ];
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var ex = seleccio(c, T('Experiment', 'Experiment', 'Experimento'), EXP.map(function (e) { return e[0]; }), omple);
    var c2 = el('div', { 'class': 'ma-ctls' }); box.appendChild(c2);
    var ev;
    var fig = el('div', { 'class': 'fr-fig' }); box.appendChild(fig);
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function omple() { c2.innerHTML = ''; ev = seleccio(c2, T('Esdeveniment', 'Event', 'Suceso'), EXP[+ex.value][2].map(function (e) { return e[0]; }), dib); dib(); }
    function dib() {
      var e = EXP[+ex.value], niv = e[1], L = niv.length, N = 1; niv.forEach(function (v) { N *= v.length; });
      var dy = N <= 8 ? 26 : 20, H = Math.max(N * dy + 20, 120), dxs = 90, W = 30 + L * dxs + 70, o = '', fulles = [];
      var f = e[2][+ev.value][1];
      function yF(i) { return 10 + dy / 2 + i * dy; }
      function rec(k, x, y, i0, m0, cami) {
        if (k === L) { fulles.push([y, cami]); return; }
        var et = niv[k], m = m0 / et.length;
        et.forEach(function (lab, j) {
          var a = i0 + j * m, yc = (yF(a) + yF(a + m - 1)) / 2, x2 = x + dxs;
          o += '<line x1="' + (x + 4) + '" y1="' + y + '" x2="' + (x2 - 16) + '" y2="' + yc + '" stroke="currentColor" stroke-width="1.3"/>' + txt(x2 - 4, yc + 5, lab, { w: 600 });
          rec(k + 1, x2 + 6, yc, a, m, cami + lab);
        });
      }
      o += '<circle cx="20" cy="' + H / 2 + '" r="3" fill="currentColor"/>';
      rec(0, 20, H / 2, 0, N, '');
      var fav = [];
      fulles.forEach(function (q) {
        var on = f(q[1]); if (on) fav.push(q[1]);
        if (on) o += '<rect x="' + (W - 66) + '" y="' + (q[0] - 11) + '" width="60" height="20" rx="5" fill="#bbf7d0"/>';
        o += txt(W - 36, q[0] + 5, q[1], { s: 14, w: on ? 700 : null, c: on ? '#166534' : null });
      });
      fig.innerHTML = svgEl(W, H, T('Diagrama d\'arbre', 'Tree diagram', 'Diagrama de árbol'), o);
      var h = '<p>' + T('Resultats: ', 'Outcomes: ', 'Resultados: ') + '$' + niv.map(function (v) { return v.length; }).join('\\cdot') + '=' + N + '$, ' + T('tots igual de probables.', 'all equally likely.', 'todos igual de probables.') + ' ' +
        T('Favorables (en verd): ', 'Favourable (in green): ', 'Favorables (en verde): ') + '$' + claus(fav) + '$.</p>';
      h += '<p class="ma-gran">$P=' + triple(fav.length, N) + '$</p>';
      out.innerHTML = h; km(out);
    }
    omple();
  }

  var APPS = { espai: appEspai, esdeveniment: appEsdeveniment, venn: appVenn, laplace: appLaplace, arbre: appArbre };
  function inicia() {
    document.querySelectorAll('.mini-app[data-app]').forEach(function (box) {
      var f = APPS[box.getAttribute('data-app')];
      try { if (f) f(box); } catch (e) { box.textContent = T('No s\'ha pogut carregar la mini-app.', 'The mini-app could not be loaded.', 'No se ha podido cargar la mini-app.'); }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', inicia); else inicia();
})();
