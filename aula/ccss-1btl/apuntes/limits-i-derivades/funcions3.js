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
  // ─── Límits i derivades (Funcions III, 1r BTL CCSS): utilitats ─────────────
  var NS3 = 'http://www.w3.org/2000/svg';
  function svgNou(box, cls) { var s = document.createElementNS(NS3, 'svg'); s.setAttribute('class', 'ma-svg ' + (cls || '')); box.appendChild(s); return s; }
  var BE = function (t) { return '<span class="ma-bien">' + t + '</span>'; };
  var MA = function (t) { return '<span class="ma-mal">' + t + '</span>'; };
  function sortida(box) { var o = el('p', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(o); return o; }
  function ctls(box) { var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c); return c; }
  // Un nombre en LaTeX amb coma decimal (o punt en anglès).
  function nt(v, d) {
    if (!isFinite(v)) return v > 0 ? '+\\infty' : '-\\infty';
    return fmt(v, d === undefined ? 2 : d).replace('−', '-').replace(',', '{,}');
  }
  // Un polinomi en LaTeX a partir dels coeficients [a_n, …, a_0].
  function poli(cs, v) {
    v = v || 'x'; var n = cs.length - 1, s = '';
    cs.forEach(function (c, i) {
      var g = n - i; if (Math.abs(c) < 1e-12) return;
      var ab = Math.abs(c), cf = (ab === 1 && g > 0) ? '' : nt(ab, 2);
      var t = cf + (g > 1 ? v + '^{' + g + '}' : (g === 1 ? v : ''));
      s += (c < 0 ? '-' : (s ? '+' : '')) + t;
    });
    return s || '0';
  }
  function pval(cs, x) { return cs.reduce(function (a, c) { return a * x + c; }, 0); }
  // Arrels reals de ax² + bx + c (o de bx + c si a = 0), ordenades.
  function arrels2(a, b, c) {
    if (Math.abs(a) < 1e-12) return Math.abs(b) < 1e-12 ? [] : [-c / b];
    var D = b * b - 4 * a * c;
    if (D < -1e-12) return [];
    if (Math.abs(D) < 1e-12) return [-b / (2 * a)];
    var r = [(-b - Math.sqrt(D)) / (2 * a), (-b + Math.sqrt(D)) / (2 * a)];
    return r.sort(function (p, q) { return p - q; });
  }
  // Fracció p/q en LaTeX, simplificada.
  function frac(p, q) { var f = Q(p, q); return qtex(f); }

  // ─── 1. El límit amb una taula ────────────────────────────────────────────
  function appApropa(box) {
    var FS = [
      { t: '\\dfrac{x^2-1}{x-1}', a: 1, f: function (x) { return (x * x - 1) / (x - 1); }, L: 2, v: [-2, 4, -1, 5],
        fi: T('El límit és $2$, però $f(1)$ no existeix: hi ha un forat.', 'The limit is $2$, but $f(1)$ does not exist: there is a hole.', 'El límite es $2$, pero $f(1)$ no existe: hay un agujero.') },
      { t: '\\dfrac{1}{x^2}', a: 0, f: function (x) { return 1 / (x * x); }, L: Infinity, v: [-3, 3, -1, 8],
        fi: T('Els valors creixen sense parar pels dos costats: el límit és $+\\infty$.', 'The values grow without bound on both sides: the limit is $+\\infty$.', 'Los valores crecen sin parar por los dos lados: el límite es $+\\infty$.') },
      { t: '\\begin{cases}x+1 & x<2\\\\ x^2-3 & x\\ge2\\end{cases}', a: 2, f: function (x) { return x < 2 ? x + 1 : x * x - 3; }, L: NaN, v: [-1, 4, -2, 6],
        fi: T('Per l\'esquerra s\'acosta a $3$ i per la dreta a $1$: el límit no existeix.', 'From the left it approaches $3$ and from the right $1$: the limit does not exist.', 'Por la izquierda se acerca a $3$ y por la derecha a $1$: el límite no existe.') }
    ];
    var HS = [1, 0.5, 0.1, 0.01, 0.001];
    var c = ctls(box);
    var sf = seleccio(c, T('funció', 'function', 'función'), FS.map(function (F) { return F.t.indexOf('cases') > 0 ? T('a trossos', 'piecewise', 'a trozos') : F.t.replace(/\\dfrac\{(.+?)\}\{(.+?)\}/, '($1)/($2)').replace(/[{}]/g, ''); }), nou);
    var costat = seleccio(c, T('costat', 'side', 'lado'), [T('per l\'esquerra', 'from the left', 'por la izquierda'), T('per la dreta', 'from the right', 'por la derecha')], dib);
    var pas = lliscador(c, T('pas', 'step', 'paso'), 0, 4, 1, 0, dib);
    var svg = svgNou(box);
    var tau = el('div', { 'class': 'fe-row' }); box.appendChild(tau);
    var out = sortida(box);
    var vist = {};
    function nou() { vist = {}; pas.set(0); dib(); }
    function dib() {
      var F = FS[+sf.value], esq = +costat.value === 0, h = HS[pas.v];
      var x = esq ? F.a - h : F.a + h, y = F.f(x);
      vist[(esq ? '-' : '+') + h] = [x, y];
      var P = Pla(svg, { x0: F.v[0], x1: F.v[1], y0: F.v[2], y1: F.v[3], W: 400, H: 280 });
      if (+sf.value === 2) { P.corba(function (u) { return u + 1; }, 'ch-corba', F.v[0], 2); P.corba(function (u) { return u * u - 3; }, 'ch-corba', 2, F.v[1]); P.punt(2, 3, '', true); P.punt(2, 1, ''); }
      else P.corba(F.f, 'ch-corba');
      if (+sf.value === 0) P.punt(1, 2, '', true);
      P.vertical(F.a, 'f3-lim');
      P.punt(x, Math.min(y, F.v[3] - 0.1), '', false, 'f3-mov');
      var claus = Object.keys(vist).sort(function (p, q) { return vist[p][0] - vist[q][0]; });
      var files = claus.map(function (k) { return '<tr><td>$' + nt(vist[k][0], 3) + '$</td><td>$' + nt(vist[k][1], 4) + '$</td></tr>'; }).join('');
      tau.innerHTML = '<table class="eq-taula"><thead><tr><th>$x$</th><th>$f(x)$</th></tr></thead><tbody>' + files + '</tbody></table>';
      out.innerHTML = '$x=' + nt(x, 3) + '\\Rightarrow f(x)=' + nt(y, 4) + '$. ' + (pas.v === 4 ? F.fi : T('Fes el pas més petit.', 'Make the step smaller.', 'Haz el paso más pequeño.'));
      km(out); km(tau);
    }
    dib();
  }

  // ─── 2. Els límits laterals ──────────────────────────────────────────────
  function appLaterals(box) {
    var c = ctls(box);
    var sf = seleccio(c, T('funció', 'function', 'función'), [T('a trossos, amb k', 'piecewise, with k', 'a trozos, con k'), '1/(x−1)', '|x|/x'], dib);
    var k = lliscador(c, 'k', -2, 3, 0.5, -1, dib);
    var t = lliscador(c, T('apropa\'t', 'get closer', 'acércate'), 0, 10, 1, 0, dib);
    var svg = svgNou(box);
    var out = sortida(box);
    function dib() {
      var tipus = +sf.value, K = k.v, a, fe, fd, le, ld, v;
      if (tipus === 0) { a = 2; fe = function (x) { return x + 1; }; fd = function (x) { return 0.5 * x * x + K; }; le = 3; ld = 2 + K; v = [-1, 5, -3, 7]; }
      else if (tipus === 1) { a = 1; fe = fd = function (x) { return 1 / (x - 1); }; le = -Infinity; ld = Infinity; v = [-3, 5, -6, 6]; }
      else { a = 0; fe = function () { return -1; }; fd = function () { return 1; }; le = -1; ld = 1; v = [-3, 3, -2, 2]; }
      var P = Pla(svg, { x0: v[0], x1: v[1], y0: v[2], y1: v[3], W: 400, H: 280 });
      P.corba(fe, 'ch-corba', v[0], a - 1e-6); P.corba(fd, 'ch-corba', a + 1e-6, v[1]);
      P.vertical(a, 'f3-lim');
      if (tipus === 0) { P.punt(2, 3, '', true); P.punt(2, 2 + K, ''); }
      if (tipus === 2) { P.punt(0, -1, '', true); P.punt(0, 1, '', true); }
      var h = 1.5 * Math.pow(0.6, t.v), xe = a - h, xd = a + h;
      P.punt(xe, Math.max(Math.min(fe(xe), v[3]), v[2]), '', false, 'f3-mov');
      P.punt(xd, Math.max(Math.min(fd(xd), v[3]), v[2]), '', false, 'fe-punt-v');
      var s = '$f(' + nt(xe, 3) + ')=' + nt(fe(xe), 3) + '$ · $f(' + nt(xd, 3) + ')=' + nt(fd(xd), 3) + '$. ';
      if (t.v === 10) {
        s += '$\\displaystyle\\lim_{x\\to ' + a + '^-}f=' + nt(le, 2) + '$, $\\displaystyle\\lim_{x\\to ' + a + '^+}f=' + nt(ld, 2) + '$. ';
        s += Math.abs(le - ld) < 1e-9 ? BE(T('Són iguals: el límit existeix.', 'They are equal: the limit exists.', 'Son iguales: el límite existe.')) : MA(T('Són diferents: el límit no existeix.', 'They are different: the limit does not exist.', 'Son distintos: el límite no existe.'));
      } else s += T('Continua acostant-te.', 'Keep getting closer.', 'Sigue acercándote.');
      out.innerHTML = s; km(out);
    }
    dib();
  }

  // ─── 3. Límits a l'infinit ───────────────────────────────────────────────
  function appInfinit(box) {
    var FS = [
      { t: 'x^3-3x', f: function (x) { return x * x * x - 3 * x; }, lp: Infinity, lm: -Infinity, v: [-4, 4, -10, 10] },
      { t: '\\dfrac{3x^2-x}{x^2+5}', f: function (x) { return (3 * x * x - x) / (x * x + 5); }, lp: 3, lm: 3, v: [-10, 10, -1, 5] },
      { t: '2^x', f: function (x) { return Math.pow(2, x); }, lp: Infinity, lm: 0, v: [-6, 6, -1, 10] },
      { t: '0{,}5^x', f: function (x) { return Math.pow(0.5, x); }, lp: 0, lm: Infinity, v: [-6, 6, -1, 10] },
      { t: '\\dfrac{5}{x^2+1}', f: function (x) { return 5 / (x * x + 1); }, lp: 0, lm: 0, v: [-8, 8, -1, 6] },
      { t: '2-1{,}5\\cdot0{,}6^x', f: function (x) { return 2 - 1.5 * Math.pow(0.6, x); }, lp: 2, lm: -Infinity, v: [-4, 10, -4, 3] }
    ];
    var c = ctls(box);
    var sf = seleccio(c, T('funció', 'function', 'función'), FS.map(function (F) { return F.t.replace(/\\dfrac\{(.+?)\}\{(.+?)\}/, '($1)/($2)').replace(/\{,\}/g, EN ? '.' : ',').replace('\\cdot', '·').replace(/[{}]/g, ''); }), dib);
    var sgn = seleccio(c, T('cap a', 'towards', 'hacia'), ['+∞', '−∞'], dib);
    var e = lliscador(c, T('x = ±10 elevat a', 'x = ±10 to the power', 'x = ±10 elevado a'), 0, 3, 0.5, 0, dib);
    var svg = svgNou(box);
    var out = sortida(box);
    function dib() {
      var F = FS[+sf.value], mes = +sgn.value === 0, x = (mes ? 1 : -1) * Math.pow(10, e.v), y = F.f(x);
      var P = Pla(svg, { x0: F.v[0], x1: F.v[1], y0: F.v[2], y1: F.v[3], W: 400, H: 260, tx: F.v[1] - F.v[0] > 14 ? 2 : 1 });
      P.corba(F.f, 'ch-corba');
      var Lm = mes ? F.lp : F.lm;
      if (isFinite(Lm)) P.horitzontal(Lm, 'fe-asim');
      var s = '$f(' + nt(x, 1) + ')=' + (Math.abs(y) > 1e6 ? (y > 0 ? '' : '-') + '10^{' + Math.round(Math.log(Math.abs(y)) / Math.LN10) + '}\\ldots' : nt(y, 4)) + '$. ';
      if (e.v >= 3) s += '$\\displaystyle\\lim_{x\\to' + (mes ? '+' : '-') + '\\infty}' + F.t + '=' + nt(Lm) + '$' + (isFinite(Lm) ? T(': asímptota horitzontal.', ': horizontal asymptote.', ': asíntota horizontal.') : '.');
      else s += T('Fes $x$ més gran.', 'Make $x$ larger.', 'Haz $x$ más grande.');
      out.innerHTML = s; km(out);
    }
    dib();
  }

  // ─── 4. 0/0: factoritzar i simplificar ───────────────────────────────────
  function appFactoritza(box) {
    var c = ctls(box);
    var enun = el('div', { 'class': 'ma-gran' }); box.appendChild(enun);
    var fila = el('div', { 'class': 'ma-ctls' }); box.appendChild(fila);
    fila.appendChild(el('span', { 'class': 'ma-lab' }, T('Límit = ', 'Limit = ', 'Límite = ')));
    var inp = el('input', { 'class': 'ma-in', type: 'text', 'aria-label': T('resultat', 'result', 'resultado'), placeholder: '3/2' }); fila.appendChild(inp);
    boto(fila, T('Comprova', 'Check', 'Comprueba'), comprova);
    boto(fila, T('Passos', 'Steps', 'Pasos'), passos);
    boto(c, T('Un altre', 'Another one', 'Otro'), nou);
    var out = sortida(box);
    var a, b, cc;
    function fac(r) { return r === 0 ? 'x' : '(x' + sg(-r) + ')'; }
    function nou() {
      a = randNo0(-4, 4); do { b = rand(-5, 5); } while (b === a); do { cc = rand(-5, 5); } while (cc === a || cc === b);
      var num = poli([1, -(a + b), a * b]), den = poli([1, -(a + cc), a * cc]);
      enun.innerHTML = '$\\displaystyle\\lim_{x\\to ' + a + '}\\frac{' + num + '}{' + den + '}$';
      inp.value = ''; out.innerHTML = ''; km(enun);
    }
    function valor() { return (a - b) / (a - cc); }
    function comprova() {
      var s = inp.value.replace(',', '.').trim(), v;
      if (s.indexOf('/') > 0) { var p = s.split('/'); v = parseFloat(p[0]) / parseFloat(p[1]); } else v = parseFloat(s);
      out.innerHTML = isFinite(v) && Math.abs(v - valor()) < 1e-6 ? BE(T('Molt bé!', 'Well done!', '¡Muy bien!')) + ' $' + frac(a - b, a - cc) + '$' : MA(T('Encara no. Prova de factoritzar.', 'Not yet. Try factorising.', 'Todavía no. Prueba a factorizar.'));
      km(out);
    }
    function passos() {
      out.innerHTML = T('Substituint surt $\\frac00$. ', 'Substituting gives $\\frac00$. ', 'Sustituyendo sale $\\frac00$. ') +
        '$\\displaystyle\\lim_{x\\to ' + a + '}\\frac{' + fac(a) + fac(b) + '}{' + fac(a) + fac(cc) + '}=\\lim_{x\\to ' + a + '}\\frac{' + fac(b) + '}{' + fac(cc) + '}=\\frac{' + (a - b) + '}{' + (a - cc) + '}=' + frac(a - b, a - cc) + '$';
      km(out);
    }
    nou();
  }

  // ─── 5. ∞/∞: comparar graus ──────────────────────────────────────────────
  function appGraus(box) {
    var c = ctls(box);
    var n = lliscador(c, T('grau de dalt', 'top degree', 'grado de arriba'), 1, 3, 1, 2, dib), m = lliscador(c, T('grau de baix', 'bottom degree', 'grado de abajo'), 1, 3, 1, 2, dib);
    var a = lliscador(c, T('coef. de dalt', 'top coef.', 'coef. de arriba'), -3, 3, 1, 3, dib, true), b = lliscador(c, T('coef. de baix', 'bottom coef.', 'coef. de abajo'), -3, 3, 1, 1, dib, true);
    var svg = svgNou(box);
    var out = sortida(box);
    function dib() {
      var N = n.v, M = m.v, A = a.v, B = b.v;
      var num = function (x) { return A * Math.pow(x, N) + 1; }, den = function (x) { return B * Math.pow(x, M) + 4 * (B > 0 ? 1 : -1); };
      var f = function (x) { return num(x) / den(x); };
      var P = Pla(svg, { x0: -12, x1: 12, y0: -8, y1: 8, W: 420, H: 280, tx: 2, ty: 2 });
      var lp, lm;
      if (N < M) lp = lm = 0;
      else if (N === M) lp = lm = A / B;
      else { var r = A / B, d = N - M; lp = r > 0 ? Infinity : -Infinity; lm = (d % 2 === 0) ? lp : -lp; }
      if (isFinite(lp)) P.horitzontal(lp, 'fe-asim');
      P.corba(f, 'ch-corba');
      var nc = Array(N + 1).fill(0), dc = Array(M + 1).fill(0); nc[0] += A; nc[N] += 1; dc[0] += B; dc[M] += 4 * (B > 0 ? 1 : -1);
      var tex = '\\dfrac{' + poli(nc) + '}{' + poli(dc) + '}';
      var reg = N < M ? T('grau de dalt més petit: $0$', 'smaller top degree: $0$', 'grado de arriba menor: $0$') : (N === M ? T('mateix grau: $\\frac{' + A + '}{' + B + '}$', 'same degree: $\\frac{' + A + '}{' + B + '}$', 'mismo grado: $\\frac{' + A + '}{' + B + '}$') : T('grau de dalt més gran: $\\pm\\infty$', 'larger top degree: $\\pm\\infty$', 'grado de arriba mayor: $\\pm\\infty$'));
      out.innerHTML = '$f(x)=' + tex + '$: ' + reg + '. $\\lim_{x\\to+\\infty}f=' + nt(lp) + '$, $\\lim_{x\\to-\\infty}f=' + nt(lm) + '$.';
      km(out);
    }
    dib();
  }

  // ─── 6. Asímptotes d'un quocient ─────────────────────────────────────────
  function appAsimptotes(box) {
    var c = ctls(box);
    var A = lliscador(c, 'a', -2, 2, 0.5, 0, dib), B = lliscador(c, 'b', -4, 4, 1, 2, dib), C = lliscador(c, 'c', -6, 6, 1, 1, dib), D = lliscador(c, 'd', -3, 3, 1, 1, dib);
    var svg = svgNou(box);
    var out = sortida(box);
    function dib() {
      var a = A.v, b = B.v, cc = C.v, d = D.v;
      var f = function (x) { return (a * x * x + b * x + cc) / (x - d); };
      var P = Pla(svg, { x0: -8, x1: 8, y0: -10, y1: 10, W: 420, H: 300, tx: 2, ty: 2 });
      var Nd = a * d * d + b * d + cc, s = '$f(x)=\\dfrac{' + poli([a, b, cc]) + '}{' + poli([1, -d]) + '}$. ';
      if (Math.abs(Nd) < 1e-9) {
        var g = function (x) { return a * x + (b + a * d); };
        P.corba(g, 'ch-corba'); P.punt(d, g(d), '', true);
        s += T('El numerador també s\'anul·la a $x=' + d + '$: no hi ha asímptota vertical, sinó un forat a $(' + d + ',' + nt(g(d)) + ')$. ', 'The numerator also vanishes at $x=' + d + '$: there is no vertical asymptote but a hole at $(' + d + ',' + nt(g(d)) + ')$. ', 'El numerador también se anula en $x=' + d + '$: no hay asíntota vertical, sino un agujero en $(' + d + ',' + nt(g(d)) + ')$. ');
        out.innerHTML = s; km(out); return;
      }
      P.vertical(d, 'fe-asim');
      s += T('Vertical $x=' + d + '$. ', 'Vertical $x=' + d + '$. ', 'Vertical $x=' + d + '$. ');
      if (Math.abs(a) < 1e-9) { P.horitzontal(b, 'fe-asim'); s += T('Horitzontal $y=' + nt(b) + '$.', 'Horizontal $y=' + nt(b) + '$.', 'Horizontal $y=' + nt(b) + '$.'); }
      else {
        var m = a, nn = b + a * d;
        P.corba(function (x) { return m * x + nn; }, 'ch-corba f3-s');
        s += T('Obliqua $y=' + poli([m, nn]) + '$ (el quocient de la divisió).', 'Oblique $y=' + poli([m, nn]) + '$ (the quotient of the division).', 'Oblicua $y=' + poli([m, nn]) + '$ (el cociente de la división).');
      }
      P.corba(f, 'ch-corba');
      out.innerHTML = s; km(out);
    }
    dib();
  }

  // ─── 7. De la secant a la tangent ────────────────────────────────────────
  function appTangent(box) {
    var FS = [
      { t: 'x^2', f: function (x) { return x * x; }, d: function (x) { return 2 * x; }, v: [-3, 3, -2, 8] },
      { t: '\\tfrac12x^3-2x', f: function (x) { return 0.5 * x * x * x - 2 * x; }, d: function (x) { return 1.5 * x * x - 2; }, v: [-3, 3, -5, 5] },
      { t: 'e^x', f: Math.exp, d: Math.exp, v: [-3, 3, -1, 8] }
    ];
    var c = ctls(box);
    var sf = seleccio(c, T('funció', 'function', 'función'), ['x²', '½x³ − 2x', 'eˣ'], dib);
    var a = lliscador(c, 'a', -2, 2, 0.5, 1, dib), h = lliscador(c, 'h', 0.01, 2, 0.01, 1.5, dib);
    var svg = svgNou(box);
    var out = sortida(box);
    function dib() {
      var F = FS[+sf.value], A = a.v, H = h.v, fa = F.f(A), fb = F.f(A + H), tvm = (fb - fa) / H, m = F.d(A);
      var P = Pla(svg, { x0: F.v[0], x1: F.v[1], y0: F.v[2], y1: F.v[3], W: 400, H: 300 });
      P.corba(F.f, 'ch-corba');
      P.corba(function (x) { return fa + tvm * (x - A); }, 'ch-corba f3-s');
      P.corba(function (x) { return fa + m * (x - A); }, 'ch-corba f3-t');
      P.punt(A, fa, ''); P.punt(A + H, fb, '', false, 'fe-punt-v');
      out.innerHTML = '$f(x)=' + F.t + '$. ' + T('TVM', 'ARC', 'TVM') + '$[' + nt(A) + ',' + nt(A + H) + ']=\\dfrac{f(' + nt(A + H) + ')-f(' + nt(A) + ')}{' + nt(H) + '}=' + nt(tvm, 3) + '$ · $f\'(' + nt(A) + ')=' + nt(m, 3) + '$.';
      km(out);
    }
    dib();
  }

  // ─── 8. La regla de la cadena ────────────────────────────────────────────
  function appCadena(box) {
    var FORA = [
      { t: 'u^2', c: function (u) { return '(' + u + ')^2'; }, d: function (u, du) { return '2(' + u + ')\\cdot(' + du + ')'; } },
      { t: 'u^3', c: function (u) { return '(' + u + ')^3'; }, d: function (u, du) { return '3(' + u + ')^2\\cdot(' + du + ')'; } },
      { t: '√u', c: function (u) { return '\\sqrt{' + u + '}'; }, d: function (u, du) { return '\\dfrac{' + du + '}{2\\sqrt{' + u + '}}'; } },
      { t: 'eᵘ', c: function (u) { return 'e^{' + u + '}'; }, d: function (u, du) { return 'e^{' + u + '}\\cdot(' + du + ')'; } },
      { t: 'ln u', c: function (u) { return '\\ln(' + u + ')'; }, d: function (u, du) { return '\\dfrac{' + du + '}{' + u + '}'; } },
      { t: '1/u', c: function (u) { return '\\dfrac{1}{' + u + '}'; }, d: function (u, du) { return '-\\dfrac{' + du + '}{(' + u + ')^2}'; } }
    ];
    var DINS = [['2x+1', '2'], ['x^2+1', '2x'], ['3x-5', '3'], ['x^2-4x', '2x-4'], ['5-x^3', '-3x^2']];
    var c = ctls(box);
    var so = seleccio(c, T('de fora', 'outer', 'de fuera'), FORA.map(function (F) { return F.t; }), dib);
    var si = seleccio(c, T('de dins', 'inner', 'de dentro'), DINS.map(function (D) { return D[0].replace('^2', '²').replace('^3', '³'); }), dib);
    var out = el('div', { 'class': 'ma-gran' }); box.appendChild(out);
    var nota = sortida(box);
    function dib() {
      var F = FORA[+so.value], D = DINS[+si.value];
      out.innerHTML = '$f(x)=' + F.c(D[0]) + '$<br>$f\'(x)=' + F.d(D[0], D[1]) + '$';
      nota.innerHTML = T('La de fora derivada (amb $u=' + D[0] + '$ a dins) per la de dins derivada, $u\'=' + D[1] + '$.', 'The outer one differentiated (with $u=' + D[0] + '$ inside) times the inner one differentiated, $u\'=' + D[1] + '$.', 'La de fuera derivada (con $u=' + D[0] + '$ dentro) por la de dentro derivada, $u\'=' + D[1] + '$.');
      km(out); km(nota);
    }
    dib();
  }

  // ─── 9. Monotonia: f i f' ────────────────────────────────────────────────
  function appMonotonia(box) {
    var c = ctls(box);
    var A = lliscador(c, 'a', -2, 2, 0.5, 1, dib, true), B = lliscador(c, 'b', -3, 3, 0.5, 0, dib), C = lliscador(c, 'c', -6, 6, 0.5, -3, dib), D = lliscador(c, 'd', -4, 4, 1, 0, dib);
    var svg = svgNou(box), svg2 = svgNou(box);
    svg2.style.maxWidth = '400px'; svg2.style.display = 'block'; svg2.style.margin = '0 auto';
    var out = sortida(box);
    function dib() {
      var cs = [A.v, B.v, C.v, D.v], ds = [3 * A.v, 2 * B.v, C.v];
      var f = function (x) { return pval(cs, x); }, fp = function (x) { return pval(ds, x); };
      var P = Pla(svg, { x0: -4, x1: 4, y0: -8, y1: 8, W: 400, H: 240, ty: 2 });
      P.corba(f, 'ch-corba');
      var r = arrels2(ds[0], ds[1], ds[2]);
      var Q2 = Pla(svg2, { x0: -4, x1: 4, y0: -8, y1: 8, W: 400, H: 160, ty: 4 });
      Q2.corba(fp, 'ch-corba f3-t');
      var crit = r.filter(function (x) { return Math.abs(fp(x - 1e-3) * fp(x + 1e-3)) > 0 && fp(x - 1e-3) * fp(x + 1e-3) < 0; });
      var s = '$f(x)=' + poli(cs) + '$, $f\'(x)=' + poli(ds) + '$. ';
      if (!crit.length) s += T('$f\'$ no canvia de signe: ', '$f\'$ does not change sign: ', '$f\'$ no cambia de signo: ') + (A.v > 0 ? T('sempre creix.', 'always increasing.', 'siempre crece.') : T('sempre decreix.', 'always decreasing.', 'siempre decrece.'));
      crit.forEach(function (x) {
        var max = fp(x - 1e-3) > 0;
        P.punt(x, f(x), '(' + fmt(x, 2) + ', ' + fmt(f(x), 2) + ')', false, max ? 'fe-punt' : 'fe-punt-v');
        Q2.punt(x, 0, '');
        s += (max ? T('Màxim', 'Maximum', 'Máximo') : T('Mínim', 'Minimum', 'Mínimo')) + T(' a ', ' at ', ' en ') + '$x=' + nt(x) + '$. ';
      });
      out.innerHTML = s + T(' (A sota, en taronja, la gràfica de $f\'$.)', ' (Below, in orange, the graph of $f\'$.)', ' (Debajo, en naranja, la gráfica de $f\'$.)'); km(out);
    }
    dib();
  }

  // ─── 10. Curvatura: ∪ i ∩ ────────────────────────────────────────────────
  function appCurvatura(box) {
    var c = ctls(box);
    var A = lliscador(c, 'a', -1, 1, 0.25, 0.25, dib), B = lliscador(c, 'b', -2, 2, 0.5, 0, dib), C = lliscador(c, 'c', -4, 4, 0.5, -2, dib), D = lliscador(c, 'd', -4, 4, 0.5, 0, dib);
    var svg = svgNou(box);
    var out = sortida(box);
    function dib() {
      var cs = [A.v, B.v, C.v, D.v, 0], d2 = [12 * A.v, 6 * B.v, 2 * C.v];
      var f = function (x) { return pval(cs, x); }, f2 = function (x) { return pval(d2, x); };
      var P = Pla(svg, { x0: -4, x1: 4, y0: -8, y1: 8, W: 400, H: 300, ty: 2 });
      var r = arrels2(d2[0], d2[1], d2[2]).filter(function (x) { return f2(x - 1e-3) * f2(x + 1e-3) < 0; });
      var talls = [-4].concat(r.filter(function (x) { return x > -4 && x < 4; })).concat([4]);
      for (var i = 0; i < talls.length - 1; i++) {
        var m = (talls[i] + talls[i + 1]) / 2;
        P.corba(f, 'ch-corba ' + (f2(m) > 0 ? 'f3-cx' : 'f3-cv'), talls[i], talls[i + 1]);
      }
      var s = '$f\'\'(x)=' + poli(d2) + '$. ';
      if (!r.length) s += T('$f\'\'$ no canvia de signe: no hi ha cap inflexió.', '$f\'\'$ does not change sign: there is no inflection.', '$f\'\'$ no cambia de signo: no hay ninguna inflexión.');
      r.forEach(function (x) { P.punt(x, f(x), '', false, 'f3-mov'); s += T('Inflexió a ', 'Inflection at ', 'Inflexión en ') + '$(' + nt(x) + ',\\ ' + nt(f(x)) + ')$. '; });
      out.innerHTML = s; km(out);
    }
    dib();
  }

  // ─── 11. La caixa sense tapa ─────────────────────────────────────────────
  function appOptimitza(box) {
    var c = ctls(box);
    var X = lliscador(c, 'x (cm)', 0.5, 14.5, 0.5, 2, dib);
    var fila = el('div', { 'class': 'fe-row' }); box.appendChild(fila);
    var s1 = svgNou(fila), s2 = svgNou(fila);
    var out = sortida(box);
    function dib() {
      var x = X.v, V = function (u) { return u * (30 - 2 * u) * (30 - 2 * u); };
      // La cartolina, amb els quatre quadrats retallats.
      while (s1.firstChild) s1.removeChild(s1.firstChild);
      s1.setAttribute('viewBox', '0 0 200 200'); s1.setAttribute('width', '200');
      var k = 6, o = 10;
      function rect(x0, y0, w, h, cls) { var r = document.createElementNS(NS3, 'rect'); r.setAttribute('x', x0); r.setAttribute('y', y0); r.setAttribute('width', w); r.setAttribute('height', h); r.setAttribute('class', cls); s1.appendChild(r); }
      rect(o, o, 30 * k, 30 * k, 'f3-caixa');
      [[0, 0], [30 - x, 0], [0, 30 - x], [30 - x, 30 - x]].forEach(function (p) { rect(o + p[0] * k, o + p[1] * k, x * k, x * k, 'f3-tall'); });
      var P = Pla(s2, { x0: 0, x1: 15, y0: 0, y1: 2200, W: 320, H: 220, tx: 1, ty: 200, lx: 5, ly: 1000 });
      P.corba(V, 'ch-corba', 0, 15);
      P.punt(x, V(x), '', false, 'f3-mov');
      out.innerHTML = T('Caixa de ', 'Box of ', 'Caja de ') + '$' + nt(30 - 2 * x, 1) + '\\times' + nt(30 - 2 * x, 1) + '\\times' + nt(x, 1) + '$ cm: $V=' + nt(V(x), 0) + '$ cm³. ' +
        (x === 5 ? BE(T('És el volum màxim!', 'This is the maximum volume!', '¡Es el volumen máximo!')) : T('El màxim és més amunt o més avall?', 'Is the maximum higher or lower?', '¿El máximo está más arriba o más abajo?'));
      km(out);
    }
    dib();
  }

  var APPS = { apropa: appApropa, laterals: appLaterals, infinit: appInfinit, factoritza: appFactoritza, graus: appGraus, asimptotes: appAsimptotes,
    tangent: appTangent, cadena: appCadena, monotonia: appMonotonia, curvatura: appCurvatura, optimitza: appOptimitza };
  function inicia() {
    document.querySelectorAll('.mini-app[data-app]').forEach(function (box) {
      var f = APPS[box.getAttribute('data-app')];
      try { if (f) f(box); } catch (e) { box.textContent = T('No s\'ha pogut carregar la mini-app.', 'The mini-app could not be loaded.', 'No se ha podido cargar la mini-app.'); if (window.console) console.error(e); }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', inicia); else inicia();
})();
