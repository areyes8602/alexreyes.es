// ─── ESPILLS I LLUM, al racó «Jocs i curiositats» (/docencia/juegos/espejos/).
// Raigs que es reflecteixen en un mirall parabòlic (tots cap al focus), en una el·lipse
// (d'un focus a l'altre) i a l'interior d'una tassa (les càustiques: nefroide i cardioide).
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const TT = {
    es: { par0: 'Los rayos que llegan paralelos al eje se reflejan todos hacia el foco. Así funcionan las antenas parabólicas y los hornos solares.', par1: 'Si la luz llega inclinada, los rayos ya no se juntan en un punto: la imagen sale borrosa.', elf: 'Desde un foco, todos los rayos rebotan hacia el otro foco. En una sala con forma de elipse, un susurro en un foco se oye en el otro.', eln: 'Fuera del foco, los rayos ya no se juntan. Arrastra la luz hasta el punto amarillo.', tpar: 'Luz paralela dentro de una taza: los rayos reflejados se acumulan en una curva brillante, la nefroide. Es la que se ve en el fondo de una taza de café.', tvora: 'Con la luz en el borde de la taza, la curva brillante es una cardioide.', raigs: 'Rayos' },
    ca: { par0: 'Els raigs que arriben paral·lels a l\'eix es reflecteixen tots cap al focus. Així funcionen les antenes parabòliques i els forns solars.', par1: 'Si la llum arriba inclinada, els raigs ja no s\'ajunten en un punt: la imatge surt borrosa.', elf: 'Des d\'un focus, tots els raigs reboten cap a l\'altre focus. En una sala amb forma d\'el·lipse, un xiuxiueig en un focus se sent a l\'altre.', eln: 'Fora del focus, els raigs ja no s\'ajunten. Arrossega la llum fins al punt groc.', tpar: 'Llum paral·lela dins d\'una tassa: els raigs reflectits s\'acumulen en una corba brillant, la nefroide. És la que es veu al fons d\'una tassa de cafè.', tvora: 'Amb la llum a la vora de la tassa, la corba brillant és una cardioide.', raigs: 'Raigs' },
    en: { par0: 'Rays arriving parallel to the axis all reflect towards the focus. That is how satellite dishes and solar ovens work.', par1: 'If the light comes in at an angle, the rays no longer meet at one point: the image is blurred.', elf: 'From one focus, every ray bounces towards the other focus. In an elliptical room, a whisper at one focus can be heard at the other.', eln: 'Away from the focus, the rays no longer meet. Drag the light onto the yellow dot.', tpar: 'Parallel light inside a cup: the reflected rays pile up along a bright curve, the nephroid. It is the one you see at the bottom of a coffee cup.', tvora: 'With the light on the rim of the cup, the bright curve is a cardioid.', raigs: 'Rays' },
  };
  const TX = TT[L] || TT.es;
  const dot = (u, v) => u[0] * v[0] + u[1] * v[1];
  const refl = (d, n) => { const s = 2 * dot(d, n); return [d[0] - s * n[0], d[1] - s * n[1]]; };
  // Xoc d'un raig amb l'el·lipse x²/a² + y²/b² = 1 (des de dins).
  function surtElipse(p, d, a, b) {
    const A = d[0] * d[0] / (a * a) + d[1] * d[1] / (b * b), B = 2 * (p[0] * d[0] / (a * a) + p[1] * d[1] / (b * b)), C = p[0] * p[0] / (a * a) + p[1] * p[1] / (b * b) - 1;
    const t = (-B + Math.sqrt(Math.max(0, B * B - 4 * A * C))) / (2 * A), q = [p[0] + t * d[0], p[1] + t * d[1]], g = [q[0] / (a * a), q[1] / (b * b)], m = Math.hypot(...g);
    return [q, [-g[0] / m, -g[1] / m]];
  }
  if (typeof module !== 'undefined') { module.exports = { surtElipse, refl }; return; }

  const arrel = document.getElementById('espills');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#es-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 560;
  const E = { tab: 'par', ang: 0, s: [-1.2, 0], llum: 'par', n: 60, arr: false };
  const dk = () => document.documentElement.dataset.theme === 'dark';
  const raig = () => dk() ? 'rgba(253,224,71,0.55)' : 'rgba(217,119,6,0.5)';
  const mirall = () => dk() ? '#cbd5e1' : '#334155';
  let S = 200, X0 = CW / 2, Y0 = CH / 2;
  const P = q => [X0 + S * q[0], Y0 - S * q[1]];
  const linia = (a, b) => { const [x1, y1] = P(a), [x2, y2] = P(b); cx.moveTo(x1, y1); cx.lineTo(x2, y2); };
  function pintaPar() {
    S = 200; X0 = CW / 2; Y0 = CH - 60;
    const f = 0.6, y = x => x * x / (4 * f), al = E.ang * Math.PI / 180, d = [Math.sin(al), -Math.cos(al)];
    cx.strokeStyle = raig(); cx.lineWidth = 1.2; cx.beginPath();
    for (let i = 0; i < E.n; i++) {
      const x = -1.9 + 3.8 * (i + 0.5) / E.n, h = [x, y(x)], n0 = [-x / (2 * f), 1], m = Math.hypot(...n0), n = [n0[0] / m, n0[1] / m], r = refl(d, n);
      linia([h[0] - 3 * d[0], h[1] - 3 * d[1]], h); const lr = 1.12 * Math.hypot(h[0], h[1] - f); linia(h, [h[0] + lr * r[0], h[1] + lr * r[1]]);
    }
    cx.stroke();
    cx.strokeStyle = mirall(); cx.lineWidth = 5; cx.beginPath(); for (let i = 0; i <= 80; i++) { const x = -2 + 4 * i / 80; const [a, b] = P([x, y(x)]); cx[i ? 'lineTo' : 'moveTo'](a, b); } cx.stroke();
    const [fx, fy] = P([0, f]); cx.fillStyle = '#e76f51'; cx.beginPath(); cx.arc(fx, fy, 6, 0, 2 * Math.PI); cx.fill();
    $('#es-msg').textContent = Math.abs(E.ang) < 0.5 ? TX.par0 : TX.par1;
  }
  function pintaElip() {
    S = 210; X0 = CW / 2; Y0 = CH / 2;
    const a = 1.9, b = 1.15, c = Math.sqrt(a * a - b * b);
    cx.strokeStyle = raig(); cx.lineWidth = 1.1; cx.beginPath();
    for (let i = 0; i < E.n; i++) {
      const t = 2 * Math.PI * (i + 0.5) / E.n, d = [Math.cos(t), Math.sin(t)], [h, n] = surtElipse(E.s, d, a, b), r = refl(d, n), [h2] = surtElipse(h, r, a, b);
      linia(E.s, h); linia(h, h2);
    }
    cx.stroke();
    cx.strokeStyle = mirall(); cx.lineWidth = 5; cx.beginPath(); cx.ellipse(X0, Y0, S * a, S * b, 0, 0, 2 * Math.PI); cx.stroke();
    for (const s of [-1, 1]) { const [x, y] = P([s * c, 0]); cx.fillStyle = '#e9c46a'; cx.beginPath(); cx.arc(x, y, 6, 0, 2 * Math.PI); cx.fill(); }
    const [x, y] = P(E.s); cx.fillStyle = '#e76f51'; cx.beginPath(); cx.arc(x, y, 10, 0, 2 * Math.PI); cx.fill();
    $('#es-msg').textContent = Math.hypot(E.s[0] + c, E.s[1]) < 0.04 || Math.hypot(E.s[0] - c, E.s[1]) < 0.04 ? TX.elf : TX.eln;
  }
  function pintaTassa() {
    S = 240; X0 = CW / 2; Y0 = CH / 2;
    cx.strokeStyle = raig(); cx.lineWidth = 0.9; cx.beginPath();
    const N = E.n * 3;
    for (let i = 0; i < N; i++) {
      let p, d;
      if (E.llum === 'par') { const yy = -1 + 2 * (i + 0.5) / N; p = [-Math.sqrt(1 - yy * yy), yy]; d = [1, 0]; }
      else { const t = -Math.PI / 2 + Math.PI * (i + 0.5) / N; p = [-1, 0]; d = [Math.cos(t), Math.sin(t)]; }
      const [h, n] = surtElipse(p, d, 1, 1), r = refl(d, n), [h2] = surtElipse(h, r, 1, 1);
      if (E.llum === 'par') linia([p[0] - 0.5, p[1]], h); else linia(p, h);
      linia(h, h2);
    }
    cx.stroke();
    cx.strokeStyle = mirall(); cx.lineWidth = 5; cx.beginPath(); cx.arc(X0, Y0, S, 0, 2 * Math.PI); cx.stroke();
    if (E.llum === 'vora') { const [x, y] = P([-1, 0]); cx.fillStyle = '#e76f51'; cx.beginPath(); cx.arc(x, y, 9, 0, 2 * Math.PI); cx.fill(); }
    $('#es-msg').textContent = E.llum === 'par' ? TX.tpar : TX.tvora;
  }
  function pinta() {
    cx.fillStyle = dk() ? '#0b1220' : '#f8fafc'; cx.fillRect(0, 0, CW, CH);
    arrel.dataset.tab = E.tab; arrel.querySelectorAll('button[data-tab]').forEach(b => { const on = b.dataset.tab === E.tab; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    arrel.querySelectorAll('button[data-llum]').forEach(b => { const on = b.dataset.llum === E.llum; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    if (E.tab === 'par') pintaPar(); else if (E.tab === 'elip') pintaElip(); else pintaTassa();
    $('#es-ang-val').textContent = E.ang + '°'; $('#es-n-val').textContent = E.tab === 'tassa' ? E.n * 3 : E.n;
  }
  arrel.querySelectorAll('button[data-tab]').forEach(b => b.addEventListener('click', () => { E.tab = b.dataset.tab; pinta(); }));
  arrel.querySelectorAll('button[data-llum]').forEach(b => b.addEventListener('click', () => { E.llum = b.dataset.llum; pinta(); }));
  $('#es-ang').addEventListener('input', () => { E.ang = +$('#es-ang').value; pinta(); });
  $('#es-n').addEventListener('input', () => { E.n = +$('#es-n').value; pinta(); });
  $('#es-focus').addEventListener('click', () => { E.s = [-Math.sqrt(1.9 * 1.9 - 1.15 * 1.15), 0]; pinta(); });
  const punt = ev => { const r = cv.getBoundingClientRect(); return [((ev.clientX - r.left) * CW / r.width - X0) / S, -((ev.clientY - r.top) * CH / r.height - Y0) / S]; };
  cv.addEventListener('pointerdown', ev => { if (E.tab !== 'elip') return; E.arr = true; cv.setPointerCapture(ev.pointerId); mou(ev); });
  const mou = ev => { const q = punt(ev); if (q[0] * q[0] / 3.5 + q[1] * q[1] / 1.25 < 1) { const c = Math.sqrt(1.9 * 1.9 - 1.15 * 1.15); for (const s of [-1, 1]) if (Math.hypot(q[0] - s * c, q[1]) < 0.06) { q[0] = s * c; q[1] = 0; } E.s = q; pinta(); } };
  cv.addEventListener('pointermove', ev => { if (E.arr) mou(ev); });
  cv.addEventListener('pointerup', () => { E.arr = false; });
  new MutationObserver(pinta).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  pinta();
})();
