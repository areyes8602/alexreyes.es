/* Mini-apps de la teoria d'una unitat de 1r BTL CCSS (capçalera comuna, la mateixa que a 2n ESO).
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
  // ─── Funcions elementals II (1r BTL CCSS): utilitats ─────────────────────
  var NS2 = 'http://www.w3.org/2000/svg';
  function svgNou(box, cls) { var s = document.createElementNS(NS2, 'svg'); s.setAttribute('class', 'ma-svg ' + (cls || '')); box.appendChild(s); return s; }
  var BE = function (t) { return '<span class="ma-bien">' + t + '</span>'; };
  var MA = function (t) { return '<span class="ma-mal">' + t + '</span>'; };
  function sortida(box) { var o = el('p', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(o); return o; }
  function ctls(box) { var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c); return c; }
  // Un nombre en LaTeX amb coma decimal (o punt en anglès).
  function nt(v, d) { return fmt(v, d === undefined ? 2 : d).replace('−', '-').replace(',', '{,}'); }
  function casella(pare, nom, cb, marcat) {
    var l = el('label', { 'class': 'ma-ctl' });
    var i = el('input', { type: 'checkbox' }); if (marcat) i.checked = true;
    l.appendChild(i); l.appendChild(el('span', { 'class': 'ma-lab' }, ' ' + nom)); pare.appendChild(l);
    i.addEventListener('change', cb); return i;
  }
  // Les bases que es poden triar, amb el seu LaTeX.
  var BASES = [{ v: 2, t: '2' }, { v: 3, t: '3' }, { v: Math.E, t: 'e' }, { v: 10, t: '10' }, { v: 0.5, t: '\\tfrac12' }, { v: 1 / 3, t: '\\tfrac13' }];

  // ─── 1. La base de l'exponencial ─────────────────────────────────────────
  function appBase(box) {
    var c = ctls(box);
    var a = lliscador(c, 'a', 0.1, 4, 0.1, 2, dib);
    var svg = svgNou(box);
    var tau = el('div', { 'class': 'fe-row' }); box.appendChild(tau);
    var out = sortida(box);
    function dib() {
      var A = Math.round(a.v * 10) / 10;
      var P = Pla(svg, { x0: -4, x1: 4, y0: -1, y1: 8, W: 400, H: 330 });
      P.corba(function (x) { return Math.pow(2, x); }, 'ch-corba f2-g');
      P.corba(function (x) { return Math.pow(A, x); }, 'ch-corba');
      P.punt(0, 1, '(0, 1)', false, 'fe-punt-v', true);
      if (A <= 8) P.punt(1, A, '(1, ' + fmt(A, 1) + ')');
      var files = '';
      [-2, -1, 0, 1, 2].forEach(function (x) { files += '<tr><td>$' + x + '$</td><td>$' + nt(Math.pow(A, x), 3) + '$</td></tr>'; });
      tau.innerHTML = '<table class="eq-taula"><thead><tr><th>$x$</th><th>$' + nt(A, 1) + '^x$</th></tr></thead><tbody>' + files + '</tbody></table>';
      var h;
      if (Math.abs(A - 1) < 1e-9) h = T('Amb $a=1$, $1^x=1$ sempre: és una recta horitzontal, una funció constant. Per això la base no pot ser $1$.', 'With $a=1$, $1^x=1$ always: it is a horizontal line, a constant function. That is why the base cannot be $1$.', 'Con $a=1$, $1^x=1$ siempre: es una recta horizontal, una función constante. Por eso la base no puede ser $1$.');
      else h = '$f(x)=' + nt(A, 1) + '^x$: ' + T('domini $\\mathbb{R}$, recorregut $(0,+\\infty)$, ', 'domain $\\mathbb{R}$, range $(0,+\\infty)$, ', 'dominio $\\mathbb{R}$, recorrido $(0,+\\infty)$, ') +
        '<b>' + (A > 1 ? T('creix', 'increasing', 'crece') : T('decreix', 'decreasing', 'decrece')) + '</b>, ' + T('talla l\'eix Y a (0, 1) i s\'acosta a $y=0$. En gris, $2^x$.', 'meets the y-axis at (0, 1) and approaches $y=0$. In grey, $2^x$.', 'corta el eje Y en (0, 1) y se acerca a $y=0$. En gris, $2^x$.');
      out.innerHTML = h; km(out); km(tau);
    }
    dib();
  }

  // ─── 2. Transformacions: k·a^(p(x−c))+d ─────────────────────────────────
  function appDesplaca(box) {
    var c = ctls(box);
    var sb = seleccio(c, T('base a', 'base a', 'base a'), BASES.map(function (b) { return b.t.replace('\\tfrac12', '1/2').replace('\\tfrac13', '1/3'); }), dib);
    var k = lliscador(c, 'k', -3, 3, 0.5, 1, dib, true), p = lliscador(c, 'p', -2, 2, 0.5, 1, dib, true);
    var cc = lliscador(c, 'c', -4, 4, 1, 0, dib), d = lliscador(c, 'd', -4, 4, 1, 0, dib);
    var svg = svgNou(box);
    var out = sortida(box);
    function dib() {
      var B = BASES[+sb.value], K = k.v, Pp = p.v, C = cc.v, D = d.v;
      var f = function (x) { return K * Math.pow(B.v, Pp * (x - C)) + D; };
      var P = Pla(svg, { x0: -6, x1: 6, y0: -6, y1: 8, W: 400, H: 360 });
      P.corba(function (x) { return Math.pow(B.v, x); }, 'ch-corba f2-g');
      P.horitzontal(D, 'fe-asim');
      P.corba(f, 'ch-corba');
      P.punt(C, K + D, '(' + fmt(C) + ', ' + fmt(K + D) + ')');
      var ex = (Pp === 1 ? '' : (Pp === -1 ? '-' : nt(Pp, 1))) + (C === 0 ? 'x' : (Pp === 1 ? 'x' + sg(-C) : '(x' + sg(-C) + ')'));
      var tex = (K === 1 ? '' : (K === -1 ? '-' : nt(K, 1) + '\\cdot ')) + B.t + '^{' + ex + '}' + (D === 0 ? '' : sg(D));
      var base = Math.pow(B.v, Pp), creix = (K > 0) === (base > 1);
      out.innerHTML = '$f(x)=' + tex + '$. ' + T('Asímptota', 'Asymptote', 'Asíntota') + ' $y=' + D + '$; ' + T('recorregut', 'range', 'recorrido') + ' $' + (K > 0 ? '(' + D + ',+\\infty)' : '(-\\infty,' + D + ')') + '$; <b>' +
        (creix ? T('creix', 'increasing', 'crece') : T('decreix', 'decreasing', 'decrece')) + '</b>. ' + T('El punt (0, 1) va a ', 'The point (0, 1) goes to ', 'El punto (0, 1) va a ') + '(' + fmt(C) + ', ' + fmt(K + D) + ').';
      km(out);
    }
    dib();
  }

  // ─── 3. Interès compost i simple ────────────────────────────────────────
  function appInteres(box) {
    var c = ctls(box);
    var C0 = lliscador(c, T('capital (€)', 'capital (€)', 'capital (€)'), 1000, 10000, 500, 1000, dib);
    var r = lliscador(c, T('interès (%)', 'rate (%)', 'interés (%)'), 0.5, 10, 0.5, 5, dib);
    var n = lliscador(c, T('anys', 'years', 'años'), 1, 40, 1, 20, dib);
    var svg = svgNou(box);
    var out = sortida(box);
    function dib() {
      var c0 = C0.v, R = r.v / 100, N = n.v;
      var comp = function (t) { return c0 * Math.pow(1 + R, t); }, simp = function (t) { return c0 * (1 + R * t); };
      var ymax = comp(N) * 1.1, ty = Math.pow(10, Math.floor(Math.log10(ymax / 4)));
      var tx = N > 20 ? 5 : (N > 8 ? 2 : 1);
      var P = Pla(svg, { x0: 0, x1: N, y0: 0, y1: ymax, W: 420, H: 280, tx: tx, ty: ty * (ymax / ty > 12 ? 2 : 1) });
      P.corba(simp, 'ch-corba f2-b', 0, N); P.corba(comp, 'ch-corba', 0, N);
      P.punt(N, comp(N), '', false); P.punt(N, simp(N), '', false, 'fe-punt-v');
      var td = Math.log(2) / Math.log(1 + R), ts = 1 / R;
      out.innerHTML = T('Al cap de ', 'After ', 'Al cabo de ') + N + T(' anys: compost (rosa) ', ' years: compound (pink) ', ' años: compuesto (rosa) ') + '<b>' + fmt(comp(N)) + ' €</b>, ' +
        T('simple (blau) ', 'simple (blue) ', 'simple (azul) ') + '<b>' + fmt(simp(N)) + ' €</b>. ' +
        T('Es duplica en ', 'It doubles in ', 'Se duplica en ') + fmt(td, 1) + T(' anys amb el compost i en ', ' years with compound interest and in ', ' años con el compuesto y en ') + fmt(ts, 1) + T(' amb el simple (regla del 72: ', ' with simple (rule of 72: ', ' con el simple (regla del 72: ') + fmt(72 / r.v, 1) + ').';
    }
    dib();
  }

  // ─── 4. Endevina el logaritme ────────────────────────────────────────────
  function appLogaritme(box) {
    var enun = el('p', { 'class': 'ma-gran' }); box.appendChild(enun);
    var c = ctls(box);
    var inp = el('input', { type: 'text', 'class': 'ma-in', inputmode: 'decimal', 'aria-label': T('exponent', 'exponent', 'exponente') }); c.appendChild(inp);
    var bC = boto(c, T('Comprova', 'Check', 'Comprueba'), comprova), bN = boto(c, T('Un altre', 'Another one', 'Otro'), nou);
    var out = sortida(box);
    var a, x, N, fets = 0, bons = 0;
    function nou() {
      var bases = [2, 3, 4, 5, 10];
      a = bases[rand(0, 4)];
      x = rand(-3, 4); if (a === 10 && x > 3) x = 3; if (a >= 4 && x > 3) x = rand(-2, 3);
      if (a === 4 && Math.random() < 0.3) x = 0.5;
      N = Math.pow(a, x);
      var nTex = x >= 0 ? (x === 0.5 ? '2' : String(N)) : '\\tfrac{1}{' + Math.pow(a, -x) + '}';
      enun.innerHTML = '$' + (a === 10 ? '\\log' : '\\log_{' + a + '}') + nTex + '=\\ ?$';
      inp.value = ''; out.innerHTML = T('Escriu l\'exponent (pot ser negatiu o una fracció, com 1/2).', 'Type the exponent (it can be negative or a fraction, like 1/2).', 'Escribe el exponente (puede ser negativo o una fracción, como 1/2).'); km(enun);
    }
    function llegeix(t) {
      t = String(t).replace(/\s/g, '').replace('−', '-').replace(',', '.');
      var m = t.match(/^(-?\d+(?:\.\d+)?)(?:\/(\d+))?$/); if (!m) return NaN;
      return m[2] ? parseFloat(m[1]) / parseInt(m[2], 10) : parseFloat(m[1]);
    }
    function comprova() {
      var v = llegeix(inp.value); if (isNaN(v)) { out.innerHTML = MA(T('No és un nombre.', 'That is not a number.', 'No es un número.')); return; }
      fets++;
      var xt = x === 0.5 ? '\\tfrac12' : String(x);
      if (Math.abs(v - x) < 1e-9) { bons++; out.innerHTML = BE(T('Molt bé! ', 'Well done! ', '¡Muy bien! ')) + '$' + a + '^{' + xt + '}=' + (x < 0 ? '\\tfrac{1}{' + Math.pow(a, -x) + '}' : (x === 0.5 ? '2' : N)) + '$.'; }
      else out.innerHTML = MA(T('No: ', 'No: ', 'No: ')) + '$' + a + '^{' + nt(v, 3) + '}\\approx' + nt(Math.pow(a, v), 3) + '$. ' + T('La resposta és ', 'The answer is ', 'La respuesta es ') + '$' + xt + '$.';
      out.innerHTML += ' <span class="ma-nota">' + bons + '/' + fets + '</span>'; km(out);
    }
    inp.addEventListener('keydown', function (e) { if (e.key === 'Enter') comprova(); });
    nou();
  }

  // ─── 5. La funció logarítmica desplaçada ─────────────────────────────────
  function appLogfuncio(box) {
    var c = ctls(box);
    var opc = [BASES[0], BASES[3], BASES[2], BASES[4]];
    var sb = seleccio(c, T('base a', 'base a', 'base a'), opc.map(function (b) { return b.t.replace('\\tfrac12', '1/2'); }), dib);
    var cc = lliscador(c, 'c', -4, 4, 1, 0, dib), d = lliscador(c, 'd', -3, 3, 1, 0, dib);
    var ex = casella(c, T('exponencial i y = x', 'exponential and y = x', 'exponencial e y = x'), dib);
    var svg = svgNou(box);
    var out = sortida(box);
    function dib() {
      var B = opc[+sb.value], C = cc.v, D = d.v, la = Math.log(B.v);
      var P = Pla(svg, { x0: -6, x1: 8, y0: -5, y1: 7, W: 420, H: 360 });
      if (ex.checked) {
        P.corba(function (x) { return x; }, 'ch-corba f2-g');
        P.corba(function (x) { return Math.pow(B.v, x - D) + C; }, 'ch-corba f2-b');
      }
      P.vertical(C, 'fe-asim');
      P.corba(function (x) { return x > C ? Math.log(x - C) / la + D : NaN; }, 'ch-corba', C + 1e-4, 8);
      P.punt(C + 1, D, '(' + fmt(C + 1) + ', ' + fmt(D) + ')');
      var tex = (B.v === 10 ? '\\log' : (B.v === Math.E ? '\\ln' : '\\log_{' + B.t + '}')) + (C === 0 ? ' x' : '(x' + sg(-C) + ')') + (D === 0 ? '' : sg(D));
      out.innerHTML = '$f(x)=' + tex + '$. ' + T('Domini', 'Domain', 'Dominio') + ' $(' + C + ',+\\infty)$, ' + T('asímptota vertical', 'vertical asymptote', 'asíntota vertical') + ' $x=' + C + '$, <b>' +
        (B.v > 1 ? T('creix', 'increasing', 'crece') : T('decreix', 'decreasing', 'decrece')) + '</b>. ' +
        (ex.checked ? T('En blau, la seva inversa (una exponencial): simètriques respecte de $y=x$.', 'In blue, its inverse (an exponential): symmetric in $y=x$.', 'En azul, su inversa (una exponencial): simétricas respecto de $y=x$.') : '');
      km(out);
    }
    dib();
  }

  // ─── 6. El mirall de la inversa ──────────────────────────────────────────
  function appMirall(box) {
    var F = [
      { n: 'f(x)=0{,}5x-1', f: function (x) { return 0.5 * x - 1; }, a: -6, b: 6, inv: 'f^{-1}(x)=2x+2' },
      { n: 'f(x)=x^2,\\ x\\ge0', f: function (x) { return x * x; }, a: 0, b: 2.6, inv: 'f^{-1}(x)=\\sqrt{x}' },
      { n: 'f(x)=x^2', f: function (x) { return x * x; }, a: -2.6, b: 2.6, inv: null },
      { n: 'f(x)=2^x', f: function (x) { return Math.pow(2, x); }, a: -6, b: 2.8, inv: 'f^{-1}(x)=\\log_2 x' },
      { n: 'f(x)=\\sqrt{x+2}', f: function (x) { return Math.sqrt(x + 2); }, a: -2, b: 6, inv: 'f^{-1}(x)=x^2-2,\\ x\\ge0' }
    ];
    var c = ctls(box);
    var s = seleccio(c, T('funció', 'function', 'función'), ['0,5x − 1', 'x², x ≥ 0', T('x² (tota)', 'x² (all of it)', 'x² (entera)'), '2^x', '√(x + 2)'], function () { posa(); dib(); });
    var t = lliscador(c, T('x de P', 'x of P', 'x de P'), -6, 6, 0.1, 1, dib);
    var svg = svgNou(box);
    var out = sortida(box);
    function posa() { var q = F[+s.value]; t.set(Math.min(Math.max(1, q.a), q.b)); }
    function dib() {
      var q = F[+s.value], x = Math.min(Math.max(t.v, q.a), q.b), y = q.f(x);
      var P = Pla(svg, { x0: -6, x1: 7, y0: -6, y1: 7, W: 380, H: 380 });
      P.corba(function (u) { return u; }, 'ch-corba f2-g');
      P.corba(q.f, 'ch-corba', q.a, q.b);
      var pts = []; for (var i = 0; i <= 200; i++) { var u = q.a + (q.b - q.a) * i / 200, v = q.f(u); if (isFinite(v) && v < 9) pts.push([v, u]); }
      if (pts.length > 1) P.cami(pts, 'ch-corba f2-b');
      P.segment(x, y, y, x, 'f2-mirall');
      P.punt(x, y, 'P(' + fmt(x, 1) + ', ' + fmt(y, 1) + ')');
      P.punt(y, x, "P'(" + fmt(y, 1) + ', ' + fmt(x, 1) + ')', false, 'fe-punt-v', true);
      out.innerHTML = '$' + q.n + '$ ' + T('(rosa) i la reflectida (blau). ', '(pink) and its reflection (blue). ', '(rosa) y la reflejada (azul). ') +
        (q.inv ? '$' + q.inv + '$.' : MA(T('La reflectida no és una funció: hi ha $x$ amb dues imatges. Cal quedar-se amb $x\\ge0$.', 'The reflection is not a function: some $x$ have two images. Keep only $x\\ge0$.', 'La reflejada no es una función: hay $x$ con dos imágenes. Hay que quedarse con $x\\ge0$.')));
      km(out);
    }
    dib();
  }

  // ─── 7. Les màquines de la composició ───────────────────────────────────
  function par(u) { return u === 'x' ? 'x' : '\\left(' + u + '\\right)'; }
  var FS = [
    { t: 'x+1', f: function (x) { return x + 1; }, s: function (u) { return u + '+1'; } },
    { t: '2x', f: function (x) { return 2 * x; }, s: function (u) { return '2' + par(u); } },
    { t: 'x^2', f: function (x) { return x * x; }, s: function (u) { return par(u) + '^2'; } },
    { t: '2^x', f: function (x) { return Math.pow(2, x); }, s: function (u) { return '2^{' + u + '}'; } },
    { t: '\\log_2 x', f: function (x) { return x > 0 ? Math.log(x) / Math.LN2 : NaN; }, s: function (u) { return '\\log_2' + par(u); } },
    { t: '\\sqrt{x}', f: function (x) { return x >= 0 ? Math.sqrt(x) : NaN; }, s: function (u) { return '\\sqrt{' + u + '}'; } },
    { t: '\\dfrac1x', f: function (x) { return x !== 0 ? 1 / x : NaN; }, s: function (u) { return '\\dfrac{1}{' + u + '}'; } }
  ];
  function appMaquines(box) {
    var noms = ['x + 1', '2x', 'x²', '2^x', 'log₂ x', '√x', '1/x'];
    var c = ctls(box);
    var sf = seleccio(c, 'f(x) =', noms, dib), sgf = seleccio(c, 'g(x) =', noms, dib);
    sgf.value = 2;
    var x = lliscador(c, 'x', -3, 5, 1, 2, dib);
    var o1 = el('div'); box.appendChild(o1);
    var out = sortida(box);
    function v(t) { return isFinite(t) ? '$' + nt(t, 3) + '$' : T('no existeix', 'undefined', 'no existe'); }
    function cad(A, Ba, X, nA, nB) {
      var y1 = A.f(X), y2 = isFinite(y1) ? Ba.f(y1) : NaN;
      return '<div class="mq-fila"><span class="mq-val">$' + X + '$</span> → <span class="mq-box">' + nA + '</span> → <span class="mq-val">' + v(y1) + '</span> → <span class="mq-box mq-g">' + nB + '</span> → <span class="mq-val">' + v(y2) + '</span></div>';
    }
    function dib() {
      var F = FS[+sf.value], G = FS[+sgf.value], X = x.v;
      o1.innerHTML = '<p>$(g\\circ f)(' + X + ')$: ' + T('primer', 'first', 'primero') + ' $f$, ' + T('després', 'then', 'después') + ' $g$</p>' + cad(F, G, X, 'f', 'g') +
        '<p>$(f\\circ g)(' + X + ')$: ' + T('primer', 'first', 'primero') + ' $g$, ' + T('després', 'then', 'después') + ' $f$</p>' + cad(G, F, X, 'g', 'f');
      out.innerHTML = '$f(x)=' + F.t + '$, $g(x)=' + G.t + '$. $(g\\circ f)(x)=' + G.s(F.t) + '$; $(f\\circ g)(x)=' + F.s(G.t) + '$.';
      km(o1); km(out);
    }
    dib();
  }

  // ─── 8. Funcions a trossos ──────────────────────────────────────────────
  function appTrossos(box) {
    var D = [
      { n: T('la de la definició', 'the one in the definition', 'la de la definición'), o: { x0: -4, x1: 6, y0: -2, y1: 10 },
        tr: [{ a: -4, b: 1, f: function (x) { return x + 2; }, t: 'x+2', c: 'x<1', ta: false, tb: false },
             { a: 1, b: 3, f: function (x) { return x * x; }, t: 'x^2', c: '1\\le x\\le3', ta: true, tb: true },
             { a: 3, b: 6, f: function () { return 5; }, t: '5', c: 'x>3', ta: false, tb: false }] },
      { n: '|2x − 4| + 2', o: { x0: -2, x1: 6, y0: -1, y1: 10 },
        tr: [{ a: -2, b: 2, f: function (x) { return -2 * x + 6; }, t: '-2x+6', c: 'x<2', ta: false, tb: false },
             { a: 2, b: 6, f: function (x) { return 2 * x - 2; }, t: '2x-2', c: 'x\\ge2', ta: true, tb: false }] },
      { n: T('la factura de l\'aigua', 'the water bill', 'la factura del agua'), o: { x0: 0, x1: 30, y0: 0, y1: 40, tx: 5, ty: 5, ly: 10 },
        tr: [{ a: 0, b: 10, f: function (x) { return 0.8 * x; }, t: '0{,}8x', c: '0\\le x\\le10', ta: true, tb: true },
             { a: 10, b: 20, f: function (x) { return 8 + 1.2 * (x - 10); }, t: '8+1{,}2(x-10)', c: '10<x\\le20', ta: false, tb: true },
             { a: 20, b: 30, f: function (x) { return 20 + 2 * (x - 20); }, t: '20+2(x-20)', c: 'x>20', ta: false, tb: false }] }
    ];
    var c = ctls(box);
    var s = seleccio(c, T('funció', 'function', 'función'), D.map(function (q) { return q.n; }), function () { var q = D[+s.value]; x.set(q.o.x0 + (q.o.x1 - q.o.x0) * 0.3); dib(); });
    var x = lliscador(c, 'x', -4, 30, 0.5, 0, dib);
    var svg = svgNou(box);
    var out = sortida(box);
    function quin(q, X) {
      for (var i = 0; i < q.tr.length; i++) {
        var r = q.tr[i], dins = (X > r.a || (r.ta && X === r.a) || (i === 0 && X === r.a && r.a === q.o.x0)) && (X < r.b || (r.tb && X === r.b) || (i === q.tr.length - 1 && X <= r.b));
        if (dins) return i;
      }
      return -1;
    }
    function dib() {
      var q = D[+s.value], X = Math.min(Math.max(x.v, q.o.x0), q.o.x1);
      var o = { x0: q.o.x0, x1: q.o.x1, y0: q.o.y0, y1: q.o.y1, W: 400, H: 320, tx: q.o.tx, ty: q.o.ty, ly: q.o.ly };
      var P = Pla(svg, o), k = quin(q, X);
      q.tr.forEach(function (r, i) {
        P.corba(r.f, i === k ? 'ch-corba f2-on' : 'ch-corba f2-g', r.a, r.b);
        if (r.a > q.o.x0) P.punt(r.a, r.f(r.a), '', !r.ta, r.ta ? 'fe-punt' : null);
        if (r.b < q.o.x1) P.punt(r.b, r.f(r.b), '', !r.tb, r.tb ? 'fe-punt' : null);
      });
      if (k >= 0) {
        var r = q.tr[k], y = r.f(X);
        P.vertical(X, 'fe-seg'); P.punt(X, y, '(' + fmt(X, 1) + ', ' + fmt(y, 2) + ')', false, 'fe-punt-v');
        out.innerHTML = '$x=' + nt(X, 1) + '$ ' + T('és al tros', 'is in the piece', 'está en el trozo') + ' $' + r.c + '$: $f(' + nt(X, 1) + ')=' + r.t.replace(/x/g, '(' + nt(X, 1) + ')').replace('((', '(').replace('))', ')') + '=' + nt(y, 2) + '$.';
      } else out.innerHTML = T('Aquesta $x$ no és al domini.', 'This $x$ is not in the domain.', 'Esta $x$ no está en el dominio.');
      km(out);
    }
    dib();
  }

  // ─── 9. Temps de duplicació ─────────────────────────────────────────────
  function appDuplica(box) {
    var c = ctls(box);
    var r = lliscador(c, T('variació anual (%)', 'yearly change (%)', 'variación anual (%)'), -25, 25, 0.5, 5, dib, true);
    var svg = svgNou(box);
    var out = sortida(box);
    function dib() {
      var R = r.v / 100, puja = R > 0, obj = puja ? 2 : 0.5;
      var t = Math.log(obj) / Math.log(1 + R), X1 = Math.max(10, Math.ceil(t * 1.6 / 5) * 5);
      var P = Pla(svg, { x0: 0, x1: X1, y0: 0, y1: puja ? 3.2 : 1.2, W: 420, H: 260, tx: X1 > 40 ? 10 : 5, ty: puja ? 0.5 : 0.25, lx: X1 > 40 ? 20 : (X1 > 20 ? 10 : 5) });
      P.horitzontal(obj, 'fe-asim');
      P.corba(function (u) { return Math.pow(1 + R, u); }, 'ch-corba', 0, X1);
      P.punt(t, obj, '', false, 'fe-punt-v');
      out.innerHTML = '$C(t)=C_0\\cdot' + nt(1 + R, 3) + '^t$. ' + (puja ? T('Es duplica', 'It doubles', 'Se duplica') : T('Es redueix a la meitat', 'It halves', 'Se reduce a la mitad')) +
        T(' quan ', ' when ', ' cuando ') + '$' + nt(1 + R, 3) + '^t=' + (puja ? '2' : '\\tfrac12') + '$: $t=\\dfrac{\\log ' + (puja ? '2' : '0{,}5') + '}{\\log ' + nt(1 + R, 3) + '}\\approx' + nt(t, 2) + '$ ' + T('anys', 'years', 'años') + '.' +
        (puja ? ' ' + T('La regla del 72 dona ', 'The rule of 72 gives ', 'La regla del 72 da ') + fmt(72 / r.v, 1) + '.' : '');
      km(out);
    }
    dib();
  }

  var APPS = { base: appBase, desplaca: appDesplaca, interes: appInteres, logaritme: appLogaritme, logfuncio: appLogfuncio,
    mirall: appMirall, maquines: appMaquines, trossos: appTrossos, duplica: appDuplica };
  function inicia() {
    document.querySelectorAll('.mini-app[data-app]').forEach(function (box) {
      var f = APPS[box.getAttribute('data-app')];
      try { if (f) f(box); } catch (e) { box.textContent = T('No s\'ha pogut carregar la mini-app.', 'The mini-app could not be loaded.', 'No se ha podido cargar la mini-app.'); if (window.console) console.error(e); }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', inicia); else inicia();
})();
