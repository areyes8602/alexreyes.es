// ─── UNA XARXA NEURONAL MÍNIMA, al racó «Jocs i curiositats» (/docencia/juegos/red-neuronal/).
// Punts de dos colors i una xarxa petita (2 entrades, una capa amagada amb tanh i una
// sortida sigmoide) que aprèn a separar-los amb descens del gradient.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { ep: 'Pasos de entrenamiento', err: 'Error', enc: 'Aciertos', ajuda: 'Pulsa «Entrenar» y mira cómo la red mueve la frontera. Toca el dibujo para añadir puntos del color elegido.', una: 'Una sola neurona solo sabe separar con una recta: con el círculo o el XOR no puede.', apren: 'La red está aprendiendo: cada paso corrige un poco los pesos en la dirección en que más baja el error.', fet: '¡Separa todos los puntos!' },
    ca: { ep: 'Passos d\'entrenament', err: 'Error', enc: 'Encerts', ajuda: 'Prem «Entrena» i mira com la xarxa mou la frontera. Toca el dibuix per afegir punts del color triat.', una: 'Una sola neurona només sap separar amb una recta: amb el cercle o la XOR no pot.', apren: 'La xarxa està aprenent: cada pas corregeix una mica els pesos en la direcció en què més baixa l\'error.', fet: 'Separa tots els punts!' },
    en: { ep: 'Training steps', err: 'Error', enc: 'Correct', ajuda: 'Press “Train” and watch the network move the boundary. Tap the picture to add points of the chosen colour.', una: 'A single neuron can only separate with a straight line: it cannot handle the circle or XOR.', apren: 'The network is learning: each step nudges the weights in the direction that lowers the error most.', fet: 'It separates every point!' },
  };
  const TX = TT[L] || TT.es;
  const sig = z => 1 / (1 + Math.exp(-z));
  function nova(h) {
    const r = () => (Math.random() * 2 - 1) * 0.8;
    return h ? { h, W1: Array.from({ length: h }, () => [r() * 2, r() * 2]), b1: Array.from({ length: h }, r), W2: Array.from({ length: h }, r), b2: 0 } : { h: 0, w: [r(), r()], b: 0 };
  }
  function prediu(N, [x, y]) {
    if (!N.h) return sig(N.w[0] * x + N.w[1] * y + N.b);
    let z = N.b2; for (let j = 0; j < N.h; j++) z += N.W2[j] * Math.tanh(N.W1[j][0] * x + N.W1[j][1] * y + N.b1[j]);
    return sig(z);
  }
  // Un pas de descens del gradient (entropia creuada) sobre tots els punts.
  function entrena(N, D, lr) {
    const n = D.length; let loss = 0;
    if (!N.h) {
      let g0 = 0, g1 = 0, gb = 0;
      for (const [x, y, c] of D) { const p = sig(N.w[0] * x + N.w[1] * y + N.b), e = p - c; g0 += e * x; g1 += e * y; gb += e; loss -= c ? Math.log(p + 1e-12) : Math.log(1 - p + 1e-12); }
      N.w[0] -= lr * g0 / n; N.w[1] -= lr * g1 / n; N.b -= lr * gb / n; return loss / n;
    }
    const gW1 = N.W1.map(() => [0, 0]), gb1 = N.b1.map(() => 0), gW2 = N.W2.map(() => 0); let gb2 = 0;
    for (const [x, y, c] of D) {
      const a = N.W1.map((w, j) => Math.tanh(w[0] * x + w[1] * y + N.b1[j]));
      let z = N.b2; for (let j = 0; j < N.h; j++) z += N.W2[j] * a[j];
      const p = sig(z), e = p - c; loss -= c ? Math.log(p + 1e-12) : Math.log(1 - p + 1e-12);
      gb2 += e; for (let j = 0; j < N.h; j++) { gW2[j] += e * a[j]; const d = e * N.W2[j] * (1 - a[j] * a[j]); gW1[j][0] += d * x; gW1[j][1] += d * y; gb1[j] += d; }
    }
    for (let j = 0; j < N.h; j++) { N.W2[j] -= lr * gW2[j] / n; N.W1[j][0] -= lr * gW1[j][0] / n; N.W1[j][1] -= lr * gW1[j][1] / n; N.b1[j] -= lr * gb1[j] / n; }
    N.b2 -= lr * gb2 / n; return loss / n;
  }
  function dades(nom) {
    const D = [], r = () => Math.random() * 2 - 1;
    for (let i = 0; i < 120; i++) {
      const x = r(), y = r() * 0.9;
      if (nom === 'recta') { if (Math.abs(0.8 * x - y + 0.1) < 0.12) { i--; continue; } D.push([x, y, 0.8 * x - y + 0.1 > 0 ? 1 : 0]); }
      else if (nom === 'cercle') { const q = Math.hypot(x, y); if (Math.abs(q - 0.55) < 0.08) { i--; continue; } D.push([x, y, q < 0.55 ? 1 : 0]); }
      else { if (Math.abs(x) < 0.08 || Math.abs(y) < 0.08) { i--; continue; } D.push([x, y, x * y > 0 ? 1 : 0]); }
    }
    return D;
  }
  if (typeof module !== 'undefined') { module.exports = { nova, prediu, entrena, dades }; return; }

  const arrel = document.getElementById('xarxa');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#xn-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 520;
  const E = { d: 'cercle', h: 4, lr: 0.5, D: null, N: null, ep: 0, loss: 0, rel: null, color: 1 };
  const C1 = [231, 111, 81], C0 = [42, 157, 143];
  const P = ([x, y]) => [CW / 2 + x * CW / 2, CH / 2 - y * CH / 2 / 0.9 * 0.95];
  const Q = (px, py) => [(px - CW / 2) / (CW / 2), -(py - CH / 2) / (CH / 2 / 0.9 * 0.95)];
  const cel = 15, img = cx.createImageData(CW, CH);
  function pinta() {
    // Fons: la probabilitat que dona la xarxa a cada zona.
    const d = img.data;
    for (let py = 0; py < CH; py += cel) for (let px = 0; px < CW; px += cel) {
      const p = prediu(E.N, Q(px + cel / 2, py + cel / 2)), c = C1.map((v, i) => Math.round(255 + (((p > 0.5 ? C1 : C0)[i]) - 255) * Math.abs(p - 0.5) * 0.9));
      for (let yy = py; yy < Math.min(CH, py + cel); yy++) for (let xx = px; xx < Math.min(CW, px + cel); xx++) { const k = 4 * (yy * CW + xx); d[k] = c[0]; d[k + 1] = c[1]; d[k + 2] = c[2]; d[k + 3] = 255; }
    }
    cx.putImageData(img, 0, 0);
    let ok = 0;
    for (const [x, y, c] of E.D) { const [px, py] = P([x, y]); cx.fillStyle = `rgb(${(c ? C1 : C0).join(',')})`; cx.strokeStyle = '#fff'; cx.lineWidth = 2; cx.beginPath(); cx.arc(px, py, 7, 0, 2 * Math.PI); cx.fill(); cx.stroke(); if ((prediu(E.N, [x, y]) > 0.5) === !!c) ok++; }
    const tot = E.D.length || 1;
    $('#xn-dades').innerHTML = `<div><dt>${TX.ep}</dt><dd>${E.ep.toLocaleString(LOC)}</dd></div><div><dt>${TX.err}</dt><dd>${E.ep ? E.loss.toLocaleString(LOC, { maximumFractionDigits: 3, minimumFractionDigits: 3 }) : '—'}</dd></div><div><dt>${TX.enc}</dt><dd>${Math.round(100 * ok / tot)} %</dd></div>`;
    const m = $('#xn-msg');
    m.textContent = !E.ep ? TX.ajuda : ok === E.D.length ? TX.fet : !E.h && E.d !== 'recta' && E.ep > 300 ? TX.una : TX.apren; m.className = 'kb-msg' + (ok === E.D.length && E.ep ? ' ok' : '');
    $('#xn-play').textContent = E.rel ? $('#xn-play').dataset.atura : $('#xn-play').dataset.juga;
  }
  function para() { clearInterval(E.rel); E.rel = null; }
  function reinicia(noves) { para(); if (noves) E.D = dades(E.d); E.N = nova(E.h); E.ep = 0; pinta(); }
  $('#xn-play').addEventListener('click', () => { if (E.rel) { para(); pinta(); return; } E.rel = setInterval(() => { for (let i = 0; i < 10; i++) E.loss = entrena(E.N, E.D, E.lr); E.ep += 10; pinta(); if (E.ep >= 20000) { para(); pinta(); } }, 30); pinta(); });
  $('#xn-reinicia').addEventListener('click', () => reinicia(false));
  const marca = (sel, b) => arrel.querySelectorAll(sel).forEach(x => { const on = x === b; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); });
  arrel.querySelectorAll('button[data-d]').forEach(b => b.addEventListener('click', () => { E.d = b.dataset.d; marca('button[data-d]', b); reinicia(true); }));
  arrel.querySelectorAll('button[data-h]').forEach(b => b.addEventListener('click', () => { E.h = +b.dataset.h; marca('button[data-h]', b); reinicia(false); }));
  arrel.querySelectorAll('button[data-c]').forEach(b => b.addEventListener('click', () => { E.color = +b.dataset.c; marca('button[data-c]', b); }));
  cv.addEventListener('pointerdown', ev => { const r = cv.getBoundingClientRect(), q = Q((ev.clientX - r.left) * CW / r.width, (ev.clientY - r.top) * CH / r.height); E.D.push([q[0], q[1], E.color]); pinta(); });
  marca('button[data-d]', arrel.querySelector('button[data-d="cercle"]')); marca('button[data-h]', arrel.querySelector('button[data-h="4"]')); marca('button[data-c]', arrel.querySelector('button[data-c="1"]'));
  reinicia(true);
})();
