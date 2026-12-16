// ─── EL TEOREMA DE LA GALERIA D'ART, al racó «Jocs i curiositats» (/docencia/juegos/galeria-arte/).
// Es posen vigilants dins d'un museu (un polígon) i es pinta el que veu cadascun.
// Amb ⌊n/3⌋ n'hi ha sempre prou (Chvátal, 1975). La demostració de Fisk triangula
// el polígon, en pinta els vèrtexs amb tres colors i posa vigilants al color menys usat.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { parets: 'Paredes (n)', prou: 'Siempre bastan ⌊n/3⌋', vig: 'Vigilantes', vist: 'Museo vigilado', tot: 'Todo el museo está vigilado.', falta: 'Aún hay rincones sin vigilar (en blanco). Toca dentro del museo para poner otro vigilante.', fisk: k => `Triangulamos y pintamos los vértices con tres colores, de modo que cada triángulo tenga uno de cada. El color menos usado tiene ${k} vértices: con un vigilante en cada uno, cada triángulo queda vigilado.` },
    ca: { parets: 'Parets (n)', prou: 'Sempre n\'hi ha prou amb ⌊n/3⌋', vig: 'Vigilants', vist: 'Museu vigilat', tot: 'Tot el museu està vigilat.', falta: 'Encara hi ha racons sense vigilar (en blanc). Toca dins del museu per posar-hi un altre vigilant.', fisk: k => `Triangulem i pintem els vèrtexs amb tres colors, de manera que cada triangle en tingui un de cada. El color menys usat té ${k} vèrtexs: amb un vigilant a cadascun, cada triangle queda vigilat.` },
    en: { parets: 'Walls (n)', prou: '⌊n/3⌋ are always enough', vig: 'Guards', vist: 'Museum guarded', tot: 'The whole museum is guarded.', falta: 'Some corners are still unguarded (in white). Tap inside the museum to add another guard.', fisk: k => `We triangulate and colour the vertices with three colours so that every triangle has one of each. The least used colour has ${k} vertices: with a guard on each one, every triangle is watched.` },
  };
  const TX = TT[L] || TT.es;
  const f = (x, d = 0) => x.toLocaleString(LOC, { minimumFractionDigits: d, maximumFractionDigits: d });
  const cr = (a, b, c) => (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]);
  function dins(P, x, y) { let c = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) { const a = P[i], b = P[j]; if ((a[1] > y) !== (b[1] > y) && x < (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]) + a[0]) c = !c; } return c; }
  // El segment g–p no travessa cap paret (tocar un vèrtex no compta com a tapar).
  function veu(P, g, p) {
    for (let i = 0; i < P.length; i++) {
      const a = P[i], b = P[(i + 1) % P.length];
      const d1 = cr(a, b, g), d2 = cr(a, b, p), d3 = cr(g, p, a), d4 = cr(g, p, b);
      if (((d1 > 1e-9 && d2 < -1e-9) || (d1 < -1e-9 && d2 > 1e-9)) && ((d3 > 1e-9 && d4 < -1e-9) || (d3 < -1e-9 && d4 > 1e-9))) return false;
    }
    return true;
  }
  // Polígon de visibilitat: raigs cap a cada vèrtex (i una mica a cada costat).
  function visibilitat(P, g) {
    const angs = [];
    for (const v of P) { const a = Math.atan2(v[1] - g[1], v[0] - g[0]); angs.push(a - 1e-4, a, a + 1e-4); }
    const pts = [];
    for (const a of angs) {
      const d = [Math.cos(a), Math.sin(a)]; let tmin = Infinity;
      for (let i = 0; i < P.length; i++) {
        const p = P[i], q = P[(i + 1) % P.length], e = [q[0] - p[0], q[1] - p[1]], den = d[0] * e[1] - d[1] * e[0];
        if (Math.abs(den) < 1e-12) continue;
        const t = ((p[0] - g[0]) * e[1] - (p[1] - g[1]) * e[0]) / den, u = ((p[0] - g[0]) * d[1] - (p[1] - g[1]) * d[0]) / den;
        if (t > 1e-9 && u >= -1e-9 && u <= 1 + 1e-9 && t < tmin) tmin = t;
      }
      if (tmin < Infinity) pts.push([a, [g[0] + d[0] * tmin, g[1] + d[1] * tmin]]);
    }
    return pts.sort((x, y) => x[0] - y[0]).map(x => x[1]);
  }
  const area = P => P.reduce((s, p, i) => { const q = P[(i + 1) % P.length]; return s + p[0] * q[1] - q[0] * p[1]; }, 0) / 2;
  // Triangulació per orelles i tres colors (el graf dual d'una triangulació és un arbre).
  function triangula(P) {
    let idx = P.map((_, i) => i); if (area(P) < 0) idx.reverse();
    const T = [];
    let guard = 0;
    while (idx.length > 3 && guard++ < 5000) {
      let fet = false;
      for (let k = 0; k < idx.length; k++) {
        const i = idx[(k + idx.length - 1) % idx.length], j = idx[k], l = idx[(k + 1) % idx.length];
        if (cr(P[i], P[j], P[l]) <= 1e-9) continue;
        if (idx.some(m => m !== i && m !== j && m !== l && cr(P[i], P[j], P[m]) >= 0 && cr(P[j], P[l], P[m]) >= 0 && cr(P[l], P[i], P[m]) >= 0)) continue;
        T.push([i, j, l]); idx.splice(k, 1); fet = true; break;
      }
      if (!fet) break;
    }
    if (idx.length === 3) T.push(idx.slice());
    return T;
  }
  function tresColors(P, T) {
    const c = new Array(P.length).fill(-1); if (!T.length) return c;
    [0, 1, 2].forEach(k => { c[T[0][k]] = k; });
    const fet = new Set([0]), cua = [0];
    while (cua.length) {
      const t = T[cua.shift()];
      T.forEach((u, ui) => {
        if (fet.has(ui)) return;
        const comuns = u.filter(v => t.includes(v)); if (comuns.length !== 2) return;
        const altre = u.find(v => !t.includes(v)); c[altre] = 3 - c[comuns[0]] - c[comuns[1]]; fet.add(ui); cua.push(ui);
      });
    }
    return c;
  }
  function pinta_(k) {
    const w = 740 / k, P = [];
    for (let i = 0; i < k; i++) {
      const xl = 80 + i * w, xr = xl + 0.62 * w;
      P.push(i === 0 ? [80, 470] : [xl, 390], [(xl + xr) / 2, 70], i === k - 1 ? [820, 470] : [xr, 390]);
    }
    return P;
  }
  const MUSEUS = {
    pinta: () => pinta_(5),
    ela: () => [[90, 70], [380, 70], [380, 300], [810, 300], [810, 470], [90, 470]],
    museu: () => [[80, 120], [260, 60], [330, 200], [470, 90], [600, 220], [760, 70], [820, 330], [640, 300], [700, 470], [450, 380], [300, 470], [200, 330], [110, 420]],
  };
  if (typeof module !== 'undefined') { module.exports = { triangula, tresColors, MUSEUS, visibilitat, veu, dins }; return; }

  const arrel = document.getElementById('galeria');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#ga-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 540;
  const E = { m: 'pinta', P: MUSEUS.pinta(), G: [], fisk: false, drag: -1, mogut: 0 };
  const COL = ['#e76f51', '#2a9d8f', '#e9c46a'];
  function cobertura() {
    let tot = 0, vist = 0; const P = E.P;
    for (let x = 4; x < CW; x += 9) for (let y = 4; y < CH; y += 9) {
      if (!dins(P, x, y)) continue; tot++;
      if (E.G.some(g => veu(P, g, [x, y]))) vist++;
    }
    return tot ? vist / tot : 0;
  }
  function pinta() {
    const dk = document.documentElement.dataset.theme === 'dark', P = E.P;
    cx.clearRect(0, 0, CW, CH);
    cx.beginPath(); P.forEach((p, i) => i ? cx.lineTo(...p) : cx.moveTo(...p)); cx.closePath();
    cx.fillStyle = dk ? '#1c1c1c' : '#ffffff'; cx.fill();
    cx.save(); cx.clip();
    for (const g of E.G) { const V = visibilitat(P, g); cx.beginPath(); V.forEach((p, i) => i ? cx.lineTo(...p) : cx.moveTo(...p)); cx.closePath(); cx.fillStyle = dk ? 'rgba(234,179,8,0.28)' : 'rgba(250,204,21,0.35)'; cx.fill(); }
    cx.restore();
    if (E.fisk) {
      const T = triangula(P), c = tresColors(P, T);
      cx.strokeStyle = dk ? '#777' : '#9ca3af'; cx.lineWidth = 1;
      for (const t of T) { cx.beginPath(); t.forEach((i, k) => k ? cx.lineTo(...P[i]) : cx.moveTo(...P[i])); cx.closePath(); cx.stroke(); }
      P.forEach((p, i) => { if (c[i] < 0) return; cx.fillStyle = COL[c[i]]; cx.beginPath(); cx.arc(p[0], p[1], 8, 0, 2 * Math.PI); cx.fill(); });
    }
    cx.beginPath(); P.forEach((p, i) => i ? cx.lineTo(...p) : cx.moveTo(...p)); cx.closePath();
    cx.strokeStyle = dk ? '#e5e5e5' : '#111'; cx.lineWidth = 4; cx.lineJoin = 'round'; cx.stroke();
    for (const g of E.G) { cx.fillStyle = '#1d4ed8'; cx.beginPath(); cx.arc(g[0], g[1], 10, 0, 2 * Math.PI); cx.fill(); cx.strokeStyle = '#fff'; cx.lineWidth = 2.5; cx.stroke(); }
    const n = P.length, c = cobertura();
    $('#ga-dades').innerHTML = `<div><dt>${TX.parets}</dt><dd>${n}</dd></div><div><dt>${TX.prou}</dt><dd>${Math.floor(n / 3)}</dd></div><div><dt>${TX.vig}</dt><dd>${E.G.length}</dd></div><div><dt>${TX.vist}</dt><dd>${f(100 * c, 0)} %</dd></div>`;
    const m = $('#ga-msg');
    if (E.fisk) { m.textContent = TX.fisk(E.G.length); m.className = 'kb-msg'; }
    else if (E.G.length) { const ok = c > 0.999; m.textContent = ok ? TX.tot : TX.falta; m.className = 'kb-msg ' + (ok ? 'ok' : ''); }
    else { m.textContent = TX.falta; m.className = 'kb-msg'; }
  }
  function fisk() {
    E.fisk = !E.fisk;
    if (E.fisk) {
      const T = triangula(E.P), c = tresColors(E.P, T), n = [0, 1, 2].map(k => c.filter(x => x === k).length);
      const k = n.indexOf(Math.min(...n));
      // Una mica cap a dins perquè el punt es vegi sobre el vèrtex.
      E.G = E.P.map((p, i) => [p, i]).filter(([, i]) => c[i] === k).map(([p]) => p.slice());
    } else E.G = [];
    $('#ga-fisk').classList.toggle('on', E.fisk); pinta();
  }
  const pt = ev => { const r = cv.getBoundingClientRect(); return [(ev.clientX - r.left) * CW / r.width, (ev.clientY - r.top) * CH / r.height]; };
  cv.addEventListener('pointerdown', ev => { const p = pt(ev); E.mogut = 0; E.drag = -1; let m = 24; E.G.forEach((g, i) => { const d = Math.hypot(g[0] - p[0], g[1] - p[1]); if (d < m) { m = d; E.drag = i; } }); cv.setPointerCapture(ev.pointerId); });
  cv.addEventListener('pointermove', ev => { if (E.drag < 0) return; const p = pt(ev); if (!dins(E.P, p[0], p[1])) return; E.G[E.drag] = p; E.mogut++; pinta(); });
  cv.addEventListener('pointerup', ev => {
    const p = pt(ev);
    if (E.drag >= 0) { if (E.mogut < 2) E.G.splice(E.drag, 1); E.drag = -1; if (E.fisk) { E.fisk = false; $('#ga-fisk').classList.remove('on'); } pinta(); return; }
    if (dins(E.P, p[0], p[1])) { if (E.fisk) { E.fisk = false; $('#ga-fisk').classList.remove('on'); } E.G.push(p); pinta(); }
  });
  $('#ga-fisk').addEventListener('click', fisk);
  $('#ga-esborra').addEventListener('click', () => { E.G = []; E.fisk = false; $('#ga-fisk').classList.remove('on'); pinta(); });
  function marca() { arrel.querySelectorAll('[data-m]').forEach(b => { const on = b.dataset.m === E.m; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); }); }
  arrel.querySelectorAll('[data-m]').forEach(b => b.addEventListener('click', () => { E.m = b.dataset.m; E.P = MUSEUS[E.m](); E.G = []; E.fisk = false; $('#ga-fisk').classList.remove('on'); marca(); pinta(); }));
  new MutationObserver(pinta).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  marca(); pinta();
})();
