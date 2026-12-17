/* Mini-apps dels apunts fixos de distribucions de probabilitat (IB AI HL, U13).
 *
 * Cada mini-app és un <div class="mini-app" data-app="…"> de la pàgina; aquí es
 * construeixen els controls i el gràfic (SVG propi, sense biblioteques). Els
 * colors surten de les variables de apunts.css i style.css, així el mode fosc
 * funciona sol. Els nombres es mostren amb coma decimal, com als apunts
 * (punt en anglès).
 */
(function () {
  'use strict';
  var NS = 'http://www.w3.org/2000/svg';

  // ─── Idioma ──────────────────────────────────────────────────────────────
  // Els textos s'escriuen en castellà; en català i anglès es tradueixen aquí.
  // En anglès la coma decimal passa a ser un punt.
  var LANG = (document.documentElement.lang || 'es').slice(0, 2);
  var TR = {
   "ca": {
    "Nivel de confianza": "Nivell de confiança",
    "Otras 50 muestras": "Unes altres 50 mostres",
    " de ": " de ",
    " intervalos contienen μ = 50 (se espera el ": " intervals contenen μ = 50 (s'espera el ",
    "<br>Cada intervalo es x̄ ± z·σ/√n, con z = ": "<br>Cada interval és x̄ ± z·σ/√n, amb z = ",
    ": su ancho es ": ": la seva amplada és ",
    ". Sube el nivel y se ensanchan; sube n y se estrechan.": ". Puja el nivell i s'eixamplen; puja n i s'estrenyen.",
    "Distribución de probabilidad $P(X=x)$": "Distribució de probabilitat $P(X=x)$",
    "Función de distribución $F(x)=P(X\\le x)$": "Funció de distribució $F(x)=P(X\\le x)$",
    "Escribe algún valor de x con su probabilidad.": "Escriu algun valor de x amb la seva probabilitat.",
    "Cada probabilidad debe estar entre 0 y 1. ": "Cada probabilitat ha d'estar entre 0 i 1. ",
    "Las probabilidades suman ": "Les probabilitats sumen ",
    ", no 1: no es una distribución de probabilidad.</span>": ", no 1: no és una distribució de probabilitat.</span>",
    "<span class=\"ma-bien\">Las probabilidades suman 1.</span>": "<span class=\"ma-bien\">Les probabilitats sumen 1.</span>",
    ") = área sombreada = ": ") = àrea ombrejada = ",
    " &nbsp;← un solo punto no tiene área: P(X = a) = 0": " &nbsp;← un sol punt no té àrea: P(X = a) = 0",
    "desde": "des de",
    "hasta": "fins a",
    "Escribe μ y un σ positivo.": "Escriu μ i una σ positiva.",
    "</b><br>Tipificando: P(": "</b><br>Tipificant: P(",
    "), con Z = (X − μ)/σ ~ N(0, 1)": "), amb Z = (X − μ)/σ ~ N(0, 1)",
    "→ escribe una probabilidad entre 0 y 1": "→ escriu una probabilitat entre 0 i 1",
    "Simular de nuevo": "Torna a simular",
    " (teórica ": " (teòrica ",
    "<br>Las dos tienen media ": "<br>Totes dues tenen mitjana ",
    ", pero la suma de ": ", però la suma de ",
    " variables independientes varía menos: los errores se compensan.": " variables independents varia menys: els errors es compensen.",
    "Población": "Població",
    "Otras 2000 muestras": "Unes altres 2000 mostres",
    "Población: μ = ": "Població: μ = ",
    " &nbsp;·&nbsp; Medias de ": " &nbsp;·&nbsp; Mitjanes de ",
    " muestras de tamaño n = ": " mostres de mida n = ",
    "<br>La curva es N(μ, σ²/n): la media de X̄ es ": "<br>La corba és N(μ, σ²/n): la mitjana de X̄ és ",
    " y su desviación típica σ/√n = ": " i la seva desviació típica σ/√n = ",
    "<br>Con esta población tan asimétrica hace falta n grande para que las barras se ajusten a la curva.": "<br>Amb aquesta població tan asimètrica cal una n gran perquè les barres s'ajustin a la corba.",
    "No se ha podido cargar la mini-app.": "No s'ha pogut carregar la mini-app.",
    "Un dado (uniforme discreta)": "Un dau (uniforme discreta)",
    "Tiempos de espera (muy asimétrica)": "Temps d'espera (molt asimètrica)",
    "Poisson con m = 1": "Poisson amb m = 1"
   },
   "en": {
    "Nivel de confianza": "Confidence level",
    "Otras 50 muestras": "Another 50 samples",
    " de ": " of ",
    " intervalos contienen μ = 50 (se espera el ": " intervals contain μ = 50 (expected: ",
    "<br>Cada intervalo es x̄ ± z·σ/√n, con z = ": "<br>Each interval is x̄ ± z·σ/√n, with z = ",
    ": su ancho es ": ": its width is ",
    ". Sube el nivel y se ensanchan; sube n y se estrechan.": ". Raise the level and they get wider; raise n and they get narrower.",
    "Distribución de probabilidad $P(X=x)$": "Probability distribution $P(X=x)$",
    "Función de distribución $F(x)=P(X\\le x)$": "Cumulative distribution function $F(x)=P(X\\le x)$",
    "Escribe algún valor de x con su probabilidad.": "Enter some values of x with their probabilities.",
    "Cada probabilidad debe estar entre 0 y 1. ": "Each probability must be between 0 and 1. ",
    "Las probabilidades suman ": "The probabilities add up to ",
    ", no 1: no es una distribución de probabilidad.</span>": ", not 1: this is not a probability distribution.</span>",
    "<span class=\"ma-bien\">Las probabilidades suman 1.</span>": "<span class=\"ma-bien\">The probabilities add up to 1.</span>",
    ") = área sombreada = ": ") = shaded area = ",
    " &nbsp;← un solo punto no tiene área: P(X = a) = 0": " &nbsp;← a single point has no area: P(X = a) = 0",
    "desde": "from",
    "hasta": "to",
    "Inversa: P(X < k) =": "Inverse: P(X < k) =",
    "Escribe μ y un σ positivo.": "Enter μ and a positive σ.",
    "</b><br>Tipificando: P(": "</b><br>Standardising: P(",
    "), con Z = (X − μ)/σ ~ N(0, 1)": "), where Z = (X − μ)/σ ~ N(0, 1)",
    "→ escribe una probabilidad entre 0 y 1": "→ enter a probability between 0 and 1",
    "Simular de nuevo": "Simulate again",
    "X: σ simulada ": "X: simulated σ ",
    "</sub>: σ simulada ": "</sub>: simulated σ ",
    " (teórica ": " (theoretical ",
    "<br>Las dos tienen media ": "<br>Both have mean ",
    ", pero la suma de ": ", but the sum of ",
    " variables independientes varía menos: los errores se compensan.": " independent variables varies less: the errors partly cancel out.",
    "Población": "Population",
    "Otras 2000 muestras": "Another 2000 samples",
    "Población: μ = ": "Population: μ = ",
    " &nbsp;·&nbsp; Medias de ": " &nbsp;·&nbsp; Means of ",
    " muestras de tamaño n = ": " samples of size n = ",
    "<br>La curva es N(μ, σ²/n): la media de X̄ es ": "<br>The curve is N(μ, σ²/n): the mean of X̄ is ",
    " y su desviación típica σ/√n = ": " and its standard deviation σ/√n = ",
    "<br>Con esta población tan asimétrica hace falta n grande para que las barras se ajusten a la curva.": "<br>With such a skewed population you need a large n for the bars to fit the curve.",
    "No se ha podido cargar la mini-app.": "The mini-app could not be loaded.",
    "Un dado (uniforme discreta)": "A die (discrete uniform)",
    "Tiempos de espera (muy asimétrica)": "Waiting times (very skewed)",
    "En forma de U": "U-shaped",
    "Poisson con m = 1": "Poisson with m = 1"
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
    var d = dec === undefined ? 2 : dec;
    var pinta = function () { b.textContent = fmt(Number(r.value), d); };
    // L'etiqueta té sempre l'amplada del valor més llarg: si canviés mentre s'arrossega, el
    // lliscador es mouria sota el cursor i el valor saltaria endavant i enrere.
    s.style.display = 'inline-block';
    var mx = 0;
    [min, max, val, Number(min) + Number(pas), Number(max) - Number(pas)].forEach(function (m) { b.textContent = fmt(Number(m), d); mx = Math.max(mx, s.getBoundingClientRect().width); });
    s.style.minWidth = mx ? Math.ceil(mx + 2) + 'px' : (String(etiqueta).replace(/<[^>]*>/g, '').length + 9) + 'ch';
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

  var APPS = {};

  // 1. Fes la teva distribució discreta: P(X = x), F(x), E(X), Var(X).
  APPS.taula = function (arrel) {
    var ini = [[0, D('0,1')], [1, D('0,3')], [2, D('0,4')], [3, D('0,2')], ['', ''], ['', '']];
    var t = el('table', { 'class': 'ma-taula' });
    var fx = el('tr', {}, '<th>$x$</th>'), fp = el('tr', {}, '<th>$P(X=x)$</th>');
    var ix = [], ip = [];
    ini.forEach(function (c) {
      var a = el('input', { type: 'text', inputmode: 'decimal', value: c[0], size: 4 });
      var b = el('input', { type: 'text', inputmode: 'decimal', value: c[1], size: 4 });
      var ta = el('td'), tb = el('td'); ta.appendChild(a); tb.appendChild(b);
      fx.appendChild(ta); fp.appendChild(tb); ix.push({ el: a }); ip.push({ el: b });
    });
    t.appendChild(fx); t.appendChild(fp); arrel.appendChild(t);
    var g = el('div', { 'class': 'ma-dos' });
    var s1 = document.createElementNS(NS, 'svg'), s2 = document.createElementNS(NS, 'svg');
    s1.setAttribute('class', 'ma-svg'); s2.setAttribute('class', 'ma-svg');
    var f1 = el('figure'), f2 = el('figure');
    f1.appendChild(s1); f1.appendChild(el('figcaption', {}, T('Distribución de probabilidad $P(X=x)$')));
    f2.appendChild(s2); f2.appendChild(el('figcaption', {}, T('Función de distribución $F(x)=P(X\\le x)$')));
    g.appendChild(f1); g.appendChild(f2); arrel.appendChild(g);
    var out = el('div', { 'class': 'ma-out', 'aria-live': 'polite' }); arrel.appendChild(out);
    enllaca(ix.concat(ip), function () {
      var d = [];
      ix.forEach(function (c, i) { var x = num(c.el.value), p = num(ip[i].el.value); if (x !== null && p !== null) d.push([x, p]); });
      d.sort(function (a, b) { return a[0] - b[0]; });
      if (!d.length) { out.textContent = T('Escribe algún valor de x con su probabilidad.'); return; }
      var xs = d.map(function (c) { return c[0]; }), ps = d.map(function (c) { return c[1]; });
      var suma = ps.reduce(function (a, b) { return a + b; }, 0);
      var neg = ps.some(function (p) { return p < 0 || p > 1; });
      var E = 0, E2 = 0;
      d.forEach(function (c) { E += c[0] * c[1]; E2 += c[0] * c[0] * c[1]; });
      var V = E2 - E * E;
      var x0 = Math.min.apply(null, xs) - 1, x1 = Math.max.apply(null, xs) + 1;
      var ymax = Math.max(0.5, Math.max.apply(null, ps) * 1.15);
      var p1 = Pla(s1, { x0: x0, x1: x1, y0: 0, y1: ymax, W: 420, H: 230 });
      p1.eixos(sencers(Math.ceil(x0), Math.floor(x1)), ticks(0, ymax, 4));
      var amp = Math.min(0.7, 0.7 * Math.min.apply(null, xs.slice(1).map(function (x, i) { return x - xs[i]; }).concat([1])));
      p1.barres(xs, ps, null, amp);
      p1.add('line', { x1: p1.sx(E), x2: p1.sx(E), y1: p1.sy(0), y2: p1.sy(ymax), 'class': 'ch-mitjana' });
      p1.text(p1.sx(E), p1.sy(ymax) + 12, 'E(X)', 'ch-txt ch-txt-on');
      var p2 = Pla(s2, { x0: x0, x1: x1, y0: 0, y1: 1.1, W: 420, H: 230 });
      p2.eixos(sencers(Math.ceil(x0), Math.floor(x1)), [0, 0.5, 1], 1);
      var F = 0, ant = x0;
      d.forEach(function (c) {
        p2.add('line', { x1: p2.sx(ant), x2: p2.sx(c[0]), y1: p2.sy(F), y2: p2.sy(F), 'class': 'ch-esgla' });
        if (ant !== x0) p2.add('circle', { cx: p2.sx(ant), cy: p2.sy(F), r: 3.5, 'class': 'ch-punt' });
        p2.add('circle', { cx: p2.sx(c[0]), cy: p2.sy(F), r: 3.5, 'class': 'ch-punt-obert' });
        F += c[1]; ant = c[0];
      });
      p2.add('line', { x1: p2.sx(ant), x2: p2.sx(x1), y1: p2.sy(F), y2: p2.sy(F), 'class': 'ch-esgla' });
      p2.add('circle', { cx: p2.sx(ant), cy: p2.sy(F), r: 3.5, 'class': 'ch-punt' });
      var avis = Math.abs(suma - 1) > 1e-9 || neg
        ? '<span class="ma-mal">' + (neg ? T('Cada probabilidad debe estar entre 0 y 1. ') : '') + T('Las probabilidades suman ') + fmt(suma) + T(', no 1: no es una distribución de probabilidad.</span>')
        : T('<span class="ma-bien">Las probabilidades suman 1.</span>');
      out.innerHTML = avis + '<br>E(X) = ' + fmt(E) + ' &nbsp;·&nbsp; E(X²) = ' + fmt(E2) + ' &nbsp;·&nbsp; Var(X) = E(X²) − E(X)² = ' + fmt(V) + ' &nbsp;·&nbsp; σ = ' + fmt(Math.sqrt(Math.max(0, V)));
    });
  };

  // 2. Una densitat contínua: f(x) = x/8 a [0, 4]. Àrea = probabilitat.
  APPS.densitat = function (arrel) {
    var e = esquelet(arrel);
    var a = lliscador(e.ctl, 'a', 0, 4, 0.1, 1, 1), b = lliscador(e.ctl, 'b', 0, 4, 0.1, 3, 1);
    var f = function (x) { return x >= 0 && x <= 4 ? x / 8 : 0; };
    enllaca([a, b], function () {
      var A = Math.min(a.v, b.v), B = Math.max(a.v, b.v);
      var p = Pla(e.svg, { x0: -0.5, x1: 4.5, y0: 0, y1: 0.6 });
      p.eixos([0, 1, 2, 3, 4], [0.25, 0.5]);
      p.area(f, A, B);
      p.corba(f, -0.5, 4.5);
      var P = (B * B - A * A) / 16;
      e.out.innerHTML = 'P(' + fmt(A, 1) + ' ≤ X ≤ ' + fmt(B, 1) + T(') = área sombreada = ') + fmt(P) + (A === B ? T(' &nbsp;← un solo punto no tiene área: P(X = a) = 0') : '');
    });
  };

  // 3. Binomial B(n, p).
  APPS.binomial = function (arrel) {
    var e = esquelet(arrel);
    var n = lliscador(e.ctl, 'n', 1, 50, 1, 10, 0), p = lliscador(e.ctl, 'p', 0, 1, 0.01, 0.3, 2);
    var a = caixa(e.ctl, T('desde'), '0', 3), b = caixa(e.ctl, T('hasta'), '3', 3);
    enllaca([n, p, a, b], function () {
      var N = n.v, pr = p.v, P = binomPmf(N, pr), xs = P.map(function (_, i) { return i; });
      var A = a.v === null ? 0 : a.v, B = b.v === null ? N : b.v;
      var ymax = Math.max(0.1, Math.max.apply(null, P) * 1.15);
      var pl = Pla(e.svg, { x0: -0.7, x1: N + 0.7, y0: 0, y1: ymax });
      pl.eixos(sencers(0, N), ticks(0, ymax, 4));
      pl.barres(xs, P, function (x) { return x >= A && x <= B; });
      var s = 0; P.forEach(function (q, i) { if (i >= A && i <= B) s += q; });
      e.out.innerHTML = 'X ~ B(' + N + ', ' + fmt(pr, 2) + ') &nbsp;·&nbsp; P(' + fmt(A, 0) + ' ≤ X ≤ ' + fmt(B, 0) + ') = <b>' + fmt(s) + '</b><br>E(X) = np = ' + fmt(N * pr) + ' &nbsp;·&nbsp; Var(X) = np(1 − p) = ' + fmt(N * pr * (1 - pr)) + ' &nbsp;·&nbsp; σ = ' + fmt(Math.sqrt(N * pr * (1 - pr)));
    });
  };

  // 4. Poisson Po(m).
  APPS.poisson = function (arrel) {
    var e = esquelet(arrel);
    var m = lliscador(e.ctl, 'm', 0.1, 20, 0.1, 2.5, 1);
    var a = caixa(e.ctl, T('desde'), '0', 3), b = caixa(e.ctl, T('hasta'), '3', 3);
    enllaca([m, a, b], function () {
      var M = m.v, R = Math.max(10, Math.ceil(M + 5 * Math.sqrt(M))), P = poissonPmf(M, R);
      var xs = P.map(function (_, i) { return i; });
      var A = a.v === null ? 0 : a.v, B = b.v === null ? Infinity : b.v;
      var ymax = Math.max(0.1, Math.max.apply(null, P) * 1.15);
      var pl = Pla(e.svg, { x0: -0.7, x1: R + 0.7, y0: 0, y1: ymax });
      pl.eixos(sencers(0, R), ticks(0, ymax, 4));
      pl.barres(xs, P, function (x) { return x >= A && x <= B; });
      // La suma exacta: la cua de més enllà de R també compta si B = ∞.
      var s = 0; poissonPmf(M, 400).forEach(function (q, i) { if (i >= A && i <= B) s += q; });
      e.out.innerHTML = 'X ~ Po(' + fmt(M, 1) + ') &nbsp;·&nbsp; P(' + fmt(A, 0) + ' ≤ X ≤ ' + (B === Infinity ? '∞' : fmt(B, 0)) + ') = <b>' + fmt(s) + '</b><br>E(X) = Var(X) = m = ' + fmt(M, 1) + ' &nbsp;·&nbsp; σ = ' + fmt(Math.sqrt(M));
    });
  };

  // 5. Normal N(μ, σ²): àrea entre a i b (buit = infinit) i la inversa.
  APPS.normal = function (arrel) {
    var e = esquelet(arrel);
    var mu = caixa(e.ctl, 'μ', '170', 5), sd = caixa(e.ctl, 'σ', '8', 4);
    var a = caixa(e.ctl, 'a', '160', 5), b = caixa(e.ctl, 'b', '180', 5);
    var inv = el('div', { 'class': 'ma-ctls ma-inv' }); arrel.insertBefore(inv, e.out);
    var pp = caixa(inv, T('Inversa: P(X < k) ='), D('0,95'), 5);
    var outInv = el('span', { 'class': 'ma-lab' }); inv.appendChild(outInv);
    enllaca([mu, sd, a, b, pp], function () {
      var M = mu.v, S = sd.v;
      if (M === null || S === null || S <= 0) { e.out.textContent = T('Escribe μ y un σ positivo.'); return; }
      var A = a.v === null ? -Infinity : a.v, B = b.v === null ? Infinity : b.v;
      if (A > B) { var t = A; A = B; B = t; }
      var x0 = M - 4 * S, x1 = M + 4 * S, f = function (x) { return normPdf(x, M, S); };
      var pl = Pla(e.svg, { x0: x0, x1: x1, y0: 0, y1: f(M) * 1.12 });
      pl.eixos([-3, -2, -1, 0, 1, 2, 3].map(function (k) { return M + k * S; }), []);
      pl.area(f, Math.max(A, x0), Math.min(B, x1));
      pl.corba(f, x0, x1);
      var P = normCdf(B, M, S) - normCdf(A, M, S);
      var z = function (x) { return isFinite(x) ? fmt((x - M) / S, 2) : (x > 0 ? '∞' : '−∞'); };
      e.out.innerHTML = 'X ~ N(' + fmt(M) + ', ' + fmt(S) + '²) &nbsp;·&nbsp; P(' + fmt(A) + ' < X < ' + fmt(B) + ') = <b>' + fmt(P) + T('</b><br>Tipificando: P(') + z(A) + ' < Z < ' + z(B) + T('), con Z = (X − μ)/σ ~ N(0, 1)');
      var q = pp.v;
      outInv.innerHTML = q !== null && q > 0 && q < 1 ? '→ k = <b>' + fmt(invNorm(q, M, S)) + '</b>' : T('→ escribe una probabilidad entre 0 y 1');
    });
  };

  // 6. Transformació lineal Y = aX + b, amb X ~ N(10, 2²).
  APPS.transformacio = function (arrel) {
    var e = esquelet(arrel);
    var a = lliscador(e.ctl, 'a', -3, 3, 0.1, 2, 1), b = lliscador(e.ctl, 'b', -20, 20, 1, -5, 0);
    var M = 10, S = 2;
    enllaca([a, b], function () {
      var A = a.v, B = b.v, mY = A * M + B, sY = Math.abs(A) * S;
      var lo = Math.min(M - 4 * S, sY ? mY - 4 * sY : mY - 1), hi = Math.max(M + 4 * S, sY ? mY + 4 * sY : mY + 1);
      var fX = function (x) { return normPdf(x, M, S); };
      var fY = sY ? function (x) { return normPdf(x, mY, sY); } : null;
      var ymax = Math.max(fX(M), fY ? fY(mY) : 0) * 1.12;
      var pl = Pla(e.svg, { x0: lo, x1: hi, y0: 0, y1: ymax });
      pl.eixos(ticks(lo, hi, 8), []);
      pl.corba(fX, lo, hi, 'ch-corba ch-gris');
      if (fY) pl.corba(fY, lo, hi, 'ch-corba');
      else pl.add('line', { x1: pl.sx(mY), x2: pl.sx(mY), y1: pl.sy(0), y2: pl.sy(ymax), 'class': 'ch-mitjana' });
      pl.text(pl.sx(M), pl.sy(fX(M)) - 6, 'X', 'ch-txt');
      pl.text(pl.sx(mY), fY ? pl.sy(fY(mY)) - 6 : 20, 'Y', 'ch-txt ch-txt-on');
      e.out.innerHTML = 'X ~ N(10, 2²) &nbsp;·&nbsp; Y = ' + fmt(A, 1) + 'X ' + (B < 0 ? '− ' + fmt(-B, 0) : '+ ' + fmt(B, 0)) + '<br>E(Y) = a·E(X) + b = ' + fmt(mY) + ' &nbsp;·&nbsp; Var(Y) = a²·Var(X) = ' + fmt(A * A * 4) + ' &nbsp;·&nbsp; σ<sub>Y</sub> = |a|·σ = ' + fmt(sY);
    });
  };

  // 7. kX contra X₁ + … + X_k, simulant.
  APPS.suma = function (arrel) {
    var e = esquelet(arrel);
    var k = lliscador(e.ctl, 'k', 2, 6, 1, 2, 0);
    var bt = el('button', { type: 'button', 'class': 'btn btn-secondary ma-btn' }, T('Simular de nuevo'));
    e.ctl.appendChild(bt);
    var M = 10, S = 2, N = 4000;
    function pinta() {
      var K = k.v, dob = [], sum = [];
      for (var i = 0; i < N; i++) {
        dob.push(K * (M + S * randNorm()));
        var s = 0; for (var j = 0; j < K; j++) s += M + S * randNorm(); sum.push(s);
      }
      var mu = K * M, lo = mu - 4 * K * S, hi = mu + 4 * K * S, nb = 48, w = (hi - lo) / nb;
      var hist = function (v) { var h = new Array(nb).fill(0); v.forEach(function (x) { var i = Math.floor((x - lo) / w); if (i >= 0 && i < nb) h[i]++; }); return h.map(function (c) { return c / (N * w); }); };
      var h1 = hist(dob), h2 = hist(sum);
      var ymax = Math.max.apply(null, h2.concat(h1)) * 1.12;
      var pl = Pla(e.svg, { x0: lo, x1: hi, y0: 0, y1: ymax });
      pl.eixos(ticks(lo, hi, 8), []);
      var xs = h1.map(function (_, i) { return lo + (i + 0.5) * w; });
      var ww = pl.sx(lo + w) - pl.sx(lo);
      xs.forEach(function (x, i) {
        pl.add('rect', { x: pl.sx(x) - ww / 2, y: pl.sy(h1[i]), width: ww, height: pl.sy(0) - pl.sy(h1[i]), 'class': 'ch-barra ch-barra-clara' });
      });
      xs.forEach(function (x, i) {
        pl.add('rect', { x: pl.sx(x) - ww / 2, y: pl.sy(h2[i]), width: ww, height: pl.sy(0) - pl.sy(h2[i]), 'class': 'ch-barra on ch-transp' });
      });
      var sd = function (v) { var m = v.reduce(function (a, b) { return a + b; }, 0) / v.length; return Math.sqrt(v.reduce(function (a, b) { return a + (b - m) * (b - m); }, 0) / (v.length - 1)); };
      e.out.innerHTML = '<span class="ma-llegenda ma-ll-gris"></span> ' + K + T('X: σ simulada ') + fmt(sd(dob), 2) + T(' (teórica ') + K + '·2 = ' + fmt(K * S, 2) + ')'
        + '<br><span class="ma-llegenda ma-ll-on"></span> X₁ + … + X<sub>' + K + T('</sub>: σ simulada ') + fmt(sd(sum), 2) + ' (teórica √' + K + '·2 = ' + fmt(Math.sqrt(K) * S, 2) + ')'
        + T('<br>Las dos tienen media ') + mu + T(', pero la suma de ') + K + T(' variables independientes varía menos: los errores se compensan.');
    }
    k.el.addEventListener('input', pinta); bt.addEventListener('click', pinta); pinta();
  };

  // 8. Teorema central del límit: mitjanes de mostres de mida n.
  APPS.tlc = function (arrel) {
    var e = esquelet(arrel);
    var sel = el('label', { 'class': 'ma-ctl ma-num' });
    sel.appendChild(el('span', { 'class': 'ma-lab' }, T('Población')));
    var s = el('select', {}, '<option value="dau">' + T('Un dado (uniforme discreta)') + '</option><option value="exp">' + T('Tiempos de espera (muy asimétrica)') + '</option><option value="u">' + T('En forma de U') + '</option><option value="pois">' + T('Poisson con m = 1') + '</option>');
    sel.appendChild(s); e.ctl.appendChild(sel);
    var n = lliscador(e.ctl, 'n', 1, 50, 1, 1, 0);
    var bt = el('button', { type: 'button', 'class': 'btn btn-secondary ma-btn' }, T('Otras 2000 muestras'));
    e.ctl.appendChild(bt);
    var POB = {
      dau: { mu: 3.5, sd: Math.sqrt(35 / 12), r: function () { return 1 + Math.floor(Math.random() * 6); }, lo: 0.5, hi: 6.5 },
      exp: { mu: 1, sd: 1, r: function () { return -Math.log(1 - Math.random()); }, lo: 0, hi: 5 },
      u: { mu: 0.5, sd: Math.sqrt(1 / 8), r: function () { var t = Math.sin(Math.PI * Math.random() / 2); return t * t; }, lo: 0, hi: 1 },
      pois: { mu: 1, sd: 1, r: function () { var L = Math.exp(-1), k = 0, p = 1; do { k++; p *= Math.random(); } while (p > L); return k - 1; }, lo: -0.5, hi: 5.5 }
    };
    function pinta() {
      var P = POB[s.value], N = n.v, R = 2000, mitj = [];
      for (var i = 0; i < R; i++) { var t = 0; for (var j = 0; j < N; j++) t += P.r(); mitj.push(t / N); }
      var se = P.sd / Math.sqrt(N), lo = P.lo, hi = P.hi;
      // Amb n gran les mitjanes s'aprimen: s'apropa el zoom, però sense perdre la població de vista.
      if (N > 1) { lo = Math.max(P.lo, P.mu - 4.5 * se); hi = Math.min(P.hi, P.mu + 4.5 * se); }
      var discret = (s.value === 'dau' || s.value === 'pois') && N === 1;
      var nb = discret ? Math.round(hi - lo) : 40, w = (hi - lo) / nb, h = new Array(nb).fill(0);
      mitj.forEach(function (x) { var k = Math.floor((x - lo) / w); if (k >= 0 && k < nb) h[k]++; });
      h = h.map(function (c) { return c / (R * w); });
      var f = function (x) { return normPdf(x, P.mu, se); };
      var ymax = Math.max(Math.max.apply(null, h), f(P.mu)) * 1.12;
      var pl = Pla(e.svg, { x0: lo, x1: hi, y0: 0, y1: ymax });
      pl.eixos(ticks(lo, hi, 8), []);
      var ww = pl.sx(lo + w) - pl.sx(lo);
      h.forEach(function (c, k) {
        var x = lo + (k + 0.5) * w;
        pl.add('rect', { x: pl.sx(x) - ww * 0.45, y: pl.sy(c), width: ww * 0.9, height: pl.sy(0) - pl.sy(c), 'class': 'ch-barra' });
      });
      pl.corba(f, lo, hi);
      e.out.innerHTML = T('Población: μ = ') + fmt(P.mu, 2) + ', σ = ' + fmt(P.sd, 3) + T(' &nbsp;·&nbsp; Medias de ') + R + T(' muestras de tamaño n = ') + N
        + T('<br>La curva es N(μ, σ²/n): la media de X̄ es ') + fmt(P.mu, 2) + T(' y su desviación típica σ/√n = ') + fmt(se, 3)
        + (N < 30 && s.value === 'exp' ? T('<br>Con esta población tan asimétrica hace falta n grande para que las barras se ajusten a la curva.') : '');
    }
    s.addEventListener('change', pinta); n.el.addEventListener('input', pinta); bt.addEventListener('click', pinta); pinta();
  };

  // 11. Intervals de confiança: 50 mostres de N(50, 10²); en vermell, els que no contenen μ.
  APPS.intervals = function (arrel) {
    var e = esquelet(arrel);
    var sel = el('label', { 'class': 'ma-ctl ma-num' });
    sel.appendChild(el('span', { 'class': 'ma-lab' }, T('Nivel de confianza')));
    var s = el('select', {}, '<option value="0.9">90 %</option><option value="0.95" selected>95 %</option><option value="0.99">99 %</option>');
    sel.appendChild(s); e.ctl.appendChild(sel);
    var n = lliscador(e.ctl, 'n', 4, 100, 1, 10, 0);
    var bt = el('button', { type: 'button', 'class': 'btn btn-secondary ma-btn' }, T('Otras 50 muestras'));
    e.ctl.appendChild(bt);
    var MU = 50, SD = 10, K = 50;
    function pinta() {
      var c = Number(s.value), N = n.v, z = invNorm(1 - (1 - c) / 2, 0, 1), m = z * SD / Math.sqrt(N), dins = 0;
      var pl = Pla(e.svg, { x0: 35, x1: 65, y0: 0, y1: K + 1, H: 340 });
      pl.eixos([35, 40, 45, 50, 55, 60, 65], []);
      pl.add('line', { x1: pl.sx(MU), x2: pl.sx(MU), y1: pl.sy(0), y2: pl.sy(K + 1), 'class': 'ch-mu' });
      for (var i = 0; i < K; i++) {
        var t = 0; for (var j = 0; j < N; j++) t += MU + SD * randNorm();
        var xb = t / N, ok = Math.abs(xb - MU) <= m; if (ok) dins++;
        var y = pl.sy(i + 1);
        pl.add('line', { x1: pl.sx(Math.max(35, xb - m)), x2: pl.sx(Math.min(65, xb + m)), y1: y, y2: y, 'class': 'ch-int' + (ok ? '' : ' fora') });
        pl.add('circle', { cx: pl.sx(Math.max(35, Math.min(65, xb))), cy: y, r: 2, 'class': 'ch-int-c' + (ok ? '' : ' fora') });
      }
      e.out.innerHTML = dins + T(' de ') + K + T(' intervalos contienen μ = 50 (se espera el ') + fmt(c * 100, 0) + ' %).'
        + T('<br>Cada intervalo es x̄ ± z·σ/√n, con z = ') + fmt(z, 3) + T(': su ancho es ') + fmt(2 * m, 2)
        + T('. Sube el nivel y se ensanchan; sube n y se estrechan.');
    }
    s.addEventListener('change', pinta); n.el.addEventListener('input', pinta); bt.addEventListener('click', pinta); pinta();
  };

  function arrenca() {
    document.querySelectorAll('.mini-app[data-app]').forEach(function (a) {
      var f = APPS[a.dataset.app];
      if (f) { try { f(a); } catch (err) { a.textContent = T('No se ha podido cargar la mini-app.'); } }
    });
    // KaTeX és diferit: si ja hi és, renderitza el text nou de les mini-apps.
    if (window.renderMathInElement) document.querySelectorAll('.mini-app').forEach(function (a) {
      window.renderMathInElement(a, { delimiters: [{ left: '$', right: '$', display: false }], throwOnError: false });
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', arrenca); else arrenca();
})();
