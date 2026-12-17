// ─── LES CÒNIQUES, al racó «Jocs i curiositats» (/docencia/juegos/secciones-conicas/).
// El con d'Apol·loni: dos cons units pel vèrtex (les dues fulles) tallats per un pla.
// Segons la inclinació del pla respecte de la generatriu, el tall és una circumferència,
// una el·lipse, una paràbola o una hipèrbola; la hipèrbola talla les dues fulles i per
// això té dues branques. Es poden separar les peces, veure el tall en veritable magnitud
// i les esferes de Dandelin, que donen els focus.
(function () {
  'use strict';
  const L = (typeof document !== 'undefined' && document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { tipus: ['Circunferencia', 'Elipse', 'Parábola', 'Hipérbola'], tall: 'El corte', exc: 'Excentricidad', inc: 'Inclinación del plano', gen: 'Inclinación de la generatriz',
      el: s => `PF₁ + PF₂ = ${s}: la suma no cambia.`, pa: (a, b) => `PF = ${a} y distancia de P a la directriz = ${b}: son iguales.`, hi: s => `|PF₁ − PF₂| = ${s}: la diferencia no cambia.`, ci: s => `PO = ${s}: todos los puntos, a la misma distancia del centro.`,
      dir: 'directriz', vera: 'El corte, de frente' },
    ca: { tipus: ['Circumferència', 'El·lipse', 'Paràbola', 'Hipèrbola'], tall: 'El tall', exc: 'Excentricitat', inc: 'Inclinació del pla', gen: 'Inclinació de la generatriu',
      el: s => `PF₁ + PF₂ = ${s}: la suma no canvia.`, pa: (a, b) => `PF = ${a} i distància de P a la directriu = ${b}: són iguals.`, hi: s => `|PF₁ − PF₂| = ${s}: la diferència no canvia.`, ci: s => `PO = ${s}: tots els punts, a la mateixa distància del centre.`,
      dir: 'directriu', vera: 'El tall, de cara' },
    en: { tipus: ['Circle', 'Ellipse', 'Parabola', 'Hyperbola'], tall: 'The cut', exc: 'Eccentricity', inc: 'Tilt of the plane', gen: 'Tilt of the slant side',
      el: s => `PF₁ + PF₂ = ${s}: the sum stays the same.`, pa: (a, b) => `PF = ${a} and distance from P to the directrix = ${b}: they are equal.`, hi: s => `|PF₁ − PF₂| = ${s}: the difference stays the same.`, ci: s => `PO = ${s}: every point is the same distance from the centre.`,
      dir: 'directrix', vera: 'The cut, face on' },
  };
  const TX = TT[L] || TT.es;
  const H = 1.6, R = 0.55, ALFA = Math.atan(H / R) * 180 / Math.PI;   // l'angle de la generatriu amb la base
  const SIN_C = R / Math.hypot(R, H);                                     // sinus del semiangle del con

  // ── La geometria del tall. El pla passa per (0, 0, z0) i té normal n = (sin β, 0, cos β).
  function geo(bg, z0) {
    const b = bg * Math.PI / 180, sb = Math.sin(b), cb = Math.cos(b);
    const n = [sb, 0, cb], O = [0, 0, z0], e1 = [cb, 0, -sb], e2 = [0, 1, 0];
    const uv = p => [(p[0] - O[0]) * e1[0] + (p[2] - O[2]) * e1[2], p[1]];
    // Punts del tall a la superfície lateral (0 < s ≤ 1) i a la base.
    // Fulla de baix (f = 0): z = H(1 − s); fulla de dalt (f = 1): z = H(1 + s).
    const fulles = [[], []], bases = [[], []];
    for (let f = 0; f < 2; f++) for (let i = 0; i <= 720; i++) {
      const t = i / 720 * 2 * Math.PI, sg = f ? -1 : 1, d = H * cb - sg * R * sb * Math.cos(t);
      const s = Math.abs(d) > 1e-9 ? sg * (H - z0) * cb / d : -1;
      fulles[f].push(s > 0 && s <= 1 ? [s * R * Math.cos(t), s * R * Math.sin(t), H * (1 - sg * s)] : null);
    }
    if (sb > 1e-6) [0, 2 * H].forEach((zb, f) => { const x = (z0 - zb) * cb / sb; if (Math.abs(x) < R) { const y = Math.sqrt(R * R - x * x); bases[f].push([x, -y, zb], [x, y, zb]); } });
    const corba = fulles[0].concat([null], fulles[1]), base = bases[0].concat(bases[1]);
    // Les esferes de Dandelin: centre a l'eix, tangents al con i al pla.
    const esf = [];
    const c1 = (H * SIN_C + z0 * cb) / (SIN_C + cb); esf.push([c1, (H - c1) * SIN_C]);
    if (Math.abs(cb - SIN_C) > 1e-6) { const c2 = (z0 * cb - H * SIN_C) / (cb - SIN_C); esf.push([c2, Math.abs(H - c2) * SIN_C]); }
    const focus = esf.map(([c]) => [-(c - z0) * sb, 0]);
    return { b, sb, cb, n, O, e1, e2, uv, corba, base, fulles, bases, esf, focus };
  }
  function tipus(bg) { if (bg < 0.25) return 0; if (Math.abs(bg - ALFA) < 0.25) return 2; return bg < ALFA ? 1 : 3; }
  if (typeof module !== 'undefined') { module.exports = { geo, tipus, ALFA, H, R, SIN_C }; return; }

  const arrel = document.getElementById('coniques');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#cn-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 480;
  const E = { b: 35, z0: 1.0, sep: 0.22, yaw: -0.9, pitch: 0.35, dand: false, fase: 0, gira: true };

  const ad = (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]], es = (k, a) => [k * a[0], k * a[1], k * a[2]];
  const pe = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  // Retalla un polígon pel pla: torna la part del costat negatiu i la del positiu.
  function retalla(P, n, O) {
    const neg = [], pos = [], d = P.map(p => pe(n, [p[0] - O[0], p[1] - O[1], p[2] - O[2]]));
    for (let i = 0; i < P.length; i++) {
      const j = (i + 1) % P.length, a = P[i], b = P[j], da = d[i], db = d[j];
      (da <= 0 ? neg : pos).push(a);
      if ((da < 0 && db > 0) || (da > 0 && db < 0)) { const k = da / (da - db), q = ad(a, es(k, [b[0] - a[0], b[1] - a[1], b[2] - a[2]])); neg.push(q); pos.push(q); }
    }
    return [neg, pos];
  }
  const N = 64, M = 16, ESC = 132;
  function cares(g) {
    const F = [];
    for (const sg of [1, -1]) {
      const p = (s, t) => [s * R * Math.cos(t), s * R * Math.sin(t), H * (1 - sg * s)], zb = sg > 0 ? 0 : 2 * H;
      for (let i = 0; i < N; i++) for (let j = 0; j < M; j++) {
        const t0 = i / N * 2 * Math.PI, t1 = (i + 1) / N * 2 * Math.PI, s0 = j / M, s1 = (j + 1) / M, tm = (t0 + t1) / 2;
        const nn = [H * Math.cos(tm), H * Math.sin(tm), sg * R], l = Math.hypot(...nn);
        F.push({ P: [p(s0, t0), p(s1, t0), p(s1, t1), p(s0, t1)], n: es(1 / l, nn), k: 'lat' });
      }
      for (let i = 0; i < N; i++) { const t0 = i / N * 2 * Math.PI, t1 = (i + 1) / N * 2 * Math.PI; F.push({ P: [[0, 0, zb], [R * Math.cos(t1), R * Math.sin(t1), zb], [R * Math.cos(t0), R * Math.sin(t0), zb]], n: [0, 0, -sg], k: 'lat' }); }
    }
    // Cada cara es parteix en la peça de la base (−) i la del vèrtex (+).
    const out = [];
    for (const f of F) { const [a, b] = retalla(f.P, g.n, g.O); if (a.length > 2) out.push({ ...f, P: a, pc: 0 }); if (b.length > 2) out.push({ ...f, P: b, pc: 1 }); }
    // Les cares del tall (una per fulla): punts del tall ordenats per l'angle al pla.
    for (let f = 0; f < 2; f++) {
    const tp = g.fulles[f].filter(Boolean).concat(g.bases[f]);
    if (tp.length > 2) {
      const U = tp.map(g.uv), cu = U.reduce((s, q) => [s[0] + q[0] / U.length, s[1] + q[1] / U.length], [0, 0]);
      const ord = tp.map((q, i) => [Math.atan2(U[i][1] - cu[1], U[i][0] - cu[0]), q]).sort((a, b) => a[0] - b[0]).map(x => x[1]);
      const C = ad(g.O, ad(es(cu[0], g.e1), es(cu[1], g.e2)));
      for (let i = 0; i < ord.length; i++) { const T = [C, ord[i], ord[(i + 1) % ord.length]]; out.push({ P: T, n: g.n, k: 'tall', pc: 0 }); out.push({ P: T, n: es(-1, g.n), k: 'tall', pc: 1 }); }
    }
    }
    return out;
  }
  let G = null, FS = null;
  function refes() { G = geo(E.b, E.z0); FS = cares(G); estat(); }

  function proj(p) {
    const cy = Math.cos(E.yaw), sy = Math.sin(E.yaw), cp = Math.cos(E.pitch), sp = Math.sin(E.pitch);
    const x = p[0], y = p[1], z = p[2] - H;
    const X = x * cy - y * sy, Y = x * sy + y * cy, Yr = Y * cp - z * sp, Zr = Y * sp + z * cp;
    return [285 + X * ESC, CH / 2 - Zr * ESC, Yr];
  }
  const vdir = n => { const cy = Math.cos(E.yaw), sy = Math.sin(E.yaw), cp = Math.cos(E.pitch), sp = Math.sin(E.pitch); const Y = n[0] * sy + n[1] * cy; return Y * cp - n[2] * sp; };
  // La normal a l'espai de la vista (x a la dreta, y cap endins, z amunt) i una llum de dalt a l'esquerra.
  const vista = n => { const cy = Math.cos(E.yaw), sy = Math.sin(E.yaw), cp = Math.cos(E.pitch), sp = Math.sin(E.pitch); const X = n[0] * cy - n[1] * sy, Y = n[0] * sy + n[1] * cy; return [X, Y * cp - n[2] * sp, Y * sp + n[2] * cp]; };
  const LLUM = (() => { const l = [-0.55, -0.6, 0.6], k = Math.hypot(...l); return es(1 / k, l); })();
  function dibuixa() {
    const fosc = document.documentElement.dataset.theme === 'dark';
    cx.clearRect(0, 0, CW, CH);
    const off = es(E.sep, G.n), L3 = [];
    for (const f of FS) {
      if (vdir(f.n) > 0) continue;                      // cara d'esquena
      const P = f.pc ? f.P.map(q => ad(q, off)) : f.P, Q = P.map(proj);
      const llum = 0.42 + 0.68 * Math.max(0, pe(vista(f.n), LLUM));
      L3.push({ Q, z: Q.reduce((s, q) => s + q[2], 0) / Q.length, k: f.k, llum: Math.min(1.08, llum) });
    }
    if (E.dand) for (const [c, r] of G.esf) { const C = proj([0, 0, c]); if (c - r > -0.4 && c + r < 2 * H + 0.4) L3.push({ esf: true, C, r: r * ESC, z: C[2] }); }
    L3.sort((a, b) => b.z - a.z);
    for (const o of L3) {
      if (o.esf) {
        const gr = cx.createRadialGradient(o.C[0] - o.r * 0.35, o.C[1] - o.r * 0.35, o.r * 0.1, o.C[0], o.C[1], o.r);
        gr.addColorStop(0, 'rgba(180,210,255,0.95)'); gr.addColorStop(1, 'rgba(60,100,190,0.85)');
        cx.fillStyle = gr; cx.beginPath(); cx.arc(o.C[0], o.C[1], o.r, 0, 2 * Math.PI); cx.fill(); continue;
      }
      const base = o.k === 'tall' ? [238, 214, 160] : [128, 72, 44], k = o.k === 'tall' ? Math.max(0.92, o.llum) : o.llum;
      cx.globalAlpha = E.dand && o.k === 'lat' ? 0.38 : 1;
      cx.fillStyle = `rgb(${base.map(v => Math.min(255, Math.round(v * k))).join(',')})`; cx.strokeStyle = cx.fillStyle; cx.lineWidth = 0.6;
      cx.beginPath(); o.Q.forEach((q, i) => i ? cx.lineTo(q[0], q[1]) : cx.moveTo(q[0], q[1])); cx.closePath(); cx.fill(); cx.stroke();
    }
    cx.globalAlpha = 1;
    // La vora del tall, de color, a les dues peces.
    cx.strokeStyle = '#e76f51'; cx.lineWidth = 3.5; cx.lineJoin = 'round';
    for (const d of [[0, 0, 0], off]) {
      cx.beginPath(); let ini = false;
      for (const q of G.corba) { if (!q) { ini = false; continue; } const s = proj(ad(q, d)); ini ? cx.lineTo(s[0], s[1]) : cx.moveTo(s[0], s[1]); ini = true; }
      cx.stroke();
    }
    if (E.dand) for (const F of G.focus) { const p = ad(G.O, ad(es(F[0], G.e1), es(F[1], G.e2))), s = proj(p); cx.fillStyle = '#1d4ed8'; cx.beginPath(); cx.arc(s[0], s[1], 5, 0, 2 * Math.PI); cx.fill(); }
    vera(fosc);
  }

  // ── El tall en veritable magnitud, a la dreta, amb els focus i un punt P que hi corre.
  function vera(fosc) {
    const x0 = 590, y0 = 60, W = 290, Hh = 370;
    cx.fillStyle = fosc ? '#ddd' : '#333'; cx.font = '600 15px system-ui, sans-serif'; cx.textAlign = 'center';
    cx.fillText(TX.vera, x0 + W / 2, 30);
    const C = G.corba.map(q => q && G.uv(q)), B = G.base.map(G.uv);
    const pts = C.filter(Boolean).concat(B), tp = tipus(E.b);
    if (pts.length < 3) return;
    const fx = E.dand || tp ? G.focus.filter(f => Math.abs(f[0]) < 4) : [];
    const all = pts.concat(fx);
    const xs = all.map(p => p[0]), ys = all.map(p => p[1]);
    const mnx = Math.min(...xs), mxx = Math.max(...xs), mny = Math.min(...ys), mxy = Math.max(...ys);
    const S = Math.min(W / (mxy - mny + 1e-6), Hh / (mxx - mnx + 1e-6)) * 0.9;
    // u cap avall (de dalt del con cap a la base), v cap a la dreta.
    const T = p => [x0 + W / 2 + (p[1] - (mny + mxy) / 2) * S, y0 + Hh / 2 + (p[0] - (mnx + mxx) / 2) * S];
    // Regió (ordenada per angle) i vora.
    cx.fillStyle = fosc ? 'rgba(226,184,126,0.75)' : 'rgb(236,206,160)';
    for (let fl = 0; fl < 2; fl++) {
      const rp = G.fulles[fl].filter(Boolean).concat(G.bases[fl]).map(G.uv);
      if (rp.length < 3) continue;
      const cu = rp.reduce((s, q) => [s[0] + q[0] / rp.length, s[1] + q[1] / rp.length], [0, 0]);
      const ord = rp.slice().sort((a, b) => Math.atan2(a[1] - cu[1], a[0] - cu[0]) - Math.atan2(b[1] - cu[1], b[0] - cu[0]));
      cx.beginPath(); ord.forEach((q, i) => { const s = T(q); i ? cx.lineTo(...s) : cx.moveTo(...s); }); cx.closePath(); cx.fill();
    }
    cx.strokeStyle = '#e76f51'; cx.lineWidth = 3; cx.beginPath(); let ini = false;
    for (const q of C) { if (!q) { ini = false; continue; } const s = T(q); ini ? cx.lineTo(...s) : cx.moveTo(...s); ini = true; }
    cx.stroke();
    const f = (x, d) => x.toLocaleString(LOC, { maximumFractionDigits: d, minimumFractionDigits: d });
    // El punt P, que recorre la corba.
    const vals = C.map((q, i) => [q, i]).filter(x => x[0]);
    const P = vals[Math.floor(E.fase) % vals.length][0], sP = T(P);
    let txt = '';
    const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]);
    cx.lineWidth = 1.5; cx.strokeStyle = '#1d4ed8'; cx.fillStyle = '#1d4ed8';
    const punt = (q, et) => { const s = T(q); cx.beginPath(); cx.arc(s[0], s[1], 4.5, 0, 2 * Math.PI); cx.fill(); cx.font = '13px system-ui, sans-serif'; cx.textAlign = 'left'; cx.fillText(et, s[0] + 7, s[1] - 6); };
    const seg = q => { const s = T(q); cx.beginPath(); cx.moveTo(...sP); cx.lineTo(...s); cx.stroke(); };
    if (tp === 0) { const O = [-(0) , 0]; const c0 = [G.focus[0][0], 0]; seg(c0); punt(c0, 'O'); txt = TX.ci(f(dist(P, c0), 2)); }
    else if (tp === 1) { seg(G.focus[0]); seg(G.focus[1]); punt(G.focus[0], 'F₁'); punt(G.focus[1], 'F₂'); txt = TX.el(f(dist(P, G.focus[0]) + dist(P, G.focus[1]), 2)); }
    else if (tp === 2) {
      // La directriu: on el pla talla el pla de la circumferència de tangència de l'esfera de Dandelin.
      const [c] = G.esf[0], cos2 = 1 - SIN_C * SIN_C, zt = H + (c - H) * cos2, ud = (E.z0 - zt) / G.sb;
      const Fp = G.focus[0]; seg(Fp); punt(Fp, 'F');
      const a = [x0, T([ud, 0])[1]], b = [x0 + W, a[1]]; cx.setLineDash([5, 4]); cx.beginPath(); cx.moveTo(a[0], a[1]); cx.lineTo(b[0], b[1]); cx.stroke();
      const pd = T([ud, P[1]]); cx.beginPath(); cx.moveTo(...sP); cx.lineTo(...pd); cx.stroke(); cx.setLineDash([]);
      cx.font = '13px system-ui, sans-serif'; cx.textAlign = 'left'; cx.fillText(TX.dir, a[0] + 6, a[1] + 14);
      txt = TX.pa(f(dist(P, Fp), 2), f(Math.abs(P[0] - ud), 2));
    } else {
      seg(G.focus[0]); punt(G.focus[0], 'F₁');
      const F2 = G.focus[1]; if (Math.abs(F2[0]) < 4) { seg(F2); punt(F2, 'F₂'); } txt = TX.hi(f(Math.abs(dist(P, G.focus[0]) - dist(P, F2)), 2));
    }
    cx.fillStyle = '#e76f51'; cx.beginPath(); cx.arc(sP[0], sP[1], 5.5, 0, 2 * Math.PI); cx.fill();
    cx.fillStyle = fosc ? '#ddd' : '#333'; cx.font = '600 13px system-ui, sans-serif'; cx.textAlign = 'left'; cx.fillText('P', sP[0] + 8, sP[1] + 14);
    $('#cn-msg').textContent = txt;
  }
  function estat() {
    const tp = tipus(E.b), f = (x, d) => x.toLocaleString(LOC, { maximumFractionDigits: d, minimumFractionDigits: d });
    const e = tp === 2 ? 1 : Math.sin(E.b * Math.PI / 180) / Math.cos(Math.asin(SIN_C));
    $('#cn-dades').innerHTML = `<div><dt>${TX.tall}</dt><dd>${TX.tipus[tp]}</dd></div><div><dt>${TX.inc}</dt><dd>${f(E.b, 1)}°</dd></div><div><dt>${TX.gen}</dt><dd>${f(ALFA, 1)}°</dd></div><div><dt>${TX.exc}</dt><dd>${f(e, 2)}</dd></div>`;
    arrel.querySelectorAll('[data-tipus]').forEach(b => { const on = +b.dataset.tipus === tp; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    $('#cn-b').value = E.b; $('#cn-z').value = E.z0; $('#cn-b-val').textContent = f(E.b, 1) + '°';
  }
  const PRESETS = [[0, 0.75], [35, 1.0], [ALFA, 0.75], [80, 0.7]];
  arrel.addEventListener('click', ev => { const b = ev.target.closest('[data-tipus]'); if (b) { [E.b, E.z0] = PRESETS[+b.dataset.tipus]; refes(); } });
  $('#cn-b').addEventListener('input', ev => { E.b = +ev.target.value; if (Math.abs(E.b - ALFA) < 0.6) E.b = ALFA; refes(); });
  $('#cn-z').addEventListener('input', ev => { E.z0 = +ev.target.value; refes(); });
  $('#cn-sep').addEventListener('input', ev => { E.sep = +ev.target.value / 100; });
  $('#cn-dand').addEventListener('change', ev => { E.dand = ev.target.checked; });
  let ant = null;
  cv.addEventListener('pointerdown', ev => { ant = [ev.clientX, ev.clientY]; E.gira = false; cv.setPointerCapture(ev.pointerId); });
  cv.addEventListener('pointermove', ev => { if (!ant) return; E.yaw += (ev.clientX - ant[0]) * 0.01; E.pitch = Math.max(-0.2, Math.min(1.3, E.pitch + (ev.clientY - ant[1]) * 0.01)); ant = [ev.clientX, ev.clientY]; });
  cv.addEventListener('pointerup', () => { ant = null; });
  refes();
  (function bucle() {
    if (!document.hidden) { if (E.gira) E.yaw += 0.002; E.fase += 1.2; dibuixa(); }
    requestAnimationFrame(bucle);
  })();
})();
