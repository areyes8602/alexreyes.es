// ─── EL MOSAIC DE PENROSE, al racó «Jocs i curiositats» (/docencia/juegos/penrose/).
// Rombes gruixuts i prims que omplen el pla sense repetir-se mai. Es construeix
// dividint triangles de Robinson: a cada pas, cada triangle es parteix en de més
// petits. El quocient entre rombes gruixuts i prims tendeix al nombre d'or.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { gruix: 'Rombos gruesos', prim: 'Rombos finos', q: 'Gruesos / finos', fi: 'Número áureo φ' },
    ca: { gruix: 'Rombes gruixuts', prim: 'Rombes prims', q: 'Gruixuts / prims', fi: "Nombre d'or φ" },
    en: { gruix: 'Thick rhombs', prim: 'Thin rhombs', q: 'Thick / thin', fi: 'Golden ratio φ' },
  };
  const TX = TT[L] || TT.es;
  const FI = (1 + Math.sqrt(5)) / 2;
  const f = (x, d) => x.toLocaleString(LOC, { maximumFractionDigits: d, minimumFractionDigits: d });
  const mes = (a, b) => [a[0] + b[0], a[1] + b[1]], menys = (a, b) => [a[0] - b[0], a[1] - b[1]], per = (a, k) => [a[0] * k, a[1] * k];
  // Triangle: [color, A, B, C]. Color 0 = meitat de rombe prim, 1 = meitat de rombe gruixut.
  function inicial() {
    const T = [];
    for (let i = 0; i < 10; i++) {
      let B = [Math.cos((2 * i - 1) * Math.PI / 10), Math.sin((2 * i - 1) * Math.PI / 10)], C = [Math.cos((2 * i + 1) * Math.PI / 10), Math.sin((2 * i + 1) * Math.PI / 10)];
      if (i % 2 === 0) [B, C] = [C, B];
      T.push([0, [0, 0], B, C]);
    }
    return T;
  }
  function divideix(T) {
    const R = [];
    for (const [c, A, B, C] of T) {
      if (c === 0) { const P = mes(A, per(menys(B, A), 1 / FI)); R.push([0, C, P, B], [1, P, C, A]); }
      else { const Q = mes(B, per(menys(A, B), 1 / FI)), Rr = mes(B, per(menys(C, B), 1 / FI)); R.push([1, Rr, C, A], [1, Q, Rr, B], [0, Rr, Q, A]); }
    }
    return R;
  }
  const mosaic = n => { let T = inicial(); for (let i = 0; i < n; i++) T = divideix(T); return T; };
  if (typeof module !== 'undefined') { module.exports = { mosaic }; return; }

  const arrel = document.getElementById('penrose');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#pn-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 560;
  function pinta() {
    const n = +$('#pn-n').value, tri = $('#pn-tri').checked, dk = document.documentElement.dataset.theme === 'dark';
    $('#pn-n-val').textContent = n;
    const T = mosaic(n), S = Math.max(CW, CH) * 0.62, X0 = CW / 2, Y0 = CH / 2, P = p => [X0 + S * p[0], Y0 - S * p[1]];
    cx.clearRect(0, 0, CW, CH);
    const col = [dk ? '#c57a12' : '#f4a261', dk ? '#2b6f60' : '#2a9d8f'];
    for (const [c, A, B, C] of T) {
      const a = P(A), b = P(B), d = P(C);
      cx.beginPath(); cx.moveTo(...a); cx.lineTo(...b); cx.lineTo(...d); cx.closePath(); cx.fillStyle = col[c]; cx.fill(); cx.strokeStyle = col[c]; cx.lineWidth = 1; cx.stroke(); // tapa la costura entre els dos triangles
    }
    for (const [, A, B, C] of T) {
      const a = P(A), b = P(B), d = P(C);
      // Vores: sense la base B–C (que és la diagonal del rombe), llevat que es vulguin veure els triangles.
      cx.strokeStyle = dk ? '#111' : '#fff'; cx.lineWidth = n > 5 ? 1 : 1.6;
      cx.beginPath(); cx.moveTo(...b); cx.lineTo(...a); cx.lineTo(...d); if (tri) cx.lineTo(...b); cx.stroke();
    }
    const g = T.filter(t => t[0] === 1).length / 2, p = T.filter(t => t[0] === 0).length / 2;
    $('#pn-dades').innerHTML = `<div><dt>${TX.gruix}</dt><dd>${g}</dd></div><div><dt>${TX.prim}</dt><dd>${p}</dd></div><div><dt>${TX.q}</dt><dd>${p ? f(g / p, 4) : '—'}</dd></div><div><dt>${TX.fi}</dt><dd>${f(FI, 4)}</dd></div>`;
  }
  $('#pn-n').addEventListener('input', pinta); $('#pn-tri').addEventListener('change', pinta);
  pinta();
})();
