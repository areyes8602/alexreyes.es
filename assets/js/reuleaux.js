// ─── EL TRIANGLE DE REULEAUX i les figures d'amplada constant, al racó «Jocs i
// curiositats» (/docencia/juegos/reuleaux/). Dues vistes: la figura fa de corró sota
// una taula (que no puja ni baixa) i la figura gira dins d'un quadrat (la broca que
// fa forats gairebé quadrats). Es pot triar el triangle, el pentàgon, l'heptàgon o
// el cercle per comparar.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { amp: 'Anchura', per: 'Perímetro', area: 'Área', cer: 'Área del círculo de la misma anchura', cob: 'Parte del cuadrado taladrada', alt: 'Altura de la tabla', cen: 'Altura del centro', cons: 'constante', var: 'sube y baja' },
    ca: { amp: 'Amplada', per: 'Perímetre', area: 'Àrea', cer: "Àrea del cercle de la mateixa amplada", cob: 'Part del quadrat foradada', alt: 'Alçada de la taula', cen: 'Alçada del centre', cons: 'constant', var: 'puja i baixa' },
    en: { amp: 'Width', per: 'Perimeter', area: 'Area', cer: 'Area of the circle of the same width', cob: 'Share of the square drilled', alt: 'Height of the plank', cen: 'Height of the centre', cons: 'constant', var: 'goes up and down' },
  };
  const TX = TT[L] || TT.es;
  const f = (x, d) => x.toLocaleString(LOC, { maximumFractionDigits: d, minimumFractionDigits: d });

  // Contorn d'un polígon de Reuleaux de n costats (n senar) d'amplada 1, centrat a l'origen:
  // cada arc té el centre al vèrtex oposat i radi 1. n = 0 és el cercle de diàmetre 1.
  function contorn(n, punts) {
    const P = [];
    if (!n) { for (let i = 0; i < punts; i++) { const a = i / punts * 2 * Math.PI; P.push([0.5 * Math.cos(a), 0.5 * Math.sin(a)]); } return P; }
    const k = (n - 1) / 2, R = 1 / (2 * Math.sin(k * Math.PI / n));
    const V = [...Array(n)].map((_, i) => { const a = Math.PI / 2 + i * 2 * Math.PI / n; return [R * Math.cos(a), R * Math.sin(a)]; });
    const m = Math.round(punts / n);
    for (let j = 0; j < n; j++) {
      const c = V[((j - k) % n + n) % n], a = V[j], b = V[(j + 1) % n];
      let a0 = Math.atan2(a[1] - c[1], a[0] - c[0]), a1 = Math.atan2(b[1] - c[1], b[0] - c[0]);
      while (a1 < a0) a1 += 2 * Math.PI;
      for (let i = 0; i < m; i++) { const t = a0 + (a1 - a0) * i / m; P.push([c[0] + Math.cos(t), c[1] + Math.sin(t)]); }
    }
    return P;
  }
  const area = P => { let s = 0; for (let i = 0; i < P.length; i++) { const a = P[i], b = P[(i + 1) % P.length]; s += a[0] * b[1] - a[1] * b[0]; } return Math.abs(s) / 2; };
  const perim = P => { let s = 0; for (let i = 0; i < P.length; i++) { const a = P[i], b = P[(i + 1) % P.length]; s += Math.hypot(b[0] - a[0], b[1] - a[1]); } return s; };
  const gira = (P, t) => { const c = Math.cos(t), s = Math.sin(t); return P.map(([x, y]) => [x * c - y * s, x * s + y * c]); };
  const caixa = P => { let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity; for (const [x, y] of P) { x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); } return [x0, x1, y0, y1]; };
  if (typeof module !== 'undefined') { module.exports = { contorn, area, perim, gira, caixa }; return; }

  const arrel = document.getElementById('reuleaux');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#ru-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 460;
  const E = { n: 3, vista: 'rodar', t: 0, viu: true, P: null, rastre: [], cob: null };
  const colors = () => { const d = document.documentElement.dataset.theme === 'dark'; return { fig: d ? '#3c8f7c' : '#2a9d8f', vora: d ? '#d7f0ea' : '#14524a', fusta: d ? '#a0723f' : '#c58a4a', linia: d ? '#666' : '#bbb', text: d ? '#ccc' : '#555', ras: d ? '#f0b45a' : '#c2410c', fons: d ? 'rgba(240,180,90,.15)' : 'rgba(194,65,12,.1)' }; };

  function posa() {
    E.P = contorn(E.n, 720); E.t = 0; E.rastre = []; E.cob = new Uint8Array(200 * 200);
    arrel.querySelectorAll('[data-n]').forEach(b => { const on = +b.dataset.n === E.n; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    arrel.querySelectorAll('[data-vista]').forEach(b => { const on = b.dataset.vista === E.vista; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    dades();
  }
  function dades(extra) {
    const A = area(E.P), p = perim(E.P);
    let h = `<div><dt>${TX.amp}</dt><dd>1</dd></div><div><dt>${TX.per}</dt><dd>${f(p, 4)} ≈ π</dd></div><div><dt>${TX.area}</dt><dd>${f(A, 4)}</dd></div><div><dt>${TX.cer}</dt><dd>${f(Math.PI / 4, 4)}</dd></div>`;
    if (extra) h += extra;
    $('#ru-dades').innerHTML = h;
  }
  function poli(P, X, Y, S) { cx.beginPath(); P.forEach(([x, y], i) => { const a = X + S * x, b = Y - S * y; i ? cx.lineTo(a, b) : cx.moveTo(a, b); }); cx.closePath(); }

  function dibuixa() {
    const c = colors(); cx.clearRect(0, 0, CW, CH);
    const Q = gira(E.P, -E.t), [x0, x1, y0, y1] = caixa(Q);
    if (E.vista === 'rodar') {
      // Corró entre el terra i la taula: el punt més baix toca el terra, el més alt la taula.
      const S = 260, Y0 = CH - 60, avanc = E.t * perim(E.P) / (2 * Math.PI);
      const X = 140 + ((avanc * S) % (CW - 280 + 1e-9));
      cx.strokeStyle = c.linia; cx.lineWidth = 2; cx.beginPath(); cx.moveTo(0, Y0); cx.lineTo(CW, Y0); cx.stroke();
      // La taula avança el doble que el corró (com sobre corrons de debò).
      const ytaula = Y0 - S * (y1 - y0);
      cx.fillStyle = c.fusta; cx.fillRect(0, ytaula - 22, CW, 22);
      cx.strokeStyle = c.vora; cx.lineWidth = 1; cx.strokeRect(0, ytaula - 22, CW, 22);
      cx.fillStyle = c.vora; for (let i = -1; i < 12; i++) { const xx = ((2 * avanc * S) % 90) + i * 90; cx.fillRect(xx, ytaula - 14, 30, 4); }
      poli(Q, X - S * (x0 + x1) / 2 + S * (x0 + x1) / 2, Y0 + S * y0, S);
      cx.fillStyle = c.fig; cx.fill(); cx.strokeStyle = c.vora; cx.lineWidth = 2; cx.stroke();
      // El centre de la figura: la seva alçada canvia (menys en el cercle).
      const yc = Y0 + S * y0; E.rastre.push([X, yc]); if (E.rastre.length > 400) E.rastre.shift();
      cx.strokeStyle = c.ras; cx.lineWidth = 2; cx.setLineDash([5, 5]); cx.beginPath(); E.rastre.forEach(([a, b], i) => (i && Math.abs(a - E.rastre[i - 1][0]) < 50) ? cx.lineTo(a, b) : cx.moveTo(a, b)); cx.stroke(); cx.setLineDash([]);
      cx.fillStyle = c.ras; cx.beginPath(); cx.arc(X, yc, 5, 0, 2 * Math.PI); cx.fill();
      dades(`<div><dt>${TX.alt}</dt><dd>${TX.cons}</dd></div><div><dt>${TX.cen}</dt><dd>${E.n ? TX.var : TX.cons}</dd></div>`);
    } else {
      // Dins d'un quadrat de costat 1: la figura toca sempre els quatre costats.
      const S = 360, X0 = (CW - S) / 2, Y0 = (CH + S) / 2;
      const dx = -x0, dy = -y0, R = Q.map(([x, y]) => [x + dx, y + dy]);
      // Zona foradada: es marca a la graella cada punt per on passa la figura.
      for (const [x, y] of R) { const i = Math.min(199, Math.floor(x * 200)), j = Math.min(199, Math.floor(y * 200)); E.cob[j * 200 + i] = 1; }
      cx.fillStyle = c.fons; cx.beginPath();
      cx.fillStyle = c.fons;
      for (let j = 0; j < 200; j++) for (let i = 0; i < 200; i++) if (E.cob[j * 200 + i]) cx.fillRect(X0 + i * S / 200, Y0 - (j + 1) * S / 200, S / 200 + 0.5, S / 200 + 0.5);
      cx.strokeStyle = c.linia; cx.lineWidth = 2; cx.strokeRect(X0, Y0 - S, S, S);
      poli(R, X0, Y0, S); cx.fillStyle = c.fig; cx.globalAlpha = 0.85; cx.fill(); cx.globalAlpha = 1; cx.strokeStyle = c.vora; cx.lineWidth = 2; cx.stroke();
      // Recompte aproximat de la part foradada (la vora de la figura escombra l'interior).
      let n = 0; for (let j = 0; j < 200; j++) { let a = -1, b = -1; for (let i = 0; i < 200; i++) if (E.cob[j * 200 + i]) { if (a < 0) a = i; b = i; } if (a >= 0) n += b - a + 1; }
      dades(`<div><dt>${TX.cob}</dt><dd>${f(100 * n / 40000, 1)} %</dd></div>`);
    }
  }
  function bucle() { if (E.viu && !document.hidden) { E.t += 0.012; dibuixa(); } requestAnimationFrame(bucle); }
  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button'); if (!b) return;
    if (b.dataset.n != null) { E.n = +b.dataset.n; posa(); }
    else if (b.dataset.vista) { E.vista = b.dataset.vista; posa(); }
    else if (b.id === 'ru-pausa') { E.viu = !E.viu; b.classList.toggle('on', !E.viu); }
  });
  posa(); requestAnimationFrame(bucle);
})();
