// ─── LES TRES CASES I ELS TRES SUBMINISTRAMENTS, al racó «Jocs i curiositats» (/docencia/juegos/tres-casas/).
// Unir cada casa amb l'aigua, la llum i el gas sense que cap línia en creui una altra.
// És el graf K3,3: al pla no es pot (amb la fórmula d'Euler), però al tor sí. El tor
// es dibuixa com un rectangle amb les vores oposades enganxades, repetit al voltant.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const TT = {
    es: { cases: ['Casa 1', 'Casa 2', 'Casa 3'], subs: ['Agua', 'Luz', 'Gas'], unions: 'Conexiones', ajuda: 'Dibuja una línea de una casa a un suministro sin soltar el dedo. Ninguna línea puede cruzar otra.', ajudaT: 'Ahora en un toro: lo que sale por un borde entra por el opuesto (por eso se ve repetido alrededor). Dibuja igual, también a través de los bordes.', creu: 'Esa línea cruza otra. Prueba por otro camino.', mal: 'Una línea tiene que ir de una casa a un suministro.', ja: 'Esa conexión ya está hecha.', passa: 'La línea pasa por encima de otra casa o suministro.', vuit: 'Llevas 8. La novena es imposible en el plano, por mucho que lo intentes (mira por qué abajo). Prueba en el toro.', fi: '¡Las 9 sin cruces! En un toro sí se puede.', bo: 'Bien.' },
    ca: { cases: ['Casa 1', 'Casa 2', 'Casa 3'], subs: ['Aigua', 'Llum', 'Gas'], unions: 'Connexions', ajuda: 'Dibuixa una línia d\'una casa a un subministrament sense aixecar el dit. Cap línia no en pot creuar una altra.', ajudaT: 'Ara en un tor: el que surt per una vora entra per l\'oposada (per això es veu repetit al voltant). Dibuixa igual, també a través de les vores.', creu: 'Aquesta línia en creua una altra. Prova per un altre camí.', mal: 'Una línia ha d\'anar d\'una casa a un subministrament.', ja: 'Aquesta connexió ja està feta.', passa: 'La línia passa per sobre d\'una altra casa o subministrament.', vuit: 'En portes 8. La novena és impossible al pla, per molt que ho intentis (mira per què a sota). Prova-ho al tor.', fi: 'Les 9 sense creuaments! En un tor sí que es pot.', bo: 'Bé.' },
    en: { cases: ['House 1', 'House 2', 'House 3'], subs: ['Water', 'Power', 'Gas'], unions: 'Connections', ajuda: 'Draw a line from a house to a utility without lifting your finger. No line may cross another.', ajudaT: 'Now on a torus: what leaves through one edge comes in through the opposite one (that is why it is repeated around). Draw the same way, across the edges too.', creu: 'That line crosses another one. Try another route.', mal: 'A line must go from a house to a utility.', ja: 'That connection is already made.', passa: 'The line goes over another house or utility.', vuit: 'You have 8. The ninth is impossible on the plane, however hard you try (see why below). Try the torus.', fi: 'All 9 with no crossings! On a torus it can be done.', bo: 'Good.' },
  };
  const TX = TT[L] || TT.es;
  const cr = (a, b, c) => (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]);
  const talla = (a, b, c, d) => cr(c, d, a) * cr(c, d, b) < 0 && cr(a, b, c) * cr(a, b, d) < 0;
  const dSeg = (p, a, b) => { const vx = b[0] - a[0], vy = b[1] - a[1], l = vx * vx + vy * vy, t = l ? Math.max(0, Math.min(1, ((p[0] - a[0]) * vx + (p[1] - a[1]) * vy) / l)) : 0; return Math.hypot(p[0] - a[0] - t * vx, p[1] - a[1] - t * vy); };
  // Al tor (W×H), els segments es comparen amb les 9 còpies de l'altre.
  const OFF = [-1, 0, 1].flatMap(i => [-1, 0, 1].map(j => [i, j]));
  const redueix = (s, W, H) => { const dx = Math.floor(s[0][0] / W) * W, dy = Math.floor(s[0][1] / H) * H; return [[s[0][0] - dx, s[0][1] - dy], [s[1][0] - dx, s[1][1] - dy]]; };
  function creuen(S, T, W, H) {
    if (W) { S = S.map(s => redueix(s, W, H)); T = T.map(t => redueix(t, W, H)); }
    for (const s of S) for (const t of T) {
      if (!W) { if (talla(s[0], s[1], t[0], t[1])) return true; continue; }
      for (const [i, j] of OFF) { const u = [[t[0][0] + i * W, t[0][1] + j * H], [t[1][0] + i * W, t[1][1] + j * H]]; if (talla(s[0], s[1], u[0], u[1])) return true; }
    }
    return false;
  }
  // Treu els trossos de la línia a menys de R dels seus extrems i la parteix en segments.
  function retalla(pts, a, b, R) {
    const lluny = p => Math.hypot(p[0] - a[0], p[1] - a[1]) > R && Math.hypot(p[0] - b[0], p[1] - b[1]) > R;
    const q = pts.filter(lluny), S = [];
    for (let i = 1; i < q.length; i++) S.push([q[i - 1], q[i]]);
    return S;
  }
  // Solució al tor (rectangle 450×300): cada línia, recta cap a una còpia del subministrament.
  const NODES = [[75, 80], [225, 80], [375, 80], [75, 220], [225, 220], [375, 220]];
  const SOL = [[0, 3, [0, -1]], [0, 4, [0, -1]], [0, 5, [-1, -1]], [1, 3, [0, 0]], [1, 4, [0, -1]], [1, 5, [0, -1]], [2, 3, [1, 0]], [2, 4, [0, 0]], [2, 5, [0, -1]]];
  if (typeof module !== 'undefined') { module.exports = { talla, creuen, retalla, dSeg, NODES, SOL, OFF }; return; }

  const arrel = document.getElementById('cases');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#cs-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 600;
  const R = 26, TW = 450, TH = 300, OX = (CW - TW) / 2, OY = (CH - TH) / 2;
  const PLA = [[230, 150], [450, 150], [670, 150], [230, 450], [450, 450], [670, 450]];
  const E = { tab: 'pla', L: [], traç: null, msg: null, ok: false };
  const tor = () => E.tab === 'tor';
  // Coordenades: al pla, les del canvas; al tor, relatives al rectangle central.
  const nodes = () => tor() ? NODES : PLA;
  function copies(p) { if (!tor()) return [p]; const o = []; for (const [i, j] of OFF.concat([[-2, 0], [2, 0], [-2, -1], [2, 1], [-2, 1], [2, -1]])) o.push([p[0] + i * TW, p[1] + j * TH]); return o; }
  const aCanvas = p => tor() ? [p[0] + OX, p[1] + OY] : p;
  function mesProper(p) {
    let best = null, d = R + 10;
    nodes().forEach((n, k) => copies(n).forEach(c => { const e = Math.hypot(c[0] - p[0], c[1] - p[1]); if (e < d) { d = e; best = { k, c }; } }));
    return best;
  }
  const COL = ['#e76f51', '#e9c46a', '#2a9d8f'], COLS = ['#3b82f6', '#f59e0b', '#ef4444'];
  function icona(k, x, y, dk) {
    cx.save(); cx.translate(x, y); if (!tor()) cx.scale(1.35, 1.35);
    if (k < 3) {
      cx.fillStyle = dk ? '#cbd5e1' : '#334155'; cx.beginPath(); cx.moveTo(-20, -2); cx.lineTo(0, -22); cx.lineTo(20, -2); cx.closePath(); cx.fill();
      cx.fillRect(-15, -3, 30, 22); cx.fillStyle = dk ? '#1d1d1f' : '#fff'; cx.fillRect(-5, 6, 10, 13);
    } else {
      cx.fillStyle = COLS[k - 3]; cx.beginPath(); cx.arc(0, 0, 21, 0, 2 * Math.PI); cx.fill();
      cx.fillStyle = '#fff'; cx.font = '700 17px system-ui, sans-serif'; cx.textAlign = 'center'; cx.textBaseline = 'middle';
      cx.fillText(TX.subs[k - 3].slice(0, 1), 0, 1);
    }
    cx.restore();
  }
  function linia(pts, col, w) {
    cx.strokeStyle = col; cx.lineWidth = w; cx.lineJoin = 'round'; cx.lineCap = 'round';
    const desp = tor() ? OFF.concat([[-2, 0], [2, 0], [-2, -1], [2, 1], [-2, 1], [2, -1]]) : [[0, 0]];
    for (const [i, j] of desp) { cx.beginPath(); pts.forEach((p, k) => { const q = aCanvas([p[0] + i * TW, p[1] + j * TH]); k ? cx.lineTo(...q) : cx.moveTo(...q); }); cx.stroke(); }
  }
  function pinta() {
    const dk = document.documentElement.dataset.theme === 'dark';
    cx.clearRect(0, 0, CW, CH);
    if (tor()) {
      cx.fillStyle = dk ? 'rgba(255,255,255,0.03)' : 'rgba(0,0,0,0.025)'; cx.fillRect(0, 0, CW, CH);
      cx.fillStyle = dk ? '#1d1d1f' : '#fff'; cx.fillRect(OX, OY, TW, TH);
      cx.strokeStyle = dk ? '#555' : '#ccc'; cx.lineWidth = 1; cx.setLineDash([6, 6]);
      for (let x = OX % TW; x < CW; x += TW) { cx.beginPath(); cx.moveTo(x, 0); cx.lineTo(x, CH); cx.stroke(); }
      for (let y = OY % TH; y < CH; y += TH) { cx.beginPath(); cx.moveTo(0, y); cx.lineTo(CW, y); cx.stroke(); }
      cx.setLineDash([]);
      cx.strokeStyle = dk ? '#7dd3c0' : '#0f766e'; cx.lineWidth = 3; cx.strokeRect(OX, OY, TW, TH);
    }
    E.L.forEach(l => linia(l.pts, COL[l.a], 5));
    if (E.traç) linia(E.traç.pts, dk ? '#aaa' : '#888', 4);
    nodes().forEach((n, k) => copies(n).forEach(c => { const q = aCanvas(c); if (q[0] > -30 && q[0] < CW + 30 && q[1] > -30 && q[1] < CH + 30) icona(k, q[0], q[1], dk); }));
    if (tor()) { cx.fillStyle = dk ? 'rgba(20,20,22,0.55)' : 'rgba(255,255,255,0.55)'; cx.fillRect(0, 0, CW, OY); cx.fillRect(0, OY + TH, CW, CH); cx.fillRect(0, OY, OX, TH); cx.fillRect(OX + TW, OY, CW, TH); }
  }
  function info() {
    const m = $('#cs-msg'), n = E.L.length;
    $('#cs-dades').innerHTML = `<div><dt>${TX.unions}</dt><dd>${n} / 9</dd></div>`;
    if (E.msg) { m.textContent = E.msg; m.className = 'kb-msg ko'; }
    else if (n === 9) { m.textContent = TX.fi; m.className = 'kb-msg ok'; }
    else if (n === 8 && !tor()) { m.textContent = TX.vuit; m.className = 'kb-msg'; }
    else { m.textContent = tor() ? TX.ajudaT : TX.ajuda; m.className = 'kb-msg'; }
  }
  const punt = ev => { const r = cv.getBoundingClientRect(), p = [(ev.clientX - r.left) * CW / r.width, (ev.clientY - r.top) * CH / r.height]; return tor() ? [p[0] - OX, p[1] - OY] : p; };
  cv.addEventListener('pointerdown', ev => {
    const p = punt(ev), n = mesProper(p); if (!n) return;
    E.traç = { de: n, pts: [n.c] }; E.msg = null; cv.setPointerCapture(ev.pointerId); pinta();
  });
  cv.addEventListener('pointermove', ev => {
    if (!E.traç) return; const p = punt(ev), u = E.traç.pts[E.traç.pts.length - 1];
    if (Math.hypot(p[0] - u[0], p[1] - u[1]) > 6) { E.traç.pts.push(p); pinta(); }
  });
  function prova(t, fi) {
    const a = t.de, b = fi;
    if (!b || (a.k < 3) === (b.k < 3)) return TX.mal;
    const casa = a.k < 3 ? a.k : b.k, sub = a.k < 3 ? b.k : a.k;
    if (E.L.some(l => l.a === casa && l.b === sub)) return TX.ja;
    const pts = t.pts.concat([b.c]), S = retalla(pts, a.c, b.c, R);
    // No pot passar per sobre de cap altre node (ni de cap còpia).
    for (const s of S) for (const [k, n] of nodes().entries()) for (const c of copies(n)) {
      const extrem = (k === a.k && Math.hypot(c[0] - a.c[0], c[1] - a.c[1]) < 1) || (k === b.k && Math.hypot(c[0] - b.c[0], c[1] - b.c[1]) < 1);
      if (!extrem && dSeg(c, s[0], s[1]) < R - 4) return TX.passa;
    }
    for (const l of E.L) if (creuen(S, l.S, tor() ? TW : 0, TH)) return TX.creu;
    E.L.push({ a: casa, b: sub, pts, S }); return null;
  }
  cv.addEventListener('pointerup', ev => {
    if (!E.traç) return; const t = E.traç; E.traç = null;
    const fi = mesProper(punt(ev)); if (fi && fi.k === t.de.k && t.pts.length < 4) { pinta(); return; }
    E.msg = prova(t, fi); pinta(); info();
  });
  cv.addEventListener('pointercancel', () => { E.traç = null; pinta(); });
  function solucio() {
    E.L = []; E.msg = null;
    for (const [h, u, o] of SOL) {
      const a = NODES[h], b = [NODES[u][0] + o[0] * TW, NODES[u][1] + o[1] * TH], pts = [];
      for (let k = 0; k <= 20; k++) pts.push([a[0] + (b[0] - a[0]) * k / 20, a[1] + (b[1] - a[1]) * k / 20]);
      E.L.push({ a: h, b: u, pts, S: retalla(pts, a, b, R) });
    }
    pinta(); info();
  }
  function marca() {
    arrel.dataset.tab = E.tab;
    arrel.querySelectorAll('button[data-tab]').forEach(b => { const on = b.dataset.tab === E.tab; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
  }
  arrel.querySelectorAll('button[data-tab]').forEach(b => b.addEventListener('click', () => { E.tab = b.dataset.tab; E.L = []; E.msg = null; marca(); pinta(); info(); }));
  $('#cs-desfes').addEventListener('click', () => { E.L.pop(); E.msg = null; pinta(); info(); });
  $('#cs-esborra').addEventListener('click', () => { E.L = []; E.msg = null; pinta(); info(); });
  $('#cs-sol').addEventListener('click', solucio);
  new MutationObserver(pinta).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  marca(); pinta(); info();
})();
