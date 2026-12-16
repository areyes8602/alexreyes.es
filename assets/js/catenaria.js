// ─── LA CATENÀRIA, al racó «Jocs i curiositats» (/docencia/juegos/catenaria/).
// Una cadena penjada de dos punts (que es poden arrossegar) fa una catenària,
// y = a·cosh((x − x0)/a) + y0, no una paràbola. Es pot comparar amb la paràbola que
// passa pels mateixos tres punts i girar-la cap per amunt: és l'arc que fa servir Gaudí.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { llarg: 'Longitud de la cadena', fletxa: 'Flecha', dif: 'Mayor separación con la parábola', a: 'Parámetro a' },
    ca: { llarg: 'Longitud de la cadena', fletxa: 'Fletxa', dif: 'Separació màxima amb la paràbola', a: 'Paràmetre a' },
    en: { llarg: 'Length of the chain', fletxa: 'Sag', dif: 'Largest gap from the parabola', a: 'Parameter a' },
  };
  const TX = TT[L] || TT.es;
  const f = (x, d) => x.toLocaleString(LOC, { maximumFractionDigits: d, minimumFractionDigits: d });
  // Catenària de longitud Lc entre (x1, y1) i (x2, y2), amb y cap amunt.
  function catenaria(x1, y1, x2, y2, Lc) {
    const h = x2 - x1, v = y2 - y1, k = Math.sqrt(Math.max(Lc * Lc - v * v, 1e-12));
    let lo = 1e-4 * h, hi = 1e4 * h;
    for (let i = 0; i < 200; i++) { const m = Math.sqrt(lo * hi); if (2 * m * Math.sinh(h / (2 * m)) > k) lo = m; else hi = m; }
    const a = Math.sqrt(lo * hi), x0 = (x1 + x2) / 2 - a * Math.atanh(v / Lc), y0 = y1 - a * Math.cosh((x1 - x0) / a);
    return { a, x0, y0, y: x => a * Math.cosh((x - x0) / a) + y0 };
  }
  if (typeof module !== 'undefined') { module.exports = { catenaria }; return; }

  const arrel = document.getElementById('catenaria');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#ct-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 520;
  const E = { P: [[200, 80], [700, 80]], drag: -1 };
  // Coordenades de pantalla (y cap avall) ↔ matemàtiques (y cap amunt).
  function pinta() {
    const dk = document.documentElement.dataset.theme === 'dark';
    const inv = $('#ct-inv').checked, par = $('#ct-par').checked, rel = +$('#ct-l').value / 100;
    $('#ct-l-val').textContent = f(rel, 2) + '×';
    cx.clearRect(0, 0, CW, CH);
    let [A, B] = E.P; if (A[0] > B[0]) [A, B] = [B, A];
    const d = Math.hypot(B[0] - A[0], B[1] - A[1]), Lc = d * rel;
    const C = catenaria(A[0], -A[1], B[0], -B[1], Lc);
    // Paràbola pels dos extrems i pel punt de la catenària al mig.
    const xm = (A[0] + B[0]) / 2, ym = C.y(xm);
    const pb = x => { const l0 = (x - xm) * (x - B[0]) / ((A[0] - xm) * (A[0] - B[0])), l1 = (x - A[0]) * (x - B[0]) / ((xm - A[0]) * (xm - B[0])), l2 = (x - A[0]) * (x - xm) / ((B[0] - A[0]) * (B[0] - xm)); return -A[1] * l0 + ym * l1 - B[1] * l2; };
    const corda = x => -A[1] + (-B[1] + A[1]) * (x - A[0]) / (B[0] - A[0]);
    const Y = (x, y) => y;
    // Cap per amunt: tot el dibuix es gira verticalment i la cadena es converteix en un arc.
    cx.save(); if (inv) { cx.translate(0, CH); cx.scale(1, -1); }
    const corba = (g, col, w, guio) => { cx.strokeStyle = col; cx.lineWidth = w; cx.setLineDash(guio ? [8, 6] : []); cx.beginPath(); for (let i = 0; i <= 300; i++) { const x = A[0] + (B[0] - A[0]) * i / 300; const y = -Y(x, g(x)); i ? cx.lineTo(x, y) : cx.moveTo(x, y); } cx.stroke(); cx.setLineDash([]); };
    if (inv) { cx.fillStyle = dk ? '#3a3631' : '#e8e2d6'; cx.fillRect(0, 0, CW, Math.min(A[1], B[1]) - 12); }
    if (par) corba(pb, dk ? '#f0b45a' : '#c2410c', 2, true);
    corba(C.y, inv ? (dk ? '#bfa27a' : '#a0723f') : (dk ? '#9ca3af' : '#475569'), inv ? 14 : 3, false);
    // Baules de la cadena, repartides per longitud d'arc.
    if (!inv) {
      cx.fillStyle = dk ? '#d1d5db' : '#334155'; let s = 0, px = A[0], py = C.y(A[0]); const pas = 14;
      for (let i = 1; i <= 2000; i++) { const x = A[0] + (B[0] - A[0]) * i / 2000, y = C.y(x); s += Math.hypot(x - px, y - py); px = x; py = y; if (s >= pas) { s = 0; cx.beginPath(); cx.arc(x, -y, 3.2, 0, 2 * Math.PI); cx.fill(); } }
    }
    cx.restore();
    for (const p of E.P.map(q => inv ? [q[0], CH - q[1]] : q)) { cx.fillStyle = dk ? '#2a9d8f' : '#14524a'; cx.beginPath(); cx.arc(p[0], p[1], 11, 0, 2 * Math.PI); cx.fill(); cx.strokeStyle = '#fff'; cx.lineWidth = 3; cx.stroke(); }
    // Dades: fletxa (respecte de la corda) i separació amb la paràbola, en % de l'amplada.
    let fl = 0, dm = 0; for (let i = 0; i <= 300; i++) { const x = A[0] + (B[0] - A[0]) * i / 300; fl = Math.max(fl, corda(x) - C.y(x)); dm = Math.max(dm, Math.abs(C.y(x) - pb(x))); }
    const w = B[0] - A[0];
    $('#ct-dades').innerHTML = `<div><dt>${TX.llarg}</dt><dd>${f(rel, 2)} × </dd></div><div><dt>${TX.fletxa}</dt><dd>${f(100 * fl / w, 1)} %</dd></div><div><dt>${TX.dif}</dt><dd>${f(100 * dm / w, 2)} %</dd></div>`;
  }
  const punt = ev => { const r = cv.getBoundingClientRect(), y = (ev.clientY - r.top) * CH / r.height; return [(ev.clientX - r.left) * CW / r.width, $('#ct-inv').checked ? CH - y : y]; };
  cv.addEventListener('pointerdown', ev => { const p = punt(ev); let m = 45; E.drag = -1; E.P.forEach((q, i) => { const d = Math.hypot(p[0] - q[0], p[1] - q[1]); if (d < m) { m = d; E.drag = i; } }); if (E.drag >= 0) cv.setPointerCapture(ev.pointerId); });
  cv.addEventListener('pointermove', ev => {
    if (E.drag < 0) return; const p = punt(ev), o = E.P[1 - E.drag];
    let x = Math.max(20, Math.min(CW - 20, p[0])); if (Math.abs(x - o[0]) < 40) x = o[0] + (x >= o[0] ? 40 : -40);
    E.P[E.drag] = [x, Math.max(20, Math.min(CH - 20, p[1]))]; pinta();
  });
  cv.addEventListener('pointerup', () => { E.drag = -1; });
  arrel.addEventListener('input', pinta); arrel.addEventListener('change', pinta);
  pinta();
})();
