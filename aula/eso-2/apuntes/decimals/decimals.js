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
  // ─── Decimals: utilitats ──────────────────────────────────────────────
  // La coma decimal en català i castellà; el punt en anglès.
  var SEP = EN ? '.' : '{,}';
  function frTex(n, d) {
    if (d < 0) { n = -n; d = -d; }
    if (d === 1) return String(n);
    return (n < 0 ? '-' : '') + '\\dfrac{' + Math.abs(n) + '}{' + d + '}';
  }
  function simp(n, d) { var g = gcd(n, d); if (d < 0) g = -g; return [n / g, d / g]; }
  // Divisió llarga de n/d (n ≥ 0): part entera, xifres, on comença el període i quantes en té.
  function divideix(n, d) {
    var ent = Math.floor(n / d), r = n % d, xs = [], vist = {}, i = 0;
    while (r !== 0 && !(r in vist) && i < 80) { vist[r] = i; r *= 10; xs.push(Math.floor(r / d)); r = r % d; i++; }
    if (r === 0) return { ent: ent, xs: xs, ini: -1, per: 0 };
    return { ent: ent, xs: xs, ini: vist[r], per: xs.length - vist[r] };
  }
  // El decimal en LaTeX, amb la ratlla al període: 7,2\overline{53}
  function decTex(D, neg) {
    var s = (neg ? '-' : '') + D.ent;
    if (!D.xs.length) return s;
    if (D.ini < 0) return s + SEP + D.xs.join('');
    return s + SEP + D.xs.slice(0, D.ini).join('') + '\\overline{' + D.xs.slice(D.ini).join('') + '}';
  }
  function factors(n) { var f = [], p = 2; while (n > 1) { while (n % p === 0) { f.push(p); n /= p; } p++; } return f; }
  function factTex(n) {
    var f = factors(n), c = {}, o = [];
    f.forEach(function (p) { c[p] = (c[p] || 0) + 1; });
    Object.keys(c).forEach(function (p) { o.push(c[p] > 1 ? p + '^{' + c[p] + '}' : p); });
    return o.join('\\cdot') || '1';
  }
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
  function tipusNom(D) {
    if (D.ini < 0) return T('decimal exacte', 'terminating decimal', 'decimal exacto');
    return D.ini === 0 ? T('periòdic pur', 'pure recurring decimal', 'periódico puro') : T('periòdic mixt', 'mixed recurring decimal', 'periódico mixto');
  }

  // ─── 1. De fracció a decimal: la divisió i els residus ────────────────
  function appDivisio(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var a = stepper(c, T('Numerador', 'Numerator', 'Numerador'), 'num', 1, 99, 7, dib);
    var b = stepper(c, T('Denominador', 'Denominator', 'Denominador'), 'den', 2, 40, 12, dib);
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    var taula = el('div', { 'class': 'dc-taula' }); box.appendChild(taula);
    function dib() {
      var n = a.v, d = b.v, s = simp(n, d), D = divideix(n, d);
      var h = '<p class="ma-gran">$' + frTex(n, d) + '=' + decTex(D) + '$</p>';
      h += '<p>' + T('És un ', 'It is a ', 'Es un ') + '<strong>' + tipusNom(D) + '</strong>';
      if (D.ini >= 0) h += T(': el període té ', ': the repeating block has ', ': el periodo tiene ') + D.per + T(D.per > 1 ? ' xifres' : ' xifra', D.per > 1 ? ' digits' : ' digit', D.per > 1 ? ' cifras' : ' cifra') + (D.ini > 0 ? T(' i l\'anteperíode, ', ' and there are ', ' y el anteperiodo, ') + D.ini + T('.', D.ini > 1 ? ' non-repeating digits before it.' : ' non-repeating digit before it.', '.') : '.');
      else h += '.';
      h += '</p>';
      var fd = factTex(s[1]);
      h += '<p>' + (s[1] !== d ? T('Irreductible: ', 'In lowest terms: ', 'Irreducible: ') + '$' + frTex(s[0], s[1]) + '$. ' : '') +
        T('Denominador: ', 'Denominator: ', 'Denominador: ') + '$' + s[1] + (fd !== String(s[1]) ? '=' + fd : '') + '$. ';
      var f = factors(s[1]), nomes25 = f.every(function (p) { return p === 2 || p === 5; }), cap25 = f.every(function (p) { return p !== 2 && p !== 5; });
      h += (nomes25 ? T('Només té doses i cincs: surt exacte.', 'Only 2s and 5s: it terminates.', 'Solo tiene doses y cincos: sale exacto.')
        : cap25 ? T('No té ni doses ni cincs: periòdic pur.', 'No 2s and no 5s: pure recurring.', 'No tiene ni doses ni cincos: periódico puro.')
          : T('Té doses o cincs i altres primers: periòdic mixt.', '2s or 5s together with other primes: mixed recurring.', 'Tiene doses o cincos y otros primos: periódico mixto.')) + '</p>';
      out.innerHTML = h; km(out);
      // La taula de la divisió: cada residu, multiplicat per 10, dona la xifra següent.
      var r = n % d, files = '<tr><th>' + T('Residu', 'Remainder', 'Resto') + '</th>', xs = '<tr><th>' + T('Xifra', 'Digit', 'Cifra') + '</th>';
      var rr = [], rx = r;
      for (var i = 0; i < Math.min(D.xs.length, 16); i++) { rr.push(rx); rx = (rx * 10) % d; }
      rr.forEach(function (v, i) {
        var cls = D.ini >= 0 && i >= D.ini ? ' class="dc-per"' : '';
        files += '<td' + cls + '>' + v + '</td>'; xs += '<td' + cls + '>' + D.xs[i] + '</td>';
      });
      var nota = D.ini >= 0 ? T('Quan torna a sortir el residu ', 'When the remainder ', 'Cuando vuelve a salir el resto ') + rr[D.ini] + T(', les xifres es repeteixen: és el període.', ' comes up again, the digits repeat: that is the repeating block.', ', las cifras se repiten: es el periodo.')
        : T('El residu arriba a 0: la divisió s\'acaba.', 'The remainder reaches 0: the division stops.', 'El resto llega a 0: la división se acaba.');
      taula.innerHTML = rr.length ? '<table class="dc-t">' + files + '</tr>' + xs + '</tr></table><p class="ma-nota">' + nota + '</p>' : '<p class="ma-nota">' + T('És un nombre enter.', 'It is a whole number.', 'Es un número entero.') + '</p>';
    }
    dib();
  }

  // ─── 2. La fracció generatriu, amb el mètode de classe ────────────────
  function appGeneratriu(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var tp = seleccio(c, T('Tipus', 'Type', 'Tipo'), [T('Exacte', 'Terminating', 'Exacto'), T('Periòdic pur', 'Pure recurring', 'Periódico puro'), T('Periòdic mixt', 'Mixed recurring', 'Periódico mixto')], nou);
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    var c2 = el('div', { 'class': 'ma-ctls' }); box.appendChild(c2);
    var sol = el('div', { 'class': 'ma-out' }); box.appendChild(sol);
    var E, A, P; // part entera, anteperíode, període (com a cadenes de xifres)
    function xifres(k) { var s = ''; for (var i = 0; i < k; i++) s += rand(0, 9); return s; }
    function nou() {
      var t = +tp.value;
      E = String(rand(0, 12));
      if (t === 0) { A = xifres(rand(1, 3)); while (/0$/.test(A)) A = xifres(A.length); P = ''; }
      else {
        A = t === 2 ? xifres(rand(1, 2)) : '';
        do { P = xifres(rand(1, 2)); } while (/^(\d)\1*$/.test(P) && P.length > 1 || P === '0' || P === '9');
        if (t === 2 && A.slice(-1) === P.slice(-1)) A = A.slice(0, -1) + ((+A.slice(-1) + 1) % 10);
      }
      out.innerHTML = '<p class="ma-gran">$x=' + E + SEP + A + (P ? '\\overline{' + P + '}' : '') + '$</p>'; km(out); sol.innerHTML = '';
    }
    function p10(k) { return Math.pow(10, k); }
    function passos() {
      var t = +tp.value, h = '', n, d, x = '\\textcolor{#4f46e5}{x}';
      if (t === 0) {
        n = +(E + A); d = p10(A.length);
        h += '<p>' + T('Sense coma a dalt i, a baix, un 1 amb tants zeros com xifres decimals (', 'Without the decimal point on top and, underneath, a 1 followed by as many zeros as decimal places (', 'Sin coma arriba y, abajo, un 1 con tantos ceros como cifras decimales (') + A.length + '):</p>';
        h += '<p>$x=' + frTex(n, d) + '$</p>';
      } else {
        var k = A.length, m = P.length;
        var gran = E + A + P, petit = E + A, mg = p10(k + m), mp = p10(k);
        h += '<p>' + (t === 1 ? T('Multipliquem per ', 'Multiply by ', 'Multiplicamos por ') + mg + T(' (un zero per cada xifra del període) i restem $x$:', ' (one zero for each digit in the repeating block) and subtract $x$:', ' (un cero por cada cifra del periodo) y restamos $x$:')
          : T('Multipliquem per ', 'Multiply by ', 'Multiplicamos por ') + mg + T(' i per ', ' and by ', ' y por ') + mp + T(' perquè els dos tinguin el període just després de la coma, i restem:', ' so that both have the repeating block right after the point, and subtract:', ' para que los dos tengan el periodo justo después de la coma, y restamos:')) + '</p>';
        var izq1 = mg + x, izq2 = (mp === 1 ? '' : mp) + x, r1 = gran + SEP + '\\overline{' + P + '}', r2 = petit + SEP + '\\overline{' + P + '}';
        h += '<p>$$\\begin{array}{rl}' + izq1 + ' &= ' + r1 + '\\\\ -\\;' + izq2 + ' &= ' + r2 + '\\\\ \\hline ' + (mg - mp) + x + ' &= ' + (+gran - +petit) + '\\end{array}$$</p>';
        n = +gran - +petit; d = mg - mp;
        h += '<p>$x=' + frTex(n, d) + '$</p>';
      }
      var s = simp(n, d);
      h += '<p>' + (s[1] !== d ? T('Simplifiquem: ', 'Simplify: ', 'Simplificamos: ') + '$x=' + frTex(s[0], s[1]) + '$' : T('Ja és irreductible.', 'It is already in lowest terms.', 'Ya es irreducible.')) + '</p>';
      h += '<p class="ma-nota">' + T('Comprova-ho dividint: ', 'Check by dividing: ', 'Compruébalo dividiendo: ') + '$' + s[0] + (EN ? '\\div' : ':') + s[1] + '=' + decTex(divideix(s[0], s[1])) + '$</p>';
      sol.innerHTML = h; km(sol);
    }
    boto(c2, T('Mostra els passos', 'Show the steps', 'Muestra los pasos'), passos);
    boto(c2, T('Un altre', 'Another one', 'Otro'), nou);
    nou();
  }

  // ─── 3. Truncar i arrodonir ────────────────────────────────────────────
  function appAproxima(box) {
    var NOMBRES = [['\\pi', '3.14159265358979'], ['e', '2.71828182845904'], ['\\sqrt{2}', '1.41421356237309'], ['\\tfrac23', '0.66666666666666'], ['\\varphi', '1.61803398874989']];
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var nom = seleccio(c, T('Nombre', 'Number', 'Número'), NOMBRES.map(function (x) { return x[0].replace('\\pi', 'π').replace('\\sqrt{2}', '√2').replace('\\tfrac23', '2/3').replace('\\varphi', 'φ').replace('e', 'e'); }).concat([T('Un a l\'atzar', 'A random one', 'Uno al azar')]), dib);
    var pr = seleccio(c, T('Precisió', 'Accuracy', 'Precisión'), [T('Unitats', 'Units', 'Unidades'), T('Dècimes', 'Tenths', 'Décimas'), T('Centèsimes', 'Hundredths', 'Centésimas'), T('Mil·lèsimes', 'Thousandths', 'Milésimas'), T('Deumil·lèsimes', 'Ten-thousandths', 'Diezmilésimas')], dib);
    pr.value = 2;
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    var atz = '';
    function dib() {
      var i = +nom.value, nomT, s;
      if (i < NOMBRES.length) { nomT = NOMBRES[i][0]; s = NOMBRES[i][1]; }
      else { atz = rand(0, 99) + '.' + String(rand(0, 99999999)).padStart(8, '0'); nomT = 'x'; s = atz; }
      var k = +pr.value, ent = s.split('.')[0], dec = s.split('.')[1];
      var tall = dec.slice(0, k), seg = +dec[k], resta = dec.slice(k);
      var f = function (e, d) { return e + (d.length ? SEP + d : ''); };
      var trunc = f(ent, tall);
      // Arrodonir: si la xifra següent és 5 o més, la darrera puja una unitat (amb el que s'emporti).
      var num = BigInt(ent + tall) + (seg >= 5 ? 1n : 0n), ns = num.toString().padStart(k + 1, '0');
      var arr = f(ns.slice(0, ns.length - k), ns.slice(ns.length - k));
      var h = '<p class="ma-gran">$' + nomT + '=' + ent + (k ? SEP + '\\textcolor{#4f46e5}{' + tall + '}' : '') + '\\,|\\,' + (k ? '' : SEP) + '\\textcolor{#d97706}{' + resta.slice(0, 1) + '}' + resta.slice(1) + '\\ldots$</p>';
      h += '<p><strong>' + T('Truncament', 'Truncation', 'Truncamiento') + '</strong>: ' + T('tallem i ja està', 'we just cut', 'cortamos y ya está') + ': $' + nomT + '\\approx ' + trunc + '$</p>';
      h += '<p><strong>' + T('Arrodoniment', 'Rounding', 'Redondeo') + '</strong>: ' + T('la xifra següent és un ', 'the next digit is ', 'la cifra siguiente es un ') + '$\\textcolor{#d97706}{' + seg + '}$' +
        (seg >= 5 ? T(', 5 o més: la darrera xifra puja una unitat', ', 5 or more: the last digit goes up by one', ', 5 o más: la última cifra sube una unidad') : T(', menys de 5: es queda igual', ', less than 5: it stays the same', ', menos de 5: se queda igual')) + ': $' + nomT + '\\approx ' + arr + '$</p>';
      h += '<p class="ma-nota">' + (trunc === arr ? T('Aquí les dues aproximacions coincideixen.', 'Here both approximations are the same.', 'Aquí las dos aproximaciones coinciden.') : T('Aquí no coincideixen: l\'arrodoniment queda més a prop del valor real.', 'Here they differ: rounding is closer to the real value.', 'Aquí no coinciden: el redondeo queda más cerca del valor real.')) + '</p>';
      out.innerHTML = h; km(out);
    }
    dib();
  }

  var APPS = { divisio: appDivisio, generatriu: appGeneratriu, aproxima: appAproxima };
  function inicia() {
    document.querySelectorAll('.mini-app[data-app]').forEach(function (box) {
      var f = APPS[box.getAttribute('data-app')];
      try { if (f) f(box); } catch (e) { box.textContent = T('No s\'ha pogut carregar la mini-app.', 'The mini-app could not be loaded.', 'No se ha podido cargar la mini-app.'); }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', inicia); else inicia();
})();
