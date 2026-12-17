/* Mini-apps de la teoria de la unitat «Polinomis» (4t ESO).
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
  // ─── Polinomis: coeficients (de grau alt a baix) ─────────────────────────
  function avalua(c, x) { var r = 0; for (var i = 0; i < c.length; i++) r = r * x + c[i]; return r; }
  // El polinomi en LaTeX.
  function ptex(c, v) {
    v = v || 'x'; var n = c.length - 1, s = '';
    for (var i = 0; i <= n; i++) {
      var a = c[i], k = n - i; if (!a) continue;
      var abs = Math.abs(a), cos = k === 0 ? String(abs) : (abs === 1 ? '' : abs) + v + (k === 1 ? '' : '^{' + k + '}');
      s += (a < 0 ? '-' : (s ? '+' : '')) + cos;
    }
    return s || '0';
  }
  function par(v) { return v < 0 ? '(' + v + ')' : String(v); }
  // La substitució escrita: 2·(−1)^3 − 3·(−1)^2 + 5
  function substitucio(c, a) {
    var n = c.length - 1, s = '', A = typeof a === 'number' ? (a < 0 || a % 1 ? '(' + fmt(a, 2).replace('−', '-') + ')' : String(a)) : a;
    for (var i = 0; i <= n; i++) {
      var co = c[i], k = n - i; if (!co) continue;
      var abs = Math.abs(co), t = k === 0 ? String(abs) : (abs === 1 ? '' : abs + '\\cdot ') + A + (k === 1 ? '' : '^{' + k + '}');
      s += (co < 0 ? '-' : (s ? '+' : '')) + t;
    }
    return s || '0';
  }
  // Ruffini de c entre (x − a): torna {baix, res}.
  function ruffDades(c, a) { var res = [c[0]], baix = []; for (var i = 1; i < c.length; i++) { var p = res[i - 1] * a; baix.push(p); res.push(c[i] + p); } return { baix: baix, res: res }; }
  // Taula de Ruffini encadenada en LaTeX, com als apunts (residus en caixa).
  function ruffTex(c, arrels) {
    var n = c.length, l = [' & ' + c.join(' & ') + ' \\\\'], cur = c;
    arrels.forEach(function (a) {
      var d = ruffDades(cur, a), pad = new Array(n - cur.length + 1).join(' &');
      l.push(a + ' & & ' + d.baix.join(' & ') + pad + ' \\\\ \\hline');
      var q = d.res.slice(0, -1);
      l.push(' & ' + q.join(' & ') + (q.length ? ' & ' : ' ') + '\\boxed{' + d.res[d.res.length - 1] + '}' + pad + ' \\\\');
      cur = q;
    });
    return '$$' + (n >= 6 ? '\\footnotesize ' : '') + '\\begin{array}{r|' + new Array(n + 1).join('r') + '}' + l.join('') + '\\end{array}$$';
  }
  function divisors(n) { n = Math.abs(n); var d = []; for (var i = 1; i <= n; i++) if (n % i === 0) d.push(i, -i); return d; }

  // ─── 1. Valor numèric ────────────────────────────────────────────────────
  function appValor(box) {
    var PS = [[1, 0, -4], [1, 0, -1, 0], [2, -3, 0, 5], [-1, 2, 3], [1, -2, -5, 6]];
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var tria = seleccio(c, T('Polinomi', 'Polynomial', 'Polinomio'), PS.map(function (p) { return 'P(x) = ' + ptex(p).replace(/\^\{(\d+)\}/g, function (m, k) { return k === '2' ? '²' : (k === '3' ? '³' : '^' + k); }); }), dibuixa);
    var x = lliscador(c, 'x', -3, 3, 0.5, 1, dibuixa);
    var svg = document.createElementNS(NS, 'svg'); svg.setAttribute('class', 'ma-svg'); box.appendChild(svg);
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function dibuixa() {
      var p = PS[+tria.value], a = x.v, v = avalua(p, a);
      var Pl = Pla(svg, { x0: -4, x1: 4, y0: -8, y1: 10, ly: 2 });
      Pl.corba(function (t) { return avalua(p, t); });
      Pl.segment(a, 0, a, Math.max(-8, Math.min(10, v)), 'fe-asim');
      Pl.punt(a, v, '(' + fmt(a) + ', ' + fmt(v) + ')', false, Math.abs(v) < 1e-9 ? 'fe-punt-v' : 'fe-punt');
      var txt = '$P(' + fmt(a, 2).replace('−', '-') + ')=' + substitucio(p, a) + '=' + fmt(v, 3).replace('−', '-') + '$';
      if (Math.abs(v) < 1e-9) txt += ' <span class="ma-bien">' + T('Val 0: és una arrel, i la gràfica talla l\'eix x.', 'It is 0: it is a root, and the graph crosses the x-axis.', 'Vale 0: es una raíz, y la gráfica corta el eje x.') + '</span>';
      if (a === 0) txt += ' ' + T('És el terme independent.', 'It is the constant term.', 'Es el término independiente.');
      if (v > 10 || v < -8) txt += ' <i>' + T('(el punt queda fora de la gràfica)', '(the point is off the graph)', '(el punto queda fuera de la gráfica)') + '</i>';
      out.innerHTML = '<p>' + txt + '</p>'; km(out);
    }
    dibuixa();
  }

  // ─── 2. Identitats notables amb àrees ───────────────────────────────────
  function appNotables(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var tria = seleccio(c, T('Identitat', 'Identity', 'Identidad'), ['(a + b)²', '(a − b)²', '(a + b)(a − b)'], dibuixa);
    var A = lliscador(c, 'a', 3, 8, 1, 5, dibuixa), B = lliscador(c, 'b', 1, 4, 1, 2, dibuixa);
    var svg = document.createElementNS(NS, 'svg'); svg.setAttribute('class', 'ma-svg pl-nt'); svg.setAttribute('viewBox', '0 0 420 230'); box.appendChild(svg);
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function add(tag, at) { var e = document.createElementNS(NS, tag); for (var k in at) e.setAttribute(k, at[k]); svg.appendChild(e); return e; }
    function rect(x, y, w, h, cls, t) { add('rect', { x: x, y: y, width: w, height: h, 'class': cls }); if (t && w > 18 && h > 14) { var e = add('text', { x: x + w / 2, y: y + h / 2 + 4, 'class': 'ch-txt nt-t', 'text-anchor': 'middle' }); e.textContent = t; } }
    function lab(x, y, t) { var e = add('text', { x: x, y: y, 'class': 'ch-txt', 'text-anchor': 'middle' }); e.textContent = t; }
    function dibuixa() {
      var a = A.v, b = B.v, k = +tria.value; if (b >= a) { b = a - 1; B.set(b); }
      while (svg.firstChild) svg.removeChild(svg.firstChild);
      var u = 190 / (a + b), x0 = 20, y0 = 18, txt;
      if (k === 0) {
        rect(x0, y0, a * u, a * u, 'nt-a', 'a²'); rect(x0 + a * u, y0, b * u, a * u, 'nt-ab', 'ab');
        rect(x0, y0 + a * u, a * u, b * u, 'nt-ab', 'ab'); rect(x0 + a * u, y0 + a * u, b * u, b * u, 'nt-b', 'b²');
        lab(x0 + a * u / 2, y0 - 4, 'a'); lab(x0 + a * u + b * u / 2, y0 - 4, 'b');
        txt = '$(a+b)^2=a^2+2ab+b^2$: $(' + a + '+' + b + ')^2=' + (a + b) * (a + b) + '=' + a * a + '+' + 2 * a * b + '+' + b * b + '$. ' + T('Si només sumes $a^2+b^2=' + (a * a + b * b) + '$, et falten els dos rectangles $ab$.', 'If you only add $a^2+b^2=' + (a * a + b * b) + '$, you miss the two rectangles $ab$.', 'Si solo sumas $a^2+b^2=' + (a * a + b * b) + '$, te faltan los dos rectángulos $ab$.');
      } else if (k === 1) {
        u = 190 / a;
        rect(x0, y0 + b * u, (a - b) * u, (a - b) * u, 'nt-a', '(a−b)²');
        rect(x0 + (a - b) * u, y0 + b * u, b * u, (a - b) * u, 'nt-ab', 'ab−b²');
        rect(x0, y0, (a - b) * u, b * u, 'nt-ab', 'ab−b²'); rect(x0 + (a - b) * u, y0, b * u, b * u, 'nt-b', 'b²');
        lab(x0 + (a - b) * u / 2, y0 + a * u + 14, 'a − b'); lab(x0 + (a - b) * u + b * u / 2, y0 + a * u + 14, 'b');
        txt = T('Al quadrat de costat $a$ li traiem dues tires $ab$; el quadrat $b^2$ de la cantonada s\'ha tret dues vegades i se suma un cop: ', 'From the square of side $a$ we remove two strips $ab$; the corner square $b^2$ was removed twice, so we add it back once: ', 'Al cuadrado de lado $a$ le quitamos dos tiras $ab$; el cuadrado $b^2$ de la esquina se ha quitado dos veces y se suma una vez: ') + '$(' + a + '-' + b + ')^2=' + a * a + '-' + 2 * a * b + '+' + b * b + '=' + (a - b) * (a - b) + '$.';
      } else {
        u = 190 / (a + b);
        rect(x0, y0, a * u, a * u, 'nt-a', ''); rect(x0 + (a - b) * u, y0, b * u, b * u, 'nt-off', 'b²');
        lab(x0 + a * u / 2, y0 + a * u + 14, T('a² − b²', 'a² − b²', 'a² − b²'));
        var x1 = 230;
        rect(x1, y0 + b * u, a * u, (a - b) * u, 'nt-a', ''); rect(x1 + a * u, y0 + b * u, b * u, (a - b) * u, 'nt-ab', '');
        lab(x1 + (a + b) * u / 2, y0 + b * u - 4, 'a + b'); lab(x1 - 18, y0 + b * u + (a - b) * u / 2 + 4, 'a − b');
        txt = T('La tira ambre de la dreta és la que sobra a dalt del quadrat (sense el $b^2$): girada, fa un rectangle $(a+b)\\times(a-b)$. ', 'The amber strip on the right is what is left above the square (without $b^2$): turned, it makes an $(a+b)\\times(a-b)$ rectangle. ', 'La tira ámbar de la derecha es la que sobra arriba del cuadrado (sin el $b^2$): girada, forma un rectángulo $(a+b)\\times(a-b)$. ') + '$(' + a + '+' + b + ')(' + a + '-' + b + ')=' + (a + b) * (a - b) + '=' + a * a + '-' + b * b + '$.';
      }
      out.innerHTML = '<p>' + txt + '</p>'; km(out);
    }
    dibuixa();
  }

  // ─── 3. La regla de Ruffini, pas a pas ──────────────────────────────────
  function appRuffini(box) {
    var PRE = [{ c: [3, -5, 4], a: 3 }, { c: [2, -3, 0, 5, -1], a: 2 }, { c: [1, 0, -7, 6], a: -3 }, { c: [-7, 0, -3, 5, 2], a: -3 }];
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var tria = seleccio(c, T('Divisió', 'Division', 'División'), PRE.map(function (p) { var SUP = { 2: '\u00b2', 3: '\u00b3', 4: '\u2074', 5: '\u2075', 6: '\u2076' }; return '(' + ptex(p.c).replace(/\^\{?(\d)\}?/g, function (m, d) { return SUP[d] || m; }).replace(/-/g, '\u2212') + ') : (x ' + (p.a < 0 ? '+ ' + (-p.a) : '− ' + p.a) + ')'; }), function () { cur = PRE[+tria.value]; reinicia(); });
    var enun = el('div', { 'class': 'eq-enun' }); box.appendChild(enun);
    var taula = el('div', { 'class': 'pl-rf-w' }); box.appendChild(taula);
    var ctl = el('div', { 'class': 'ma-ctls' }); box.appendChild(ctl);
    var bSeg = boto(ctl, T('Pas següent', 'Next step', 'Paso siguiente'), pas);
    boto(ctl, T('Tot', 'All steps', 'Todo'), function () { while (k < total) pas(); });
    boto(ctl, T('Una de nova', 'New one', 'Una nueva'), function () {
      var g = rand(3, 4), cc = [randNo0(-4, 5)]; for (var i = 0; i < g; i++) cc.push(Math.random() < 0.2 ? 0 : rand(-6, 6));
      cur = { c: cc, a: randNo0(-3, 3) }; reinicia();
    });
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    var cur = PRE[0], k = 0, total = 0, d;
    function cel(t, cls) { return '<td' + (cls ? ' class="' + cls + '"' : '') + '>' + (t === '' ? '' : String(t).replace('-', '\u2212')) + '</td>'; }
    function pinta(nou) {
      var n = cur.c.length, r1 = '<tr>' + cel('', 'rf-a') + cur.c.map(function (v) { return cel(v); }).join('') + '</tr>';
      var r2 = '<tr>' + cel(cur.a, 'rf-a') + cel(''), r3 = '<tr class="rf-sum">' + cel('', 'rf-a');
      // k: 1 = baixar el primer; després, per cada coeficient, 2 passos (multiplicar, sumar).
      for (var i = 1; i < n; i++) r2 += cel(k >= 2 * i ? d.baix[i - 1] : '', nou === 'b' + i ? 'rf-nou' : '');
      for (i = 0; i < n; i++) {
        var vis = i === 0 ? k >= 1 : k >= 2 * i + 1, cls = (nou === 'r' + i ? 'rf-nou ' : '') + (i === n - 1 ? 'rf-res' : '');
        r3 += cel(vis ? d.res[i] : '', cls);
      }
      taula.innerHTML = '<table class="pl-rf">' + r1 + r2 + '</tr>' + r3 + '</tr></table>';
    }
    function reinicia() {
      d = ruffDades(cur.c, cur.a); k = 0; total = 2 * cur.c.length - 1;
      enun.innerHTML = '<p>$(' + ptex(cur.c) + '):(x' + (cur.a < 0 ? '+' + (-cur.a) : '-' + cur.a) + ')$. ' + T('A l\'esquerra va $a=' + cur.a + '$.', 'On the left we write $a=' + cur.a + '$.', 'A la izquierda va $a=' + cur.a + '$.') + '</p>';
      km(enun); pinta(); out.innerHTML = '<p>' + T('Prem «Pas següent».', 'Press "Next step".', 'Pulsa «Paso siguiente».') + '</p>'; bSeg.disabled = false;
    }
    function pas() {
      if (k >= total) return;
      k++; var n = cur.c.length, txt, nou;
      if (k === 1) { nou = 'r0'; txt = T('Baixem el primer coeficient: ', 'Bring down the first coefficient: ', 'Bajamos el primer coeficiente: ') + '$' + d.res[0] + '$.'; }
      else if (k % 2 === 0) { var i = k / 2; nou = 'b' + i; txt = T('Multipliquem ', 'Multiply ', 'Multiplicamos ') + '$' + d.res[i - 1] + '\\cdot' + par(cur.a) + '=' + d.baix[i - 1] + '$ ' + T('i ho posem sota el següent.', 'and write it under the next one.', 'y lo ponemos debajo del siguiente.'); }
      else { i = (k - 1) / 2; nou = 'r' + i; txt = T('Sumem ', 'Add ', 'Sumamos ') + '$' + cur.c[i] + '+' + par(d.baix[i - 1]) + '=' + d.res[i] + '$.'; }
      pinta(nou);
      if (k === total) {
        var q = d.res.slice(0, -1), r = d.res[n - 1];
        txt += ' <b>' + T('Quocient', 'Quotient', 'Cociente') + '</b> $Q(x)=' + ptex(q) + '$, <b>' + T('residu', 'remainder', 'resto') + '</b> $R=' + r + '$.' + (r === 0 ? ' <span class="ma-bien">' + T('Divisió exacta: $x' + (cur.a < 0 ? '+' + (-cur.a) : '-' + cur.a) + '$ és un factor.', 'Exact division: $x' + (cur.a < 0 ? '+' + (-cur.a) : '-' + cur.a) + '$ is a factor.', 'División exacta: $x' + (cur.a < 0 ? '+' + (-cur.a) : '-' + cur.a) + '$ es un factor.') + '</span>' : '');
        bSeg.disabled = true;
      }
      out.innerHTML = '<p>' + txt + '</p>'; km(out);
    }
    reinicia();
  }

  // ─── 4. Teorema del residu: Ruffini i la gràfica ────────────────────────
  function appResidu(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var e1 = el('div', { 'class': 'ma-ctls eq-fila' }); c.appendChild(e1);
    var s3 = lliscador(e1, 'a₃', -2, 2, 1, 1, dibuixa), s2 = lliscador(e1, 'a₂', -5, 5, 1, -3, dibuixa), s1 = lliscador(e1, 'a₁', -6, 6, 1, 0, dibuixa), s0 = lliscador(e1, 'a₀', -8, 8, 1, 4, dibuixa);
    var e2 = el('div', { 'class': 'ma-ctls' }); c.appendChild(e2);
    var sa = lliscador(e2, 'a', -4, 4, 1, 2, dibuixa);
    var rf = el('div', { 'class': 'eq-enun' }); box.appendChild(rf);
    var svg = document.createElementNS(NS, 'svg'); svg.setAttribute('class', 'ma-svg'); box.appendChild(svg);
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function dibuixa() {
      var p = [s3.v, s2.v, s1.v, s0.v]; while (p.length > 1 && p[0] === 0) p.shift();
      var a = sa.v, d = ruffDades(p, a), R = d.res[d.res.length - 1], v = avalua(p, a);
      var div = 'x' + (a < 0 ? '+' + (-a) : (a ? '-' + a : ''));
      rf.innerHTML = '<p>$P(x)=' + ptex(p) + '$, ' + T('dividim entre', 'divide by', 'dividimos entre') + ' $' + div + '$:</p>' + ruffTex(p, [a]);
      km(rf);
      var Pl = Pla(svg, { x0: -5, x1: 5, y0: -12, y1: 12, ly: 4, ty: 2 });
      Pl.corba(function (t) { return avalua(p, t); });
      Pl.segment(a, 0, a, Math.max(-12, Math.min(12, v)), 'fe-asim');
      Pl.punt(a, v, '(' + a + ', ' + fmt(v) + ')', false, R === 0 ? 'fe-punt-v' : 'fe-punt');
      var txt = T('Residu de Ruffini', 'Ruffini remainder', 'Resto de Ruffini') + ' $R=' + R + '$ · ' + T('valor numèric', 'value', 'valor numérico') + ' $P(' + a + ')=' + substitucio(p, a) + '=' + v + '$. ';
      txt += R === 0 ? '<span class="ma-bien">' + T('Residu 0: $' + div + '$ és un factor i $' + a + '$ és una arrel (la gràfica talla l\'eix x).', 'Remainder 0: $' + div + '$ is a factor and $' + a + '$ is a root (the graph crosses the x-axis).', 'Resto 0: $' + div + '$ es un factor y $' + a + '$ es una raíz (la gráfica corta el eje x).') + '</span>'
        : T('Són el mateix nombre: és l\'altura del punt de la gràfica.', 'They are the same number: the height of the point on the graph.', 'Son el mismo número: es la altura del punto de la gráfica.');
      out.innerHTML = '<p>' + txt + '</p>'; km(out);
    }
    dibuixa();
  }

  // ─── 5. Factoritzar: provar els divisors del terme independent ─────────
  function appFactor(box) {
    var ctl = el('div', { 'class': 'ma-ctls' }); box.appendChild(ctl);
    boto(ctl, T('Un polinomi nou', 'New polynomial', 'Un polinomio nuevo'), nou);
    var enun = el('div', { 'class': 'eq-enun' }); box.appendChild(enun);
    var cand = el('div', { 'class': 'pl-cand' }); box.appendChild(cand);
    var rf = el('div', { 'class': 'eq-enun' }); box.appendChild(rf);
    var svg = document.createElementNS(NS, 'svg'); svg.setAttribute('class', 'ma-svg'); box.appendChild(svg);
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    var P, cur, trobades, n = 0;
    var PRE = [[1, -1, -2], [-1, 3, 6], [1, 2, -3, -4], [-2, 1, 1, 3], [2, 2, -1]];
    function nou() {
      var r = n < PRE.length ? PRE[n] : (function () { var g = rand(2, 4), rr = []; for (var i = 0; i < g; i++) rr.push(randNo0(-4, 4)); return rr; })(); n++;
      P = [1]; r.forEach(function (x) { P = mult(P, [1, -x]); });
      cur = P.slice(); trobades = [];
      enun.innerHTML = '<p>' + T('Factoritza', 'Factorise', 'Factoriza') + ' $P(x)=' + ptex(P) + '$. ' + T('Les arrels enteres són divisors de', 'Integer roots divide', 'Las raíces enteras son divisores de') + ' $' + P[P.length - 1] + '$:</p>';
      km(enun);
      cand.innerHTML = '';
      divisors(P[P.length - 1]).forEach(function (dv) { boto(cand, (dv > 0 ? '+' : '−') + Math.abs(dv), function () { prova(dv, this); }); });
      pinta(T('Prova un candidat.', 'Try a candidate.', 'Prueba un candidato.'));
    }
    function mult(a, b) { var r = []; for (var i = 0; i < a.length + b.length - 1; i++) r.push(0); a.forEach(function (x, i) { b.forEach(function (y, j) { r[i + j] += x * y; }); }); return r; }
    function factors() {
      var cnt = {}; trobades.forEach(function (a) { cnt[a] = (cnt[a] || 0) + 1; });
      var s = Object.keys(cnt).map(Number).sort(function (x, y) { return x - y; }).map(function (a) { return '(x' + (a < 0 ? '+' + (-a) : '-' + a) + ')' + (cnt[a] > 1 ? '^{' + cnt[a] + '}' : ''); }).join('');
      var lead = cur.length === 1 ? cur[0] : null;
      return (lead === -1 ? '-' : (lead !== null && lead !== 1 ? lead : '')) + s + (cur.length > 1 ? '(' + ptex(cur) + ')' : '');
    }
    function pinta(txt) {
      rf.innerHTML = trobades.length ? ruffTex(P, trobades) + '<p>$P(x)=' + factors() + '$</p>' : '';
      km(rf);
      var Pl = Pla(svg, { x0: -5, x1: 5, y0: -12, y1: 12, ly: 4, ty: 2 });
      Pl.corba(function (t) { return avalua(P, t); });
      trobades.forEach(function (a) { Pl.punt(a, 0, String(a), false, 'fe-punt-v', true); });
      out.innerHTML = '<p>' + txt + '</p>'; km(out);
    }
    function prova(a, b) {
      if (cur.length === 1) return;
      var d = ruffDades(cur, a), R = d.res[d.res.length - 1];
      if (R !== 0) { b.classList.add('ko'); pinta('$' + a + '$: ' + T('el residu és', 'the remainder is', 'el resto es') + ' $' + R + '\\neq0$. ' + T('No és arrel del que queda.', 'It is not a root of what is left.', 'No es raíz de lo que queda.')); return; }
      b.classList.add('ok'); trobades.push(a); cur = d.res.slice(0, -1);
      var fi = cur.length === 1;
      pinta('<span class="ma-bien">$' + a + '$ ' + T('és arrel: residu 0.', 'is a root: remainder 0.', 'es raíz: resto 0.') + '</span> ' + (fi ? '<b>' + T('Factorització acabada.', 'Fully factorised.', 'Factorización acabada.') + '</b>' : T('Continua amb el quocient (una arrel es pot repetir: torna-la a provar).', 'Carry on with the quotient (a root can repeat: try it again).', 'Sigue con el cociente (una raíz se puede repetir: vuelve a probarla).')));
      if (!fi) cand.querySelectorAll('button').forEach(function (x) { x.classList.remove('ko'); });
    }
    nou();
  }

  // ─── 6. Fraccions algebraiques: simplificar i els forats ───────────────
  function appForats(box) {
    var FR = [
      { o: '\\dfrac{x^2-4}{x-2}', f: '\\dfrac{(x+2)(x-2)}{x-2}', s: 'x+2', fn: function (x) { return x + 2; }, forats: [2], asim: [], ex: 'x\\neq2' },
      { o: '\\dfrac{x^2-1}{x^2+x}', f: '\\dfrac{(x+1)(x-1)}{x(x+1)}', s: '\\dfrac{x-1}{x}', fn: function (x) { return (x - 1) / x; }, forats: [-1], asim: [0], ex: 'x\\neq0,\\ x\\neq-1' },
      { o: '\\dfrac{x^3-x}{x^2-x}', f: '\\dfrac{x(x-1)(x+1)}{x(x-1)}', s: 'x+1', fn: function (x) { return x + 1; }, forats: [0, 1], asim: [], ex: 'x\\neq0,\\ x\\neq1' },
      { o: '\\dfrac{x^2-9}{x^2-6x+9}', f: '\\dfrac{(x+3)(x-3)}{(x-3)^2}', s: '\\dfrac{x+3}{x-3}', fn: function (x) { return (x + 3) / (x - 3); }, forats: [], asim: [3], ex: 'x\\neq3' },
      { o: '\\left(1+\\dfrac1x\\right)\\cdot\\dfrac{x}{x+1}', f: '\\dfrac{x+1}{x}\\cdot\\dfrac{x}{x+1}', s: '1', fn: function () { return 1; }, forats: [0, -1], asim: [], ex: 'x\\neq0,\\ x\\neq-1' }
    ];
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var tria = seleccio(c, T('Fracció', 'Fraction', 'Fracción'), FR.map(function (f, i) { return String(i + 1) + '. ' + ['(x²−4)/(x−2)', '(x²−1)/(x²+x)', '(x³−x)/(x²−x)', '(x²−9)/(x²−6x+9)', '(1 + 1/x)·x/(x+1)'][i]; }), dibuixa);
    var enun = el('div', { 'class': 'eq-enun' }); box.appendChild(enun);
    var svg = document.createElementNS(NS, 'svg'); svg.setAttribute('class', 'ma-svg'); box.appendChild(svg);
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function dibuixa() {
      var f = FR[+tria.value];
      enun.innerHTML = '<div class="math-block">$$' + f.o + '=' + f.f + '=' + f.s + '\\qquad(' + f.ex + ')$$</div>'; km(enun);
      var Pl = Pla(svg, { x0: -5, x1: 5, y0: -6, y1: 6 });
      f.asim.forEach(function (a) { Pl.vertical(a); });
      Pl.corba(f.fn);
      f.forats.forEach(function (a) { Pl.punt(a, f.fn(a), '', true); });
      var txt = f.forats.length ? T('Els forats', 'The holes', 'Los agujeros') + ' (' + f.forats.map(function (a) { return 'x = ' + fmt(a); }).join(', ') + ') ' + T('són els factors tatxats: la fracció original no hi existeix, encara que la simplificada sí.', 'are the cancelled factors: the original fraction does not exist there, even though the simplified one does.', 'son los factores tachados: la fracción original no existe ahí, aunque la simplificada sí.') : T('No queda cap forat: el factor $(x-3)$ no desapareix del tot del denominador.', 'There is no hole: the factor $(x-3)$ does not disappear completely from the denominator.', 'No queda ningún agujero: el factor $(x-3)$ no desaparece del todo del denominador.');
      if (f.asim.length) txt += ' ' + T('On el denominador simplificat val 0 (línia de punts), la gràfica s\'escapa cap amunt o cap avall.', 'Where the simplified denominator is 0 (dotted line), the graph shoots up or down.', 'Donde el denominador simplificado vale 0 (línea de puntos), la gráfica se escapa hacia arriba o hacia abajo.');
      out.innerHTML = '<p>' + txt + '</p>'; km(out);
    }
    dibuixa();
  }

  var APPS = { valor: appValor, notables: appNotables, ruffini: appRuffini, residu: appResidu, factor: appFactor, forats: appForats };
  function inicia() {
    document.querySelectorAll('.mini-app[data-app]').forEach(function (box) {
      var f = APPS[box.getAttribute('data-app')];
      try { if (f) f(box); } catch (e) { box.textContent = T('No s\'ha pogut carregar la mini-app.', 'The mini-app could not be loaded.', 'No se ha podido cargar la mini-app.'); }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', inicia); else inicia();
})();
