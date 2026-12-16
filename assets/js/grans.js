// ─── NOMBRES GRANS, al racó «Jocs i curiositats» (/docencia/juegos/numeros-grandes/).
// La llegenda dels grans de blat a l'escaquer (1, 2, 4, 8… fins a 2⁶⁴ − 1) i una escala
// logarítmica per comparar nombres molt grans, del que hi ha en una classe al googol.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { casella: 'Casilla', aqui: 'Granos en esta casilla', total: 'Total hasta aquí', pes: 'Peso (0,05 g por grano)', ajuda: 'Toca una casilla, o pulsa «Llenar».', fi: 'Total: 2⁶⁴ − 1 granos, unos 900 000 millones de toneladas: más de mil veces la cosecha mundial de trigo de un año.', t: 't', kg: 'kg', g: 'g' },
    ca: { casella: 'Casella', aqui: 'Grans en aquesta casella', total: 'Total fins aquí', pes: 'Pes (0,05 g per gra)', ajuda: 'Toca una casella, o prem «Omple».', fi: 'Total: 2⁶⁴ − 1 grans, unes 900.000 milions de tones: més de mil vegades la collita mundial de blat d\'un any.', t: 't', kg: 'kg', g: 'g' },
    en: { casella: 'Square', aqui: 'Grains on this square', total: 'Total so far', pes: 'Weight (0.05 g per grain)', ajuda: 'Tap a square, or press “Fill”.', fi: 'Total: 2⁶⁴ − 1 grains, about 900 billion tonnes: more than a thousand times the world’s wheat harvest in a year.', t: 't', kg: 'kg', g: 'g' },
  };
  const TX = TT[L] || TT.es;
  // Escala: [exponent de 10, text per idioma].
  const ESCALA = [
    [1.48, { es: 'Alumnos en una clase (unos 30)', ca: 'Alumnes en una classe (uns 30)', en: 'Students in a class (about 30)' }],
    [4.94, { es: 'Latidos del corazón en un día (unos 100 000)', ca: 'Batecs del cor en un dia (uns 100.000)', en: 'Heartbeats in a day (about 100,000)' }],
    [7.5, { es: 'Segundos en un año (31 536 000)', ca: 'Segons en un any (31.536.000)', en: 'Seconds in a year (31,536,000)' }],
    [9.91, { es: 'Personas en la Tierra (más de 8000 millones)', ca: 'Persones a la Terra (més de 8.000 milions)', en: 'People on Earth (over 8 billion)' }],
    [17.64, { es: 'Segundos desde el Big Bang (unos 4,4 · 10¹⁷)', ca: 'Segons des del Big Bang (uns 4,4 · 10¹⁷)', en: 'Seconds since the Big Bang (about 4.4 · 10¹⁷)' }],
    [19.27, { es: 'Granos de trigo del ajedrez (2⁶⁴ − 1 ≈ 1,8 · 10¹⁹)', ca: 'Grans de blat de l\'escaquer (2⁶⁴ − 1 ≈ 1,8 · 10¹⁹)', en: 'Grains of wheat on the chessboard (2⁶⁴ − 1 ≈ 1.8 · 10¹⁹)' }],
    [19.63, { es: 'Posiciones del cubo de Rubik (unos 4,3 · 10¹⁹)', ca: 'Posicions del cub de Rubik (unes 4,3 · 10¹⁹)', en: 'Positions of the Rubik’s cube (about 4.3 · 10¹⁹)' }],
    [67.9, { es: 'Formas de ordenar una baraja de 52 cartas (52! ≈ 8 · 10⁶⁷)', ca: 'Maneres d\'ordenar una baralla de 52 cartes (52! ≈ 8 · 10⁶⁷)', en: 'Ways to shuffle a 52-card deck (52! ≈ 8 · 10⁶⁷)' }],
    [80, { es: 'Átomos del universo observable (unos 10⁸⁰)', ca: 'Àtoms de l\'univers observable (uns 10⁸⁰)', en: 'Atoms in the observable universe (about 10⁸⁰)' }],
    [100, { es: 'Un googol: 10¹⁰⁰', ca: 'Un googol: 10¹⁰⁰', en: 'A googol: 10¹⁰⁰' }],
    [120, { es: 'Partidas de ajedrez posibles (estimación de Shannon, 10¹²⁰)', ca: 'Partides d\'escacs possibles (estimació de Shannon, 10¹²⁰)', en: 'Possible games of chess (Shannon’s estimate, 10¹²⁰)' }],
  ];
  const grans = n => (1n << BigInt(n - 1)), totalFins = n => (1n << BigInt(n)) - 1n;
  if (typeof module !== 'undefined') { module.exports = { grans, totalFins, ESCALA }; return; }

  const arrel = document.getElementById('grans');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#gn-cv'), cx = cv.getContext('2d'); const CW = cv.width = 560, CH = cv.height = 560;
  const E = { n: 0, rel: null };
  const dk = () => document.documentElement.dataset.theme === 'dark';
  function pes(g) {
    const grams = Number(g) * 0.05;
    if (grams < 1000) return `${grams.toLocaleString(LOC, { maximumFractionDigits: 2 })} ${TX.g}`;
    if (grams < 1e6) return `${(grams / 1000).toLocaleString(LOC, { maximumFractionDigits: 1 })} ${TX.kg}`;
    const t = grams / 1e6; return t < 1e9 ? `${Math.round(t).toLocaleString(LOC)} ${TX.t}` : `${(t / 1e9).toLocaleString(LOC, { maximumFractionDigits: 0 })} · 10⁹ ${TX.t}`;
  }
  function pinta() {
    const S = CW / 8; cx.clearRect(0, 0, CW, CH);
    for (let i = 0; i < 64; i++) {
      const r = 7 - Math.floor(i / 8), c = Math.floor(i / 8) % 2 ? 7 - i % 8 : i % 8, x = c * S, y = r * S;
      cx.fillStyle = (r + c) % 2 ? (dk() ? '#3b3b3e' : '#c9b79c') : (dk() ? '#57575b' : '#f0e6d4'); cx.fillRect(x, y, S, S);
      if (i < E.n) {
        // Un munt que creix amb el logaritme dels grans.
        const k = Math.log2(Number(grans(i + 1))) / 63, R = 6 + k * S * 0.42;
        cx.fillStyle = '#d4a017'; cx.beginPath(); cx.arc(x + S / 2, y + S / 2, R, 0, 2 * Math.PI); cx.fill();
        cx.fillStyle = dk() ? '#111' : '#3d2e05'; cx.font = '600 11px system-ui, sans-serif'; cx.textAlign = 'center'; cx.textBaseline = 'middle';
        if (i < 14) cx.fillText(Number(grans(i + 1)).toLocaleString(LOC), x + S / 2, y + S / 2);
      }
    }
    const n = E.n, m = $('#gn-msg');
    if (!n) { $('#gn-dades').innerHTML = ''; m.textContent = TX.ajuda; m.className = 'kb-msg'; return; }
    $('#gn-dades').innerHTML = `<div><dt>${TX.casella}</dt><dd>${n}</dd></div><div><dt>${TX.aqui}</dt><dd class="gn-num">${grans(n).toLocaleString(LOC)}</dd></div><div><dt>${TX.total}</dt><dd class="gn-num">${totalFins(n).toLocaleString(LOC)}</dd></div><div><dt>${TX.pes}</dt><dd>${pes(totalFins(n))}</dd></div>`;
    m.textContent = n === 64 ? TX.fi : ''; m.className = 'kb-msg' + (n === 64 ? ' ok' : '');
  }
  cv.addEventListener('pointerdown', ev => {
    clearInterval(E.rel); const r = cv.getBoundingClientRect(), S = r.width / 8, c = Math.floor((ev.clientX - r.left) / S), f = 7 - Math.floor((ev.clientY - r.top) / S);
    E.n = f * 8 + (f % 2 ? 7 - c : c) + 1; pinta();
  });
  $('#gn-omple').addEventListener('click', () => { clearInterval(E.rel); E.n = 0; E.rel = setInterval(() => { E.n++; pinta(); if (E.n >= 64) clearInterval(E.rel); }, 120); });
  // L'escala: cada nombre a la seva alçada logarítmica.
  $('#gn-escala').innerHTML = ESCALA.map(([e, t]) => `<li style="--e:${e}"><b>10<sup>${e.toLocaleString(LOC, { maximumFractionDigits: 1 })}</sup></b> ${t[L] || t.es}</li>`).join('');
  new MutationObserver(pinta).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  pinta();
})();
