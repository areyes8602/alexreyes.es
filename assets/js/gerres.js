// ─── LES GERRES D'AIGUA, al racó «Jocs i curiositats» (/docencia/juegos/jarras/).
// Mesurar una quantitat exacta amb dues gerres sense marques: omplir, buidar i
// abocar. Només es poden mesurar els múltiples del màxim comú divisor de les dues
// capacitats (identitat de Bézout). La solució més curta surt d'un recorregut en amplada.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { passos: 'Pasos', mcd: 'm.c.d.', es: '¿Se puede?', si: 'Sí', no: 'No', minim: 'Mínimo', l: 'L', ajuda: (a, b, t) => `Tienes una jarra de ${a} litros y otra de ${b}, sin marcas. Consigue exactamente ${t} litros en una de ellas.`, ok: (t, n, m) => `¡${t} litros exactos en ${n} pasos!` + (n === m ? ' Es lo mínimo.' : ` Se puede en ${m}.`), imp: (a, b, g) => `Con ${a} y ${b} litros solo se pueden medir múltiplos de ${g}: cualquier cantidad que consigas será ${a}x + ${b}y, que es múltiplo de ${g}.`, sol: 'Solución más corta' },
    ca: { passos: 'Passos', mcd: 'm.c.d.', es: 'Es pot?', si: 'Sí', no: 'No', minim: 'Mínim', l: 'L', ajuda: (a, b, t) => `Tens una gerra de ${a} litres i una altra de ${b}, sense marques. Aconsegueix exactament ${t} litres en una de les dues.`, ok: (t, n, m) => `${t} litres exactes en ${n} passos!` + (n === m ? ' És el mínim.' : ` Es pot fer en ${m}.`), imp: (a, b, g) => `Amb ${a} i ${b} litres només es poden mesurar múltiples de ${g}: qualsevol quantitat que aconsegueixis serà ${a}x + ${b}y, que és múltiple de ${g}.`, sol: 'Solució més curta' },
    en: { passos: 'Steps', mcd: 'gcd', es: 'Possible?', si: 'Yes', no: 'No', minim: 'Minimum', l: 'L', ajuda: (a, b, t) => `You have a ${a}-litre jug and a ${b}-litre jug, with no marks. Get exactly ${t} litres in one of them.`, ok: (t, n, m) => `Exactly ${t} litres in ${n} steps!` + (n === m ? ' That is the minimum.' : ` It can be done in ${m}.`), imp: (a, b, g) => `With ${a} and ${b} litres you can only measure multiples of ${g}: any amount you get is ${a}x + ${b}y, which is a multiple of ${g}.`, sol: 'Shortest solution' },
  };
  const TX = TT[L] || TT.es;
  const mcd = (a, b) => b ? mcd(b, a % b) : a;
  // Les sis operacions: omplir A/B, buidar A/B, abocar A→B, B→A.
  function aplica(op, [x, y], a, b) {
    switch (op) {
      case 'oa': return [a, y]; case 'ob': return [x, b]; case 'ba': return [0, y]; case 'bb': return [x, 0];
      case 'ab': { const d = Math.min(x, b - y); return [x - d, y + d]; }
      case 'ba2': { const d = Math.min(y, a - x); return [x + d, y - d]; }
    }
  }
  const OPS = ['oa', 'ob', 'ba', 'bb', 'ab', 'ba2'];
  function curt(a, b, t) {
    const k = s => s.join(), ant = { [k([0, 0])]: null }, q = [[0, 0]];
    while (q.length) {
      const s = q.shift();
      if (s[0] === t || s[1] === t) { const c = []; for (let e = k(s); ant[e]; e = ant[e].de) c.unshift(ant[e].op); return c; }
      for (const op of OPS) { const n = aplica(op, s, a, b), e = k(n); if (!(e in ant)) { ant[e] = { de: k(s), op }; q.push(n); } }
    }
    return null;
  }
  if (typeof module !== 'undefined') { module.exports = { mcd, aplica, curt }; return; }

  const arrel = document.getElementById('gerres');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const REPTES = [[3, 5, 4], [5, 7, 6], [4, 9, 6], [7, 11, 2], [6, 9, 4]];
  const cv = $('#gr-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 400;
  const E = { r: 0, a: 3, b: 5, t: 4, s: [0, 0], vis: [0, 0], n: 0, anim: null, sol: null };
  function pinta() {
    const dk = document.documentElement.dataset.theme === 'dark', mx = Math.max(E.a, E.b), U = 300 / mx, base = 360;
    cx.clearRect(0, 0, CW, CH);
    [[E.a, E.vis[0], 'A', 270], [E.b, E.vis[1], 'B', 630]].forEach(([cap, v, nom, x]) => {
      const w = 150, h = cap * U, top = base - h;
      cx.fillStyle = dk ? '#2a5d86' : '#8ecae6'; cx.fillRect(x - w / 2, base - v * U, w, v * U);
      cx.strokeStyle = dk ? '#ccc' : '#333'; cx.lineWidth = 3;
      cx.beginPath(); cx.moveTo(x - w / 2, top); cx.lineTo(x - w / 2, base); cx.lineTo(x + w / 2, base); cx.lineTo(x + w / 2, top); cx.stroke();
      cx.fillStyle = dk ? '#eee' : '#111'; cx.font = '700 28px system-ui, sans-serif'; cx.textAlign = 'center';
      cx.fillText(`${nom} · ${cap} ${TX.l}`, x, top - 14);
      cx.font = '700 40px system-ui, sans-serif'; cx.fillStyle = v ? (dk ? '#fff' : '#0b3954') : (dk ? '#888' : '#999');
      cx.fillText((Math.round(v * 10) / 10).toLocaleString(LOC), x, v * U > 50 ? base - v * U / 2 + 14 : base - 18);
    });
  }
  function info() {
    const g = mcd(E.a, E.b), pot = E.t % g === 0 && E.t <= Math.max(E.a, E.b), m = $('#gr-msg');
    const min = pot ? E.sol.length : '—';
    $('#gr-dades').innerHTML = `<div><dt>${TX.passos}</dt><dd>${E.n}</dd></div><div><dt>${TX.mcd}(${E.a}, ${E.b})</dt><dd>${g}</dd></div><div><dt>${TX.es}</dt><dd>${pot ? TX.si : TX.no}</dd></div><div><dt>${TX.minim}</dt><dd>${min}</dd></div>`;
    if (E.s.includes(E.t)) { m.textContent = TX.ok(E.t, E.n, min); m.className = 'kb-msg ok'; }
    else if (!pot && E.n >= 4) { m.textContent = TX.imp(E.a, E.b, g); m.className = 'kb-msg ko'; }
    else { m.textContent = TX.ajuda(E.a, E.b, E.t); m.className = 'kb-msg'; }
  }
  // Animació del nivell de l'aigua entre l'estat vist i l'estat nou.
  function vesA(s) {
    const de = E.vis.slice(), t0 = performance.now(); if (E.anim) cancelAnimationFrame(E.anim);
    const pas = ara => { const t = Math.min(1, (ara - t0) / 450), e = t * (2 - t); E.vis = [de[0] + (s[0] - de[0]) * e, de[1] + (s[1] - de[1]) * e]; pinta(); if (t < 1) E.anim = requestAnimationFrame(pas); };
    E.anim = requestAnimationFrame(pas);
  }
  function fes(op) {
    if (E.s.includes(E.t)) return;
    const n = aplica(op, E.s, E.a, E.b); if (n[0] === E.s[0] && n[1] === E.s[1]) return;
    E.s = n; E.n++; vesA(n); info();
  }
  let reprod = null;
  function repte(i) {
    clearInterval(reprod); E.r = i;[E.a, E.b, E.t] = REPTES[i]; E.s = [0, 0]; E.vis = [0, 0]; E.n = 0; E.sol = curt(E.a, E.b, E.t) || [];
    arrel.querySelectorAll('button[data-r]').forEach(b => { const on = +b.dataset.r === i; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    pinta(); info();
  }
  arrel.querySelectorAll('button[data-r]').forEach(b => b.addEventListener('click', () => repte(+b.dataset.r)));
  arrel.querySelectorAll('button[data-op]').forEach(b => b.addEventListener('click', () => { clearInterval(reprod); fes(b.dataset.op); }));
  $('#gr-reinicia').addEventListener('click', () => repte(E.r));
  $('#gr-sol').addEventListener('click', () => {
    repte(E.r); const c = curt(E.a, E.b, E.t); if (!c) { E.n = 4; info(); return; }
    let i = 0; reprod = setInterval(() => { if (i >= c.length) { clearInterval(reprod); return; } fes(c[i++]); }, 800);
  });
  new MutationObserver(pinta).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  repte(0);
})();
