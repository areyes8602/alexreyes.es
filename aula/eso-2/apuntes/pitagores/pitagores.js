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
  // ─── Teorema de Pitàgores (2n ESO): utilitats ─────────────────────────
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
    return /^-?\d+(\.\d+)?$/.test(t) ? parseFloat(t) : NaN;
  }
  // Un nombre per a KaTeX: la coma decimal entre claus.
  function fk(x, d) { var s = fmt(x, d); return EN ? s : s.replace(',', '{,}'); }
  function arrel(q) { return Math.abs(q - Math.round(q)) < 1e-9 ? fk(q) : fk(q, 2); }
  // Resultat d'una arrel: exacta si és entera, si no aproximada.
  function resArrel(q) {
    var r = Math.sqrt(q);
    if (Math.abs(r - Math.round(r)) < 1e-9) return '\\sqrt{' + arrel(q) + '}=' + fk(Math.round(r));
    return '\\sqrt{' + arrel(q) + '}\\approx ' + fk(r, 2);
  }
  // Un dibuix en coordenades del problema (y cap amunt) que s'ajusta a la caixa.
  function Dib(svg, pts, W, H, m) {
    W = W || 360; H = H || 260; m = m === undefined ? 26 : m;
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H); svg.setAttribute('role', 'img');
    var x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
    pts.forEach(function (p) { x0 = Math.min(x0, p[0]); x1 = Math.max(x1, p[0]); y0 = Math.min(y0, p[1]); y1 = Math.max(y1, p[1]); });
    var k = Math.min((W - 2 * m) / ((x1 - x0) || 1), (H - 2 * m) / ((y1 - y0) || 1));
    var ox = (W - k * (x1 - x0)) / 2, oy = (H - k * (y1 - y0)) / 2;
    function P(p) { return [ox + (p[0] - x0) * k, H - oy - (p[1] - y0) * k]; }
    function add(tag, a) { var e = document.createElementNS(NS2, tag); for (var q in a) e.setAttribute(q, a[q]); svg.appendChild(e); return e; }
    return {
      P: P, k: k, add: add,
      poly: function (ps, cls) { return add('polygon', { points: ps.map(function (p) { var q = P(p); return q[0].toFixed(1) + ',' + q[1].toFixed(1); }).join(' '), 'class': cls }); },
      line: function (a, b, cls) { var p = P(a), q = P(b); return add('line', { x1: p[0], y1: p[1], x2: q[0], y2: q[1], 'class': cls }); },
      circle: function (c, r, cls) { var p = P(c); return add('circle', { cx: p[0], cy: p[1], r: r * k, 'class': cls }); },
      text: function (p, t, cls, dx, dy) { var q = P(p); var e = add('text', { x: q[0] + (dx || 0), y: q[1] + (dy || 0), 'class': 'pi-n ' + (cls || ''), 'text-anchor': 'middle', 'dominant-baseline': 'middle' }); e.textContent = t; return e; },
      // El quadradet de l'angle recte al vèrtex V, cap als punts A i B.
      recte: function (V, A, B) {
        var s = 12 / k, ua = [A[0] - V[0], A[1] - V[1]], ub = [B[0] - V[0], B[1] - V[1]];
        var la = Math.hypot(ua[0], ua[1]), lb = Math.hypot(ub[0], ub[1]);
        ua = [ua[0] / la * s, ua[1] / la * s]; ub = [ub[0] / lb * s, ub[1] / lb * s];
        return this.poly([V, [V[0] + ua[0], V[1] + ua[1]], [V[0] + ua[0] + ub[0], V[1] + ua[1] + ub[1]], [V[0] + ub[0], V[1] + ub[1]]], 'pi-ang');
      }
    };
  }
  function mig(a, b) { return [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]; }
  // Un punt desplaçat cap enfora del centre c (per posar etiquetes als costats).
  function enfora(p, c, d) { var v = [p[0] - c[0], p[1] - c[1]], l = Math.hypot(v[0], v[1]) || 1; return [p[0] + v[0] / l * d, p[1] + v[1] / l * d]; }
  function centre(ps) { var x = 0, y = 0; ps.forEach(function (p) { x += p[0]; y += p[1]; }); return [x / ps.length, y / ps.length]; }

  // ─── 1. Els angles d'un triangle ─────────────────────────────────────
  function appTriangle(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var A = lliscador(c, 'Â (°)', 5, 170, 1, 60, dib), B = lliscador(c, 'B̂ (°)', 5, 170, 1, 50, dib);
    var svg = svgNou(box, 'pi-svg'); var out = el('p', { 'class': 'ma-out' }); box.appendChild(out);
    function dib() {
      var a = A.v, b = B.v, g = 180 - a - b;
      if (g <= 0) {
        Dib(svg, [[0, 0], [1, 0.5]]);
        out.innerHTML = MA(T('Â + B̂ = ', 'Â + B̂ = ', 'Â + B̂ = ') + (a + b) + '° ≥ 180°: ' + T('no hi ha lloc per al tercer angle, el triangle no existeix.', 'there is no room for a third angle, so the triangle does not exist.', 'no queda sitio para el tercer ángulo, el triángulo no existe.'));
        return;
      }
      var r = Math.PI / 180, ac = Math.sin(b * r) / Math.sin(g * r);
      var P0 = [0, 0], P1 = [1, 0], P2 = [ac * Math.cos(a * r), ac * Math.sin(a * r)];
      var D = Dib(svg, [P0, P1, P2], 360, 240, 40), cc = centre([P0, P1, P2]);
      D.poly([P0, P1, P2], 'pi-t');
      D.text(enfora(P0, cc, 0.12), 'A'); D.text(enfora(P1, cc, 0.12), 'B'); D.text(enfora(P2, cc, 0.12), 'C');
      D.text(mig(cc, P0), a + '°', 'pi-nc'); D.text(mig(cc, P1), b + '°', 'pi-nc'); D.text(mig(cc, P2), g + '°', 'pi-nh');
      var tipus = (a === 90 || b === 90 || g === 90) ? T('rectangle', 'right-angled', 'rectángulo') : ((a > 90 || b > 90 || g > 90) ? T('obtusangle', 'obtuse', 'obtusángulo') : T('acutangle', 'acute', 'acutángulo'));
      var costats = (a === b && b === g) ? T('equilàter', 'equilateral', 'equilátero') : ((a === b || b === g || a === g) ? T('isòsceles', 'isosceles', 'isósceles') : T('escalè', 'scalene', 'escaleno'));
      out.innerHTML = '$\\hat C=180^\\circ-' + a + '^\\circ-' + b + '^\\circ=' + g + '^\\circ$. ' + T('És un triangle ', 'It is an ', 'Es un triángulo ') + '<b>' + tipus + '</b>' + T(' i ', ' ', ' y ') + '<b>' + costats + '</b>' + (EN ? ' triangle' : '') + '.';
      if (EN && tipus === 'right-angled') out.innerHTML = out.innerHTML.replace('an <b>', 'a <b>');
      km(out);
    }
    dib();
  }

  // ─── 2. Catets i hipotenusa ──────────────────────────────────────────
  function appCatets(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var enun = el('p', { 'class': 'ma-out' }); box.appendChild(enun);
    var svg = svgNou(box, 'pi-svg'); var out = el('p', { 'class': 'ma-out' }); box.appendChild(out);
    var encerts = 0, intents = 0;
    function nou() {
      var c1 = rand(2, 6), c2 = rand(2, 6), ang = Math.random() * 2 * Math.PI;
      var R = function (p) { return [p[0] * Math.cos(ang) - p[1] * Math.sin(ang), p[0] * Math.sin(ang) + p[1] * Math.cos(ang)]; };
      var V = R([0, 0]), P = R([c1, 0]), Q = R([0, c2]);
      var vol = Math.random() < 0.5 ? 'h' : 'c';
      enun.innerHTML = vol === 'h' ? T('Toca la <b>hipotenusa</b>.', 'Tap the <b>hypotenuse</b>.', 'Toca la <b>hipotenusa</b>.') : T('Toca un <b>catet</b>.', 'Tap a <b>leg</b>.', 'Toca un <b>cateto</b>.');
      out.innerHTML = '';
      var D = Dib(svg, [V, P, Q], 320, 240, 28);
      D.poly([V, P, Q], 'pi-t'); D.recte(V, P, Q);
      [[V, P, 'c'], [V, Q, 'c'], [P, Q, 'h']].forEach(function (s) {
        var l = D.line(s[0], s[1], 'pi-l'); l.style.strokeWidth = 3;
        var z = D.line(s[0], s[1], ''); z.setAttribute('stroke', 'transparent'); z.setAttribute('stroke-width', 22); z.style.cursor = 'pointer';
        z.addEventListener('click', function () {
          intents++;
          var bo = s[2] === vol;
          if (bo) encerts++;
          l.setAttribute('class', s[2] === 'h' ? 'pi-h' : 'pi-c');
          out.innerHTML = (bo ? BE(T('Molt bé! ', 'Well done! ', '¡Muy bien! ')) : MA(T('No. ', 'No. ', 'No. '))) +
            (s[2] === 'h' ? T('Aquest costat és la hipotenusa: és el que no toca l\'angle recte i és el més llarg.', 'This side is the hypotenuse: it does not touch the right angle and it is the longest.', 'Este lado es la hipotenusa: es el que no toca el ángulo recto y es el más largo.')
              : T('Aquest costat és un catet: és un dels dos que formen l\'angle recte.', 'This side is a leg: it is one of the two sides that form the right angle.', 'Este lado es un cateto: es uno de los dos que forman el ángulo recto.')) +
            ' ' + T('Encerts: ', 'Score: ', 'Aciertos: ') + encerts + '/' + intents + '.';
        });
      });
    }
    boto(c, T('Un altre triangle', 'Another triangle', 'Otro triángulo'), nou);
    nou();
  }

  // ─── 3. La demostració dels quatre triangles ─────────────────────────
  function appDemostra(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var A = lliscador(c, 'c₁', 1, 6, 0.5, 3, dib), B = lliscador(c, 'c₂', 1, 6, 0.5, 4, dib);
    var mode = 0;
    var bt = boto(c, T('Mou els triangles', 'Move the triangles', 'Mueve los triángulos'), function () { mode = 1 - mode; dib(); });
    var svg = svgNou(box, 'pi-svg'); var out = el('p', { 'class': 'ma-out' }); box.appendChild(out);
    function dib() {
      var a = A.v, b = B.v, s = a + b, h2 = a * a + b * b;
      var D = Dib(svg, [[0, 0], [s, s]], 300, 300, 22);
      D.poly([[0, 0], [s, 0], [s, s], [0, s]], 'pi-l');
      var tri;
      if (mode === 0) {
        tri = [[[0, 0], [a, 0], [0, b]], [[a, 0], [s, 0], [s, a]], [[s, a], [s, s], [b, s]], [[b, s], [0, s], [0, b]]];
        tri.forEach(function (t) { D.poly(t, 'pi-t'); });
        D.poly([[a, 0], [s, a], [b, s], [0, b]], 'pi-q2');
        D.text([s / 2, s / 2], 'h²', 'pi-nh');
        out.innerHTML = T('Al mig queda un quadrat de costat la hipotenusa: el forat val ', 'In the middle there is a square whose side is the hypotenuse: the hole is ', 'En medio queda un cuadrado de lado la hipotenusa: el hueco vale ') + '$h^2$.';
      } else {
        tri = [[[a, 0], [s, 0], [s, a]], [[a, 0], [s, a], [a, a]], [[0, a], [a, a], [a, s]], [[0, a], [a, s], [0, s]]];
        tri.forEach(function (t) { D.poly(t, 'pi-t'); });
        D.poly([[0, 0], [a, 0], [a, a], [0, a]], 'pi-q'); D.poly([[a, a], [s, a], [s, s], [a, s]], 'pi-q3');
        D.text([a / 2, a / 2], 'c₁²', 'pi-nc'); D.text([a + b / 2, a + b / 2], 'c₂²');
        out.innerHTML = T('Amb els mateixos quatre triangles, ara queden dos forats: ', 'With the same four triangles there are now two holes: ', 'Con los mismos cuatro triángulos ahora quedan dos huecos: ') + '$c_1^2+c_2^2$. ' +
          T('El quadrat gran és el mateix, per tant ', 'The big square is the same, so ', 'El cuadrado grande es el mismo, por lo tanto ') + '$h^2=c_1^2+c_2^2$: $' + fk(a * a) + '+' + fk(b * b) + '=' + fk(h2) + '$.';
      }
      bt.textContent = mode === 0 ? T('Mou els triangles', 'Move the triangles', 'Mueve los triángulos') : T('Torna a la posició inicial', 'Back to the start', 'Vuelve a la posición inicial');
      km(out);
    }
    dib();
  }

  // ─── 4. Calcula la hipotenusa ────────────────────────────────────────
  function appHipotenusa(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var A = lliscador(c, 'c₁', 1, 12, 0.5, 3, dib), B = lliscador(c, 'c₂', 1, 12, 0.5, 4, dib);
    var svg = svgNou(box, 'pi-svg'); var out = el('p', { 'class': 'ma-out' }); box.appendChild(out);
    function dib() {
      var a = A.v, b = B.v, q = a * a + b * b, h = Math.sqrt(q);
      var O = [0, 0], P = [a, 0], Q = [0, b];
      var D = Dib(svg, [[-b, -a], [a + b, a + b]], 340, 300, 16);
      D.poly([O, P, [a, -a], [0, -a]], 'pi-q'); D.poly([O, Q, [-b, b], [-b, 0]], 'pi-q3');
      D.poly([P, Q, [b, a + b], [a + b, a]], 'pi-q2'); D.poly([O, P, Q], 'pi-t'); D.recte(O, P, Q);
      D.text([a / 2, -a / 2], fmt(a * a), 'pi-nc'); D.text([-b / 2, b / 2], fmt(b * b));
      D.text([(a + b) / 2, (a + b) / 2 + 0.0], fmt(q), 'pi-nh');
      out.innerHTML = '$h^2=' + fk(a) + '^2+' + fk(b) + '^2=' + fk(a * a) + '+' + fk(b * b) + '=' + fk(q) + '\\;\\Rightarrow\\; h=' + resArrel(q) + '$' +
        (Math.abs(h - Math.round(h)) < 1e-9 ? ' ' + BE(T('Hipotenusa exacta!', 'An exact hypotenuse!', '¡Hipotenusa exacta!')) : '');
      km(out);
    }
    dib();
  }

  // ─── 5. L'escala recolzada a la paret ────────────────────────────────
  function appEscala(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var L = lliscador(c, T('escala (m)', 'ladder (m)', 'escalera (m)'), 2, 12, 0.5, 8, dib), Dd = lliscador(c, T('peu a la paret (m)', 'foot to wall (m)', 'pie a la pared (m)'), 0.5, 6, 0.1, 2, dib);
    var svg = svgNou(box, 'pi-svg'); var out = el('p', { 'class': 'ma-out' }); box.appendChild(out);
    function dib() {
      var l = L.v, d = Dd.v;
      if (d >= l) { Dib(svg, [[0, 0], [1, 1]]); out.innerHTML = MA(T('L\'escala ha de ser més llarga que la distància a la paret.', 'The ladder must be longer than the distance to the wall.', 'La escalera tiene que ser más larga que la distancia a la pared.')); return; }
      var h = Math.sqrt(l * l - d * d);
      var D = Dib(svg, [[-2.2, 0], [Math.max(d + 2, 4), h + 0.6]], 360, 280, 22);
      D.poly([[-0.6, 0], [0, 0], [0, h + 0.6], [-0.6, h + 0.6]], 'pi-q'); D.line([-0.6, 0], [Math.max(d + 2, 4), 0], 'pi-l');
      D.line([d, 0], [0, h], 'pi-h'); D.line([0, 0], [0, h], 'pi-c'); D.line([0, 0], [d, 0], 'pi-d'); D.recte([0, 0], [d, 0], [0, h]);
      D.text(mig([d, 0], [0, h]), fmt(l) + ' m', 'pi-nh', 34, 0); D.text([d / 2, 0], fmt(d) + ' m', 'pi-no', 0, 12); D.text([-0.6, h / 2], fmt(h) + ' m', 'pi-nc', -28, 0);
      out.innerHTML = T('L\'escala és la hipotenusa i l\'alçada és un catet: ', 'The ladder is the hypotenuse and the height is a leg: ', 'La escalera es la hipotenusa y la altura es un cateto: ') +
        '$x^2=' + fk(l) + '^2-' + fk(d) + '^2=' + fk(l * l) + '-' + fk(d * d) + '=' + fk(l * l - d * d) + '\\;\\Rightarrow\\; x=' + resArrel(l * l - d * d) + '\\text{ m}$.';
      km(out);
    }
    dib();
  }

  // ─── 6. És rectangle? (el recíproc) ──────────────────────────────────
  function appReciproc(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var X = lliscador(c, 'a', 1, 15, 0.5, 5, dib), Y = lliscador(c, 'b', 1, 15, 0.5, 4, dib), Z = lliscador(c, 'c', 1, 15, 0.5, 3, dib);
    var svg = svgNou(box, 'pi-svg'); var out = el('p', { 'class': 'ma-out' }); box.appendChild(out);
    function dib() {
      var s = [X.v, Y.v, Z.v].sort(function (p, q) { return q - p; }), a = s[0], b = s[1], cc = s[2];
      if (a >= b + cc) {
        Dib(svg, [[0, 0], [1, 0.4]]);
        out.innerHTML = MA(T('No es pot construir: ', 'It cannot be built: ', 'No se puede construir: ')) + '$' + fk(b) + '+' + fk(cc) + (a === b + cc ? '=' : '<') + fk(a) + '$. ' + T('El costat gran ha de ser més curt que la suma dels altres dos.', 'The longest side must be shorter than the sum of the other two.', 'El lado mayor tiene que ser más corto que la suma de los otros dos.');
        km(out); return;
      }
      // Triangle amb base b, i el vèrtex on els costats a i c es troben (teorema del cosinus només per dibuixar).
      var x = (b * b + cc * cc - a * a) / (2 * b), y = Math.sqrt(Math.max(cc * cc - x * x, 0));
      var P0 = [0, 0], P1 = [b, 0], P2 = [x, y];
      var D = Dib(svg, [P0, P1, P2], 340, 240, 30), ce = centre([P0, P1, P2]);
      D.poly([P0, P1, P2], 'pi-t'); D.line(P1, P2, 'pi-h');
      D.text(enfora(mig(P1, P2), ce, 0.6), fmt(a), 'pi-nh'); D.text(enfora(mig(P0, P1), ce, 0.5), fmt(b)); D.text(enfora(mig(P0, P2), ce, 0.6), fmt(cc));
      var A2 = a * a, S = b * b + cc * cc, tipus, signe;
      if (Math.abs(A2 - S) < 1e-9) { signe = '='; tipus = BE(T('és rectangle', 'it is right-angled', 'es rectángulo')); D.recte(P0, P1, P2); }
      else if (A2 < S) { signe = '<'; tipus = '<b>' + T('és acutangle', 'it is acute', 'es acutángulo') + '</b>'; }
      else { signe = '>'; tipus = '<b>' + T('és obtusangle', 'it is obtuse', 'es obtusángulo') + '</b>'; }
      out.innerHTML = '$' + fk(a) + '^2=' + fk(A2) + '$ ' + T('i', 'and', 'y') + ' $' + fk(b) + '^2+' + fk(cc) + '^2=' + fk(S) + '$. ' + T('Com que ', 'Since ', 'Como ') + '$' + fk(A2) + signe + fk(S) + '$, ' + T('el triangle ', 'the triangle ', 'el triángulo ') + tipus + '.';
      km(out);
    }
    dib();
  }

  // ─── 7. Àrees i perímetres ───────────────────────────────────────────
  function appArees(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var c2 = el('div', { 'class': 'ma-ctls' }); box.appendChild(c2);
    var FIG = [T('Quadrat', 'Square', 'Cuadrado'), T('Rectangle', 'Rectangle', 'Rectángulo'), T('Triangle isòsceles', 'Isosceles triangle', 'Triángulo isósceles'), T('Rombe', 'Rhombus', 'Rombo'),
      T('Trapezi isòsceles', 'Isosceles trapezium', 'Trapecio isósceles'), T('Hexàgon regular', 'Regular hexagon', 'Hexágono regular'), T('Cercle', 'Circle', 'Círculo')];
    var s = seleccio(c, T('Figura', 'Shape', 'Figura'), FIG, munta);
    var svg = svgNou(box, 'pi-svg'); var out = el('p', { 'class': 'ma-out' }); box.appendChild(out);
    var Ls = [];
    var DIM = [[['c', 5]], [['b', 6], ['a', 4]], [['b', 6], ['h', 4]], [['D', 8], ['d', 6]], [['B', 10], ['b', 4], ['h', 4]], [['c', 4]], [['r', 3]]];
    function munta() {
      c2.innerHTML = ''; Ls = DIM[+s.value].map(function (d) { return lliscador(c2, d[0], 1, 12, 0.5, d[1], dib); }); dib();
    }
    function dib() {
      var f = +s.value, v = Ls.map(function (l) { return l.v; }), h = '', D;
      if (f === 0) { var q = v[0]; D = Dib(svg, [[0, 0], [q, q]], 300, 220); D.poly([[0, 0], [q, 0], [q, q], [0, q]], 'pi-fig'); D.text([q / 2, 0], 'c = ' + fmt(q), '', 0, 12);
        h = '$A=c^2=' + fk(q) + '^2=' + fk(q * q) + '$; $P=4c=' + fk(4 * q) + '$'; }
      else if (f === 1) { var b = v[0], a = v[1]; D = Dib(svg, [[0, 0], [b, a]], 300, 220); D.poly([[0, 0], [b, 0], [b, a], [0, a]], 'pi-fig'); D.text([b / 2, 0], 'b = ' + fmt(b), '', 0, 12); D.text([b, a / 2], 'a = ' + fmt(a), '', 30, 0);
        h = '$A=b\\cdot a=' + fk(b) + '\\cdot ' + fk(a) + '=' + fk(b * a) + '$; $P=2b+2a=' + fk(2 * b + 2 * a) + '$'; }
      else if (f === 2) { var bb = v[0], hh = v[1], l = Math.hypot(bb / 2, hh); D = Dib(svg, [[0, 0], [bb, hh]], 300, 220); D.poly([[0, 0], [bb, 0], [bb / 2, hh]], 'pi-fig'); D.line([bb / 2, 0], [bb / 2, hh], 'pi-d'); D.recte([bb / 2, 0], [bb, 0], [bb / 2, hh]);
        D.text([bb / 2, 0], 'b = ' + fmt(bb), '', 0, 12); D.text([bb / 2, hh / 2], 'h = ' + fmt(hh), 'pi-no', 34, 0);
        h = '$A=\\dfrac{b\\cdot h}{2}=\\dfrac{' + fk(bb) + '\\cdot ' + fk(hh) + '}{2}=' + fk(bb * hh / 2) + '$. ' + T('Costat igual: ', 'Equal side: ', 'Lado igual: ') + '$l=\\sqrt{' + fk(bb / 2) + '^2+' + fk(hh) + '^2}\\approx ' + fk(l) + '$; $P\\approx ' + fk(bb + 2 * l) + '$'; }
      else if (f === 3) { var DD = v[0], d = v[1], cs = Math.hypot(DD / 2, d / 2); D = Dib(svg, [[0, 0], [DD, d]], 300, 220); D.poly([[0, d / 2], [DD / 2, 0], [DD, d / 2], [DD / 2, d]], 'pi-fig'); D.line([0, d / 2], [DD, d / 2], 'pi-d'); D.line([DD / 2, 0], [DD / 2, d], 'pi-d');
        D.text([DD * 0.75, d / 2], 'D = ' + fmt(DD), 'pi-no', 0, -10); D.text([DD / 2, d * 0.75], 'd = ' + fmt(d), 'pi-no', 26, 0);
        h = '$A=\\dfrac{D\\cdot d}{2}=' + fk(DD * d / 2) + '$. ' + T('Costat: ', 'Side: ', 'Lado: ') + '$l=\\sqrt{' + fk(DD / 2) + '^2+' + fk(d / 2) + '^2}\\approx ' + fk(cs) + '$; $P=4l\\approx ' + fk(4 * cs) + '$'; }
      else if (f === 4) { var B = Math.max(v[0], v[1]), b2 = Math.min(v[0], v[1]), ht = v[2], e = (B - b2) / 2, lt = Math.hypot(e, ht); D = Dib(svg, [[0, 0], [B, ht]], 300, 220);
        D.poly([[0, 0], [B, 0], [B - e, ht], [e, ht]], 'pi-fig'); D.line([e, 0], [e, ht], 'pi-d'); D.recte([e, 0], [0, 0], [e, ht]);
        D.text([B / 2, 0], 'B = ' + fmt(B), '', 0, 12); D.text([B / 2, ht], 'b = ' + fmt(b2), '', 0, -12); D.text([e, ht / 2], 'h', 'pi-no', 10, 0);
        h = '$A=\\dfrac{B+b}{2}\\cdot h=\\dfrac{' + fk(B) + '+' + fk(b2) + '}{2}\\cdot ' + fk(ht) + '=' + fk((B + b2) / 2 * ht) + '$. ' + T('Costat oblic: ', 'Slanted side: ', 'Lado oblicuo: ') + '$\\sqrt{' + fk(e) + '^2+' + fk(ht) + '^2}\\approx ' + fk(lt) + '$; $P\\approx ' + fk(B + b2 + 2 * lt) + '$'; }
      else if (f === 5) { var cc = v[0], ap = Math.sqrt(cc * cc - cc * cc / 4), ps = [];
        for (var i = 0; i < 6; i++) ps.push([cc * Math.cos(i * Math.PI / 3), cc * Math.sin(i * Math.PI / 3)]);
        D = Dib(svg, ps, 300, 220); D.poly(ps, 'pi-fig'); D.line([0, 0], ps[0], 'pi-h'); var m = mig(ps[0], ps[1]); D.line([0, 0], m, 'pi-d'); D.recte(m, ps[0], [0, 0]);
        D.text(mig([0, 0], ps[0]), 'r = c', 'pi-nh', 0, 12); D.text(mig([0, 0], m), 'ap', 'pi-no', -6, -10);
        h = '$ap=\\sqrt{' + fk(cc) + '^2-' + fk(cc / 2) + '^2}\\approx ' + fk(ap) + '$; $P=6c=' + fk(6 * cc) + '$; $A=\\dfrac{P\\cdot ap}{2}\\approx ' + fk(6 * cc * ap / 2) + '$'; }
      else { var r = v[0]; D = Dib(svg, [[-r, -r], [r, r]], 300, 220); D.circle([0, 0], r, 'pi-fig'); D.line([0, 0], [r, 0], 'pi-h'); D.text([r / 2, 0], 'r = ' + fmt(r), 'pi-nh', 0, -10);
        h = '$A=\\pi r^2\\approx ' + fk(Math.PI * r * r) + '$; ' + T('longitud', 'circumference', 'longitud') + ' $L=2\\pi r\\approx ' + fk(2 * Math.PI * r) + '$'; }
      out.innerHTML = h + '.'; km(out);
    }
    munta();
  }

  // ─── 8. Troba el triangle amagat ─────────────────────────────────────
  function appFigura(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var enun = el('p', { 'class': 'ma-out' }); box.appendChild(enun);
    var svg = svgNou(box, 'pi-svg');
    var c2 = el('div', { 'class': 'ma-ctls' }); box.appendChild(c2);
    var inp = entrada(c2, T('Resultat', 'Answer', 'Resultado'), 7);
    var out = el('p', { 'class': 'ma-out' }); box.appendChild(out);
    var cas;
    function nou() {
      var t = rand(0, 5), a, b, D;
      inp.value = ''; out.innerHTML = '';
      if (t === 0) { a = rand(3, 12); cas = { r: a * Math.SQRT2, e: T('Un quadrat té ' + a + ' cm de costat. Quant fa la <b>diagonal</b>?', 'A square has sides of ' + a + ' cm. How long is its <b>diagonal</b>?', 'Un cuadrado tiene ' + a + ' cm de lado. ¿Cuánto mide la <b>diagonal</b>?'),
        s: '$d^2=' + a + '^2+' + a + '^2=' + (2 * a * a) + '\\Rightarrow d=' + resArrel(2 * a * a) + '$ cm',
        f: function (m) { D = Dib(svg, [[0, 0], [a, a]], 300, 220); D.poly([[0, 0], [a, 0], [a, a], [0, a]], 'pi-fig'); D.line([0, 0], [a, a], 'pi-d'); D.text([a / 2, 0], a + ' cm', '', 0, 12); D.text([a / 2, a / 2], 'd ?', 'pi-no', -14, -10);
          if (m) { D.poly([[0, 0], [a, 0], [a, a]], 'pi-q2'); D.recte([a, 0], [0, 0], [a, a]); } } }; }
      else if (t === 1) { a = rand(4, 15); b = rand(2, 10); cas = { r: Math.hypot(a, b), e: T('Un rectangle fa ' + a + ' cm de base i ' + b + ' cm d\'alçada. Quant fa la <b>diagonal</b>?', 'A rectangle has a base of ' + a + ' cm and a height of ' + b + ' cm. How long is its <b>diagonal</b>?', 'Un rectángulo mide ' + a + ' cm de base y ' + b + ' cm de altura. ¿Cuánto mide la <b>diagonal</b>?'),
        s: '$d^2=' + a + '^2+' + b + '^2=' + (a * a + b * b) + '\\Rightarrow d=' + resArrel(a * a + b * b) + '$ cm',
        f: function (m) { D = Dib(svg, [[0, 0], [a, b]], 300, 220); D.poly([[0, 0], [a, 0], [a, b], [0, b]], 'pi-fig'); D.line([0, 0], [a, b], 'pi-d'); D.text([a / 2, 0], a + ' cm', '', 0, 12); D.text([a, b / 2], b + ' cm', '', 28, 0);
          if (m) { D.poly([[0, 0], [a, 0], [a, b]], 'pi-q2'); D.recte([a, 0], [0, 0], [a, b]); } } }; }
      else if (t === 2) { a = 2 * rand(2, 8); var hh = Math.sqrt(a * a - a * a / 4); cas = { r: hh, e: T('Un triangle equilàter fa ' + a + ' cm de costat. Quant fa l\'<b>alçada</b>?', 'An equilateral triangle has sides of ' + a + ' cm. How long is its <b>height</b>?', 'Un triángulo equilátero mide ' + a + ' cm de lado. ¿Cuánto mide la <b>altura</b>?'),
        s: '$h^2=' + a + '^2-' + (a / 2) + '^2=' + (a * a - a * a / 4) + '\\Rightarrow h=' + resArrel(a * a - a * a / 4) + '$ cm',
        f: function (m) { D = Dib(svg, [[0, 0], [a, hh]], 300, 220); D.poly([[0, 0], [a, 0], [a / 2, hh]], 'pi-fig'); D.line([a / 2, 0], [a / 2, hh], 'pi-d'); D.text([a / 4, hh / 2], a + ' cm', '', -24, 0); D.text([a / 2, hh / 2], 'h ?', 'pi-no', 18, 0);
          if (m) { D.poly([[a / 2, 0], [a, 0], [a / 2, hh]], 'pi-q2'); D.recte([a / 2, 0], [a, 0], [a / 2, hh]); D.text([a * 0.75, 0], (a / 2) + ' cm', 'pi-nh', 0, 12); } } }; }
      else if (t === 3) { a = 2 * rand(3, 10); b = 2 * rand(2, 7); cas = { r: Math.hypot(a / 2, b / 2), e: T('Les diagonals d\'un rombe fan ' + a + ' cm i ' + b + ' cm. Quant fa el <b>costat</b>?', 'The diagonals of a rhombus are ' + a + ' cm and ' + b + ' cm. How long is a <b>side</b>?', 'Las diagonales de un rombo miden ' + a + ' cm y ' + b + ' cm. ¿Cuánto mide el <b>lado</b>?'),
        s: '$l^2=' + (a / 2) + '^2+' + (b / 2) + '^2=' + (a * a / 4 + b * b / 4) + '\\Rightarrow l=' + resArrel(a * a / 4 + b * b / 4) + '$ cm',
        f: function (m) { D = Dib(svg, [[0, 0], [a, b]], 300, 220); D.poly([[0, b / 2], [a / 2, 0], [a, b / 2], [a / 2, b]], 'pi-fig'); D.line([0, b / 2], [a, b / 2], 'pi-d'); D.line([a / 2, 0], [a / 2, b], 'pi-d');
          D.text([a * 0.25, b / 2], a + ' cm', 'pi-no', 0, 12); D.text([a / 2, b * 0.25], b + ' cm', 'pi-no', 22, 0); D.text(mig([a, b / 2], [a / 2, b]), 'l ?', '', 14, -10);
          if (m) { D.poly([[a / 2, b / 2], [a, b / 2], [a / 2, b]], 'pi-q2'); D.recte([a / 2, b / 2], [a, b / 2], [a / 2, b]); } } }; }
      else if (t === 4) { a = rand(2, 10); var ap = Math.sqrt(a * a - a * a / 4); cas = { r: ap, e: T('Un hexàgon regular fa ' + a + ' cm de costat. Quant fa l\'<b>apotema</b>?', 'A regular hexagon has sides of ' + a + ' cm. How long is its <b>apothem</b>?', 'Un hexágono regular mide ' + a + ' cm de lado. ¿Cuánto mide la <b>apotema</b>?'),
        s: T('A l\'hexàgon, radi = costat: ', 'In a hexagon, radius = side: ', 'En el hexágono, radio = lado: ') + '$ap^2=' + a + '^2-' + fk(a / 2) + '^2=' + fk(a * a - a * a / 4) + '\\Rightarrow ap=' + resArrel(a * a - a * a / 4) + '$ cm',
        f: function (m) { var ps = []; for (var i = 0; i < 6; i++) ps.push([a * Math.cos(i * Math.PI / 3), a * Math.sin(i * Math.PI / 3)]);
          D = Dib(svg, ps, 300, 220); D.poly(ps, 'pi-fig'); var mm = mig(ps[0], ps[1]); D.line([0, 0], mm, 'pi-d'); D.text(mig(ps[1], ps[2]), a + ' cm', '', 0, -12); D.text(mig([0, 0], mm), 'ap ?', 'pi-no', -10, -12);
          if (m) { D.poly([[0, 0], ps[0], mm], 'pi-q2'); D.recte(mm, ps[0], [0, 0]); D.text(mig([0, 0], ps[0]), 'r = ' + a, 'pi-nh', 0, 12); } } }; }
      else { a = rand(5, 13); b = 2 * rand(2, a - 1); var al = Math.sqrt(a * a - b * b / 4); cas = { r: al, e: T('Un triangle isòsceles té els costats iguals de ' + a + ' cm i la base de ' + b + ' cm. Quant fa l\'<b>alçada</b>?', 'An isosceles triangle has equal sides of ' + a + ' cm and a base of ' + b + ' cm. How long is its <b>height</b>?', 'Un triángulo isósceles tiene los lados iguales de ' + a + ' cm y la base de ' + b + ' cm. ¿Cuánto mide la <b>altura</b>?'),
        s: '$h^2=' + a + '^2-' + (b / 2) + '^2=' + (a * a - b * b / 4) + '\\Rightarrow h=' + resArrel(a * a - b * b / 4) + '$ cm',
        f: function (m) { D = Dib(svg, [[0, 0], [b, al]], 300, 220); D.poly([[0, 0], [b, 0], [b / 2, al]], 'pi-fig'); D.line([b / 2, 0], [b / 2, al], 'pi-d'); D.text([b / 2, 0], b + ' cm', '', 0, 12); D.text([b / 4, al / 2], a + ' cm', '', -26, 0); D.text([b / 2, al / 2], 'h ?', 'pi-no', 18, 0);
          if (m) { D.poly([[b / 2, 0], [b, 0], [b / 2, al]], 'pi-q2'); D.recte([b / 2, 0], [b, 0], [b / 2, al]); } } }; }
      enun.innerHTML = cas.e + ' ' + T('(dues xifres decimals si no és exacte)', '(two decimal places if not exact)', '(dos decimales si no es exacto)');
      cas.f(false);
    }
    boto(c2, T('Comprova', 'Check', 'Comprueba'), function () {
      var v = llegeixNum(inp.value);
      if (isNaN(v)) { out.innerHTML = MA(T('Escriu un nombre.', 'Type a number.', 'Escribe un número.')); return; }
      out.innerHTML = Math.abs(v - cas.r) < 0.011 ? BE(T('Correcte! ', 'Correct! ', '¡Correcto! ')) + cas.s + '.' : MA(T('Encara no. ', 'Not yet. ', 'Todavía no. ')) + T('Busca el triangle rectangle amagat i quin costat és la hipotenusa.', 'Look for the hidden right triangle and decide which side is the hypotenuse.', 'Busca el triángulo rectángulo escondido y qué lado es la hipotenusa.');
      km(out);
    });
    boto(c2, T('Mostra el triangle', 'Show the triangle', 'Muestra el triángulo'), function () { cas.f(true); out.innerHTML = cas.s + '.'; km(out); });
    boto(c, T('Una altra figura', 'Another shape', 'Otra figura'), nou);
    nou();
  }

  // ─── 9. Les polzades d'una pantalla ──────────────────────────────────
  function appPolzades(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var P = lliscador(c, T('polzades', 'inches', 'pulgadas'), 5, 85, 1, 55, dib);
    var FM = [[16, 9], [4, 3], [21, 9], [19.5, 9]];
    var s = seleccio(c, T('Format', 'Format', 'Formato'), ['16:9 (' + T('tele', 'TV', 'tele') + ')', '4:3 (' + T('tauleta', 'tablet', 'tableta') + ')', '21:9 (' + T('cinema', 'cinema', 'cine') + ')', '19,5:9 (' + T('mòbil', 'phone', 'móvil') + ')'], dib);
    var svg = svgNou(box, 'pi-svg'); var out = el('p', { 'class': 'ma-out' }); box.appendChild(out);
    function dib() {
      var p = P.v, f = FM[+s.value], d = p * 2.54, k = Math.hypot(f[0], f[1]), w = d * f[0] / k, h = d * f[1] / k;
      var D = Dib(svg, [[0, 0], [w, h]], 340, 220, 24);
      D.poly([[0, 0], [w, 0], [w, h], [0, h]], 'pi-q'); D.line([0, 0], [w, h], 'pi-h');
      D.text([w / 2, 0], fmt(w, 1) + ' cm', 'pi-nc', 0, 12); D.text([w, h / 2], fmt(h, 1) + ' cm', 'pi-nc', 32, 0); D.text([w / 2, h / 2], fmt(d, 1) + ' cm', 'pi-nh', 0, -12);
      out.innerHTML = T('Diagonal: ', 'Diagonal: ', 'Diagonal: ') + '$' + fk(p) + '\\cdot 2{,}54=' + fk(d, 1) + '$ cm. ' +
        T('Els costats són ', 'The sides are ', 'Los lados son ') + '$' + fk(f[0]) + 'k$ ' + T('i', 'and', 'y') + ' $' + fk(f[1]) + 'k$: $(' + fk(f[0]) + 'k)^2+(' + fk(f[1]) + 'k)^2=' + fk(d, 1) + '^2\\Rightarrow k\\approx ' + fk(d / k, 2) + '$. ' +
        T('Amplada ', 'Width ', 'Ancho ') + '$\\approx ' + fk(w, 1) + '$ cm, ' + T('alçada ', 'height ', 'alto ') + '$\\approx ' + fk(h, 1) + '$ cm, ' + T('superfície ', 'area ', 'superficie ') + '$\\approx ' + fk(w * h / 10000, 2) + '\\text{ m}^2$.';
      if (EN) out.innerHTML = out.innerHTML.replace('2{,}54', '2.54');
      km(out);
    }
    dib();
  }

  var APPS = { triangle: appTriangle, catets: appCatets, demostra: appDemostra, hipotenusa: appHipotenusa, escala: appEscala,
    reciproc: appReciproc, arees: appArees, figura: appFigura, polzades: appPolzades };
  function inicia() {
    document.querySelectorAll('.mini-app[data-app]').forEach(function (box) {
      var f = APPS[box.getAttribute('data-app')];
      try { if (f) f(box); } catch (e) { box.textContent = T('No s\'ha pogut carregar la mini-app.', 'The mini-app could not be loaded.', 'No se ha podido cargar la mini-app.'); if (window.console) console.error(e); }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', inicia); else inicia();
})();
