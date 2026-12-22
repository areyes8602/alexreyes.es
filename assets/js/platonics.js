// ─── ELS SÒLIDS PLATÒNICS, al racó «Jocs i curiositats» (/docencia/juegos/solidos-platonicos/).
// Els cinc sòlids en 3D (es giren arrossegant), amb vèrtexs, arestes i cares (V − A + C = 2)
// i el seu dual. A sota, per què només n'hi ha cinc: quants polígons caben al voltant d'un vèrtex.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const TT = {
    es: { v: 'Vértices', a: 'Aristas', c: 'Caras', cara: 'Cada cara', perv: 'Caras en cada vértice', euler: 'V − A + C', costats: n => ({ 3: 'triángulo', 4: 'cuadrado', 5: 'pentágono', 6: 'hexágono' })[n],
      suma: (k, n, s) => `${k} ${({ 3: 'triángulos', 4: 'cuadrados', 5: 'pentágonos', 6: 'hexágonos' })[n]}: ${s}°`, ok: nom => `Menos de 360°: se puede cerrar. Es el vértice del ${nom}.`, pla: 'Exactamente 360°: queda plano, es un mosaico, no un sólido.', massa: 'Más de 360°: no caben sin solaparse.', poc: 'Con menos de tres caras no se forma ningún vértice.',
      noms: { tetra: 'tetraedro', cub: 'cubo', octa: 'octaedro', dodeca: 'dodecaedro', icosa: 'icosaedro' } },
    ca: { v: 'Vèrtexs', a: 'Arestes', c: 'Cares', cara: 'Cada cara', perv: 'Cares a cada vèrtex', euler: 'V − A + C', costats: n => ({ 3: 'triangle', 4: 'quadrat', 5: 'pentàgon', 6: 'hexàgon' })[n],
      suma: (k, n, s) => `${k} ${({ 3: 'triangles', 4: 'quadrats', 5: 'pentàgons', 6: 'hexàgons' })[n]}: ${s}°`, ok: nom => `Menys de 360°: es pot tancar. És el vèrtex del ${nom}.`, pla: 'Exactament 360°: queda pla, és un mosaic, no un sòlid.', massa: 'Més de 360°: no hi caben sense encavalcar-se.', poc: 'Amb menys de tres cares no es forma cap vèrtex.',
      noms: { tetra: 'tetraedre', cub: 'cub', octa: 'octaedre', dodeca: 'dodecaedre', icosa: 'icosaedre' } },
    en: { v: 'Vertices', a: 'Edges', c: 'Faces', cara: 'Each face', perv: 'Faces at each vertex', euler: 'V − E + F', costats: n => ({ 3: 'triangle', 4: 'square', 5: 'pentagon', 6: 'hexagon' })[n],
      suma: (k, n, s) => `${k} ${({ 3: 'triangles', 4: 'squares', 5: 'pentagons', 6: 'hexagons' })[n]}: ${s}°`, ok: nom => `Less than 360°: it can close up. It is the vertex of the ${nom}.`, pla: 'Exactly 360°: it lies flat, a tiling, not a solid.', massa: 'More than 360°: they do not fit without overlapping.', poc: 'With fewer than three faces there is no vertex.',
      noms: { tetra: 'tetrahedron', cub: 'cube', octa: 'octahedron', dodeca: 'dodecahedron', icosa: 'icosahedron' } },
  };
  const TX = TT[L] || TT.es;
  const FI = (1 + Math.sqrt(5)) / 2;
  const perm = (a, b, c) => [[a, b, c], [b, c, a], [c, a, b]];
  const signes = (v, mask) => { const out = [[]]; for (let i = 0; i < 3; i++) { const n = []; for (const o of out) { n.push(o.concat([v[i]])); if (mask[i] && v[i] !== 0) n.push(o.concat([-v[i]])); } out.length = 0; out.push(...n); } return out; };
  const VERT = {
    tetra: [[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]],
    cub: signes([1, 1, 1], [1, 1, 1]),
    octa: [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]],
    icosa: perm(0, 1, FI).flatMap(v => signes(v, [1, 1, 1])),
    dodeca: signes([1, 1, 1], [1, 1, 1]).concat(perm(0, 1 / FI, FI).flatMap(v => signes(v, [1, 1, 1]))),
  };
  const re = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], pe = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  const vx = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const norm = a => { const n = Math.hypot(...a); return a.map(x => x / n); };
  // Cares d'un políedre convex: plans per tres vèrtexs que deixen tots els altres a un costat.
  function cares(V) {
    const vist = new Set(), F = [];
    for (let i = 0; i < V.length; i++) for (let j = i + 1; j < V.length; j++) for (let k = j + 1; k < V.length; k++) {
      let n = vx(re(V[j], V[i]), re(V[k], V[i])); if (Math.hypot(...n) < 1e-9) continue; n = norm(n);
      let d = pe(n, V[i]); if (d < 0) { n = n.map(x => -x); d = -d; }
      if (V.some(p => pe(n, p) > d + 1e-6)) continue;
      const clau = n.map(x => Math.round(x * 1e4) || 0).join(','); if (vist.has(clau)) continue; vist.add(clau);
      const ids = V.map((p, q) => q).filter(q => Math.abs(pe(n, V[q]) - d) < 1e-6);
      const c = ids.reduce((s, q) => s.map((x, r) => x + V[q][r] / ids.length), [0, 0, 0]);
      const u = norm(re(V[ids[0]], c)), w = vx(n, u);
      ids.sort((a, b) => Math.atan2(pe(re(V[a], c), w), pe(re(V[a], c), u)) - Math.atan2(pe(re(V[b], c), w), pe(re(V[b], c), u)));
      F.push({ ids, n, c });
    }
    return F;
  }
  const SOL = {};
  for (const k in VERT) { const V = VERT[k].map(v => { const r = Math.hypot(...VERT[k][0]); return v.map(x => x / r); }); const F = cares(V); const A = F.reduce((s, f) => s + f.ids.length, 0) / 2; SOL[k] = { V, F, A, p: F[0].ids.length, q: 2 * A / V.length }; }
  if (typeof module !== 'undefined') { module.exports = { SOL }; return; }

  const arrel = document.getElementById('platonics');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#pl-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 460;
  const vc = $('#pl-vx'), vxc = vc.getContext('2d'); const VW = vc.width = 900, VH = vc.height = 300;
  const DUAL = { tetra: 'tetra', cub: 'octa', octa: 'cub', dodeca: 'icosa', icosa: 'dodeca' };
  const COLS = { tetra: '#e76f51', cub: '#2a9d8f', octa: '#e9c46a', dodeca: '#8ecae6', icosa: '#b392ac' };
  const E = { s: 'cub', yaw: 0.6, pitch: 0.45, gir: true, dual: false, vn: 3, vk: 3, op: 0.4 };

  function proj(p, S, X0, Y0) {
    const cy = Math.cos(E.yaw), sy = Math.sin(E.yaw), cp = Math.cos(E.pitch), sp = Math.sin(E.pitch);
    const x = p[0] * cy - p[1] * sy, y = p[0] * sy + p[1] * cy, z = p[2];
    const y2 = y * cp - z * sp, z2 = y * sp + z * cp;
    const k = S / (4 + y2 * 0.6); // el que és més lluny, més petit
    return [X0 + x * k, Y0 - z2 * k, y2];
  }
  function solid(nom, S, alfa) {
    const d = document.documentElement.dataset.theme === 'dark';
    const { V, F } = SOL[nom], Q = V.map(v => proj(v, S, CW / 2, CH / 2));
    const cyy = Math.cos(E.yaw), syy = Math.sin(E.yaw), cp = Math.cos(E.pitch), sp = Math.sin(E.pitch);
    const cs = F.map(f => {
      const ny = f.n[0] * syy + f.n[1] * cyy, nz = f.n[2], n2 = [f.n[0] * cyy - f.n[1] * syy, ny * cp - nz * sp, ny * sp + nz * cp];
      return { f, n2, davant: -n2[1] * 4 / 0.6 > pe(f.n, f.c) }; // l'ull és a y = −4/0,6
    });
    // Primer les cares del darrere (arestes discontínues) i a sobre les del davant.
    for (const dv of [false, true]) for (const { f, n2, davant } of cs) {
      if (davant !== dv) continue;
      cx.beginPath(); f.ids.forEach((i, j) => j ? cx.lineTo(Q[i][0], Q[i][1]) : cx.moveTo(Q[i][0], Q[i][1])); cx.closePath();
      const b = 0.45 + 0.55 * Math.max(0, Math.abs(n2[1]) * 0.6 + n2[2] * 0.6 + n2[0] * -0.3);
      const hex = COLS[nom], r = parseInt(hex.slice(1, 3), 16), g = parseInt(hex.slice(3, 5), 16), bl = parseInt(hex.slice(5, 7), 16);
      cx.fillStyle = `rgba(${Math.round(r * b)},${Math.round(g * b)},${Math.round(bl * b)},${alfa})`; cx.fill();
      cx.strokeStyle = d ? 'rgba(255,255,255,.75)' : 'rgba(0,0,0,.65)'; cx.lineWidth = dv ? 2 : 1.4; cx.setLineDash(dv ? [] : [6, 5]);
      if (dv || alfa < 1) cx.stroke(); cx.setLineDash([]);
    }
  }
  function dibuixa() {
    cx.clearRect(0, 0, CW, CH);
    if (E.dual) {
      // El dual: vèrtexs als centres de les cares, dibuixat per dins amb només arestes.
      solid(E.s, 720, Math.min(E.op, 0.6));
      const D = DUAL[E.s];
      // Orientació correcta del dual: centres de les cares del sòlid de partida.
      const C = SOL[E.s].F.map(f => f.c), Q = C.map(v => proj(v, 720, CW / 2, CH / 2));
      const d = document.documentElement.dataset.theme === 'dark';
      cx.strokeStyle = d ? '#fff' : '#111'; cx.lineWidth = 2.2;
      // Dues cares veïnes (comparteixen aresta) → els seus centres s'uneixen.
      const Fs = SOL[E.s].F;
      for (let i = 0; i < Fs.length; i++) for (let j = i + 1; j < Fs.length; j++) if (Fs[i].ids.filter(x => Fs[j].ids.includes(x)).length === 2) { cx.beginPath(); cx.moveTo(Q[i][0], Q[i][1]); cx.lineTo(Q[j][0], Q[j][1]); cx.stroke(); }
      cx.fillStyle = COLS[D]; for (const q of Q) { cx.beginPath(); cx.arc(q[0], q[1], 5, 0, 2 * Math.PI); cx.fill(); }
    } else solid(E.s, 720, E.op);
  }
  function dades() {
    const s = SOL[E.s];
    $('#pl-dades').innerHTML = `<div><dt>${TX.v}</dt><dd>${s.V.length}</dd></div><div><dt>${TX.a}</dt><dd>${s.A}</dd></div><div><dt>${TX.c}</dt><dd>${s.F.length}</dd></div><div><dt>${TX.euler}</dt><dd>${s.V.length} − ${s.A} + ${s.F.length} = ${s.V.length - s.A + s.F.length}</dd></div><div><dt>${TX.cara}</dt><dd>${TX.costats(s.p)}</dd></div><div><dt>${TX.perv}</dt><dd>${s.q}</dd></div>`;
    arrel.querySelectorAll('[data-s]').forEach(b => { const on = b.dataset.s === E.s; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    $('#pl-dual').classList.toggle('on', E.dual);
  }
  // ── Per què només cinc: k polígons regulars de n costats al voltant d'un vèrtex, desplegats al pla.
  function vertex() {
    const d = document.documentElement.dataset.theme === 'dark';
    vxc.clearRect(0, 0, VW, VH);
    const n = E.vn, k = E.vk, ang = 180 - 360 / n, suma = k * ang, X0 = VW / 2, Y0 = VH / 2, Lc = 110;
    let a0 = -Math.PI / 2;
    for (let i = 0; i < k; i++) {
      // Polígon amb un vèrtex a l'origen i dues arestes als angles a0 i a0 + angle interior.
      const P = [[0, 0]]; let dir = a0, p = [0, 0];
      for (let j = 0; j < n - 1; j++) { p = [p[0] + Lc * Math.cos(dir), p[1] + Lc * Math.sin(dir)]; P.push(p); dir += 2 * Math.PI / n; }
      vxc.beginPath(); P.forEach(([x, y], j) => j ? vxc.lineTo(X0 + x, Y0 + y) : vxc.moveTo(X0 + x, Y0 + y)); vxc.closePath();
      const sobra = suma > 360 && i === k - 1;
      vxc.fillStyle = sobra ? 'rgba(220,38,38,.35)' : (i % 2 ? (d ? '#3c8f7c' : '#8ecae6') : (d ? '#2b6f60' : '#2a9d8f')); vxc.fill();
      vxc.strokeStyle = d ? '#eee' : '#14524a'; vxc.lineWidth = 2; vxc.stroke();
      a0 += ang * Math.PI / 180;
    }
    // El que falta fins a 360°.
    if (suma < 360) { vxc.fillStyle = d ? 'rgba(240,180,90,.35)' : 'rgba(234,88,12,.2)'; vxc.beginPath(); vxc.moveTo(X0, Y0); vxc.arc(X0, Y0, 70, a0, -Math.PI / 2 + 2 * Math.PI); vxc.closePath(); vxc.fill(); }
    const nom = { '3,3': 'tetra', '3,4': 'octa', '3,5': 'icosa', '4,3': 'cub', '5,3': 'dodeca' }[`${n},${k}`];
    $('#pl-vmsg').textContent = TX.suma(k, n, Math.round(suma)) + '. ' + (k < 3 ? TX.poc : suma < 360 - 1e-9 ? TX.ok(TX.noms[nom]) : Math.abs(suma - 360) < 1e-9 ? TX.pla : TX.massa);
    $('#pl-vmsg').className = 'kb-msg' + (k >= 3 && suma < 360 - 1e-9 ? ' ok' : '');
    arrel.querySelectorAll('[data-vn]').forEach(b => { const on = +b.dataset.vn === n; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    $('#pl-vk-val').textContent = k;
  }
  let ant = null;
  cv.addEventListener('pointerdown', ev => { ant = [ev.clientX, ev.clientY]; E.gir = false; cv.setPointerCapture(ev.pointerId); });
  cv.addEventListener('pointermove', ev => { if (!ant) return; E.yaw += (ev.clientX - ant[0]) * 0.01; E.pitch = Math.max(-1.4, Math.min(1.4, E.pitch + (ev.clientY - ant[1]) * 0.01)); ant = [ev.clientX, ev.clientY]; dibuixa(); });
  cv.addEventListener('pointerup', () => { ant = null; });
  (function gira() { if (E.gir && !document.hidden) { E.yaw += 0.004; dibuixa(); } requestAnimationFrame(gira); })();
  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button'); if (!b) return;
    if (b.dataset.s) { E.s = b.dataset.s; dades(); dibuixa(); }
    else if (b.id === 'pl-dual') { E.dual = !E.dual; dades(); dibuixa(); }
    else if (b.dataset.vn) { E.vn = +b.dataset.vn; vertex(); }
  });
  // L'opacitat de les cares: d'entrada, translúcides, perquè es vegi el fons.
  { const l = document.createElement('label'); l.className = 'dn-camp'; l.innerHTML = `${{ es: 'Opacidad', ca: 'Opacitat', en: 'Opacity' }[L] || 'Opacidad'} <input type="range" min="0" max="100" step="5" value="${E.op * 100}">`;
    l.querySelector('input').addEventListener('input', ev => { E.op = ev.target.value / 100; dibuixa(); }); $('#pl-dual').parentNode.appendChild(l); }
  $('#pl-vk').addEventListener('input', ev => { E.vk = +ev.target.value; vertex(); });
  dades(); dibuixa(); vertex();
})();
