/* Mini-apps dels apunts fixos de tests estadístics (IB AI HL, U14).
 *
 * Cada mini-app és un <div class="mini-app" data-app="…"> de la pàgina; aquí es
 * construeixen els controls i el gràfic (SVG propi, sense biblioteques). Les
 * eines comunes (Pla, lliscador, caixa…) són les de distribuciones.js de la U13.
 * Els textos s'escriuen en castellà i es tradueixen a TR; en anglès, punt decimal.
 */
(function () {
  'use strict';
  var NS = 'http://www.w3.org/2000/svg';
  var LANG = (document.documentElement.lang || 'es').slice(0, 2);
  var TR = {
    ca: {
      'una cola, μ < 500': 'una cua, μ < 500', 'dos colas, μ ≠ 500': 'dues cues, μ ≠ 500', 'una cola, μ > 500': 'una cua, μ > 500',
      'Hipótesis alternativa': 'Hipòtesi alternativa', 'Significación': 'Significació',
      'Bajo H₀: X̄ ~ N(500, 8²/n)': 'Sota H₀: X̄ ~ N(500, 8²/n)',
      'Se rechaza H₀': 'Es rebutja H₀', 'No se rechaza H₀': 'No es rebutja H₀',
      'Región crítica': 'Regió crítica', 'p-valor': 'p-valor',
      'Arrastra los puntos.': 'Arrossega els punts.',
      'Creciente (curva)': 'Creixent (corba)', 'Con un atípico': 'Amb un atípic', 'En U': 'En U', 'Al azar': "A l'atzar",
      'Filas': 'Files', 'Columnas': 'Columnes', 'Observadas': 'Observades', 'Esperadas': 'Esperades',
      'Hay esperadas menores que 5 (en rojo): combina filas o columnas antes del test.': "Hi ha esperades menors que 5 (en vermell): combina files o columnes abans del test.",
      'Escribe números enteros no negativos; cada fila y cada columna necesita algún dato.': 'Escriu nombres enters no negatius; cada fila i cada columna necessita alguna dada.',
      'Cola': 'Cua', 'izquierda': 'esquerra', 'derecha': 'dreta', 'dos colas': 'dues cues',
      'Nivel real': 'Nivell real', 'No hay región crítica con este nivel: n es demasiado pequeño.': 'No hi ha regió crítica amb aquest nivell: n és massa petit.',
      'p real': 'p real', 'P(error de tipo II)': "P(error de tipus II)", 'potencia': 'potència',
      'Bajo H₀ (gris; en rojo, la región crítica)': 'Sota H₀ (gris; en vermell, la regió crítica)',
      'Con el p real (en ámbar, no se rechaza H₀: error de tipo II)': 'Amb el p real (en ambre, no es rebutja H₀: error de tipus II)',
      'No se ha podido cargar la mini-app.': "No s'ha pogut carregar la mini-app."
    },
    en: {
      'una cola, μ < 500': 'one tail, μ < 500', 'dos colas, μ ≠ 500': 'two tails, μ ≠ 500', 'una cola, μ > 500': 'one tail, μ > 500',
      'Hipótesis alternativa': 'Alternative hypothesis', 'Significación': 'Significance level',
      'Bajo H₀: X̄ ~ N(500, 8²/n)': 'Under H₀: X̄ ~ N(500, 8²/n)',
      'Se rechaza H₀': 'Reject H₀', 'No se rechaza H₀': 'Do not reject H₀',
      'Región crítica': 'Critical region', 'p-valor': 'p-value',
      'Arrastra los puntos.': 'Drag the points.',
      'Creciente (curva)': 'Increasing (curve)', 'Con un atípico': 'With an outlier', 'En U': 'U-shaped', 'Al azar': 'Random',
      'Filas': 'Rows', 'Columnas': 'Columns', 'Observadas': 'Observed', 'Esperadas': 'Expected',
      'Hay esperadas menores que 5 (en rojo): combina filas o columnas antes del test.': 'Some expected frequencies are below 5 (in red): merge rows or columns before the test.',
      'Escribe números enteros no negativos; cada fila y cada columna necesita algún dato.': 'Enter non-negative whole numbers; every row and column needs some data.',
      'Cola': 'Tail', 'izquierda': 'left', 'derecha': 'right', 'dos colas': 'two-tailed',
      'Nivel real': 'Actual level', 'No hay región crítica con este nivel: n es demasiado pequeño.': 'There is no critical region at this level: n is too small.',
      'p real': 'true p', 'P(error de tipo II)': 'P(type II error)', 'potencia': 'power',
      'Bajo H₀ (gris; en rojo, la región crítica)': 'Under H₀ (grey; critical region in red)',
      'Con el p real (en ámbar, no se rechaza H₀: error de tipo II)': 'With the true p (amber: H₀ not rejected, type II error)',
      'No se ha podido cargar la mini-app.': 'The mini-app could not be loaded.'
    }
  };
  function T(s) { var d = TR[LANG]; return d && d[s] !== undefined ? d[s] : s; }
  function D(s) { return LANG === 'en' ? String(s).replace(',', '.') : s; }

  // ─── Nombres ─────────────────────────────────────────────────────────────
  function fmt(x, d) {
    if (!isFinite(x)) return x > 0 ? '∞' : '−∞';
    if (d === undefined) d = 4;
    var s = Number(x).toFixed(d);
    if (s.indexOf('.') >= 0) s = s.replace(/0+$/, '').replace(/\.$/, '');
    if (s === '-0') s = '0';
    return s.replace('-', '−').replace('.', LANG === 'en' ? '.' : ',');
  }
  // Accepta coma o punt decimal; buit → null.
  function num(v) {
    v = String(v || '').trim().replace(',', '.').replace('−', '-');
    if (v === '') return null;
    var n = Number(v);
    return isFinite(n) ? n : null;
  }
  function el(tag, attrs, html) {
    var e = document.createElement(tag);
    for (var k in attrs || {}) e.setAttribute(k, attrs[k]);
    if (html !== undefined) e.innerHTML = html;
    return e;
  }

  // ─── Probabilitat ────────────────────────────────────────────────────────
  // erf amb l'aproximació d'Abramowitz i Stegun 7.1.26 (error < 1,5·10⁻⁷).
  function erf(x) {
    var s = x < 0 ? -1 : 1; x = Math.abs(x);
    var t = 1 / (1 + 0.3275911 * x);
    var y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-x * x);
    return s * y;
  }
  function phi(z) { return 0.5 * (1 + erf(z / Math.SQRT2)); }
  function normCdf(x, mu, sd) { return x === Infinity ? 1 : x === -Infinity ? 0 : phi((x - mu) / sd); }
  function normPdf(x, mu, sd) { var z = (x - mu) / sd; return Math.exp(-0.5 * z * z) / (sd * Math.sqrt(2 * Math.PI)); }
  function invNorm(p, mu, sd) {
    var lo = -10, hi = 10;
    for (var i = 0; i < 80; i++) { var m = (lo + hi) / 2; if (phi(m) < p) lo = m; else hi = m; }
    return mu + sd * (lo + hi) / 2;
  }
  function lnFact(n) { var s = 0; for (var i = 2; i <= n; i++) s += Math.log(i); return s; }
  function binomPmf(n, p) {
    var out = [];
    for (var r = 0; r <= n; r++) {
      if (p === 0) out.push(r === 0 ? 1 : 0);
      else if (p === 1) out.push(r === n ? 1 : 0);
      else out.push(Math.exp(lnFact(n) - lnFact(r) - lnFact(n - r) + r * Math.log(p) + (n - r) * Math.log(1 - p)));
    }
    return out;
  }
  function poissonPmf(m, rmax) {
    var out = [Math.exp(-m)];
    for (var r = 1; r <= rmax; r++) out.push(out[r - 1] * m / r);
    return out;
  }
  function randNorm() { // Box-Muller
    var u = 0, v = 0;
    while (u === 0) u = Math.random();
    while (v === 0) v = Math.random();
    return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v);
  }

  // ─── Gràfics ─────────────────────────────────────────────────────────────
  // Un pla amb escales lineals. W×H en unitats del viewBox; l'SVG s'estira.
  function Pla(svg, o) {
    // L'amplada del viewBox segueix la real: al mòbil el text no es fa minúscul.
    var real = svg.getBoundingClientRect().width || 600;
    var W = Math.max(300, Math.min(o.W || 600, real)), H = Math.round(Math.min(o.H || 250, Math.max(190, W * 0.6))), pl = 42, pr = 12, pt = 12, pb = 30;
    svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
    svg.innerHTML = '';
    var sx = function (x) { return pl + (x - o.x0) / (o.x1 - o.x0) * (W - pl - pr); };
    var sy = function (y) { return H - pb - (y - o.y0) / (o.y1 - o.y0) * (H - pt - pb); };
    function add(tag, a) { var e = document.createElementNS(NS, tag); for (var k in a) e.setAttribute(k, a[k]); svg.appendChild(e); return e; }
    function text(x, y, t, cls, anchor) { var e = add('text', { x: x, y: y, 'class': cls || 'ch-txt', 'text-anchor': anchor || 'middle' }); e.textContent = t; return e; }
    return {
      sx: sx, sy: sy, add: add, text: text,
      eixos: function (xt, yt, ydec) {
        add('line', { x1: pl, x2: W - pr, y1: sy(o.y0), y2: sy(o.y0), 'class': 'ch-eix' });
        (xt || []).forEach(function (x) { text(sx(x), H - pb + 16, fmt(x, 2)); });
        (yt || []).forEach(function (y) {
          add('line', { x1: pl, x2: W - pr, y1: sy(y), y2: sy(y), 'class': 'ch-guia' });
          text(pl - 6, sy(y) + 4, fmt(y, ydec === undefined ? 2 : ydec), 'ch-txt', 'end');
        });
      },
      barres: function (xs, ys, on, amp) {
        var w = Math.max(1.5, (sx(1) - sx(0)) * (amp || 0.7));
        xs.forEach(function (x, i) {
          var y = Math.max(0, ys[i]);
          add('rect', { x: sx(x) - w / 2, y: sy(y), width: w, height: Math.max(0, sy(o.y0) - sy(y)), 'class': 'ch-barra' + (on && on(x, i) ? ' on' : '') });
        });
      },
      corba: function (f, a, b, cls) {
        var d = '', N = 220;
        for (var i = 0; i <= N; i++) { var x = a + (b - a) * i / N; d += (i ? 'L' : 'M') + sx(x).toFixed(1) + ' ' + sy(f(x)).toFixed(1); }
        return add('path', { d: d, 'class': cls || 'ch-corba' });
      },
      area: function (f, a, b, cls) {
        if (!(b > a)) return;
        var d = 'M' + sx(a).toFixed(1) + ' ' + sy(0).toFixed(1), N = 160;
        for (var i = 0; i <= N; i++) { var x = a + (b - a) * i / N; d += 'L' + sx(x).toFixed(1) + ' ' + sy(f(x)).toFixed(1); }
        d += 'L' + sx(b).toFixed(1) + ' ' + sy(0).toFixed(1) + 'Z';
        return add('path', { d: d, 'class': cls || 'ch-area' });
      }
    };
  }
  function ticks(a, b, n) {
    var pas = (b - a) / (n || 6), p10 = Math.pow(10, Math.floor(Math.log10(pas))), m = pas / p10;
    pas = (m < 1.5 ? 1 : m < 3.5 ? 2 : m < 7.5 ? 5 : 10) * p10;
    var out = [];
    for (var x = Math.ceil(a / pas) * pas; x <= b + 1e-9; x += pas) out.push(Math.round(x * 1e6) / 1e6);
    return out;
  }
  function sencers(a, b) { // marques enteres sense atapeir
    var pas = Math.max(1, Math.ceil((b - a) / 12)), out = [];
    for (var x = a; x <= b; x += pas) out.push(x);
    return out;
  }

  // ─── Controls ────────────────────────────────────────────────────────────
  function lliscador(cont, etiqueta, min, max, pas, val, dec) {
    var lab = el('label', { 'class': 'ma-ctl' });
    var s = el('span', { 'class': 'ma-lab' }, etiqueta + ' = <b></b>');
    var r = el('input', { type: 'range', min: min, max: max, step: pas, value: val });
    lab.appendChild(s); lab.appendChild(r); cont.appendChild(lab);
    var b = s.querySelector('b');
    var pinta = function () { b.textContent = fmt(Number(r.value), dec === undefined ? 2 : dec); };
    r.addEventListener('input', pinta); pinta();
    return { el: r, get v() { return Number(r.value); } };
  }
  function caixa(cont, etiqueta, val, amplada) {
    var lab = el('label', { 'class': 'ma-ctl ma-num' });
    lab.appendChild(el('span', { 'class': 'ma-lab' }, etiqueta));
    var i = el('input', { type: 'text', inputmode: 'decimal', value: val, size: amplada || 5 });
    lab.appendChild(i); cont.appendChild(lab);
    return { el: i, get v() { return num(i.value); } };
  }
  function esquelet(arrel) {
    var ctl = el('div', { 'class': 'ma-ctls' });
    var svg = document.createElementNS(NS, 'svg');
    svg.setAttribute('class', 'ma-svg'); svg.setAttribute('role', 'img');
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' });
    arrel.appendChild(ctl); arrel.appendChild(svg); arrel.appendChild(out);
    return { ctl: ctl, svg: svg, out: out };
  }
  function enllaca(ctrls, f) { ctrls.forEach(function (c) { c.el.addEventListener('input', f); }); f(); }


  // ─── χ² i gamma incompleta ───────────────────────────────────────────────
  function lnGamma(z) { // Lanczos (g = 7)
    var c = [0.99999999999980993, 676.5203681218851, -1259.1392167224028, 771.32342877765313, -176.61502916214059,
      12.507343278686905, -0.13857109526572012, 9.9843695780195716e-6, 1.5056327351493116e-7];
    if (z < 0.5) return Math.log(Math.PI / Math.sin(Math.PI * z)) - lnGamma(1 - z);
    z -= 1; var x = c[0]; for (var i = 1; i < 9; i++) x += c[i] / (z + i);
    var t = z + 7.5; return 0.5 * Math.log(2 * Math.PI) + (z + 0.5) * Math.log(t) - t + Math.log(x);
  }
  function gammaP(a, x) { // gamma incompleta inferior regularitzada
    if (x <= 0) return 0;
    if (x < a + 1) {
      var s = 1 / a, t = s; for (var n = 1; n < 500; n++) { t *= x / (a + n); s += t; if (Math.abs(t) < s * 1e-15) break; }
      return s * Math.exp(-x + a * Math.log(x) - lnGamma(a));
    }
    var b = x + 1 - a, c = 1e300, d = 1 / b, h = d; // fracció contínua de Lentz
    for (var i = 1; i < 500; i++) {
      var an = -i * (i - a); b += 2; d = an * d + b; if (Math.abs(d) < 1e-300) d = 1e-300;
      c = b + an / c; if (Math.abs(c) < 1e-300) c = 1e-300; d = 1 / d; var del = d * c; h *= del; if (Math.abs(del - 1) < 1e-15) break;
    }
    return 1 - Math.exp(-x + a * Math.log(x) - lnGamma(a)) * h;
  }
  function chiCdf(x, k) { return gammaP(k / 2, x / 2); }
  function chiPdf(x, k) { return x <= 0 ? 0 : Math.exp((k / 2 - 1) * Math.log(x) - x / 2 - (k / 2) * Math.log(2) - lnGamma(k / 2)); }
  function chiInv(p, k) { var lo = 0, hi = 200; for (var i = 0; i < 100; i++) { var m = (lo + hi) / 2; if (chiCdf(m, k) < p) lo = m; else hi = m; } return (lo + hi) / 2; }
  function pval(p) { return p < 1e-4 ? fmt(p * Math.pow(10, -Math.floor(Math.log10(p))), 2) + '·10<sup>' + Math.floor(Math.log10(p)) + '</sup>' : fmt(p, 4); }
  function selector(cont, etiqueta, opcions, val) {
    var lab = el('label', { 'class': 'ma-ctl ma-num' });
    lab.appendChild(el('span', { 'class': 'ma-lab' }, etiqueta));
    var s = el('select', {}, opcions.map(function (o) { return '<option value="' + o[0] + '"' + (String(o[0]) === String(val) ? ' selected' : '') + '>' + o[1] + '</option>'; }).join(''));
    lab.appendChild(s); cont.appendChild(lab);
    return { el: s, get v() { return s.value; } };
  }
  function decisio(rebutja) { return '<b class="' + (rebutja ? 'ma-mal' : 'ma-bien') + '">' + T(rebutja ? 'Se rechaza H₀' : 'No se rechaza H₀') + '</b>'; }
  var ALFES = [['0.01', '1 %'], ['0.05', '5 %'], ['0.1', '10 %']];

  var APPS = {};

  // 1. El p-valor d'un test z: H₀ μ = 500, σ = 8 coneguda.
  APPS.pvalor = function (arrel) {
    var e = esquelet(arrel);
    var xb = lliscador(e.ctl, 'x̄', 490, 510, 0.1, 497.5, 1), n = lliscador(e.ctl, 'n', 4, 100, 1, 36, 0);
    var h1 = selector(e.ctl, T('Hipótesis alternativa'), [['<', T('una cola, μ < 500')], ['!=', T('dos colas, μ ≠ 500')], ['>', T('una cola, μ > 500')]], '<');
    var al = selector(e.ctl, T('Significación'), ALFES, '0.05');
    enllaca([xb, n, h1, al], function () {
      var X = xb.v, N = n.v, S = 8 / Math.sqrt(N), A = Number(al.v), M = 500, z = (X - M) / S, f = function (x) { return normPdf(x, M, S); };
      var cua = h1.v, p = cua === '<' ? phi(z) : cua === '>' ? 1 - phi(z) : 2 * (1 - phi(Math.abs(z)));
      var x0 = 488, x1 = 512, pl = Pla(e.svg, { x0: x0, x1: x1, y0: 0, y1: f(M) * 1.12 });
      pl.eixos([488, 492, 496, 500, 504, 508, 512], []);
      if (cua === '<' || cua === '!=') { var t1 = cua === '<' ? X : M - Math.abs(X - M); pl.area(f, x0, Math.min(t1, x1)); }
      if (cua === '>' || cua === '!=') { var t2 = cua === '>' ? X : M + Math.abs(X - M); pl.area(f, Math.max(t2, x0), x1); }
      pl.corba(f, x0, x1);
      var cr = [], a1 = cua === '!=' ? A / 2 : A;
      if (cua !== '>') cr.push(invNorm(a1, M, S));
      if (cua !== '<') cr.push(invNorm(1 - a1, M, S));
      cr.forEach(function (c) { if (c > x0 && c < x1) pl.add('line', { x1: pl.sx(c), x2: pl.sx(c), y1: pl.sy(0), y2: pl.sy(f(M) * 1.1), 'class': 'ch-crit' }); });
      if (X >= x0 && X <= x1) pl.add('line', { x1: pl.sx(X), x2: pl.sx(X), y1: pl.sy(0), y2: pl.sy(f(M) * 1.1), 'class': 'ch-mitjana' });
      var rc = cua === '<' ? 'x̄ < ' + fmt(cr[0], 2) : cua === '>' ? 'x̄ > ' + fmt(cr[0], 2) : 'x̄ < ' + fmt(cr[0], 2) + ' ' + (LANG === 'en' ? 'or' : 'o') + ' x̄ > ' + fmt(cr[1], 2);
      e.out.innerHTML = T('Bajo H₀: X̄ ~ N(500, 8²/n)') + ' = N(500, ' + fmt(S, 3) + '²) &nbsp;·&nbsp; z = ' + fmt(z, 3)
        + '<br>' + T('p-valor') + ' = <b>' + fmt(p, 4) + '</b> ' + (p < A ? '&lt;' : '≥') + ' ' + fmt(A, 2) + ' → ' + decisio(p < A)
        + '<br>' + T('Región crítica') + ': ' + rc;
    });
  };

  // 2. Spearman i Pearson amb punts que s'arrosseguen.
  function rangs(v) {
    var o = v.map(function (x, i) { return [x, i]; }).sort(function (a, b) { return a[0] - b[0]; }), r = new Array(v.length);
    for (var i = 0; i < o.length;) { var j = i; while (j + 1 < o.length && o[j + 1][0] === o[i][0]) j++; for (var k = i; k <= j; k++) r[o[k][1]] = (i + j) / 2 + 1; i = j + 1; }
    return r;
  }
  function pearson(x, y) {
    var n = x.length, mx = 0, my = 0; for (var i = 0; i < n; i++) { mx += x[i] / n; my += y[i] / n; }
    var sxy = 0, sxx = 0, syy = 0; for (i = 0; i < n; i++) { sxy += (x[i] - mx) * (y[i] - my); sxx += (x[i] - mx) * (x[i] - mx); syy += (y[i] - my) * (y[i] - my); }
    return sxx && syy ? sxy / Math.sqrt(sxx * syy) : NaN;
  }
  APPS.spearman = function (arrel) {
    var e = esquelet(arrel);
    var P = [];
    var models = {
      corba: function () { return [1, 2, 3, 4, 5, 6, 7, 8].map(function (x) { return [x, 0.6 + 0.012 * Math.pow(2.3, x)]; }); },
      atipic: function () { return [1, 2, 3, 4, 5, 6, 7, 8].map(function (x) { return [x, x < 8 ? 1 + x : 0.8]; }); },
      u: function () { return [1, 2, 3, 4, 5, 6, 7, 8].map(function (x) { return [x, 1 + 0.45 * (x - 4.5) * (x - 4.5)]; }); },
      atzar: function () { return [1, 2, 3, 4, 5, 6, 7, 8].map(function (x) { return [0.5 + Math.random() * 9, 0.5 + Math.random() * 9]; }); }
    };
    [['corba', 'Creciente (curva)'], ['atipic', 'Con un atípico'], ['u', 'En U'], ['atzar', 'Al azar']].forEach(function (m) {
      var b = el('button', { type: 'button', 'class': 'btn btn-secondary ma-btn' }, T(m[1]));
      b.addEventListener('click', function () { P = models[m[0]](); pinta(); }); e.ctl.appendChild(b);
    });
    e.ctl.appendChild(el('span', { 'class': 'ma-lab' }, T('Arrastra los puntos.')));
    var pl, arrossega = -1;
    function pinta() {
      pl = Pla(e.svg, { x0: 0, x1: 10, y0: 0, y1: 10, H: 300 });
      pl.eixos([0, 2, 4, 6, 8, 10], [2, 4, 6, 8, 10], 0);
      P.forEach(function (q, i) {
        var c = pl.add('circle', { cx: pl.sx(q[0]), cy: pl.sy(q[1]), r: 7, 'class': 'ch-punt ma-drag', 'data-i': i });
        c.style.cursor = 'grab';
      });
      var x = P.map(function (q) { return q[0]; }), y = P.map(function (q) { return q[1]; });
      var r = pearson(x, y), rs = pearson(rangs(x), rangs(y));
      e.out.innerHTML = 'r = <b>' + (isFinite(r) ? fmt(r, 3) : '—') + '</b> &nbsp;·&nbsp; r<sub>s</sub> = <b>' + (isFinite(rs) ? fmt(rs, 3) : '—') + '</b>';
    }
    function punt(ev) {
      var m = e.svg.getScreenCTM(); if (!m) return null;
      var p = e.svg.createSVGPoint(); p.x = ev.clientX; p.y = ev.clientY; p = p.matrixTransform(m.inverse());
      var vb = e.svg.viewBox.baseVal, W = vb.width, H = vb.height;
      var x = (p.x - 42) / (W - 54) * 10, y = (H - 30 - p.y) / (H - 42) * 10;
      return [Math.max(0, Math.min(10, x)), Math.max(0, Math.min(10, y))];
    }
    e.svg.style.touchAction = 'none';
    e.svg.addEventListener('pointerdown', function (ev) {
      var i = ev.target.getAttribute && ev.target.getAttribute('data-i'); if (i === null || i === undefined) return;
      arrossega = Number(i); e.svg.setPointerCapture(ev.pointerId); ev.preventDefault();
    });
    e.svg.addEventListener('pointermove', function (ev) { if (arrossega < 0) return; var q = punt(ev); if (q) { P[arrossega] = q; pinta(); } });
    ['pointerup', 'pointercancel'].forEach(function (t) { e.svg.addEventListener(t, function () { arrossega = -1; }); });
    P = models.corba(); pinta();
  };

  // 3. χ² d'independència amb una taula que s'escriu.
  APPS.chi2 = function (arrel) {
    var e = esquelet(arrel);
    var nf = selector(e.ctl, T('Filas'), [[2, '2'], [3, '3']], 2), nc = selector(e.ctl, T('Columnas'), [[2, '2'], [3, '3'], [4, '4']], 3);
    var caixes = el('div', { style: 'display:flex;flex-wrap:wrap;gap:0.5rem 2.5rem;align-items:flex-start' }); arrel.insertBefore(caixes, e.svg);
    var fo = el('figure', { style: 'margin:0' }), fe = el('figure', { style: 'margin:0' }); caixes.appendChild(fo); caixes.appendChild(fe);
    var ini = [[30, 20, 10, 15], [20, 25, 25, 15], [10, 15, 30, 15]], inp = [];
    function taula() {
      var F = Number(nf.v), C = Number(nc.v), vells = inp.map(function (r) { return r.map(function (i) { return i.value; }); });
      inp = []; var t = el('table', { 'class': 'ma-taula' });
      for (var i = 0; i < F; i++) {
        var tr = el('tr'); inp.push([]);
        for (var j = 0; j < C; j++) {
          var v = vells[i] && vells[i][j] !== undefined ? vells[i][j] : ini[i][j];
          var c = el('input', { type: 'text', inputmode: 'numeric', value: v, size: 3 }); c.addEventListener('input', calcula);
          var td = el('td'); td.appendChild(c); tr.appendChild(td); inp[i].push(c);
        }
        t.appendChild(tr);
      }
      fo.innerHTML = ''; fo.appendChild(t); fo.appendChild(el('figcaption', { style: 'font-size:0.82rem;color:var(--text-faint)' }, T('Observadas')));
      calcula();
    }
    function calcula() {
      var F = inp.length, C = inp[0].length, O = inp.map(function (r) { return r.map(function (i) { return num(i.value); }); });
      var ok = O.every(function (r) { return r.every(function (x) { return x !== null && x >= 0 && Math.round(x) === x; }); });
      var fr = O.map(function (r) { return r.reduce(function (a, b) { return a + (b || 0); }, 0); });
      var cc = []; for (var j = 0; j < C; j++) { cc.push(0); for (var i = 0; i < F; i++) cc[j] += O[i][j] || 0; }
      var N = fr.reduce(function (a, b) { return a + b; }, 0);
      if (!ok || fr.some(function (x) { return x === 0; }) || cc.some(function (x) { return x === 0; })) {
        fe.innerHTML = ''; e.svg.innerHTML = ''; e.out.innerHTML = '<span class="ma-mal">' + T('Escribe números enteros no negativos; cada fila y cada columna necesita algún dato.') + '</span>'; return;
      }
      var X = 0, petit = false, h = '<table class="ma-taula">';
      for (i = 0; i < F; i++) {
        h += '<tr>';
        for (j = 0; j < C; j++) { var E = fr[i] * cc[j] / N; X += (O[i][j] - E) * (O[i][j] - E) / E; if (E < 5) petit = true; h += '<td style="text-align:center;min-width:3.4rem"' + (E < 5 ? ' class="ma-mal"' : '') + '>' + fmt(E, 2) + '</td>'; }
        h += '</tr>';
      }
      fe.innerHTML = h + '</table><figcaption style="font-size:0.82rem;color:var(--text-faint)">' + T('Esperadas') + '</figcaption>';
      var k = (F - 1) * (C - 1), p = 1 - chiCdf(X, k), c5 = chiInv(0.95, k), x1 = Math.max(c5 * 1.6, X * 1.15, 8);
      var f = function (x) { return chiPdf(x, k); }, ymax = 0;
      for (var s = 0.05; s < x1; s += x1 / 200) ymax = Math.max(ymax, f(s));
      ymax = Math.min(ymax, 0.6);
      var pl = Pla(e.svg, { x0: 0, x1: x1, y0: 0, y1: ymax * 1.15, H: 210 });
      pl.eixos(ticks(0, x1, 6), []);
      pl.area(function (x) { return Math.min(f(x), ymax * 1.15); }, Math.min(X, x1), x1);
      pl.corba(function (x) { return Math.min(f(x), ymax * 1.15); }, 0.02, x1);
      pl.add('line', { x1: pl.sx(c5), x2: pl.sx(c5), y1: pl.sy(0), y2: pl.sy(ymax * 1.1), 'class': 'ch-crit' });
      if (X <= x1) pl.add('line', { x1: pl.sx(X), x2: pl.sx(X), y1: pl.sy(0), y2: pl.sy(ymax * 1.1), 'class': 'ch-mitjana' });
      e.out.innerHTML = 'χ²<sub>calc</sub> = <b>' + fmt(X, 3) + '</b> &nbsp;·&nbsp; ν = (' + F + ' − 1)(' + C + ' − 1) = ' + k + ' &nbsp;·&nbsp; ' + T('p-valor') + ' = <b>' + pval(p) + '</b>'
        + '<br>' + (LANG === 'en' ? 'Critical value at 5 %' : LANG === 'ca' ? 'Valor crític al 5 %' : 'Valor crítico al 5 %') + ' = ' + fmt(c5, 3) + ' → ' + decisio(p < 0.05)
        + (petit ? '<br><span class="ma-mal">' + T('Hay esperadas menores que 5 (en rojo): combina filas o columnas antes del test.') + '</span>' : '');
    }
    nf.el.addEventListener('change', taula); nc.el.addEventListener('change', taula); taula();
  };

  // 4 i 5. Regió crítica d'un test binomial (i, si cal, l'error de tipus II).
  function regio(N, p0, A, cua) {
    var P = binomPmf(N, p0), F = [], s = 0; P.forEach(function (q) { s += q; F.push(s); });
    var cdf = function (k) { return k < 0 ? 0 : k >= N ? 1 : F[k]; };
    var a = cua === 'dos' ? A / 2 : A, lo = -1, hi = N + 1;
    if (cua !== 'dreta') { while (lo + 1 <= N && cdf(lo + 1) <= a) lo++; }
    if (cua !== 'esq') { while (hi - 1 >= 0 && 1 - cdf(hi - 2) <= a) hi--; }
    var nivell = (lo >= 0 ? cdf(lo) : 0) + (hi <= N ? 1 - cdf(hi - 1) : 0);
    return { P: P, lo: lo, hi: hi, nivell: nivell, dins: function (x) { return x <= lo || x >= hi; } };
  }
  function textRegio(R, N) {
    var t = [];
    if (R.lo >= 0) t.push('X ≤ ' + R.lo);
    if (R.hi <= N) t.push('X ≥ ' + R.hi);
    return t.join(LANG === 'en' ? ' or ' : ' o ');
  }
  function appRegio(arrel, ambII) {
    var e = esquelet(arrel);
    var n = lliscador(e.ctl, 'n', 5, 100, 1, 20, 0), p0 = lliscador(e.ctl, 'p₀', 0.05, 0.95, 0.01, 0.3, 2);
    var al = selector(e.ctl, T('Significación'), ALFES, '0.05');
    var cua = selector(e.ctl, T('Cola'), [['esq', T('izquierda')], ['dreta', T('derecha')], ['dos', T('dos colas')]], 'dreta');
    var pr, svg2, cap1, cap2;
    if (ambII) {
      pr = lliscador(e.ctl, T('p real'), 0.01, 0.99, 0.01, 0.45, 2);
      cap1 = el('p', { 'class': 'ma-lab', style: 'margin:0.3rem 0 0;font-size:0.82rem' }, T('Bajo H₀ (gris; en rojo, la región crítica)'));
      arrel.insertBefore(cap1, e.svg);
      svg2 = document.createElementNS(NS, 'svg'); svg2.setAttribute('class', 'ma-svg'); svg2.setAttribute('role', 'img');
      cap2 = el('p', { 'class': 'ma-lab', style: 'margin:0.3rem 0 0;font-size:0.82rem' }, T('Con el p real (en ámbar, no se rechaza H₀: error de tipo II)'));
      arrel.insertBefore(cap2, e.out); arrel.insertBefore(svg2, e.out);
    }
    function barres(svg, P, N, classe) {
      var ymax = Math.max(0.05, Math.max.apply(null, P) * 1.15), pl = Pla(svg, { x0: -0.7, x1: N + 0.7, y0: 0, y1: ymax, H: ambII ? 200 : 250 });
      pl.eixos(sencers(0, N), ticks(0, ymax, 3));
      var w = Math.max(1.5, (pl.sx(1) - pl.sx(0)) * 0.7);
      P.forEach(function (q, x) {
        var c = classe(x);
        pl.add('rect', { x: pl.sx(x) - w / 2, y: pl.sy(q), width: w, height: Math.max(0, pl.sy(0) - pl.sy(q)), 'class': 'ch-barra' + (c ? ' ' + c : '') });
      });
    }
    var ctrls = [n, p0, al, cua]; if (ambII) ctrls.push(pr);
    enllaca(ctrls, function () {
      var N = n.v, R = regio(N, p0.v, Number(al.v), cua.v);
      barres(e.svg, R.P, N, function (x) { return R.dins(x) ? 'rc' : ''; });
      var hi = R.lo < 0 && R.hi > N;
      var o = 'H₀: p = ' + fmt(p0.v, 2) + ' &nbsp;·&nbsp; X ~ B(' + N + ', ' + fmt(p0.v, 2) + ')<br>';
      o += hi ? '<span class="ma-mal">' + T('No hay región crítica con este nivel: n es demasiado pequeño.') + '</span>'
        : T('Región crítica') + ': <b>' + textRegio(R, N) + '</b> &nbsp;·&nbsp; ' + T('Nivel real') + ' = P(' + (LANG === 'en' ? 'type I' : LANG === 'ca' ? 'tipus I' : 'tipo I') + ') = <b>' + fmt(R.nivell, 4) + '</b>';
      if (ambII) {
        var Q = binomPmf(N, pr.v), b = 0; Q.forEach(function (q, x) { if (!R.dins(x)) b += q; });
        barres(svg2, Q, N, function (x) { return R.dins(x) ? '' : 'ii'; });
        o += '<br>' + T('P(error de tipo II)') + ' = P(' + (LANG === 'en' ? 'not in the critical region' : LANG === 'ca' ? 'fora de la regió crítica' : 'fuera de la región crítica') + ' | p = ' + fmt(pr.v, 2) + ') = <b>' + fmt(b, 4) + '</b> &nbsp;·&nbsp; ' + T('potencia') + ' = ' + fmt(1 - b, 4);
      }
      e.out.innerHTML = o;
    });
  }
  APPS.region = function (arrel) { appRegio(arrel, false); };
  APPS.region2 = function (arrel) { appRegio(arrel, true); };

  // Colors propis d'aquestes mini-apps (la resta, a la pàgina).
  var css = el('style', {}, '.ch-barra.rc{fill:#dc2626;opacity:.75}.ch-barra.ii{fill:#d97706;opacity:.8}.ch-crit{stroke:#dc2626;stroke-width:1.5;stroke-dasharray:5 3}.ma-drag:hover{opacity:.8}');
  document.head.appendChild(css);

  function arrenca() {
    document.querySelectorAll('.mini-app[data-app]').forEach(function (a) {
      var f = APPS[a.dataset.app];
      if (f) { try { f(a); } catch (err) { a.textContent = T('No se ha podido cargar la mini-app.'); if (window.console) console.error(err); } }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', arrenca); else arrenca();
})();
