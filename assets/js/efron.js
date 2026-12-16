// ─── ELS DAUS D'EFRON (daus no transitius), al racó «Jocs i curiositats» (/docencia/juegos/dados-efron/).
// Quatre daus: A guanya B, B guanya C, C guanya D… i D guanya A, cadascun 2 de cada 3 vegades.
// Tries un dau, l'ordinador tria després, i sempre en té un de millor.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { tria: 'Elige tu dado. Yo elijo después.', jo: d => `Yo me quedo con el ${d}.`, tu: 'Tú', ordi: 'Yo', tirades: 'Tiradas', guanyes: 'Ganas tú', guanyo: 'Gano yo',
      fi: (a, b, n) => `Tras ${n.toLocaleString(LOC)} tiradas: tú ${a.toLocaleString(LOC)}, yo ${b.toLocaleString(LOC)}. ${b > a ? 'Gano yo, como era de esperar: mi dado gana 2 de cada 3 veces.' : 'Has tenido suerte: a la larga mi dado gana 2 de cada 3 veces.'}`,
      taula: 'Probabilidad de que el dado de la fila gane al de la columna', ult: (a, b) => `Última tirada: tú ${a}, yo ${b}.` },
    ca: { tria: 'Tria el teu dau. Jo tries després.', jo: d => `Jo em quedo el ${d}.`, tu: 'Tu', ordi: 'Jo', tirades: 'Tirades', guanyes: 'Guanyes tu', guanyo: 'Guanyo jo',
      fi: (a, b, n) => `Després de ${n.toLocaleString(LOC)} tirades: tu ${a.toLocaleString(LOC)}, jo ${b.toLocaleString(LOC)}. ${b > a ? 'Guanyo jo, com era d\'esperar: el meu dau guanya 2 de cada 3 vegades.' : 'Has tingut sort: a la llarga el meu dau guanya 2 de cada 3 vegades.'}`,
      taula: 'Probabilitat que el dau de la fila guanyi el de la columna', ult: (a, b) => `Última tirada: tu ${a}, jo ${b}.` },
    en: { tria: 'Choose your die. I choose after you.', jo: d => `I'll take ${d}.`, tu: 'You', ordi: 'Me', tirades: 'Rolls', guanyes: 'You win', guanyo: 'I win',
      fi: (a, b, n) => `After ${n.toLocaleString(LOC)} rolls: you ${a.toLocaleString(LOC)}, me ${b.toLocaleString(LOC)}. ${b > a ? 'I win, as expected: my die wins 2 times out of 3.' : 'You were lucky: in the long run my die wins 2 times out of 3.'}`,
      taula: 'Probability that the row die beats the column die', ult: (a, b) => `Last roll: you ${a}, me ${b}.` },
  };
  const TX = TT[L] || TT.es;
  const DAUS = { A: [4, 4, 4, 4, 0, 0], B: [3, 3, 3, 3, 3, 3], C: [6, 6, 2, 2, 2, 2], D: [5, 5, 5, 1, 1, 1] };
  const COL = { A: '#e76f51', B: '#2a9d8f', C: '#7c3aed', D: '#e9a400' };
  // Probabilitat que x guanyi y (no hi ha empats amb aquests daus).
  const guanya = (x, y) => { let g = 0; for (const a of DAUS[x]) for (const b of DAUS[y]) if (a > b) g++; return g / 36; };
  // El dau que guanya cada dau: el cicle A > B > C > D > A.
  const VENC = { A: 'D', B: 'A', C: 'B', D: 'C' };
  if (typeof module !== 'undefined') { module.exports = { DAUS, guanya, VENC }; return; }

  const arrel = document.getElementById('efron');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const E = { tu: null, jo: null, a: 0, b: 0, n: 0 };
  const cara = (v, col) => `<span class="ef-cara" style="--c:${col}">${v}</span>`;
  const dau = (k, extra = '') => `<span class="ef-dau${extra}"><b style="color:${COL[k]}">${k}</b><span class="ef-cares">${DAUS[k].map(v => cara(v, COL[k])).join('')}</span></span>`;
  function taula() {
    const ks = Object.keys(DAUS);
    const fr = new Intl.NumberFormat(LOC, { maximumFractionDigits: 2 });
    $('#ef-taula').innerHTML = `<caption>${TX.taula}</caption><tr><th></th>${ks.map(k => `<th style="color:${COL[k]}">${k}</th>`).join('')}</tr>` +
      ks.map(x => `<tr><th style="color:${COL[x]}">${x}</th>${ks.map(y => { if (x === y) return '<td>—</td>'; const p = guanya(x, y), n = Math.round(p * 36); return `<td class="${p > 0.5 ? 'ef-g' : ''}">${n}/36 <small>${fr.format(p)}</small></td>`; }).join('')}</tr>`).join('');
  }
  function pinta(ult) {
    arrel.querySelectorAll('button[data-dau]').forEach(b => { const on = b.dataset.dau === E.tu; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    $('#ef-joc').hidden = !E.tu;
    if (!E.tu) { $('#ef-msg').textContent = TX.tria; $('#ef-msg').className = 'kb-msg'; return; }
    $('#ef-cara-tu').innerHTML = `<span>${TX.tu}</span>` + dau(E.tu) + (ult ? cara(ult[0], COL[E.tu]) : '');
    $('#ef-cara-jo').innerHTML = `<span>${TX.ordi}</span>` + dau(E.jo) + (ult ? cara(ult[1], COL[E.jo]) : '');
    $('#ef-dades').innerHTML = `<div><dt>${TX.tirades}</dt><dd>${E.n.toLocaleString(LOC)}</dd></div><div><dt>${TX.guanyes}</dt><dd>${E.a.toLocaleString(LOC)}</dd></div><div><dt>${TX.guanyo}</dt><dd>${E.b.toLocaleString(LOC)}</dd></div>`;
    const m = $('#ef-msg');
    if (!E.n) { m.textContent = TX.jo(E.jo); m.className = 'kb-msg'; }
    else if (E.n === 1 && ult) { m.textContent = TX.ult(ult[0], ult[1]); m.className = 'kb-msg'; }
    else { m.textContent = TX.fi(E.a, E.b, E.n); m.className = 'kb-msg' + (E.b > E.a ? '' : ' ok'); }
  }
  const tira = k => DAUS[k][Math.floor(Math.random() * 6)];
  function juga(n) {
    let ult;
    for (let i = 0; i < n; i++) { const a = tira(E.tu), b = tira(E.jo); ult = [a, b]; E.n++; if (a > b) E.a++; else E.b++; }
    pinta(n === 1 ? ult : null);
  }
  arrel.querySelectorAll('button[data-dau]').forEach(b => {
    b.innerHTML = dau(b.dataset.dau);
    b.addEventListener('click', () => { E.tu = b.dataset.dau; E.jo = VENC[E.tu]; E.a = E.b = E.n = 0; pinta(); });
  });
  arrel.querySelectorAll('button[data-t]').forEach(b => b.addEventListener('click', () => juga(+b.dataset.t)));
  taula(); pinta();
})();
