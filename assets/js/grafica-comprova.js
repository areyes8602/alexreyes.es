/* Gràfica per comprovar resultats, a la manera de GeoGebra.
 *
 * Cada bloc <div class="graf-comprova" data-graf='{…}'> porta la seva
 * configuració en JSON:
 *   vista:  [xmin, xmax, ymin, ymax]
 *   corbes: [{f: "expressió en x"}  → y = f(x)
 *            {imp: "expressió en x i y"} → corba implícita expr = 0
 *            {zona: "expressió en x", signe: ">"|"<"} → ombreja on f(x) compleix el signe
 *            amb c (color) i g (gruix) opcionals]
 *   punts:  [[x, y], …]  els punts que cal comprovar (solucions)
 * Les expressions fan servir sqrt, abs, log (decimal), ln, exp, pow i cbrt.
 * La llegenda és HTML normal de la pàgina (KaTeX la renderitza); aquí només
 * es dibuixa. Es pot arrossegar per moure la vista i fer zoom amb els botons
 * o la roda del ratolí; a sota surten les coordenades del punter.
 * Els textos van en data-* (data-dec és el separador decimal).
 */
(function () {
  'use strict';
  var NS = 'http://www.w3.org/2000/svg';
  var W = 480, H = 320;

  function el(nom, atr, pare) {
    var e = document.createElementNS(NS, nom);
    for (var k in atr) e.setAttribute(k, atr[k]);
    if (pare) pare.appendChild(e);
    return e;
  }

  // Compila una expressió matemàtica escrita al JSON de la pàgina.
  function compila(expr, vars) {
    if (!/^[0-9xy+\-*/().,\s<>=a-z]*$/.test(expr)) return function () { return NaN; };
    var cos = 'var sqrt=Math.sqrt,abs=Math.abs,exp=Math.exp,pow=Math.pow,cbrt=Math.cbrt,' +
      'log=Math.log10,ln=Math.log;return (' + expr + ');';
    try { return new Function(vars, cos); } catch (e) { return function () { return NaN; }; }
  }

  function pas(rang) {
    var p = Math.pow(10, Math.floor(Math.log10(rang / 6)));
    var r = rang / 6 / p;
    return p * (r < 2 ? 1 : r < 5 ? 2 : 5);
  }

  function iniciar(arrel) {
    var cfg = JSON.parse(arrel.dataset.graf);
    var dec = arrel.dataset.dec || '.';
    var v0 = cfg.vista.slice();
    var v = cfg.vista.slice();
    var corbes = (cfg.corbes || []).map(function (c) {
      return {
        tipus: c.f ? 'f' : c.imp ? 'imp' : 'zona',
        fn: compila(c.f || c.imp || c.zona, c.imp ? 'x,y' : 'x'),
        signe: c.signe || '>', c: c.c || '#4f46e5', g: c.g || 2.5
      };
    });
    var punts = cfg.punts || [];

    var svg = el('svg', { viewBox: '0 0 ' + W + ' ' + H, role: 'img',
      'aria-label': arrel.dataset.titol || '', class: 'graf-svg' });
    arrel.insertBefore(svg, arrel.firstChild);
    var barra = document.createElement('div');
    barra.className = 'graf-barra';
    barra.innerHTML = '<button type="button" data-z="0.5" aria-label="+">+</button>' +
      '<button type="button" data-z="2" aria-label="−">−</button>' +
      '<button type="button" data-z="0">' + (arrel.dataset.reinicia || '↺') + '</button>' +
      '<span class="graf-coord"></span>';
    svg.insertAdjacentElement('afterend', barra);
    var coord = barra.querySelector('.graf-coord');

    var X = function (x) { return (x - v[0]) / (v[1] - v[0]) * W; };
    var Y = function (y) { return H - (y - v[2]) / (v[3] - v[2]) * H; };
    var iX = function (px) { return v[0] + px / W * (v[1] - v[0]); };
    var iY = function (py) { return v[2] + (H - py) / H * (v[3] - v[2]); };
    var num = function (t, d) {
      var s = (+t.toFixed(d)).toString().replace('-', '−');
      return dec === ',' ? s.replace('.', ',') : s;
    };

    function dibuixa() {
      while (svg.firstChild) svg.removeChild(svg.firstChild);
      // quadrícula i eixos
      var px = pas(v[1] - v[0]), py = pas(v[3] - v[2]), t;
      var g = el('g', { class: 'graf-quad' }, svg);
      for (t = Math.ceil(v[0] / px) * px; t <= v[1]; t += px) {
        el('line', { x1: X(t), x2: X(t), y1: 0, y2: H }, g);
        if (Math.abs(t) > px / 2) el('text', { x: X(t), y: Math.min(H - 4, Math.max(12, Y(0) + 14)), 'text-anchor': 'middle' }, g).textContent = num(t, 4);
      }
      for (t = Math.ceil(v[2] / py) * py; t <= v[3]; t += py) {
        el('line', { x1: 0, x2: W, y1: Y(t), y2: Y(t) }, g);
        if (Math.abs(t) > py / 2) el('text', { x: Math.min(W - 4, Math.max(4, X(0) - 5)), y: Y(t) + 4, 'text-anchor': X(0) - 5 < 20 ? 'start' : 'end' }, g).textContent = num(t, 4);
      }
      el('line', { x1: 0, x2: W, y1: Y(0), y2: Y(0), class: 'graf-eix' }, svg);
      el('line', { x1: X(0), x2: X(0), y1: 0, y2: H, class: 'graf-eix' }, svg);

      corbes.forEach(function (c) {
        var i, x, y, d = '', dins;
        if (c.tipus === 'zona') {
          // ombra sobre l'eix on la funció compleix el signe
          for (i = 0; i <= W; i++) {
            y = c.fn(iX(i));
            dins = isFinite(y) && (c.signe === '>' ? y > 0 : c.signe === '<' ? y < 0 : c.signe === '>=' ? y >= -1e-9 : y <= 1e-9);
            if (dins) el('line', { x1: i, x2: i + 1, y1: Y(0) - 3, y2: Y(0) + 3, stroke: c.c, 'stroke-width': 1.2, opacity: 0.45 }, svg);
          }
          return;
        }
        if (c.tipus === 'f') {
          var ant = null;
          for (i = 0; i <= 2 * W; i++) {
            x = iX(i / 2); y = c.fn(x);
            var ok = isFinite(y) && Math.abs(Y(y)) < 4 * H;
            if (ok && ant !== null && Math.abs(Y(y) - ant) < H) d += 'L' + (i / 2) + ' ' + Y(y).toFixed(1);
            else if (ok) d += 'M' + (i / 2) + ' ' + Y(y).toFixed(1);
            ant = ok ? Y(y) : null;
          }
        } else {
          // corba implícita: quadrats que marxen (marching squares) sobre una malla
          var n = 120, m = 80, dx = W / n, dy = H / m, val = [], j;
          for (i = 0; i <= n; i++) { val[i] = []; for (j = 0; j <= m; j++) val[i][j] = c.fn(iX(i * dx), iY(j * dy)); }
          var talla = function (a, b, pa, pb) { var t = a / (a - b); return [pa[0] + t * (pb[0] - pa[0]), pa[1] + t * (pb[1] - pa[1])]; };
          for (i = 0; i < n; i++) for (j = 0; j < m; j++) {
            var q = [val[i][j], val[i + 1][j], val[i + 1][j + 1], val[i][j + 1]];
            if (!q.every(isFinite)) continue;
            var pp = [[i * dx, j * dy], [(i + 1) * dx, j * dy], [(i + 1) * dx, (j + 1) * dy], [i * dx, (j + 1) * dy]];
            var cr = [];
            for (var k = 0; k < 4; k++) { var a = q[k], b = q[(k + 1) % 4]; if ((a > 0) !== (b > 0)) cr.push(talla(a, b, pp[k], pp[(k + 1) % 4])); }
            if (cr.length >= 2) d += 'M' + cr[0][0].toFixed(1) + ' ' + cr[0][1].toFixed(1) + 'L' + cr[1][0].toFixed(1) + ' ' + cr[1][1].toFixed(1);
            if (cr.length === 4) d += 'M' + cr[2][0].toFixed(1) + ' ' + cr[2][1].toFixed(1) + 'L' + cr[3][0].toFixed(1) + ' ' + cr[3][1].toFixed(1);
          }
        }
        el('path', { d: d, fill: 'none', stroke: c.c, 'stroke-width': c.g, 'stroke-linecap': 'round' }, svg);
      });

      punts.forEach(function (p) {
        var cx = X(p[0]), cy = Y(p[1]);
        if (cx < -10 || cx > W + 10 || cy < -10 || cy > H + 10) return;
        el('circle', { cx: cx, cy: cy, r: 5, class: 'graf-punt' }, svg);
        var txt = el('text', { x: cx + 8, y: cy - 8, class: 'graf-etiq' }, svg);
        txt.textContent = '(' + num(p[0], 2) + ', ' + num(p[1], 2) + ')';
      });
    }

    function zoom(f, cx, cy) {
      if (!f) { v = v0.slice(); dibuixa(); return; }
      cx = cx === undefined ? (v[0] + v[1]) / 2 : cx;
      cy = cy === undefined ? (v[2] + v[3]) / 2 : cy;
      v = [cx + (v[0] - cx) * f, cx + (v[1] - cx) * f, cy + (v[2] - cy) * f, cy + (v[3] - cy) * f];
      dibuixa();
    }
    barra.addEventListener('click', function (e) {
      var b = e.target.closest('button');
      if (b) zoom(+b.dataset.z);
    });

    var arrossega = null;
    var aSvg = function (e) {
      var r = svg.getBoundingClientRect();
      return [(e.clientX - r.left) / r.width * W, (e.clientY - r.top) / r.height * H];
    };
    svg.addEventListener('pointerdown', function (e) {
      arrossega = { p: aSvg(e), v: v.slice() };
      svg.setPointerCapture(e.pointerId);
    });
    svg.addEventListener('pointermove', function (e) {
      var p = aSvg(e);
      coord.textContent = 'x = ' + num(iX(p[0]), 2) + '   y = ' + num(iY(p[1]), 2);
      if (!arrossega) return;
      var ddx = (p[0] - arrossega.p[0]) / W * (v[1] - v[0]);
      var ddy = (p[1] - arrossega.p[1]) / H * (v[3] - v[2]);
      v = [arrossega.v[0] - ddx, arrossega.v[1] - ddx, arrossega.v[2] + ddy, arrossega.v[3] + ddy];
      dibuixa();
    });
    svg.addEventListener('pointerup', function () { arrossega = null; });
    svg.addEventListener('wheel', function (e) {
      e.preventDefault();
      var p = aSvg(e);
      zoom(e.deltaY > 0 ? 1.2 : 1 / 1.2, iX(p[0]), iY(p[1]));
    }, { passive: false });

    dibuixa();
  }

  function estil() {
    if (document.getElementById('graf-comprova-css')) return;
    var s = document.createElement('style');
    s.id = 'graf-comprova-css';
    s.textContent =
      '.graf-comprova{margin:1rem 0;padding:0.6rem;border:1px solid var(--border,#e2e8f0);border-radius:8px;background:var(--bg-card,#fff)}' +
      '.graf-svg{width:100%;height:auto;display:block;touch-action:none;cursor:grab;user-select:none}' +
      '.graf-quad line{stroke:currentColor;opacity:0.1}.graf-quad text{font:11px Inter,sans-serif;fill:currentColor;opacity:0.65}' +
      '.graf-eix{stroke:currentColor;stroke-width:1.3;opacity:0.75}' +
      '.graf-punt{fill:#10b981;stroke:var(--bg-card,#fff);stroke-width:2}' +
      '.graf-etiq{font:600 12px Inter,sans-serif;fill:#047857}[data-theme="dark"] .graf-etiq{fill:#6ee7b7}' +
      '.graf-barra{display:flex;gap:0.4rem;align-items:center;margin-top:0.4rem;font-size:0.82rem}' +
      '.graf-barra button{min-width:2rem;padding:0.15rem 0.5rem;border:1px solid var(--border,#cbd5e1);border-radius:6px;background:transparent;color:inherit;cursor:pointer}' +
      '.graf-coord{margin-left:auto;font-family:var(--mono,monospace);color:var(--text-soft,#64748b);white-space:pre}' +
      '.graf-llegenda{margin:0.4rem 0 0;font-size:0.9rem}.graf-llegenda .graf-mostra{display:inline-block;width:1.2rem;height:3px;border-radius:2px;vertical-align:middle;margin-right:0.3rem}';
    document.head.appendChild(s);
  }

  function tots() {
    var blocs = document.querySelectorAll('.graf-comprova[data-graf]');
    if (!blocs.length) return;
    estil();
    Array.prototype.forEach.call(blocs, iniciar);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', tots);
  else tots();
})();
