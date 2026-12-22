// ─── COS3D: el visor comú de cossos geomètrics de tota la web ───────────────
// Un sol motor per a tots els dibuixos en 3D (apunts, llistats, mini-apps): es giren
// arrossegant (o amb les fletxes), l'opacitat de les cares es regula amb un lliscador i, per
// defecte, les cares són translúcides perquè es vegi el fons. El que queda al darrere surt
// discontinu, i amb l'opacitat al màxim queda tapat, com en un cos de veritat.
//
// Al HTML:  <div class="c3" data-c3='{…}'></div>  dins d'un grup .c3-grup (una figura o una
// fila de figures: comparteixen les eines). scripts/build_cos3d.js hi deixa el SVG dibuixat
// (es veu sense JavaScript i als PDF) i aquest fitxer el fa viu.
//
// L'especificació (y cap amunt, z cap a qui mira):
//   v: [gir, inclinació]   w, h: mida en píxels   m: marge   op: opacitat inicial (0–1)
//   c: cossos   {k:'prisma', n+r[+rot] | a:[llarg, ample] | b:[[x,z]…], h}     tons: c (cos), cb (bases), cc (per cara)
//               {k:'piramide', la mateixa base, h}      sense: [cares que falten] (0 baix, 1 dalt, 2… laterals)
//               {k:'poli', V, F} · {k:'platonic', nom}
//               {k:'cilindre', r, h, sense:['dalt','baix']} · {k:'con', r, h} · {k:'esfera', r} · {k:'mitja', r, avall}
//               {k:'rev', p:[[r, y]…], ang} perfil que gira (de l'eix de baix a l'eix de dalt)
//               {k:'malla', f:[[punts]…]} cares soltes
//               i, a tots: o:[x,y,z] posició, op: opacitat pròpia (no depèn del lliscador)
//   s: segments [P, Q, classe, etiqueta]   p: punts [P, classe]   t: textos [P, text, classe]
//   g: polígons de dins [[punts], to, opacitat, 0 = sense vora]      a: angles rectes [V, P, Q]
//   l: polilínies [[punts], to]      x: punts que només compten per a l'enquadrament
(function () {
  'use strict';
  var TONS = { b: [139, 147, 248], t: [245, 185, 66], v: [74, 196, 137], r: [240, 122, 176], a: [56, 189, 248], g: [186, 214, 235], n: [148, 163, 184], m: [216, 180, 254], o: [251, 146, 60] };
  var LLUM = [-0.38, 0.62, 0.69], TAU = 2 * Math.PI, NC = 72;

  // ── Vectors ──
  function re(a, b) { return [a[0] - b[0], a[1] - b[1], a[2] - b[2]]; }
  function mes(a, b) { return [a[0] + b[0], a[1] + b[1], a[2] + b[2]]; }
  function per(a, k) { return [a[0] * k, a[1] * k, a[2] * k]; }
  function esc(a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; }
  function creu(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
  function nor(a) { return Math.sqrt(esc(a, a)); }
  function uni(a) { var n = nor(a) || 1; return per(a, 1 / n); }
  function lerp(a, b, t) { return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t]; }
  function mitjana(ps) { var c = [0, 0, 0]; ps.forEach(function (p) { c = mes(c, p); }); return per(c, 1 / ps.length); }
  function normal(ps) { // de Newell: val també per a polígons còncaus
    var n = [0, 0, 0];
    for (var i = 0; i < ps.length; i++) { var a = ps[i], b = ps[(i + 1) % ps.length]; n[0] += (a[1] - b[1]) * (a[2] + b[2]); n[1] += (a[2] - b[2]) * (a[0] + b[0]); n[2] += (a[0] - b[0]) * (a[1] + b[1]); }
    return uni(n);
  }
  function rang(n) { var r = []; for (var i = 0; i < n; i++) r.push(i); return r; }

  // ── Geometria dels poliedres ──
  function regular(n, r, rot) { rot = rot === undefined ? Math.PI / 2 + Math.PI / n : rot; return rang(n).map(function (k) { return [r * Math.cos(rot + TAU * k / n), -r * Math.sin(rot + TAU * k / n)]; }); }
  function base(c) {
    var b = c.b || (c.a ? [[-c.a[0] / 2, c.a[1] / 2], [c.a[0] / 2, c.a[1] / 2], [c.a[0] / 2, -c.a[1] / 2], [-c.a[0] / 2, -c.a[1] / 2]] : regular(c.n, c.r, c.rot));
    var ar = 0; b.forEach(function (p, i) { var q = b[(i + 1) % b.length]; ar += p[1] * q[0] - p[0] * q[1]; });
    return ar < 0 ? b.slice().reverse() : b;
  }
  function orienta(V, F) {
    var c = mitjana(V);
    return F.map(function (f) { var ps = f.map(function (i) { return V[i]; }); return esc(normal(ps), re(mitjana(ps), c)) > 0 ? f : f.slice().reverse(); });
  }
  function prisma(b, h) {
    var n = b.length, V = b.map(function (p) { return [p[0], 0, p[1]]; }).concat(b.map(function (p) { return [p[0], h, p[1]]; }));
    var F = [rang(n).reverse(), rang(n).map(function (i) { return n + i; })];
    b.forEach(function (_, i) { F.push([i, (i + 1) % n, n + (i + 1) % n, n + i]); });
    return { V: V, F: F };
  }
  function piramide(b, h, apex) {
    var n = b.length, m = apex || [b.reduce(function (s, p) { return s + p[0]; }, 0) / n, b.reduce(function (s, p) { return s + p[1]; }, 0) / n];
    var V = b.map(function (p) { return [p[0], 0, p[1]]; }); V.push([m[0], h, m[1]]);
    var F = [rang(n).reverse()]; b.forEach(function (_, i) { F.push([i, (i + 1) % n, n]); });
    return { V: V, F: F };
  }
  function platonic(nom) {
    var t = (1 + Math.sqrt(5)) / 2, V, F;
    if (nom === 'tetra') { var g = piramide(regular(3, 1, Math.PI / 2), Math.SQRT2); return g; }
    if (nom === 'cub') { return prisma([[-1, 1], [1, 1], [1, -1], [-1, -1]], 2); }
    if (nom === 'octa') { V = [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]]; F = [[0, 2, 4], [0, 4, 3], [0, 3, 5], [0, 5, 2], [1, 4, 2], [1, 3, 4], [1, 5, 3], [1, 2, 5]]; }
    else if (nom === 'ico') {
      V = [[-1, t, 0], [1, t, 0], [-1, -t, 0], [1, -t, 0], [0, -1, t], [0, 1, t], [0, -1, -t], [0, 1, -t], [t, 0, -1], [t, 0, 1], [-t, 0, -1], [-t, 0, 1]];
      F = [[0, 11, 5], [0, 5, 1], [0, 1, 7], [0, 7, 10], [0, 10, 11], [1, 5, 9], [5, 11, 4], [11, 10, 2], [10, 7, 6], [7, 1, 8], [3, 9, 4], [3, 4, 2], [3, 2, 6], [3, 6, 8], [3, 8, 9], [4, 9, 5], [2, 4, 11], [6, 2, 10], [8, 6, 7], [9, 8, 1]];
    } else { // dodecaedre: el dual de l'icosaedre
      var ic = platonic('ico'); V = ic.F.map(function (f) { return mitjana(f.map(function (i) { return ic.V[i]; })); });
      F = ic.V.map(function (c, v) {
        var fs = rang(20).filter(function (j) { return ic.F[j].indexOf(v) >= 0; }), u = uni(re(V[fs[0]], c)), e = uni(c), w;
        u = uni(re(u, per(e, esc(u, e)))); w = creu(e, u);
        function ang(j) { var p = re(V[j], c); return Math.atan2(esc(p, w), esc(p, u)); }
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

  // ── De l'especificació a peces: cares (planes, de revolució, esfèriques) i arestes ──
  function munta(sp) {
    var cares = [], ar = [], punts = [];
    function pla(ps, c, o) { cares.push(Object.assign({ t: 'pla', p: ps, c: c }, o)); }
    function seg(A, B, e) { ar.push({ f: function (t) { return lerp(A, B, t); }, recta: true, e: e }); }
    function cercle(o, r, y, a0, a1, e, fi) { ar.push({ f: function (t) { var f = a0 + (a1 - a0) * t; return [o[0] + r * Math.cos(f), o[1] + y, o[2] + r * Math.sin(f)]; }, e: e, fi: fi }); }
    function revolucio(c, o, P, com) {
      var A = c.ang === undefined ? TAU : c.ang, ple = A > TAU - 1e-6; if (ple) A = TAU;
      for (var j = 0; j + 1 < P.length; j++) {
        var p = P[j], q = P[j + 1], to = Array.isArray(c.c) ? c.c[j] : (c.c || 'b');
        if (j > 0 && p[0] > 1e-9 && !c.suau) cercle(o, p[0], p[1], 0, A, com.e);
        if (to === '') continue; // cara que falta: la vora sí que hi és
        if (Math.abs(p[1] - q[1]) < 1e-9) { // disc o corona
          if (Math.abs(p[0] - q[0]) < 1e-9) continue;
          var amunt = p[0] > q[0], anell = function (r) { return rang(NC + (ple ? 0 : 1)).map(function (i) { var f = A * i / NC; return [o[0] + r * Math.cos(f), o[1] + p[1], o[2] + r * Math.sin(f)]; }); };
          var gr = Math.max(p[0], q[0]), pt = Math.min(p[0], q[0]), ps = anell(gr), ex = Object.assign({ n: [0, amunt ? 1 : -1, 0] }, com);
          if (pt > 1e-9) { if (ple) ex.forat = anell(pt); else ps = ps.concat(anell(pt).reverse()); } else if (!ple) ps.push([o[0], o[1] + p[1], o[2]]);
          pla(ps, to, ex);
        } else cares.push(Object.assign({ t: 'rev', o: o, r0: p[0], y0: p[1], r1: q[0], y1: q[1], A: A, ple: ple, c: to, suau: c.suau }, com));
      }
      if (P[0][0] > 1e-9 && !c.suau) cercle(o, P[0][0], P[0][1], 0, A, com.e);
      var u = P[P.length - 1]; if (u[0] > 1e-9 && !c.suau && !(Math.abs(u[0] - P[0][0]) < 1e-9 && Math.abs(u[1] - P[0][1]) < 1e-9)) cercle(o, u[0], u[1], 0, A, com.e);
      P.forEach(function (q) { rang(12).forEach(function (i) { var f = A * i / 11; punts.push([o[0] + q[0] * Math.cos(f), o[1] + q[1], o[2] + q[0] * Math.sin(f)]); }); });
    }
    (sp.c || []).forEach(function (c) {
      var o = c.o || [0, 0, 0], to = c.c || 'b', com = { op: c.op, e: c.e || (Array.isArray(to) ? 'b' : to) }, no = c.sense || [], tb = c.cb || to;
      if (c.k === 'cilindre') revolucio({ c: [no.indexOf('baix') < 0 ? tb : '', to, no.indexOf('dalt') < 0 ? tb : ''], ang: c.ang }, o, [[0, 0], [c.r, 0], [c.r, c.h], [0, c.h]], com);
      else if (c.k === 'con') revolucio({ c: [no.indexOf('baix') < 0 ? tb : '', to], ang: c.ang }, o, [[0, 0], [c.r, 0], [0, c.h]], com);
      else if (c.k === 'rev') revolucio(c, o, c.p, com);
      else if (c.k === 'esfera' || c.k === 'mitja') {
        var mt = c.k === 'mitja' ? (c.avall ? -1 : 1) : 0;
        cares.push(Object.assign({ t: 'esf', o: o, r: c.r, m: mt, c: to }, com));
        if (c.equador !== false) cercle(o, c.r, 0, 0, TAU, com.e, !mt);
        [[1, 0, 0], [0, 1, 0], [0, 0, 1], [-1, 0, 0], [0, -1, 0], [0, 0, -1]].forEach(function (u) { if (!mt || u[1] * mt >= 0) punts.push(mes(o, per(u, c.r))); });
        if (!mt) rang(24).forEach(function (i) { var f = TAU * i / 24; punts.push(mes(o, [c.r * Math.cos(f) * 0.72, c.r * Math.sin(f), c.r * Math.cos(f) * 0.69])); });
      } else if (c.k === 'malla') c.f.forEach(function (ps, i) { pla(ps, Array.isArray(c.c) ? c.c[i] : to, Object.assign({ cru: true }, com)); punts = punts.concat(ps); });
      else {
        var g = c.k === 'prisma' ? prisma(base(c), c.h) : c.k === 'piramide' ? piramide(base(c), c.h, c.apex) : c.k === 'platonic' ? platonic(c.nom) : { V: c.V, F: c.F };
        var V = g.V.map(function (v) { return mes(v, o); }), nb = c.k === 'prisma' ? 2 : c.k === 'piramide' ? 1 : 0;
        g.F.forEach(function (f, j) { if (no.indexOf(j) < 0) pla(f.map(function (i) { return V[i]; }), (c.cc && c.cc[j]) || (j < nb ? tb : to), com); });
        aristes(g.F).forEach(function (a) { if (!(c.amaga || []).some(function (q) { return (q[0] === a.a && q[1] === a.b) || (q[1] === a.a && q[0] === a.b); })) seg(V[a.a], V[a.b], com.e); });
        punts = punts.concat(V);
      }
    });
    (sp.g || []).forEach(function (g) { pla(g[0], g[1] || 'r', { dins: true, op: g[2] || 0.45, e: g[1] || 'r' }); g[0].forEach(function (p, i) { if (g[3] !== 0) seg(p, g[0][(i + 1) % g[0].length], g[1] || 'r'); }); punts = punts.concat(g[0]); });
    (sp.s || []).forEach(function (s) { punts.push(s[0], s[1]); }); (sp.p || []).forEach(function (s) { punts.push(s[0]); }); (sp.t || []).forEach(function (s) { punts.push(s[0]); });
    (sp.l || []).forEach(function (l) { var K = l[0]; ar.push({ f: function (t) { var u = t * (K.length - 1), i = Math.min(K.length - 2, Math.floor(u)); return lerp(K[i], K[i + 1], u - i); }, n: K.length - 1, e: l[1] || 'b' }); punts = punts.concat(K); });
    (sp.x || []).forEach(function (p) { punts.push(p); }); // punts que només compten per a l'enquadrament
    // La bola més petita que ho conté tot: així el dibuix no surt mai del marc, es giri com es giri.
    var C = mitjana(punts), Rm = 0, q;
    for (var it = 1; it < 400; it++) { Rm = 0; punts.forEach(function (p) { var d = nor(re(p, C)); if (d > Rm) { Rm = d; q = p; } }); C = lerp(C, q, 1 / (it + 1)); }
    Rm = 0; punts.forEach(function (p) { Rm = Math.max(Rm, nor(re(p, C))); });
    return { cares: cares, ar: ar, punts: punts, C: C, R: Rm || 1 };
  }

  // ── Dibuix des d'un punt de vista. Torna el contingut del SVG, en text. ──
  function f1(x) { var s = x.toFixed(1); return s.slice(-2) === '.0' ? s.slice(0, -2) : s; }
  function net(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
  function alt(M, az, el) { // de quina altura a quina altura es veu el cos
    var sa = Math.sin(az), ca = Math.cos(az), ce = Math.cos(el), se = Math.sin(el), r = [Infinity, -Infinity];
    M.punts.forEach(function (p) { p = re(p, M.C); var y = ce * p[1] - se * (-sa * p[0] + ca * p[2]); r = [Math.min(r[0], y), Math.max(r[1], y)]; });
    return r;
  }
  function dibuix(sp, az, el, W, H, uid) {
    var M = sp._m || munta(sp), C = M.C, sc = (Math.min(W, Math.max(H, 0.95 * W)) / 2 - (sp.m === undefined ? 20 : sp.m)) / M.R, EPS = M.R * 0.012;
    var ca = Math.cos(az), sa = Math.sin(az), ce = Math.cos(el), se = Math.sin(el);
    function gir(p) { var x = ca * p[0] + sa * p[2], z = -sa * p[0] + ca * p[2]; return [x, ce * p[1] - se * z, se * p[1] + ce * z]; }
    function desgir(q) { var y = ce * q[1] + se * q[2], z = -se * q[1] + ce * q[2]; return [ca * q[0] - sa * z, y, sa * q[0] + ca * z]; }
    function R(p) { return gir(re(p, C)); }
    var lim = alt(M, az, el), mig = (lim[0] + lim[1]) / 2; // sempre centrat d'alt a baix
    function X(q) { return W / 2 + q[0] * sc; } function Y(q) { return H / 2 - (q[1] - mig) * sc; }
    function xy(q) { return f1(X(q)) + ',' + f1(Y(q)); }
    function cami(qs, tanca) { return 'M' + qs.map(xy).join('L') + (tanca ? 'Z' : ''); }
    var defs = '', ng = 0, D = desgir([0, 0, 1]);
    function color(c, n) { // to segons la llum
      var l = (1 + esc(n, LLUM)) / 2, b = TONS[c] || TONS.b;
      return 'rgb(' + b.map(function (v) { v *= 0.66 + 0.36 * l; return Math.round(Math.min(255, v + (255 - v) * 0.24 * l * l)); }).join(',') + ')';
    }
    function dinsPol(qs, x, y) { var d = false; for (var i = 0, j = qs.length - 1; i < qs.length; j = i++) { var a = qs[i], b = qs[j]; if ((a[1] > y) !== (b[1] > y) && x < (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]) + a[0]) d = !d; } return d; }

    // Cada peça es parteix en trossos del davant i del darrere; cada tros sap què tapa.
    var tros = [], extra = [];
    M.cares.forEach(function (c) {
      function posa(davant, d, fill, mostres, tapa) { tros.push({ dv: davant, d: d, fill: fill, ms: mostres, tapa: tapa, c: c }); }
      if (c.t === 'pla') {
        var qs = c.p.map(R), n = c.n ? gir(c.n) : normal(qs), q0 = qs[0], fo = c.forat && c.forat.map(R), m = mitjana(qs), passa = Math.max(1, Math.floor(qs.length / 8));
        if (Math.abs(n[2]) < 1e-4) return;
        var ms = fo ? [] : [m]; qs.forEach(function (q, i) { if (i % passa) return; ms.push(lerp(q, fo ? fo[i] : m, fo ? 0.5 : 0.12)); if (!fo && qs.length < 9) ms.push(lerp(lerp(q, qs[(i + 1) % qs.length], 0.5), m, 0.12)); });
        if (qs.length > 4 && !fo) ms = ms.filter(function (p) { return dinsPol(qs, p[0], p[1]); });
        posa(n[2] > 0, cami(qs, 1) + (fo ? cami(fo, 1) : ''), color(c.c, n[2] > 0 ? n : per(n, -1)), ms, function (x, y, z) {
          if (q0[2] - (n[0] * (x - q0[0]) + n[1] * (y - q0[1])) / n[2] <= z + EPS) return false;
          return dinsPol(qs, x, y) && !(fo && dinsPol(fo, x, y));
        });
      } else if (c.t === 'rev') {
        var o = re(c.o, C), nr = c.y1 - c.y0, ny = -(c.r1 - c.r0), nn = Math.hypot(nr, ny); nr /= nn; ny /= nn;
        var P = function (r, y, f) { return gir([o[0] + r * Math.cos(f), o[1] + y, o[2] + r * Math.sin(f)]); };
        var nf = function (f) { return gir([nr * Math.cos(f), ny, nr * Math.sin(f)]); };
        var a = nr * D[0], b = nr * D[2], cc = ny * D[1], ro = Math.hypot(a, b), f0 = Math.atan2(b, a), ints;
        if (Math.abs(cc) >= ro) ints = [[0, c.A, cc > 0]];
        else {
          var w = Math.acos(-cc / ro), t0 = f0 - w, t1 = f0 + w, talls = [];
          [t0, t1].forEach(function (t) { t = ((t % TAU) + TAU) % TAU; if (t < c.A) { talls.push(t); if (!c.suau) extra.push({ A: P(c.r0, c.y0, t), B: P(c.r1, c.y1, t), e: c.e }); } });
          var es = function (f) { return a * Math.cos(f) + b * Math.sin(f) + cc > 0; };
          if (c.ple) ints = [[t0, t1, true], [t1, t0 + TAU, false]];
          else { talls = [0].concat(talls.sort(function (x, y) { return x - y; }), [c.A]); ints = []; for (var i = 0; i + 1 < talls.length; i++) if (talls[i + 1] - talls[i] > 1e-6) ints.push([talls[i], talls[i + 1], es((talls[i] + talls[i + 1]) / 2)]); }
        }
        var y0 = Math.min(c.y0, c.y1), y1 = Math.max(c.y0, c.y1), kr = (c.r1 - c.r0) / (c.y1 - c.y0), base0 = desgir([0, 0, 0]);
        ints.forEach(function (it) {
          var fa = it[0], fb = it[1], dv = it[2], N = Math.max(2, Math.round(NC * (fb - fa) / TAU)), arc = function (r, y) { return r < 1e-9 ? [P(0, y, 0)] : rang(N + 1).map(function (i) { return P(r, y, fa + (fb - fa) * i / N); }); };
          var tot = fb - fa > TAU - 1e-6, d = tot ? cami(arc(c.r0, c.y0), 1) + cami(arc(c.r1, c.y1), 1) : cami(arc(c.r0, c.y0).concat(arc(c.r1, c.y1).reverse()), 1), fill;
          var sg = dv ? 1 : -1, ym = (c.y0 + c.y1) / 2, rm = (c.r0 + c.r1) / 2, fm = (fa + fb) / 2, fd = Math.min((fb - fa) / 2, Math.PI / 2), A0 = P(rm, ym, fm - fd), B0 = P(rm, ym, fm + fd), v = [X(B0) - X(A0), Y(B0) - Y(A0)], L2 = v[0] * v[0] + v[1] * v[1];
          if (tot || L2 < 4) fill = color(c.c, per(nf((fa + fb) / 2), sg));
          else { // la llum canvia al voltant del cos: un degradat de vora a vora
            var id = uid + '-' + (ng++), st = [], ant = -1;
            rang(11).forEach(function (i) { var f = fm - fd + 2 * fd * i / 10, q = P(rm, ym, f), t = ((X(q) - X(A0)) * v[0] + (Y(q) - Y(A0)) * v[1]) / L2; t = Math.max(ant, Math.min(1, Math.max(0, t))); ant = t; st.push('<stop offset="' + t.toFixed(3) + '" stop-color="' + color(c.c, per(nf(f), sg)) + '"/>'); });
            defs += '<linearGradient id="' + id + '" gradientUnits="userSpaceOnUse" x1="' + f1(X(A0)) + '" y1="' + f1(Y(A0)) + '" x2="' + f1(X(B0)) + '" y2="' + f1(Y(B0)) + '">' + st.join('') + '</linearGradient>'; fill = 'url(#' + id + ')';
          }
          var ms = []; [0.12, 0.5, 0.88].forEach(function (u) { rang(5).forEach(function (i) { ms.push(P(c.r0 + (c.r1 - c.r0) * u, c.y0 + (c.y1 - c.y0) * u, fa + (fb - fa) * (i + 0.5) / 5)); }); });
          posa(dv, d, fill, ms, function (x, y, z) { // el raig de la mirada contra el con (o cilindre) de veritat
            var p = re(desgir([x, y, 0]), o), u = c.r0 + kr * (p[1] - c.y0), k = kr * D[1];
            var qa = D[0] * D[0] + D[2] * D[2] - k * k, qb = 2 * (p[0] * D[0] + p[2] * D[2] - u * k), qc = p[0] * p[0] + p[2] * p[2] - u * u, S = [];
            if (Math.abs(qa) < 1e-9) { if (Math.abs(qb) > 1e-9) S = [-qc / qb]; } else { var di = qb * qb - 4 * qa * qc; if (di < 0) return false; di = Math.sqrt(di); S = [(-qb + di) / (2 * qa), (-qb - di) / (2 * qa)]; }
            return S.some(function (s) {
              if (s <= z + EPS) return false; var yy = p[1] + s * D[1]; if (yy < y0 || yy > y1 || u + s * k < 0) return false;
              var f = Math.atan2(p[2] + s * D[2], p[0] + s * D[0]), g = nr * Math.cos(f) * D[0] + ny * D[1] + nr * Math.sin(f) * D[2] > 0; if (g !== dv) return false;
              return c.ple || ((f % TAU) + TAU) % TAU <= c.A;
            });
          });
        });
      } else { // esfera o mitja esfera
        var oc = R(c.o), r = c.r, E = gir([0, 1, 0]), id2 = uid + '-' + (ng++), qx = X(oc), qy = Y(oc), rp = r * sc;
        defs += '<radialGradient id="' + id2 + '" gradientUnits="userSpaceOnUse" cx="' + f1(qx) + '" cy="' + f1(qy) + '" r="' + f1(rp) + '" fx="' + f1(qx - 0.38 * rp) + '" fy="' + f1(qy - 0.42 * rp) + '"><stop offset="0" stop-color="' + color(c.c, uni(LLUM)) + '"/><stop offset=".55" stop-color="' + color(c.c, [0, 0, 1]) + '"/><stop offset="1" stop-color="' + color(c.c, [0.7, -0.6, 0.1]) + '"/></radialGradient>';
        var sil = rang(NC).map(function (i) { var f = TAU * i / NC; return [Math.cos(f), Math.sin(f), 0]; });
        [true, false].forEach(function (dv) {
          var d, sg = dv ? 1 : -1, val = function (u) { return !c.m || esc(u, E) * c.m >= -1e-9; };
          if (!c.m) d = cami(sil.map(function (u) { return mes(oc, per(u, r)); }), 1);
          else { // mig casquet: la part de la silueta del seu costat i mig equador
            var U = Math.hypot(E[0], E[1]); if (U < 1e-6) { if ((E[2] * c.m > 0) !== dv) return; d = cami(sil.map(function (u) { return mes(oc, per(u, r)); }), 1); }
            else {
              var am = Math.atan2(E[1] * c.m, E[0] * c.m), S1 = rang(37).map(function (i) { var f = am - Math.PI / 2 + Math.PI * i / 36; return [Math.cos(f), Math.sin(f), 0]; });
              var e1 = S1[36], e2 = creu(E, e1), z = e2[2] > 0 ? 1 : -1; // mig equador del davant (o del darrere)
              d = cami(S1.concat(rang(37).map(function (i) { var f = Math.PI * i / 36; return mes(per(e1, Math.cos(f)), per(e2, Math.sin(f) * z * sg)); })).map(function (u) { return mes(oc, per(u, r)); }), 1);
              if (dv) extra.push({ arc: function (t) { var f = am - Math.PI / 2 + Math.PI * t; return mes(oc, [r * Math.cos(f), r * Math.sin(f), 0]); }, e: c.e });
            }
          }
          var ms = []; [0.3, 0.75].forEach(function (k) { rang(8).forEach(function (i) { var f = TAU * i / 8 + k, u = [k * Math.cos(f), k * Math.sin(f), sg * Math.sqrt(1 - k * k)]; if (val(u)) ms.push(mes(oc, per(u, r))); }); });
          posa(dv, d, 'url(#' + id2 + ')', ms, function (x, y, z) { var dx = x - oc[0], dy = y - oc[1], h = r * r - dx * dx - dy * dy; if (h <= 0) return false; h = sg * Math.sqrt(h); return oc[2] + h > z + EPS && val([dx / r, dy / r, h / r]); });
        });
        if (!c.m) extra.push({ arc: function (t) { return mes(oc, [r * Math.cos(TAU * t), r * Math.sin(TAU * t), 0]); }, e: c.e });
      }
    });

    // Ordre de pintar: primer el que queda tapat per una altra cara.
    function ordena(L) {
      var fet = {}, out = [];
      L.forEach(function (t) { t.zz = t.ms.length ? t.ms.reduce(function (s, m) { return s + m[2]; }, 0) / t.ms.length : 0; });
      L.sort(function (a, b) { return a.zz - b.zz; });
      var abans = L.map(function (A) { return rang(L.length).filter(function (j) { var B = L[j]; return B !== A && B.ms.some(function (m) { return A.tapa(m[0], m[1], m[2]); }); }); });
      function va(i) { if (fet[i]) return; fet[i] = 1; abans[i].forEach(va); out.push(L[i]); }
      rang(L.length).forEach(va); return out;
    }
    function tapat(q) { return tros.some(function (t) { return !t.c.dins && t.tapa(q[0], q[1], q[2]); }); }
    // Una línia, partida en trams visibles i amagats.
    function trams(f, recta, n) {
      var N = n || (recta ? 24 : NC), r = [], v = [];
      for (var i = 0; i < N; i++) v.push(!tapat(f((i + 0.5) / N)));
      var t0 = 0;
      for (i = 0; i < N; i++) if (i === N - 1 || v[i + 1] !== v[i]) {
        var t1 = 1;
        if (i < N - 1) { var a = (i + 0.5) / N, b = (i + 1.5) / N; for (var k = 0; k < 6; k++) { var m = (a + b) / 2; if (!tapat(f(m)) === v[i]) a = m; else b = m; } t1 = (a + b) / 2; }
        r.push([t0, t1, v[i]]); t0 = t1;
      }
      return r;
    }
    var L0 = '', L1 = '', Lt = '', ratlles = [];
    function linia(f, recta, cls, nn) {
      trams(f, recta, nn).forEach(function (t) {
        var n = recta ? 1 : Math.max(2, Math.ceil((t[1] - t[0]) * (nn ? 2 * nn : NC))), d = cami(rang(n + 1).map(function (i) { return f(t[0] + (t[1] - t[0]) * i / n); }));
        rang(25).forEach(function (i) { var q = f(t[0] + (t[1] - t[0]) * i / 24); ratlles.push([X(q), Y(q)]); });
        if (t[2]) L1 += '<path d="' + d + '" class="' + cls + '"/>'; else L0 += '<path d="' + d + '" class="' + cls + ' c3-oc"/>';
      });
    }
    M.ar.forEach(function (a) { linia(function (t) { return R(a.f(t)); }, a.recta, 'c3-l c3-e-' + a.e + (a.fi ? ' c3-fi' : ''), a.n); });
    extra.forEach(function (a) { linia(a.arc || function (t) { return lerp(a.A, a.B, t); }, !a.arc, 'c3-l c3-e-' + a.e); });
    // Etiquetes: sempre cap enfora del dibuix, vingui d'on vingui la mirada.
    function text(q, dx, dy, t, cls) {
      var n = Math.hypot(dx, dy) || 1, am = 3.7 * String(t).length, ux = dx / n, uy = dy / n;
      var x = X(q) + ux * (8 + am), y = Y(q) - uy * 14; x = Math.max(am + 2, Math.min(W - am - 2, x)); y = Math.max(9, Math.min(H - 8, y)); escriu(x, y, t, cls);
    }
    var posats = [];
    function escriu(x, y, t, cls) {
      Lt += '<text x="' + f1(x) + '" y="' + f1(y + 4.5) + '" class="c3-t c3-t-' + (cls || 'n') + '">' + net(t).replace(/_(\w)$/, '<tspan font-size=".72em" dy=".25em">$1</tspan>') + '</text>';
    }
    (sp.s || []).forEach(function (s) { var A = R(s[0]), B = R(s[1]); linia(function (t) { return lerp(A, B, t); }, true, 'c3-s c3-s-' + (s[2] || 'n')); });
    // L'etiqueta d'un segment va al costat, millor cap enfora, on trepitgi menys ratlles.
    (sp.s || []).forEach(function (s) {
      if (!s[3]) return;
      var A = R(s[0]), B = R(s[1]), nx = -(B[1] - A[1]), ny = B[0] - A[0], n = Math.hypot(nx, ny), am = 3.7 * String(s[3]).length, bo = null;
      if (n < 1e-6) { nx = 1; ny = 0; n = 1; } nx /= n; ny /= n;
      [0.5, 0.38, 0.62, 0.26, 0.74].forEach(function (t, k) {
        var m = lerp(A, B, t), fora = m[0] * nx + m[1] * ny, vora = Math.abs(fora) <= M.R * 0.02 ? (nx < 0 ? 1 : -1) : (fora > 0 ? 1 : -1);
        [1, -1].forEach(function (sg) {
          var dx = nx * sg, dy = ny * sg, d = 5 + Math.abs(dx) * am + Math.abs(dy) * 7, x = X(m) + dx * d, y = Y(m) - dy * d, c = k * 0.8 + (sg === vora ? 0 : 1.7);
          if (x < am + 1 || x > W - am - 1 || y < 8 || y > H - 8) c += 6;
          ratlles.forEach(function (q) { if (Math.abs(q[0] - x) < am + 2 && Math.abs(q[1] - y) < 7.5) c += 1; });
          posats.forEach(function (q) { if (Math.abs(q[0] - x) < am + q[2] + 3 && Math.abs(q[1] - y) < 14) c += 12; });
          if (!bo || c < bo.c) bo = { c: c, x: x, y: y };
        });
      });
      bo.x = Math.max(am + 1, Math.min(W - am - 1, bo.x)); bo.y = Math.max(8, Math.min(H - 7, bo.y)); posats.push([bo.x, bo.y, am]); escriu(bo.x, bo.y, s[3], s[2]);
    });
    (sp.a || []).forEach(function (a) { var k = M.R * 0.1, u = per(uni(re(a[1], a[0])), k), v = per(uni(re(a[2], a[0])), k); var d = '<path d="' + cami([mes(a[0], u), mes(mes(a[0], u), v), mes(a[0], v)].map(R)) + '" class="c3-ang"/>'; if (tapat(R(mes(mes(a[0], u), v)))) L0 += d; else L1 += d; });
    (sp.p || []).forEach(function (p) { var q = R(p[0]), am = tapat(q), s = '<circle cx="' + f1(X(q)) + '" cy="' + f1(Y(q)) + '" r="' + (p[2] || 3.8) + '" class="c3-p c3-p-' + (p[1] || 'n') + (am ? ' c3-oc' : '') + '"/>'; if (am) L0 += s; else L1 += s; });
    (sp.t || []).forEach(function (t) { var q = R(t[0]); if (t[3]) text(q, t[3][0], t[3][1], t[1], t[2]); else if (Math.hypot(q[0], q[1]) < M.R * 0.05) text(q, 0, 1, t[1], t[2]); else text(q, q[0], q[1], t[1], t[2]); });
    function cares(dv) { return ordena(tros.filter(function (t) { return !t.c.dins && t.dv === dv; })).map(pinta).join(''); }
    function pinta(t) { return '<path d="' + t.d + '" fill="' + t.fill + '" class="c3-f' + (t.c.cru || t.c.suau ? ' c3-cru' : '') + (t.c.dins ? ' c3-dins' : '') + '"' + (t.c.op !== undefined ? ' style="opacity:' + t.c.op + '"' : '') + (t.c.forat || t.c.t === 'rev' ? ' fill-rule="evenodd"' : '') + '/>'; }
    return (defs ? '<defs>' + defs + '</defs>' : '') + cares(false) + L0 + tros.filter(function (t) { return t.c.dins; }).map(pinta).join('') + cares(true) + L1 + Lt;
  }

  // ── El SVG sencer, en text (per a scripts/build_cos3d.js) ──
  // L'alçada, si no la diuen, surt del que ocupa el cos a la vista inicial (els cossos plans no deixen buit).
  function mida(sp) {
    var w = sp.w || 260; if (sp.h) return [w, sp.h];
    var M = sp._m || munta(sp), v = sp.v || [0.5, 0.36], m = sp.m === undefined ? 20 : sp.m, sc = (0.95 * w / 2 - m) / M.R, y = alt(M, v[0], v[1]);
    return [w, sp.h = Math.round(Math.min(0.95 * w, Math.max(0.5 * w, (y[1] - y[0]) * sc + 2 * m)))];
  }
  function aText(sp, aria, uid) {
    sp._m = munta(sp); var m = mida(sp), v = sp.v || [0.5, 0.36];
    return '<svg class="c3-svg" viewBox="0 0 ' + m[0] + ' ' + m[1] + '" width="' + m[0] + '" role="img" aria-label="' + net(aria || '').replace(/"/g, '&quot;') + '" xmlns="http://www.w3.org/2000/svg"' + (sp.op !== undefined ? ' style="--c3-ini:' + sp.op + '"' : '') + '>' + dibuix(sp, v[0], v[1], m[0], m[1], uid) + '</svg>';
  }
  var API = { aText: aText, dibuix: dibuix, munta: munta, prisma: prisma, piramide: piramide, platonic: platonic, regular: regular, aristes: aristes };
  if (typeof module !== 'undefined' && module.exports) { module.exports = API; return; }

  // ── Al navegador ──
  var LG = (document.documentElement.lang || 'es').slice(0, 2), T = function (ca, es, en) { return LG === 'ca' ? ca : LG === 'en' ? en : es; };
  var nuid = 0;
  // Pinta una especificació dins d'un SVG. e: {az, el}
  function pinta(svg, sp, e) {
    if (!sp._m) sp._m = munta(sp); var m = mida(sp); if (!svg._u) svg._u = 'c3v' + (++nuid);
    svg.setAttribute('viewBox', '0 0 ' + m[0] + ' ' + m[1]); svg.setAttribute('role', 'img'); svg.classList.add('c3-svg');
    if (sp.op !== undefined) svg.style.setProperty('--c3-ini', sp.op);
    svg.innerHTML = dibuix(sp, e.az, e.el, m[0], m[1], svg._u);
  }
  // Fa que un SVG es pugui girar: e {az, el} és la vista i cb() el torna a pintar.
  function viu(svg, e, cb) {
    svg._c3 = { e: e, cb: cb, ini: [e.az, e.el] }; svg.classList.add('c3-svg', 'c3-viu'); svg.setAttribute('tabindex', '0');
  }
  function agafa(svg) { // les figures de la pàgina (i les còpies de les diapositives) s'activen soles
    if (svg._c3) return svg._c3;
    var h = svg.closest('.c3[data-c3]'); if (!h) return null;
    var sp; try { sp = JSON.parse(h.getAttribute('data-c3')); } catch (er) { return null; }
    var v = sp.v || [0.5, 0.36], e = { az: v[0], el: v[1] }; sp._m = munta(sp);
    viu(svg, e, function () { pinta(svg, sp, e); }); return svg._c3;
  }
  var TXT = { op: T('Opacitat', 'Opacidad', 'Opacity'), ini: T('Torna a la vista inicial', 'Volver a la vista inicial', 'Back to the initial view'), gira: T('Arrossega per girar', 'Arrastra para girar', 'Drag to turn') };
  function eines(grup, on) {
    if (grup.querySelector('.c3-eines')) return;
    var d = document.createElement('div'); d.className = 'c3-eines';
    var s = grup.querySelector('.c3-svg'), v = s && parseFloat(s.style.getPropertyValue('--c3-ini')); if (isNaN(v) || v === null) v = 0.3;
    d.innerHTML = '<label class="c3-op"><span>' + TXT.op + '</span><input type="range" min="0" max="100" step="5" value="' + Math.round(v * 100) + '" aria-label="' + TXT.op + '"></label><button type="button" class="c3-ini" title="' + TXT.ini + '" aria-label="' + TXT.ini + '"><svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 3-6.7"/><path d="M3 4v5h5"/></svg></button><span class="c3-pista">' + TXT.gira + '</span>';
    if (on) on.after(d); else { var cap = grup.querySelector(':scope > figcaption'); if (cap) cap.before(d); else grup.appendChild(d); }
  }
  window.Cos3D = Object.assign(API, { pinta: pinta, viu: viu, eines: eines });

  var ag = null; // el que s'està arrossegant
  function repinta(c) { if (c.p) return; c.p = true; requestAnimationFrame(function () { c.p = false; c.cb(); }); }
  function gira(c, dx, dy) { c.e.az += dx; c.e.el = Math.max(-1.5, Math.min(1.5, c.e.el + dy)); repinta(c); }
  document.addEventListener('pointerdown', function (ev) {
    var s = ev.target.closest && ev.target.closest('.c3-svg'); if (!s || ev.button > 0 || ev.target.closest('.c3-quiet')) return;
    var c = agafa(s); if (!c) return; ag = { c: c, x: ev.clientX, y: ev.clientY, id: ev.pointerId }; s.classList.add('c3-agafat'); ag.s = s;
    try { s.setPointerCapture(ev.pointerId); } catch (er) { }
  });
  document.addEventListener('pointermove', function (ev) { if (!ag || ev.pointerId !== ag.id) return; gira(ag.c, (ev.clientX - ag.x) * 0.011, (ev.clientY - ag.y) * 0.011); ag.x = ev.clientX; ag.y = ev.clientY; });
  ['pointerup', 'pointercancel'].forEach(function (t) { document.addEventListener(t, function () { if (ag) ag.s.classList.remove('c3-agafat'); ag = null; }); });
  document.addEventListener('keydown', function (ev) {
    var s = ev.target.closest && ev.target.closest('.c3-svg'), k = { ArrowLeft: [-0.12, 0], ArrowRight: [0.12, 0], ArrowUp: [0, -0.1], ArrowDown: [0, 0.1] }[ev.key]; if (!s || !k) return;
    var c = agafa(s); if (c) { ev.preventDefault(); ev.stopPropagation(); gira(c, k[0], k[1]); }
  }, true);
  document.addEventListener('input', function (ev) { var o = ev.target.closest && ev.target.closest('.c3-op'); if (o) o.closest('.c3-grup').style.setProperty('--c3-op', ev.target.value / 100); });
  document.addEventListener('click', function (ev) {
    var b = ev.target.closest && ev.target.closest('.c3-ini'); if (!b) return;
    b.closest('.c3-grup').querySelectorAll('.c3-svg').forEach(function (s) { var c = agafa(s); if (c) { c.e.az = c.ini[0]; c.e.el = c.ini[1]; repinta(c); } });
  });
  function inicia() {
    document.querySelectorAll('.c3[data-c3]').forEach(function (h) {
      var s = h.querySelector('.c3-svg'); if (!s) return; agafa(s);
      var g = h.closest('.c3-grup'); if (!g) { h.classList.add('c3-grup'); g = h; } eines(g);
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', inicia); else inicia();
})();
