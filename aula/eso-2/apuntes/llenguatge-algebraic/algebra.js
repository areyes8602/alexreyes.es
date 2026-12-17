/* Mini-apps de la teoria de la unitat «Llenguatge algebraic» (2n ESO).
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
  // ─── Termes {c, x, y}: coeficient i exponents de x i de y ─────────────────
  var SUP = { 0: '\u2070', 1: '\u00b9', 2: '\u00b2', 3: '\u00b3', 4: '\u2074', 5: '\u2075', 6: '\u2076', 7: '\u2077', 8: '\u2078', 9: '\u2079' };
  // La part literal en LaTeX: x^2y
  function litTex(t) {
    var s = '';
    if (t.x) s += 'x' + (t.x > 1 ? '^{' + t.x + '}' : '');
    if (t.y) s += 'y' + (t.y > 1 ? '^{' + t.y + '}' : '');
    return s;
  }
  // Un terme amb el seu signe; primer = sense el + de davant.
  function termTex(t, primer) {
    if (!t.c) return '';
    var l = litTex(t), a = Math.abs(t.c);
    var cos = l ? (a === 1 ? '' : a) + l : String(a);
    return (t.c < 0 ? '-' : (primer ? '' : '+')) + cos;
  }
  function polTex(ts) { var s = ''; ts.forEach(function (t) { s += termTex(t, s === ''); }); return s || '0'; }
  // Text pla (per als menús): 3x² − 5x + 1
  function polTxt(ts) {
    var s = '';
    ts.forEach(function (t) {
      if (!t.c) return;
      var a = Math.abs(t.c), l = (t.x ? 'x' + (t.x > 1 ? SUP[t.x] : '') : '') + (t.y ? 'y' + (t.y > 1 ? SUP[t.y] : '') : '');
      var cos = l ? (a === 1 ? '' : a) + l : String(a);
      s += s === '' ? (t.c < 0 ? '\u2212' : '') + cos : (t.c < 0 ? ' \u2212 ' : ' + ') + cos;
    });
    return s || '0';
  }
  function barreja(a) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function svgNou(box, cls, vb) { var s = document.createElementNS(NS, 'svg'); s.setAttribute('class', 'ma-svg ' + cls); s.setAttribute('viewBox', vb); box.appendChild(s); return s; }
  function svgAdd(svg, tag, at, txt) { var e = document.createElementNS(NS, tag); for (var k in at) e.setAttribute(k, at[k]); if (txt !== undefined) e.textContent = txt; svg.appendChild(e); return e; }
  function buida(svg) { while (svg.firstChild) svg.removeChild(svg.firstChild); }

  // ─── 1. Del llenguatge verbal a l'algebraic ──────────────────────────────
  function appTraduir(box) {
    var F = [
      ['El doble d\'un nombre', 'The double of a number', 'El doble de un número', '2x', ['x^2', 'x+2']],
      ['El quadrat d\'un nombre', 'The square of a number', 'El cuadrado de un número', 'x^2', ['2x', 'x+2']],
      ['Un nombre augmentat en cinc unitats', 'A number increased by five', 'Un número aumentado en cinco unidades', 'x+5', ['5x', 'x-5']],
      ['La meitat d\'un nombre menys tres', 'Half a number minus three', 'La mitad de un número menos tres', '\\dfrac{x}{2}-3', ['\\dfrac{x-3}{2}', '2x-3']],
      ['Un nombre menys tres, tot dividit entre dos', 'A number minus three, all divided by two', 'Un número menos tres, todo dividido entre dos', '\\dfrac{x-3}{2}', ['\\dfrac{x}{2}-3', '\\dfrac{x}{2-3}']],
      ['El triple d\'un nombre més el seu quadrat', 'Three times a number plus its square', 'El triple de un número más su cuadrado', '3x+x^2', ['(3x)^2', '3(x+x^2)']],
      ['El quadrat del triple d\'un nombre', 'The square of three times a number', 'El cuadrado del triple de un número', '(3x)^2', ['3x^2', '3+x^2']],
      ['Dos nombres consecutius', 'Two consecutive numbers', 'Dos números consecutivos', 'x\\ \\text{i}\\ x+1', ['x\\ \\text{i}\\ 2x', 'x\\ \\text{i}\\ x+2']],
      ['Un nombre parell', 'An even number', 'Un número par', '2x', ['2x+1', 'x+2']],
      ['Un nombre senar', 'An odd number', 'Un número impar', '2x+1', ['2x', 'x+1']],
      ['La suma de dos nombres', 'The sum of two numbers', 'La suma de dos números', 'x+y', ['2x', 'xy']],
      ['El producte de dos nombres', 'The product of two numbers', 'El producto de dos números', 'x\\cdot y', ['x+y', 'x^2']],
      ['La suma dels quadrats de dos nombres', 'The sum of the squares of two numbers', 'La suma de los cuadrados de dos números', 'x^2+y^2', ['(x+y)^2', '2x+2y']],
      ['El quadrat de la suma de dos nombres', 'The square of the sum of two numbers', 'El cuadrado de la suma de dos números', '(x+y)^2', ['x^2+y^2', '2(x+y)']],
      ['El perímetre d\'un quadrat de costat x', 'The perimeter of a square of side x', 'El perímetro de un cuadrado de lado x', '4x', ['x^2', 'x+4']],
      ['L\'àrea d\'un quadrat de costat x', 'The area of a square of side x', 'El área de un cuadrado de lado x', 'x^2', ['4x', '2x']],
      ['L\'edat d\'aquí a 5 anys d\'algú que ara té x anys', 'The age in 5 years of someone who is x now', 'La edad dentro de 5 años de alguien que ahora tiene x años', 'x+5', ['x-5', '5x']],
      ['El preu de x llibretes de 2 € i un bolígraf d\'1 €', 'The price of x notebooks at €2 and one €1 pen', 'El precio de x libretas de 2 € y un bolígrafo de 1 €', '2x+1', ['3x', '2(x+1)']]
    ];
    var ordre = barreja(F.map(function (f, i) { return i; })), k = 0, encerts = 0, fets = 0, respost = false;
    var enun = el('p', { 'class': 'al-enun' }); box.appendChild(enun);
    var ops = el('div', { 'class': 'al-tr-op' }); box.appendChild(ops);
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    var ctl = el('div', { 'class': 'ma-ctls' }); box.appendChild(ctl);
    boto(ctl, T('Una altra', 'Another one', 'Otra'), function () { k = (k + 1) % ordre.length; posa(); });
    function txtY(s) { return s.replace('\\text{i}', '\\text{' + T('i', 'and', 'y') + '}'); }
    function posa() {
      var f = F[ordre[k]]; respost = false;
      enun.innerHTML = '<b>' + T(f[0], f[1], f[2]) + '</b>';
      ops.innerHTML = '';
      barreja([f[3]].concat(f[4])).forEach(function (o) {
        var b = boto(ops, '$' + txtY(o) + '$', function () {
          if (respost) return;
          respost = true; fets++;
          if (o === f[3]) { encerts++; b.classList.add('ok'); out.innerHTML = '<p><span class="ma-bien">' + T('Correcte!', 'Correct!', '¡Correcto!') + '</span> ' + marcador() + '</p>'; }
          else {
            b.classList.add('ko');
            ops.querySelectorAll('button').forEach(function (x) { if (x.getAttribute('data-o') === f[3]) x.classList.add('ok'); });
            out.innerHTML = '<p>' + T('No és aquesta: la bona és', 'Not this one: the right one is', 'No es esta: la buena es') + ' $' + txtY(f[3]) + '$. ' + marcador() + '</p>';
          }
          km(out);
        });
        b.setAttribute('data-o', o);
      });
      out.innerHTML = '<p>' + T('Tria l\'expressió algebraica que diu el mateix.', 'Choose the algebraic expression that says the same.', 'Elige la expresión algebraica que dice lo mismo.') + '</p>';
      km(ops);
    }
    function marcador() { return T('Portes', 'Score:', 'Llevas') + ' ' + encerts + '/' + fets + '.'; }
    posa();
  }

  // ─── 2. Un monomi: parts, grau i valor numèric ───────────────────────────
  function appMonomi(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var C = lliscador(c, T('coeficient', 'coefficient', 'coeficiente'), -6, 6, 1, -5, dibuixa, true);
    var M = lliscador(c, T('exponent de x', 'exponent of x', 'exponente de x'), 0, 4, 1, 2, dibuixa);
    var N = lliscador(c, T('exponent de y', 'exponent of y', 'exponente de y'), 0, 3, 1, 1, dibuixa);
    var c2 = el('div', { 'class': 'ma-ctls' }); box.appendChild(c2);
    var X = lliscador(c2, 'x', -3, 3, 1, 2, dibuixa), Y = lliscador(c2, 'y', -3, 3, 1, -1, dibuixa);
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function pot(v, e) { var b = v < 0 ? '(' + v + ')' : String(v); return e === 1 ? b : b + '^{' + e + '}'; }
    function dibuixa() {
      var t = { c: C.v, x: M.v, y: N.v }, l = litTex(t);
      var co = l ? (t.c === 1 ? '' : (t.c === -1 ? '-' : t.c)) : t.c;
      var mon = '\\textcolor{#16a34a}{' + co + '}\\textcolor{#ca8a04}{' + l + '}';
      var g = t.x + t.y, gs = [];
      if (t.x) gs.push(String(t.x)); if (t.y) gs.push(String(t.y));
      var s = '<p class="al-pas">$$' + mon + '$$</p>';
      s += '<p class="al-pas"><span class="al-coef">' + T('Coeficient', 'Coefficient', 'Coeficiente') + '</span>: $' + t.c + '$' + (Math.abs(t.c) === 1 && l ? ' (' + T('l\'1 no s\'escriu', 'the 1 is not written', 'el 1 no se escribe') + ')' : '') + ' · ';
      s += '<span class="al-lit">' + T('Part literal', 'Literal part', 'Parte literal') + '</span>: ' + (l ? '$' + l + '$' : T('no en té', 'none', 'no tiene')) + '</p>';
      s += '<p class="al-pas">' + T('Grau', 'Degree', 'Grado') + ': ' + (gs.length > 1 ? '$' + gs.join('+') + '=' + g + '$' : '$' + g + '$') + (g === 0 ? ' (' + T('és un nombre sol', 'it is just a number', 'es un número solo') + ')' : '') + '</p>';
      var sub = String(t.c), v = t.c;
      if (t.x) { sub += '\\cdot ' + pot(X.v, t.x); v *= Math.pow(X.v, t.x); }
      if (t.y) { sub += '\\cdot ' + pot(Y.v, t.y); v *= Math.pow(Y.v, t.y); }
      s += '<p class="al-pas">' + T('Valor numèric', 'Numerical value', 'Valor numérico') + (l ? ' (' + [t.x ? 'x = ' + X.v : '', t.y ? 'y = ' + Y.v : ''].filter(Boolean).join(', ') + ')' : '') + ': $' + sub + '=' + v + '$</p>';
      out.innerHTML = s; km(out);
    }
    dibuixa();
  }

  // ─── 3. Fitxes algebraiques: reduir agrupant els semblants ───────────────
  function appFitxes(box) {
    var PS = [
      [{ c: 3, x: 1 }, { c: 2 }, { c: -1, x: 1 }, { c: 4 }],
      [{ c: 2, x: 2 }, { c: 3, x: 1 }, { c: -1, x: 2 }, { c: -5, x: 1 }, { c: 1 }],
      [{ c: -2, x: 2 }, { c: 4, x: 1 }, { c: 3, x: 2 }, { c: -3 }, { c: -4, x: 1 }, { c: 5 }],
      [{ c: 5, x: 1 }, { c: -3 }, { c: -2, x: 1 }, { c: -1, x: 2 }, { c: 2, x: 2 }, { c: 3 }],
      [{ c: 1, x: 2 }, { c: -2, x: 1 }, { c: 3, x: 2 }, { c: 2, x: 1 }, { c: -4 }]
    ];
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var tria = seleccio(c, T('Expressió', 'Expression', 'Expresión'), PS.map(polTxt), function () { agrupat = false; dibuixa(); });
    var bt = boto(c, T('Agrupa els semblants', 'Group like terms', 'Agrupa los semejantes'), function () { agrupat = !agrupat; dibuixa(); });
    var svg = svgNou(box, 'al-fx', '0 0 520 200');
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    var agrupat = false;
    var MIDA = { 2: [40, 40], 1: [14, 40], 0: [14, 14] }, CL = { 2: 'fx-x2', 1: 'fx-x', 0: 'fx-1' }, NOM = { 2: 'x²', 1: 'x', 0: '1' };
    function fitxa(x, y, g, neg, anul) {
      var m = MIDA[g];
      svgAdd(svg, 'rect', { x: x, y: y + (40 - m[1]), width: m[0], height: m[1], rx: 2, 'class': (neg ? 'fx-neg' : CL[g]) + (anul ? ' fx-anul' : '') });
      if (g === 2) svgAdd(svg, 'text', { x: x + 20, y: y + 24, 'class': 'fx-t', 'text-anchor': 'middle' }, (neg ? '−' : '') + 'x²');
      return m[0] + 4;
    }
    function dibuixa() {
      var P = PS[+tria.value]; buida(svg);
      bt.textContent = agrupat ? T('Torna a barrejar', 'Mix them again', 'Vuelve a mezclar') : T('Agrupa els semblants', 'Group like terms', 'Agrupa los semejantes');
      var txt;
      if (!agrupat) {
        var x = 8, y = 12;
        P.forEach(function (t) {
          var g = t.x || 0, n = Math.abs(t.c), w = n * (MIDA[g][0] + 4);
          if (x + w > 512 && x > 8) { x = 8; y += 52; }
          for (var i = 0; i < n; i++) x += fitxa(x, y, g, t.c < 0, false);
          x += 14;
        });
        svg.setAttribute('viewBox', '0 0 520 ' + (y + 52));
        txt = '$' + polTex(P) + '$. ' + T('Cada fitxa és un terme: el quadrat gran és $x^2$, la barra és $x$ i el quadradet és $1$; les vermelles són negatives.', 'Each tile is a term: the big square is $x^2$, the bar is $x$ and the small square is $1$; the red ones are negative.', 'Cada ficha es un término: el cuadrado grande es $x^2$, la barra es $x$ y el cuadradito es $1$; las rojas son negativas.');
      } else {
        var res = [], fila = 0;
        [2, 1, 0].forEach(function (g) {
          var pos = 0, neg = 0;
          P.forEach(function (t) { if ((t.x || 0) === g) { if (t.c > 0) pos += t.c; else neg -= t.c; } });
          if (!pos && !neg) return;
          var y = 12 + fila * 52, x = 52, par = Math.min(pos, neg);
          svgAdd(svg, 'text', { x: 8, y: y + 25, 'class': 'ch-txt' }, NOM[g] + ':');
          for (var i = 0; i < pos; i++) x += fitxa(x, y, g, false, i < par);
          x += 10;
          for (var j = 0; j < neg; j++) x += fitxa(x, y, g, true, j < par);
          var r = pos - neg;
          svgAdd(svg, 'text', { x: 512, y: y + 25, 'class': 'ch-txt', 'text-anchor': 'end' }, (r ? (r > 0 ? '' : '−') + (Math.abs(r) === 1 && g ? '' : Math.abs(r)) + (g ? NOM[g] : '') : '0'));
          if (r) res.push({ c: r, x: g });
          fila++;
        });
        svg.setAttribute('viewBox', '0 0 520 ' + (12 + fila * 52 + 4));
        txt = T('Una fitxa positiva i una de negativa del mateix tipus s\'anul·len (les apagades). Queda', 'A positive and a negative tile of the same kind cancel out (the faded ones). What is left is', 'Una ficha positiva y una negativa del mismo tipo se anulan (las apagadas). Queda') + ' $' + polTex(P) + '=' + polTex(res) + '$. ' + T('Només es poden sumar fitxes iguals: les $x^2$ amb les $x^2$, les $x$ amb les $x$ i els nombres amb els nombres.', 'Only identical tiles can be added: $x^2$ with $x^2$, $x$ with $x$ and numbers with numbers.', 'Solo se pueden sumar fichas iguales: las $x^2$ con las $x^2$, las $x$ con las $x$ y los números con los números.');
      }
      out.innerHTML = '<p>' + txt + '</p>'; km(out);
    }
    dibuixa();
  }

  // ─── 4. L'àrea d'un rectangle: producte de polinomis ─────────────────────
  function appArea(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var A = lliscador(c, 'a', 1, 3, 1, 2, dibuixa), B = lliscador(c, 'b', 0, 4, 1, 3, dibuixa);
    var C = lliscador(c, 'c', 1, 2, 1, 1, dibuixa), D = lliscador(c, 'd', 0, 4, 1, 2, dibuixa);
    var c2 = el('div', { 'class': 'ma-ctls' }); box.appendChild(c2);
    var X = lliscador(c2, 'x', 1, 5, 1, 3, dibuixa);
    var svg = svgNou(box, 'al-ar', '0 0 460 260');
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function bin(p, q) { return (p === 1 ? '' : p) + 'x' + (q ? '+' + q : ''); }
    function dibuixa() {
      var a = A.v, b = B.v, cc = C.v, d = D.v, xv = X.v; buida(svg);
      var W = a * xv + b, H = cc * xv + d, u = Math.min(400 / W, 210 / H), x0 = 40, y0 = 26;
      // costats
      var xs = [], ys = [];
      for (var i = 0; i < a; i++) xs.push(['x', xv]); for (var j = 0; j < b; j++) xs.push(['1', 1]);
      for (var k = 0; k < cc; k++) ys.push(['x', xv]); for (var m = 0; m < d; m++) ys.push(['1', 1]);
      var py = y0;
      ys.forEach(function (yy) {
        var px = x0;
        xs.forEach(function (xx) {
          var t = xx[0] === 'x' && yy[0] === 'x' ? 'x²' : (xx[0] === 'x' || yy[0] === 'x' ? 'x' : '1');
          var cls = t === 'x²' ? 'ar-a' : (t === 'x' ? 'ar-b' : 'ar-c');
          svgAdd(svg, 'rect', { x: px, y: py, width: xx[1] * u, height: yy[1] * u, 'class': cls });
          if (xx[1] * u > 16 && yy[1] * u > 14) svgAdd(svg, 'text', { x: px + xx[1] * u / 2, y: py + yy[1] * u / 2 + 4, 'class': 'ar-t', 'text-anchor': 'middle' }, t);
          px += xx[1] * u;
        });
        py += yy[1] * u;
      });
      svgAdd(svg, 'text', { x: x0 + W * u / 2, y: y0 - 8, 'class': 'ch-txt', 'text-anchor': 'middle' }, bin(a, b));
      svgAdd(svg, 'text', { x: x0 - 6, y: y0 + H * u / 2 + 4, 'class': 'ch-txt', 'text-anchor': 'end' }, bin(cc, d));
      var P = [{ c: a * cc, x: 2 }, { c: a * d + b * cc, x: 1 }, { c: b * d }];
      var prod = '(' + bin(a, b) + ')(' + bin(cc, d) + ')';
      var parts = [(a * cc === 1 ? '' : a * cc) + 'x^2'];
      if (d) parts.push((a * d === 1 ? '' : a * d) + 'x'); if (b) parts.push((b * cc === 1 ? '' : b * cc) + 'x'); if (b && d) parts.push(String(b * d));
      var v = a * cc * xv * xv + (a * d + b * cc) * xv + b * d;
      var s = '<p>$$' + prod + '=' + parts.join('+') + '=' + polTex(P) + '$$</p>';
      s += '<p>' + T('Cada rectangle petit és un dels productes: blau $x\\cdot x=x^2$, verd $x\\cdot 1=x$, groc $1\\cdot1=1$. ', 'Each small rectangle is one of the products: blue $x\\cdot x=x^2$, green $x\\cdot 1=x$, yellow $1\\cdot1=1$. ', 'Cada rectángulo pequeño es uno de los productos: azul $x\\cdot x=x^2$, verde $x\\cdot 1=x$, amarillo $1\\cdot1=1$. ');
      s += T('Amb', 'With', 'Con') + ' $x=' + xv + '$: ' + T('els costats fan', 'the sides are', 'los lados miden') + ' $' + W + '$ ' + T('i', 'and', 'y') + ' $' + H + '$, ' + T('i l\'àrea', 'and the area is', 'y el área') + ' $' + W + '\\cdot' + H + '=' + W * H + '$; ' + T('el polinomi dona el mateix', 'the polynomial gives the same', 'el polinomio da lo mismo') + ': $' + v + '$.</p>';
      out.innerHTML = s; km(out);
    }
    dibuixa();
  }

  // ─── 5. Productes notables amb àrees ─────────────────────────────────────
  function appNotables(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var tria = seleccio(c, T('Producte', 'Product', 'Producto'), ['(a + b)²', '(a − b)²', '(a + b)(a − b)'], dibuixa);
    var A = lliscador(c, 'a', 3, 8, 1, 5, dibuixa), B = lliscador(c, 'b', 1, 4, 1, 2, dibuixa);
    var svg = svgNou(box, 'pl-nt', '0 0 420 230');
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function add(tag, at) { return svgAdd(svg, tag, at); }
    function rect(x, y, w, h, cls, t) { add('rect', { x: x, y: y, width: w, height: h, 'class': cls }); if (t && w > 18 && h > 14) { var e = add('text', { x: x + w / 2, y: y + h / 2 + 4, 'class': 'ch-txt nt-t', 'text-anchor': 'middle' }); e.textContent = t; } }
    function lab(x, y, t) { var e = add('text', { x: x, y: y, 'class': 'ch-txt', 'text-anchor': 'middle' }); e.textContent = t; }
    function dibuixa() {
      var a = A.v, b = B.v, k = +tria.value; if (b >= a) { b = a - 1; B.set(b); }
      buida(svg);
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
        lab(x0 + a * u / 2, y0 + a * u + 14, 'a² − b²');
        var x1 = 230;
        rect(x1, y0 + b * u, a * u, (a - b) * u, 'nt-a', ''); rect(x1 + a * u, y0 + b * u, b * u, (a - b) * u, 'nt-ab', '');
        lab(x1 + (a + b) * u / 2, y0 + b * u - 4, 'a + b'); lab(x1 - 18, y0 + b * u + (a - b) * u / 2 + 4, 'a − b');
        txt = T('La tira ambre de la dreta és la que sobra a dalt del quadrat (sense el $b^2$): girada, fa un rectangle $(a+b)\\times(a-b)$. ', 'The amber strip on the right is what is left above the square (without $b^2$): turned, it makes an $(a+b)\\times(a-b)$ rectangle. ', 'La tira ámbar de la derecha es la que sobra arriba del cuadrado (sin el $b^2$): girada, forma un rectángulo $(a+b)\\times(a-b)$. ') + '$(' + a + '+' + b + ')(' + a + '-' + b + ')=' + (a + b) * (a - b) + '=' + a * a + '-' + b * b + '$.';
      }
      out.innerHTML = '<p>' + txt + '</p>'; km(out);
    }
    dibuixa();
  }

  // ─── 6. Extreure factor comú, pas a pas ──────────────────────────────────
  function appFactor(box) {
    var PS = [
      [{ c: 6, x: 2 }, { c: 9, x: 1 }],
      [{ c: 4, x: 3 }, { c: -8, x: 2 }, { c: 12, x: 1 }],
      [{ c: 10, x: 2, y: 1 }, { c: -15, x: 1, y: 2 }],
      [{ c: 3, x: 4 }, { c: 6, x: 3 }, { c: -9, x: 2 }],
      [{ c: 8, x: 2, y: 2 }, { c: 12, x: 1, y: 3 }, { c: -4, x: 1, y: 2 }],
      [{ c: 5, x: 1 }, { c: 5 }]
    ];
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var tria = seleccio(c, T('Polinomi', 'Polynomial', 'Polinomio'), PS.map(polTxt), function () { k = 0; pinta(); });
    var ctl = el('div', { 'class': 'ma-ctls' }); box.appendChild(ctl);
    boto(ctl, T('Pas següent', 'Next step', 'Paso siguiente'), function () { if (k < 4) k++; pinta(); });
    boto(ctl, T('Tot', 'All steps', 'Todo'), function () { k = 4; pinta(); });
    boto(ctl, T('Torna a començar', 'Start again', 'Vuelve a empezar'), function () { k = 0; pinta(); });
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    var k = 0;
    function pinta() {
      var P = PS[+tria.value];
      var g = P.reduce(function (s, t) { return gcd(s, t.c); }, 0);
      var mx = Math.min.apply(null, P.map(function (t) { return t.x || 0; })), my = Math.min.apply(null, P.map(function (t) { return t.y || 0; }));
      var F = { c: g, x: mx, y: my }, Ft = termTex(F, true);
      var dins = P.map(function (t) { return { c: t.c / g, x: (t.x || 0) - mx, y: (t.y || 0) - my }; });
      var s = '<p class="al-pas">$$' + polTex(P) + '$$</p>';
      if (k >= 1) s += '<p class="al-pas"><b>1.</b> ' + T('El MCD dels coeficients', 'The GCD of the coefficients', 'El MCD de los coeficientes') + ' $' + P.map(function (t) { return Math.abs(t.c); }).join(',\\ ') + '$ ' + T('és', 'is', 'es') + ' $' + g + '$.</p>';
      if (k >= 2) {
        var ls = [];
        if (mx) ls.push('$x$ ' + T('surt a tots els termes; el menor exponent és', 'is in every term; the lowest exponent is', 'sale en todos los términos; el menor exponente es') + ' $' + mx + '$');
        else ls.push('$x$ ' + T('no surt a tots els termes: no va al factor comú', 'is not in every term: it does not go in the common factor', 'no sale en todos los términos: no va al factor común'));
        if (P.some(function (t) { return t.y; })) ls.push(my ? '$y$ ' + T('surt a tots; el menor exponent és', 'is in all of them; the lowest exponent is', 'sale en todos; el menor exponente es') + ' $' + my + '$' : '$y$ ' + T('no surt a tots', 'is not in all of them', 'no sale en todos'));
        s += '<p class="al-pas"><b>2.</b> ' + ls.join('; ') + '. ' + T('Factor comú', 'Common factor', 'Factor común') + ': $' + Ft + '$.</p>';
      }
      if (k >= 3) s += '<p class="al-pas"><b>3.</b> ' + T('Dividim cada terme entre el factor comú:', 'We divide each term by the common factor:', 'Dividimos cada término entre el factor común:') + ' ' + P.map(function (t, i) { return '$' + termTex(t, true) + ':' + (F.x || F.y ? '(' + Ft + ')' : Ft) + '=' + termTex(dins[i], true) + '$'; }).join(';&nbsp;&nbsp; ') + '</p>';
      if (k >= 4) {
        s += '<p class="al-pas"><b>4.</b> $$' + polTex(P) + '=' + Ft + '\\left(' + polTex(dins) + '\\right)$$</p>';
        s += '<p class="al-pas"><span class="ma-bien">' + T('Comprovació', 'Check', 'Comprobación') + '</span>: ' + T('multiplicant', 'multiplying', 'multiplicando') + ' $' + Ft + '$ ' + T('per cada terme del parèntesi tornem a tenir el polinomi.', 'by each term in the brackets we get the polynomial back.', 'por cada término del paréntesis volvemos a tener el polinomio.') + '</p>';
      }
      if (k < 4) s += '<p><i>' + T('Prem «Pas següent».', 'Press «Next step».', 'Pulsa «Paso siguiente».') + '</i></p>';
      out.innerHTML = s; km(out);
    }
    pinta();
  }

  // ─── 7. Figures: perímetre i àrea en funció de x ─────────────────────────
  function appFigura(box) {
    var FG = [
      { nom: T('Marc d\'un quadre', 'Picture frame', 'Marco de un cuadro'),
        P: '4(x+4)=4x+16', A: '(x+4)^2-x^2=8x+16', p: function (x) { return 4 * x + 16; }, a: function (x) { return 8 * x + 16; },
        txtP: T('perímetre exterior', 'outer perimeter', 'perímetro exterior'), txtA: T('àrea del marc', 'area of the frame', 'área del marco') },
      { nom: T('Figura en forma de L', 'L-shaped figure', 'Figura en forma de L'),
        P: '2\\cdot 2x+2(x+3)=6x+6', A: '2x(x+3)-3x=2x^2+3x', p: function (x) { return 6 * x + 6; }, a: function (x) { return 2 * x * x + 3 * x; },
        txtP: T('perímetre', 'perimeter', 'perímetro'), txtA: T('àrea', 'area', 'área') },
      { nom: T('Jardí amb camí al voltant', 'Garden with a path around it', 'Jardín con camino alrededor'),
        P: '2(3x+2)+2(2x+2)=10x+8', A: '(3x+2)(2x+2)-3x\\cdot2x=10x+4', p: function (x) { return 10 * x + 8; }, a: function (x) { return 10 * x + 4; },
        txtP: T('perímetre exterior', 'outer perimeter', 'perímetro exterior'), txtA: T('àrea del camí', 'area of the path', 'área del camino') }
    ];
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var tria = seleccio(c, T('Figura', 'Figure', 'Figura'), FG.map(function (f) { return f.nom; }), dibuixa);
    var X = lliscador(c, 'x', 1, 6, 1, 3, dibuixa);
    var svg = svgNou(box, 'al-ar', '0 0 460 250');
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function r(x, y, w, h, cls) { svgAdd(svg, 'rect', { x: x, y: y, width: w, height: h, 'class': cls }); }
    function t(x, y, s, anc) { svgAdd(svg, 'text', { x: x, y: y, 'class': 'ch-txt', 'text-anchor': anc || 'middle' }, s); }
    function dibuixa() {
      var k = +tria.value, f = FG[k], xv = X.v; buida(svg);
      var x0 = 60, y0 = 24, u;
      if (k === 0) {
        u = 200 / (xv + 4);
        r(x0, y0, (xv + 4) * u, (xv + 4) * u, 'ar-fig'); r(x0 + 2 * u, y0 + 2 * u, xv * u, xv * u, 'ar-forat');
        t(x0 + (xv + 4) * u / 2, y0 - 6, 'x + 4'); t(x0 + (xv + 4) * u / 2, y0 + 2 * u + xv * u / 2 + 4, 'x');
        t(x0 + (xv + 4) * u + 8, y0 + u + 4, '2', 'start');
      } else if (k === 1) {
        u = Math.min(330 / (2 * xv), 200 / (xv + 3));
        var W = 2 * xv * u, H = (xv + 3) * u;
        svgAdd(svg, 'path', { d: 'M' + x0 + ',' + y0 + ' h' + (xv * u) + ' v' + (3 * u) + ' h' + (xv * u) + ' v' + (xv * u) + ' h' + (-W) + ' z', 'class': 'ar-fig' });
        t(x0 + W / 2, y0 + H + 16, '2x'); t(x0 - 6, y0 + H / 2 + 4, 'x + 3', 'end');
        t(x0 + xv * u / 2, y0 - 6, 'x'); t(x0 + xv * u + 6, y0 + 1.5 * u + 4, '3', 'start');
      } else {
        u = Math.min(330 / (3 * xv + 2), 200 / (2 * xv + 2));
        r(x0, y0, (3 * xv + 2) * u, (2 * xv + 2) * u, 'ar-fig'); r(x0 + u, y0 + u, 3 * xv * u, 2 * xv * u, 'ar-c');
        t(x0 + (3 * xv + 2) * u / 2, y0 - 6, '3x + 2'); t(x0 + (3 * xv + 2) * u / 2, y0 + u + xv * u + 4, '3x · 2x');
        t(x0 - 6, y0 + (xv + 1) * u + 4, '2x + 2', 'end'); t(x0 + (3 * xv + 2) * u + 8, y0 + u / 2 + 4, '1', 'start');
      }
      var Cap = function (q) { return q.charAt(0).toUpperCase() + q.slice(1); };
      var s = '<p>' + Cap(f.txtP) + ': $' + f.P + '$</p><p>' + Cap(f.txtA) + ': $' + f.A + '$</p>';
      s += '<p>' + T('Amb', 'With', 'Con') + ' $x=' + xv + '$: ' + f.txtP + ' $=' + f.p(xv) + '$, ' + f.txtA + ' $=' + f.a(xv) + '$. ' + T('El dibuix és a escala: mou $x$ i mira com creixen.', 'The drawing is to scale: move $x$ and see how they grow.', 'El dibujo está a escala: mueve $x$ y mira cómo crecen.') + '</p>';
      out.innerHTML = s; km(out);
    }
    dibuixa();
  }

  var APPS = { traduir: appTraduir, monomi: appMonomi, fitxes: appFitxes, area: appArea, notables: appNotables, factor: appFactor, figura: appFigura };
  function inicia() {
    document.querySelectorAll('.mini-app[data-app]').forEach(function (box) {
      var f = APPS[box.getAttribute('data-app')];
      try { if (f) f(box); } catch (e) { box.textContent = T('No s\'ha pogut carregar la mini-app.', 'The mini-app could not be loaded.', 'No se ha podido cargar la mini-app.'); }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', inicia); else inicia();
})();
