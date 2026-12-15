// ─── LA MÀQUINA DE GALTON, al racó «Jocs i curiositats» (/docencia/juegos/galton/).
// Les boles cauen entre n files de claus; a cada clau van a la dreta amb
// probabilitat p. La casella final és el nombre de vegades que han anat a la
// dreta, així que l'histograma s'acosta a la binomial B(n, p) i, amb moltes
// files, a la normal. L'idioma surt de <html lang>; en anglès, decimals amb punt.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { boles: 'bolas', mitjana: 'Media', variancia: 'Varianza', teoria: 'teórica', obs: 'observada', binom: 'Binomial', normal: 'Normal' },
    ca: { boles: 'boles', mitjana: 'Mitjana', variancia: 'Variància', teoria: 'teòrica', obs: 'observada', binom: 'Binomial', normal: 'Normal' },
    en: { boles: 'balls', mitjana: 'Mean', variancia: 'Variance', teoria: 'theory', obs: 'observed', binom: 'Binomial', normal: 'Normal' },
  };
  const TX = TT[L] || TT.es;
  const arrel = document.getElementById('galton');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const canvas = $('#gl-canvas');
  const nf = (x, d = 2) => x.toLocaleString(LOC, { maximumFractionDigits: d, minimumFractionDigits: d });

  const E = { n: 10, p: 0.5, caselles: [], boles: [], cua: 0, total: 0, suma: 0, suma2: 0, veloc: 1, binom: true, normal: false };
  function zero() {
    E.caselles = new Array(E.n + 1).fill(0); E.boles = []; E.cua = 0; E.total = 0; E.suma = 0; E.suma2 = 0;
    pintaDades();
  }
  function comb(n, k) { let r = 1; for (let i = 1; i <= k; i++) r = r * (n - k + i) / i; return r; }
  const binom = k => comb(E.n, k) * Math.pow(E.p, k) * Math.pow(1 - E.p, E.n - k);

  // Una bola: el camí es la llista de decisions (0 esquerra, 1 dreta).
  function novaBola() {
    const cami = []; for (let i = 0; i < E.n; i++) cami.push(Math.random() < E.p ? 1 : 0);
    return { cami, t: 0 };
  }
  function cau(cami) {
    const k = cami.reduce((a, b) => a + b, 0);
    E.caselles[k]++; E.total++; E.suma += k; E.suma2 += k * k;
  }
  function deixa(q) { E.cua += q; arrenca(); }
  function deCop(q) {
    for (let i = 0; i < q; i++) cau(novaBola().cami);
    pintaDades(); dibuixa();
  }

  // ─── Geometria: depèn de l'amplada del llenç.
  let G = null;
  function geometria() {
    const dpr = window.devicePixelRatio || 1;
    const w = canvas.clientWidth, h = canvas.clientHeight;
    if (canvas.width !== Math.round(w * dpr) || canvas.height !== Math.round(h * dpr)) { canvas.width = Math.round(w * dpr); canvas.height = Math.round(h * dpr); }
    const dx = Math.min(w / (E.n + 2), 46);
    const altClaus = Math.min(h * 0.5, dx * 0.85 * (E.n + 1));
    const dy = altClaus / (E.n + 1);
    G = { w, h, dpr, dx, dy, cx: w / 2, y0: 24, peu: h - 22 };
    G.yFons = G.y0 + dy * (E.n + 0.6);
  }
  const posClau = (i, k) => [G.cx + (k - i / 2) * G.dx, G.y0 + i * G.dy];
  const xCasella = k => G.cx + (k - E.n / 2) * G.dx;

  // ─── Animació.
  let anim = null, darrer = 0, emissio = 0;
  function arrenca() { if (!anim) { darrer = performance.now(); anim = requestAnimationFrame(pas); } }
  function pas(ara) {
    const dt = Math.min(50, ara - darrer); darrer = ara;
    const T = 110 / E.veloc; // ms per fila
    emissio -= dt;
    while (E.cua > 0 && emissio <= 0) { E.boles.push(novaBola()); E.cua--; emissio += 40 / E.veloc; }
    if (E.cua === 0) emissio = Math.max(emissio, 0);
    let canvi = false;
    E.boles = E.boles.filter(b => {
      b.t += dt / T;
      if (b.t >= E.n + 1.5) { cau(b.cami); canvi = true; return false; }
      return true;
    });
    if (canvi) pintaDades();
    dibuixa();
    anim = E.boles.length || E.cua ? requestAnimationFrame(pas) : null;
  }
  function posBola(b) {
    const f = b.t;
    if (f < 1) { // de dalt fins a la primera clau
      const [x, y] = posClau(0, 0);
      return [x, G.y0 - G.dy * 0.9 + f * G.dy * 0.9 - G.dy * 0.35];
    }
    let i = Math.floor(f - 1), fr = f - 1 - i, k = 0;
    for (let j = 0; j < Math.min(i, E.n); j++) k += b.cami[j];
    if (i >= E.n) { // cau a la casella
      const x = xCasella(k), yi = G.y0 + E.n * G.dy - G.dy * 0.35;
      return [x, yi + Math.min(1, (f - 1 - E.n) / 0.5) * (G.yFons - yi + 6)];
    }
    const [x1, y1] = posClau(i, k), [x2, y2] = posClau(i + 1, k + b.cami[i]);
    const x = x1 + (x2 - x1) * fr;
    const y = y1 + (y2 - y1) * fr - G.dy * 0.35 - Math.sin(Math.PI * fr) * G.dy * 0.35;
    return [x, y];
  }

  function colors() {
    const cs = getComputedStyle(arrel);
    const v = (k, d) => cs.getPropertyValue(k).trim() || d;
    return { acc: v('--accent-ink', '#047857'), suau: v('--accent-soft', '#ecfdf5'), linia: v('--accent-line', '#a7f3d0'), txt: v('--text-soft', '#555'), feble: v('--text-faint', '#999'), vora: v('--border-strong', '#d0d0d0'), bola: '#c2410c', normal: '#6366f1' };
  }

  function dibuixa() {
    geometria();
    const c = canvas.getContext('2d'), C = colors();
    c.setTransform(G.dpr, 0, 0, G.dpr, 0, 0);
    c.clearRect(0, 0, G.w, G.h);
    // Les claus.
    c.fillStyle = C.vora;
    const r = Math.max(2, G.dx * 0.09);
    for (let i = 0; i < E.n; i++) for (let k = 0; k <= i; k++) {
      const [x, y] = posClau(i, k); c.beginPath(); c.arc(x, y, r, 0, 2 * Math.PI); c.fill();
    }
    // Les caselles i l'histograma.
    const alt = G.peu - G.yFons;
    const esperat = E.binom || E.normal ? Math.max(...Array.from({ length: E.n + 1 }, (_, k) => binom(k))) * E.total : 0;
    const maxim = Math.max(1, ...E.caselles, esperat);
    const esc = v => alt * v / maxim;
    c.strokeStyle = C.vora; c.lineWidth = 1;
    for (let k = 0; k <= E.n + 1; k++) {
      const x = xCasella(k) - G.dx / 2;
      c.beginPath(); c.moveTo(x, G.yFons - 4); c.lineTo(x, G.peu); c.stroke();
    }
    c.beginPath(); c.moveTo(xCasella(0) - G.dx / 2, G.peu); c.lineTo(xCasella(E.n) + G.dx / 2, G.peu); c.stroke();
    for (let k = 0; k <= E.n; k++) {
      const hgt = esc(E.caselles[k]);
      c.fillStyle = C.linia; c.fillRect(xCasella(k) - G.dx / 2 + 2, G.peu - hgt, G.dx - 4, hgt);
    }
    c.fillStyle = C.feble; c.font = `${Math.max(10, Math.min(13, G.dx * 0.32))}px Inter, sans-serif`; c.textAlign = 'center';
    for (let k = 0; k <= E.n; k++) c.fillText(k, xCasella(k), G.h - 6);
    // Les corbes: la binomial (punts) i la normal N(np, np(1−p)).
    if (E.total && E.binom) {
      c.strokeStyle = C.acc; c.fillStyle = C.acc; c.lineWidth = 2; c.beginPath();
      for (let k = 0; k <= E.n; k++) { const x = xCasella(k), y = G.peu - esc(binom(k) * E.total); k ? c.lineTo(x, y) : c.moveTo(x, y); }
      c.stroke();
      for (let k = 0; k <= E.n; k++) { c.beginPath(); c.arc(xCasella(k), G.peu - esc(binom(k) * E.total), 3, 0, 2 * Math.PI); c.fill(); }
    }
    if (E.total && E.normal) {
      const mu = E.n * E.p, s = Math.sqrt(E.n * E.p * (1 - E.p));
      c.strokeStyle = C.normal; c.lineWidth = 2; c.setLineDash([6, 4]); c.beginPath();
      const x0 = xCasella(0) - G.dx / 2, x1 = xCasella(E.n) + G.dx / 2;
      for (let x = x0; x <= x1; x += 2) {
        const k = (x - G.cx) / G.dx + E.n / 2;
        const f = Math.exp(-((k - mu) ** 2) / (2 * s * s)) / (s * Math.sqrt(2 * Math.PI));
        const y = G.peu - esc(f * E.total);
        x === x0 ? c.moveTo(x, y) : c.lineTo(x, y);
      }
      c.stroke(); c.setLineDash([]);
    }
    // Les boles que cauen.
    c.fillStyle = C.bola;
    const rb = Math.max(3, G.dx * 0.16);
    E.boles.forEach(b => { const [x, y] = posBola(b); c.beginPath(); c.arc(x, y, rb, 0, 2 * Math.PI); c.fill(); });
  }

  function pintaDades() {
    const mu = E.n * E.p, v = E.n * E.p * (1 - E.p);
    const m = E.total ? E.suma / E.total : null;
    const s2 = E.total > 1 ? (E.suma2 - E.total * m * m) / (E.total - 1) : null;
    $('#gl-total').textContent = E.total.toLocaleString(LOC);
    $('#gl-mitjana').innerHTML = `${m == null ? '—' : nf(m)} <span>${TX.teoria} np = ${nf(mu)}</span>`;
    $('#gl-var').innerHTML = `${s2 == null ? '—' : nf(s2)} <span>${TX.teoria} np(1−p) = ${nf(v)}</span>`;
    $('#gl-p-val').textContent = nf(E.p, 2);
    $('#gl-n-val').textContent = E.n;
  }

  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button'); if (!b || b.disabled) return;
    if (b.dataset.deixa) deixa(+b.dataset.deixa);
    else if (b.dataset.cop) deCop(+b.dataset.cop);
    else if (b.id === 'gl-zero') { zero(); dibuixa(); }
  });
  $('#gl-n').addEventListener('input', ev => { E.n = +ev.target.value; zero(); dibuixa(); });
  $('#gl-p').addEventListener('input', ev => { E.p = +ev.target.value; zero(); dibuixa(); });
  $('#gl-veloc').addEventListener('change', ev => { E.veloc = +ev.target.value; });
  $('#gl-binom').addEventListener('change', ev => { E.binom = ev.target.checked; dibuixa(); });
  $('#gl-normal').addEventListener('change', ev => { E.normal = ev.target.checked; dibuixa(); });
  window.addEventListener('resize', dibuixa);
  E.n = +$('#gl-n').value; E.p = +$('#gl-p').value;
  zero(); dibuixa();
})();
