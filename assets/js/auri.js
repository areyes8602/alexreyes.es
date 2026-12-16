// ─── EL NOMBRE AURI, al racó «Jocs i curiositats» (/docencia/juegos/numero-aureo/).
// El gira-sol (cada llavor girada un angle fix: amb 137,5° s'omple sense forats),
// els rectangles i l'espiral de Fibonacci, i els quocients que s'acosten a φ.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { angle: 'Ángulo entre semillas', llavors: 'Semillas', aur: 'Ángulo áureo: 360° · (1 − 1/φ) ≈ 137,508°. Las semillas llenan el disco sin dejar huecos y aparecen espirales en dos sentidos, en números de Fibonacci.', rac: (p, q) => `Casi ${p}/${q} de vuelta: las semillas se alinean en ${q} rayos y quedan huecos.`, prop: 'Cambia el ángulo un poco y mira cómo se estropea.', quad: 'Cuadrados', espiral: n => `Cuadrados de lados 1, 1, 2, 3, 5, 8…: el rectángulo que forman tiende a la proporción áurea. La espiral une las esquinas con cuartos de círculo.`, q: 'Cociente', phi: 'φ = (1 + √5)/2' },
    ca: { angle: 'Angle entre llavors', llavors: 'Llavors', aur: 'Angle auri: 360° · (1 − 1/φ) ≈ 137,508°. Les llavors omplen el disc sense deixar forats i hi apareixen espirals en dos sentits, en nombres de Fibonacci.', rac: (p, q) => `Gairebé ${p}/${q} de volta: les llavors s'alineen en ${q} raigs i queden forats.`, prop: 'Canvia una mica l\'angle i mira com s\'espatlla.', quad: 'Quadrats', espiral: n => `Quadrats de costats 1, 1, 2, 3, 5, 8…: el rectangle que formen tendeix a la proporció àuria. L'espiral uneix les cantonades amb quarts de cercle.`, q: 'Quocient', phi: 'φ = (1 + √5)/2' },
    en: { angle: 'Angle between seeds', llavors: 'Seeds', aur: 'Golden angle: 360° · (1 − 1/φ) ≈ 137.508°. The seeds fill the disc with no gaps, and spirals appear in two directions, in Fibonacci numbers.', rac: (p, q) => `Almost ${p}/${q} of a turn: the seeds line up in ${q} rays and leave gaps.`, prop: 'Change the angle a little and watch it break.', quad: 'Squares', espiral: n => `Squares with sides 1, 1, 2, 3, 5, 8…: the rectangle they make tends to the golden ratio. The spiral joins the corners with quarter circles.`, q: 'Ratio', phi: 'φ = (1 + √5)/2' },
  };
  const TX = TT[L] || TT.es;
  const PHI = (1 + Math.sqrt(5)) / 2, AUR = 360 * (1 - 1 / PHI);
  const f = (x, d) => x.toLocaleString(LOC, { minimumFractionDigits: d, maximumFractionDigits: d });
  const fib = n => { const F = [1, 1]; while (F.length < n) F.push(F[F.length - 1] + F[F.length - 2]); return F.slice(0, n); };
  // Fracció p/q de denominador petit més propera a una fracció de volta.
  function propera(x, qmax = 40) { let best = [0, 1], e = 1; for (let q = 1; q <= qmax; q++) { const p = Math.round(x * q), d = Math.abs(x - p / q); if (d < e - 1e-12) { e = d; best = [p, q]; } } return { p: best[0], q: best[1], e }; }
  if (typeof module !== 'undefined') { module.exports = { PHI, AUR, fib, propera }; return; }

  const arrel = document.getElementById('auri');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#au-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 560;
  const E = { tab: 'gs', a: AUR, n: 600, k: 8 };
  const dk = () => document.documentElement.dataset.theme === 'dark';
  function pintaGS() {
    cx.clearRect(0, 0, CW, CH);
    const X0 = CW / 2, Y0 = CH / 2, c = 10.5, a = E.a * Math.PI / 180;
    for (let i = 1; i <= E.n; i++) {
      const r = c * Math.sqrt(i), t = i * a, x = X0 + r * Math.cos(t), y = Y0 + r * Math.sin(t);
      if (r > 270) break;
      cx.fillStyle = `hsl(${30 + 20 * (i / E.n)}, 70%, ${dk() ? 55 : 38 + 12 * (i / E.n)}%)`;
      cx.beginPath(); cx.arc(x, y, 4.6, 0, 2 * Math.PI); cx.fill();
    }
    const fr = E.a / 360, pr = propera(fr), d = Math.abs(E.a - AUR) < 0.01;
    $('#au-a-val').textContent = f(E.a, 3) + '°';
    $('#au-dades').innerHTML = `<div><dt>${TX.angle}</dt><dd>${f(E.a, 3)}°</dd></div><div><dt>${TX.llavors}</dt><dd>${E.n}</dd></div>`;
    $('#au-msg').textContent = d ? TX.aur : pr.e < 0.002 && pr.q <= 30 ? TX.rac(pr.p, pr.q) : TX.prop;
    $('#au-msg').className = 'kb-msg' + (d ? ' ok' : '');
  }
  function pintaFi() {
    cx.clearRect(0, 0, CW, CH);
    const F = fib(E.k);
    // Posicions dels quadrats: cada nou es posa girant (dreta, dalt, esquerra, baix).
    let x0 = 0, y0 = 0, x1 = 1, y1 = 1; const Q = [[0, 0, 1]];
    for (let i = 1; i < F.length; i++) {
      const s = F[i], d = i % 4;
      if (d === 1) { Q.push([x1, y0, s]); x1 += s; }
      else if (d === 2) { Q.push([x0, y1, s]); y1 += s; }
      else if (d === 3) { Q.push([x0 - s, y1 - s, s]); x0 -= s; }
      else { Q.push([x0, y0 - s, s]); y0 -= s; }
    }
    const W = x1 - x0, H = y1 - y0, S = Math.min((CW - 40) / W, (CH - 40) / H), OX = (CW - W * S) / 2 - x0 * S, OY = (CH + H * S) / 2 + y0 * S;
    const P = (x, y) => [OX + x * S, OY - y * S];
    Q.forEach(([x, y, s], i) => {
      const [a, b] = P(x, y + s); cx.fillStyle = `hsla(${(i * 47) % 360}, 60%, ${dk() ? 35 : 80}%, 0.7)`; cx.fillRect(a, b, s * S, s * S);
      cx.strokeStyle = dk() ? '#ccc' : '#444'; cx.lineWidth = 1.5; cx.strokeRect(a, b, s * S, s * S);
      if (s * S > 18) { cx.fillStyle = dk() ? '#fff' : '#222'; cx.font = `600 ${Math.min(40, s * S * 0.3)}px system-ui, sans-serif`; cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.fillText(s, a + s * S / 2, b + s * S / 2); }
    });
    // L'espiral: un quart de cercle a cada quadrat, centrat a la cantonada que toca.
    cx.strokeStyle = '#c2410c'; cx.lineWidth = 3; cx.beginPath();
    Q.forEach(([x, y, s], i) => {
      // Centre i angle inicial (sentit antihorari, coordenades matemàtiques) segons on s'ha afegit el quadrat.
      const d = i % 4, c = [[x + s, y + s], [x, y + s], [x, y], [x + s, y]][d], a0 = [Math.PI, -Math.PI / 2, 0, Math.PI / 2][d];
      for (let j = 0; j <= 24; j++) { const t = a0 + Math.PI / 2 * j / 24, [px, py] = P(c[0] + s * Math.cos(t), c[1] + s * Math.sin(t)); cx.lineTo(px, py); }
    });
    cx.stroke();
    const q = F[F.length - 1] / F[F.length - 2];
    $('#au-dades').innerHTML = `<div><dt>${TX.quad}</dt><dd>${F.length}</dd></div><div><dt>${TX.q} ${F[F.length - 1]}/${F[F.length - 2]}</dt><dd>${f(q, 6)}</dd></div><div><dt>${TX.phi}</dt><dd>${f(PHI, 6)}</dd></div>`;
    $('#au-taula').innerHTML = F.slice(1).map((v, i) => `<tr><td>${v}/${F[i]}</td><td>${f(v / F[i], 6)}</td></tr>`).join('');
    $('#au-msg').textContent = TX.espiral(F.length); $('#au-msg').className = 'kb-msg';
  }
  function pinta() { arrel.dataset.tab = E.tab; arrel.querySelectorAll('button[data-tab]').forEach(b => { const on = b.dataset.tab === E.tab; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); }); E.tab === 'gs' ? pintaGS() : pintaFi(); }
  arrel.querySelectorAll('button[data-tab]').forEach(b => b.addEventListener('click', () => { E.tab = b.dataset.tab; pinta(); }));
  $('#au-a').addEventListener('input', () => { E.a = +$('#au-a').value / 1000; pintaGS(); });
  arrel.querySelectorAll('button[data-a]').forEach(b => b.addEventListener('click', () => { E.a = b.dataset.a === 'aur' ? AUR : +b.dataset.a; $('#au-a').value = Math.round(E.a * 1000); pintaGS(); }));
  $('#au-k').addEventListener('input', () => { E.k = +$('#au-k').value; pintaFi(); });
  $('#au-a').value = Math.round(AUR * 1000);
  new MutationObserver(pinta).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  pinta();
})();
