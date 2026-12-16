// ─── LA LLEI DE BENFORD, al racó «Jocs i curiositats» (/docencia/juegos/benford/).
// En moltes llistes de nombres la primera xifra és 1 gairebé un 30 % de les vegades i 9
// menys d'un 5 %: P(d) = log10(1 + 1/d). Es compara amb llistes generades aquí mateix.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { llei: 'Benford', obs: 'Observado', n: 'Números', d1: 'Empiezan por 1', d9: 'Empiezan por 9', dist: 'Distancia a Benford',
      msg: { p2: 'Las potencias de 2 siguen la ley casi perfectamente.', fib: 'Los números de Fibonacci también: crecen multiplicando por φ ≈ 1,618 cada vez.', fact: 'Los factoriales crecen tan deprisa que la primera cifra se reparte como dice Benford.', prod: 'Multiplicar números al azar acaba dando Benford: el logaritmo del producto se reparte de manera uniforme.', unif: 'Con números al azar entre 1 y 999, cada primera cifra sale lo mismo (1/9 ≈ 11 %). Aquí Benford no se cumple.', tu: 'Tus números.' },
      tu_mal: 'Escribe al menos 10 números separados por espacios o comas.' },
    ca: { llei: 'Benford', obs: 'Observat', n: 'Nombres', d1: 'Comencen per 1', d9: 'Comencen per 9', dist: 'Distància a Benford',
      msg: { p2: 'Les potències de 2 segueixen la llei gairebé perfectament.', fib: 'Els nombres de Fibonacci també: creixen multiplicant per φ ≈ 1,618 cada vegada.', fact: 'Els factorials creixen tan de pressa que la primera xifra es reparteix com diu Benford.', prod: 'Multiplicar nombres a l\'atzar acaba donant Benford: el logaritme del producte es reparteix de manera uniforme.', unif: 'Amb nombres a l\'atzar entre 1 i 999, cada primera xifra surt igual (1/9 ≈ 11 %). Aquí Benford no es compleix.', tu: 'Els teus nombres.' },
      tu_mal: 'Escriu almenys 10 nombres separats per espais o comes.' },
    en: { llei: 'Benford', obs: 'Observed', n: 'Numbers', d1: 'Start with 1', d9: 'Start with 9', dist: 'Distance to Benford',
      msg: { p2: 'Powers of 2 follow the law almost perfectly.', fib: 'So do the Fibonacci numbers: they grow by a factor of φ ≈ 1.618 each time.', fact: 'Factorials grow so fast that their first digit spreads out just as Benford says.', prod: 'Multiplying random numbers ends up as Benford: the logarithm of the product spreads out evenly.', unif: 'With random numbers from 1 to 999, every first digit is equally likely (1/9 ≈ 11%). Benford fails here.', tu: 'Your numbers.' },
      tu_mal: 'Type at least 10 numbers separated by spaces or commas.' },
  };
  const TX = TT[L] || TT.es;
  const BEN = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9].map(d => d ? Math.log10(1 + 1 / d) : 0);
  // Primera xifra a partir del logaritme decimal (serveix per a nombres enormes).
  const deLog = lg => { const f = lg - Math.floor(lg); return Math.min(9, Math.max(1, Math.floor(Math.pow(10, f) + 1e-9))); };
  const primera = x => { x = Math.abs(x); if (!x || !isFinite(x)) return 0; return deLog(Math.log10(x)); };
  const LPHI = Math.log10((1 + Math.sqrt(5)) / 2), LS5 = Math.log10(Math.sqrt(5));
  const LLISTES = {
    p2: n => { const r = []; for (let k = 0; k < n; k++) r.push(deLog(k * Math.LOG10E * Math.LN2)); return r; },
    fib: n => { const r = []; let a = 1, b = 1; for (let k = 1; k <= n; k++) { if (k < 70) { r.push(primera(a)); [a, b] = [b, a + b]; } else r.push(deLog(k * LPHI - LS5)); } return r; },
    fact: n => { const r = []; let s = 0; for (let k = 1; k <= n; k++) { s += Math.log10(k); r.push(deLog(s)); } return r; },
    prod: n => { const r = []; for (let k = 0; k < n; k++) { let s = 0; for (let j = 0; j < 8; j++) s += Math.log10(1 + Math.random() * 99); r.push(deLog(s)); } return r; },
    unif: n => { const r = []; for (let k = 0; k < n; k++) r.push(primera(1 + Math.floor(Math.random() * 999))); return r; },
  };
  const compta = xs => { const c = Array(10).fill(0); for (const d of xs) if (d) c[d]++; return c; };
  if (typeof module !== 'undefined') { module.exports = { BEN, LLISTES, primera, compta, deLog }; return; }

  const arrel = document.getElementById('benford');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#bf-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 460;
  const E = { l: 'p2', n: 1000, xs: [] };
  const dk = () => document.documentElement.dataset.theme === 'dark';
  const pc = x => (100 * x).toLocaleString(LOC, { minimumFractionDigits: 1, maximumFractionDigits: 1 }) + ' %';
  function genera() {
    if (E.l === 'tu') {
      const v = ($('#bf-tu').value.match(/-?\d+(?:[.,]\d+)?/g) || []).map(s => parseFloat(s.replace(',', '.'))).filter(x => x);
      E.xs = v.map(primera);
    } else E.xs = LLISTES[E.l](E.n);
    pinta();
  }
  function pinta() {
    const c = compta(E.xs), N = c.reduce((a, b) => a + b, 0);
    cx.clearRect(0, 0, CW, CH);
    const X0 = 60, Y0 = 20, W = CW - 80, H = CH - 70, mx = 0.36, Y = p => Y0 + H - p / mx * H, bw = W / 9;
    cx.font = '14px system-ui, sans-serif'; cx.textAlign = 'right'; cx.fillStyle = dk() ? '#aaa' : '#666'; cx.strokeStyle = dk() ? '#444' : '#ddd'; cx.lineWidth = 1;
    for (let p = 0; p <= 0.351; p += 0.05) { cx.beginPath(); cx.moveTo(X0, Y(p)); cx.lineTo(X0 + W, Y(p)); cx.stroke(); cx.fillText(Math.round(p * 100) + ' %', X0 - 8, Y(p) + 5); }
    cx.textAlign = 'center';
    for (let d = 1; d <= 9; d++) {
      const x = X0 + (d - 1) * bw, p = N ? c[d] / N : 0;
      cx.fillStyle = '#2a9d8f'; cx.fillRect(x + bw * 0.18, Y(p), bw * 0.64, Y(0) - Y(p));
      cx.fillStyle = dk() ? '#eee' : '#222'; cx.font = '600 17px system-ui, sans-serif'; cx.fillText(d, x + bw / 2, Y(0) + 24);
    }
    cx.strokeStyle = '#e76f51'; cx.lineWidth = 3; cx.beginPath();
    for (let d = 1; d <= 9; d++) { const x = X0 + (d - 0.5) * bw; cx[d > 1 ? 'lineTo' : 'moveTo'](x, Y(BEN[d])); }
    cx.stroke(); cx.fillStyle = '#e76f51';
    for (let d = 1; d <= 9; d++) { cx.beginPath(); cx.arc(X0 + (d - 0.5) * bw, Y(BEN[d]), 5, 0, 2 * Math.PI); cx.fill(); }
    let dist = 0; for (let d = 1; d <= 9; d++) dist += Math.abs((N ? c[d] / N : 0) - BEN[d]);
    $('#bf-dades').innerHTML = `<div><dt>${TX.n}</dt><dd>${N.toLocaleString(LOC)}</dd></div><div><dt>${TX.d1}</dt><dd>${N ? pc(c[1] / N) : '—'} <span>${TX.llei}: ${pc(BEN[1])}</span></dd></div><div><dt>${TX.d9}</dt><dd>${N ? pc(c[9] / N) : '—'} <span>${TX.llei}: ${pc(BEN[9])}</span></dd></div><div><dt>${TX.dist}</dt><dd>${N ? pc(dist / 2) : '—'}</dd></div>`;
    const m = $('#bf-msg');
    if (E.l === 'tu' && N < 10) { m.textContent = TX.tu_mal; m.className = 'kb-msg'; } else { m.textContent = TX.msg[E.l]; m.className = 'kb-msg ok'; }
  }
  const marca = (sel, b) => arrel.querySelectorAll(sel).forEach(x => { const on = x === b; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); });
  arrel.querySelectorAll('button[data-l]').forEach(b => b.addEventListener('click', () => { E.l = b.dataset.l; arrel.dataset.l = E.l; marca('button[data-l]', b); genera(); }));
  arrel.querySelectorAll('button[data-n]').forEach(b => b.addEventListener('click', () => { E.n = +b.dataset.n; marca('button[data-n]', b); genera(); }));
  $('#bf-tu').addEventListener('input', () => { if (E.l === 'tu') genera(); });
  marca('button[data-l]', arrel.querySelector('button[data-l="p2"]')); marca('button[data-n]', arrel.querySelector('button[data-n="1000"]'));
  arrel.dataset.l = 'p2';
  new MutationObserver(pinta).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  genera();
})();
