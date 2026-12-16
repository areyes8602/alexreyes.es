// ─── FRACTALS, al racó «Jocs i curiositats» (/docencia/juegos/fractales/).
// Tres pestanyes: el floc de Koch (perímetre infinit, àrea finita), el triangle
// de Sierpinski (àrea que se'n va a zero) i el conjunt de Mandelbrot (es fa zoom
// tocant). Cada un amb les seves xifres i la dimensió fractal.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const nf = (x, d = 3) => x.toLocaleString(LOC, { maximumFractionDigits: d });
  const TT = {
    es: { costats: 'Lados', perim: 'Perímetro', area: 'Área', trian: 'Triángulos', dim: 'Dimensión', zoom: 'Aumento', iter: 'Iteraciones', ini: '(el triángulo inicial vale 1)', hint: 'Toca para acercarte ×3.' },
    ca: { costats: 'Costats', perim: 'Perímetre', area: 'Àrea', trian: 'Triangles', dim: 'Dimensió', zoom: 'Augment', iter: 'Iteracions', ini: '(el triangle inicial val 1)', hint: "Toca per apropar-t'hi ×3." },
    en: { costats: 'Sides', perim: 'Perimeter', area: 'Area', trian: 'Triangles', dim: 'Dimension', zoom: 'Zoom', iter: 'Iterations', ini: '(the starting triangle is 1)', hint: 'Tap to zoom in ×3.' },
  };
  const TX = TT[L] || TT.es;
  const arrel = document.getElementById('fractals');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#fr-cv'), cx = cv.getContext('2d');
  const CW = 900, CH = 600; cv.width = CW; cv.height = CH;
  const E = { tab: 'koch', n: 3, mb: { x: -0.6, y: 0, w: 3.2 } };
  const fosc = () => document.documentElement.dataset.theme === 'dark';
  const ink = () => fosc() ? '#34d399' : '#047857';

  function koch() {
    // Comença amb un triangle equilàter i cada segment es converteix en quatre.
    const R = 250, c = [CW / 2, CH / 2 + 40];
    let p = [0, 1, 2].map(i => { const a = -Math.PI / 2 + i * 2 * Math.PI / 3; return [c[0] + R * Math.cos(a), c[1] + R * Math.sin(a)]; });
    p.push(p[0]);
    for (let it = 0; it < E.n; it++) {
      const q = [];
      for (let i = 0; i < p.length - 1; i++) {
        const [a, b] = [p[i], p[i + 1]], d = [(b[0] - a[0]) / 3, (b[1] - a[1]) / 3];
        const s = [a[0] + d[0], a[1] + d[1]], t = [a[0] + 2 * d[0], a[1] + 2 * d[1]];
        const pk = [s[0] + d[0] * 0.5 + d[1] * Math.sqrt(3) / 2, s[1] + d[1] * 0.5 - d[0] * Math.sqrt(3) / 2];
        q.push(a, s, pk, t);
      }
      q.push(p[p.length - 1]); p = q;
    }
    cx.beginPath(); p.forEach((x, i) => i ? cx.lineTo(x[0], x[1]) : cx.moveTo(x[0], x[1]));
    cx.fillStyle = fosc() ? 'rgba(52,211,153,.15)' : 'rgba(4,120,87,.1)'; cx.fill();
    cx.strokeStyle = ink(); cx.lineWidth = 1.5; cx.stroke();
    const n = E.n;
    dades([[TX.costats, (3 * 4 ** n).toLocaleString(LOC)], [TX.perim, `${nf((4 / 3) ** n)} ${TX.ini}`],
      [TX.area, nf(1 + (3 / 5) * (1 - (4 / 9) ** n))], [TX.dim, `log 4 / log 3 ≈ ${nf(Math.log(4) / Math.log(3))}`]]);
  }
  function sierpinski() {
    const s = 560, h = s * Math.sqrt(3) / 2, a = [CW / 2, (CH - h) / 2], b = [CW / 2 - s / 2, (CH + h) / 2], c = [CW / 2 + s / 2, (CH + h) / 2];
    cx.fillStyle = ink();
    (function tri(a, b, c, n) {
      if (n === 0) { cx.beginPath(); cx.moveTo(...a); cx.lineTo(...b); cx.lineTo(...c); cx.closePath(); cx.fill(); return; }
      const m = (p, q) => [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2];
      tri(a, m(a, b), m(a, c), n - 1); tri(m(a, b), b, m(b, c), n - 1); tri(m(a, c), m(b, c), c, n - 1);
    })(a, b, c, E.n);
    const n = E.n;
    dades([[TX.trian, (3 ** n).toLocaleString(LOC)], [TX.area, nf((3 / 4) ** n)], [TX.perim, nf((3 / 2) ** n)], [TX.dim, `log 3 / log 2 ≈ ${nf(Math.log(3) / Math.log(2))}`]]);
  }
  function mandelbrot() {
    const { x, y, w } = E.mb, h = w * CH / CW;
    const it = Math.round(80 + 40 * Math.log2(3.2 / w));
    const img = cx.createImageData(CW, CH), d = img.data;
    for (let py = 0; py < CH; py++) for (let px = 0; px < CW; px++) {
      const c0 = x - w / 2 + px / CW * w, c1 = y - h / 2 + py / CH * h;
      let a = 0, b = 0, k = 0;
      while (k < it && a * a + b * b < 4) { const t = a * a - b * b + c0; b = 2 * a * b + c1; a = t; k++; }
      const o = (py * CW + px) * 4;
      if (k === it) { d[o] = d[o + 1] = d[o + 2] = fosc() ? 10 : 20; }
      else { const s = k + 1 - Math.log2(Math.log2(a * a + b * b) / 2); const t = Math.sqrt(s / it);
        d[o] = 255 * Math.min(1, 1.6 * t * t); d[o + 1] = 120 + 135 * t; d[o + 2] = 87 + 130 * t; }
      d[o + 3] = 255;
    }
    cx.putImageData(img, 0, 0);
    dades([[TX.zoom, '×' + nf(3.2 / w, 0)], [TX.iter, it], ['c', `${nf(x, 6)} ${y < 0 ? '−' : '+'} ${nf(Math.abs(y), 6)} i`]]);
  }
  function dades(l) { $('#fr-dades').innerHTML = l.map(([t, v]) => `<div><dt>${t}</dt><dd>${v}</dd></div>`).join(''); }
  function pinta() {
    cx.clearRect(0, 0, CW, CH);
    arrel.dataset.tab = E.tab;
    arrel.querySelectorAll('[data-tab]').forEach(b => { const on = b.dataset.tab === E.tab; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    $('#fr-n').max = E.tab === 'koch' ? 6 : 8;
    if (+$('#fr-n').value > +$('#fr-n').max) $('#fr-n').value = $('#fr-n').max;
    E.n = +$('#fr-n').value; $('#fr-n-val').textContent = E.n;
    $('#fr-hint').textContent = E.tab === 'mandel' ? TX.hint : '';
    ({ koch, sierp: sierpinski, mandel: mandelbrot })[E.tab]();
  }
  cv.addEventListener('click', ev => {
    if (E.tab !== 'mandel') return;
    const r = cv.getBoundingClientRect(), { x, y, w } = E.mb, h = w * CH / CW;
    E.mb = { x: x - w / 2 + (ev.clientX - r.left) / r.width * w, y: y - h / 2 + (ev.clientY - r.top) / r.height * h, w: w / 3 };
    pinta();
  });
  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button'); if (!b) return;
    if (b.dataset.tab) { E.tab = b.dataset.tab; pinta(); }
    else if (b.id === 'fr-allunya') { E.mb.w = Math.min(3.2, E.mb.w * 3); pinta(); }
    else if (b.id === 'fr-reinicia') { E.mb = { x: -0.6, y: 0, w: 3.2 }; pinta(); }
  });
  $('#fr-n').addEventListener('input', pinta);
  pinta();
})();
