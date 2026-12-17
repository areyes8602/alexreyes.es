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
  // ─── Equacions i sistemes (2n ESO): utilitats ─────────────────────────
  var NS2 = 'http://www.w3.org/2000/svg';
  function svgNou(box, cls, vb) { var s = document.createElementNS(NS2, 'svg'); s.setAttribute('class', 'ma-svg ' + (cls || '')); if (vb) s.setAttribute('viewBox', vb); box.appendChild(s); return s; }
  function sAdd(svg, tag, a, txt) { var e = document.createElementNS(NS2, tag); for (var k in a) e.setAttribute(k, a[k]); if (txt !== undefined) e.textContent = txt; svg.appendChild(e); return e; }
  function buida(svg) { while (svg.firstChild) svg.removeChild(svg.firstChild); }
  // Etiqueta de color d'un pas: «Pas 3» o «③».
  function etPas(n) { return '<span class="eq-pt eq-p' + n + '">' + T('Pas ', 'Step ', 'Paso ') + n + '</span>'; }
  function etM(n) { return '<span class="eq-pt eq-p' + n + '">' + ['', '①', '②', '③', '④'][n] + '</span>'; }
  function llegeixNum(t) {
    t = String(t).replace(/\s/g, '').replace('−', '-').replace(',', '.');
    var m = t.match(/^(-?\d+(?:\.\d+)?)(?:\/(\d+))?$/);
    if (!m) return NaN;
    return m[2] ? parseFloat(m[1]) / parseInt(m[2], 10) : parseFloat(m[1]);
  }
  function entrada(pare, nom, w) {
    var l = el('label', { 'class': 'ma-ctl' }); l.appendChild(el('span', { 'class': 'ma-lab' }, nom));
    var i = el('input', { type: 'text', 'class': 'ma-in', size: w || 5, inputmode: 'decimal', 'aria-label': nom }); l.appendChild(i); pare.appendChild(l); return i;
  }
  var BE = function (t) { return '<span class="ma-bien">' + t + '</span>'; };
  var MA = function (t) { return '<span class="ma-mal">' + t + '</span>'; };
  // Una equació ax + by = c en LaTeX.
  function eqxy(a, b, c) { var s = (a ? coefx(a) : '') + (b ? (a ? termx(b, 'y') : coefx(b, 'y')) : ''); return (s || '0') + '=' + c; }
  function sis(e1, e2) { return '\\begin{cases}' + e1 + '\\\\' + e2 + '\\end{cases}'; }
  function par(v) { return v < 0 ? '(' + v + ')' : String(v); }
  // Una fracció exacta a partir de numerador i denominador enters.
  function frac(n, d) { var q = Q(n, d); return qtex(q).replace('\\tfrac', '\\dfrac'); }

  // ─── 1. És solució? La balança ───────────────────────────────────────
  function appBalanca(box) {
    var EQ = [
      { tex: '3x+1=x+5', l: function (x) { return 3 * x + 1; }, r: function (x) { return x + 5; }, s: T('Una sola solució: x = 2.', 'Exactly one solution: x = 2.', 'Una sola solución: x = 2.') },
      { tex: '-x+3=2x-3', l: function (x) { return -x + 3; }, r: function (x) { return 2 * x - 3; }, s: T('Una sola solució: x = 2.', 'Exactly one solution: x = 2.', 'Una sola solución: x = 2.') },
      { tex: '5x+3=2x+9', l: function (x) { return 5 * x + 3; }, r: function (x) { return 2 * x + 9; }, s: '' },
      { tex: '2x+1-x=x+1', l: function (x) { return x + 1; }, r: function (x) { return x + 1; }, s: '' },
      { tex: '2(x-1)=2x-2', l: function (x) { return 2 * (x - 1); }, r: function (x) { return 2 * x - 2; }, s: '' },
      { tex: 'x+3=x+5', l: function (x) { return x + 3; }, r: function (x) { return x + 5; }, s: '' },
      { tex: '3x=3x+2', l: function (x) { return 3 * x; }, r: function (x) { return 3 * x + 2; }, s: '' }
    ];
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var tria = seleccio(c, T('Equació', 'Equation', 'Ecuación'), EQ.map(function (e) { return e.tex.replace(/-/g, ' − ').replace(/\+/g, ' + ').replace('=', ' = '); }), dibuixa);
    var x = lliscador(c, 'x', -5, 5, 0.5, 0, dibuixa);
    var svg = svgNou(box, 'eq-bal', '0 0 400 170');
    var out = el('p', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function dibuixa() {
      var e = EQ[+tria.value], X = x.v, Lv = e.l(X), Rv = e.r(X), d = Lv - Rv, ok = Math.abs(d) < 1e-9;
      buida(svg);
      var ang = Math.max(-14, Math.min(14, -d * 2.5));
      sAdd(svg, 'polygon', { points: '200,95 185,150 215,150', 'class': 'eq-peu' });
      var g = sAdd(svg, 'g', { transform: 'rotate(' + ang.toFixed(1) + ' 200 95)' });
      sAdd(g, 'line', { x1: 70, y1: 95, x2: 330, y2: 95, 'class': 'eq-barra' });
      [[90, Lv], [310, Rv]].forEach(function (p) {
        sAdd(g, 'line', { x1: p[0], y1: 95, x2: p[0], y2: 70, 'class': 'eq-fil' });
        sAdd(g, 'rect', { x: p[0] - 48, y: 44, width: 96, height: 26, rx: 5, 'class': 'eq-plat' });
        sAdd(g, 'text', { x: p[0], y: 62, 'class': 'ch-txt ch-txt-on', 'text-anchor': 'middle' }, fmt(p[1]));
      });
      sAdd(svg, 'circle', { cx: 200, cy: 95, r: 4, 'class': 'eq-eix' });
      sAdd(svg, 'text', { x: 200, y: 22, 'class': 'ch-txt ' + (ok ? 'ma-bien' : 'ma-mal'), 'text-anchor': 'middle' }, ok ? T('Equilibri: els dos membres valen el mateix', 'Level: both sides have the same value', 'Equilibrio: los dos miembros valen lo mismo') : T('Desequilibri', 'Not level', 'Desequilibrio'));
      out.innerHTML = T('Amb x = ', 'With x = ', 'Con x = ') + '<b>' + fmt(X) + '</b>: ' + T('1r membre ', 'left side ', '1.er miembro ') + '<b>' + fmt(Lv) + '</b>, ' + T('2n membre ', 'right side ', '2.º miembro ') + '<b>' + fmt(Rv) + '</b>. ' +
        (ok ? BE(T('És solució.', 'It is a solution.', 'Es solución.')) : MA(T('No és solució.', 'Not a solution.', 'No es solución.')));
    }
    dibuixa();
  }

  // ─── 2. Transposició: el mateix als dos membres ─────────────────────
  function appTransposa(box) {
    var INI = [[3, 4, 1, 10], [5, -7, 2, 8], [2, 3, 7, -12], [-4, 6, 0, 18], [6, 1, 2, 4]];
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var tria = seleccio(c, T('Comença amb', 'Start with', 'Empieza con'), ['3x + 4 = x + 10', '5x − 7 = 2x + 8', '2x + 3 = 7x − 12', '−4x + 6 = 18', '6x + 1 = 2x + 4'], reinicia);
    var c2 = el('div', { 'class': 'ma-ctls' }); box.appendChild(c2);
    var w = el('label', { 'class': 'ma-ctl' }); w.appendChild(el('span', { 'class': 'ma-lab' }, T('Als dos membres', 'On both sides', 'En los dos miembros')));
    var op = el('select'); ['+', '−', '·', ':'].forEach(function (o, i) { op.appendChild(el('option', { value: i }, o)); }); w.appendChild(op);
    var inp = el('input', { type: 'text', 'class': 'ma-in', value: '4', size: 5, 'aria-label': T('terme', 'term', 'término') }); w.appendChild(inp); c2.appendChild(w);
    boto(c2, T('Fes-ho', 'Do it', 'Hazlo'), aplica);
    boto(c2, T('Torna a començar', 'Start again', 'Vuelve a empezar'), reinicia);
    var hist = el('div', { 'class': 'eq-hist' }); box.appendChild(hist);
    var out = el('p', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    var Lf, Rf, files;
    function eq() { return lin(Lf.a, Lf.b) + '=' + lin(Rf.a, Rf.b); }
    function pinta(msg) {
      hist.innerHTML = files.map(function (f, i) { return '<p class="eq-pas">' + (i ? '<span class="eq-op">' + f[1] + '</span> ' : '') + '$' + f[0] + '$</p>'; }).join('');
      out.innerHTML = msg || ''; km(hist);
    }
    function reinicia() {
      var v = INI[+tria.value]; Lf = { a: Q(v[0]), b: Q(v[1]) }; Rf = { a: Q(v[2]), b: Q(v[3]) };
      files = [[eq(), '']];
      pinta(T('Per exemple: <b>− 4</b> per treure el 4 de l\'esquerra, <b>− x</b> per treure la x de la dreta i <b>: 2</b> per aïllar.', 'For example: <b>− 4</b> to remove the 4 on the left, <b>− x</b> to remove the x on the right and <b>: 2</b> to isolate.', 'Por ejemplo: <b>− 4</b> para quitar el 4 de la izquierda, <b>− x</b> para quitar la x de la derecha y <b>: 2</b> para despejar.'));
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
      if (!t || !t.k.n) { pinta(T('No entenc el terme. Escriu un nombre (4, −3, 1/2) o un terme amb x (x, −2x).', 'I cannot read the term. Type a number (4, −3, 1/2) or a term with x (x, −2x).', 'No entiendo el término. Escribe un número (4, −3, 1/2) o un término con x (x, −2x).')); return; }
      if (o >= 2 && t.x) { pinta(MA(T('Aquí multipliquem i dividim només per nombres.', 'Here we only multiply and divide by numbers.', 'Aquí multiplicamos y dividimos solo por números.'))); return; }
      var k = t.k, txt;
      if (o < 2) {
        var s = o === 0 ? k : Q(-k.n, k.d);
        if (t.x) { Lf.a = qs(Lf.a, s); Rf.a = qs(Rf.a, s); } else { Lf.b = qs(Lf.b, s); Rf.b = qs(Rf.b, s); }
        txt = (o === 0 ? '+' : '−') + ' ' + inp.value.replace(/^[+]/, '');
      } else if (o === 2) { Lf = { a: qm(Lf.a, k), b: qm(Lf.b, k) }; Rf = { a: qm(Rf.a, k), b: qm(Rf.b, k) }; txt = '· ' + inp.value; }
      else { Lf = { a: qdiv(Lf.a, k), b: qdiv(Lf.b, k) }; Rf = { a: qdiv(Rf.a, k), b: qdiv(Rf.b, k) }; txt = ': ' + inp.value; }
      files.push([eq(), txt]);
      var msg = T('Totes aquestes equacions són <b>equivalents</b>: tenen la mateixa solució.', 'All these equations are <b>equivalent</b>: they have the same solution.', 'Todas estas ecuaciones son <b>equivalentes</b>: tienen la misma solución.');
      var sola = (Lf.a.n === 1 && Lf.a.d === 1 && Lf.b.n === 0 && Rf.a.n === 0) || (Rf.a.n === 1 && Rf.a.d === 1 && Rf.b.n === 0 && Lf.a.n === 0);
      if (sola) msg = BE(T('La x ja és sola: aquesta és la solució. ', 'x is on its own: that is the solution. ', 'La x ya está sola: esta es la solución. ')) + T('Ho has fet en ', 'You did it in ', 'Lo has hecho en ') + (files.length - 1) + T(' passos.', ' steps.', ' pasos.');
      pinta(msg);
    }
    reinicia();
  }

  // ─── 3. Equacions amb parèntesis: genera, resol i comprova ──────────
  function appParentesis(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var tipus = seleccio(c, T('Tipus', 'Type', 'Tipo'), [T('Un parèntesi', 'One bracket', 'Un paréntesis'), T('Un − davant del parèntesi', 'A − in front of the bracket', 'Un − delante del paréntesis'), T('Dos parèntesis', 'Two brackets', 'Dos paréntesis')], nova);
    boto(c, T('Una altra', 'Another one', 'Otra'), nova);
    var enun = el('div', { 'class': 'eq-enun' }); box.appendChild(enun);
    var c2 = el('div', { 'class': 'ma-ctls' }); box.appendChild(c2);
    var inp = entrada(c2, 'x =');
    boto(c2, T('Comprova', 'Check', 'Comprueba'), comprova);
    boto(c2, T('Mostra els passos', 'Show the steps', 'Muestra los pasos'), mostra);
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    var cur;
    function nova() {
      var t = +tipus.value, x0 = rand(-6, 6), tex, p1, a, b, cc, d, A, B;
      if (t === 0) { // m(x + q) = u x + v
        var m = rand(2, 6), q = randNo0(-7, 7), u = randNo0(-5, 5); while (u === m) u = randNo0(-5, 5);
        var v = m * (x0 + q) - u * x0;
        tex = m + '(x' + sg(q) + ')=' + coefx(u) + (v ? sg(v) : '');
        p1 = m + 'x' + sg(m * q) + '=' + coefx(u) + (v ? sg(v) : ''); a = m; b = m * q; cc = u; d = v;
      } else if (t === 1) { // k − (u x + v) = w x + z
        var k = rand(1, 12), uu = randNo0(-5, 5), vv = randNo0(-8, 8), w = randNo0(-4, 4); while (w === -uu) w = randNo0(-4, 4);
        var z = k - (uu * x0 + vv) - w * x0;
        tex = k + '-(' + coefx(uu) + sg(vv) + ')=' + coefx(w) + (z ? sg(z) : '');
        p1 = k + termx(-uu) + sg(-vv) + '=' + coefx(w) + (z ? sg(z) : ''); a = -uu; b = k - vv; cc = w; d = z;
      } else { // m(x + q) − n(x + r) = s
        var m2 = rand(2, 6), n2 = rand(1, 5); while (n2 === m2) n2 = rand(1, 5);
        var q2 = randNo0(-6, 6), r2 = randNo0(-6, 6), s = m2 * (x0 + q2) - n2 * (x0 + r2);
        tex = m2 + '(x' + sg(q2) + ')-' + n2 + '(x' + sg(r2) + ')=' + s;
        p1 = m2 + 'x' + sg(m2 * q2) + termx(-n2) + sg(-n2 * r2) + '=' + s; a = m2 - n2; b = m2 * q2 - n2 * r2; cc = 0; d = s;
      }
      A = a - cc; B = d - b;
      cur = { x0: x0, passos: [etPas(1) + ' $' + p1 + '$',
        etPas(5) + ' $' + coefx(A) + '=' + B + '\\Rightarrow x=' + (A === 1 ? B : '\\dfrac{' + B + '}{' + A + '}=' + x0) + '$'] };
      enun.innerHTML = '<p>' + T('Resol:', 'Solve:', 'Resuelve:') + '</p><div class="math-block">$$' + tex + '$$</div>';
      inp.value = ''; out.innerHTML = ''; km(enun);
    }
    function comprova() {
      var v = llegeixNum(inp.value);
      if (isNaN(v)) { out.innerHTML = T('Escriu un nombre.', 'Type a number.', 'Escribe un número.'); return; }
      out.innerHTML = Math.abs(v - cur.x0) < 1e-9 ? BE(T('Correcte!', 'Correct!', '¡Correcto!')) : MA(T('No és la solució. Revisa els signes en treure el parèntesi.', 'That is not the solution. Check the signs when you remove the bracket.', 'No es la solución. Revisa los signos al quitar el paréntesis.'));
    }
    function mostra() { out.innerHTML = cur.passos.map(function (p) { return '<p class="eq-pas">' + p + '</p>'; }).join(''); km(out); }
    nova();
  }

  // ─── 4. Equacions amb denominadors: els passos 0 a 5 ────────────────
  function appDenominadors(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    boto(c, T('Una altra', 'Another one', 'Otra'), nova);
    var bp = boto(c, T('Pas següent', 'Next step', 'Paso siguiente'), seguent);
    boto(c, T('Tots els passos', 'All the steps', 'Todos los pasos'), function () { vist = cur.passos.length; pinta(); });
    var enun = el('div', { 'class': 'eq-enun' }); box.appendChild(enun);
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    var cur, vist;
    var DEN = [2, 3, 4, 5, 6];
    function nova() {
      // (x + p)/A − (q x + r)/B = C   o   (x + p)/A + (q x + r)/B = C x + D, amb solució entera o fracció.
      var A = DEN[rand(0, 4)], B = DEN[rand(0, 4)]; while (B === A) B = DEN[rand(0, 4)];
      var p = randNo0(-5, 5), q = rand(1, 3), r = randNo0(-5, 5), menys = Math.random() < 0.6, C = randNo0(-3, 3);
      var M = lcm(A, B), fa = M / A, fb = M / B, s = menys ? -1 : 1;
      var f1 = '\\dfrac{x' + sg(p) + '}{' + A + '}', f2 = '\\dfrac{' + coefx(q) + sg(r) + '}{' + B + '}';
      var tex = f1 + (menys ? '-' : '+') + f2 + '=' + C;
      var a = fa + s * fb * q, b = fa * p + s * fb * r;   // a x + b = C M
      if (a === 0) return nova();
      var Bt = C * M - b;
      var am = function (k, n1, n2) { return '\\dfrac{' + (k === 1 ? '' : '') + coefx(k * n1) + sg(k * n2) + '}{' + M + '}'; };
      var passos = [
        etPas(0) + ' $' + f1 + (menys ? '-' : '+') + f2 + '=\\dfrac{' + C + '}{1}$',
        etPas(1) + ' ' + T('No hi ha parèntesis.', 'There are no brackets.', 'No hay paréntesis.'),
        etPas(2) + ' $' + T('\\text{m.c.m.}', '\\text{LCM}', '\\text{m.c.m.}') + '(' + A + ',' + B + ',1)=' + M + '$',
        etPas(3) + ' $' + am(fa, 1, p) + (menys ? '-' : '+') + am(fb, q, r) + '=\\dfrac{' + C * M + '}{' + M + '}$',
        etPas(4) + ' $' + coefx(fa) + sg(fa * p) + (menys ? termx(-fb * q) + sg(-fb * r) : termx(fb * q) + sg(fb * r)) + '=' + C * M + '$' + (menys ? ' <span class="ma-nota">' + T('(el − de davant canvia els dos signes del numerador)', '(the − in front changes both signs of the numerator)', '(el − de delante cambia los dos signos del numerador)') + '</span>' : ''),
        etPas(5) + ' $' + coefx(a) + sg(b) + '=' + C * M + '\\Rightarrow ' + coefx(a) + '=' + Bt + '\\Rightarrow x=' + frac(Bt, a) + '$'
      ];
      cur = { passos: passos }; vist = 0;
      enun.innerHTML = '<p>' + T('Resol al quadern i obre els passos:', 'Solve it in your notebook, then open the steps:', 'Resuélvela en el cuaderno y abre los pasos:') + '</p><div class="math-block">$$' + tex + '$$</div>';
      km(enun); pinta();
    }
    function seguent() { if (vist < cur.passos.length) vist++; pinta(); }
    function pinta() {
      out.innerHTML = cur.passos.slice(0, vist).map(function (p) { return '<p class="eq-pas">' + p + '</p>'; }).join('');
      bp.disabled = vist >= cur.passos.length; km(out);
    }
    nova();
  }

  // ─── 5. Problemes de geometria: el rectangle ─────────────────────────
  function appRectangle(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var d = lliscador(c, 'd (cm)', 0, 12, 1, 4, dib);
    var P = lliscador(c, 'P (cm)', 4, 60, 2, 40, dib);
    var svg = svgNou(box, '', '0 0 440 230');
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function dib() {
      var D = d.v, Pv = P.v, x = (Pv - 2 * D) / 4;
      var h = '<p>' + T('Ample $x$, llarg $x+' + D + '$:', 'Width $x$, length $x+' + D + '$:', 'Ancho $x$, largo $x+' + D + '$:') + '</p>';
      h += '<p class="ma-gran">$2x+2(x+' + D + ')=' + Pv + '\\Rightarrow 4x+' + 2 * D + '=' + Pv + '\\Rightarrow x=\\dfrac{' + (Pv - 2 * D) + '}{4}=' + gfmt(x) + '$</p>';
      buida(svg);
      if (x <= 0) {
        h += '<p>' + MA(T('L\'equació té solució, però el problema no: un costat no pot fer ', 'The equation has a solution, but the problem does not: a side cannot be ', 'La ecuación tiene solución, pero el problema no: un lado no puede medir ') + fmt(x) + ' cm.') + '</p>';
      } else {
        var esc = Math.min(380 / (x + D), 170 / x), W = (x + D) * esc, H = x * esc, X0 = (440 - W) / 2, Y0 = 15;
        sAdd(svg, 'rect', { x: X0, y: Y0, width: W, height: H, fill: '#e0e7ff', stroke: '#4f46e5', 'stroke-width': 2 });
        sAdd(svg, 'text', { x: X0 + W / 2, y: Y0 + H + 18, 'class': 'ch-txt ch-txt-on', 'text-anchor': 'middle' }, fmt(x + D) + ' cm');
        sAdd(svg, 'text', { x: X0 - 6, y: Y0 + H / 2 + 4, 'class': 'ch-txt ch-txt-on', 'text-anchor': 'end' }, fmt(x) + ' cm');
        h += '<p>' + T('El rectangle fa ', 'The rectangle is ', 'El rectángulo mide ') + fmt(x) + ' cm × ' + fmt(x + D) + ' cm' + (D === 0 ? T(': és un quadrat.', ': it is a square.', ': es un cuadrado.') : '.') + ' ' + T('Comprovació: ', 'Check: ', 'Comprobación: ') + '2 · ' + fmt(x) + ' + 2 · ' + fmt(x + D) + ' = ' + Pv + ' ✓</p>';
      }
      out.innerHTML = h; km(out);
    }
    function gfmt(v) { return fmt(v, 2).replace(',', '{,}').replace('−', '-'); }
    dib();
  }

  // ─── 6. Sistemes: dues rectes i un punt ──────────────────────────────
  function appRectes(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var e1 = el('div', { 'class': 'ma-ctls eq-fila' }); c.appendChild(e1);
    var e2 = el('div', { 'class': 'ma-ctls eq-fila' }); c.appendChild(e2);
    var a1 = lliscador(e1, 'a', -5, 5, 1, 1, dib), b1 = lliscador(e1, 'b', -5, 5, 1, 1, dib), c1 = lliscador(e1, 'c', -10, 10, 1, 4, dib);
    var a2 = lliscador(e2, "a'", -5, 5, 1, 1, dib), b2 = lliscador(e2, "b'", -5, 5, 1, -2, dib), c2 = lliscador(e2, "c'", -10, 10, 1, -2, dib);
    var e3 = el('div', { 'class': 'ma-ctls' }); box.appendChild(e3);
    var px = lliscador(e3, T('punt x', 'point x', 'punto x'), -6, 6, 1, 0, dib), py = lliscador(e3, T('punt y', 'point y', 'punto y'), -6, 6, 1, 4, dib);
    var svg = svgNou(box);
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function recta(Pl, a, b, cv, cls) { if (b !== 0) Pl.corba(function (x) { return (cv - a * x) / b; }, cls); else if (a !== 0) Pl.vertical(cv / a, cls); }
    function dib() {
      var A1 = a1.v, B1 = b1.v, C1 = c1.v, A2 = a2.v, B2 = b2.v, C2 = c2.v;
      var Pl = Pla(svg, { x0: -7, x1: 7, y0: -7, y1: 7 });
      recta(Pl, A1, B1, C1, 'ch-corba eq-r1'); recta(Pl, A2, B2, C2, 'ch-corba eq-r2');
      var det = A1 * B2 - A2 * B1, txt = '$' + sis(eqxy(A1, B1, C1), eqxy(A2, B2, C2)) + '$ ';
      if ((!A1 && !B1) || (!A2 && !B2)) txt += T('Cada equació ha de tenir alguna incògnita.', 'Each equation needs an unknown.', 'Cada ecuación tiene que tener alguna incógnita.');
      else if (det !== 0) {
        var x = (C1 * B2 - C2 * B1) / det, y = (A1 * C2 - A2 * C1) / det;
        Pl.punt(x, y, '(' + fmt(x) + ', ' + fmt(y) + ')', false, 'fe-punt-v');
        txt += T('Les rectes es tallen: <b>SCD</b>, una solució ', 'The lines cross: <b>one solution</b> ', 'Las rectas se cortan: <b>SCD</b>, una solución ') + '<b>x = ' + fmt(x) + ', y = ' + fmt(y) + '</b>.';
      } else if (A1 * C2 - A2 * C1 === 0 && B1 * C2 - B2 * C1 === 0) txt += T('És la mateixa recta: <b>SCI</b>, infinites solucions.', 'It is the same line: <b>infinitely many solutions</b>.', 'Es la misma recta: <b>SCI</b>, infinitas soluciones.');
      else txt += T('Rectes paral·leles: <b>SI</b>, cap solució.', 'Parallel lines: <b>no solution</b>.', 'Rectas paralelas: <b>SI</b>, ninguna solución.');
      var X = px.v, Y = py.v, ok1 = A1 * X + B1 * Y === C1, ok2 = A2 * X + B2 * Y === C2;
      Pl.punt(X, Y, '', false, ok1 && ok2 ? 'fe-punt-v' : 'eq-punt-prova');
      var si = '<span class="ma-bien">✓</span>', no = '<span class="ma-mal">✗</span>';
      txt += '<br>' + T('El punt ', 'The point ', 'El punto ') + '(' + fmt(X) + ', ' + fmt(Y) + '): ' + T('1a ', '1st ', '1.ª ') + (ok1 ? si : no) + ', ' + T('2a ', '2nd ', '2.ª ') + (ok2 ? si : no) + '. ' +
        (ok1 && ok2 ? BE(T('És solució del sistema.', 'It solves the system.', 'Es solución del sistema.')) : (ok1 || ok2 ? T('Només compleix una equació: és en una recta, però no a l\'altra.', 'It satisfies only one equation: it is on one line but not the other.', 'Solo cumple una ecuación: está en una recta, pero no en la otra.') : T('No és a cap recta.', 'It is on neither line.', 'No está en ninguna recta.')));
      out.innerHTML = '<p>' + txt + '</p>'; km(out);
    }
    dib();
  }

  // Un sistema aleatori amb solució entera (per a substitució): una incògnita amb coeficient ±1.
  function sistemaNou(amb1) {
    var x0 = rand(-5, 5), y0 = rand(-5, 5), a1, b1, a2, b2;
    do {
      a1 = amb1 ? 1 : randNo0(-5, 5); b1 = randNo0(-5, 5); a2 = randNo0(-5, 5); b2 = randNo0(-6, 6);
      if (amb1 && Math.random() < 0.5) { a1 = randNo0(-5, 5); b1 = [1, -1][rand(0, 1)]; }
    } while (a1 * b2 - a2 * b1 === 0);
    return { a1: a1, b1: b1, c1: a1 * x0 + b1 * y0, a2: a2, b2: b2, c2: a2 * x0 + b2 * y0, x0: x0, y0: y0 };
  }
  function provaXY(c2, s, out) {
    var ix = entrada(c2, 'x ='), iy = entrada(c2, 'y =');
    boto(c2, T('Comprova', 'Check', 'Comprueba'), function () {
      var X = llegeixNum(ix.value), Y = llegeixNum(iy.value), S = s();
      if (isNaN(X) || isNaN(Y)) { out.innerHTML = T('Escriu x i y.', 'Type x and y.', 'Escribe x e y.'); return; }
      var ok1 = Math.abs(S.a1 * X + S.b1 * Y - S.c1) < 1e-9, ok2 = Math.abs(S.a2 * X + S.b2 * Y - S.c2) < 1e-9;
      out.innerHTML = ok1 && ok2 ? BE(T('Correcte! Compleix les dues equacions.', 'Correct! It satisfies both equations.', '¡Correcto! Cumple las dos ecuaciones.')) : MA(T('No: ', 'No: ', 'No: ') + (ok1 ? T('compleix la 1a però no la 2a.', 'it satisfies the 1st but not the 2nd.', 'cumple la 1.ª pero no la 2.ª.') : ok2 ? T('compleix la 2a però no la 1a.', 'it satisfies the 2nd but not the 1st.', 'cumple la 2.ª pero no la 1.ª.') : T('no compleix cap equació.', 'it satisfies neither equation.', 'no cumple ninguna ecuación.')));
    });
    return function () { ix.value = ''; iy.value = ''; };
  }

  // ─── 7. Mètode de substitució ────────────────────────────────────────
  function appSubstitucio(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    boto(c, T('Un altre sistema', 'Another system', 'Otro sistema'), nova);
    var enun = el('div', { 'class': 'eq-enun' }); box.appendChild(enun);
    var c2 = el('div', { 'class': 'ma-ctls' }); box.appendChild(c2);
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    var S, buidaIn = provaXY(c2, function () { return S; }, out);
    boto(c2, T('Mostra ① a ④', 'Show ① to ④', 'Muestra ① a ④'), mostra);
    function nova() { S = sistemaNou(true); enun.innerHTML = '<div class="math-block">$$' + sis(eqxy(S.a1, S.b1, S.c1), eqxy(S.a2, S.b2, S.c2)) + '$$</div>'; km(enun); out.innerHTML = ''; buidaIn(); }
    function mostra() {
      var s = S, p = [];
      if (Math.abs(s.a1) === 1) { // aïllem la x de la primera: x = (c1 − b1 y)/a1
        var k = s.a1;
        var exs = k === 1 ? s.c1 + termx(-s.b1, 'y') : (-s.c1) + termx(s.b1, 'y');
        p.push(etM(1) + ' ' + T('De la 1a: ', 'From the 1st: ', 'De la 1.ª: ') + '$x=' + exs + '$');
        p.push(etM(2) + ' ' + T('A la 2a: ', 'Into the 2nd: ', 'En la 2.ª: ') + '$' + (s.a2 === 1 ? '' : s.a2 === -1 ? '-' : s.a2) + '(' + exs + ')' + termx(s.b2, 'y') + '=' + s.c2 + '$');
        var cy = s.b2 - s.a2 * k * s.b1, cn = s.a2 * k * s.c1;
        p.push(etM(3) + ' $' + cn + termx(cy, 'y') + '=' + s.c2 + '\\Rightarrow ' + coefx(cy, 'y') + '=' + (s.c2 - cn) + '\\Rightarrow y=' + s.y0 + '$');
        var cn0 = k === 1 ? s.c1 : -s.c1, cf = k === 1 ? -s.b1 : s.b1;
        p.push(etM(4) + ' $x=' + cn0 + (cf === 1 ? '+' : cf === -1 ? '-' : sg(cf) + '\\cdot') + par(s.y0) + '=' + s.x0 + '$');
      } else { // aïllem la y de la primera: y = (c1 − a1 x)/b1, b1 = ±1
        var kk = s.b1, eys = kk === 1 ? s.c1 + termx(-s.a1) : (-s.c1) + termx(s.a1);
        p.push(etM(1) + ' ' + T('De la 1a: ', 'From the 1st: ', 'De la 1.ª: ') + '$y=' + eys + '$');
        p.push(etM(2) + ' ' + T('A la 2a: ', 'Into the 2nd: ', 'En la 2.ª: ') + '$' + coefx(s.a2) + (s.b2 === 1 ? '+' : s.b2 === -1 ? '-' : sg(s.b2)) + '(' + eys + ')=' + s.c2 + '$');
        var cx = s.a2 - s.b2 * kk * s.a1, cn2 = s.b2 * kk * s.c1;
        p.push(etM(3) + ' $' + coefx(cx) + sg(cn2) + '=' + s.c2 + '\\Rightarrow ' + coefx(cx) + '=' + (s.c2 - cn2) + '\\Rightarrow x=' + s.x0 + '$');
        p.push(etM(4) + ' $y=' + s.y0 + '$');
      }
      out.innerHTML = p.map(function (t) { return '<p class="eq-pas">' + t + '</p>'; }).join('') + '<p>' + T('Solució: ', 'Solution: ', 'Solución: ') + '<b>x = ' + s.x0 + ', y = ' + s.y0 + '</b></p>'; km(out);
    }
    nova();
  }

  // ─── 8. Mètode d'igualació: la taula de les dues y ──────────────────
  function appIgualacio(box) {
    var SIS = [[-2, 8, 1, 2, '2x + y = 8', 'x − y = −2'], [3, -1, 1, 5, '3x − y = 1', '−x + y = 5'], [-1, 4, 2, -5, 'x + y = 4', '2x − y = 5'], [0.5, 1, -1, 7, 'x − 2y = −2', 'x + y = 7']];
    // [m1, n1, m2, n2]: y = m1 x + n1 i y = m2 x + n2
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var tria = seleccio(c, T('Sistema', 'System', 'Sistema'), SIS.map(function (s) { return s[4] + ' ; ' + s[5]; }), dib);
    var x = lliscador(c, 'x', -2, 8, 0.5, 0, dib);
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    var svg = svgNou(box);
    function ytex(m, n) { var mm = m === 0.5 ? '\\tfrac{1}{2}x' : coefx(m); return 'y=' + mm + (n ? sg(n) : ''); }
    function dib() {
      var s = SIS[+tria.value], X = x.v, y1 = s[0] * X + s[1], y2 = s[2] * X + s[3], ok = Math.abs(y1 - y2) < 1e-9;
      var xs = (s[3] - s[1]) / (s[0] - s[2]), ys = s[0] * xs + s[1];
      var h = '<p>' + etM(1) + ' $' + ytex(s[0], s[1]) + '\\qquad ' + ytex(s[2], s[3]) + '$</p>';
      h += '<table class="eq-taula"><tr><th>x</th><td>' + fmt(X) + '</td></tr><tr><th>' + T('y de la 1a', 'y from the 1st', 'y de la 1.ª') + '</th><td>' + fmt(y1) + '</td></tr><tr><th>' + T('y de la 2a', 'y from the 2nd', 'y de la 2.ª') + '</th><td>' + fmt(y2) + '</td></tr></table>';
      h += '<p>' + (ok ? BE(T('Les dues y coincideixen: la solució és ', 'Both values of y match: the solution is ', 'Las dos y coinciden: la solución es ') + 'x = ' + fmt(X) + ', y = ' + fmt(y1) + '.') : T('Encara no coincideixen: la diferència és ', 'They do not match yet: the difference is ', 'Todavía no coinciden: la diferencia es ') + fmt(Math.abs(y1 - y2)) + '.') + '</p>';
      if (ok) h += '<p class="ma-nota">' + etM(2) + ' ' + T('Igualant', 'Setting equal', 'Igualando') + ' $' + ytex(s[0], s[1]).slice(2) + '=' + ytex(s[2], s[3]).slice(2) + '$ ' + T('surt directament', 'gives it straight away', 'sale directamente') + ' $x=' + fmt(xs) + '$.</p>';
      out.innerHTML = h; km(out);
      var Pl = Pla(svg, { x0: -2, x1: 8, y0: -4, y1: 12, W: 420, H: 280, ly: 2 });
      Pl.corba(function (t) { return s[0] * t + s[1]; }, 'ch-corba eq-r1'); Pl.corba(function (t) { return s[2] * t + s[3]; }, 'ch-corba eq-r2');
      Pl.segment(X, -4, X, 12, 'fe-asim');
      Pl.punt(X, y1, '', false, 'eq-punt-prova'); Pl.punt(X, y2, '', false, 'eq-punt-prova');
      if (ok) Pl.punt(xs, ys, '(' + fmt(xs) + ', ' + fmt(ys) + ')', false, 'fe-punt-v');
    }
    dib();
  }

  // ─── 9. Mètode de reducció: multiplicadors ───────────────────────────
  function appReduccio(box) {
    var SIS = [[2, 3, 8, 3, -4, -5], [3, 2, 12, 5, -2, 4], [5, 3, 1, 2, 5, -11], [2, 1, 5, 3, 2, 8], [4, 3, 10, 4, -5, -6]];
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var tria = seleccio(c, T('Sistema', 'System', 'Sistema'), SIS.map(function (s) { return eqxy(s[0], s[1], s[2]).replace(/-/g, '−') + ' ; ' + eqxy(s[3], s[4], s[5]).replace(/-/g, '−'); }), function () { k1.set(1); k2.set(1); dib(); });
    var c2 = el('div', { 'class': 'ma-ctls' }); box.appendChild(c2);
    var k1 = lliscador(c2, T('1a per', '1st times', '1.ª por'), -6, 6, 1, 1, dib, true), k2 = lliscador(c2, T('2a per', '2nd times', '2.ª por'), -6, 6, 1, 1, dib, true);
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function dib() {
      var s = SIS[+tria.value], m = k1.v, n = k2.v;
      var A = m * s[0] + n * s[3], B = m * s[1] + n * s[4], C = m * s[2] + n * s[5];
      var h = '<p>$' + sis(eqxy(m * s[0], m * s[1], m * s[2]), eqxy(n * s[3], n * s[4], n * s[5])) + '$</p>';
      h += '<p>' + etM(2) + ' ' + T('Sumant:', 'Adding:', 'Sumando:') + ' $' + eqxy(A, B, C) + '$</p>';
      var det = s[0] * s[4] - s[3] * s[1], x0 = (s[2] * s[4] - s[5] * s[1]) / det, y0 = (s[0] * s[5] - s[3] * s[2]) / det;
      if (A === 0 && B !== 0) h += '<p>' + BE(T('La x ha desaparegut!', 'x has gone!', '¡La x ha desaparecido!')) + ' ' + etM(3) + ' $y=\\dfrac{' + C + '}{' + B + '}=' + fmt(y0) + '$. ' + etM(4) + ' ' + T('Substituint a la 1a, ', 'Substituting into the 1st, ', 'Sustituyendo en la 1.ª, ') + '$x=' + fmt(x0) + '$.</p>';
      else if (B === 0 && A !== 0) h += '<p>' + BE(T('La y ha desaparegut!', 'y has gone!', '¡La y ha desaparecido!')) + ' ' + etM(3) + ' $x=\\dfrac{' + C + '}{' + A + '}=' + fmt(x0) + '$. ' + etM(4) + ' ' + T('Substituint a la 1a, ', 'Substituting into the 1st, ', 'Sustituyendo en la 1.ª, ') + '$y=' + fmt(y0) + '$.</p>';
      else h += '<p class="ma-nota">' + T('Encara hi ha x i y. Busca multiplicadors que facin oposats els coeficients d\'una incògnita: ', 'There are still x and y. Look for multipliers that make one unknown\'s coefficients opposite: ', 'Todavía hay x e y. Busca multiplicadores que hagan opuestos los coeficientes de una incógnita: ') + T('de la x són ', 'for x they are ', 'de la x son ') + s[0] + T(' i ', ' and ', ' y ') + s[3] + T('; de la y, ', '; for y, ', '; de la y, ') + s[1] + T(' i ', ' and ', ' y ') + s[4] + '.</p>';
      out.innerHTML = h; km(out);
    }
    dib();
  }

  // ─── 10. Problemes amb sistemes: gallines i conills ──────────────────
  function appGranja(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var caps = lliscador(c, T('Caps', 'Heads', 'Cabezas'), 5, 40, 1, 30, nou);
    var potes = lliscador(c, T('Potes', 'Legs', 'Patas'), 10, 160, 2, 80, nou);
    var c2 = el('div', { 'class': 'ma-ctls' }); box.appendChild(c2);
    var conills = lliscador(c2, T('Conills (prova)', 'Rabbits (guess)', 'Conejos (prueba)'), 0, 30, 1, 0, dib);
    var svg = svgNou(box, '', '0 0 440 120');
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function nou() { var inp = conills; inp.set(Math.min(inp.v, caps.v)); dib(); }
    function dib() {
      var Cp = caps.v, Pt = potes.v, cn = Math.min(conills.v, Cp), g = Cp - cn, tot = 2 * g + 4 * cn;
      buida(svg);
      var n = Cp, cols = Math.min(n, 20), r = Math.min(9, 200 / cols / 1.2);
      for (var i = 0; i < n; i++) {
        var cx = 20 + (i % 20) * 20.5, cy = 25 + Math.floor(i / 20) * 34, es = i < cn;
        sAdd(svg, 'circle', { cx: cx, cy: cy, r: 8, fill: es ? '#e5e7eb' : '#fef3c7', stroke: es ? '#475569' : '#92400e' });
        sAdd(svg, 'text', { x: cx, y: cy + 4, 'class': 'ch-txt', 'text-anchor': 'middle' }, es ? 'C' : 'G');
      }
      var h = '<p>' + T('Amb ', 'With ', 'Con ') + cn + T(' conills i ', ' rabbits and ', ' conejos y ') + g + T(' gallines hi ha ', ' hens there are ', ' gallinas hay ') + '$2\\cdot' + g + '+4\\cdot' + cn + '=' + tot + '$ ' + T('potes', 'legs', 'patas') + '. ' +
        (tot === Pt ? BE(T('Quadra!', 'It matches!', '¡Cuadra!')) : (tot < Pt ? T('En falten ', 'Short by ', 'Faltan ') + (Pt - tot) + T(': posa més conills.', ': add more rabbits.', ': pon más conejos.') : T('En sobren ', 'Too many by ', 'Sobran ') + (tot - Pt) + T(': treu conills.', ': remove rabbits.', ': quita conejos.'))) + '</p>';
      // El sistema: g + c = Cp; 2g + 4c = Pt  →  c = (Pt − 2 Cp)/2
      var cS = (Pt - 2 * Cp) / 2, gS = Cp - cS;
      h += '<p>' + T('Amb el sistema', 'With the system', 'Con el sistema') + ' $' + sis('g+c=' + Cp, '2g+4c=' + Pt) + '$: ';
      if (cS >= 0 && gS >= 0 && cS === Math.round(cS)) h += T('la 1a per $-2$ i sumant, $2c=' + (Pt - 2 * Cp) + '$, ', 'the 1st times $-2$ and adding, $2c=' + (Pt - 2 * Cp) + '$, ', 'la 1.ª por $-2$ y sumando, $2c=' + (Pt - 2 * Cp) + '$, ') + '<b>' + cS + T(' conills i ', ' rabbits and ', ' conejos y ') + gS + T(' gallines', ' hens', ' gallinas') + '</b>.</p>';
      else h += MA(T('surt ', 'you get ', 'sale ') + 'c = ' + fmt(cS) + T(': no és possible. Amb aquests caps i potes no hi ha cap granja.', ': impossible. No farm has these heads and legs.', ': no es posible. Con estas cabezas y patas no hay ninguna granja.')) + '</p>';
      out.innerHTML = h; km(out);
    }
    dib();
  }

  var APPS = { balanca: appBalanca, transposa: appTransposa, parentesis: appParentesis, denominadors: appDenominadors, rectangle: appRectangle,
    rectes: appRectes, substitucio: appSubstitucio, igualacio: appIgualacio, reduccio: appReduccio, granja: appGranja };
  function inicia() {
    document.querySelectorAll('.mini-app[data-app]').forEach(function (box) {
      var f = APPS[box.getAttribute('data-app')];
      try { if (f) f(box); } catch (e) { box.textContent = T('No s\'ha pogut carregar la mini-app.', 'The mini-app could not be loaded.', 'No se ha podido cargar la mini-app.'); }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', inicia); else inicia();
})();
