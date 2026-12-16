// ─── LA PARADOXA DE SIMPSON, al racó «Jocs i curiositats» (/docencia/juegos/simpson/).
// Dues opcions (A i B) comparades en dos grups: A guanya en cada grup però B
// guanya en el total, perquè els grups no tenen la mateixa mida. Hi ha dos
// exemples amb dades publicades i un de propi amb les xifres editables.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const pc = x => isFinite(x) ? (100 * x).toLocaleString(LOC, { maximumFractionDigits: 1 }) + ' %' : '—';
  const TT = {
    es: {
      ex: {
        rinyo: { a: 'Tratamiento A', b: 'Tratamiento B', g: ['Cálculos pequeños', 'Cálculos grandes'], que: 'éxitos', font: 'Cálculos renales: Charig et al., British Medical Journal, 1986.' },
        bat: { a: 'Derek Jeter', b: 'David Justice', g: ['1995', '1996'], que: 'golpes buenos (hits por turno)', font: 'Béisbol: temporadas 1995 y 1996 de la MLB.' },
        propi: { a: 'Opción A', b: 'Opción B', g: ['Grupo 1', 'Grupo 2'], que: 'éxitos', font: 'Cambia los números y mira cuándo aparece la paradoja.' },
      },
      total: 'Total', guanya: (q, x) => `${q}: gana ${x}`, para: (a, b) => `Paradoja: ${a} gana en los dos grupos, pero ${b} gana en el total.`, no: 'Aquí no hay paradoja: el que gana en los grupos también gana en el total.', exits: 'Éxitos', casos: 'Casos',
    },
    ca: {
      ex: {
        rinyo: { a: 'Tractament A', b: 'Tractament B', g: ['Càlculs petits', 'Càlculs grans'], que: 'èxits', font: 'Càlculs renals: Charig et al., British Medical Journal, 1986.' },
        bat: { a: 'Derek Jeter', b: 'David Justice', g: ['1995', '1996'], que: 'cops bons (hits per torn)', font: 'Beisbol: temporades 1995 i 1996 de la MLB.' },
        propi: { a: 'Opció A', b: 'Opció B', g: ['Grup 1', 'Grup 2'], que: 'èxits', font: 'Canvia els nombres i mira quan apareix la paradoxa.' },
      },
      total: 'Total', guanya: (q, x) => `${q}: guanya ${x}`, para: (a, b) => `Paradoxa: ${a} guanya als dos grups, però ${b} guanya en el total.`, no: "Aquí no hi ha paradoxa: el que guanya als grups també guanya en el total.", exits: 'Èxits', casos: 'Casos',
    },
    en: {
      ex: {
        rinyo: { a: 'Treatment A', b: 'Treatment B', g: ['Small stones', 'Large stones'], que: 'successes', font: 'Kidney stones: Charig et al., British Medical Journal, 1986.' },
        bat: { a: 'Derek Jeter', b: 'David Justice', g: ['1995', '1996'], que: 'hits per at-bat', font: 'Baseball: the 1995 and 1996 MLB seasons.' },
        propi: { a: 'Option A', b: 'Option B', g: ['Group 1', 'Group 2'], que: 'successes', font: 'Change the numbers and see when the paradox appears.' },
      },
      total: 'Total', guanya: (q, x) => `${q}: ${x} wins`, para: (a, b) => `Paradox: ${a} wins in both groups, but ${b} wins overall.`, no: 'No paradox here: whoever wins in the groups also wins overall.', exits: 'Successes', casos: 'Cases',
    },
  };
  const TX = TT[L] || TT.es;
  // [èxits, casos] de A i de B a cada grup.
  const DADES = {
    rinyo: { A: [[81, 87], [192, 263]], B: [[234, 270], [55, 80]] },
    bat: { A: [[12, 48], [183, 582]], B: [[104, 411], [45, 140]] },
    propi: { A: [[18, 20], [30, 80]], B: [[60, 80], [5, 20]] },
  };
  const arrel = document.getElementById('simpson');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const E = { ex: 'rinyo', d: JSON.parse(JSON.stringify(DADES)) };

  function pinta() {
    const t = TX.ex[E.ex], d = E.d[E.ex], edita = E.ex === 'propi';
    const tot = X => [X[0][0] + X[1][0], X[0][1] + X[1][1]];
    const ta = tot(d.A), tb = tot(d.B);
    const r = ([e, n]) => e / n;
    const cel = (k, g, i) => edita ? `<input type="number" min="0" class="sm-in" data-k="${k}" data-g="${g}" data-i="${i}" value="${d[k][g][i]}">` : d[k][g][i].toLocaleString(LOC);
    const fila = (k, nom) => `<tr><th>${nom}</th>${[0, 1].map(g => `<td>${cel(k, g, 0)} / ${cel(k, g, 1)}<b>${pc(r(d[k][g]))}</b></td>`).join('')}<td>${(k === 'A' ? ta : tb).map(x => x.toLocaleString(LOC)).join(' / ')}<b>${pc(r(k === 'A' ? ta : tb))}</b></td></tr>`;
    $('#sm-taula').innerHTML = `<thead><tr><th></th><th>${t.g[0]}</th><th>${t.g[1]}</th><th>${TX.total}</th></tr></thead><tbody>${fila('A', t.a)}${fila('B', t.b)}</tbody>`;
    // Barres: per a cada grup i el total, la proporció d'A i la de B.
    const columnes = [[t.g[0], r(d.A[0]), r(d.B[0])], [t.g[1], r(d.A[1]), r(d.B[1])], [TX.total, r(ta), r(tb)]];
    $('#sm-barres').innerHTML = columnes.map(([n, a, b], i) => `<div class="sm-col${i === 2 ? ' tot' : ''}"><div class="sm-bb"><span class="sm-a" style="height:${(100 * (a || 0)).toFixed(1)}%"><i>${pc(a)}</i></span><span class="sm-b" style="height:${(100 * (b || 0)).toFixed(1)}%"><i>${pc(b)}</i></span></div><small>${n}</small></div>`).join('');
    $('#sm-ll').innerHTML = `<span><i class="sm-a"></i>${t.a}</span><span><i class="sm-b"></i>${t.b}</span>`;
    const g1 = r(d.A[0]) > r(d.B[0]), g2 = r(d.A[1]) > r(d.B[1]), gt = r(ta) > r(tb);
    const par = g1 === g2 && g1 !== gt;
    $('#sm-msg').textContent = par ? (g1 ? TX.para(t.a, t.b) : TX.para(t.b, t.a)) : TX.no;
    $('#sm-msg').className = 'kb-msg' + (par ? ' ok' : '');
    $('#sm-font').textContent = t.font + ' · ' + t.que;
    arrel.querySelectorAll('[data-ex]').forEach(b => { const on = b.dataset.ex === E.ex; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
  }
  arrel.addEventListener('click', ev => { const b = ev.target.closest('button[data-ex]'); if (b) { E.ex = b.dataset.ex; pinta(); } });
  arrel.addEventListener('change', ev => {
    const i = ev.target.closest('.sm-in'); if (!i) return;
    const { k, g } = i.dataset, j = +i.dataset.i, d = E.d.propi[k][+g];
    d[j] = Math.max(0, Math.round(+i.value || 0)); if (d[0] > d[1]) { if (j === 0) d[1] = d[0]; else d[0] = d[1]; }
    if (d[1] === 0) d[1] = 1;
    pinta();
  });
  pinta();
})();
