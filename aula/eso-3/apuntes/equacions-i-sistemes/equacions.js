/* Mini-apps de la teoria de la unitat «Equacions i sistemes» (3r ESO).
 *
 * Cada mini-app és un <div class="mini-app" data-app="…"> de la pàgina; aquí es
 * construeixen els controls i la gràfica (SVG propi, sense biblioteques), amb
 * les mateixes utilitats que funcions.js de 1r BTL CCSS. Els textos són en
 * català, castellà o anglès segons <html lang>; en anglès, els decimals van amb
 * punt. Les fórmules que canvien es tornen a passar per KaTeX (km).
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
    Pla.n = (Pla.n || 0) + 1; var idc = 'eqclip' + Pla.n;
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

  // ─── 1. És solució? La balança ───────────────────────────────────────────
  function appComprova(box) {
    var EQ = [
      { tex: '5x+3=2x+9', l: function (x) { return 5 * x + 3; }, r: function (x) { return 2 * x + 9; }, s: T('Una sola solució: x = 2.', 'Exactly one solution: x = 2.', 'Una sola solución: x = 2.') },
      { tex: '2(x-1)=2x-2', l: function (x) { return 2 * (x - 1); }, r: function (x) { return 2 * x - 2; }, s: T('Totes les x són solució: és una identitat.', 'Every x is a solution: it is an identity.', 'Todas las x son solución: es una identidad.') },
      { tex: 'x+3=x+5', l: function (x) { return x + 3; }, r: function (x) { return x + 5; }, s: T('Cap x és solució: és incompatible.', 'No x is a solution: it has no solution.', 'Ninguna x es solución: es incompatible.') },
      { tex: 'x^2=9', l: function (x) { return x * x; }, r: function () { return 9; }, s: T('Dues solucions: x = 3 i x = −3.', 'Two solutions: x = 3 and x = −3.', 'Dos soluciones: x = 3 y x = −3.') },
      { tex: 'x^2+1=2x', l: function (x) { return x * x + 1; }, r: function (x) { return 2 * x; }, s: T('Una sola solució: x = 1.', 'Exactly one solution: x = 1.', 'Una sola solución: x = 1.') }
    ];
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var tria = seleccio(c, T('Equació', 'Equation', 'Ecuación'), EQ.map(function (e) { return e.tex.replace('^2', '²'); }), dibuixa);
    var x = lliscador(c, 'x', -6, 6, 0.5, 0, dibuixa);
    var svg = document.createElementNS(NS, 'svg'); svg.setAttribute('class', 'ma-svg eq-bal'); svg.setAttribute('viewBox', '0 0 400 170'); box.appendChild(svg);
    var out = el('p', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function add(tag, a) { var e = document.createElementNS(NS, tag); for (var k in a) e.setAttribute(k, a[k]); svg.appendChild(e); return e; }
    function txt(xx, yy, t, cls) { var e = add('text', { x: xx, y: yy, 'class': cls || 'ch-txt', 'text-anchor': 'middle' }); e.textContent = t; }
    function dibuixa() {
      var e = EQ[+tria.value], X = x.v, L = e.l(X), R = e.r(X), d = L - R;
      while (svg.firstChild) svg.removeChild(svg.firstChild);
      // La balança s'inclina cap al costat que pesa més.
      var ang = Math.max(-14, Math.min(14, -d * 2.5));
      add('polygon', { points: '200,95 185,150 215,150', 'class': 'eq-peu' });
      var g = add('g', { transform: 'rotate(' + ang.toFixed(1) + ' 200 95)' });
      function gadd(tag, a) { var q = document.createElementNS(NS, tag); for (var k in a) q.setAttribute(k, a[k]); g.appendChild(q); return q; }
      gadd('line', { x1: 70, y1: 95, x2: 330, y2: 95, 'class': 'eq-barra' });
      [[90, L, T('esquerra', 'left', 'izquierda')], [310, R, T('dreta', 'right', 'derecha')]].forEach(function (p) {
        gadd('line', { x1: p[0], y1: 95, x2: p[0], y2: 70, 'class': 'eq-fil' });
        gadd('rect', { x: p[0] - 48, y: 44, width: 96, height: 26, rx: 5, 'class': 'eq-plat' });
        var t = gadd('text', { x: p[0], y: 62, 'class': 'ch-txt ch-txt-on', 'text-anchor': 'middle' }); t.textContent = fmt(p[1]);
      });
      add('circle', { cx: 200, cy: 95, r: 4, 'class': 'eq-eix' });
      txt(200, 22, Math.abs(d) < 1e-9 ? T('Equilibri: es compleix la igualtat', 'Balanced: the equality holds', 'Equilibrio: se cumple la igualdad') : T('Desequilibri: no es compleix', 'Unbalanced: it does not hold', 'Desequilibrio: no se cumple'), Math.abs(d) < 1e-9 ? 'ch-txt ma-bien' : 'ch-txt ma-mal');
      out.innerHTML = T('Amb x = ', 'With x = ', 'Con x = ') + '<b>' + fmt(X) + '</b>: ' + T('costat esquerre ', 'left side ', 'lado izquierdo ') + '<b>' + fmt(L) + '</b>, ' + T('costat dret ', 'right side ', 'lado derecho ') + '<b>' + fmt(R) + '</b>. ' +
        (Math.abs(d) < 1e-9 ? '<span class="ma-bien">' + T('x = ' + fmt(X) + ' és solució.', 'x = ' + fmt(X) + ' is a solution.', 'x = ' + fmt(X) + ' es solución.') + '</span>' : '<span class="ma-mal">' + T('No és solució.', 'Not a solution.', 'No es solución.') + '</span>');
    }
    dibuixa();
  }

  // ─── 2. Equacions equivalents: el mateix als dos costats ────────────────
  function appBalanca(box) {
    var INI = [[3, 4, 1, 10], [5, -7, 2, 8], [2, 3, 7, -12], [[1, 2], 3, 0, 5]];
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var tria = seleccio(c, T('Comença amb', 'Start with', 'Empieza con'), ['3x + 4 = x + 10', '5x − 7 = 2x + 8', '2x + 3 = 7x − 12', 'x/2 + 3 = 5'], reinicia);
    var c2 = el('div', { 'class': 'ma-ctls' }); box.appendChild(c2);
    var w = el('label', { 'class': 'ma-ctl' }); w.appendChild(el('span', { 'class': 'ma-lab' }, T('Als dos costats', 'On both sides', 'A los dos lados')));
    var op = el('select'); ['+', '−', '·', ':'].forEach(function (o, i) { op.appendChild(el('option', { value: i }, o)); }); w.appendChild(op);
    var inp = el('input', { type: 'text', value: '4', size: 5, 'aria-label': T('terme', 'term', 'término') }); w.appendChild(inp); c2.appendChild(w);
    boto(c2, T('Fes-ho', 'Do it', 'Hazlo'), aplica);
    boto(c2, T('Torna a començar', 'Start again', 'Vuelve a empezar'), reinicia);
    var hist = el('div', { 'class': 'eq-hist' }); box.appendChild(hist);
    var out = el('p', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    var L, R, files;
    function q(v) { return Array.isArray(v) ? Q(v[0], v[1]) : Q(v); }
    function eq() { return lin(L.a, L.b) + '=' + lin(R.a, R.b); }
    function pinta(msg) {
      hist.innerHTML = files.map(function (f, i) { return '<p class="eq-pas">' + (i ? '<span class="eq-op">' + f[1] + '</span> ' : '') + '$' + f[0] + '$</p>'; }).join('');
      out.innerHTML = msg || '';
      km(hist);
    }
    function reinicia() {
      var v = INI[+tria.value]; L = { a: q(v[0]), b: q(v[1]) }; R = { a: q(v[2]), b: q(v[3]) };
      files = [[eq(), '']];
      pinta(T('Tria una operació i un terme (per exemple <b>− 4</b>, <b>− x</b> o <b>: 2</b>) i aplica-la als dos costats.', 'Choose an operation and a term (for example <b>− 4</b>, <b>− x</b> or <b>: 2</b>) and apply it to both sides.', 'Elige una operación y un término (por ejemplo <b>− 4</b>, <b>− x</b> o <b>: 2</b>) y aplícala a los dos lados.'));
    }
    function llegeix(t) {
      t = t.replace(/\s/g, '').replace('−', '-').replace(',', '.');
      var m = t.match(/^([+-]?)(\d*)(?:\/(\d+))?(x?)$/);
      if (!m || (!m[2] && !m[4])) return null;
      var n = m[2] ? parseInt(m[2], 10) : 1, d = m[3] ? parseInt(m[3], 10) : 1;
      if (m[1] === '-') n = -n;
      return { k: Q(n, d), x: !!m[4] };
    }
    function aplica() {
      var t = llegeix(inp.value), o = +op.value;
      if (!t || !t.k.n) { pinta(T('No entenc el terme. Escriu un nombre com 4, −3 o 1/2, o un terme amb x com x o −2x.', 'I cannot read the term. Type a number like 4, −3 or 1/2, or a term with x like x or −2x.', 'No entiendo el término. Escribe un número como 4, −3 o 1/2, o un término con x como x o −2x.')); return; }
      if (o >= 2 && t.x) { pinta('<span class="ma-mal">' + T('Multiplicar o dividir per x no és segur: si x = 0 l\'equació canvia. Aquí ho fem només amb nombres.', 'Multiplying or dividing by x is not safe: if x = 0 the equation changes. Here we only do it with numbers.', 'Multiplicar o dividir por x no es seguro: si x = 0 la ecuación cambia. Aquí lo hacemos solo con números.') + '</span>'); return; }
      var k = t.k, txt;
      if (o === 0 || o === 1) {
        var s = o === 0 ? k : Q(-k.n, k.d);
        if (t.x) { L.a = qs(L.a, s); R.a = qs(R.a, s); } else { L.b = qs(L.b, s); R.b = qs(R.b, s); }
        txt = (o === 0 ? '+' : '−') + ' ' + inp.value.replace(/^[+−-]/, function (m) { return m === '+' ? '' : m; });
      } else if (o === 2) { L = { a: qm(L.a, k), b: qm(L.b, k) }; R = { a: qm(R.a, k), b: qm(R.b, k) }; txt = '· ' + inp.value; }
      else { L = { a: qdiv(L.a, k), b: qdiv(L.b, k) }; R = { a: qdiv(R.a, k), b: qdiv(R.b, k) }; txt = ': ' + inp.value; }
      files.push([eq(), txt]);
      var msg = T('Totes aquestes equacions són <b>equivalents</b>: tenen la mateixa solució.', 'All these equations are <b>equivalent</b>: they have the same solution.', 'Todas estas ecuaciones son <b>equivalentes</b>: tienen la misma solución.');
      var aillada = (L.a.n === 1 && L.a.d === 1 && L.b.n === 0 && R.a.n === 0) || (R.a.n === 1 && R.a.d === 1 && R.b.n === 0 && L.a.n === 0);
      if (aillada) msg = '<span class="ma-bien">' + T('Ja tens la x aillada: aquesta és la solució. ', 'x is on its own: that is the solution. ', 'Ya tienes la x despejada: esta es la solución. ') + '</span>' + T('Ho has fet en ', 'You did it in ', 'Lo has hecho en ') + (files.length - 1) + T(' passos.', ' steps.', ' pasos.');
      pinta(msg);
    }
    reinicia();
  }

  // ─── 3. Equacions de primer grau: genera, resol i comprova ──────────────
  function appPrimer(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var tipus = seleccio(c, T('Tipus', 'Type', 'Tipo'), [T('Sense parèntesis', 'No brackets', 'Sin paréntesis'), T('Amb parèntesis', 'With brackets', 'Con paréntesis'), T('Amb denominadors', 'With denominators', 'Con denominadores')], nova);
    boto(c, T('Una altra', 'Another one', 'Otra'), nova);
    var enun = el('div', { 'class': 'eq-enun' }); box.appendChild(enun);
    var c2 = el('div', { 'class': 'ma-ctls' }); box.appendChild(c2);
    var w = el('label', { 'class': 'ma-ctl' }); w.appendChild(el('span', { 'class': 'ma-lab' }, 'x =')); var inp = el('input', { type: 'text', size: 5, inputmode: 'decimal', 'aria-label': T('la teva solució', 'your solution', 'tu solución') }); w.appendChild(inp); c2.appendChild(w);
    boto(c2, T('Comprova', 'Check', 'Comprueba'), comprova);
    boto(c2, T('Mostra la resolució', 'Show the solution', 'Muestra la resolución'), mostra);
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    var cur;
    function nova() {
      var t = +tipus.value, x0 = rand(-6, 6), passos = [];
      if (t === 0) {
        var a = randNo0(-9, 9), cc = randNo0(-9, 9); while (cc === a) cc = randNo0(-9, 9);
        var b = rand(-12, 12), d = a * x0 + b - cc * x0;
        var tex = coefx(a) + sg(b) + '=' + coefx(cc) + sg(d);
        passos = [T('Termes amb $x$ a l\'esquerra i sense $x$ a la dreta (pas 4):', 'Terms with $x$ on the left and without $x$ on the right (step 4):', 'Términos con $x$ a la izquierda y sin $x$ a la derecha (paso 4):') + ' $' + coefx(a) + termx(-cc) + '=' + d + sg(-b) + '$',
          T('Sumem els semblants (pas 5):', 'Collect like terms (step 5):', 'Sumamos los semejantes (paso 5):') + ' $' + coefx(a - cc) + '=' + (d - b) + '$',
          T('El nombre que multiplica la $x$ passa dividint (pas 6):', 'The number multiplying $x$ moves across and divides (step 6):', 'El número que multiplica a la $x$ pasa dividiendo (paso 6):') + ' $x=\\dfrac{' + (d - b) + '}{' + (a - cc) + '}=' + x0 + '$'];
      } else if (t === 1) {
        var m = rand(2, 5), qq = randNo0(-6, 6), u = randNo0(-4, 4), v = rand(-9, 9); while (u === m) u = randNo0(-4, 4);
        var wv = m * (x0 + qq) - (u * x0 + v);
        tex = m + '(x' + sg(qq) + ')-(' + coefx(u) + sg(v) + ')=' + wv;
        passos = [T('Fem els parèntesis (pas 1); el − de davant canvia tots els signes:', 'Remove the brackets (step 1); the − in front changes every sign:', 'Hacemos los paréntesis (paso 1); el − de delante cambia todos los signos:') + ' $' + m + 'x' + sg(m * qq) + termx(-u) + sg(-v) + '=' + wv + '$',
          T('Termes amb $x$ a un costat i sense $x$ a l\'altre (pas 4):', 'Terms with $x$ on one side and without $x$ on the other (step 4):', 'Términos con $x$ a un lado y sin $x$ al otro (paso 4):') + ' $' + m + 'x' + termx(-u) + '=' + wv + sg(-m * qq) + sg(v) + '$',
          T('Sumem (pas 5):', 'Collect (step 5):', 'Sumamos (paso 5):') + ' $' + coefx(m - u) + '=' + (wv - m * qq + v) + '$',
          T('Passa dividint (pas 6):', 'Divide (step 6):', 'Pasa dividiendo (paso 6):') + ' $x=\\dfrac{' + (wv - m * qq + v) + '}{' + (m - u) + '}=' + x0 + '$'];
      } else {
        var A = [2, 3, 4, 5, 6][rand(0, 4)], B = [2, 3, 4, 5, 6][rand(0, 4)]; while (B === A) B = [2, 3, 4, 5, 6][rand(0, 4)];
        var k1 = rand(-3, 3), k2 = rand(-3, 3), p = A * k1 - x0, r = B * k2 - x0, M = lcm(A, B), C = k1 - k2;
        tex = '\\dfrac{x' + (p ? sg(p) : '') + '}{' + A + '}-\\dfrac{x' + (r ? sg(r) : '') + '}{' + B + '}=' + C;
        var fa = M / A, fb = M / B;
        passos = [T('m.c.m.$(' + A + ',' + B + ')=' + M + '$: multipliquem els dos costats per $' + M + '$ i traiem els denominadors (passos 2 i 3). Compte amb el − de davant de la segona fracció:', 'LCM$(' + A + ',' + B + ')=' + M + '$: multiply both sides by $' + M + '$ and clear the denominators (steps 2 and 3). Careful with the − in front of the second fraction:', 'm.c.m.$(' + A + ',' + B + ')=' + M + '$: multiplicamos los dos lados por $' + M + '$ y quitamos los denominadores (pasos 2 y 3). Cuidado con el − de delante de la segunda fracción:') + ' $' + fa + '(x' + (p ? sg(p) : '') + ')-' + fb + '(x' + (r ? sg(r) : '') + ')=' + M * C + '$',
          T('Fem els parèntesis (pas 1):', 'Remove the brackets (step 1):', 'Hacemos los paréntesis (paso 1):') + ' $' + coefx(fa) + (fa * p ? sg(fa * p) : '') + termx(-fb) + (fb * r ? sg(-fb * r) : '') + '=' + M * C + '$',
          T('Separem i sumem (passos 4 i 5):', 'Separate and collect (steps 4 and 5):', 'Separamos y sumamos (pasos 4 y 5):') + ' $' + coefx(fa - fb) + '=' + (M * C - fa * p + fb * r) + '$',
          T('Passa dividint (pas 6):', 'Divide (step 6):', 'Pasa dividiendo (paso 6):') + ' $x=\\dfrac{' + (M * C - fa * p + fb * r) + '}{' + (fa - fb) + '}=' + x0 + '$'];
      }
      cur = { tex: tex, x0: x0, passos: passos };
      enun.innerHTML = '<p>' + T('Resol:', 'Solve:', 'Resuelve:') + '</p><div class="math-block">$$' + tex + '$$</div>';
      inp.value = ''; out.innerHTML = ''; km(enun);
    }
    function comprova() {
      var v = parseFloat(inp.value.replace(',', '.').replace('−', '-'));
      if (isNaN(v)) { out.innerHTML = T('Escriu un nombre.', 'Type a number.', 'Escribe un número.'); return; }
      out.innerHTML = Math.abs(v - cur.x0) < 1e-9 ? '<span class="ma-bien">' + T('Correcte!', 'Correct!', '¡Correcto!') + '</span> ' + T('Comprova-ho substituint a l\'equació.', 'Check it by substituting into the equation.', 'Compruébalo sustituyendo en la ecuación.') : '<span class="ma-mal">' + T('No és la solució. Substitueix-la: els dos costats no donen el mateix.', 'That is not the solution. Substitute it: the two sides are not equal.', 'No es la solución. Sustitúyela: los dos lados no dan lo mismo.') + '</span>';
    }
    function mostra() { out.innerHTML = '<ol class="eq-passos">' + cur.passos.map(function (p) { return '<li>' + p + '</li>'; }).join('') + '</ol>'; km(out); }
    nova();
  }

  // ─── 4. Equació de segon grau: el discriminant i la paràbola ───────────
  function appSegon(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var a = lliscador(c, 'a', -3, 3, 1, 1, dibuixa, true);
    var b = lliscador(c, 'b', -8, 8, 1, -5, dibuixa);
    var cc = lliscador(c, 'c', -9, 9, 1, 6, dibuixa);
    var svg = document.createElementNS(NS, 'svg'); svg.setAttribute('class', 'ma-svg'); box.appendChild(svg);
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function dibuixa() {
      var A = a.v, B = b.v, C = cc.v, D = B * B - 4 * A * C, f = function (x) { return A * x * x + B * x + C; };
      var P = Pla(svg, { x0: -7, x1: 7, y0: -8, y1: 8, ly: 2 });
      P.corba(f);
      var eqt = '$' + coefx(A) .replace('x', 'x^2') + (B ? termx(B) : '') + (C ? sg(C) : '') + '=0$';
      var txt = T('L\'equació ', 'The equation ', 'La ecuación ') + eqt + ': $\\Delta=b^2-4ac=' + (B < 0 ? '(' + B + ')' : B) + '^2-4\\cdot' + (A < 0 ? '(' + A + ')' : A) + '\\cdot' + (C < 0 ? '(' + C + ')' : C) + '=' + D + '$. ';
      if (D > 0) {
        var r1 = (-B - Math.sqrt(D)) / (2 * A), r2 = (-B + Math.sqrt(D)) / (2 * A); P.punt(r1, 0, 'x = ' + fmt(r1), false, 'fe-punt-v', true); P.punt(r2, 0, 'x = ' + fmt(r2), false, 'fe-punt-v');
        txt += '<b>Δ &gt; 0</b>: ' + T('dues solucions', 'two solutions', 'dos soluciones') + ', $x=\\dfrac{' + (-B) + '\\pm\\sqrt{' + D + '}}{' + 2 * A + '}$, ' + T('és a dir ', 'that is ', 'es decir ') + 'x = ' + fmt(Math.min(r1, r2)) + T(' i ', ' and ', ' y ') + 'x = ' + fmt(Math.max(r1, r2)) + '. ' + T('La paràbola talla l\'eix x dues vegades.', 'The parabola cuts the x-axis twice.', 'La parábola corta el eje x dos veces.');
      } else if (D === 0) {
        var r = -B / (2 * A); P.punt(r, 0, 'x = ' + fmt(r), false, 'fe-punt-v');
        txt += '<b>Δ = 0</b>: ' + T('una solució (doble)', 'one (double) solution', 'una solución (doble)') + ', $x=\\dfrac{' + (-B) + '}{' + 2 * A + '}=' + fmt(r) + '$. ' + T('La paràbola només toca l\'eix x.', 'The parabola only touches the x-axis.', 'La parábola solo toca el eje x.');
      } else {
        txt += '<b>Δ &lt; 0</b>: ' + T('cap solució real: no hi ha arrel quadrada d\'un nombre negatiu.', 'no real solution: a negative number has no square root.', 'ninguna solución real: no hay raíz cuadrada de un número negativo.') + ' ' + T('La paràbola no talla l\'eix x.', 'The parabola does not cut the x-axis.', 'La parábola no corta el eje x.');
      }
      if (B === 0 || C === 0) txt += ' <i>' + T('És incompleta', 'It is incomplete', 'Es incompleta') + (B === 0 && C === 0 ? ' (b = 0, c = 0)' : B === 0 ? ' (b = 0)' : ' (c = 0)') + T(': es pot fer sense la fórmula.', ': it can be done without the formula.', ': se puede hacer sin la fórmula.') + '</i>';
      out.innerHTML = '<p>' + txt + '</p>'; km(out);
    }
    dibuixa();
  }

  // ─── 5. Sistemes: dues rectes al pla (i un punt que les prova) ───────────
  function appSistema(box, ambPunt) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var e1 = el('div', { 'class': 'ma-ctls eq-fila' }); c.appendChild(e1);
    var e2 = el('div', { 'class': 'ma-ctls eq-fila' }); c.appendChild(e2);
    var a1 = lliscador(e1, 'a₁', -5, 5, 1, 1, dibuixa), b1 = lliscador(e1, 'b₁', -5, 5, 1, 1, dibuixa), c1 = lliscador(e1, 'c₁', -10, 10, 1, 5, dibuixa);
    var a2 = lliscador(e2, 'a₂', -5, 5, 1, 2, dibuixa), b2 = lliscador(e2, 'b₂', -5, 5, 1, -1, dibuixa), c2 = lliscador(e2, 'c₂', -10, 10, 1, 1, dibuixa);
    var px, py;
    if (ambPunt) { var e3 = el('div', { 'class': 'ma-ctls' }); box.appendChild(e3); px = lliscador(e3, T('punt x', 'point x', 'punto x'), -6, 6, 1, 0, dibuixa); py = lliscador(e3, T('punt y', 'point y', 'punto y'), -6, 6, 1, 0, dibuixa); }
    var svg = document.createElementNS(NS, 'svg'); svg.setAttribute('class', 'ma-svg'); box.appendChild(svg);
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function eqtex(a, b, cv) { var s = (a ? coefx(a) : '') + (b ? (a ? termx(b, 'y') : coefx(b, 'y')) : ''); return (s || '0') + '=' + cv; }
    function recta(P, a, b, cv, cls) {
      if (b !== 0) P.corba(function (x) { return (cv - a * x) / b; }, cls);
      else if (a !== 0) P.vertical(cv / a, cls);
    }
    function dibuixa() {
      var A1 = a1.v, B1 = b1.v, C1 = c1.v, A2 = a2.v, B2 = b2.v, C2 = c2.v;
      var P = Pla(svg, { x0: -7, x1: 7, y0: -7, y1: 7 });
      var nul1 = !A1 && !B1, nul2 = !A2 && !B2;
      recta(P, A1, B1, C1, 'ch-corba eq-r1'); recta(P, A2, B2, C2, 'ch-corba eq-r2');
      var det = A1 * B2 - A2 * B1, txt = '$\\begin{cases}' + eqtex(A1, B1, C1) + '\\\\' + eqtex(A2, B2, C2) + '\\end{cases}$ ';
      if (nul1 || nul2) txt += T('Cal que cada equació tingui alguna incògnita.', 'Each equation needs at least one unknown.', 'Hace falta que cada ecuación tenga alguna incógnita.');
      else if (det !== 0) {
        var x = (C1 * B2 - C2 * B1) / det, y = (A1 * C2 - A2 * C1) / det;
        P.punt(x, y, '(' + fmt(x) + ', ' + fmt(y) + ')', false, 'fe-punt-v');
        txt += T('Les rectes es tallen en un punt: <b>compatible determinat</b>, una sola solució ', 'The lines cross at one point: <b>one solution</b> (consistent and independent), ', 'Las rectas se cortan en un punto: <b>compatible determinado</b>, una sola solución ') + '<b>x = ' + fmt(x) + ', y = ' + fmt(y) + '</b>.';
      } else if (A1 * C2 - A2 * C1 === 0 && B1 * C2 - B2 * C1 === 0) txt += T('Les dues rectes són la mateixa: <b>compatible indeterminat</b>, infinites solucions.', 'The two lines are the same: <b>infinitely many solutions</b> (consistent and dependent).', 'Las dos rectas son la misma: <b>compatible indeterminado</b>, infinitas soluciones.');
      else txt += T('Les rectes són paral·leles i no es tallen: <b>incompatible</b>, cap solució.', 'The lines are parallel and never meet: <b>no solution</b> (inconsistent).', 'Las rectas son paralelas y no se cortan: <b>incompatible</b>, ninguna solución.');
      if (ambPunt) {
        var X = px.v, Y = py.v, ok1 = A1 * X + B1 * Y === C1, ok2 = A2 * X + B2 * Y === C2;
        P.punt(X, Y, '', false, ok1 && ok2 ? 'fe-punt-v' : 'eq-punt-prova');
        txt += '<br>' + T('El punt ', 'The point ', 'El punto ') + '(' + fmt(X) + ', ' + fmt(Y) + '): ' + T('1a equació ', '1st equation ', '1.ª ecuación ') + (ok1 ? '<span class="ma-bien">✓</span>' : '<span class="ma-mal">✗</span>') + ', ' + T('2a equació ', '2nd equation ', '2.ª ecuación ') + (ok2 ? '<span class="ma-bien">✓</span>' : '<span class="ma-mal">✗</span>') + '. ' +
          (ok1 && ok2 ? '<span class="ma-bien">' + T('És solució del sistema.', 'It is a solution of the system.', 'Es solución del sistema.') + '</span>' : (ok1 || ok2 ? T('Només és solució d\'una equació: és a una recta, però no a l\'altra.', 'It solves only one equation: it lies on one line but not the other.', 'Solo es solución de una ecuación: está en una recta, pero no en la otra.') : T('No és a cap de les dues rectes.', 'It is on neither line.', 'No está en ninguna de las dos rectas.')));
      }
      out.innerHTML = '<p>' + txt + '</p>'; km(out);
    }
    dibuixa();
  }

  var APPS = { comprova: appComprova, balanca: appBalanca, primer: appPrimer, segon: appSegon,
    sistema: function (b) { appSistema(b, false); }, punt: function (b) { appSistema(b, true); } };
  function inicia() {
    document.querySelectorAll('.mini-app[data-app]').forEach(function (box) {
      var f = APPS[box.getAttribute('data-app')];
      try { if (f) f(box); } catch (e) { box.textContent = T('No s\'ha pogut carregar la mini-app.', 'The mini-app could not be loaded.', 'No se ha podido cargar la mini-app.'); }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', inicia); else inicia();
})();
