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
  // ─── Poliedres (2n ESO): utilitats ──────────────────────────────────
  var NS2 = 'http://www.w3.org/2000/svg';
  function svgNou(box, cls) { var s = document.createElementNS(NS2, 'svg'); s.setAttribute('class', 'ma-svg po-svg ' + (cls || '')); box.appendChild(s); return s; }
  var BE = function (t) { return '<span class="ma-bien">' + t + '</span>'; };
  var MA = function (t) { return '<span class="ma-mal">' + t + '</span>'; };
  // Un nombre per a KaTeX: la coma decimal entre claus.
  function fk(x, d) { var s = fmt(x, d); return EN ? s : s.replace(',', '{,}'); }
  function r2(x) { return Math.round(x * 100) / 100; }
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
    return {
      P: P, k: k, add: add,
      poly: function (ps, cls) { return add('polygon', { points: ps.map(function (p) { var q = P(p); return q[0].toFixed(1) + ',' + q[1].toFixed(1); }).join(' '), 'class': cls }); },
      line: function (a, b, cls) { var p = P(a), q = P(b); return add('line', { x1: p[0], y1: p[1], x2: q[0], y2: q[1], 'class': cls }); },
      punt: function (c, cls) { var p = P(c); return add('circle', { cx: p[0], cy: p[1], r: 3.8, 'class': cls }); },
      text: function (p, t, cls, dx, dy, anc) { var q = P(p); var e = add('text', { x: q[0] + (dx || 0), y: q[1] + (dy || 0), 'class': 'pi-n ' + (cls || ''), 'text-anchor': anc || 'middle', 'dominant-baseline': 'middle' }); e.textContent = t; return e; },
      recte: function (V, A, B) {
        var s = 11 / k, ua = [A[0] - V[0], A[1] - V[1]], ub = [B[0] - V[0], B[1] - V[1]];
        var la = Math.hypot(ua[0], ua[1]), lb = Math.hypot(ub[0], ub[1]);
        ua = [ua[0] / la * s, ua[1] / la * s]; ub = [ub[0] / lb * s, ub[1] / lb * s];
        return this.poly([V, [V[0] + ua[0], V[1] + ua[1]], [V[0] + ua[0] + ub[0], V[1] + ua[1] + ub[1]], [V[0] + ub[0], V[1] + ub[1]]], 'pi-ang');
      }
    };
  }
  function mig(a, b) { return a.map(function (v, i) { return (v + b[i]) / 2; }); }

  // ─── Geometria 3D (y cap amunt, z cap a qui mira) ─────────────────────
  function rang(a, b) { var r = []; for (var i = a; i < b; i++) r.push(i); return r; }
  function sub(a, b) { return [a[0] - b[0], a[1] - b[1], a[2] - b[2]]; }
  function creu(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
  function punt(a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; }
  function regularB(n, r, rot) {
    rot = rot === undefined ? Math.PI / 2 + Math.PI / n : rot;
    return rang(0, n).map(function (k) { return [r * Math.cos(rot + 2 * Math.PI * k / n), -r * Math.sin(rot + 2 * Math.PI * k / n)]; });
  }
  function rectB(a, b) { return [[-a / 2, b / 2], [a / 2, b / 2], [a / 2, -b / 2], [-a / 2, -b / 2]]; }
  // Gira les cares d'un cos convex perquè la normal surti cap enfora.
  function orienta(V, F) {
    var c = [0, 0, 0]; V.forEach(function (v) { c[0] += v[0] / V.length; c[1] += v[1] / V.length; c[2] += v[2] / V.length; });
    return F.map(function (f) {
      var nr = creu(sub(V[f[1]], V[f[0]]), sub(V[f[2]], V[f[0]])), m = [0, 0, 0];
      f.forEach(function (k) { m[0] += V[k][0] / f.length; m[1] += V[k][1] / f.length; m[2] += V[k][2] / f.length; });
      return punt(nr, sub(m, c)) > 0 ? f : f.slice().reverse();
    });
  }
  // Prisma recte de base qualsevol (també còncava): F[0] base de baix, F[1] de dalt, F[2+i] laterals.
  function prismaG(base, h) {
    var n = base.length, V = base.map(function (p) { return [p[0], 0, p[1]]; }).concat(base.map(function (p) { return [p[0], h, p[1]]; }));
    var ar = 0; for (var i = 0; i < n; i++) { var p = base[i], q = base[(i + 1) % n]; ar += p[1] * q[0] - p[0] * q[1]; }
    var dalt = rang(n, 2 * n), baix = rang(0, n).reverse();
    if (ar < 0) { dalt.reverse(); baix.reverse(); }
    var F = [baix, dalt];
    for (i = 0; i < n; i++) { var f = [i, (i + 1) % n, n + (i + 1) % n, n + i]; F.push(ar < 0 ? f.reverse() : f); }
    return { V: V, F: F };
  }
  function piramideG(base, h) {
    var n = base.length, V = base.map(function (p) { return [p[0], 0, p[1]]; }); V.push([0, h, 0]);
    var F = [rang(0, n)]; for (var i = 0; i < n; i++) F.push([i, (i + 1) % n, n]);
    return { V: V, F: orienta(V, F) };
  }
  function platonicG(nom) {
    var t = (1 + Math.sqrt(5)) / 2, V, F;
    if (nom === 'tetra') { var g = piramideG(regularB(3, 1, Math.PI / 2), Math.sqrt(3) * Math.sqrt(2 / 3)); V = g.V; F = g.F; }
    else if (nom === 'cub') { var q = prismaG(rectB(2, 2), 2); V = q.V.map(function (v) { return [v[0], v[1] - 1, v[2]]; }); F = q.F; }
    else if (nom === 'octa') { V = [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]]; F = [[0, 2, 4], [0, 4, 3], [0, 3, 5], [0, 5, 2], [1, 4, 2], [1, 3, 4], [1, 5, 3], [1, 2, 5]]; }
    else if (nom === 'ico') {
      V = [[-1, t, 0], [1, t, 0], [-1, -t, 0], [1, -t, 0], [0, -1, t], [0, 1, t], [0, -1, -t], [0, 1, -t], [t, 0, -1], [t, 0, 1], [-t, 0, -1], [-t, 0, 1]];
      F = [[0, 11, 5], [0, 5, 1], [0, 1, 7], [0, 7, 10], [0, 10, 11], [1, 5, 9], [5, 11, 4], [11, 10, 2], [10, 7, 6], [7, 1, 8], [3, 9, 4], [3, 4, 2], [3, 2, 6], [3, 6, 8], [3, 8, 9], [4, 9, 5], [2, 4, 11], [6, 2, 10], [8, 6, 7], [9, 8, 1]];
    } else {
      var ic = platonicG('ico');
      V = ic.F.map(function (f) { return [0, 1, 2].map(function (i) { return (ic.V[f[0]][i] + ic.V[f[1]][i] + ic.V[f[2]][i]) / 3; }); });
      F = rang(0, 12).map(function (v) {
        var fs = []; ic.F.forEach(function (f, j) { if (f.indexOf(v) >= 0) fs.push(j); });
        var c = ic.V[v], ref = V[fs[0]];
        function ang(j) { var p = V[j]; return Math.atan2(punt(creu(c, ref), p), punt(ref, p) - punt(c, p) * punt(c, ref) / punt(c, c)); }
        return fs.sort(function (a, b) { return ang(a) - ang(b); });
      });
    }
    return { V: V, F: orienta(V, F) };
  }
  function aristes(F) {
    var m = {}, r = [];
    F.forEach(function (f, j) { f.forEach(function (a, i) { var b = f[(i + 1) % f.length], k = Math.min(a, b) + '-' + Math.max(a, b); if (!m[k]) { m[k] = { a: Math.min(a, b), b: Math.max(a, b), f: [] }; r.push(m[k]); } m[k].f.push(j); }); });
    return r;
  }
  function rotador(az, el) {
    var ca = Math.cos(az), sa = Math.sin(az), ce = Math.cos(el), se = Math.sin(el);
    return function (p) { var x1 = ca * p[0] + sa * p[2], z1 = -sa * p[0] + ca * p[2]; return [x1, ce * p[1] - se * z1, se * p[1] + ce * z1]; };
  }
  function visibles(P, F) {
    return F.map(function (f) { var s = 0; for (var i = 0; i < f.length; i++) { var a = P[f[i]], b = P[f[(i + 1) % f.length]]; s += a[0] * b[1] - b[0] * a[1]; } return s > 1e-9; });
  }
  // Dibuixa un cos: cares del davant plenes (de darrere a davant), arestes amagades discontínues
  // i, per sobre, segments, punts i textos (en 3D). o: {az, el, W, H, m, cls(j), ocultes, segs, punts, textos, extra, sota}
  function Cos3D(svg, V, F, o) {
    o = o || {};
    var R = rotador(o.az, o.el), P = V.map(R), pts = P.map(function (p) { return [p[0], p[1]]; });
    (o.extra || []).forEach(function (q) { var r = R(q); pts.push([r[0], r[1]]); });
    var D = Dib(svg, pts, o.W || 320, o.H || 250, o.m === undefined ? 22 : o.m), vis = visibles(P, F);
    var p2 = function (q) { var r = R(q); return [r[0], r[1]]; };
    if (o.sota) o.sota(D, p2);
    var ordre = rang(0, F.length).sort(function (a, b) {
      var za = 0, zb = 0; F[a].forEach(function (k) { za += P[k][2] / F[a].length; }); F[b].forEach(function (k) { zb += P[k][2] / F[b].length; }); return za - zb;
    });
    if (o.ocultes !== false) aristes(F).forEach(function (e) { if (!e.f.some(function (j) { return vis[j]; })) D.line(pts[e.a], pts[e.b], 'po-oc'); });
    ordre.forEach(function (j) { if (vis[j]) D.poly(F[j].map(function (k) { return pts[k]; }), ('po-cara ' + (o.cls ? o.cls(j) || '' : '')).trim()); });
    if (o.ocultes !== false && o.vidre) aristes(F).forEach(function (e) { if (!e.f.some(function (j) { return vis[j]; })) D.line(pts[e.a], pts[e.b], 'po-oc'); });
    (o.segs || []).forEach(function (s) { D.line(p2(s[0]), p2(s[1]), s[2]); });
    (o.punts || []).forEach(function (s) { D.punt(p2(s[0]), s[1]); });
    (o.textos || []).forEach(function (s) { D.text(p2(s[0]), s[1], s[2], s[3], s[4], s[5]); });
    return { D: D, P: P, vis: vis, p2: p2 };
  }
  // Arrossegar sobre el dibuix el fa girar.
  function giratori(svg, e, cb) {
    var on = false, x0 = 0, y0 = 0; svg.classList.add('po-giratori');
    svg.addEventListener('pointerdown', function (ev) { on = true; x0 = ev.clientX; y0 = ev.clientY; try { svg.setPointerCapture(ev.pointerId); } catch (er) { } });
    svg.addEventListener('pointermove', function (ev) {
      if (!on) return; e.az += (ev.clientX - x0) * 0.012; e.el = Math.max(-1.3, Math.min(1.4, e.el + (ev.clientY - y0) * 0.01)); x0 = ev.clientX; y0 = ev.clientY; cb();
    });
    ['pointerup', 'pointercancel', 'pointerleave'].forEach(function (t) { svg.addEventListener(t, function () { on = false; }); });
  }
  var NOM_CARES = { 4: T('tetraedre', 'tetrahedron', 'tetraedro'), 5: T('pentaedre', 'pentahedron', 'pentaedro'), 6: T('hexaedre', 'hexahedron', 'hexaedro'), 7: T('heptaedre', 'heptahedron', 'heptaedro'),
    8: T('octaedre', 'octahedron', 'octaedro'), 9: T('eneaedre', 'enneahedron', 'eneaedro'), 10: T('decaedre', 'decahedron', 'decaedro'), 12: T('dodecaedre', 'dodecahedron', 'dodecaedro'), 20: T('icosaedre', 'icosahedron', 'icosaedro') };
  function nomBase(n) {
    return { 3: T('triangular', 'triangular', 'triangular'), 4: T('quadrangular', 'square', 'cuadrangular'), 5: T('pentagonal', 'pentagonal', 'pentagonal'), 6: T('hexagonal', 'hexagonal', 'hexagonal'),
      7: T('heptagonal', 'heptagonal', 'heptagonal'), 8: T('octogonal', 'octagonal', 'octogonal'), 9: T('enneagonal', 'nonagonal', 'eneagonal'), 10: T('decagonal', 'decagonal', 'decagonal'), 11: T('endecagonal', 'hendecagonal', 'endecagonal'), 12: T('dodecagonal', 'dodecagonal', 'dodecagonal') }[n];
  }
  function cosPrisma(n) { return n === 4 ? prismaG(rectB(1.8, 1.8), 2) : prismaG(regularB(n, 1.05), 2); }
  function cosPiramide(n) { return n === 4 ? piramideG(rectB(1.9, 1.9), 2) : piramideG(regularB(n, 1.1), 2); }

  // ─── 1. Els elements ─────────────────────────────────────────────────
  function appElements(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var cossos = [T('Cub', 'Cube', 'Cubo'), T('Prisma pentagonal', 'Pentagonal prism', 'Prisma pentagonal'), T('Piràmide hexagonal', 'Hexagonal pyramid', 'Pirámide hexagonal'), T('Octaedre', 'Octahedron', 'Octaedro')];
    var elems = [T('Cares', 'Faces', 'Caras'), T('Arestes', 'Edges', 'Aristas'), T('Vèrtexs', 'Vertices', 'Vértices'), T('Angle diedre', 'Dihedral angle', 'Ángulo diedro'),
      T('Angle polièdric', 'Polyhedral angle', 'Ángulo poliédrico'), T('Diagonal exterior', 'Face diagonal', 'Diagonal exterior'), T('Diagonal interior', 'Space diagonal', 'Diagonal interior')];
    var sC = seleccio(c, T('Cos', 'Solid', 'Cuerpo'), cossos, dib), sE = seleccio(c, T('Element', 'Part', 'Elemento'), elems, dib);
    var e = { az: 0.5, el: 0.4 };
    var svg = svgNou(box); var out = el('p', { 'class': 'ma-out' }); box.appendChild(out);
    giratori(svg, e, dib);
    function dib() {
      var k = +sC.value, g = [prismaG(rectB(2, 2), 2), prismaG(regularB(5, 1.2), 2), piramideG(regularB(6, 1.2), 2.2), platonicG('octa')][k];
      var V = g.V, F = g.F, Ar = aristes(F), R = rotador(e.az, e.el), P = V.map(R), vis = visibles(P, F), o = { az: e.az, el: e.el }, msg = '';
      var tipus = +sE.value, PAL = ['po-b', 'po-v', 'po-r', ''];
      if (tipus === 0) { var ord = {}, nv = 0; vis.forEach(function (v, j) { if (v) ord[j] = nv++; }); o.cls = function (j) { return ['po-b', 'po-v', 'po-r', '', 'po-b', 'po-v', 'po-r'][ord[j] % 7]; }; msg = T('Cada color és una cara.', 'Each colour is a face.', 'Cada color es una cara.'); }
      else if (tipus === 1) { o.segs = Ar.filter(function (a) { return a.f.some(function (j) { return vis[j]; }); }).map(function (a) { return [V[a.a], V[a.b], 'po-ar']; }); msg = T('Les arestes: on es tallen dues cares.', 'The edges: where two faces meet.', 'Las aristas: donde se cortan dos caras.'); }
      else if (tipus === 2) { o.punts = V.map(function (v) { return [v, 'po-vx']; }); msg = T('Els vèrtexs: on es troben tres o més arestes.', 'The vertices: where three or more edges meet.', 'Los vértices: donde se encuentran tres o más aristas.'); }
      else if (tipus === 3) {
        var a = Ar.filter(function (x) { return x.f.length === 2 && vis[x.f[0]] && vis[x.f[1]]; })[0] || Ar[0];
        o.cls = function (j) { return j === a.f[0] ? 'po-v' : (j === a.f[1] ? 'po-r' : ''); }; o.segs = [[V[a.a], V[a.b], 'po-ar']];
        msg = T('L’angle diedre és l’obertura entre la cara verda i la rosa, que comparteixen l’aresta marcada.', 'The dihedral angle is the opening between the green and the pink face, which share the marked edge.', 'El ángulo diedro es la abertura entre la cara verde y la rosa, que comparten la arista marcada.');
      } else if (tipus === 4) {
        var best = 0, bz = -Infinity; P.forEach(function (p, i) { if (p[2] > bz) { bz = p[2]; best = i; } });
        o.cls = function (j) { return F[j].indexOf(best) >= 0 ? 'po-v' : ''; }; o.punts = [[V[best], 'po-vx']];
        var nf = F.filter(function (f) { return f.indexOf(best) >= 0; }).length;
        msg = T('L’angle polièdric del vèrtex marcat el formen les ' + nf + ' cares verdes.', 'The polyhedral angle at the marked vertex is made by the ' + nf + ' green faces.', 'El ángulo poliédrico del vértice marcado lo forman las ' + nf + ' caras verdes.');
      } else if (tipus === 5) {
        var fj = -1; F.forEach(function (f, j) { if (f.length >= 4 && vis[j] && (fj < 0 || f.length > F[fj].length)) fj = j; });
        if (fj < 0) { msg = T('Totes les cares són triangles: un triangle no té diagonals, així que aquest cos no té diagonals exteriors.', 'All the faces are triangles, which have no diagonals, so this solid has no face diagonals.', 'Todas las caras son triángulos: un triángulo no tiene diagonales, así que este cuerpo no tiene diagonales exteriores.'); }
        else { o.cls = function (j) { return j === fj ? 'po-v' : ''; }; o.segs = [[V[F[fj][0]], V[F[fj][2]], 'po-ap']]; msg = T('Una diagonal exterior: va per una cara.', 'A face diagonal: it lies on a face.', 'Una diagonal exterior: va por una cara.'); }
      } else {
        var par = null;
        for (var i = 0; i < V.length && !par; i++) for (var j = i + 1; j < V.length && !par; j++) {
          if (!F.some(function (f) { return f.indexOf(i) >= 0 && f.indexOf(j) >= 0; })) par = [i, j];
        }
        if (!par) msg = T('Cada parell de vèrtexs comparteix alguna cara: aquest cos no té diagonals interiors.', 'Every pair of vertices shares a face: this solid has no space diagonals.', 'Cada par de vértices comparte alguna cara: este cuerpo no tiene diagonales interiores.');
        else { o.segs = [[V[par[0]], V[par[1]], 'po-dg']]; o.punts = [[V[par[0]], 'po-vx'], [V[par[1]], 'po-vx']]; msg = T('Una diagonal interior: uneix dos vèrtexs que no són de la mateixa cara i travessa el cos.', 'A space diagonal: it joins two vertices that share no face and goes through the solid.', 'Una diagonal interior: une dos vértices que no son de la misma cara y atraviesa el cuerpo.'); }
      }
      Cos3D(svg, V, F, o);
      svg.setAttribute('aria-label', cossos[k]);
      out.innerHTML = msg + ' $C=' + F.length + '$, $A=' + Ar.length + '$, $V=' + V.length + '$. <span class="ma-nota">' + T('Arrossega el dibuix per girar-lo.', 'Drag the drawing to turn it.', 'Arrastra el dibujo para girarlo.') + '</span>';
      km(out);
    }
    dib();
  }

  // ─── 2. Classificar ─────────────────────────────────────────────────
  function cosCasa() {
    var q = prismaG(rectB(2, 2), 1.5), V = q.V.slice(); V.push([0, 2.5, 0]);
    var F = [q.F[0]].concat(q.F.slice(2)); [4, 5, 6, 7].forEach(function (a, i) { F.push([a, 4 + (i + 1) % 4, 8]); });
    return { V: V, F: orienta(V, F) };
  }
  function appClassifica(box) {
    var enun = el('p', { 'class': 'ma-out' }); box.appendChild(enun);
    var e = { az: 0.55, el: 0.42 };
    var svg = svgNou(box); giratori(svg, e, dib);
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var cares = [4, 5, 6, 7, 8, 9, 10, 12, 20];
    var sN = seleccio(c, T('Nom per les cares', 'Name by faces', 'Nombre por las caras'), [' — '].concat(cares.map(function (n) { return NOM_CARES[n]; })), function () { });
    var sT = seleccio(c, T('Tipus', 'Type', 'Tipo'), [' — ', T('prisma', 'prism', 'prisma'), T('piràmide', 'pyramid', 'pirámide'), T('ni prisma ni piràmide', 'neither', 'ni prisma ni pirámide')], function () { });
    var sX = seleccio(c, T('Forma', 'Shape', 'Forma'), [' — ', T('convex', 'convex', 'convexo'), T('còncau', 'concave', 'cóncavo')], function () { });
    var b = el('div', { 'class': 'po-btns' }); box.appendChild(b);
    boto(b, T('Comprova', 'Check', 'Comprueba'), comprova); boto(b, T('Un altre', 'Another one', 'Otro'), nou);
    var out = el('p', { 'class': 'ma-out' }); box.appendChild(out);
    var cos, sol;
    function nou() {
      var r = rand(0, 9), g, tip, conv = 1, nom;
      if (r < 3) { var n = rand(3, 8); g = cosPrisma(n); tip = 1; nom = T('prisma ', '', 'prisma ') + nomBase(n) + (EN ? ' prism' : ''); }
      else if (r < 6) { n = rand(3, 8); g = cosPiramide(n); tip = 2; nom = T('piràmide ', '', 'pirámide ') + nomBase(n) + (EN ? ' pyramid' : ''); }
      else if (r === 6) { g = prismaG([[-1, 1], [1, 1], [1, 0.2], [-0.2, 0.2], [-0.2, -1], [-1, -1]], 1.4); tip = 1; conv = 2; nom = T('prisma de base en L', 'L-shaped prism', 'prisma de base en L'); }
      else if (r === 7) { g = cosCasa(); tip = 3; nom = T('casa: un cub amb una teulada de piràmide', 'house: a cube with a pyramid roof', 'casa: un cubo con un tejado de pirámide'); }
      else { var pl = ['octa', 'dode', 'ico'][rand(0, 2)]; g = platonicG(pl); tip = 3; nom = { octa: T('octaedre regular', 'regular octahedron', 'octaedro regular'), dode: T('dodecaedre regular', 'regular dodecahedron', 'dodecaedro regular'), ico: T('icosaedre regular', 'regular icosahedron', 'icosaedro regular') }[pl]; }
      cos = g; sol = { n: cares.indexOf(g.F.length) + 1, t: tip, x: conv, nom: nom };
      sN.value = 0; sT.value = 0; sX.value = 0; out.innerHTML = '';
      enun.innerHTML = T('Com és aquest poliedre? Compta les cares (gira’l arrossegant).', 'What is this polyhedron like? Count the faces (drag to turn it).', '¿Cómo es este poliedro? Cuenta las caras (gíralo arrastrando).');
      dib();
    }
    function dib() { var L = sol && sol.x === 2; Cos3D(svg, cos.V, cos.F, { az: L ? 0.3 : e.az, el: L ? 0.7 : e.el, cls: function (j) { return j < 2 && sol.t === 1 ? 'po-b' : (j === 0 && sol.t === 2 ? 'po-b' : ''); }, ocultes: !L }); }
    function comprova() {
      var ok = [+sN.value === sol.n, +sT.value === sol.t, +sX.value === sol.x], nc = cos.F.length;
      var txt = [ok[0] ? BE(NOM_CARES[nc]) : MA(T('Té ', 'It has ', 'Tiene ') + nc + T(' cares: ', ' faces: ', ' caras: ') + NOM_CARES[nc]),
        ok[1] ? BE(sT.options[sol.t].text) : MA(sT.options[sol.t].text), ok[2] ? BE(sX.options[sol.x].text) : MA(sX.options[sol.x].text)];
      out.innerHTML = (ok[0] && ok[1] && ok[2] ? BE(T('Tot bé! ', 'All correct! ', '¡Todo bien! ')) : '') + txt.join(' · ') + '. ' + T('És un ', 'It is a ', 'Es un ') + sol.nom + '.';
    }
    nou();
  }

  // ─── 3. Euler ───────────────────────────────────────────────────────
  function appEuler(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var sT = seleccio(c, T('Cos', 'Solid', 'Cuerpo'), [T('Prisma', 'Prism', 'Prisma'), T('Piràmide', 'Pyramid', 'Pirámide')], dib);
    var N = lliscador(c, T('costats de la base', 'sides of the base', 'lados de la base'), 3, 12, 1, 5, dib);
    var e = { az: 0.5, el: 0.4 };
    var svg = svgNou(box); giratori(svg, e, dib); var out = el('div', { 'class': 'ma-out' }); box.appendChild(out);
    function dib() {
      var n = N.v, pr = +sT.value === 0, g = pr ? cosPrisma(n) : cosPiramide(n);
      Cos3D(svg, g.V, g.F, { az: e.az, el: e.el, cls: function (j) { return (pr ? j < 2 : j === 0) ? 'po-b' : ''; } });
      var C = g.F.length, V = g.V.length, A = aristes(g.F).length;
      var nom = (pr ? T('Prisma ', '', 'Prisma ') : T('Piràmide ', '', 'Pirámide ')) + nomBase(n) + (EN ? (pr ? ' prism' : ' pyramid') : '');
      out.innerHTML = '<p><b>' + nom + '</b> (' + (NOM_CARES[C] || C + T(' cares', ' faces', ' caras')) + ')</p>' +
        '<table class="po-taula-ma"><tr><th>$C$</th><th>$V$</th><th>$A$</th><th>$C+V$</th><th>$A+2$</th></tr><tr><td>' + C + '</td><td>' + V + '</td><td>' + A + '</td><td>' + (C + V) + '</td><td>' + (A + 2) + '</td></tr></table>' +
        '<p>' + (pr ? '$C=n+2=' + C + '$, $V=2n=' + V + '$, $A=3n=' + A + '$' : '$C=n+1=' + C + '$, $V=n+1=' + V + '$, $A=2n=' + A + '$') + '. ' + BE('$' + C + '+' + V + '=' + A + '+2$ ✓') + '</p>';
      km(out);
    }
    dib();
  }

  // ─── 4. Regulars ───────────────────────────────────────────────────
  function appRegulars(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var tipus = [[3, 60, T('triangles', 'triangles', 'triángulos')], [4, 90, T('quadrats', 'squares', 'cuadrados')], [5, 108, T('pentàgons', 'pentagons', 'pentágonos')], [6, 120, T('hexàgons', 'hexagons', 'hexágonos')]];
    var sP = seleccio(c, T('Polígon', 'Polygon', 'Polígono'), tipus.map(function (t) { return t[2] + ' (' + t[1] + '°)'; }), dib);
    var K = lliscador(c, T('cares en cada vèrtex', 'faces at each vertex', 'caras en cada vértice'), 3, 6, 1, 3, dib);
    var dos = el('div', { 'class': 'po-dos' }); box.appendChild(dos);
    var s1 = svgNou(dos), s2 = svgNou(dos), e = { az: 0.5, el: 0.42 }; giratori(s2, e, dib3);
    var out = el('p', { 'class': 'ma-out' }); box.appendChild(out);
    var SOL = { '3-3': 'tetra', '3-4': 'octa', '3-5': 'ico', '4-3': 'cub', '5-3': 'dode' };
    var NOM = { tetra: T('el tetraedre', 'the tetrahedron', 'el tetraedro'), octa: T('l’octaedre', 'the octahedron', 'el octaedro'), ico: T('l’icosaedre', 'the icosahedron', 'el icosaedro'), cub: T('el cub', 'the cube', 'el cubo'), dode: T('el dodecaedre', 'the dodecahedron', 'el dodecaedro') };
    function dib3() {
      var t = tipus[+sP.value], k = K.v, s = SOL[t[0] + '-' + k];
      while (s2.firstChild) s2.removeChild(s2.firstChild);
      if (s) { var g = platonicG(s); Cos3D(s2, g.V, g.F, { az: e.az, el: e.el, W: 260, H: 230, ocultes: s !== 'ico' && s !== 'dode' }); s2.style.display = ''; } else s2.style.display = 'none';
    }
    function dib() {
      var t = tipus[+sP.value], n = t[0], a = t[1], k = K.v, suma = k * a, pts = [[0, 0]], D;
      var polys = [];
      for (var i = 0; i < k; i++) {
        var a0 = (90 + i * a - suma / 2) * Math.PI / 180, a1 = a0 + a * Math.PI / 180;
        var P = [0, 0], Q = [Math.cos(a0), Math.sin(a0)], ps = [P, Q], d = [Q[0] - P[0], Q[1] - P[1]], ext = 2 * Math.PI / n;
        // el polígon té els costats O→Q i O→(angle a1); es construeix girant des de Q
        ps = [[0, 0], [Math.cos(a1), Math.sin(a1)]];
        var dir = [Math.cos(a1), Math.sin(a1)];
        for (var j = 0; j < n - 2; j++) {
          var ang = Math.atan2(dir[1], dir[0]) - ext; dir = [Math.cos(ang), Math.sin(ang)];
          var last = ps[ps.length - 1]; ps.push([last[0] + dir[0], last[1] + dir[1]]);
        }
        polys.push(ps); pts = pts.concat(ps);
      }
      D = Dib(s1, pts, 260, 230, 16);
      polys.forEach(function (ps, i) { D.poly(ps, 'po-net' + (i % 2 ? ' po-b' : '')); });
      s1.setAttribute('aria-label', k + ' ' + t[2]);
      var msg = '$' + k + '\\cdot' + a + '^\\circ=' + suma + '^\\circ$. ';
      if (suma < 360) {
        var s = SOL[n + '-' + k];
        msg += BE(T('Menys de $360^\\circ$: queda un buit, les cares es poden plegar i fan punxa.', 'Less than $360^\\circ$: there is a gap, so the faces can fold up into a corner.', 'Menos de $360^\\circ$: queda un hueco, las caras se pueden plegar y hacen punta.')) + ' ' + T('Surt ', 'This gives ', 'Sale ') + '<b>' + NOM[s] + '</b>.';
      } else if (suma === 360) msg += MA(T('Exactament $360^\\circ$: queden planes (un mosaic), no fan punxa.', 'Exactly $360^\\circ$: they lie flat (a tiling), no corner.', 'Exactamente $360^\\circ$: quedan planas (un mosaico), no hacen punta.'));
      else msg += MA(T('Més de $360^\\circ$: els polígons es munten, no hi caben.', 'More than $360^\\circ$: the polygons overlap, they do not fit.', 'Más de $360^\\circ$: los polígonos se montan, no caben.'));
      out.innerHTML = msg; km(out); dib3();
    }
    dib();
  }

  // ─── 5. El desenvolupament ───────────────────────────────────────────
  function netPrisma(D, n, c, h) {
    for (var i = 0; i < n; i++) D.poly([[i * c, 0], [(i + 1) * c, 0], [(i + 1) * c, h], [i * c, h]], 'po-net');
    D.poly(polSobre([0, h], [c, h], n), 'po-net po-b'); D.poly(polSobre([c, 0], [0, 0], n), 'po-net po-b');
  }
  function polSobre(P, Q, n) {
    var ps = [P, Q], d = [Q[0] - P[0], Q[1] - P[1]], a = 2 * Math.PI / n;
    for (var i = 0; i < n - 2; i++) { d = [d[0] * Math.cos(a) - d[1] * Math.sin(a), d[0] * Math.sin(a) + d[1] * Math.cos(a)]; var q = ps[ps.length - 1]; ps.push([q[0] + d[0], q[1] + d[1]]); }
    return ps;
  }
  function appDesenvolupament(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var N = lliscador(c, T('costats de la base', 'sides of the base', 'lados de la base'), 3, 8, 1, 6, dib);
    var Cc = lliscador(c, 'c (cm)', 1, 8, 0.5, 3, dib), Hh = lliscador(c, 'h (cm)', 1, 12, 0.5, 7, dib);
    var dos = el('div', { 'class': 'po-dos' }); box.appendChild(dos);
    var s1 = svgNou(dos), s2 = svgNou(dos), e = { az: 0.45, el: 0.38 }; giratori(s1, e, dib);
    var out = el('p', { 'class': 'ma-out' }); box.appendChild(out);
    function dib() {
      var n = N.v, cc = Cc.v, h = Hh.v, r = cc / (2 * Math.sin(Math.PI / n)), g = prismaG(regularB(n, r), h);
      Cos3D(s1, g.V, g.F, { az: e.az, el: e.el, W: 260, H: 240, cls: function (j) { return j < 2 ? 'po-b' : ''; } });
      var pts = [[0, 0], [n * cc, h]].concat(polSobre([0, h], [cc, h], n), polSobre([cc, 0], [0, 0], n));
      var D = Dib(s2, pts, 300, 240, 18); netPrisma(D, n, cc, h);
      D.line([0, -0.001], [n * cc, -0.001], 'po-ar');
      s1.setAttribute('aria-label', T('Prisma', 'Prism', 'Prisma')); s2.setAttribute('aria-label', T('Desenvolupament', 'Net', 'Desarrollo'));
      out.innerHTML = T('Les ', 'The ', 'Las ') + n + T(' cares laterals fan un rectangle de ', ' lateral faces make a rectangle ', ' caras laterales forman un rectángulo de ') +
        '$P_B\\times h=' + n + '\\cdot' + fk(cc) + '\\times' + fk(h) + '=' + fk(n * cc) + '\\times' + fk(h) + '$ cm ' + T('(el costat rosa és el perímetre de la base). Àrea lateral: ', '(the pink side is the perimeter of the base). Lateral area: ', '(el lado rosa es el perímetro de la base). Área lateral: ') +
        '$A_L=' + fk(n * cc) + '\\cdot' + fk(h) + '=' + fk(n * cc * h) + '$ cm².';
      km(out);
    }
    dib();
  }

  // L'àrea de la base d'un prisma o una piràmide regular, pas a pas (com a classe).
  function areaBase(n, c) {
    var r = c / (2 * Math.sin(Math.PI / n)), ap = Math.sqrt(r * r - c * c / 4), s = [], AB, apR;
    if (n === 3) {
      var ht = r2(Math.sqrt(c * c - c * c / 4)); AB = r2(c * ht / 2);
      s.push(T('Altura del triangle: ', 'Height of the triangle: ', 'Altura del triángulo: ') + '$h_t=\\sqrt{' + fk(c) + '^2-' + fk(c / 2) + '^2}\\approx' + fk(ht) + '$');
      s.push('$A_B=\\dfrac{' + fk(c) + '\\cdot' + fk(ht) + '}{2}\\approx' + fk(AB) + '$'); apR = c / (2 * Math.sqrt(3));
    } else if (n === 4) { AB = c * c; s.push('$A_B=' + fk(c) + '^2=' + fk(AB) + '$'); apR = c / 2; }
    else {
      apR = r2(ap);
      if (n === 6) s.push(T('A l’hexàgon $r=c$: ', 'In a hexagon $r=c$: ', 'En el hexágono $r=c$: ') + '$ap=\\sqrt{' + fk(c) + '^2-' + fk(c / 2) + '^2}' + (esEnter(ap) ? '=' : '\\approx') + fk(apR) + '$');
      else s.push(T('Apotema de la base (dada): ', 'Base apothem (given): ', 'Apotema de la base (dato): ') + '$ap\\approx' + fk(apR) + '$');
      AB = r2(n * c * apR / 2); s.push('$A_B=\\dfrac{P_B\\cdot ap}{2}=\\dfrac{' + fk(n * c) + '\\cdot' + fk(apR) + '}{2}' + (esEnter(n * c * apR / 2 * 100) ? '=' : '\\approx') + fk(AB) + '$');
    }
    return { AB: AB, ap: apR, passos: s, r: r };
  }

  // ─── 6. Àrea del prisma ─────────────────────────────────────────────
  function appAreaPrisma(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var NS = [3, 4, 5, 6, 8];
    var sN = seleccio(c, T('Base', 'Base', 'Base'), NS.map(function (n) { return nomBase(n); }), dib); sN.value = 3;
    var Cc = lliscador(c, 'c (cm)', 1, 10, 0.5, 4, dib), Hh = lliscador(c, 'h (cm)', 1, 15, 0.5, 10, dib);
    var dos = el('div', { 'class': 'po-dos' }); box.appendChild(dos);
    var s1 = svgNou(dos), e = { az: 0.45, el: 0.38 }; giratori(s1, e, dib);
    var out = el('div', { 'class': 'ma-out' }); dos.appendChild(out);
    function dib() {
      var n = NS[+sN.value], cc = Cc.v, h = Hh.v, b = areaBase(n, cc), g = prismaG(regularB(n, b.r), h);
      Cos3D(s1, g.V, g.F, { az: e.az, el: e.el, W: 260, H: 240, cls: function (j) { return j < 2 ? 'po-b' : ''; } });
      s1.setAttribute('aria-label', T('Prisma', 'Prism', 'Prisma'));
      var AL = r2(n * cc * h), A = r2(2 * b.AB + AL);
      out.innerHTML = '<ol class="eq-passos"><li>' + b.passos.join('; ') + '</li><li>$A_L=n\\cdot c\\cdot h=' + n + '\\cdot' + fk(cc) + '\\cdot' + fk(h) + '=' + fk(AL) + '$</li>' +
        '<li>$A=2A_B+A_L=2\\cdot' + fk(b.AB) + '+' + fk(AL) + '=' + fk(A) + '$ cm²</li></ol>';
      km(out);
    }
    dib();
  }

  // ─── 7. L'apotema de la piràmide ────────────────────────────────────
  function appApotema(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var sN = seleccio(c, T('Base', 'Base', 'Base'), [nomBase(4), nomBase(6)], dib);
    var Cc = lliscador(c, 'c (cm)', 1, 10, 0.5, 6, dib), Hh = lliscador(c, 'h (cm)', 1, 12, 0.5, 4, dib);
    var dos = el('div', { 'class': 'po-dos' }); box.appendChild(dos);
    var s1 = svgNou(dos), s2 = svgNou(dos), e = { az: 0.35, el: 0.3 }; giratori(s1, e, dib);
    var out = el('p', { 'class': 'ma-out' }); box.appendChild(out);
    function dib() {
      var n = +sN.value ? 6 : 4, cc = Cc.v, h = Hh.v, r = cc / (2 * Math.sin(Math.PI / n)), ap = Math.sqrt(r * r - cc * cc / 4);
      var base = n === 4 ? rectB(cc, cc) : regularB(6, r, 0), g = piramideG(base, h), V = g.V;
      var M = mig(V[0], V[1]); var Mb = [M[0], 0, M[2]];
      // el costat de davant: el que té la z més gran
      var best = 0; for (var i = 0; i < n; i++) { var q = mig(V[i], V[(i + 1) % n]); if (q[2] > mig(V[best], V[(best + 1) % n])[2]) best = i; }
      Mb = mig(V[best], V[(best + 1) % n]);
      var O = [0, 0, 0], T0 = [0, h, 0];
      Cos3D(s1, V, g.F, { az: e.az, el: e.el, W: 260, H: 240, cls: function (j) { return j === 0 ? 'po-b' : ''; },
        segs: [[T0, O, 'po-hh'], [O, Mb, 'po-ap'], [T0, Mb, 'po-app']], punts: [[O, 'po-pt'], [Mb, 'po-pt']] });
      var app = Math.sqrt(h * h + ap * ap), al = Math.sqrt(h * h + r * r);
      var D = Dib(s2, [[0, 0], [ap, 0], [0, h], [-0.15 * ap - 0.3, 0], [ap + 0.3, h]], 220, 220, 24);
      D.poly([[0, 0], [ap, 0], [0, h]], 'pi-t'); D.line([0, 0], [0, h], 'po-hh'); D.line([0, 0], [ap, 0], 'po-ap'); D.line([0, h], [ap, 0], 'po-app'); D.recte([0, 0], [1, 0], [0, 1]);
      D.text([0, h / 2], 'h', 'po-nr', -12, 0); D.text([ap / 2, 0], 'ap', 'po-nb', 0, 12); D.text([ap / 2, h / 2], 'app', 'po-nv', 16, -6);
      s1.setAttribute('aria-label', T('Piràmide', 'Pyramid', 'Pirámide')); s2.setAttribute('aria-label', T('Triangle rectangle', 'Right triangle', 'Triángulo rectángulo'));
      var apT = n === 4 ? '$ap=\\dfrac{c}{2}=' + fk(ap) + '$' : '$ap=\\sqrt{' + fk(cc) + '^2-' + fk(cc / 2) + '^2}\\approx' + fk(ap) + '$';
      out.innerHTML = apT + '. $app^2=h^2+ap^2=' + fk(h * h) + '+' + fk(ap * ap) + '=' + fk(h * h + ap * ap) + '$, $\\ app' + (esEnter(app) ? '=' : '\\approx') + fk(app) + '$ cm. ' +
        T('Aresta lateral: ', 'Lateral edge: ', 'Arista lateral: ') + '$a_l=\\sqrt{h^2+r^2}' + (esEnter(al) ? '=' : '\\approx') + fk(al) + '$ cm.';
      km(out);
    }
    dib();
  }

  // ─── 8. Àrea de la piràmide ─────────────────────────────────────────
  function appAreaPiramide(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var NS = [3, 4, 5, 6];
    var sN = seleccio(c, T('Base', 'Base', 'Base'), NS.map(function (n) { return nomBase(n); }), dib); sN.value = 1;
    var Cc = lliscador(c, 'c (cm)', 1, 10, 0.5, 6, dib), Hh = lliscador(c, 'h (cm)', 1, 12, 0.5, 4, dib);
    var dos = el('div', { 'class': 'po-dos' }); box.appendChild(dos);
    var s1 = svgNou(dos); var out = el('div', { 'class': 'ma-out' }); dos.appendChild(out);
    function dib() {
      var n = NS[+sN.value], cc = Cc.v, h = Hh.v, b = areaBase(n, cc), apE = n === 4 ? cc / 2 : (n === 3 ? cc / (2 * Math.sqrt(3)) : b.ap);
      var app = r2(Math.sqrt(h * h + apE * apE)), AT = r2(cc * app / 2), AL = r2(n * AT), A = r2(b.AB + AL);
      // desenvolupament: la base al mig i un triangle a cada costat
      var r = b.r, B = rang(0, n).map(function (k) { var a = -Math.PI / 2 - Math.PI / n + 2 * Math.PI * k / n; return [r * Math.cos(a), r * Math.sin(a)]; }), tris = [], pts = B.slice();
      B.forEach(function (P, k) {
        var Q = B[(k + 1) % n], d = [Q[0] - P[0], Q[1] - P[1]], L = Math.hypot(d[0], d[1]), M = mig(P, Q), T1 = [M[0] + d[1] / L * app, M[1] - d[0] / L * app];
        tris.push([P, Q, T1]); pts.push(T1);
      });
      var D = Dib(s1, pts, 260, 260, 14); D.poly(B, 'po-net po-b'); tris.forEach(function (t, k) { D.poly(t, 'po-net'); if (!k) D.line(mig(t[0], t[1]), t[2], 'po-app'); });
      s1.setAttribute('aria-label', T('Desenvolupament de la piràmide', 'Net of the pyramid', 'Desarrollo de la pirámide'));
      var apTxt = n === 4 ? '$ap=\\dfrac{c}{2}=' + fk(apE) + '$' : (n === 3 ? '$ap=\\dfrac{h_t}{3}\\approx' + fk(apE, 2) + '$' : '$ap\\approx' + fk(apE) + '$');
      out.innerHTML = '<ol class="eq-passos"><li>' + b.passos.join('; ') + '</li><li>' + apTxt + '; $\\ app=\\sqrt{' + fk(h) + '^2+' + fk(r2(apE)) + '^2}' + (esEnter(app) ? '=' : '\\approx') + fk(app) + '$</li>' +
        '<li>$A_T=\\dfrac{' + fk(cc) + '\\cdot' + fk(app) + '}{2}=' + fk(AT) + '$; $\\ A_L=' + n + '\\cdot' + fk(AT) + '=' + fk(AL) + '$</li>' +
        '<li>$A=A_B+A_L=' + fk(b.AB) + '+' + fk(AL) + '=' + fk(A) + '$ cm²</li></ol>';
      km(out);
    }
    dib();
  }

  // ─── 9. Volum: tres piràmides omplen el prisma ──────────────────────
  function appVolum(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var Cc = lliscador(c, 'c (cm)', 2, 10, 1, 6, dib), Hh = lliscador(c, 'h (cm)', 2, 12, 1, 9, dib);
    var b = el('div', { 'class': 'po-btns' }); box.appendChild(b);
    var k = 0;
    boto(b, T('Aboca una piràmide d’aigua', 'Pour in a pyramid of water', 'Vuelca una pirámide de agua'), function () { if (k < 3) k++; dib(); });
    boto(b, T('Buida', 'Empty it', 'Vacía'), function () { k = 0; dib(); });
    var dos = el('div', { 'class': 'po-dos' }); box.appendChild(dos);
    var s1 = svgNou(dos), s2 = svgNou(dos), e = { az: 0.5, el: 0.35 };
    var out = el('p', { 'class': 'ma-out' }); box.appendChild(out);
    function dib() {
      var cc = Cc.v, h = Hh.v, base = rectB(cc, cc), pr = prismaG(base, h), pi = piramideG(base, h), ext = [[0, h, 0], [0, 0, 0]];
      var nivell = k * h / 3;
      Cos3D(s1, pr.V, pr.F, { az: e.az, el: e.el, W: 240, H: 240, cls: function () { return 'po-vidre'; }, vidre: true, extra: ext,
        sota: function (D, p2) {
          if (!nivell) return;
          var w = prismaG(base, nivell), R = rotador(e.az, e.el), P = w.V.map(R), vis = visibles(P, w.F);
          w.F.forEach(function (f, j) { if (vis[j]) D.poly(f.map(function (q) { return [P[q][0], P[q][1]]; }), 'po-cara po-aigua'); });
        } });
      Cos3D(s2, pi.V, pi.F, { az: e.az, el: e.el, W: 240, H: 240, cls: function () { return k < 3 ? 'po-aigua' : 'po-vidre'; }, extra: [[cc / 2, 0, cc / 2], [-cc / 2, 0, -cc / 2]] });
      s1.setAttribute('aria-label', T('Prisma amb aigua', 'Prism with water', 'Prisma con agua')); s2.setAttribute('aria-label', T('Piràmide', 'Pyramid', 'Pirámide'));
      var VP = cc * cc * h, VPi = VP / 3;
      out.innerHTML = '$V_{\\text{' + T('prisma', 'prism', 'prisma') + '}}=' + fk(cc) + '^2\\cdot' + fk(h) + '=' + fk(VP) + '$ cm³; $\\ V_{\\text{' + T('piràmide', 'pyramid', 'pirámide') + '}}=\\dfrac{' + fk(VP) + '}{3}=' + fk(VPi) + '$ cm³. ' +
        T('Aigua al prisma: ', 'Water in the prism: ', 'Agua en el prisma: ') + '$' + k + '\\cdot' + fk(VPi) + '=' + fk(k * VPi) + '$ cm³' + (k === 3 ? '. ' + BE(T('Ple: tres piràmides fan un prisma.', 'Full: three pyramids make one prism.', 'Lleno: tres pirámides hacen un prisma.')) : '.');
      km(out);
    }
    dib();
  }

  // ─── 10. Pintar l'habitació ─────────────────────────────────────────
  function appPintar(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var La = lliscador(c, T('llarg (m)', 'length (m)', 'largo (m)'), 2, 8, 0.1, 3, dib), Am = lliscador(c, T('ample (m)', 'width (m)', 'ancho (m)'), 2, 6, 0.1, 2.5, dib), Al = lliscador(c, T('alt (m)', 'height (m)', 'alto (m)'), 2.2, 4, 0.1, 3.6, dib);
    var Po = lliscador(c, T('portes (1×2 m)', 'doors (1×2 m)', 'puertas (1×2 m)'), 0, 3, 1, 1, dib), Fi = lliscador(c, T('finestres (1×1,5 m)', 'windows (1×1.5 m)', 'ventanas (1×1,5 m)'), 0, 4, 1, 1, dib);
    var lab = el('label', { 'class': 'ma-ctl' }); var cb = el('input', { type: 'checkbox', checked: 'checked' }); lab.appendChild(cb); lab.appendChild(el('span', { 'class': 'ma-lab' }, T(' i el sostre', ' and the ceiling', ' y el techo'))); c.appendChild(lab);
    cb.addEventListener('change', dib);
    var dos = el('div', { 'class': 'po-dos' }); box.appendChild(dos);
    var s1 = svgNou(dos), e = { az: 0.5, el: 0.36 }; giratori(s1, e, dib);
    var out = el('div', { 'class': 'ma-out' }); dos.appendChild(out);
    function dib() {
      var a = La.v, b = Am.v, h = Al.v, np = Po.v, nf = Fi.v, sost = cb.checked, g = prismaG(rectB(a, b), h);
      Cos3D(s1, g.V, g.F, { az: e.az, el: e.el, W: 260, H: 240, cls: function (j) { return j === 1 ? (sost ? 'po-v' : '') : (j > 1 ? 'po-b' : ''); } });
      s1.setAttribute('aria-label', T('Habitació', 'Room', 'Habitación'));
      var AL = r2(2 * (a + b) * h), fora = r2(2 * np + 1.5 * nf), AB = r2(a * b), S = r2(AL - fora + (sost ? AB : 0)), mix = S / 10, pint = mix * 0.95;
      out.innerHTML = '<ol class="eq-passos"><li>' + T('Parets: ', 'Walls: ', 'Paredes: ') + '$A_L=2(' + fk(a) + '+' + fk(b) + ')\\cdot' + fk(h) + '=' + fk(AL) + '$</li>' +
        '<li>' + T('Menys portes i finestres: ', 'Minus doors and windows: ', 'Menos puertas y ventanas: ') + '$' + fk(AL) + '-' + fk(fora) + '=' + fk(r2(AL - fora)) + '$</li>' +
        (sost ? '<li>' + T('Sostre: ', 'Ceiling: ', 'Techo: ') + '$' + fk(a) + '\\cdot' + fk(b) + '=' + fk(AB) + '$</li>' : '') +
        '<li>' + T('Total: ', 'Total: ', 'Total: ') + '$' + fk(S) + '$ m² $\\Rightarrow' + fk(mix, 3) + '$ L ' + T('de barreja', 'of mix', 'de mezcla') + ' (1 L / 10 m²)</li>' +
        '<li>' + T('Pintura (el 95 %): ', 'Paint (95 %): ', 'Pintura (el 95 %): ') + '$0{,}95\\cdot' + fk(mix, 3) + '\\approx' + fk(pint, 2) + '$ L</li></ol>';
      if (EN) out.innerHTML = out.innerHTML.replace('0{,}95', '0.95');
      km(out);
    }
    dib();
  }

  var APPS = { elements: appElements, classifica: appClassifica, euler: appEuler, regulars: appRegulars, desenvolupament: appDesenvolupament,
    areaprisma: appAreaPrisma, apotema: appApotema, areapiramide: appAreaPiramide, volum: appVolum, pintar: appPintar };
  function inicia() {
    document.querySelectorAll('.mini-app[data-app]').forEach(function (box) {
      var f = APPS[box.getAttribute('data-app')];
      try { if (f) f(box); } catch (e) { box.textContent = T('No s\'ha pogut carregar la mini-app.', 'The mini-app could not be loaded.', 'No se ha podido cargar la mini-app.'); if (window.console) console.error(e); }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', inicia); else inicia();
})();
