// ─── EL PROBLEMA DEL COL·LECCIONISTA, al racó «Jocs i curiositats» (/docencia/juegos/cromos/).
// Un àlbum de n cromos, tots igual de probables. Per omplir-lo calen de mitjana n·Hn compres
// (Hn = 1 + 1/2 + … + 1/n): els últims cromos són els que costen.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { comprats: 'Cromos comprados', tens: 'Distintos', repes: 'Repetidos', esperat: 'Media para llenarlo', ple: n => `¡Álbum lleno con ${n.toLocaleString(LOC)} cromos!`,
      falta: k => k === 1 ? 'Solo falta uno… y es el más caro: de media hacen falta tantos cromos como tiene el álbum para que salga.' : `Faltan ${k}.`, sims: 'Álbumes simulados', mitj: 'Media simulada', min: 'El más rápido', max: 'El más lento', inici: 'Cada sobre trae 5 cromos al azar. Los que ya tienes salen repetidos.', hist: 'Cromos que hizo falta comprar en cada álbum simulado. La línea es la media teórica.' },
    ca: { comprats: 'Cromos comprats', tens: 'Diferents', repes: 'Repetits', esperat: 'Mitjana per omplir-lo', ple: n => `Àlbum ple amb ${n.toLocaleString(LOC)} cromos!`,
      falta: k => k === 1 ? 'Només en falta un… i és el més car: de mitjana calen tants cromos com en té l\'àlbum perquè surti.' : `En falten ${k}.`, sims: 'Àlbums simulats', mitj: 'Mitjana simulada', min: 'El més ràpid', max: 'El més lent', inici: 'Cada sobre porta 5 cromos a l\'atzar. Els que ja tens surten repetits.', hist: 'Cromos que va caldre comprar a cada àlbum simulat. La línia és la mitjana teòrica.' },
    en: { comprats: 'Stickers bought', tens: 'Different', repes: 'Duplicates', esperat: 'Average to fill it', ple: n => `Album full after ${n.toLocaleString(LOC)} stickers!`,
      falta: k => k === 1 ? 'Only one left… and it is the most expensive: on average you need as many stickers as the album holds for it to appear.' : `${k} to go.`, sims: 'Albums simulated', mitj: 'Simulated average', min: 'Fastest', max: 'Slowest', inici: 'Each pack has 5 random stickers. Ones you already have come out as duplicates.', hist: 'Stickers needed to fill each simulated album. The line is the theoretical average.' },
  };
  const TX = TT[L] || TT.es;
  const harm = n => { let s = 0; for (let k = 1; k <= n; k++) s += 1 / k; return s; };
  const esperat = n => n * harm(n);
  // Una simulació: quants cromos cal comprar per omplir un àlbum de n.
  function omple(n) { const v = new Uint8Array(n); let t = 0, c = 0; while (t < n) { const i = Math.floor(Math.random() * n); c++; if (!v[i]) { v[i] = 1; t++; } } return c; }
  if (typeof module !== 'undefined') { module.exports = { harm, esperat, omple }; return; }

  const arrel = document.getElementById('cromos');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#cm-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 320;
  const E = { n: 50, v: [], c: 0, t: 0, rel: null, sims: [] };
  const dk = () => document.documentElement.dataset.theme === 'dark';
  const f1 = x => x.toLocaleString(LOC, { maximumFractionDigits: 1 });
  function nou() { para(); E.v = new Array(E.n).fill(0); E.c = E.t = 0; E.sims = []; graella(); pinta(); }
  function graella() {
    $('#cm-album').style.setProperty('--m', E.n <= 10 ? '4rem' : E.n <= 50 ? '2.6rem' : E.n <= 200 ? '1.7rem' : '1.15rem');
    $('#cm-album').innerHTML = E.v.map((_, i) => `<span class="cm-c" data-i="${i}">${i + 1}</span>`).join('');
  }
  function compra(k) {
    const cs = $('#cm-album').children;
    for (let j = 0; j < k && E.t < E.n; j++) { const i = Math.floor(Math.random() * E.n); E.c++; if (!E.v[i]++) { E.t++; cs[i].classList.add('on'); } else cs[i].dataset.r = E.v[i] - 1; }
    pinta();
  }
  function pinta() {
    $('#cm-dades').innerHTML = `<div><dt>${TX.comprats}</dt><dd>${E.c.toLocaleString(LOC)}</dd></div><div><dt>${TX.tens}</dt><dd>${E.t} <span>/ ${E.n}</span></dd></div><div><dt>${TX.repes}</dt><dd>${(E.c - E.t).toLocaleString(LOC)}</dd></div><div><dt>${TX.esperat}</dt><dd>${f1(esperat(E.n))}</dd></div>`;
    const m = $('#cm-msg');
    if (E.t === E.n) { m.textContent = TX.ple(E.c); m.className = 'kb-msg ok'; para(); }
    else { m.textContent = E.c ? TX.falta(E.n - E.t) : TX.inici; m.className = 'kb-msg'; }
    $('#cm-sobre').disabled = $('#cm-omple').disabled = E.t === E.n;
    histo();
  }
  function histo() {
    cx.clearRect(0, 0, CW, CH);
    const S = E.sims; $('#cm-hist-w').hidden = !S.length;
    if (!S.length) return;
    const mu = esperat(E.n), lo = Math.max(E.n, Math.floor(mu * 0.45)), hi = Math.ceil(mu * 2.1), B = 40, w = (hi - lo) / B, h = Array(B).fill(0);
    for (const s of S) h[Math.min(B - 1, Math.max(0, Math.floor((s - lo) / w)))]++;
    const mx = Math.max(...h), X0 = 50, Y0 = 15, W = CW - 70, H = CH - 55, X = v => X0 + (v - lo) / (hi - lo) * W;
    cx.fillStyle = '#2a9d8f';
    h.forEach((c, i) => { const y = H * c / mx; cx.fillRect(X0 + i * W / B + 1, Y0 + H - y, W / B - 2, y); });
    cx.strokeStyle = '#e76f51'; cx.lineWidth = 3; cx.beginPath(); cx.moveTo(X(mu), Y0); cx.lineTo(X(mu), Y0 + H); cx.stroke();
    cx.fillStyle = dk() ? '#aaa' : '#666'; cx.font = '13px system-ui, sans-serif'; cx.textAlign = 'center';
    for (let i = 0; i <= 4; i++) { const v = lo + (hi - lo) * i / 4; cx.fillText(Math.round(v).toLocaleString(LOC), X(v), Y0 + H + 20); }
    const mit = S.reduce((a, b) => a + b, 0) / S.length;
    $('#cm-hist-d').innerHTML = `<div><dt>${TX.sims}</dt><dd>${S.length.toLocaleString(LOC)}</dd></div><div><dt>${TX.mitj}</dt><dd>${f1(mit)}</dd></div><div><dt>${TX.min}</dt><dd>${Math.min(...S).toLocaleString(LOC)}</dd></div><div><dt>${TX.max}</dt><dd>${Math.max(...S).toLocaleString(LOC)}</dd></div>`;
    $('#cm-hist-t').textContent = TX.hist;
  }
  function para() { clearInterval(E.rel); E.rel = null; }
  arrel.querySelectorAll('button[data-n]').forEach(b => b.addEventListener('click', () => { E.n = +b.dataset.n; arrel.querySelectorAll('button[data-n]').forEach(x => { const on = x === b; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); }); nou(); }));
  $('#cm-sobre').addEventListener('click', () => compra(5));
  $('#cm-omple').addEventListener('click', () => { if (E.rel) { para(); return; } E.rel = setInterval(() => compra(Math.max(1, Math.round(E.n / 50))), 60); });
  $('#cm-nou').addEventListener('click', nou);
  $('#cm-sim').addEventListener('click', () => { for (let i = 0; i < 1000; i++) E.sims.push(omple(E.n)); histo(); });
  new MutationObserver(histo).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  arrel.querySelector('button[data-n="50"]').classList.add('on');
  nou();
})();
