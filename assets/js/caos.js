// ─── EL JOC DEL CAOS, al racó «Jocs i curiositats» (/docencia/juegos/caos/).
// Es tria un vèrtex del polígon a l'atzar i el punt avança una fracció r del
// camí cap a ell; es marca i es repeteix. Amb un triangle i r = 1/2 surt el
// triangle de Sierpinski. Amb altres polígons, r i la regla de no repetir
// vèrtex, altres fractals. L'idioma surt de <html lang>.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const arrel = document.getElementById('caos');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const c = $('#cs-canvas');
  const COLORS = ['#047857', '#c2410c', '#6366f1', '#0e7490', '#a16207', '#be185d'];
  const RECOMANAT = { 3: 0.5, 4: 0.5, 5: 0.618, 6: 0.667 };
  const E = { k: 3, r: 0.5, norep: false, punt: null, darrer: -1, n: 0, pas: null, corrent: null };
  let ctx, w, h, vs;

  function prepara() {
    const dpr = window.devicePixelRatio || 1; w = c.clientWidth; h = c.clientHeight;
    c.width = Math.round(w * dpr); c.height = Math.round(h * dpr);
    ctx = c.getContext('2d'); ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    const R = Math.min(w, h) * 0.46, cx = w / 2, cy = h / 2 + (E.k === 3 ? R * 0.12 : 0);
    vs = Array.from({ length: E.k }, (_, i) => [cx + R * Math.cos(-Math.PI / 2 + 2 * Math.PI * i / E.k), cy + R * Math.sin(-Math.PI / 2 + 2 * Math.PI * i / E.k)]);
    esborra();
  }
  function esborra() {
    ctx.clearRect(0, 0, w, h);
    E.punt = null; E.darrer = -1; E.n = 0; E.pas = null;
    vertexs(); dades();
  }
  function vertexs() {
    vs.forEach(([x, y], i) => { ctx.fillStyle = COLORS[i % COLORS.length]; ctx.beginPath(); ctx.arc(x, y, 7, 0, 7); ctx.fill(); });
  }
  function un(dibuixaPas) {
    if (!E.punt) E.punt = [w * (0.3 + 0.4 * Math.random()), h * (0.3 + 0.4 * Math.random())];
    let i; do { i = Math.floor(Math.random() * E.k); } while (E.norep && i === E.darrer && E.k > 2);
    E.darrer = i;
    const [vx, vy] = vs[i], [px, py] = E.punt;
    const nx = px + (vx - px) * E.r, ny = py + (vy - py) * E.r;
    if (dibuixaPas) E.pas = [px, py, vx, vy, nx, ny, i];
    E.punt = [nx, ny]; E.n++;
    if (E.n > 5) { ctx.fillStyle = COLORS[i % COLORS.length]; ctx.fillRect(nx - 0.6, ny - 0.6, 1.2, 1.2); }
  }
  // Un pas a pas, amb la línia fins al vèrtex (en una capa a part, el DOM).
  function pas() {
    un(true);
    const [px, py, vx, vy, nx, ny, i] = E.pas;
    ctx.fillStyle = COLORS[i % COLORS.length]; ctx.beginPath(); ctx.arc(nx, ny, 2.5, 0, 7); ctx.fill();
    const s = $('#cs-capa'); s.setAttribute('viewBox', `0 0 ${w} ${h}`);
    s.innerHTML = `<line x1="${px}" y1="${py}" x2="${vx}" y2="${vy}" stroke="${COLORS[i % COLORS.length]}" stroke-dasharray="5 4" stroke-width="1.5"/><circle cx="${px}" cy="${py}" r="4" fill="none" stroke="currentColor"/><circle cx="${nx}" cy="${ny}" r="5" fill="${COLORS[i % COLORS.length]}"/>`;
    vertexs(); dades();
  }
  function molts(k) { $('#cs-capa').innerHTML = ''; for (let j = 0; j < k; j++) un(false); vertexs(); dades(); }
  function dades() {
    $('#cs-n').textContent = E.n.toLocaleString(LOC);
    $('#cs-r-val').textContent = E.r.toLocaleString(LOC, { minimumFractionDigits: 2, maximumFractionDigits: 3 });
    arrel.querySelectorAll('[data-k]').forEach(b => { const on = +b.dataset.k === E.k; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
  }

  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button'); if (!b) return;
    if (b.dataset.k) { E.k = +b.dataset.k; E.r = RECOMANAT[E.k]; $('#cs-r').value = E.r; $('#cs-capa').innerHTML = ''; prepara(); }
    else if (b.id === 'cs-pas') pas();
    else if (b.dataset.molts) molts(+b.dataset.molts);
    else if (b.id === 'cs-corre') {
      if (E.corrent) { cancelAnimationFrame(E.corrent); E.corrent = null; b.classList.remove('on'); return; }
      b.classList.add('on'); $('#cs-capa').innerHTML = '';
      (function bucle() { molts(400); E.corrent = requestAnimationFrame(bucle); })();
    }
    else if (b.id === 'cs-zero') { $('#cs-capa').innerHTML = ''; esborra(); }
  });
  $('#cs-r').addEventListener('input', ev => { E.r = +ev.target.value; $('#cs-capa').innerHTML = ''; esborra(); });
  $('#cs-norep').addEventListener('change', ev => { E.norep = ev.target.checked; $('#cs-capa').innerHTML = ''; esborra(); });
  // Es pot triar el punt de partida tocant el llenç.
  c.addEventListener('click', ev => {
    const r = c.getBoundingClientRect();
    E.punt = [ev.clientX - r.left, ev.clientY - r.top];
    ctx.fillStyle = '#111'; ctx.beginPath(); ctx.arc(E.punt[0], E.punt[1], 3, 0, 7); ctx.fill();
  });
  let mida = 0;
  window.addEventListener('resize', () => { if (Math.abs(c.clientWidth - mida) > 30) { mida = c.clientWidth; prepara(); } });
  mida = c.clientWidth;
  prepara();
})();
