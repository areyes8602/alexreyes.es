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
  // ─── Fraccions: utilitats ──────────────────────────────────────────────
  function svgNou(box, cls, vb) { var s = document.createElementNS(NS, 'svg'); s.setAttribute('class', 'ma-svg ' + cls); s.setAttribute('viewBox', vb); box.appendChild(s); return s; }
  function svgAdd(svg, tag, at, txt) { var e = document.createElementNS(NS, tag); for (var k in at) e.setAttribute(k, at[k]); if (txt !== undefined) e.textContent = txt; svg.appendChild(e); return e; }
  function buida(svg) { while (svg.firstChild) svg.removeChild(svg.firstChild); }
  function mcm(a, b) { return Math.abs(a * b) / gcd(a, b); }
  function mcmL(l) { return l.reduce(function (x, y) { return mcm(x, y); }, 1); }
  // Una fracció en LaTeX, amb el signe davant: −3/4
  function frTex(n, d) {
    if (d < 0) { n = -n; d = -d; }
    if (d === 1) return String(n).replace('-', '-');
    return (n < 0 ? '-' : '') + '\\dfrac{' + Math.abs(n) + '}{' + d + '}';
  }
  function simp(n, d) { var g = gcd(n, d); if (d < 0) g = -g; return [n / g, d / g]; }
  // Num en cian i den en rosa, com a classe.
  function frCol(n, d) { return '\\dfrac{\\textcolor{#0891b2}{' + n + '}}{\\textcolor{#db2777}{' + d + '}}'; }
  function stepper(pare, nom, cls, min, max, val, cb) {
    var w = el('span', { 'class': 'fr-step ' + cls });
    w.appendChild(el('span', { 'class': 'fr-nom' }, nom));
    var m = el('button', { type: 'button', 'aria-label': nom + ' −1' }, '−');
    var o = el('output', {}, String(val));
    var p = el('button', { type: 'button', 'aria-label': nom + ' +1' }, '+');
    w.appendChild(m); w.appendChild(o); w.appendChild(p); pare.appendChild(w);
    var api = { v: val };
    function posa(x) { api.v = Math.max(min, Math.min(max, x)); o.textContent = api.v; m.disabled = api.v <= min; p.disabled = api.v >= max; }
    m.addEventListener('click', function () { posa(api.v - 1); cb(); });
    p.addEventListener('click', function () { posa(api.v + 1); cb(); });
    api.set = function (x) { posa(x); };
    posa(val);
    return api;
  }
  // Barres: unitats senceres de llargada fixa partides en d trossos, n pintats.
  function barres(svg, n, d, y, uw, x0, cls) {
    var unitats = Math.max(1, Math.ceil(n / d));
    for (var u = 0; u < unitats; u++) {
      for (var k = 0; k < d; k++) {
        var idx = u * d + k;
        svgAdd(svg, 'rect', { x: x0 + u * (uw + 12) + k * uw / d, y: y, width: uw / d, height: 34, 'class': 'fr-tros' + (idx < n ? ' on' : '') + (cls ? ' ' + cls : '') });
      }
    }
    return unitats;
  }
  function recta(svg, y, x0, uw, maxU, punts) {
    svgAdd(svg, 'line', { x1: x0 - 6, y1: y, x2: x0 + maxU * uw + 14, y2: y, 'class': 'fr-eix' });
    for (var i = 0; i <= maxU; i++) {
      svgAdd(svg, 'line', { x1: x0 + i * uw, y1: y - 7, x2: x0 + i * uw, y2: y + 7, 'class': 'fr-eix' });
      svgAdd(svg, 'text', { x: x0 + i * uw, y: y + 22, 'class': 'fr-t', 'text-anchor': 'middle' }, String(i));
    }
    punts.forEach(function (p) {
      var d = p[1];
      for (var k = 1; k < maxU * d; k++) if (k % d) svgAdd(svg, 'line', { x1: x0 + k * uw / d, y1: y - 4, x2: x0 + k * uw / d, y2: y + 4, 'class': 'fr-eix fr-fi' });
      var X = x0 + p[0] / d * uw;
      svgAdd(svg, 'circle', { cx: X, cy: y, r: 5, 'class': 'fr-punt' + (p[2] ? ' ' + p[2] : '') });
      if (p[3]) svgAdd(svg, 'text', { x: X, y: y - 12, 'class': 'fr-t fr-tp', 'text-anchor': 'middle' }, p[3]);
    });
  }

  // ─── 1. Què és una fracció: barres, recta i tipus ─────────────────────
  function appFraccio(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var N = stepper(c, T('Numerador', 'Numerator', 'Numerador'), 'num', 0, 12, 7, dib);
    var D = stepper(c, T('Denominador', 'Denominator', 'Denominador'), 'den', 1, 10, 3, dib);
    var svg = svgNou(box, 'fr-svg', '0 0 520 150');
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function dib() {
      buida(svg);
      var n = N.v, d = D.v, uw = 140, x0 = 20;
      barres(svg, n, d, 8, uw, x0);
      recta(svg, 100, x0, 152, 3, [[n, d, '', '']]);
      var tip, ent = Math.floor(n / d), r = n % d;
      if (n < d) tip = T('<b>Pròpia</b>: el numerador és més petit que el denominador i val menys d\'una unitat.', '<b>Proper</b>: the numerator is smaller than the denominator, so it is less than one whole.', '<b>Propia</b>: el numerador es menor que el denominador y vale menos de una unidad.');
      else if (n === d) tip = T('Numerador igual al denominador: val <b>exactament una unitat</b>.', 'Numerator equal to the denominator: it is <b>exactly one whole</b>.', 'Numerador igual al denominador: vale <b>exactamente una unidad</b>.');
      else tip = T('<b>Impròpia</b>: el numerador és més gran que el denominador i val més d\'una unitat.', '<b>Improper</b>: the numerator is bigger than the denominator, so it is more than one whole.', '<b>Impropia</b>: el numerador es mayor que el denominador y vale más de una unidad.');
      var mixt = (n > d && r) ? ' \\;=\\; ' + ent + '+' + frTex(r, d) : (n >= d && !r ? ' = ' + ent : '');
      out.innerHTML = '<p class="ma-gran">$' + frCol(n, d) + mixt + '$</p><p>' +
        T('La unitat es parteix en ', 'Each whole is split into ', 'La unidad se divide en ') + '<b class="fr-den">' + d + '</b>' +
        T(' trossos iguals i en pintem ', ' equal parts and we shade ', ' trozos iguales y pintamos ') + '<b class="fr-num">' + n + '</b>. ' + tip + '</p>' +
        (n > 3 * d ? '<p>' + T('(La recta arriba fins a 3: el punt no hi cap.)', '(The number line only goes up to 3: the point does not fit.)', '(La recta llega hasta 3: el punto no cabe.)') + '</p>' : '');
      km(out);
    }
    N.set(7); D.set(3); dib();
  }

  // ─── 2. Fraccions equivalents: amplificar i simplificar ───────────────
  function appEquivalents(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var N = stepper(c, T('Numerador', 'Numerator', 'Numerador'), 'num', 1, 9, 2, dib);
    var D = stepper(c, T('Denominador', 'Denominator', 'Denominador'), 'den', 2, 9, 3, dib);
    var K = stepper(c, T('Multipliquem per', 'Multiply by', 'Multiplicamos por'), 'k', 1, 5, 2, dib);
    var svg = svgNou(box, 'fr-svg', '0 0 520 100');
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function dib() {
      buida(svg);
      var n = N.v, d = D.v, k = K.v;
      if (n > d) { N.set(d); n = d; }
      barres(svg, n, d, 6, 480, 20);
      barres(svg, n * k, d * k, 56, 480, 20, 'fr-b2');
      var s = simp(n, d);
      out.innerHTML = '<p class="ma-gran">$' + frCol(n, d) + '\\xrightarrow{\\ \\cdot\\,' + k + '\\ }' + frCol(n * k, d * k) + '$</p><p>' +
        T('La part pintada és la mateixa: les dues fraccions són <b>equivalents</b>. Producte creuat: ', 'The shaded part is the same: the two fractions are <b>equivalent</b>. Cross product: ', 'La parte pintada es la misma: las dos fracciones son <b>equivalentes</b>. Producto cruzado: ') +
        '$' + n + '\\cdot' + (d * k) + '=' + (n * d * k) + '=' + d + '\\cdot' + (n * k) + '$.</p><p>' +
        (s[1] === d ? T('$' + frTex(n, d) + '$ ja és <b>irreductible</b>: MCD$(' + n + ',' + d + ')=1$.', '$' + frTex(n, d) + '$ is already <b>irreducible</b>: GCD$(' + n + ',' + d + ')=1$.', '$' + frTex(n, d) + '$ ya es <b>irreducible</b>: MCD$(' + n + ',' + d + ')=1$.')
          : T('Simplificant entre el MCD, ' + gcd(n, d) + ', surt la irreductible: $', 'Dividing by the GCD, ' + gcd(n, d) + ', gives the irreducible fraction: $', 'Simplificando entre el MCD, ' + gcd(n, d) + ', sale la irreducible: $') + frTex(s[0], s[1]) + '$.') + '</p>';
      km(out);
    }
    dib();
  }

  // ─── 3. Ordenar: el mètode del MCM, pas a pas ─────────────────────────
  function appOrdena(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    var svg = svgNou(box, 'fr-svg', '0 0 520 60');
    var pas = 0, F = [];
    var DEN = [2, 3, 4, 5, 6, 8, 9, 10, 12, 15];
    function nou() {
      F = []; var vist = {};
      while (F.length < 4) {
        var d = DEN[rand(0, DEN.length - 1)], n = rand(1, 2 * d - 1), s = simp(n, d), k = s[0] + '/' + s[1];
        if (s[1] === 1 || vist[k]) continue;
        if (mcmL(F.map(function (f) { return f[1]; }).concat([s[1]])) > 60) continue;
        vist[k] = 1; F.push(s);
      }
      pas = 0; dib();
    }
    function dib() {
      var M = mcmL(F.map(function (f) { return f[1]; }));
      var h = '<p class="ma-gran">$' + F.map(function (f) { return frTex(f[0], f[1]); }).join(',\\quad ') + '$</p>';
      if (pas >= 1) h += '<p>1. ' + T('MCM dels denominadors', 'LCM of the denominators', 'MCM de los denominadores') + ': $' + T('\\text{MCM}', '\\text{LCM}', '\\text{MCM}') + '(' + F.map(function (f) { return f[1]; }).join(',') + ')=' + M + '$.</p>';
      if (pas >= 2) h += '<p>2. ' + T('Amplifiquem totes a denominador ', 'Amplify them all to denominator ', 'Amplificamos todas a denominador ') + M + ': $' + F.map(function (f) { return frTex(f[0] * M / f[1], M); }).join(',\\quad ') + '$.</p>';
      if (pas >= 3) {
        var o = F.slice().sort(function (a, b) { return a[0] / a[1] - b[0] / b[1]; });
        h += '<p>3. ' + T('Ordenem pels numeradors, de menor a major', 'Order by the numerators, from smallest to largest', 'Ordenamos por los numeradores, de menor a mayor') + ':</p><p class="ma-gran">$' + o.map(function (f) { return frTex(f[0], f[1]); }).join('<') + '$</p>';
      }
      out.innerHTML = h; km(out);
      buida(svg);
      if (pas >= 3) {
        recta(svg, 30, 20, 240, 2, []);
        F.forEach(function (f, i) { var X = 20 + f[0] / f[1] * 240; svgAdd(svg, 'circle', { cx: X, cy: 30, r: 5, 'class': 'fr-punt' }); svgAdd(svg, 'text', { x: X, y: i % 2 ? 54 : 14, 'class': 'fr-t fr-tp', 'text-anchor': 'middle' }, f[0] + '/' + f[1]); });
      }
      seg.disabled = pas >= 3;
    }
    var seg = boto(c, T('Pas següent', 'Next step', 'Paso siguiente'), function () { pas++; dib(); });
    boto(c, T('Unes altres fraccions', 'Other fractions', 'Otras fracciones'), nou);
    nou();
  }

  // ─── 4. Operacions: un exercici nou i els passos de classe ────────────
  function appOperacions(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    // data-ops="sr": només suma i resta (apartat 7); "md": multiplicació i divisió (apartat 8).
    var NOMS = [T('Suma i resta', 'Addition and subtraction', 'Suma y resta'), T('Multiplicació', 'Multiplication', 'Multiplicación'), T('Divisió', 'Division', 'División')];
    var M = { sr: [0], md: [1, 2] }[box.getAttribute('data-ops')] || [0, 1, 2];
    var op = M.length > 1 ? seleccio(c, T('Operació', 'Operation', 'Operación'), M.map(function (i) { return NOMS[i]; }), nou) : null;
    function tipus() { return op ? M[+op.value] : M[0]; }
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    var c2 = el('div', { 'class': 'ma-ctls' }); box.appendChild(c2);
    var sol = el('div', { 'class': 'ma-out' }); box.appendChild(sol);
    var DEN = [2, 3, 4, 5, 6, 8, 9, 10, 12, 14, 15, 18, 20];
    var A, B, Cc, s1, s2;
    function fr() { var d, n; do { d = DEN[rand(0, DEN.length - 1)]; n = rand(1, d + 4); } while (n % d === 0); return [n, d]; }
    function nou() {
      do { A = fr(); B = fr(); Cc = fr(); } while (mcmL([A, B, Cc].map(function (f) { return simp(f[0], f[1])[1]; })) > 60); s1 = Math.random() < 0.5 ? -1 : 1; s2 = Math.random() < 0.5 ? -1 : 1;
      var t = tipus();
      var e = t === 0 ? frTex(A[0], A[1]) + (s1 < 0 ? '-' : '+') + frTex(B[0], B[1]) + (s2 < 0 ? '-' : '+') + frTex(Cc[0], Cc[1])
        : frTex(A[0], A[1]) + (t === 1 ? '\\cdot' : T(':', '\\div', ':')) + frTex(B[0], B[1]);
      out.innerHTML = '<p class="ma-gran">$' + e + '$</p>'; km(out); sol.innerHTML = '';
    }
    function passos() {
      var t = tipus(), h = '';
      if (t === 0) {
        var L = [A, [s1 * B[0], B[1]], [s2 * Cc[0], Cc[1]]].map(function (f) { return simp(f[0], f[1]); });
        h += '<p>1. ' + T('Simplifiquem', 'Simplify', 'Simplificamos') + ': $' + L.map(function (f, i) { return (i && f[0] >= 0 ? '+' : '') + frTex(f[0], f[1]); }).join('') + '$</p>';
        var M = mcmL(L.map(function (f) { return f[1]; }));
        h += '<p>2. $' + T('\\text{MCM}', '\\text{LCM}', '\\text{MCM}') + '(' + L.map(function (f) { return f[1]; }).join(',') + ')=' + M + '$</p>';
        var nums = L.map(function (f) { return f[0] * M / f[1]; });
        h += '<p>3. ' + T('Amplifiquem', 'Amplify', 'Amplificamos') + ': $' + nums.map(function (x, i) { return (i && x >= 0 ? '+' : '') + frTex(x, M); }).join('') + '$</p>';
        var S = nums.reduce(function (a, b) { return a + b; }, 0);
        h += '<p>4. ' + T('Operem els numeradors', 'Work out the numerators', 'Operamos los numeradores') + ': $' + nums.map(function (x, i) { return (i && x >= 0 ? '+' : '') + x; }).join('') + '=' + S + '$, ' + T('i el denominador no es toca', 'and the denominator stays the same', 'y el denominador no se toca') + ': $' + frTex(S, M) + '$</p>';
        var R = simp(S, M);
        h += '<p>5. ' + T('Simplifiquem el resultat', 'Simplify the result', 'Simplificamos el resultado') + ': $' + frTex(R[0], R[1]) + '$</p>';
      } else {
        var n = t === 1 ? A[0] * B[0] : A[0] * B[1], d = t === 1 ? A[1] * B[1] : A[1] * B[0];
        h += '<p>' + (t === 1 ? T('En línia: numerador per numerador i denominador per denominador.', 'Straight across: numerator times numerator and denominator times denominator.', 'En línea: numerador por numerador y denominador por denominador.')
          : T('En creu: el numerador de la primera pel denominador de la segona, i al revés.', 'Cross-multiply: the numerator of the first times the denominator of the second, and the other way round.', 'En cruz: el numerador de la primera por el denominador de la segunda, y al revés.')) + '</p>';
        h += '<p>$' + frTex(A[0], A[1]) + (t === 1 ? '\\cdot' : T(':', '\\div', ':')) + frTex(B[0], B[1]) + '=\\dfrac{' + A[0] + '\\cdot' + (t === 1 ? B[0] : B[1]) + '}{' + A[1] + '\\cdot' + (t === 1 ? B[1] : B[0]) + '}=' + frTex(n, d) + '$</p>';
        var R2 = simp(n, d);
        h += '<p>' + (R2[1] !== d ? T('Simplifiquem entre ', 'Simplify by ', 'Simplificamos entre ') + gcd(n, d) + ': $' + frTex(R2[0], R2[1]) + '$. ' + T('(Si descomposes abans de multiplicar i tatxes, surt ja irreductible.)', '(If you factorise before multiplying and cancel, it comes out irreducible straight away.)', '(Si descompones antes de multiplicar y tachas, sale ya irreducible.)')
          : T('Ja és irreductible.', 'It is already irreducible.', 'Ya es irreducible.')) + '</p>';
      }
      sol.innerHTML = h; km(sol);
    }
    boto(c2, T('Mostra els passos', 'Show the steps', 'Muestra los pasos'), passos);
    boto(c2, T('Un altre', 'Another one', 'Otro'), nou);
    nou();
  }

  // ─── 5. Problemes «del resto»: el model de barra ──────────────────────
  function appResta(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var a = stepper(c, T('Primer gasta', 'First spends', 'Primero gasta'), 'num', 1, 5, 1, dib);
    var b = stepper(c, T('de', 'out of', 'de'), 'den', 2, 6, 3, dib);
    var c2 = el('div', { 'class': 'ma-ctls' }); box.appendChild(c2);
    var p = stepper(c2, T('Després, del que queda', 'Then, of what is left', 'Después, de lo que queda'), 'num', 1, 5, 1, dib);
    var q = stepper(c2, T('de', 'out of', 'de'), 'den', 2, 6, 4, dib);
    var svg = svgNou(box, 'fr-svg', '0 0 520 120');
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function dib() {
      if (a.v >= b.v) a.set(b.v - 1);
      if (p.v >= q.v) p.set(q.v - 1);
      buida(svg);
      var A = a.v, B = b.v, P = p.v, Q = q.v, W = 480, x0 = 20;
      // La barra sencera, partida en B·Q trossos: les dues parts i el que queda.
      var tot = B * Q, n1 = A * Q, n2 = (B - A) * P;
      for (var k = 0; k < tot; k++) {
        var cls = k < n1 ? 'fr-tros on' : (k < n1 + n2 ? 'fr-tros on2' : 'fr-tros');
        svgAdd(svg, 'rect', { x: x0 + k * W / tot, y: 20, width: W / tot, height: 40, 'class': cls });
      }
      for (var j = 1; j < B; j++) svgAdd(svg, 'line', { x1: x0 + j * W / B, y1: 14, x2: x0 + j * W / B, y2: 66, 'class': 'fr-sep' });
      svgAdd(svg, 'text', { x: x0 + n1 * W / tot / 2, y: 86, 'class': 'fr-t fr-tp', 'text-anchor': 'middle' }, A + '/' + B);
      svgAdd(svg, 'text', { x: x0 + (n1 + n2 / 2) * W / tot, y: 86, 'class': 'fr-t fr-tp fr-t2', 'text-anchor': 'middle' }, P + '/' + Q + T(' de la resta', ' of the rest', ' del resto'));
      svgAdd(svg, 'text', { x: x0 + (n1 + n2 + (tot - n1 - n2) / 2) * W / tot, y: 108, 'class': 'fr-t', 'text-anchor': 'middle' }, T('queda', 'left', 'queda'));
      var r = simp(B - A, B), s2 = simp(P * (B - A), Q * B), g = simp(A * Q + P * (B - A), B * Q), qd = simp(tot - n1 - n2, tot);
      out.innerHTML = '<p>' + T('Resta', 'Rest', 'Resto') + ': $1-' + frTex(A, B) + '=' + frTex(r[0], r[1]) + '$. ' +
        T('Segona part', 'Second part', 'Segunda parte') + ': $' + frTex(P, Q) + '\\cdot' + frTex(r[0], r[1]) + '=' + frTex(s2[0], s2[1]) + '$ ' + T('del total', 'of the whole', 'del total') + '.</p><p>' +
        T('Entre les dues', 'Together', 'Entre las dos') + ': $' + frTex(A, B) + '+' + frTex(s2[0], s2[1]) + '=' + frTex(g[0], g[1]) + '$; ' + T('queda', 'left', 'queda') + ' $' + frTex(qd[0], qd[1]) + '$ ' + T('del total', 'of the whole', 'del total') + '.</p>' +
        '<p class="ma-nota">' + T('Compte: la segona fracció és «del que queda», no del total. Per això es multiplica.', 'Careful: the second fraction is “of what is left”, not of the whole. That is why we multiply.', 'Cuidado: la segunda fracción es «de lo que queda», no del total. Por eso se multiplica.') + '</p>';
      km(out);
    }
    dib();
  }

  var APPS = { fraccio: appFraccio, equivalents: appEquivalents, ordena: appOrdena, operacions: appOperacions, resta: appResta };
  function inicia() {
    document.querySelectorAll('.mini-app[data-app]').forEach(function (box) {
      var f = APPS[box.getAttribute('data-app')];
      try { if (f) f(box); } catch (e) { box.textContent = T('No s\'ha pogut carregar la mini-app.', 'The mini-app could not be loaded.', 'No se ha podido cargar la mini-app.'); }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', inicia); else inicia();
})();
