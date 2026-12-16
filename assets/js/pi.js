// ─── π DE MOLTES MANERES, al racó «Jocs i curiositats» (/docencia/juegos/pi/).
// Tres camins cap a π: punts a l'atzar dins d'un quadrat (Montecarlo), els polígons
// d'Arquimedes per dins i per fora del cercle i tres sèries que s'hi acosten en directe.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { punts: 'Puntos', dins: 'Dentro del círculo', est: 'Estimación de π', err: 'Error', mc: 'La fracción de puntos que cae dentro del cuarto de círculo se acerca a π/4. Multiplicada por 4, da π… muy despacio: para ganar una cifra hacen falta unos 100 veces más puntos.', costats: 'Lados', per: 'Por dentro', fora: 'Por fuera', arq: n => `Con ${n} lados, π queda encerrado entre los dos perímetros.` + (n === 96 ? ' Arquímedes llegó hasta aquí: 3 + 10/71 < π < 3 + 1/7.' : ''), termes: 'Términos', serie: { leibniz: 'Leibniz', wallis: 'Wallis', nila: 'Nilakantha' }, xifres: 'Cifras correctas' },
    ca: { punts: 'Punts', dins: 'Dins del cercle', est: 'Estimació de π', err: 'Error', mc: 'La fracció de punts que cau dins del quart de cercle s\'acosta a π/4. Multiplicada per 4, dona π… molt a poc a poc: per guanyar una xifra calen unes 100 vegades més punts.', costats: 'Costats', per: 'Per dins', fora: 'Per fora', arq: n => `Amb ${n} costats, π queda tancat entre els dos perímetres.` + (n === 96 ? ' Arquimedes va arribar fins aquí: 3 + 10/71 < π < 3 + 1/7.' : ''), termes: 'Termes', serie: { leibniz: 'Leibniz', wallis: 'Wallis', nila: 'Nilakantha' }, xifres: 'Xifres correctes' },
    en: { punts: 'Points', dins: 'Inside the circle', est: 'Estimate of π', err: 'Error', mc: 'The fraction of points that land inside the quarter circle approaches π/4. Times 4, it gives π… very slowly: each extra digit needs about 100 times more points.', costats: 'Sides', per: 'Inside', fora: 'Outside', arq: n => `With ${n} sides, π is trapped between the two perimeters.` + (n === 96 ? ' Archimedes got this far: 3 + 10/71 < π < 3 + 1/7.' : ''), termes: 'Terms', serie: { leibniz: 'Leibniz', wallis: 'Wallis', nila: 'Nilakantha' }, xifres: 'Correct digits' },
  };
  const TX = TT[L] || TT.es;
  const f = (x, d) => x.toLocaleString(LOC, { minimumFractionDigits: d, maximumFractionDigits: d });
  // Sèries: valor aproximat amb n termes.
  const SERIES = {
    leibniz: n => { let s = 0; for (let k = 0; k < n; k++) s += (k % 2 ? -1 : 1) / (2 * k + 1); return 4 * s; },
    wallis: n => { let p = 1; for (let k = 1; k <= n; k++) p *= (4 * k * k) / (4 * k * k - 1); return 2 * p; },
    nila: n => { let s = 3; for (let k = 1; k < n; k++) s += (k % 2 ? 4 : -4) / ((2 * k) * (2 * k + 1) * (2 * k + 2)); return s; },
  };
  const xifres = x => { const e = Math.abs(x - Math.PI); return e === 0 ? 15 : Math.max(0, Math.floor(-Math.log10(e / 0.5))); };
  // Semiperímetres dels polígons regulars de n costats inscrit i circumscrit al cercle de radi 1.
  const arquimedes = n => [n * Math.sin(Math.PI / n), n * Math.tan(Math.PI / n)];
  if (typeof module !== 'undefined') { module.exports = { SERIES, arquimedes, xifres }; return; }

  const arrel = document.getElementById('pi');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#pi-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 520;
  const E = { tab: 'mc', N: 0, D: 0, pts: [], rel: null, n: 6, s: 'leibniz', t: 20 };
  const dk = () => document.documentElement.dataset.theme === 'dark';
  function pintaMC() {
    const S = 480, X0 = (CW - S) / 2, Y0 = 20;
    cx.clearRect(0, 0, CW, CH);
    cx.strokeStyle = dk() ? '#aaa' : '#444'; cx.lineWidth = 2; cx.strokeRect(X0, Y0, S, S);
    cx.beginPath(); cx.arc(X0, Y0 + S, S, -Math.PI / 2, 0); cx.stroke();
    for (const [x, y, d] of E.pts) { cx.fillStyle = d ? '#2a9d8f' : '#e76f51'; cx.fillRect(X0 + x * S - 1.5, Y0 + S - y * S - 1.5, 3, 3); }
    const est = E.N ? 4 * E.D / E.N : 0;
    $('#pi-dades').innerHTML = `<div><dt>${TX.punts}</dt><dd>${E.N.toLocaleString(LOC)}</dd></div><div><dt>${TX.dins}</dt><dd>${E.D.toLocaleString(LOC)}</dd></div><div><dt>${TX.est}</dt><dd>${E.N ? f(est, 5) : '—'}</dd></div><div><dt>${TX.err}</dt><dd>${E.N ? f(Math.abs(est - Math.PI), 5) : '—'}</dd></div>`;
    $('#pi-msg').textContent = TX.mc;
  }
  function afegeix(k) {
    for (let i = 0; i < k; i++) { const x = Math.random(), y = Math.random(), d = x * x + y * y <= 1; E.N++; if (d) E.D++; if (E.pts.length < 30000) E.pts.push([x, y, d]); }
  }
  function pintaArq() {
    const n = E.n, R = 220, X0 = CW / 2, Y0 = CH / 2, [a, b] = arquimedes(n);
    cx.clearRect(0, 0, CW, CH);
    const pol = (r, col) => { cx.strokeStyle = col; cx.lineWidth = 2.5; cx.beginPath(); for (let i = 0; i <= n; i++) { const t = -Math.PI / 2 + 2 * Math.PI * i / n; cx[i ? 'lineTo' : 'moveTo'](X0 + r * Math.cos(t), Y0 + r * Math.sin(t)); } cx.stroke(); };
    pol(R / Math.cos(Math.PI / n), '#e76f51');
    cx.strokeStyle = dk() ? '#eee' : '#111'; cx.lineWidth = 1.5; cx.beginPath(); cx.arc(X0, Y0, R, 0, 2 * Math.PI); cx.stroke();
    pol(R, '#2a9d8f');
    $('#pi-dades').innerHTML = `<div><dt>${TX.costats}</dt><dd>${n}</dd></div><div><dt><span class="sf-l" style="border-color:#2a9d8f"></span>${TX.per}</dt><dd>${f(a, 6)}</dd></div><div><dt><span class="sf-l" style="border-color:#e76f51"></span>${TX.fora}</dt><dd>${f(b, 6)}</dd></div><div><dt>π</dt><dd>${f(Math.PI, 6)}</dd></div>`;
    $('#pi-msg').textContent = TX.arq(n);
  }
  function pintaSer() {
    const T = E.t, X0 = 70, Y0 = 30, W = CW - 100, H = CH - 80, lo = 2.6, hi = 3.7;
    cx.clearRect(0, 0, CW, CH);
    const Y = v => Y0 + H - (Math.max(lo, Math.min(hi, v)) - lo) / (hi - lo) * H, X = k => X0 + (k - 1) / Math.max(1, T - 1) * W;
    cx.strokeStyle = dk() ? '#555' : '#ccc'; cx.lineWidth = 1; cx.fillStyle = dk() ? '#aaa' : '#666'; cx.font = '13px system-ui, sans-serif'; cx.textAlign = 'right';
    for (let v = 2.8; v <= 3.61; v += 0.2) { cx.beginPath(); cx.moveTo(X0, Y(v)); cx.lineTo(X0 + W, Y(v)); cx.stroke(); cx.fillText(f(v, 1), X0 - 8, Y(v) + 4); }
    cx.setLineDash([6, 5]); cx.strokeStyle = dk() ? '#fff' : '#111'; cx.beginPath(); cx.moveTo(X0, Y(Math.PI)); cx.lineTo(X0 + W, Y(Math.PI)); cx.stroke(); cx.setLineDash([]);
    const COL = { leibniz: '#e76f51', wallis: '#2a9d8f', nila: '#7c3aed' };
    const dades = [];
    for (const s of Object.keys(SERIES)) {
      cx.strokeStyle = COL[s]; cx.lineWidth = s === E.s ? 3.5 : 1.5; cx.globalAlpha = s === E.s ? 1 : 0.45; cx.beginPath();
      for (let k = 1; k <= T; k++) { const v = SERIES[s](k); cx[k > 1 ? 'lineTo' : 'moveTo'](X(k), Y(v)); }
      cx.stroke(); cx.globalAlpha = 1;
      const v = SERIES[s](T); dades.push(`<div><dt><span class="sf-l" style="border-color:${COL[s]}"></span>${TX.serie[s]}</dt><dd>${f(v, 6)} <span>${xifres(v)} ${TX.xifres.toLowerCase()}</span></dd></div>`);
    }
    $('#pi-dades').innerHTML = dades.join('');
    $('#pi-t-val').textContent = T;
    $('#pi-msg').textContent = '';
  }
  const para = () => { clearInterval(E.rel); E.rel = null; };
  function pinta() { arrel.dataset.tab = E.tab; arrel.querySelectorAll('button[data-tab]').forEach(b => { const on = b.dataset.tab === E.tab; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); }); if (E.tab === 'mc') pintaMC(); else if (E.tab === 'arq') pintaArq(); else pintaSer(); }
  arrel.querySelectorAll('button[data-tab]').forEach(b => b.addEventListener('click', () => { para(); E.tab = b.dataset.tab; pinta(); }));
  arrel.querySelectorAll('button[data-k]').forEach(b => b.addEventListener('click', () => { afegeix(+b.dataset.k); pintaMC(); }));
  $('#pi-pluja').addEventListener('click', () => { if (E.rel) { para(); return; } E.rel = setInterval(() => { afegeix(200); pintaMC(); if (E.N > 200000) para(); }, 40); });
  $('#pi-buida').addEventListener('click', () => { para(); E.N = E.D = 0; E.pts = []; pintaMC(); });
  $('#pi-n').addEventListener('input', () => { E.n = [6, 12, 24, 48, 96, 192, 384][+$('#pi-n').value]; pintaArq(); });
  $('#pi-t').addEventListener('input', () => { E.t = +$('#pi-t').value; pintaSer(); });
  arrel.querySelectorAll('button[data-s]').forEach(b => b.addEventListener('click', () => { E.s = b.dataset.s; arrel.querySelectorAll('button[data-s]').forEach(x => { const on = x === b; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); }); pintaSer(); }));
  arrel.querySelector('button[data-s="leibniz"]').classList.add('on');
  new MutationObserver(pinta).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  pinta();
})();
