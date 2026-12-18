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
  // ─── Proporcionalitat: utilitats ──────────────────────────────────────
  var NS2 = 'http://www.w3.org/2000/svg';
  // Nombres dins de fórmules: la coma decimal entre claus perquè KaTeX no hi posi espai, i els milers amb \\,.
  function f2(x) { return gran(fmt(x, 2)); }
  function gran(t) { var p = String(t).split(EN ? '.' : ','); p[0] = p[0].replace(/\B(?=(\d{3})+(?!\d))/g, '\\,'); return p.join(EN ? '.' : '{,}'); }
  function coord(a, b) { return '(' + fmt(a, 2) + (EN ? ', ' : '; ') + fmt(b, 2) + ')'; }
  function esc(e) { return String(e).replace(/\B(?=(\d{3})+(?!\d))/g, ' '); }
  function svgNou(box, cls) { var s = document.createElementNS(NS2, 'svg'); s.setAttribute('class', 'ma-svg ' + (cls || '')); box.appendChild(s); return s; }
  function taula(files) {
    // files: [[nom, v1, v2, …], …] → taula de classe en LaTeX amb ratlles.
    var n = files[0].length;
    var h = '\\begin{array}{|l|' + new Array(n).join('c|') + '}\\hline ';
    files.forEach(function (f) { h += f.map(function (v, i) { return i ? v : '\\text{' + v + '}'; }).join(' & ') + ' \\\\ \\hline '; });
    return '$$' + h + '\\end{array}$$';
  }

  // ─── 2. Proporció directa: taula, raó i gràfica ───────────────────────
  function appDirecta(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var PR = [[T('Preu de les pomes', 'Price of apples', 'Precio de las manzanas'), T('Quilos', 'Kilos', 'Kilos'), T('Preu (€)', 'Price (€)', 'Precio (€)'), 1.8],
      [T('Aixeta', 'Tap', 'Grifo'), T('Temps (min)', 'Time (min)', 'Tiempo (min)'), T('Volum (l)', 'Volume (l)', 'Volumen (l)'), 2.5],
      [T('Cotxe a velocitat constant', 'Car at constant speed', 'Coche a velocidad constante'), T('Temps (h)', 'Time (h)', 'Tiempo (h)'), T('Distància (km)', 'Distance (km)', 'Distancia (km)'), 90]];
    var s = seleccio(c, T('Situació', 'Situation', 'Situación'), PR.map(function (p) { return p[0]; }), dib);
    var x = lliscador(c, T('Valor', 'Value', 'Valor'), 1, 10, 1, 4, dib);
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    var svg = svgNou(box);
    function dib() {
      var p = PR[+s.value], k = p[3], v = x.v;
      var xs = [1, 2, 3, v], ys = xs.map(function (t) { return t * k; });
      var h = taula([[p[1]].concat(xs.map(f2)), [p[2]].concat(ys.map(f2)), [T('Raó', 'Ratio', 'Razón')].concat(xs.map(function () { return f2(k); }))]);
      h += '<p>' + T('Si una es multiplica per $2$ o per $3$, l\'altra també. La raó és sempre ', 'If one is multiplied by $2$ or $3$, so is the other. The ratio is always ', 'Si una se multiplica por $2$ o por $3$, la otra también. La razón es siempre ') + '$\\dfrac{' + f2(ys[3]) + '}{' + f2(v) + '}=' + f2(k) + '$.</p>';
      h += '<p class="ma-nota">' + T('La gràfica és una recta que passa per l\'origen.', 'The graph is a straight line through the origin.', 'La gráfica es una recta que pasa por el origen.') + '</p>';
      out.innerHTML = h; km(out);
      var ym = 10 * k;
      var P = Pla(svg, { x0: 0, x1: 10.5, y0: 0, y1: ym * 1.05, W: 420, H: 240, tx: 1, ty: ym / 10, ly: ym / 5 });
      P.corba(function (t) { return k * t; }, 'ch-corba', 0, 10.5);
      xs.forEach(function (t, i) { P.punt(t, t * k, i === 3 ? coord(t, t * k) : ''); });
    }
    dib();
  }

  // ─── 3. Proporció inversa: rectangles de la mateixa àrea ──────────────
  function appInversa(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var x = lliscador(c, T('Obrers', 'Workers', 'Obreros'), 1, 12, 1, 4, dib);
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    var svg = svgNou(box);
    var K = 24; // obrers · dies
    function dib() {
      var n = x.v, d = K / n;
      var h = '<p class="ma-gran">$' + n + '\\cdot ' + f2(d) + '=' + K + '$</p>';
      h += '<p>' + T('Una feina de $24$ jornades: amb $', 'A job of $24$ working days: with $', 'Un trabajo de $24$ jornadas: con $') + n + T('$ obrers es triga $', '$ workers it takes $', '$ obreros se tarda $') + f2(d) + T('$ dies. El producte (l\'àrea del rectangle) no canvia.', '$ days. The product (the rectangle\'s area) does not change.', '$ días. El producto (el área del rectángulo) no cambia.') + '</p>';
      h += '<p class="ma-nota">' + T('El doble d\'obrers, la meitat de dies. La gràfica és una corba (una hipèrbola), no una recta.', 'Twice the workers, half the days. The graph is a curve (a hyperbola), not a line.', 'El doble de obreros, la mitad de días. La gráfica es una curva (una hipérbola), no una recta.') + '</p>';
      out.innerHTML = h; km(out);
      var P = Pla(svg, { x0: 0, x1: 12.5, y0: 0, y1: 25, W: 420, H: 260, tx: 1, ty: 2, ly: 4 });
      P.add('rect', { x: P.sx(0), y: P.sy(d), width: P.sx(n) - P.sx(0), height: P.sy(0) - P.sy(d), fill: '#c7d2fe', 'fill-opacity': 0.6, stroke: '#4f46e5' });
      P.corba(function (t) { return K / t; }, 'ch-corba', 0.9, 12.5);
      P.punt(n, d, coord(n, d));
    }
    dib();
  }

  // ─── 4. Directa, inversa o cap? ────────────────────────────────────────
  function appQuina(box) {
    var CAS = [
      [T('Litres de gasolina i preu', 'Litres of petrol and price', 'Litros de gasolina y precio'), [[10, 15.9], [20, 31.8], [30, 47.7]], 'd'],
      [T('Persones que pinten una paret i hores', 'People painting a wall and hours', 'Personas que pintan una pared y horas'), [[2, 6], [3, 4], [6, 2]], 'i'],
      [T('Edat i alçada d\'una persona', 'Age and height of a person', 'Edad y altura de una persona'), [[2, 86], [8, 128], [14, 165]], 'c'],
      [T('Costat d\'un quadrat i perímetre', 'Side of a square and perimeter', 'Lado de un cuadrado y perímetro'), [[2, 8], [5, 20], [7, 28]], 'd'],
      [T('Costat d\'un quadrat i àrea', 'Side of a square and area', 'Lado de un cuadrado y área'), [[1, 1], [2, 4], [3, 9]], 'c'],
      [T('Velocitat i temps d\'un trajecte de 120 km', 'Speed and time of a 120 km trip', 'Velocidad y tiempo de un trayecto de 120 km'), [[40, 3], [60, 2], [120, 1]], 'i'],
      [T('Aixetes iguals i temps per omplir un dipòsit', 'Equal taps and time to fill a tank', 'Grifos iguales y tiempo para llenar un depósito'), [[1, 12], [2, 6], [4, 3]], 'i'],
      [T('Entrades de cinema i preu', 'Cinema tickets and price', 'Entradas de cine y precio'), [[1, 7.5], [3, 22.5], [4, 30]], 'd'],
      [T('Pes d\'un nadó i mesos', 'Baby\'s weight and months', 'Peso de un bebé y meses'), [[0, 3.3], [3, 6], [6, 7.6]], 'c']];
    var i = 0;
    var q = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(q);
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var res = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(res);
    [['d', T('Directa', 'Direct', 'Directa')], ['i', T('Inversa', 'Inverse', 'Inversa')], ['c', T('Cap de les dues', 'Neither', 'Ninguna')]].forEach(function (o) {
      boto(c, o[1], function () { respon(o[0]); });
    });
    boto(c, T('Una altra', 'Another one', 'Otra'), function () { i = (i + 1 + rand(0, CAS.length - 2)) % CAS.length; mostra(); });
    function mostra() {
      var k = CAS[i];
      q.innerHTML = '<p><strong>' + k[0] + '</strong></p>' + taula([['A'].concat(k[1].map(function (p) { return f2(p[0]); })), ['B'].concat(k[1].map(function (p) { return f2(p[1]); }))]);
      res.innerHTML = ''; km(q);
    }
    function respon(r) {
      var k = CAS[i], d = k[1];
      var qs = d.map(function (p) { return p[0] ? f2(p[1] / p[0]) : '—'; }), ps = d.map(function (p) { return f2(p[0] * p[1]); });
      var h = '<p>' + '<strong>' + (r === k[2] ? T('Correcte.', 'Correct.', 'Correcto.') : T('No ben bé.', 'Not quite.', 'No exactamente.')) + '</strong>' + ' ';
      h += T('Quocients $B/A$: ', 'Quotients $B/A$: ', 'Cocientes $B/A$: ') + '$' + qs.join(',\\ ') + '$. ' + T('Productes $A\\cdot B$: ', 'Products $A\\cdot B$: ', 'Productos $A\\cdot B$: ') + '$' + ps.join(',\\ ') + '$.</p><p>';
      h += k[2] === 'd' ? T('El quocient és constant: <strong>proporció directa</strong>.', 'The quotient is constant: <strong>direct proportion</strong>.', 'El cociente es constante: <strong>proporción directa</strong>.')
        : k[2] === 'i' ? T('El producte és constant: <strong>proporció inversa</strong>.', 'The product is constant: <strong>inverse proportion</strong>.', 'El producto es constante: <strong>proporción inversa</strong>.')
          : T('Ni el quocient ni el producte són constants: <strong>no són proporcionals</strong>, encara que les dues pugin.', 'Neither the quotient nor the product is constant: <strong>not proportional</strong>, even if both go up.', 'Ni el cociente ni el producto son constantes: <strong>no son proporcionales</strong>, aunque las dos suban.');
      res.innerHTML = h + '</p>'; km(res);
    }
    mostra();
  }

  // ─── 5. Repartiment directament proporcional ──────────────────────────
  function appRepartiment(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var tot = lliscador(c, T('A repartir (€)', 'To share (€)', 'A repartir (€)'), 60, 600, 30, 300, dib);
    var c2 = el('div', { 'class': 'ma-ctls' }); box.appendChild(c2);
    var noms = [T('Anna', 'Anna', 'Ana'), 'Biel', T('Carla', 'Carla', 'Carla')], cols = ['#4f46e5', '#d97706', '#16a34a'];
    var p = [lliscador(c2, noms[0], 1, 10, 1, 2, dib), lliscador(c2, noms[1], 1, 10, 1, 3, dib), lliscador(c2, noms[2], 1, 10, 1, 5, dib)];
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    var fig = el('div', { 'class': 'fr-fig' }); box.appendChild(fig);
    function dib() {
      var T0 = tot.v, v = p.map(function (s) { return s.v; }), S = v[0] + v[1] + v[2], u = T0 / S;
      var parts = v.map(function (a) { return a * u; });
      var h = taula([[T('Part (€)', 'Share (€)', 'Parte (€)'), 'x', 'y', 'z', f2(T0)], [T('Hi posen', 'They put in', 'Ponen')].concat(v).concat([S])]);
      h += '<p>' + T('Cada unitat que s\'hi posa val ', 'Each unit put in is worth ', 'Cada unidad que se pone vale ') + '$\\dfrac{' + f2(T0) + '}{' + S + '}=' + f2(u) + '$ €: ' +
        v.map(function (a, i) { return noms[i] + ' $' + a + '\\cdot ' + f2(u) + '=' + f2(parts[i]) + '$ €'; }).join(', ') + '.</p>';
      h += '<p class="ma-nota">' + T('Comprovació: ', 'Check: ', 'Comprobación: ') + '$' + parts.map(f2).join('+') + '=' + f2(T0) + '$</p>';
      out.innerHTML = h; km(out);
      var W = 440, o = '', x = 10;
      parts.forEach(function (q, i) { var w = (W - 20) * q / T0; o += '<rect x="' + x + '" y="10" width="' + w + '" height="34" fill="' + cols[i] + '" fill-opacity="0.75"/><text x="' + (x + w / 2) + '" y="32" text-anchor="middle" font-size="13" fill="#fff" font-weight="600">' + noms[i] + '</text>'; x += w; });
      fig.innerHTML = '<svg viewBox="0 0 ' + W + ' 54" width="' + W + '" style="max-width:100%">' + o + '</svg>';
    }
    dib();
  }

  // ─── 6. Percentatges: la quadrícula de 100 ────────────────────────────
  function appPercent(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var t = lliscador(c, T('Percentatge', 'Percentage', 'Porcentaje'), 1, 100, 1, 35, dib);
    var q = lliscador(c, T('Quantitat', 'Amount', 'Cantidad'), 10, 500, 10, 80, dib);
    var fig = el('div', { 'class': 'fr-fig' }); box.appendChild(fig);
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function dib() {
      var p = t.v, Q = q.v, o = '';
      for (var i = 0; i < 100; i++) { var f = Math.floor(i / 10), j = i % 10; o += '<rect x="' + (2 + j * 18) + '" y="' + (2 + f * 18) + '" width="16" height="16" rx="2" fill="' + (i < p ? '#4f46e5' : '#e2e8f0') + '"/>'; }
      fig.innerHTML = '<svg viewBox="0 0 184 184" width="184" role="img" aria-label="' + p + ' %">' + o + '</svg>';
      var h = '<p class="ma-gran">$' + p + '\\,\\%\\ ' + T('\\text{de}', '\\text{of}', '\\text{de}') + '\\ ' + Q + '=\\dfrac{' + p + '}{100}\\cdot ' + Q + '=' + f2(p * Q / 100) + '$</p>';
      h += '<p>' + T('De cada $100$ quadrets, en pintem $', 'Out of every $100$ squares we shade $', 'De cada $100$ cuadritos, coloreamos $') + p + '$: ' + T('és multiplicar per ', 'that is multiplying by ', 'es multiplicar por ') + '$' + f2(p / 100) + '$.</p>';
      out.innerHTML = h; km(out);
    }
    dib();
  }

  // ─── 7. Augments i disminucions encadenats: l'índex de variació ───────
  function appIndex(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var preu = lliscador(c, T('Preu inicial (€)', 'Starting price (€)', 'Precio inicial (€)'), 10, 1000, 10, 200, dib);
    var c2 = el('div', { 'class': 'ma-ctls' }); box.appendChild(c2);
    var a = lliscador(c2, T('1r canvi (%)', '1st change (%)', '1.er cambio (%)'), -50, 50, 5, 20, dib);
    var b = lliscador(c2, T('2n canvi (%)', '2nd change (%)', '2.º cambio (%)'), -50, 50, 5, -20, dib);
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function idx(p) { return 1 + p / 100; }
    function nomC(p) { return p >= 0 ? T('Augment del ', 'Increase of ', 'Aumento del ') + '$' + p + '\\,\\%$' : T('Disminució del ', 'Decrease of ', 'Disminución del ') + '$' + (-p) + '\\,\\%$'; }
    function dib() {
      var P = preu.v, i1 = idx(a.v), i2 = idx(b.v), I = i1 * i2, F = P * I;
      var h = '<p>' + nomC(a.v) + T(': índex ', ': index ', ': índice ') + '$' + f2(i1) + '$. ' + nomC(b.v) + T(': índex ', ': index ', ': índice ') + '$' + f2(i2) + '$.</p>';
      h += '<p class="ma-gran">$' + f2(P) + '\\cdot ' + f2(i1) + '\\cdot ' + f2(i2) + '=' + f2(P) + '\\cdot ' + gran(fmt(I, 4)) + '=' + f2(F) + '$ €</p>';
      var d = Math.round((I - 1) * 10000) / 100;
      h += '<p>' + T('Índex total ', 'Total multiplier ', 'Índice total ') + '$' + gran(fmt(I, 4)) + '$: ' + (Math.abs(d) < 1e-9 ? T('el preu no canvia.', 'the price does not change.', 'el precio no cambia.') : d > 0 ? T('augment del ', 'an increase of ', 'aumento del ') + '$' + gran(fmt(d, 2)) + '\\,\\%$.' : T('disminució del ', 'a decrease of ', 'disminución del ') + '$' + gran(fmt(-d, 2)) + '\\,\\%$.') + '</p>';
      if (a.v === -b.v && a.v !== 0) h += '<p class="ma-nota">' + T('Pujar i baixar el mateix percentatge no deixa el preu igual: baixa.', 'Going up and down by the same percentage does not leave the price the same: it goes down.', 'Subir y bajar el mismo porcentaje no deja el precio igual: baja.') + '</p>';
      out.innerHTML = h; km(out);
    }
    dib();
  }

  // ─── 8. Escales: del plànol a la realitat ─────────────────────────────
  function appEscala(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var ESC = [100, 200, 500, 1000, 25000, 50000, 200000, 1000000];
    var s = seleccio(c, T('Escala', 'Scale', 'Escala'), ESC.map(function (e) { return '1 : ' + esc(e); }), dib);
    s.value = 4;
    var m = lliscador(c, T('Al plànol (cm)', 'On the map (cm)', 'En el plano (cm)'), 0.5, 15, 0.5, 4, dib);
    var fig = el('div', { 'class': 'fr-fig' }); box.appendChild(fig);
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function real(cm) {
      if (cm >= 100000) return f2(cm / 100000) + '\\ \\text{km}';
      if (cm >= 100) return f2(cm / 100) + '\\ \\text{m}';
      return f2(cm) + '\\ \\text{cm}';
    }
    function dib() {
      var E = ESC[+s.value], cm = m.v, R = cm * E;
      var W = 440, px = Math.min(W - 40, cm * 26);
      fig.innerHTML = '<svg viewBox="0 0 ' + W + ' 50" width="' + W + '" style="max-width:100%"><line x1="20" y1="25" x2="' + (20 + px) + '" y2="25" stroke="#4f46e5" stroke-width="4"/><line x1="20" y1="15" x2="20" y2="35" stroke="#4f46e5" stroke-width="2"/><line x1="' + (20 + px) + '" y1="15" x2="' + (20 + px) + '" y2="35" stroke="#4f46e5" stroke-width="2"/><text x="' + (20 + px / 2) + '" y="12" text-anchor="middle" font-size="12" fill="currentColor">' + fmt(cm, 1) + ' cm</text></svg>';
      var h = '<p>' + T('L\'escala ', 'The scale ', 'La escala ') + '1 : ' + esc(E) + T(' vol dir que $1$ cm del plànol són $', ' means that $1$ cm on the map is $', ' quiere decir que $1$ cm del plano son $') + real(E) + T('$ de la realitat. És una proporció directa:', '$ in reality. It is a direct proportion:', '$ en la realidad. Es una proporción directa:') + '</p>';
      h += '<p class="ma-gran">$' + gran(fmt(cm, 1)) + '\\cdot ' + gran(E) + '=' + f2(R) + '\\ \\text{cm}=' + real(R) + '$</p>';
      out.innerHTML = h; km(out);
    }
    dib();
  }

  var APPS = { directa: appDirecta, inversa: appInversa, quina: appQuina, repartiment: appRepartiment, percent: appPercent, index: appIndex, escala: appEscala };
  function inicia() {
    document.querySelectorAll('.mini-app[data-app]').forEach(function (box) {
      var f = APPS[box.getAttribute('data-app')];
      try { if (f) f(box); } catch (e) { box.textContent = T('No s\'ha pogut carregar la mini-app.', 'The mini-app could not be loaded.', 'No se ha podido cargar la mini-app.'); }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', inicia); else inicia();
})();
