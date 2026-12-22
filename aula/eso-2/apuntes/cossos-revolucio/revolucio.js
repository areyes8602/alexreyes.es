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
  // ─── Cossos de revolució (2n ESO): utilitats ─────────────────────────
  var NS2 = 'http://www.w3.org/2000/svg';
  function svgNou(box, cls) { var s = document.createElementNS(NS2, 'svg'); s.setAttribute('class', 'ma-svg po-svg ' + (cls || '')); box.appendChild(s); return s; }
  var BE = function (t) { return '<span class="ma-bien">' + t + '</span>'; };
  var MA = function (t) { return '<span class="ma-mal">' + t + '</span>'; };
  // Un nombre per a KaTeX: la coma decimal entre claus.
  function fk(x, d) { var s = fmt(x, d); return EN ? s : s.replace(',', '{,}'); }
  // Arrodonir a les centèsimes (i seguir amb aquest valor, com a classe).
  function r2(x) { return Math.round((x + 1e-9) * 100) / 100; }
  function esEnter(x) { return Math.abs(x - Math.round(x)) < 1e-9; }
  // L'arrel d'un nombre: exacta si és entera, si no aproximada a les centèsimes.
  function resArrel(q) {
    var r = Math.sqrt(q), qs = esEnter(q) ? fk(Math.round(q)) : fk(q, 2);
    if (esEnter(r)) return '\\sqrt{' + qs + '}=' + fk(Math.round(r));
    return '\\sqrt{' + qs + '}\\approx ' + fk(r, 2);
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
    function cami(ps) { return ps.map(function (p, i) { var q = P(p); return (i ? 'L' : 'M') + q[0].toFixed(1) + ',' + q[1].toFixed(1); }).join(''); }
    return {
      P: P, k: k, add: add, svg: svg,
      poly: function (ps, cls, estil) { var e = add('polygon', { points: ps.map(function (p) { var q = P(p); return q[0].toFixed(1) + ',' + q[1].toFixed(1); }).join(' '), 'class': cls || '' }); if (estil) e.setAttribute('style', estil); return e; },
      path: function (ps, cls, tanca) { return add('path', { d: cami(ps) + (tanca ? 'Z' : ''), 'class': cls }); },
      line: function (a, b, cls) { var p = P(a), q = P(b); return add('line', { x1: p[0], y1: p[1], x2: q[0], y2: q[1], 'class': cls }); },
      punt: function (c, cls, rr) { var p = P(c); return add('circle', { cx: p[0], cy: p[1], r: rr || 3.8, 'class': cls }); },
      // Una el·lipse de semieixos a (horitzontal) i b (vertical) en unitats del problema.
      ellipse: function (c, a, b, cls) { var p = P(c); return add('ellipse', { cx: p[0], cy: p[1], rx: Math.max(0.1, a * k), ry: Math.max(0.1, b * k), 'class': cls }); },
      // Mitja el·lipse: la de davant (dav=true) o la de darrere.
      arc: function (c, a, b, dav, cls) {
        var ps = []; for (var i = 0; i <= 40; i++) { var t = Math.PI * i / 40; ps.push([c[0] + a * Math.cos(t), c[1] + (dav ? -1 : 1) * b * Math.sin(t)]); }
        return this.path(ps, cls);
      },
      text: function (p, t, cls, dx, dy, anc) { var q = P(p); var e = add('text', { x: q[0] + (dx || 0), y: q[1] + (dy || 0), 'class': 'pi-n ' + (cls || ''), 'text-anchor': anc || 'middle', 'dominant-baseline': 'middle' }); e.textContent = t; return e; },
      recte: function (V, A, B) {
        var s = 9 / k, ua = [A[0] - V[0], A[1] - V[1]], ub = [B[0] - V[0], B[1] - V[1]];
        var la = Math.hypot(ua[0], ua[1]), lb = Math.hypot(ub[0], ub[1]);
        ua = [ua[0] / la * s, ua[1] / la * s]; ub = [ub[0] / lb * s, ub[1] / lb * s];
        return this.poly([V, [V[0] + ua[0], V[1] + ua[1]], [V[0] + ua[0] + ub[0], V[1] + ua[1] + ub[1]], [V[0] + ub[0], V[1] + ub[1]]], 'pi-ang');
      }
    };
  }
  // Un cos de revolució de perfil, en 2D (el·lipses aplanades): cilindre, con o tronc.
  // o: {r (base), rd (dalt; 0 = con), h, y0, base: 0|1, dalt: 0|1, cls, tapa}
  var ACH = 0.28;

  // ─── Els cossos, amb el visor comú de la web (assets/js/cos3d.js) ───
  var D0 = [Math.cos(0.3), Math.sin(0.3)];  // cap on van els radis i les generatrius: al davant, a la dreta
  function px(r, y) { return [r * D0[0], y || 0, r * D0[1]]; }
  function cos(svg, sp, e) { window.Cos3D.pinta(svg, sp, e); }
  // Arrossegar sobre el dibuix el fa girar, i a sota hi ha el lliscador d'opacitat (assets/js/cos3d.js).
  function giratori(svg, e, cb) {
    window.Cos3D.viu(svg, e, cb);
    var g = svg.closest('.mini-app'), on = svg.parentNode; g.classList.add('c3-grup');
    window.Cos3D.eines(g, on.classList.contains('po-dos') ? on : svg);
  }

  // Les tres línies de l'àrea, amb π i arrodonint a les centèsimes.
  function liniesArea(r, h, nb, g) {
    var AB = r2(Math.PI * r * r), AL = g === undefined ? r2(2 * Math.PI * r * h) : r2(Math.PI * r * g), A = r2(nb * AB + AL);
    var lAB = '$A_B=\\pi\\cdot ' + fk(r) + '^2\\approx ' + fk(AB) + '$';
    var lAL = g === undefined ? '$A_L=2\\pi\\cdot ' + fk(r) + '\\cdot ' + fk(h) + '\\approx ' + fk(AL) + '$' : '$A_L=\\pi\\cdot ' + fk(r) + '\\cdot ' + fk(g) + '\\approx ' + fk(AL) + '$';
    var lA = '$A=' + (nb === 2 ? '2\\cdot ' + fk(AB) + '+' : (nb === 1 ? fk(AB) + '+' : '')) + fk(AL) + (nb ? '=' + fk(A) : '') + '$';
    return { AB: AB, AL: AL, A: A, html: '<ol class="eq-passos"><li>' + lAB + '</li><li>' + lAL + '</li><li>' + lA + '</li></ol>' };
  }

  // ─── 1. Girar una figura plana ──────────────────────────────────────
  function perfilSemicercle(r) { var p = []; for (var i = 0; i <= 18; i++) { var t = -Math.PI / 2 + Math.PI * i / 18; p.push([r * Math.cos(t), r + r * Math.sin(t)]); } return p; }
  function appGir(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var figs = [T('Rectangle', 'Rectangle', 'Rectángulo'), T('Triangle rectangle', 'Right triangle', 'Triángulo rectángulo'), T('Semicercle', 'Semicircle', 'Semicírculo'), T('Rectangle i triangle', 'Rectangle and triangle', 'Rectángulo y triángulo')];
    var sF = seleccio(c, T('Figura', 'Shape', 'Figura'), figs, dib);
    var G = lliscador(c, T('angle girat (°)', 'angle turned (°)', 'ángulo girado (°)'), 0, 360, 10, 120, dib);
    var e = { az: 0.6, el: 0.38 };
    var svg = svgNou(box); giratori(svg, e, dib); var out = el('p', { 'class': 'ma-out' }); box.appendChild(out);
    var PERF = [
      [[0, 0], [1, 0], [1, 2], [0, 2]],
      [[0, 0], [1.1, 0], [0, 2.2]],
      perfilSemicercle(1.1),
      [[0, 0], [0.8, 0], [0.8, 1.5], [0, 2.4]]
    ];
    var NOMS = [T('un cilindre', 'a cylinder', 'un cilindro'), T('un con', 'a cone', 'un cono'), T('una esfera', 'a sphere', 'una esfera'), T('un cilindre amb un con a sobre (com un llapis)', 'a cylinder with a cone on top (like a pencil)', 'un cilindro con un cono encima (como un lápiz)')];
    function dib() {
      var k = +sF.value, prof = PERF[k], a = G.v * Math.PI / 180, ple = G.v >= 360, ymax = 0;
      prof.forEach(function (p) { ymax = Math.max(ymax, p[1]); });
      function full(f) { return prof.map(function (q) { return [q[0] * Math.cos(f), q[1], q[0] * Math.sin(f)]; }); }
      var C = [], ext = []; [0, 1, 2, 3].forEach(function (i) { ext = ext.concat(full(i * Math.PI / 2)); });
      if (ple && k === 2) C.push({ k: 'esfera', r: 1.1, o: [0, 1.1, 0] });
      else if (a > 0) C.push({ k: 'rev', p: prof, ang: a, suau: k === 2 });
      // El perfil, on ha començat i on ha arribat (rosa).
      cos(svg, { w: 340, h: 280, m: 14, c: C, x: ext, g: ple ? [] : (a > 0 ? [[full(0), 'b', 0.3]] : []).concat([[full(a), 'r', 0.7]]),
        s: [[[0, -0.3, 0], [0, ymax + 0.35, 0], 'x']], t: [[[0, ymax + 0.35, 0], T('eix', 'axis', 'eje'), 'n', [1, 0.3]]] }, e);
      svg.setAttribute('aria-label', figs[k]);
      out.innerHTML = (G.v >= 360 ? BE(T('Volta completa: ', 'Full turn: ', 'Vuelta completa: ')) + T('surt ', 'you get ', 'sale ') + NOMS[k] + '.'
        : T('Ha girat ', 'It has turned ', 'Ha girado ') + fmt(G.v, 0) + '°. ' + T('Porta el lliscador fins a 360° per veure el cos sencer.', 'Take the slider to 360° to see the whole solid.', 'Lleva el deslizador hasta 360° para ver el cuerpo entero.'));
    }
    dib();
  }

  // ─── 2. Obrir el cilindre ───────────────────────────────────────────
  function appDesenvolupament(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var Rr = lliscador(c, 'r (cm)', 1, 5, 0.5, 2, dib), Hh = lliscador(c, 'h (cm)', 1, 8, 0.5, 5, dib), Ob = lliscador(c, T('obrir', 'unroll', 'abrir'), 0, 1, 0.05, 0.4, dib);
    km(c);
    var dos = el('div', { 'class': 'po-dos' }); box.appendChild(dos);
    var e = { az: 0.35, el: 0.3 };
    var s1 = svgNou(dos); giratori(s1, e, dib); var s2 = svgNou(dos);
    var out = el('div', { 'class': 'ma-out' }); box.appendChild(out);
    function dib() {
      var r = Rr.v, h = Hh.v, t = Ob.v, Lt = 2 * Math.PI * r, n = 48, C = [];
      // El full lateral: un cilindre de radi R = r/(1−t) tangent a l'origen; amb t = 1 queda pla.
      function P(s, y) {
        if (t > 0.999) return [s - Lt / 2, y, 0];
        var R = r / (1 - t), f = s / R - Lt / (2 * R);
        return [R * Math.sin(f), y, R - R * Math.cos(f) - r];
      }
      var v = []; for (var i = 0; i <= n; i++) v.push(Lt * i / n);
      if (t > 0) for (i = 0; i < n; i++) C.push([P(v[i], 0), P(v[i + 1], 0), P(v[i + 1], h), P(v[i], h)]);
      var vora = v.map(function (q) { return P(q, 0); }).concat(v.slice().reverse().map(function (q) { return P(q, h); }), [P(0, 0)]);
      cos(s1, { w: 300, h: 250, m: 10, c: t > 0 ? [{ k: 'malla', f: C }] : [{ k: 'cilindre', r: r, h: h, cb: 't' }], l: t > 0 ? [[vora, 'b']] : [], x: [[-Lt / 2, 0, 0], [Lt / 2, h, 0], [0, 0, -2 * r], [0, h, 2 * r]] }, e);
      s1.setAttribute('aria-label', T('Cilindre que s’obre', 'Cylinder being unrolled', 'Cilindro que se abre'));
      // El desenvolupament pla: rectangle 2πr × h i dues bases.
      var D2 = Dib(s2, [[0, -2 * r - 0.4], [Lt, h + 2 * r + 0.4]], 300, 250, 26);
      D2.poly([[0, 0], [Lt, 0], [Lt, h], [0, h]], 'po-net');
      D2.add('circle', { cx: D2.P([r, h + r])[0], cy: D2.P([r, h + r])[1], r: r * D2.k, 'class': 'po-net po-b' });
      D2.add('circle', { cx: D2.P([r, -r])[0], cy: D2.P([r, -r])[1], r: r * D2.k, 'class': 'po-net po-b' });
      D2.text([Lt / 2, h / 2], '2πr ≈ ' + fmt(r2(Lt)), 'po-nb', 0, 0);
      D2.text([Lt, h / 2], 'h = ' + fmt(h), 'po-nr', 6, 0, 'start');
      s2.setAttribute('aria-label', T('Desenvolupament del cilindre', 'Net of the cylinder', 'Desarrollo del cilindro'));
      out.innerHTML = '<p>' + T('El rectangle fa ', 'The rectangle is ', 'El rectángulo mide ') + '$2\\pi r=2\\pi\\cdot ' + fk(r) + '\\approx ' + fk(r2(Lt)) + '$ cm ' + T('de base', 'long', 'de base') + ' ' + T('i', 'and', 'y') + ' $h=' + fk(h) + '$ cm ' + T('d’altura: és la longitud de la circumferència de la base.', 'high: its base is the length of the circle of the base.', 'de altura: es la longitud de la circunferencia de la base.') + '</p>';
      km(out);
    }
    dib();
  }

  // ─── 3. Àrea del cilindre (llauna, got o tub) ───────────────────────
  function appAreaCilindre(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var Rr = lliscador(c, 'r (cm)', 1, 10, 0.5, 3, dib), Hh = lliscador(c, 'h (cm)', 1, 20, 0.5, 10, dib);
    var sO = seleccio(c, T('Objecte', 'Object', 'Objeto'), [T('Llauna (dues bases)', 'Can (two bases)', 'Lata (dos bases)'), T('Got (una base)', 'Glass (one base)', 'Vaso (una base)'), T('Tub (sense bases)', 'Tube (no bases)', 'Tubo (sin bases)')], dib);
    km(c);
    var dos = el('div', { 'class': 'po-dos' }); box.appendChild(dos);
    var svg = svgNou(dos), e = { az: 0.35, el: 0.33 }; giratori(svg, e, dib); var out = el('div', { 'class': 'ma-out' }); dos.appendChild(out);
    function dib() {
      var r = Rr.v, h = Hh.v, k = +sO.value, nb = [2, 1, 0][k];
      cos(svg, { w: 260, h: 260, m: 28, c: [{ k: 'cilindre', r: r, h: h, cb: 't', sense: [['', 'dalt', 'dalt baix'][k]].join(' ').split(' ') }], s: [[[0, h, 0], px(r, h), 'r', 'r'], [px(r), px(r, h), 'h', 'h']] }, e);
      svg.setAttribute('aria-label', sO.options[k].text);
      var L = liniesArea(r, h, nb);
      out.innerHTML = L.html + '<p class="ma-nota">' + [T('Les dues bases (ambre) i la cara lateral.', 'The two bases (amber) and the side.', 'Las dos bases (ámbar) y la cara lateral.'), T('El got no té tapa: només una base.', 'A glass has no lid: just one base.', 'El vaso no tiene tapa: solo una base.'), T('Un tub no té bases: $A=A_L$.', 'A tube has no bases: $A=A_L$.', 'Un tubo no tiene bases: $A=A_L$.')][k] + ' ' + T('Unitats: cm².', 'Units: cm².', 'Unidades: cm².') + '</p>';
      km(out);
    }
    dib();
  }

  // ─── 4. La generatriu del con ───────────────────────────────────────
  function appGeneratriu(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var Rr = lliscador(c, 'r (cm)', 1, 8, 0.5, 3, dib), Hh = lliscador(c, 'h (cm)', 1, 12, 0.5, 4, dib);
    km(c);
    var dos = el('div', { 'class': 'po-dos' }); box.appendChild(dos);
    var svg = svgNou(dos), e = { az: 0.35, el: 0.3 }; giratori(svg, e, dib); var out = el('div', { 'class': 'ma-out' }); dos.appendChild(out);
    function dib() {
      var r = Rr.v, h = Hh.v;
      var O = [0, 0, 0], A = [0, h, 0], B = px(r);
      cos(svg, { w: 260, h: 260, m: 26, c: [{ k: 'con', r: r, h: h }], g: [[[O, B, A], 't', 0.6, 0]], a: [[O, B, A]], s: [[O, A, 'h', 'h'], [O, B, 'r', 'r'], [B, A, 'g', 'g']] }, e);
      svg.setAttribute('aria-label', T('Con amb el triangle rectangle de dins', 'Cone with the right triangle inside', 'Cono con el triángulo rectángulo de dentro'));
      var q = r * r + h * h, g = r2(Math.sqrt(q));
      out.innerHTML = '<ol class="eq-passos"><li>$g^2=h^2+r^2=' + fk(h) + '^2+' + fk(r) + '^2=' + fk(q, 2) + '$</li><li>$g=' + resArrel(q) + '$ cm</li></ol>' +
        '<p class="ma-nota">' + T('Gira el con: el triangle rectangle de dins sempre és el mateix, miris des d’on miris.', 'Turn the cone: the right triangle inside is always the same, wherever you look from.', 'Gira el cono: el triángulo rectángulo de dentro siempre es el mismo, mires desde donde mires.') + '</p>';
      km(out);
      return g;
    }
    dib();
  }

  // ─── 5. Desplegar el con: el sector ─────────────────────────────────
  function appSector(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var Rr = lliscador(c, 'r (cm)', 1, 6, 0.5, 3, dib), Gg = lliscador(c, 'g (cm)', 2, 12, 0.5, 6, dib);
    km(c);
    var dos = el('div', { 'class': 'po-dos' }); box.appendChild(dos);
    var svg = svgNou(dos); var out = el('div', { 'class': 'ma-out' }); dos.appendChild(out);
    function dib() {
      var r = Rr.v, g = Gg.v;
      if (g <= r) { g = r + 0.5; Gg.set(g); }
      var ang = 2 * Math.PI * r / g, ps = [[0, 0]];
      for (var i = 0; i <= 60; i++) { var t = Math.PI / 2 - ang / 2 + ang * i / 60; ps.push([g * Math.cos(t), g * Math.sin(t)]); }
      var D = Dib(svg, [[-g, -2 * r - 0.4], [g, g + 0.3]], 260, 260, 14);
      D.poly(ps, 'po-net');
      D.add('circle', { cx: D.P([0, -r])[0], cy: D.P([0, -r])[1], r: r * D.k, 'class': 'po-net po-b' });
      var a0 = Math.PI / 2 - ang / 2; D.line([0, 0], [g * Math.cos(a0), g * Math.sin(a0)], 'rv-g');
      D.text([g * Math.cos(a0) / 2, g * Math.sin(a0) / 2], 'g', 'po-nv', 8, 4, 'start');
      D.line([0, -r], [r, -r], 'rv-r'); D.text([r / 2, -r], 'r', 'po-nb', 0, -8);
      svg.setAttribute('aria-label', T('Desenvolupament del con', 'Net of the cone', 'Desarrollo del cono'));
      var L = liniesArea(r, 0, 1, g), graus = 360 * r / g;
      out.innerHTML = L.html + '<p class="ma-nota">' + T('L’arc del sector fa $2\\pi r$, com la vora de la base. El sector és ', 'The arc of the sector is $2\\pi r$, like the edge of the base. The sector is ', 'El arco del sector mide $2\\pi r$, como el borde de la base. El sector es ') +
        '$\\frac{r}{g}=\\frac{' + fk(r) + '}{' + fk(g) + '}$ ' + T('del cercle de radi $g$: ', 'of the circle of radius $g$: ', 'del círculo de radio $g$: ') + '$' + fk(graus, 1) + '^\\circ$.</p>';
      km(out);
    }
    dib();
  }

  // ─── 6. L'àrea de l'esfera ──────────────────────────────────────────
  function appEsfera(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var Rr = lliscador(c, 'r (cm)', 1, 10, 0.5, 3, dib);
    km(c);
    var s0 = svgNou(box), e = { az: 0.35, el: 0.33 }; giratori(s0, e, dib);
    var svg = svgNou(box); svg.style.maxWidth = '560px';
    var out = el('div', { 'class': 'ma-out' }); box.appendChild(out);
    function dib() {
      var r = Rr.v, u = 1;
      cos(s0, { w: 280, h: 250, m: 14, c: [{ k: 'cilindre', r: 1, h: 2, c: 'g', o: [0, -1, 0] }, { k: 'esfera', r: 0.97 }], s: [[[0, 0, 0], px(1), 'r', 'r = ' + fmt(r)]], p: [[[0, 0, 0]]] }, e);
      s0.setAttribute('aria-label', T('Esfera dins del cilindre que l’envolta', 'Sphere inside the cylinder around it', 'Esfera dentro del cilindro que la rodea'));
      var D = Dib(svg, [[-1.3, -1.35], [9.6, 1.35]], 560, 170, 10);
      // L'esfera (radi 1 al dibuix) amb l'equador.
      D.add('circle', { cx: D.P([0, 0])[0], cy: D.P([0, 0])[1], r: u * D.k, 'class': 'rv-esf' });
      D.arc([0, 0], u, ACH * u, true, 'rv-l'); D.arc([0, 0], u, ACH * u, false, 'rv-oc');
      D.text([1.6, 0], '=', '', 0, 0);
      // Quatre cercles màxims.
      for (var i = 0; i < 4; i++) {
        var cx = 2.3 + i * 1.05 + 0.5;
        D.add('circle', { cx: D.P([cx, 0])[0], cy: D.P([cx, 0])[1], r: 0.5 * D.k, 'class': 'po-net po-b' });
      }
      D.text([7.2, 0], '=', '', 0, 0);
      // El cilindre que l'envolta: només la cara lateral (2πr · 2r).
      D.poly([[7.6, -1], [9.5, -1], [9.5, 1], [7.6, 1]], 'po-net');
      D.text([8.55, 0], '2πr · 2r', 'po-nb', 0, 0);
      svg.setAttribute('aria-label', T('L’esfera, quatre cercles màxims i la cara lateral del cilindre', 'The sphere, four great circles and the side of the cylinder', 'La esfera, cuatro círculos máximos y la cara lateral del cilindro'));
      var A = r2(4 * Math.PI * r * r), c1 = r2(Math.PI * r * r);
      out.innerHTML = '<ol class="eq-passos"><li>' + T('Un cercle màxim: ', 'One great circle: ', 'Un círculo máximo: ') + '$\\pi\\cdot ' + fk(r) + '^2\\approx ' + fk(c1) + '$ cm²</li>' +
        '<li>' + T('Esfera: ', 'Sphere: ', 'Esfera: ') + '$A=4\\pi\\cdot ' + fk(r) + '^2\\approx ' + fk(A) + '$ cm² ' + T('(quatre cercles màxims)', '(four great circles)', '(cuatro círculos máximos)') + '</li>' +
        '<li>' + T('Cilindre d’Arquimedes, cara lateral: ', 'Archimedes’ cylinder, side: ', 'Cilindro de Arquímedes, cara lateral: ') + '$2\\pi\\cdot ' + fk(r) + '\\cdot ' + fk(2 * r) + '\\approx ' + fk(A) + '$ cm² ' + BE('✓') + '</li></ol>';
      km(out);
    }
    dib();
  }

  // ─── 7. Arquimedes: con, esfera i cilindre (1 : 2 : 3) ──────────────
  function appArquimedes(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var Rr = lliscador(c, 'r (cm)', 1, 6, 0.5, 3, function () { nivell = 0; dib(); });
    km(c);
    var b = el('div', { 'class': 'po-btns' }); box.appendChild(b);
    var tres = el('div', { 'class': 'po-dos c3-tres' }); box.appendChild(tres);
    var e = { az: 0.35, el: 0.3 }, S = [0, 1, 2].map(function () { var s = svgNou(tres); giratori(s, e, dib); return s; });
    var out = el('div', { 'class': 'ma-out' }); box.appendChild(out);
    var nivell = 0, objectiu = 0, fet = [], anim = null;
    boto(b, T('Aboca el con', 'Pour the cone', 'Vuelca el cono'), function () { aboca(1, 'con'); });
    boto(b, T('Aboca l’esfera', 'Pour the sphere', 'Vuelca la esfera'), function () { aboca(2, 'esf'); });
    boto(b, T('Buida', 'Empty', 'Vacía'), function () { nivell = objectiu = 0; fet = []; dib(); });
    function aboca(terços, nom) {
      if (objectiu + terços > 3) { out.innerHTML = MA(T('Ja no hi cap: el cilindre vessaria.', 'It does not fit: the cylinder would overflow.', 'Ya no cabe: el cilindro rebosaría.')); return; }
      objectiu += terços; fet.push(nom);
      if (anim) cancelAnimationFrame(anim);
      (function pas() { nivell = Math.min(objectiu, nivell + 0.05); dib(); if (nivell < objectiu) anim = requestAnimationFrame(pas); })();
    }
    function dib() {
      // Con (radi r, altura 2r), esfera de radi r i cilindre (radi r, altura 2r) amb l'aigua fins a nivell/3.
      var hw = 2 * nivell / 3, buit = function (q) { return fet.indexOf(q) >= 0 ? 'g' : 'a'; };
      var noms = [T('con', 'cone', 'cono'), T('esfera', 'sphere', 'esfera'), T('cilindre', 'cylinder', 'cilindro')];
      var C = [[{ k: 'con', r: 1, h: 2, c: buit('con') }], [{ k: 'esfera', r: 1, o: [0, 1, 0], c: buit('esf') }], (hw > 0.001 ? [{ k: 'cilindre', r: 0.97, h: hw, c: 'a', op: 0.5 }] : []).concat([{ k: 'cilindre', r: 1, h: 2, c: 'g', sense: ['dalt'] }])];
      S.forEach(function (s, i) {
        cos(s, { w: 180, h: 190, m: 20, c: C[i], x: [[1, 0, 0], [-1, 0, 0], [0, 0, 1], [0, 0, -1], [1, 2, 0], [-1, 2, 0]],
          s: i < 2 ? [] : [1, 2].map(function (k) { return [px(1, 2 * k / 3), px(1.15, 2 * k / 3), 'n']; }), t: i < 2 ? [] : [1, 2].map(function (k) { return [px(1.15, 2 * k / 3), k + '/3', 'n', [1, 0]]; }) }, e);
        s.setAttribute('aria-label', noms[i]);
      });
      var R = Rr.v, Vk = r2(Math.PI * R * R * 2 * R / 3), Ve = r2(4 * Math.PI * R * R * R / 3), Vc = r2(Math.PI * R * R * 2 * R);
      var msg = objectiu === 0 ? T('El cilindre és buit.', 'The cylinder is empty.', 'El cilindro está vacío.') : (objectiu === 1 ? T('El con omple un terç del cilindre.', 'The cone fills a third of the cylinder.', 'El cono llena un tercio del cilindro.') : (objectiu === 2 ? T('L’esfera omple dos terços.', 'The sphere fills two thirds.', 'La esfera llena dos tercios.') : BE(T('Con + esfera = cilindre ple!', 'Cone + sphere = full cylinder!', '¡Cono + esfera = cilindro lleno!'))));
      out.innerHTML = '<p>' + msg + '</p><ol class="eq-passos"><li>' + T('Con: ', 'Cone: ', 'Cono: ') + '$V=\\frac{\\pi\\cdot ' + fk(R) + '^2\\cdot ' + fk(2 * R) + '}{3}\\approx ' + fk(Vk) + '$ cm³</li>' +
        '<li>' + T('Esfera: ', 'Sphere: ', 'Esfera: ') + '$V=\\frac{4\\pi\\cdot ' + fk(R) + '^3}{3}\\approx ' + fk(Ve) + '$ cm³</li>' +
        '<li>' + T('Cilindre: ', 'Cylinder: ', 'Cilindro: ') + '$V=\\pi\\cdot ' + fk(R) + '^2\\cdot ' + fk(2 * R) + '\\approx ' + fk(Vc) + '$ cm³</li></ol>';
      km(out);
    }
    dib();
  }

  // ─── 8. La llauna de 330 mL que gasta menys metall ──────────────────
  function appLlauna(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var Rr = lliscador(c, 'r (cm)', 2, 8, 0.1, 2.5, dib);
    km(c);
    var dos = el('div', { 'class': 'po-dos' }); box.appendChild(dos);
    var s1 = svgNou(dos), s2 = svgNou(dos), e = { az: 0.35, el: 0.33 }; giratori(s1, e, dib);
    var out = el('div', { 'class': 'ma-out' }); box.appendChild(out);
    var V = 330;
    function area(r) { return 2 * Math.PI * r * r + 2 * V / r; }
    function dib() {
      var r = Rr.v, h = V / (Math.PI * r * r);
      cos(s1, { w: 240, h: 260, m: 34, c: [{ k: 'cilindre', r: r, h: h, cb: 't', o: [0, -h / 2, 0] }], x: [[0, 13.3, 0], [0, -13.3, 0]], s: [[px(r, -h / 2), px(r, h / 2), 'h', 'h ≈ ' + fmt(r2(h))]] }, e);
      s1.setAttribute('aria-label', T('La llauna', 'The can', 'La lata'));
      var p = Pla(s2, { x0: 0, x1: 8, y0: 0, y1: 500, tx: 1, ty: 50, ly: 100, W: 300, H: 240 });
      p.corba(area, 'ch-corba', 1.6, 8);
      var AB = r2(Math.PI * r * r), hh = r2(V / AB), AL = r2(2 * Math.PI * r * hh), A = r2(2 * AB + AL);
      p.punt(r, area(r), fmt(A) + ' cm²');
      s2.setAttribute('aria-label', T('Àrea de la llauna segons el radi', 'Area of the can against the radius', 'Área de la lata según el radio'));
      var rm = Math.cbrt(V / (2 * Math.PI)), prop = Math.abs(r - rm) < 0.06;
      out.innerHTML = '<ol class="eq-passos"><li>$A_B=\\pi\\cdot ' + fk(r) + '^2\\approx ' + fk(AB) + '$ cm²</li>' +
        '<li>' + T('Altura: ', 'Height: ', 'Altura: ') + '$' + fk(AB) + '\\cdot h=330\\Rightarrow h=\\frac{330}{' + fk(AB) + '}\\approx ' + fk(hh) + '$ cm</li>' +
        '<li>$A_L=2\\pi\\cdot ' + fk(r) + '\\cdot ' + fk(hh) + '\\approx ' + fk(AL) + '$ cm²</li>' +
        '<li>$A=2\\cdot ' + fk(AB) + '+' + fk(AL) + '=' + fk(A) + '$ cm²</li></ol>' +
        '<p>' + (prop ? BE(T('Aquí gasta menys metall: l’altura és igual que el diàmetre.', 'This uses the least metal: the height equals the diameter.', 'Aquí gasta menos metal: la altura es igual que el diámetro.'))
          : T('Busca el punt més baix de la gràfica.', 'Look for the lowest point of the graph.', 'Busca el punto más bajo de la gráfica.')) + ' <span class="ma-nota">' + T('Una llauna de veritat és més alta: el metall de les tapes és més gruixut.', 'A real can is taller: the lids are made of thicker metal.', 'Una lata de verdad es más alta: el metal de las tapas es más grueso.') + '</span></p>';
      km(out);
    }
    dib();
  }

  var APPS = { gir: appGir, desenvolupament: appDesenvolupament, areacilindre: appAreaCilindre, generatriu: appGeneratriu,
    sector: appSector, esfera: appEsfera, arquimedes: appArquimedes, llauna: appLlauna };
  function inicia() {
    document.querySelectorAll('.mini-app[data-app]').forEach(function (box) {
      var f = APPS[box.getAttribute('data-app')];
      try { if (f) f(box); } catch (e) { box.textContent = T('No s\'ha pogut carregar la mini-app.', 'The mini-app could not be loaded.', 'No se ha podido cargar la mini-app.'); if (window.console) console.error(e); }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', inicia); else inicia();
})();
