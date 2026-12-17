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
  var NOTA_GIR = function () { return ' <span class="ma-nota">' + T('Arrossega el dibuix per girar-lo.', 'Drag the drawing to turn it.', 'Arrastra el dibujo para girarlo.') + '</span>'; };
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
  function cos2D(D, o) {
    var y0 = o.y0 || 0, r = o.r, rd = o.rd === undefined ? r : o.rd, h = o.h, cx = o.cx || 0;
    var ps = [[cx - r, y0]]; for (var i = 0; i <= 40; i++) { var t = Math.PI * i / 40; ps.push([cx - r * Math.cos(t), y0 - ACH * r * Math.sin(t)]); }
    ps.push([cx + rd, y0 + h]); if (rd > 0) for (i = 0; i <= 40; i++) { t = Math.PI * i / 40; ps.push([cx + rd * Math.cos(t), y0 + h - ACH * rd * Math.sin(t)]); }
    ps.push([cx - rd, y0 + h]);
    D.path(ps, o.cls || 'rv-cos', true);
    D.arc([cx, y0], r, ACH * r, false, o.base ? 'rv-oc' : 'rv-oc');
    if (o.base === 2) D.ellipse([cx, y0], r, ACH * r, 'rv-tapa').setAttribute('style', 'fill-opacity:.35;stroke-dasharray:4 3');
    if (rd > 0) D.ellipse([cx, y0 + h], rd, ACH * rd, o.dalt ? (o.tapa || 'rv-tapa') : 'rv-l');
  }

  // ─── Geometria 3D (y cap amunt, z cap a qui mira) ─────────────────────
  function rotador(az, el) {
    var ca = Math.cos(az), sa = Math.sin(az), ce = Math.cos(el), se = Math.sin(el);
    return function (p) { var x1 = ca * p[0] + sa * p[2], z1 = -sa * p[0] + ca * p[2]; return [x1, ce * p[1] - se * z1, se * p[1] + ce * z1]; };
  }
  function sub(a, b) { return [a[0] - b[0], a[1] - b[1], a[2] - b[2]]; }
  function creu(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
  // Colors de les cares segons la llum (doble cara): indigo, ambre o rosa.
  var TONS = { b: [[199, 210, 254], [79, 70, 229]], t: [[254, 243, 199], [180, 83, 9]], r: [[252, 231, 243], [219, 39, 119]], v: [[220, 252, 231], [22, 163, 74]] };
  function to(nom, l) {
    var c = TONS[nom] || TONS.b, a = c[0], b = c[1], s = 0.35 + 0.65 * l;
    var f = [0, 1, 2].map(function (i) { return Math.round(b[i] + (a[i] - b[i]) * s); });
    return 'fill:rgb(' + f.join(',') + ');stroke:rgb(' + f.join(',') + ');stroke-width:.6';
  }
  // Pinta una malla de cares (de darrere a davant) amb llum. C: llista {p: [punts 3D], t: to}
  function Malla(svg, C, o) {
    var R = rotador(o.az, o.el), pts = [];
    C.forEach(function (c) { c.q = c.p.map(R); c.q.forEach(function (q) { pts.push([q[0], q[1]]); }); });
    (o.extra || []).forEach(function (p) { var q = R(p); pts.push([q[0], q[1]]); });
    var D = Dib(svg, pts, o.W || 340, o.H || 260, o.m === undefined ? 18 : o.m);
    var L = [0.35, 0.6, 0.72], nl = Math.hypot(L[0], L[1], L[2]); L = L.map(function (v) { return v / nl; });
    C.forEach(function (c) {
      var z = 0; c.q.forEach(function (q) { z += q[2]; }); c.z = z / c.q.length;
      var n = creu(sub(c.q[1], c.q[0]), sub(c.q[c.q.length - 1], c.q[0])), nn = Math.hypot(n[0], n[1], n[2]) || 1;
      c.l = Math.abs((n[0] * L[0] + n[1] * L[1] + n[2] * L[2]) / nn);
    });
    C.slice().sort(function (a, b) { return a.z - b.z; }).forEach(function (c) {
      D.poly(c.q.map(function (q) { return [q[0], q[1]]; }), 'rv-malla', to(c.t, c.l));
    });
    D.p2 = function (p) { var q = R(p); return [q[0], q[1]]; };
    return D;
  }
  // Superfície de revolució d'un perfil [[r, y], …] girat un angle a (radiants) al voltant de l'eix y.
  function revol(prof, a, n, ton) {
    var C = [], m = Math.max(2, Math.round(n * a / (2 * Math.PI)));
    function P(q, f) { return [q[0] * Math.cos(f), q[1], q[0] * Math.sin(f)]; }
    for (var i = 0; i < m; i++) {
      var f0 = a * i / m, f1 = a * (i + 1) / m;
      for (var j = 0; j + 1 < prof.length; j++) {
        var A = prof[j], B = prof[j + 1];
        if (A[0] < 1e-9 && B[0] < 1e-9) continue;
        C.push({ p: [P(A, f0), P(A, f1), P(B, f1), P(B, f0)], t: typeof ton === 'function' ? ton(j) : ton });
      }
    }
    return C;
  }
  function giratori(svg, e, cb) {
    var on = false, x0 = 0, y0 = 0; svg.classList.add('po-giratori');
    svg.addEventListener('pointerdown', function (ev) { on = true; x0 = ev.clientX; y0 = ev.clientY; try { svg.setPointerCapture(ev.pointerId); } catch (er) { } });
    svg.addEventListener('pointermove', function (ev) {
      if (!on) return; e.az += (ev.clientX - x0) * 0.012; e.el = Math.max(-1.2, Math.min(1.3, e.el + (ev.clientY - y0) * 0.01)); x0 = ev.clientX; y0 = ev.clientY; cb();
    });
    ['pointerup', 'pointercancel', 'pointerleave'].forEach(function (t) { svg.addEventListener(t, function () { on = false; }); });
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
      var k = +sF.value, prof = PERF[k], a = G.v * Math.PI / 180;
      // El perfil tancat: dels punts de l'eix fins a l'eix.
      var C = a > 0 ? revol(prof, a, 40, 'b') : [];
      var ext = []; prof.forEach(function (p) { ext.push([p[0], p[1], 0], [-p[0], p[1], 0], [0, p[1], p[0]], [0, p[1], -p[0]]); });
      var tanc = prof.slice(); if (tanc[0][0] > 0) tanc.unshift([0, tanc[0][1]]); if (tanc[tanc.length - 1][0] > 0) tanc.push([0, tanc[tanc.length - 1][1]]);
      // El perfil, a l'angle on ha arribat, com una cara més (rosa).
      C.push({ p: tanc.map(function (q) { return [q[0] * Math.cos(a), q[1], q[0] * Math.sin(a)]; }), t: 'r' });
      var ymax = 0; prof.forEach(function (p) { ymax = Math.max(ymax, p[1]); });
      var D = Malla(svg, C, { az: e.az, el: e.el, extra: ext.concat([[0, -0.3, 0], [0, ymax + 0.4, 0]]) });
      D.line(D.p2([0, -0.3, 0]), D.p2([0, ymax + 0.4, 0]), 'rv-eix');
      D.text(D.p2([0, ymax + 0.4, 0]), T('eix', 'axis', 'eje'), '', 0, -8);
      svg.setAttribute('aria-label', figs[k]);
      out.innerHTML = (G.v >= 360 ? BE(T('Volta completa: ', 'Full turn: ', 'Vuelta completa: ')) + T('surt ', 'you get ', 'sale ') + NOMS[k] + '.'
        : T('Ha girat ', 'It has turned ', 'Ha girado ') + fmt(G.v, 0) + '°. ' + T('Porta el lliscador fins a 360° per veure el cos sencer.', 'Take the slider to 360° to see the whole solid.', 'Lleva el deslizador hasta 360° para ver el cuerpo entero.')) + NOTA_GIR();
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
      for (var i = 0; i < n; i++) { var a = Lt * i / n, b = Lt * (i + 1) / n; C.push({ p: [P(a, 0), P(b, 0), P(b, h), P(a, h)], t: 'b' }); }
      var D = Malla(s1, C, { az: e.az, el: e.el, W: 300, H: 250, extra: [[-Lt / 2, 0, 0], [Lt / 2, h, 0], [0, 0, -2 * r], [0, h, 2 * r]] });
      s1.setAttribute('aria-label', T('Cilindre que s’obre', 'Cylinder being unrolled', 'Cilindro que se abre'));
      // El desenvolupament pla: rectangle 2πr × h i dues bases.
      var D2 = Dib(s2, [[0, -2 * r - 0.4], [Lt, h + 2 * r + 0.4]], 300, 250, 26);
      D2.poly([[0, 0], [Lt, 0], [Lt, h], [0, h]], 'po-net');
      D2.add('circle', { cx: D2.P([r, h + r])[0], cy: D2.P([r, h + r])[1], r: r * D2.k, 'class': 'po-net po-b' });
      D2.add('circle', { cx: D2.P([r, -r])[0], cy: D2.P([r, -r])[1], r: r * D2.k, 'class': 'po-net po-b' });
      D2.text([Lt / 2, h / 2], '2πr ≈ ' + fmt(r2(Lt)), 'po-nb', 0, 0);
      D2.text([Lt, h / 2], 'h = ' + fmt(h), 'po-nr', 6, 0, 'start');
      s2.setAttribute('aria-label', T('Desenvolupament del cilindre', 'Net of the cylinder', 'Desarrollo del cilindro'));
      out.innerHTML = '<p>' + T('El rectangle fa ', 'The rectangle is ', 'El rectángulo mide ') + '$2\\pi r=2\\pi\\cdot ' + fk(r) + '\\approx ' + fk(r2(Lt)) + '$ cm ' + T('de base', 'long', 'de base') + ' ' + T('i', 'and', 'y') + ' $h=' + fk(h) + '$ cm ' + T('d’altura: és la longitud de la circumferència de la base.', 'high: its base is the length of the circle of the base.', 'de altura: es la longitud de la circunferencia de la base.') + NOTA_GIR() + '</p>';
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
    var svg = svgNou(dos); var out = el('div', { 'class': 'ma-out' }); dos.appendChild(out);
    function dib() {
      var r = Rr.v, h = Hh.v, k = +sO.value, nb = [2, 1, 0][k];
      var D = Dib(svg, [[-Math.max(r, 2) - 1.2, -ACH * r - 0.6], [Math.max(r, 2) + 2.4, Math.max(h, 4) + ACH * r + 0.6]], 260, 260, 16);
      cos2D(D, { r: r, h: h, base: nb >= 1 ? 2 : 0, dalt: nb === 2 ? 1 : 0, cls: 'rv-cos' });
      if (nb === 1) D.ellipse([0, h], r, ACH * r, 'rv-l').setAttribute('style', 'fill:#c7d2fe');
      D.line([0, h], [r, h], 'rv-r'); D.text([r / 2, h], 'r', 'po-nb', 0, -9);
      D.line([r + 0.6, 0], [r + 0.6, h], 'rv-h'); D.text([r + 0.6, h / 2], 'h', 'po-nr', 8, 0, 'start');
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
    var svg = svgNou(dos); var out = el('div', { 'class': 'ma-out' }); dos.appendChild(out);
    var D;
    function dib() {
      var r = Rr.v, h = Hh.v;
      D = Dib(svg, [[-Math.max(r, 2) - 1.2, -ACH * r - 0.6], [Math.max(r, 2) + 1.2, Math.max(h, 3) + 0.8]], 260, 260, 16);
      cos2D(D, { r: r, rd: 0, h: h, base: 0, cls: 'rv-cos' });
      D.poly([[0, 0], [r, 0], [0, h]], 'pi-t').setAttribute('style', 'fill-opacity:.65');
      D.recte([0, 0], [r, 0], [0, h]);
      D.line([0, 0], [0, h], 'rv-h'); D.line([0, 0], [r, 0], 'rv-r'); D.line([r, 0], [0, h], 'rv-g');
      D.text([0, h / 2], 'h', 'po-nr', -9, 0, 'end'); D.text([r / 2, 0], 'r', 'po-nb', 0, 12); D.text([r / 2, h / 2], 'g', 'po-nv', 9, -6, 'start');
      var v = D.punt([0, h], 'pi-arr', 8); v.setAttribute('aria-label', T('Vèrtex del con', 'Vertex of the cone', 'Vértice del cono'));
      svg.setAttribute('aria-label', T('Con amb el triangle rectangle de dins', 'Cone with the right triangle inside', 'Cono con el triángulo rectángulo de dentro'));
      var q = r * r + h * h, g = r2(Math.sqrt(q));
      out.innerHTML = '<ol class="eq-passos"><li>$g^2=h^2+r^2=' + fk(h) + '^2+' + fk(r) + '^2=' + fk(q, 2) + '$</li><li>$g=' + resArrel(q) + '$ cm</li></ol>' +
        '<p class="ma-nota">' + T('Arrossega el vèrtex (el punt blau) amunt i avall.', 'Drag the vertex (the blue dot) up and down.', 'Arrastra el vértice (el punto azul) arriba y abajo.') + '</p>';
      km(out);
      return g;
    }
    // Arrossegar el vèrtex canvia l'altura.
    var on = false; svg.style.touchAction = 'none';
    svg.addEventListener('pointerdown', function (ev) { if (ev.target.classList.contains('pi-arr')) { on = true; try { svg.setPointerCapture(ev.pointerId); } catch (er) { } } });
    svg.addEventListener('pointermove', function (ev) {
      if (!on) return;
      var m = svg.getScreenCTM(); if (!m) return;
      var yv = (ev.clientY - m.f) / m.d, y0 = D.P([0, 0])[1];
      var h = Math.max(1, Math.min(12, Math.round((y0 - yv) / D.k * 2) / 2));
      if (h !== Hh.v) { Hh.set(h); dib(); }
    });
    ['pointerup', 'pointercancel'].forEach(function (t) { svg.addEventListener(t, function () { on = false; }); });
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
    var svg = svgNou(box); svg.style.maxWidth = '560px';
    var out = el('div', { 'class': 'ma-out' }); box.appendChild(out);
    function dib() {
      var r = Rr.v, u = 1;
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
    var svg = svgNou(box); svg.style.maxWidth = '520px';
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
      var r = 1;
      var D = Dib(svg, [[-1.3, -0.5], [7.4, 2.4]], 520, 200, 10);
      // Con (radi r, altura 2r).
      cos2D(D, { cx: 0, r: r, rd: 0, h: 2 * r, base: 0, cls: fet.indexOf('con') >= 0 ? 'rv-l' : 'rv-aigua' });
      // Esfera (radi r), centrada a altura r.
      D.add('circle', { cx: D.P([2.6, r])[0], cy: D.P([2.6, r])[1], r: r * D.k, 'class': fet.indexOf('esf') >= 0 ? 'rv-l' : 'rv-aigua' });
      D.arc([2.6, r], r, ACH * r, true, 'rv-oc');
      // Cilindre (radi r, altura 2r) amb l'aigua fins a nivell/3.
      var hw = 2 * r * nivell / 3;
      if (hw > 0.001) cos2D(D, { cx: 5.6, r: r, h: hw, base: 0, dalt: 1, cls: 'rv-aigua', tapa: 'rv-aigua' });
      cos2D(D, { cx: 5.6, r: r, h: 2 * r, base: 0, dalt: 0, cls: 'po-cara po-vidre' });
      [1, 2].forEach(function (k) { D.line([5.6 + r, 2 * r * k / 3], [5.6 + r + 0.25, 2 * r * k / 3], 'rv-l'); D.text([5.6 + r + 0.3, 2 * r * k / 3], k + '/3', '', 4, 0, 'start'); });
      D.text([0, -0.3], T('con', 'cone', 'cono'), '', 0, 4); D.text([2.6, -0.3], T('esfera', 'sphere', 'esfera'), '', 0, 4); D.text([5.6, -0.3], T('cilindre', 'cylinder', 'cilindro'), '', 0, 4);
      svg.setAttribute('aria-label', T('Con, esfera i cilindre del mateix radi i altura 2r', 'Cone, sphere and cylinder with the same radius and height 2r', 'Cono, esfera y cilindro del mismo radio y altura 2r'));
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
    var s1 = svgNou(dos), s2 = svgNou(dos);
    var out = el('div', { 'class': 'ma-out' }); box.appendChild(out);
    var V = 330;
    function area(r) { return 2 * Math.PI * r * r + 2 * V / r; }
    function dib() {
      var r = Rr.v, h = V / (Math.PI * r * r);
      var D = Dib(s1, [[-8.3, -2.6], [8.3, 28.5]], 220, 260, 14);
      cos2D(D, { r: r, h: h, base: 2, dalt: 1 });
      D.text([r, h / 2], 'h ≈ ' + fmt(r2(h)), 'po-nr', 6, 0, 'start');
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
