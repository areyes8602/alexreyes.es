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
  // ─── Funcions (2n ESO): utilitats ─────────────────────────────────────
  var NS2 = 'http://www.w3.org/2000/svg';
  function svgNou(box, cls) { var s = document.createElementNS(NS2, 'svg'); s.setAttribute('class', 'ma-svg ' + (cls || '')); box.appendChild(s); return s; }
  var BE = function (t) { return '<span class="ma-bien">' + t + '</span>'; };
  var MA = function (t) { return '<span class="ma-mal">' + t + '</span>'; };
  function entrada(pare, nom, w) {
    var l = el('label', { 'class': 'ma-ctl' }); l.appendChild(el('span', { 'class': 'ma-lab' }, nom));
    var i = el('input', { type: 'text', 'class': 'ma-in', size: w || 5, inputmode: 'decimal', 'aria-label': nom }); l.appendChild(i); pare.appendChild(l); return i;
  }
  function llegeixNum(t) {
    t = String(t).replace(/\s/g, '').replace('−', '-').replace(',', '.');
    var m = t.match(/^(-?\d+(?:\.\d+)?)(?:\/(-?\d+))?$/);
    if (!m) return NaN;
    return m[2] ? parseFloat(m[1]) / parseInt(m[2], 10) : parseFloat(m[1]);
  }
  // Un nombre com a fracció si en té una de petita (−3/2), si no amb decimals.
  function ft(v) {
    for (var d = 1; d <= 12; d++) { var n = v * d; if (Math.abs(n - Math.round(n)) < 1e-9) return qtex(Q(Math.round(n), d)); }
    return fmt(v);
  }
  function fq(v) { return ft(v).replace('\\tfrac', '\\frac'); }
  // L'expressió y = mx + n en LaTeX, amb m i n decimals qualssevol.
  function recta(m, n) {
    var s = '';
    if (Math.abs(m) > 1e-9) s = (Math.abs(m - 1) < 1e-9 ? '' : (Math.abs(m + 1) < 1e-9 ? '-' : fq(m))) + 'x';
    if (Math.abs(n) > 1e-9) s += s ? (n > 0 ? '+' : '-') + fq(Math.abs(n)) : fq(n);
    return 'y=' + (s || '0');
  }
  // On és un clic dins d'un Pla (coordenades del pla).
  function aPla(svg, ev, o) {
    var r = svg.getBoundingClientRect(), W = o.W || 400, H = o.H || 300, p = 18;
    var px = (ev.clientX - r.left) / r.width * W, py = (ev.clientY - r.top) / r.height * H;
    return { x: o.x0 + (px - p) / (W - 2 * p) * (o.x1 - o.x0), y: o.y0 + (H - p - py) / (H - 2 * p) * (o.y1 - o.y0) };
  }
  function quadrant(a, b) {
    if (a === 0 && b === 0) return T('és l\'origen', 'it is the origin', 'es el origen');
    if (b === 0) return T('és sobre l\'eix X', 'it lies on the x-axis', 'está sobre el eje X');
    if (a === 0) return T('és sobre l\'eix Y', 'it lies on the y-axis', 'está sobre el eje Y');
    return T('és al quadrant ', 'it is in quadrant ', 'está en el cuadrante ') + (a > 0 ? (b > 0 ? 'I' : 'IV') : (b > 0 ? 'II' : 'III'));
  }
  function pt(a, b) { return '(' + fmt(a) + ', ' + fmt(b) + ')'; }
  function arrossega(svg, cb) {
    var on = false;
    svg.addEventListener('pointerdown', function (e) { on = true; try { svg.setPointerCapture(e.pointerId); } catch (_) {} cb(e, true); e.preventDefault(); });
    svg.addEventListener('pointermove', function (e) { if (on) cb(e, false); });
    svg.addEventListener('pointerup', function () { on = false; });
    svg.addEventListener('pointercancel', function () { on = false; });
    svg.style.touchAction = 'none';
  }

  // ─── 1. Situa el punt ────────────────────────────────────────────────
  function appCoordenades(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var enun = el('p', { 'class': 'ma-out' }); box.appendChild(enun);
    var svg = svgNou(box, 'fu-clic');
    var out = el('p', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    var O = { x0: -6, x1: 6, y0: -6, y1: 6, W: 360, H: 360 }, A, B, fets = 0, bons = 0;
    function nou() {
      A = rand(-5, 5); B = rand(-5, 5);
      if (Math.random() < 0.25) { if (Math.random() < 0.5) A = 0; else B = 0; }
      enun.innerHTML = T('Fes clic al punt ', 'Click on the point ', 'Haz clic en el punto ') + '<b>P' + pt(A, B) + '</b>.';
      out.innerHTML = ''; dib(null);
    }
    function dib(q) {
      var P = Pla(svg, O);
      ['I', 'II', 'III', 'IV'].forEach(function (n, i) { var s = [[3.5, 3.5], [-3.5, 3.5], [-3.5, -3.5], [3.5, -3.5]][i]; P.text(P.sx(s[0]), P.sy(s[1]), n, 'fu-q'); });
      if (q) {
        var ok = q.x === A && q.y === B;
        P.punt(q.x, q.y, pt(q.x, q.y), false, ok ? 'fe-punt-v' : 'eq-punt-prova');
        if (!ok) P.punt(A, B, 'P', true);
      }
    }
    svg.addEventListener('click', function (e) {
      var r = aPla(svg, e, O), q = { x: Math.round(r.x), y: Math.round(r.y) };
      if (Math.abs(q.x) > 6 || Math.abs(q.y) > 6) return;
      dib(q); fets++;
      if (q.x === A && q.y === B) { bons++; out.innerHTML = BE(T('Molt bé! ', 'Well done! ', '¡Muy bien! ')) + 'P' + pt(A, B) + ' ' + quadrant(A, B) + '.'; }
      else out.innerHTML = MA(T('Has marcat ', 'You marked ', 'Has marcado ') + pt(q.x, q.y) + '.') + ' ' + T('Recorda: primer la x (horitzontal) i després la y (vertical). El punt bo és el cercle buit.', 'Remember: x (horizontal) first, then y (vertical). The right point is the empty circle.', 'Recuerda: primero la x (horizontal) y después la y (vertical). El punto bueno es el círculo vacío.');
      out.innerHTML += ' <span class="ma-nota">' + bons + '/' + fets + '</span>';
    });
    boto(c, T('Un altre punt', 'Another point', 'Otro punto'), nou);
    nou();
  }

  // ─── 2. La prova de la vertical ──────────────────────────────────────
  function appVertical(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var REL = [
      { n: 'y = x/2 + 1', f: function (x) { return x / 2 + 1; }, ys: function (x) { return [x / 2 + 1]; } },
      { n: 'y = x²/2 − 2', f: function (x) { return x * x / 2 - 2; }, ys: function (x) { return [x * x / 2 - 2]; } },
      { n: 'y = |x| − 1', f: function (x) { return Math.abs(x) - 1; }, ys: function (x) { return [Math.abs(x) - 1]; } },
      { n: T('circumferència x² + y² = 9', 'circle x² + y² = 9', 'circunferencia x² + y² = 9'), cami: function () { var p = []; for (var t = 0; t <= 6.3; t += 0.05) p.push([3 * Math.cos(t), 3 * Math.sin(t)]); return p; }, ys: function (x) { if (Math.abs(x) > 3) return []; var y = Math.sqrt(9 - x * x); return y < 1e-9 ? [0] : [y, -y]; } },
      { n: T('paràbola ajaguda x = y²/2 − 2', 'sideways parabola x = y²/2 − 2', 'parábola tumbada x = y²/2 − 2'), cami: function () { var p = []; for (var t = -4; t <= 4.001; t += 0.05) p.push([t * t / 2 - 2, t]); return p; }, ys: function (x) { if (x < -2) return []; var y = Math.sqrt(2 * (x + 2)); return y < 1e-9 ? [0] : [y, -y]; } },
      { n: T('recta vertical x = 2', 'vertical line x = 2', 'recta vertical x = 2'), cami: function () { return [[2, -5], [2, 5]]; }, ys: function (x) { return Math.abs(x - 2) < 1e-9 ? null : []; } }
    ];
    var NOF = [false, false, false, true, true, true];
    var s = seleccio(c, T('Corba', 'Curve', 'Curva'), REL.map(function (r) { return r.n; }), dib);
    var x0 = lliscador(c, 'x', -4.5, 4.5, 0.5, 1, dib);
    var svg = svgNou(box);
    var out = el('p', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function dib() {
      var r = REL[+s.value], x = x0.v, P = Pla(svg, { x0: -5, x1: 5, y0: -5, y1: 5 });
      if (r.f) P.corba(r.f); else P.cami(r.cami());
      P.vertical(x, 'fe-vert');
      var ys = r.ys(x), h;
      if (ys === null) { h = T('La vertical x = 2 coincideix amb la corba: a x = 2 li tocarien <b>infinites</b> y.', 'The vertical line x = 2 is the curve itself: x = 2 would have <b>infinitely many</b> values of y.', 'La vertical x = 2 coincide con la curva: a x = 2 le tocarían <b>infinitas</b> y.'); }
      else {
        ys.forEach(function (y) { P.punt(x, y, '(' + fmt(x) + ', ' + fmt(y) + ')'); });
        h = T('La vertical x = ', 'The vertical line x = ', 'La vertical x = ') + fmt(x) + T(' talla la corba en <b>', ' cuts the curve at <b>', ' corta la curva en <b>') + ys.length + '</b> ' + T(ys.length === 1 ? 'punt' : 'punts', ys.length === 1 ? 'point' : 'points', ys.length === 1 ? 'punto' : 'puntos') + '. ';
      }
      h += NOF[+s.value] ? (ys === null || ys.length > 1 ? MA(T('Aquesta x té més d\'una y: no és una funció.', 'This x has more than one y: not a function.', 'Esta x tiene más de una y: no es una función.')) : T('Mou la x: busca una vertical que la talli més d\'un cop.', 'Move x: find a vertical line that cuts it more than once.', 'Mueve la x: busca una vertical que la corte más de una vez.'))
        : BE(T('Cap vertical la talla dos cops: és una funció.', 'No vertical line cuts it twice: it is a function.', 'Ninguna vertical la corta dos veces: es una función.'));
      out.innerHTML = h;
    }
    dib();
  }

  // ─── 3. Les quatre formes alhora (l'arròs) ────────────────────────────
  function appFormes(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var p = lliscador(c, T('preu del kg (€)', 'price per kg (€)', 'precio del kg (€)'), 0.5, 3, 0.1, 0.8, dib);
    var k = lliscador(c, T('quilos x', 'kilos x', 'kilos x'), 0, 8, 0.5, 3, dib);
    var e = entrada(c, T('euros per a l\'antiimatge', 'euros for the pre-image', 'euros para la antiimagen'), 5); e.value = '2';
    e.addEventListener('input', dib);
    var enun = el('p', { 'class': 'ma-out' }); box.appendChild(enun);
    var dos = el('div', { 'class': 'fe-row' }); box.appendChild(dos);
    var tb = el('div'); dos.appendChild(tb);
    var fg = el('div'); dos.appendChild(fg); var svg = svgNou(fg);
    var out = el('p', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function eur(v) { return fmt(v) + ' €'; }
    function dib() {
      var P0 = p.v, X = k.v;
      enun.innerHTML = '<b>' + T('Enunciat', 'In words', 'Enunciado') + '</b>: ' + T('el quilo d\'arròs val ', 'a kilo of rice costs ', 'el kilo de arroz vale ') + eur(P0) + '. <b>' + T('Expressió', 'Expression', 'Expresión') + '</b>: $y=' + (EN ? fmt(P0).replace(',', '.') : fmt(P0).replace(',', '{,}')) + '\\cdot x$';
      var files = [0, 1, 2, 3, 4, 5];
      tb.innerHTML = '<table class="eq-taula fu-tv"><thead><tr><th>x (kg)</th><th>y (€)</th></tr></thead><tbody>' +
        files.map(function (t) { return '<tr' + (t === X ? ' class="on"' : '') + '><td>' + fmt(t) + '</td><td>' + fmt(P0 * t) + '</td></tr>'; }).join('') + '</tbody></table>';
      var P = Pla(svg, { x0: 0, x1: 8, y0: 0, y1: 24, W: 320, H: 260, ty: 2, ly: 4 });
      P.corba(function (t) { return P0 * t; }, 'ch-corba', 0, 8);
      files.forEach(function (t) { P.punt(t, P0 * t, ''); });
      P.punt(X, P0 * X, '(' + fmt(X) + ', ' + fmt(P0 * X) + ')', false, 'fe-punt-v');
      var Y = llegeixNum(e.value), h = T('<b>Imatge</b>: ', '<b>Image</b>: ', '<b>Imagen</b>: ') + 'f(' + fmt(X) + ') = ' + fmt(P0) + '·' + fmt(X) + ' = <b>' + eur(P0 * X) + '</b>. ';
      if (isFinite(Y)) h += T('<b>Antiimatge</b> de ', '<b>Pre-image</b> of ', '<b>Antiimagen</b> de ') + eur(Y) + ': ' + fmt(P0) + '·x = ' + fmt(Y) + ' ⇒ x = ' + fmt(Y) + ' : ' + fmt(P0) + ' = <b>' + fmt(Y / P0) + ' kg</b>.';
      out.innerHTML = h; km(enun);
    }
    dib();
  }

  // ─── 4. La taula de valors ───────────────────────────────────────────
  function appTaula(box) {
    var EX = [
      { t: 'y=2x-1', a: Q(2), b: 0 - 1, d: 1 }, { t: 'y=-3x+2', a: Q(-3), b: 2, d: 1 }, { t: 'y=\\frac32x+1', a: Q(3, 2), b: 1, d: 2 },
      { t: 'y=-\\frac13x+2', a: Q(-1, 3), b: 2, d: 3 }, { t: 'y=\\frac{2}{5}x-1', a: Q(2, 5), b: -1, d: 5 }, { t: 'y=x^2', q: true, d: 1 }
    ];
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var s = seleccio(c, T('Expressió', 'Expression', 'Expresión'), ['y = 2x − 1', 'y = −3x + 2', 'y = 3/2·x + 1', 'y = −1/3·x + 2', 'y = 2/5·x − 1', 'y = x²'], function () { posa(false); });
    var xs = el('div', { 'class': 'ma-ctls' }); box.appendChild(xs);
    var inps = [];
    for (var i = 0; i < 5; i++) { var inp = entrada(xs, 'x' + (i + 1), 3); inp.addEventListener('input', dib); inps.push(inp); }
    boto(c, T('x de −2 a 2', 'x from −2 to 2', 'x de −2 a 2'), function () { posa(false); });
    boto(c, T('x múltiples del denominador', 'x multiples of the denominator', 'x múltiplos del denominador'), function () { posa(true); });
    var dos = el('div', { 'class': 'fe-row' }); box.appendChild(dos);
    var tb = el('div'); dos.appendChild(tb); var fg = el('div'); dos.appendChild(fg); var svg = svgNou(fg);
    var out = el('p', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function posa(mult) { var d = mult ? EX[+s.value].d : 1; inps.forEach(function (inp, i) { inp.value = String((i - 2) * d); }); dib(); }
    function dib() {
      var E = EX[+s.value], files = [], dolents = 0;
      inps.forEach(function (inp) {
        var x = llegeixNum(inp.value); if (!isFinite(x) || Math.round(x) !== x) return;
        var y, calc;
        if (E.q) { y = Q(x * x); calc = (x < 0 ? '(' + x + ')' : x) + '^2=' + qtex(y); }
        else {
          var ax = qm(E.a, Q(x)); y = qs(ax, Q(E.b));
          calc = (E.a.d === 1 ? E.a.n : qtex(E.a).replace('\\tfrac', '\\frac')) + '\\cdot' + (x < 0 ? '(' + x + ')' : x) + (E.b ? (E.b > 0 ? '+' : '') + E.b : '') + '=' + qtex(y).replace('\\tfrac', '\\frac');
        }
        if (y.d !== 1) dolents++;
        files.push({ x: x, y: y.n / y.d, c: calc.replace(/-/g, '-'), ok: y.d === 1 });
      });
      tb.innerHTML = '<table class="eq-taula fu-tv"><thead><tr><th>$x$</th><th>$' + E.t + '$</th></tr></thead><tbody>' +
        files.map(function (f) { return '<tr><td>$' + f.x + '$</td><td>$' + f.c + '$</td></tr>'; }).join('') + '</tbody></table>';
      var P = Pla(svg, { x0: -6, x1: 6, y0: -6, y1: 10, W: 300, H: 360 });
      P.corba(E.q ? function (x) { return x * x; } : function (x) { return E.a.n / E.a.d * x + E.b; }, 'ch-corba fe-dash');
      files.forEach(function (f) { P.punt(f.x, f.y, '', false, f.ok ? 'fe-punt-v' : 'eq-punt-prova'); });
      out.innerHTML = dolents ? MA(dolents + T(' punts no tenen la y entera (en vermell): costen de situar. Prova les x múltiples del denominador.', ' points have a non-whole y (in red): they are hard to plot. Try x as multiples of the denominator.', ' puntos no tienen la y entera (en rojo): cuestan de situar. Prueba las x múltiplos del denominador.'))
        : BE(T('Tots els punts surten enters: ja pots dibuixar la gràfica.', 'All the points are whole numbers: you can draw the graph.', 'Todos los puntos salen enteros: ya puedes dibujar la gráfica.'));
      km(tb);
    }
    posa(false);
  }

  // ─── 5. Recórrer una gràfica de context ──────────────────────────────
  function appInterpreta(box) {
    var M = T('G F M A M J J A S O N D', 'J F M A M J J A S O N D', 'E F M A M J J A S O N D').split(' ');
    var MN = T('gener febrer març abril maig juny juliol agost setembre octubre novembre desembre', 'January February March April May June July August September October November December', 'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre').split(' ');
    var G = [
      { n: T('L\'embassament (hm³)', 'The reservoir (hm³)', 'El embalse (hm³)'), y: [70, 78, 90, 104, 112, 100, 82, 66, 55, 55, 68, 80], u: ' hm³', et: function (i) { return MN[i]; }, y0: 40, y1: 120, ty: 10 },
      { n: T('L\'excursió (km de casa)', 'The hike (km from home)', 'La excursión (km de casa)'), y: [0, 4, 4, 10, 10, 0, 0], u: ' km', et: function (i) { return i + ' h'; }, y0: 0, y1: 12, ty: 2 },
      { n: T('La temperatura d\'un dia (°C)', 'The temperature on one day (°C)', 'La temperatura de un día (°C)'), y: [6, 4, 3, 7, 13, 17, 18, 14, 9], u: ' °C', et: function (i) { return (3 * i) + ' h'; }, y0: 0, y1: 20, ty: 2 }
    ];
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var s = seleccio(c, T('Gràfica', 'Graph', 'Gráfica'), G.map(function (g) { return g.n; }), function () { x.set(0); dib(); });
    var x = lliscador(c, T('posició', 'position', 'posición'), 0, 11, 1, 0, dib);
    var svg = svgNou(box);
    var out = el('p', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    var inp = c.querySelectorAll('input[type=range]')[0];
    function dib() {
      var g = G[+s.value], n = g.y.length; inp.max = n - 1;
      var i = Math.min(x.v, n - 1), P = Pla(svg, { x0: -0.5, x1: n - 0.5, y0: g.y0, y1: g.y1, W: 420, H: 260, ty: g.ty, ly: g.ty * 2, lx: 100 });
      for (var k = 0; k < n; k++) P.text(P.sx(k), P.sy(g.y0) + 12, +s.value === 0 ? M[k] : g.et(k));
      for (k = 0; k < n - 1; k++) {
        var cl = g.y[k + 1] > g.y[k] ? 'fu-up' : (g.y[k + 1] < g.y[k] ? 'fu-down' : 'fu-flat');
        if (k === i || k === i - 1 && i === n - 1) P.segment(k, g.y[k], k + 1, g.y[k + 1], 'fu-tram ' + cl);
      }
      P.cami(g.y.map(function (v, k) { return [k, v]; }), 'ch-corba fu-r');
      var mx = Math.max.apply(null, g.y), mn = Math.min.apply(null, g.y);
      g.y.forEach(function (v, k) { P.punt(k, v, '', false, v === mx ? 'fe-punt-v' : (v === mn ? 'eq-punt-prova' : 'fe-punt')); });
      var h = '<b>' + g.et(i) + '</b>: ' + fmt(g.y[i]) + g.u + '. ';
      if (i < n - 1) {
        var d = g.y[i + 1] - g.y[i];
        h += T('D\'aquí a ', 'From here to ', 'De aquí a ') + g.et(i + 1) + ': ' + (d > 0 ? BE(T('creix', 'increasing', 'crece') + ' (+' + fmt(d) + ')') : (d < 0 ? MA(T('decreix', 'decreasing', 'decrece') + ' (' + fmt(d) + ')') : '<b>' + T('constant', 'constant', 'constante') + '</b>')) + '. ';
      }
      if (g.y[i] === mx) h += T('És el <b>màxim</b>.', 'This is the <b>maximum</b>.', 'Es el <b>máximo</b>.');
      else if (g.y[i] === mn) h += T('És el <b>mínim</b>.', 'This is the <b>minimum</b>.', 'Es el <b>mínimo</b>.');
      out.innerHTML = h;
    }
    dib();
  }

  // ─── 6. La lineal per un punt ────────────────────────────────────────
  function appLineal(box) {
    var O = { x0: -6, x1: 6, y0: -6, y1: 6, W: 340, H: 340 }, X = 3, Y = 2;
    var svg = svgNou(box, 'fu-clic');
    var dos = el('div', { 'class': 'fe-row' }); box.appendChild(dos);
    var tb = el('div'); dos.appendChild(tb);
    var out = el('p', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    arrossega(svg, function (e) { var r = aPla(svg, e, O), a = Math.round(r.x), b = Math.round(r.y); if (a === 0 || Math.abs(a) > 6 || Math.abs(b) > 6) return; X = a; Y = b; dib(); });
    function dib() {
      var m = Y / X, P = Pla(svg, O);
      P.corba(function (x) { return m * x; });
      P.punt(0, 0, 'O', false, 'fe-punt-v');
      P.punt(X, Y, 'P' + pt(X, Y), false, 'eq-punt-prova');
      tb.innerHTML = '<table class="eq-taula fu-tv"><thead><tr><th>$x$</th><th>$y$</th><th>$\\frac yx$</th></tr></thead><tbody>' + [1, 2, 3, X].map(function (t, i) {
        return '<tr' + (i === 3 ? ' class="on"' : '') + '><td>$' + t + '$</td><td>$' + fq(m * t) + '$</td><td>$' + fq(m) + '$</td></tr>'; }).join('') + '</tbody></table>';
      out.innerHTML = '$y=m\\cdot x$; P' + pt(X, Y) + ': $' + Y + '=m\\cdot' + (X < 0 ? '(' + X + ')' : X) + '\\Rightarrow m=\\dfrac{' + Y + '}{' + X + '}=' + fq(m) + '$. ' + T('La funció és ', 'The function is ', 'La función es ') + '$' + recta(m, 0) + '$: ' +
        (m > 0 ? BE(T('creix', 'increasing', 'crece')) : (m < 0 ? MA(T('decreix', 'decreasing', 'decrece')) : T('és constant (l\'eix X)', 'constant (the x-axis)', 'es constante (el eje X)'))) + '. ' + T('A la taula, y/x sempre val el mateix: proporcionalitat directa.', 'In the table, y/x is always the same: direct proportion.', 'En la tabla, y/x siempre vale lo mismo: proporcionalidad directa.');
      km(tb); km(out);
    }
    dib();
  }

  // ─── 7. La recta per dos punts ───────────────────────────────────────
  function appDospunts(box) {
    var O = { x0: -6, x1: 6, y0: -8, y1: 8, W: 340, H: 400 }, A = { x: -1, y: 2 }, B = { x: 2, y: 8 }, act = null;
    var svg = svgNou(box, 'fu-clic');
    var tb = el('div'); box.appendChild(tb);
    var out = el('p', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    arrossega(svg, function (e, inici) {
      var r = aPla(svg, e, O), q = { x: Math.round(r.x), y: Math.round(r.y) };
      if (Math.abs(q.x) > 6 || Math.abs(q.y) > 8) return;
      if (inici) { var da = Math.hypot(r.x - A.x, r.y - A.y), db = Math.hypot(r.x - B.x, r.y - B.y); act = da <= db ? A : B; }
      if (act) { act.x = q.x; act.y = q.y; dib(); }
    });
    function n_(v) { return v < 0 ? '(' + v + ')' : v; }
    function dib() {
      var P = Pla(svg, O), dx = B.x - A.x, dy = B.y - A.y;
      P.segment(A.x, A.y, B.x, A.y, 'fu-delta'); P.segment(B.x, A.y, B.x, B.y, 'fu-delta');
      if (dx) { var m = dy / dx, n = A.y - m * A.x; P.corba(function (x) { return m * x + n; }); }
      else P.vertical(A.x, 'ch-corba');
      P.text(P.sx((A.x + B.x) / 2), P.sy(A.y) + (dy >= 0 ? 14 : -6), 'Δx = ' + fmt(dx), 'ch-txt fu-dt');
      P.text(P.sx(B.x) + 6, P.sy((A.y + B.y) / 2), 'Δy = ' + fmt(dy), 'ch-txt fu-dt', 'start');
      P.punt(A.x, A.y, 'A' + pt(A.x, A.y)); P.punt(B.x, B.y, 'B' + pt(B.x, B.y));
      var s = function (v) { return (v > 0 ? '+' : v < 0 ? '−' : '') + Math.abs(v); };
      tb.innerHTML = '<table class="eq-taula fu-tv"><thead><tr><th></th><th>x</th><th>y</th><th></th></tr></thead><tbody><tr><td rowspan="2" class="fu-dx">' + s(dx) + ' ⤵</td><td>' + fmt(A.x) + '</td><td>' + fmt(A.y) + '</td><td rowspan="2" class="fu-dx">⤵ ' + s(dy) + '</td></tr><tr><td>' + fmt(B.x) + '</td><td>' + fmt(B.y) + '</td></tr></tbody></table>';
      if (!dx) { out.innerHTML = MA(T('Δx = 0: els dos punts són a la mateixa vertical. Aquesta recta no és una funció.', 'Δx = 0: both points are on the same vertical line. That line is not a function.', 'Δx = 0: los dos puntos están en la misma vertical. Esa recta no es una función.')); return; }
      var m2 = dy / dx, n2 = A.y - m2 * A.x;
      out.innerHTML = '① $m=\\dfrac{\\Delta y}{\\Delta x}=\\dfrac{' + dy + '}{' + dx + '}=' + fq(m2) + '$. &nbsp; ② $y=' + (m2 ? fq(m2) + 'x' : '') + '+n$; A: $' + A.y + '=' + fq(m2) + '\\cdot' + n_(A.x) + '+n\\Rightarrow n=' + fq(n2) + '$. &nbsp; <b>$' + recta(m2, n2) + '$</b>';
      km(out);
    }
    dib();
  }

  // ─── 8. Afí, lineal o constant ───────────────────────────────────────
  function appClassifica(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var m = lliscador(c, 'm', -3, 3, 0.5, 1, dib), n = lliscador(c, 'n', -4, 4, 0.5, 2, dib);
    var svg = svgNou(box);
    var out = el('p', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function dib() {
      var M = m.v, N = n.v, P = Pla(svg, { x0: -6, x1: 6, y0: -6, y1: 6, W: 340, H: 340 });
      P.corba(function (x) { return M * x + N; }, 'ch-corba fu-b');
      P.punt(0, N, '(0, ' + fmt(N) + ')', false, 'fe-punt-v');
      var tipus = M === 0 ? T('<b>constant</b>: recta horitzontal', '<b>constant</b>: a horizontal line', '<b>constante</b>: recta horizontal') : (N === 0 ? T('<b>lineal</b>: passa per (0, 0)', '<b>linear</b>: through (0, 0)', '<b>lineal</b>: pasa por (0, 0)') : T('<b>afí</b>: passa per (0, n)', '<b>affine</b>: through (0, n)', '<b>afín</b>: pasa por (0, n)'));
      var mono = M > 0 ? BE(T('creix ↗', 'increasing ↗', 'crece ↗')) : (M < 0 ? MA(T('decreix ↘', 'decreasing ↘', 'decrece ↘')) : T('ni creix ni decreix →', 'neither increasing nor decreasing →', 'ni crece ni decrece →'));
      out.innerHTML = '$' + recta(M, N) + '$: ' + T('funció ', '', 'función ') + tipus + T(' ', ' function, ', ' ') + '; ' + mono + '.';
      km(out);
    }
    dib();
  }

  // ─── 9. Els punts de tall ────────────────────────────────────────────
  function appTalls(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var enun = el('p', { 'class': 'ma-out' }); box.appendChild(enun);
    var c2 = el('div', { 'class': 'ma-ctls' }); box.appendChild(c2);
    var ix = entrada(c2, T('talla l\'eix X a x =', 'cuts the x-axis at x =', 'corta el eje X en x ='), 5), iy = entrada(c2, T('talla l\'eix Y a y =', 'cuts the y-axis at y =', 'corta el eje Y en y ='), 5);
    var svg = svgNou(box);
    var out = el('p', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    var M, N, R, vist = false;
    function nou() {
      var MS = [-3, -2, -1, 1, 2, 3, 0.5, -0.5, 1.5]; M = MS[rand(0, MS.length - 1)];
      R = rand(-4, 4) / (Math.random() < 0.3 ? 2 : 1); N = -M * R; if (Math.abs(N) > 6) { nou(); return; }
      ix.value = ''; iy.value = ''; vist = false; out.innerHTML = '';
      enun.innerHTML = T('Troba els punts de tall de ', 'Find the intercepts of ', 'Halla los puntos de corte de ') + '$' + recta(M, N) + '$.'; km(enun); dib();
    }
    function dib() {
      var P = Pla(svg, { x0: -6, x1: 6, y0: -6, y1: 6, W: 320, H: 320 });
      if (vist) { P.corba(function (x) { return M * x + N; }); P.punt(R, 0, '(' + fmt(R) + ', 0)', false, 'fe-punt-v'); P.punt(0, N, '(0, ' + fmt(N) + ')', false, 'fe-punt-v'); }
    }
    function comprova() {
      var a = llegeixNum(ix.value), b = llegeixNum(iy.value), okx = Math.abs(a - R) < 1e-6, oky = Math.abs(b - N) < 1e-6;
      vist = true; dib();
      out.innerHTML = T('Eix X ($y=0$): ', 'x-axis ($y=0$): ', 'Eje X ($y=0$): ') + '$0=' + recta(M, N).slice(2) + '\\Rightarrow x=' + fq(R) + '$ ' + (okx ? BE('✓') : MA('✗')) + '. ' +
        T('Eix Y ($x=0$): ', 'y-axis ($x=0$): ', 'Eje Y ($x=0$): ') + '$y=' + fq(N) + '$ ' + (oky ? BE('✓') : MA('✗')) + '.';
      km(out);
    }
    boto(c2, T('Comprova', 'Check', 'Comprueba'), comprova);
    boto(c, T('Una altra recta', 'Another line', 'Otra recta'), nou);
    nou();
  }

  // ─── 10. Dues rectes ─────────────────────────────────────────────────
  function appDues(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var m1 = lliscador(c, 'm₁', -3, 3, 0.5, 2, dib), n1 = lliscador(c, 'n₁', -4, 4, 1, -1, dib);
    var m2 = lliscador(c, 'm₂', -3, 3, 0.5, -1, dib), n2 = lliscador(c, 'n₂', -4, 4, 1, 4, dib);
    var svg = svgNou(box);
    var out = el('p', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function dib() {
      var a = m1.v, b = n1.v, cc = m2.v, d = n2.v, P = Pla(svg, { x0: -6, x1: 6, y0: -6, y1: 6, W: 340, H: 340 });
      P.corba(function (x) { return a * x + b; }, 'ch-corba fu-r'); P.corba(function (x) { return cc * x + d; }, 'ch-corba fu-b');
      var h = '$r:\\ ' + recta(a, b) + '$, &nbsp; $s:\\ ' + recta(cc, d) + '$. ';
      if (a === cc) h += b === d ? T('Són la <b>mateixa recta</b>.', 'They are the <b>same line</b>.', 'Son la <b>misma recta</b>.') : T('Mateix pendent: són <b>paral·leles</b> i no es tallen.', 'Same slope: they are <b>parallel</b> and never cross.', 'Misma pendiente: son <b>paralelas</b> y no se cortan.');
      else {
        var x = (d - b) / (a - cc), y = a * x + b;
        P.punt(x, y, '(' + fmt(x) + ', ' + fmt(y) + ')', false, 'fe-punt-v');
        h += T('Igualem: ', 'Set equal: ', 'Igualamos: ') + '$' + recta(a, b).slice(2) + '=' + recta(cc, d).slice(2) + '\\Rightarrow x=' + fq(x) + '$, $y=' + fq(y) + '$. ' + T('Punt de tall ', 'Crossing point ', 'Punto de corte ') + '<b>$\\left(' + fq(x) + ',' + fq(y) + '\\right)$</b>.';
      }
      out.innerHTML = h; km(out);
    }
    dib();
  }

  // ─── 11. Les dues tarifes ────────────────────────────────────────────
  function appTarifes(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var fa = lliscador(c, T('A: fix (€)', 'A: fixed (€)', 'A: fijo (€)'), 0, 30, 1, 10, dib), pa = lliscador(c, T('A: €/kWh', 'A: €/kWh', 'A: €/kWh'), 0.05, 0.6, 0.05, 0.2, dib);
    var fb = lliscador(c, T('B: fix (€)', 'B: fixed (€)', 'B: fijo (€)'), 0, 30, 1, 0, dib), pb = lliscador(c, T('B: €/kWh', 'B: €/kWh', 'B: €/kWh'), 0.05, 0.6, 0.05, 0.4, dib);
    var x = lliscador(c, T('consum (kWh)', 'usage (kWh)', 'consumo (kWh)'), 0, 150, 5, 30, dib);
    var svg = svgNou(box);
    var out = el('p', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function dib() {
      var A = fa.v, a = pa.v, B = fb.v, b = pb.v, X = x.v, P = Pla(svg, { x0: 0, x1: 150, y0: 0, y1: 80, W: 420, H: 280, tx: 10, ty: 10, lx: 30, ly: 20 });
      P.corba(function (t) { return a * t + A; }, 'ch-corba fu-r', 0, 150); P.corba(function (t) { return b * t + B; }, 'ch-corba fu-b', 0, 150);
      P.vertical(X, 'fe-asim');
      P.punt(X, a * X + A, 'A', false, 'eq-punt-prova'); P.punt(X, b * X + B, 'B', false, 'fe-punt');
      var yA = a * X + A, yB = b * X + B;
      var h = '$y_A=' + recta(a, A).slice(2) + '$, $y_B=' + recta(b, B).slice(2) + '$. ' + T('Amb ', 'With ', 'Con ') + fmt(X) + ' kWh: A ' + fmt(yA) + ' €, B ' + fmt(yB) + ' €: ' +
        (Math.abs(yA - yB) < 1e-9 ? T('costen igual.', 'they cost the same.', 'cuestan lo mismo.') : '<b>' + (yA < yB ? 'A' : 'B') + '</b> ' + T('és més barata (', 'is cheaper (', 'es más barata (') + fmt(Math.abs(yA - yB)) + T(' € menys).', ' € less).', ' € menos).'));
      if (Math.abs(a - b) > 1e-9) {
        var xc = (B - A) / (a - b);
        if (xc > 0) { P.punt(xc, a * xc + A, '', false, 'fe-punt-v'); h += ' ' + T('Les rectes es tallen a ', 'The lines cross at ', 'Las rectas se cortan en ') + fmt(xc, 1) + ' kWh (' + fmt(a * xc + A) + ' €): ' + T('a partir d\'aquí canvia quina convé.', 'beyond that, the cheaper one swaps.', 'a partir de aquí cambia cuál conviene.'); }
        else h += ' ' + T('No es tallen amb consum positiu: sempre convé la mateixa.', 'They do not cross for positive usage: the same one is always cheaper.', 'No se cortan con consumo positivo: siempre conviene la misma.');
      }
      out.innerHTML = h; km(out);
    }
    dib();
  }

  var APPS = { coordenades: appCoordenades, vertical: appVertical, formes: appFormes, taula: appTaula, interpreta: appInterpreta, lineal: appLineal,
    dospunts: appDospunts, classifica: appClassifica, talls: appTalls, dues: appDues, tarifes: appTarifes };
  function inicia() {
    document.querySelectorAll('.mini-app[data-app]').forEach(function (box) {
      var f = APPS[box.getAttribute('data-app')];
      try { if (f) f(box); } catch (e) { box.textContent = T('No s\'ha pogut carregar la mini-app.', 'The mini-app could not be loaded.', 'No se ha podido cargar la mini-app.'); if (window.console) console.error(e); }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', inicia); else inicia();
})();
