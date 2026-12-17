/* Mini-apps de la teoria de la unitat «Funcions elementals I» (1r BTL CCSS).
 *
 * Cada mini-app és un <div class="mini-app" data-app="…"> de la pàgina; aquí es
 * construeixen els controls i la gràfica (SVG propi, sense biblioteques). Els
 * colors surten de les variables de apunts.css i style.css, així el mode fosc
 * funciona sol. Els nombres es mostren amb coma decimal, com als apunts.
 * Els textos són en català o en anglès segons <html lang>, com a
 * distribuciones.js de l'IB; en anglès, els decimals van amb punt.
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
        if (d) add('path', { d: d, 'class': cls || 'ch-corba' });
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

  // ─── 1. És una funció? La prova de la recta vertical ──────────────────────
  function appFuncio(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var REL = [
      { n: 'y = x² − 2', f: function (x) { return x * x - 2; }, talls: function () { return 1; } },
      { n: T('x = y² (paràbola ajaguda)', 'x = y² (sideways parabola)', 'x = y² (parábola tumbada)'), cami: function () { var p = []; for (var t = -3; t <= 3.001; t += 0.05) p.push([t * t, t]); return p; }, talls: function (x) { return x > 0 ? 2 : (x === 0 ? 1 : 0); } },
      { n: T('x² + y² = 9 (circumferència)', 'x² + y² = 9 (circle)', 'x² + y² = 9 (circunferencia)'), cami: function () { var p = []; for (var t = 0; t <= 6.3; t += 0.05) p.push([3 * Math.cos(t), 3 * Math.sin(t)]); return p; }, talls: function (x) { return Math.abs(x) < 3 ? 2 : (Math.abs(x) === 3 ? 1 : 0); } },
      { n: 'y = x³ − 3x', f: function (x) { return x * x * x - 3 * x; }, talls: function () { return 1; } }
    ];
    var s = seleccio(c, T('Relació:', 'Relation:', 'Relación:'), REL.map(function (r) { return r.n; }), dibuixa);
    var x0 = lliscador(c, 'x', -4, 4, 0.5, 1, dibuixa);
    var svg = document.createElementNS(NS, 'svg'); svg.setAttribute('class', 'ma-svg'); box.appendChild(svg);
    var out = el('p', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function dibuixa() {
      var r = REL[+s.value], x = x0.v;
      var P = Pla(svg, { x0: -5, x1: 5, y0: -4, y1: 4 });
      if (r.f) P.corba(r.f); else P.cami(r.cami());
      P.vertical(x, 'fe-vert');
      var n = r.talls(x);
      if (r.f) P.punt(x, r.f(x));
      else if (r.n.indexOf('circ') >= 0) { if (n) { var y = Math.sqrt(9 - x * x); P.punt(x, y); P.punt(x, -y); } }
      else if (n) { P.punt(x, Math.sqrt(x)); P.punt(x, -Math.sqrt(x)); }
      var es = !(r.n.indexOf('x = y²') === 0 || r.n.indexOf('circ') >= 0);
      out.innerHTML = T('La recta vertical x = ', 'The vertical line x = ', 'La recta vertical x = ') + fmt(x) + T(' talla la gràfica en <b>', ' cuts the graph at <b>', ' corta la gráfica en <b>') + n + '</b> ' + T('punt', 'point', 'punto') + (n === 1 ? '' : 's') + '. ' +
        (n === 2 ? '<span class="ma-mal">' + T('Aquesta x té dues y: la relació no és una funció.', 'This x has two values of y: the relation is not a function.', 'Esta x tiene dos y: la relación no es una función.') + '</span>' :
          (es ? '<span class="ma-bien">' + T('Totes les verticals la tallen com a molt un cop: és una funció.', 'Every vertical line cuts it at most once: it is a function.', 'Todas las verticales la cortan como mucho una vez: es una función.') + '</span>' : T('Mou x: busca una vertical que la talli dos cops.', 'Move x: look for a vertical line that cuts it twice.', 'Mueve x: busca una vertical que la corte dos veces.')));
    }
    dibuixa();
  }

  // ─── 2. El concert: les quatre representacions alhora ────────────────────
  function appConcert(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var x0 = lliscador(c, T('augment del preu x (€)', 'price increase x (€)', 'subida del precio x (€)'), -120, 1000, 10, 100, dibuixa);
    var dos = el('div', { 'class': 'ma-dos' }); box.appendChild(dos);
    var svg = document.createElementNS(NS, 'svg'); svg.setAttribute('class', 'ma-svg');
    var fg = el('figure'); fg.appendChild(svg); fg.appendChild(el('figcaption', {}, T('Gràfica: ingressos (milions d\'€) segons l\'augment x', 'Graph: revenue (millions of €) against the increase x', 'Gráfica: ingresos (millones de €) según la subida x')));
    var tb = el('div'); dos.appendChild(fg); dos.appendChild(tb);
    var out = el('p', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    var I = function (x) { return (120 + x) * (10000 - 10 * x); };
    function eur(v) { return EN ? '€' + Math.round(v).toLocaleString(LOC) : Math.round(v).toLocaleString(LOC) + ' €'; }
    function dibuixa() {
      var x = x0.v;
      var P = Pla(svg, { x0: -200, x1: 1100, y0: -0.5, y1: 3.5, tx: 100, ty: 0.5, lx: 200, ly: 1 });
      P.corba(function (t) { return I(t) / 1e6; }, 'ch-corba', -120, 1000);
      P.punt(440, I(440) / 1e6, T('màxim', 'maximum', 'máximo'), false, 'fe-punt-v');
      P.punt(x, I(x) / 1e6, '', false);
      var files = [0, 100, -100, x];
      tb.innerHTML = '<table class="ma-taula fe-taula"><tr><th>x (€)</th><th>' + T('preu', 'price', 'precio') + '</th><th>' + T('entrades', 'tickets', 'entradas') + '</th><th>' + T('ingressos', 'revenue', 'ingresos') + '</th></tr>' +
        files.map(function (t, i) { return '<tr' + (i === 3 ? ' class="on"' : '') + '><td>' + fmt(t, 0) + '</td><td>' + eur(120 + t) + '</td><td>' + Math.round(10000 - 10 * t).toLocaleString(LOC) + '</td><td>' + eur(I(t)) + '</td></tr>'; }).join('') + '</table>';
      out.innerHTML = T('Expressió: I(', 'Expression: I(', 'Expresión: I(') + fmt(x, 0) + ') = (120 + ' + fmt(x, 0) + ')·(10 000 − 10·' + fmt(x, 0) + ') = <b>' + eur(I(x)) + '</b>. ' +
        T('Enunciat: si l\'entrada val ', 'In words: if a ticket costs ', 'Enunciado: si la entrada vale ') + eur(120 + x) + T(', hi van ', ', ', ', van ') + Math.round(10000 - 10 * x).toLocaleString(LOC) + T(' persones.', ' people come.', ' personas.');
    }
    dibuixa();
  }

  // ─── 3. La recta de signes d'una fracció (el mètode de l'Àlex) ───────────
  // Signe del numerador a dalt de la recta, signe del denominador a sota.
  function appSignes(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var tipus = seleccio(c, T('Funció:', 'Function:', 'Función:'), ['√((x − a)/(x − b))', 'log((x − a)/(x − b))', '(x − a)/(x − b)'], dibuixa);
    var a = lliscador(c, 'a', -5, 5, 1, -1, dibuixa);
    var b = lliscador(c, 'b', -5, 5, 1, 3, dibuixa);
    var svg = document.createElementNS(NS, 'svg'); svg.setAttribute('class', 'ma-svg fe-recta'); box.appendChild(svg);
    var out = el('p', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function dibuixa() {
      var A = a.v, B = b.v, t = +tipus.value;
      var W = 420, H = 150; svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
      while (svg.firstChild) svg.removeChild(svg.firstChild);
      function add(tag, at) { var e = document.createElementNS(NS, tag); for (var k in at) e.setAttribute(k, at[k]); svg.appendChild(e); return e; }
      function tx(x, y, s, cls, anc) { var e = add('text', { x: x, y: y, 'class': cls, 'text-anchor': anc || 'middle' }); e.textContent = s; }
      var y0 = 64, xl = 70, xr = 405;
      var crit = A === B ? [A] : [Math.min(A, B), Math.max(A, B)];
      var pos = crit.length === 1 ? [237] : [180, 300];
      add('line', { x1: xl, y1: y0, x2: xr, y2: y0, 'class': 'fe-recta-l' });
      crit.forEach(function (v, i) {
        add('line', { x1: pos[i], y1: 14, x2: pos[i], y2: 118, 'class': 'fe-recta-v' });
        tx(pos[i] + 5, y0 + 16, fmt(v, 0), 'ch-txt');
      });
      tx(6, y0 - 16, 'x − ' + fmt(A, 0), 'ch-txt fe-recta-nom', 'start');
      tx(6, y0 + 40, 'x − ' + fmt(B, 0), 'ch-txt fe-recta-nom', 'start');
      // Els trams i un punt de prova a dins de cadascun.
      var vores = [xl].concat(pos).concat([xr]), proves;
      if (crit.length === 1) proves = [crit[0] - 1, crit[0] + 1];
      else proves = [crit[0] - 1, (crit[0] + crit[1]) / 2, crit[1] + 1];
      var bons = [];
      proves.forEach(function (p, i) {
        var sn = p - A > 0 ? '+' : '−', sd = p - B > 0 ? '+' : '−';
        var xm = (vores[i] + vores[i + 1]) / 2;
        tx(xm, y0 - 14, sn, 'fe-signe');
        tx(xm, y0 + 44, sd, 'fe-signe fe-signe-d');
        var q = (p - A) / (p - B) > 0;
        bons.push(q);
        if (q) add('line', { x1: vores[i] + 3, y1: y0, x2: vores[i + 1] - 3, y2: y0, 'class': 'fe-recta-on' });
      });
      // El text del domini o del signe.
      var tr = [], ext = [-Infinity].concat(crit).concat([Infinity]);
      for (var i = 0; i < bons.length; i++) {
        if (!bons[i]) continue;
        var esq = ext[i], dre = ext[i + 1];
        var tE = t === 0 && esq === A && A !== B, tD = t === 0 && dre === A && A !== B;
        tr.push(interval(esq, dre, tE, tD));
      }
      var u = tr.join(' ∪ ').replace(/\(\-∞/g, '(−∞');
      if (A === B) {
        out.innerHTML = T('Si a = b, la fracció val 1 a tot arreu menys a x = ', 'If a = b, the fraction equals 1 everywhere except at x = ', 'Si a = b, la fracción vale 1 en todas partes menos en x = ') + fmt(A, 0) + T(', on el denominador s\'anul·la. ', ', where the denominator is zero. ', ', donde el denominador se anula. ') +
          (t === 2 ? T('Signe: positiva a ℝ \\ {', 'Sign: positive on ℝ \\ {', 'Signo: positiva en ℝ \\ {') + fmt(A, 0) + '}.' : T('Domini: <b>ℝ \\ {', 'Domain: <b>ℝ \\ {', 'Dominio: <b>ℝ \\ {') + fmt(A, 0) + '}</b>.') + T(' No es pot simplificar per fer dominis.', ' You cannot simplify to find a domain.', ' No se puede simplificar para hacer dominios.');
        return;
      }
      if (t === 0) out.innerHTML = T('L\'arrel demana la fracció ≥ 0: on els dos signes coincideixen, i el zero del numerador hi entra (x = ', 'The root needs the fraction ≥ 0: where both signs match, and the zero of the numerator is included (x = ', 'La raíz pide la fracción ≥ 0: donde los dos signos coinciden, y el cero del numerador entra (x = ') + fmt(A, 0) + T('), el del denominador no (x = ', '), the zero of the denominator is not (x = ', '), el del denominador no (x = ') + fmt(B, 0) + T('). Domini: <b>', '). Domain: <b>', '). Dominio: <b>') + u + '</b>.';
      else if (t === 1) out.innerHTML = T('El logaritme demana la fracció > 0: on els dos signes coincideixen, sense cap dels dos zeros. Domini: <b>', 'The logarithm needs the fraction > 0: where both signs match, without either zero. Domain: <b>', 'El logaritmo pide la fracción > 0: donde los dos signos coinciden, sin ninguno de los dos ceros. Dominio: <b>') + u + '</b>.';
      else out.innerHTML = T('La fracció és positiva a <b>', 'The fraction is positive on <b>', 'La fracción es positiva en <b>') + u + T('</b> i negativa a la resta, menys x = ', '</b> and negative elsewhere, except x = ', '</b> y negativa en el resto, menos x = ') + fmt(A, 0) + T(' (val 0) i x = ', ' (it is 0) and x = ', ' (vale 0) y x = ') + fmt(B, 0) + T(' (no existeix).', ' (it does not exist).', ' (no existe).');
    }
    dibuixa();
  }

  // ─── 4. Propietats llegides a la gràfica ─────────────────────────────────
  function appPropietats(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var F = [
      { n: 'f(x) = −x³ + 3x + 2', f: function (x) { return -x * x * x + 3 * x + 2; }, d: function (x) { return -3 * x * x + 3; }, r: [-3, 3, -4, 6],
        marques: [[-1, 0, T('mín. (−1, 0)', 'min. (−1, 0)', 'mín. (−1, 0)')], [1, 4, T('màx. (1, 4)', 'max. (1, 4)', 'máx. (1, 4)')], [2, 0, '(2, 0)'], [0, 2, '(0, 2)']] },
      { n: 'B(t) = −t² + 12t − 20, t ∈ [0, 12]', f: function (x) { return x < 0 || x > 12 ? NaN : -x * x + 12 * x - 20; }, d: function (x) { return -2 * x + 12; }, r: [-1, 13, -22, 20], tx: 1, ty: 2, ly: 4,
        marques: [[6, 16, T('màx. (6, 16)', 'max. (6, 16)', 'máx. (6, 16)')], [2, 0, '(2, 0)'], [10, 0, '(10, 0)'], [0, -20, '(0, −20)'], [12, -20, '(12, −20)']] },
      { n: 'g(x) = (x − 1)/(x + 2)', f: function (x) { return (x - 1) / (x + 2); }, d: function (x) { return 3 / ((x + 2) * (x + 2)); }, r: [-7, 5, -5, 6], asim: [-2, 1],
        marques: [[1, 0, '(1, 0)'], [0, -0.5, '(0, −0,5)']] }
    ];
    var s = seleccio(c, T('Funció:', 'Function:', 'Función:'), F.map(function (q) { return q.n; }), function () { var q = F[+s.value]; x0.set(q.r[0] + 1); dibuixa(); });
    var x0 = lliscador(c, 'x', -3, 13, 0.1, 0.5, dibuixa);
    var svg = document.createElementNS(NS, 'svg'); svg.setAttribute('class', 'ma-svg'); box.appendChild(svg);
    var out = el('p', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function dibuixa() {
      var q = F[+s.value], x = x0.v;
      var P = Pla(svg, { x0: q.r[0], x1: q.r[1], y0: q.r[2], y1: q.r[3], tx: q.tx, ty: q.ty, ly: q.ly });
      if (q.asim) { P.vertical(q.asim[0]); P.horitzontal(q.asim[1]); }
      P.corba(q.f);
      q.marques.forEach(function (m) { P.punt(m[0], m[1], m[2], false, 'fe-punt-v'); });
      var y = q.f(x);
      if (!isFinite(y)) { out.innerHTML = 'x = ' + fmt(x) + T(' no és del domini: no hi ha cap punt de la gràfica a sobre.', ' is not in the domain: there is no point of the graph above it.', ' no es del dominio: no hay ningún punto de la gráfica encima.'); return; }
      P.punt(x, y, '', false);
      P.segment(x, 0, x, y, 'fe-seg');
      var dv = q.d(x);
      out.innerHTML = 'f(' + fmt(x) + ') = <b>' + fmt(y) + '</b> · ' + T('signe: ', 'sign: ', 'signo: ') +
        (Math.abs(y) < 0.05 ? T('<b>zero</b> (punt de tall amb l\'eix x)', '<b>zero</b> (x-intercept)', '<b>cero</b> (punto de corte con el eje x)') : (y > 0 ? T('<b>positiva</b> (la gràfica és per sobre de l\'eix x)', '<b>positive</b> (the graph is above the x-axis)', '<b>positiva</b> (la gráfica está por encima del eje x)') : T('<b>negativa</b> (per sota de l\'eix x)', '<b>negative</b> (below the x-axis)', '<b>negativa</b> (por debajo del eje x)'))) +
        T(' · aquí la funció ', ' · here the function ', ' · aquí la función ') + (Math.abs(dv) < 0.1 ? T('<b>canvia de tendència</b> (extrem relatiu)', '<b>changes direction</b> (local extremum)', '<b>cambia de tendencia</b> (extremo relativo)') : (dv > 0 ? T('<b>creix</b>', '<b>increases</b>', '<b>crece</b>') : T('<b>decreix</b>', '<b>decreases</b>', '<b>decrece</b>'))) + '.';
    }
    dibuixa();
  }

  // ─── 5. La funció afí y = mx + n ─────────────────────────────────────────
  function appAfi(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var m = lliscador(c, 'm', -4, 4, 0.5, 2, dibuixa);
    var n = lliscador(c, 'n', -5, 5, 0.5, -3, dibuixa);
    var pw = el('label', { 'class': 'ma-ctl' }); var chk = el('input', { type: 'checkbox' });
    pw.appendChild(chk); pw.appendChild(el('span', { 'class': 'ma-lab' }, T('paral·lela pel punt P(2, 1)', 'parallel line through P(2, 1)', 'paralela por el punto P(2, 1)'))); c.appendChild(pw);
    chk.addEventListener('change', dibuixa);
    var svg = document.createElementNS(NS, 'svg'); svg.setAttribute('class', 'ma-svg'); box.appendChild(svg);
    var out = el('p', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function dibuixa() {
      var M = m.v, N = n.v;
      var P = Pla(svg, { x0: -6, x1: 6, y0: -6, y1: 6 });
      P.corba(function (x) { return M * x + N; });
      // El triangle del pendent: 1 a la dreta, m amunt (o avall).
      P.segment(0, N, 1, N, 'fe-tri'); P.segment(1, N, 1, N + M, 'fe-tri');
      P.text(P.sx(0.5), P.sy(N) + (M >= 0 ? 13 : -6), '1', 'ch-txt ch-txt-on');
      P.text(P.sx(1) + 5, P.sy(N + M / 2) + 4, 'm = ' + fmt(M), 'ch-txt ch-txt-on', 'start');
      P.punt(0, N, '(0, ' + fmt(N) + ')', false, 'fe-punt-v');
      if (M !== 0) P.punt(-N / M, 0, '(' + fmt(-N / M) + ', 0)', false, 'fe-punt-v');
      var tipus = M === 0 ? T('constant', 'constant', 'constante') : (N === 0 ? T('lineal (passa per l\'origen)', 'of direct proportionality (through the origin)', 'lineal (pasa por el origen)') : T('afí', 'linear', 'afín'));
      var txt = 'y = ' + (M === 0 ? fmt(N) : fmt(M) + 'x ' + (N >= 0 ? '+ ' + fmt(N) : '− ' + fmt(-N))) + T(': funció <b>', ': <b>', ': función <b>') + tipus + T('</b>. ', '</b> function. ', '</b>. ');
      txt += M > 0 ? T('Creixent: per cada unitat que avança x, y puja ', 'Increasing: for each unit x moves on, y goes up ', 'Creciente: por cada unidad que avanza x, y sube ') + fmt(M) + '. ' : (M < 0 ? T('Decreixent: per cada unitat que avança x, y baixa ', 'Decreasing: for each unit x moves on, y goes down ', 'Decreciente: por cada unidad que avanza x, y baja ') + fmt(-M) + '. ' : T('Constant: y no canvia. ', 'Constant: y does not change. ', 'Constante: y no cambia. '));
      txt += M !== 0 ? T('Talla l\'eix x a x = −n/m = ', 'It cuts the x-axis at x = −n/m = ', 'Corta el eje x en x = −n/m = ') + fmt(-N / M) + T(' i l\'eix y a (0, ', ' and the y-axis at (0, ', ' y el eje y en (0, ') + fmt(N) + T('). Recorregut ℝ.', '). Range ℝ.', '). Recorrido ℝ.') : T('Només talla l\'eix y. Recorregut {', 'It only cuts the y-axis. Range {', 'Solo corta el eje y. Recorrido {') + fmt(N) + '}.';
      if (chk.checked) {
        P.corba(function (x) { return M * (x - 2) + 1; }, 'ch-corba fe-c2');
        P.punt(2, 1, 'P', false);
        var n2 = 1 - 2 * M;
        txt += T('<br>Paral·lela pel P(2, 1): mateix pendent, y = ', '<br>Parallel through P(2, 1): same gradient, y = ', '<br>Paralela por P(2, 1): misma pendiente, y = ') + fmt(M) + 'x + n, i 1 = ' + fmt(M) + '·2 + n ⇒ n = ' + fmt(n2) + '.';
      }
      out.innerHTML = txt;
    }
    dibuixa();
  }

  // ─── 6. Interpolació i extrapolació lineal ───────────────────────────────
  function appInterpolacio(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var camps = {};
    [['x1', 3], ['y1', 52], ['x2', 7], ['y2', 70]].forEach(function (p) {
      var w = el('label', { 'class': 'ma-ctl' }); w.appendChild(el('span', { 'class': 'ma-lab' }, p[0].replace('1', '₁').replace('2', '₂')));
      var i = el('input', { type: 'text', value: p[1], size: 4, inputmode: 'decimal' }); w.appendChild(i); c.appendChild(w);
      i.addEventListener('input', dibuixa); camps[p[0]] = i;
    });
    var c2 = el('div', { 'class': 'ma-ctls' }); box.appendChild(c2);
    var xq = lliscador(c2, T('x on vols estimar', 'x to estimate', 'x donde quieres estimar'), 0, 12, 0.5, 4, dibuixa);
    var svg = document.createElementNS(NS, 'svg'); svg.setAttribute('class', 'ma-svg'); box.appendChild(svg);
    var out = el('p', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function v(k) { return parseFloat(String(camps[k].value).replace(',', '.')); }
    function dibuixa() {
      var x1 = v('x1'), y1 = v('y1'), x2 = v('x2'), y2 = v('y2'), x = xq.v;
      if (![x1, y1, x2, y2].every(isFinite) || x1 === x2) { out.innerHTML = T('Escriu dos punts amb x diferents.', 'Type two points with different x.', 'Escribe dos puntos con x diferentes.'); return; }
      var M = (y2 - y1) / (x2 - x1), N = y1 - M * x1, f = function (t) { return M * t + N; };
      var ys = [y1, y2, f(0), f(12)], lo = Math.min.apply(null, ys), hi = Math.max.apply(null, ys), mg = (hi - lo) * 0.15 || 1;
      var P = Pla(svg, { x0: -0.5, x1: 12.5, y0: Math.min(0, lo - mg), y1: hi + mg, tx: 1, ty: Math.pow(10, Math.floor(Math.log10((hi - lo + 2 * mg) / 4))) });
      P.corba(f, 'ch-corba fe-dash');
      P.corba(f, 'ch-corba', Math.min(x1, x2), Math.max(x1, x2));
      P.punt(x1, y1, '(' + fmt(x1) + ', ' + fmt(y1) + ')', false, 'fe-punt-v');
      P.punt(x2, y2, '(' + fmt(x2) + ', ' + fmt(y2) + ')', false, 'fe-punt-v');
      P.punt(x, f(x), '', false);
      var dins = x >= Math.min(x1, x2) && x <= Math.max(x1, x2);
      out.innerHTML = T('Recta: m = ', 'Line: m = ', 'Recta: m = ') + fmt(M, 3) + ', n = ' + fmt(N, 3) + T('. Estimació a x = ', '. Estimate at x = ', '. Estimación en x = ') + fmt(x) + ': <b>' + fmt(f(x), 2) + '</b>. ' +
        (dins ? '<span class="ma-bien">' + T('Interpolació: x és entre les dues dades.', 'Interpolation: x is between the two data points.', 'Interpolación: x está entre los dos datos.') + '</span>' : '<span class="ma-mal">' + T('Extrapolació: x és fora del rang de les dades; la predicció és poc fiable.', 'Extrapolation: x is outside the range of the data; the prediction is not very reliable.', 'Extrapolación: x está fuera del rango de los datos; la predicción es poco fiable.') + '</span>');
    }
    dibuixa();
  }

  // ─── 7. La funció quadràtica y = ax² + bx + c ────────────────────────────
  function appQuadratica(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var a = lliscador(c, 'a', -3, 3, 0.25, 1, dibuixa, true);
    var b = lliscador(c, 'b', -6, 6, 0.5, -4, dibuixa);
    var cc = lliscador(c, 'c', -6, 6, 0.5, 3, dibuixa);
    var svg = document.createElementNS(NS, 'svg'); svg.setAttribute('class', 'ma-svg'); box.appendChild(svg);
    var out = el('p', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function dibuixa() {
      var A = a.v, B = b.v, C = cc.v, f = function (x) { return A * x * x + B * x + C; };
      var vx = -B / (2 * A), vy = f(vx), D = B * B - 4 * A * C;
      var P = Pla(svg, { x0: -6, x1: 6, y0: -6, y1: 6 });
      P.vertical(vx, 'fe-eix-sim');
      P.corba(f);
      P.punt(vx, vy, 'V(' + fmt(vx) + ', ' + fmt(vy) + ')', false, 'fe-punt-v');
      P.punt(0, C, '', false, 'fe-punt-v');
      var talls = '';
      if (D > 1e-9) { var r1 = (-B - Math.sqrt(D)) / (2 * A), r2 = (-B + Math.sqrt(D)) / (2 * A); P.punt(r1, 0); P.punt(r2, 0); talls = T('talla l\'eix x en x = ', 'it cuts the x-axis at x = ', 'corta el eje x en x = ') + fmt(Math.min(r1, r2)) + T(' i x = ', ' and x = ', ' y x = ') + fmt(Math.max(r1, r2)); }
      else if (Math.abs(D) <= 1e-9) { P.punt(vx, 0); talls = T('toca l\'eix x només al vèrtex', 'it touches the x-axis only at the vertex', 'toca el eje x solo en el vértice'); }
      else talls = T('no talla l\'eix x', 'it does not cut the x-axis', 'no corta el eje x');
      out.innerHTML = (A > 0 ? T('a &gt; 0: <b>contenta</b> (convexa), el vèrtex és un <b>mínim</b>. ', 'a &gt; 0: opens <b>upwards</b> (convex), the vertex is a <b>minimum</b>. ', 'a &gt; 0: <b>contenta</b> (convexa), el vértice es un <b>mínimo</b>. ') : T('a &lt; 0: <b>trista</b> (còncava), el vèrtex és un <b>màxim</b>. ', 'a &lt; 0: opens <b>downwards</b> (concave), the vertex is a <b>maximum</b>. ', 'a &lt; 0: <b>triste</b> (cóncava), el vértice es un <b>máximo</b>. ')) +
        'V<sub>x</sub> = −b/(2a) = ' + fmt(vx) + ', V<sub>y</sub> = f(V<sub>x</sub>) = ' + fmt(vy) + '. ' +
        'Δ = b² − 4ac = ' + fmt(D) + ': ' + talls + T('; l\'eix y, a (0, ', '; the y-axis, at (0, ', '; el eje y, en (0, ') + fmt(C) + '). ' +
        T('Recorregut ', 'Range ', 'Recorrido ') + (A > 0 ? '[' + fmt(vy) + ', +∞)' : '(−∞, ' + fmt(vy) + ']') + '; ' +
        (A > 0 ? T('decreix a (−∞, ', 'decreases on (−∞, ', 'decrece en (−∞, ') + fmt(vx) + T(') i creix a (', ') and increases on (', ') y crece en (') + fmt(vx) + ', +∞).' : T('creix a (−∞, ', 'increases on (−∞, ', 'crece en (−∞, ') + fmt(vx) + T(') i decreix a (', ') and decreases on (', ') y decrece en (') + fmt(vx) + ', +∞).');
    }
    dibuixa();
  }

  // ─── 8. La proporcionalitat inversa y = k/x ──────────────────────────────
  function appInversa(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var k = lliscador(c, 'k', -8, 8, 1, 4, dibuixa, true);
    var x0 = lliscador(c, 'x', -6, 6, 0.25, 2, dibuixa);
    var svg = document.createElementNS(NS, 'svg'); svg.setAttribute('class', 'ma-svg'); box.appendChild(svg);
    var out = el('p', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function dibuixa() {
      var K = k.v, x = x0.v;
      var P = Pla(svg, { x0: -6, x1: 6, y0: -6, y1: 6 });
      P.corba(function (t) { return K / t; });
      if (x === 0) { out.innerHTML = T('x = 0 no és del domini: no es pot dividir per 0. La gràfica s\'hi acosta sense tocar-lo (asímptota vertical x = 0).', 'x = 0 is not in the domain: you cannot divide by 0. The graph gets close to it without touching it (vertical asymptote x = 0).', 'x = 0 no es del dominio: no se puede dividir entre 0. La gráfica se acerca sin tocarlo (asíntota vertical x = 0).'); return; }
      var y = K / x;
      P.segment(0, y, x, y, 'fe-rect'); P.segment(x, 0, x, y, 'fe-rect');
      P.punt(x, y, '(' + fmt(x) + ', ' + fmt(y) + ')', false);
      out.innerHTML = 'x · y = ' + fmt(x) + ' · ' + fmt(y) + ' = <b>' + fmt(x * y) + '</b>' + T(': el producte és sempre k (l\'àrea del rectangle). ', ': the product is always k (the area of the rectangle). ', ': el producto es siempre k (el área del rectángulo). ') +
        (K > 0 ? T('k &gt; 0: branques al 1r i 3r quadrant, decreixent a cada branca.', 'k &gt; 0: branches in the 1st and 3rd quadrants, decreasing on each branch.', 'k &gt; 0: ramas en el 1.er y 3.er cuadrante, decreciente en cada rama.') : T('k &lt; 0: branques al 2n i 4t quadrant, creixent a cada branca.', 'k &lt; 0: branches in the 2nd and 4th quadrants, increasing on each branch.', 'k &lt; 0: ramas en el 2.º y 4.º cuadrante, creciente en cada rama.')) +
        T(' Si dobles x, y es fa la meitat.', ' If you double x, y is halved.', ' Si doblas x, y se hace la mitad.');
    }
    dibuixa();
  }

  // ─── 9. La proporcionalitat inversa desplaçada y = k/(x − a) + b ─────────
  function appDesplacada(box) {
    var c = el('div', { 'class': 'ma-ctls' }); box.appendChild(c);
    var k = lliscador(c, 'k', -6, 6, 1, 2, dibuixa, true);
    var a = lliscador(c, 'a', -4, 4, 1, 3, dibuixa);
    var b = lliscador(c, 'b', -4, 4, 1, 1, dibuixa);
    var svg = document.createElementNS(NS, 'svg'); svg.setAttribute('class', 'ma-svg'); box.appendChild(svg);
    var out = el('p', { 'class': 'ma-out', 'aria-live': 'polite' }); box.appendChild(out);
    function sg(v, primer) { return primer ? fmt(v, 0) : (v >= 0 ? ' + ' + fmt(v, 0) : ' − ' + fmt(-v, 0)); }
    function dibuixa() {
      var K = k.v, A = a.v, B = b.v, f = function (x) { return K / (x - A) + B; };
      var P = Pla(svg, { x0: -7, x1: 7, y0: -6, y1: 6 });
      P.vertical(A); P.horitzontal(B);
      P.corba(function (t) { return K / t; }, 'ch-corba fe-fantasma');
      P.corba(f);
      if (B !== 0) { var xt = A - K / B; P.punt(xt, 0, '(' + fmt(xt) + ', 0)', false, 'fe-punt-v', f(0) > 0); }
      if (A !== 0) P.punt(0, f(0), '(0, ' + fmt(f(0)) + ')', false, 'fe-punt-v');
      var num = (B === 0 ? '' : (B === 1 ? '' : B === -1 ? '−' : fmt(B, 0)) + 'x') + (B === 0 ? fmt(K - A * B, 0) : sg(K - A * B)), den = 'x' + (A === 0 ? '' : sg(-A));
      out.innerHTML = 'y = ' + fmt(K, 0) + '/(' + den + ')' + (B ? sg(B) : '') + ' = <b>(' + num + ')/(' + den + ')</b>. ' +
        T('És la de y = ', 'It is y = ', 'Es la de y = ') + fmt(K, 0) + T('/x (en gris) desplaçada ', '/x (in grey) shifted ', '/x (en gris) desplazada ') + Math.abs(A) + ' ' + (A >= 0 ? T('a la dreta', 'to the right', 'a la derecha') : T('a l\'esquerra', 'to the left', 'a la izquierda')) + T(' i ', ' and ', ' y ') + Math.abs(B) + ' ' + (B >= 0 ? T('amunt', 'up', 'hacia arriba') : T('avall', 'down', 'hacia abajo')) + '. ' +
        T('Asímptotes x = ', 'Asymptotes x = ', 'Asíntotas x = ') + fmt(A, 0) + T(' i y = ', ' and y = ', ' e y = ') + fmt(B, 0) + '; Dom = ℝ \\ {' + fmt(A, 0) + '}, ' + T('Rec', 'Range', 'Rec') + ' = ℝ \\ {' + fmt(B, 0) + '}; ' + (K > 0 ? T('decreixent', 'decreasing', 'decreciente') : T('creixent', 'increasing', 'creciente')) + T(' a cada branca.', ' on each branch.', ' en cada rama.') +
        (B === 0 ? T(' Amb b = 0 no talla l\'eix x.', ' With b = 0 it does not cut the x-axis.', ' Con b = 0 no corta el eje x.') : '');
    }
    dibuixa();
  }

  var APPS = { funcio: appFuncio, concert: appConcert, signes: appSignes, propietats: appPropietats, afi: appAfi,
    interpolacio: appInterpolacio, quadratica: appQuadratica, inversa: appInversa, desplacada: appDesplacada };
  function inicia() {
    document.querySelectorAll('.mini-app[data-app]').forEach(function (box) {
      var f = APPS[box.getAttribute('data-app')];
      try { if (f) f(box); } catch (e) { box.textContent = T('No s\'ha pogut carregar la mini-app.', 'The mini-app could not be loaded.', 'No se ha podido cargar la mini-app.'); }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', inicia); else inicia();
})();
