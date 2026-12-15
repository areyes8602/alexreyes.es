// ─── L'AGULLA DE BUFFON, al racó «Jocs i curiositats» (/docencia/juegos/buffon/).
// Es llancen agulles de llargada l sobre un terra de ratlles separades d (l ≤ d).
// La probabilitat que una agulla toqui una ratlla és 2l/(πd), així que
// π ≈ 2l·N/(d·C), amb N agulles i C que toquen. L'idioma surt de <html lang>.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const arrel = document.getElementById('buffon');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const c = $('#bf-canvas');
  const nf = (x, d) => x.toLocaleString(LOC, { minimumFractionDigits: d, maximumFractionDigits: d });
  // Les agulles es guarden en coordenades relatives: x en [0,1], y en ratlles.
  const E = { r: 1, N: 0, C: 0, agulles: [], ratlles: 6 };
  const MAXDIB = 3000;

  function llança(k) {
    for (let i = 0; i < k; i++) {
      const y = Math.random() * E.ratlles, x = Math.random(), a = Math.random() * Math.PI;
      const dy = E.r / 2 * Math.sin(a);
      const toca = Math.floor(y - dy) !== Math.floor(y + dy) || (y - dy) % 1 === 0;
      E.N++; if (toca) E.C++;
      E.agulles.push([x, y, a, toca]);
    }
    if (E.agulles.length > MAXDIB) E.agulles.splice(0, E.agulles.length - MAXDIB);
    pinta();
  }

  function pinta() {
    const dpr = window.devicePixelRatio || 1, w = c.clientWidth, h = c.clientHeight;
    if (c.width !== Math.round(w * dpr)) { c.width = Math.round(w * dpr); c.height = Math.round(h * dpr); }
    const x = c.getContext('2d'); x.setTransform(dpr, 0, 0, dpr, 0, 0); x.clearRect(0, 0, w, h);
    const cs = getComputedStyle(arrel), v = (k, d) => cs.getPropertyValue(k).trim() || d;
    const d = h / E.ratlles, l = E.r * d;
    x.strokeStyle = v('--text-faint', '#999'); x.lineWidth = 1.5;
    for (let k = 0; k <= E.ratlles; k++) { const y = Math.min(h - 1, Math.max(1, k * d)); x.beginPath(); x.moveTo(0, y); x.lineTo(w, y); x.stroke(); }
    x.lineWidth = E.agulles.length > 1000 ? 1 : 2;
    const toca = '#c2410c', no = v('--accent-ink', '#047857');
    E.agulles.forEach(([px, py, a, t]) => {
      const cx = px * w, cy = py * d, dx = Math.cos(a) * l / 2, dy = Math.sin(a) * l / 2;
      x.strokeStyle = t ? toca : no; x.globalAlpha = E.agulles.length > 1000 ? 0.5 : 0.9;
      x.beginPath(); x.moveTo(cx - dx, cy - dy); x.lineTo(cx + dx, cy + dy); x.stroke();
    });
    x.globalAlpha = 1;
    $('#bf-N').textContent = E.N.toLocaleString(LOC);
    $('#bf-C').textContent = E.C.toLocaleString(LOC);
    const est = E.C ? 2 * E.r * E.N / E.C : null;
    $('#bf-pi').textContent = est == null ? '—' : nf(est, 4);
    $('#bf-err').textContent = est == null ? '' : `${est > Math.PI ? '+' : '−'}${nf(Math.abs(est - Math.PI), 4)}`;
    $('#bf-r-val').textContent = nf(E.r, 2);
    $('#bf-p').textContent = nf(2 * E.r / Math.PI, 4);
  }

  let corrent = null;
  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button'); if (!b) return;
    if (b.dataset.n) llança(+b.dataset.n);
    else if (b.id === 'bf-pluja') {
      if (corrent) { cancelAnimationFrame(corrent); corrent = null; b.classList.remove('on'); return; }
      b.classList.add('on');
      (function bucle() { llança(20); corrent = requestAnimationFrame(bucle); })();
    }
    else if (b.id === 'bf-zero') { E.N = E.C = 0; E.agulles = []; pinta(); }
  });
  $('#bf-r').addEventListener('input', ev => { E.r = +ev.target.value; E.N = E.C = 0; E.agulles = []; pinta(); });
  window.addEventListener('resize', pinta);
  E.r = +$('#bf-r').value;
  pinta();
})();
