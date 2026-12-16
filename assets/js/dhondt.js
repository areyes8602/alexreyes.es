// ─── COM ES REPARTEIXEN ELS ESCONS, al racó «Jocs i curiositats» (/docencia/juegos/votaciones/).
// Els mateixos vots repartits amb D'Hondt, Sainte-Laguë i restes més grans (Hamilton), amb
// llindar. I la paradoxa de Condorcet: amb tres opcions, la majoria pot fer un cicle.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { part: 'Partido', vots: 'Votos', pc: '%', met: { dh: "D'Hondt", sl: 'Sainte-Laguë', hm: 'Restos mayores' }, sota: 'bajo el umbral', taula: (e) => `D'Hondt: se dividen los votos de cada partido entre 1, 2, 3… y los ${e} cocientes más grandes se llevan un escaño.`,
      dif: 'Los tres métodos dan el mismo reparto.', noDif: 'Con estos votos los métodos no coinciden: mira las diferencias en negrita.', noms: ['Azul', 'Rojo', 'Verde', 'Lila', 'Ocre'],
      cand: 'Opción', guanya: 'Gana', mes: 'Más votada (mayoría simple)', borda: 'Borda (2, 1 y 0 puntos)', cond: 'Condorcet (gana a todas cara a cara)', cicle: 'Nadie: hay un ciclo', ordre: 'Orden de preferencia', grups: 'Personas',
      vs: (a, b, x, y) => `${a} contra ${b}: ${x} a ${y}`, cicleTxt: 'La mayoría prefiere X a Y, Y a Z… y Z a X. Las preferencias del grupo no son transitivas aunque las de cada persona sí lo sean.', empat: 'empate' },
    ca: { part: 'Partit', vots: 'Vots', pc: '%', met: { dh: "D'Hondt", sl: 'Sainte-Laguë', hm: 'Restes més grans' }, sota: 'sota el llindar', taula: (e) => `D'Hondt: es divideixen els vots de cada partit entre 1, 2, 3… i els ${e} quocients més grans s'emporten un escó.`,
      dif: 'Els tres mètodes donen el mateix repartiment.', noDif: 'Amb aquests vots els mètodes no coincideixen: mira les diferències en negreta.', noms: ['Blau', 'Vermell', 'Verd', 'Lila', 'Ocre'],
      cand: 'Opció', guanya: 'Guanya', mes: 'Més votada (majoria simple)', borda: 'Borda (2, 1 i 0 punts)', cond: 'Condorcet (guanya totes cara a cara)', cicle: 'Ningú: hi ha un cicle', ordre: 'Ordre de preferència', grups: 'Persones',
      vs: (a, b, x, y) => `${a} contra ${b}: ${x} a ${y}`, cicleTxt: 'La majoria prefereix X a Y, Y a Z… i Z a X. Les preferències del grup no són transitives encara que les de cada persona sí que ho siguin.', empat: 'empat' },
    en: { part: 'Party', vots: 'Votes', pc: '%', met: { dh: "D'Hondt", sl: 'Sainte-Laguë', hm: 'Largest remainder' }, sota: 'below the threshold', taula: (e) => `D'Hondt: each party's votes are divided by 1, 2, 3… and the ${e} largest quotients each win a seat.`,
      dif: 'All three methods give the same result.', noDif: 'With these votes the methods disagree: the differences are in bold.', noms: ['Blue', 'Red', 'Green', 'Lilac', 'Ochre'],
      cand: 'Option', guanya: 'Winner', mes: 'Most first choices (plurality)', borda: 'Borda (2, 1 and 0 points)', cond: 'Condorcet (beats every other head to head)', cicle: 'None: there is a cycle', ordre: 'Order of preference', grups: 'People',
      vs: (a, b, x, y) => `${a} against ${b}: ${x} to ${y}`, cicleTxt: 'The majority prefers X to Y, Y to Z… and Z to X. The group\'s preferences are not transitive even though each person\'s are.', empat: 'tie' },
  };
  const TX = TT[L] || TT.es;
  const COLS = ['#2563eb', '#d62828', '#2a9d8f', '#9b5de5', '#c08a2b'];
  // Mètodes de divisors: D'Hondt (1, 2, 3…) i Sainte-Laguë (1, 3, 5…).
  function divisors(vots, e, div) {
    const s = vots.map(() => 0);
    for (let k = 0; k < e; k++) { let b = -1, bq = -1; vots.forEach((v, i) => { const q = v / div(s[i]); if (v > 0 && q > bq) { bq = q; b = i; } }); if (b < 0) break; s[b]++; }
    return s;
  }
  const dhondt = (v, e) => divisors(v, e, k => k + 1);
  const santelague = (v, e) => divisors(v, e, k => 2 * k + 1);
  // Hamilton: quota de Hare i els escons que falten per a les restes més grans.
  function hamilton(v, e) {
    const T = v.reduce((a, b) => a + b, 0); if (!T) return v.map(() => 0);
    const q = v.map(x => x * e / T), s = q.map(Math.floor); let falta = e - s.reduce((a, b) => a + b, 0);
    q.map((x, i) => [x - Math.floor(x), i]).sort((a, b) => b[0] - a[0]).forEach(([, i]) => { if (falta > 0 && v[i] > 0) { s[i]++; falta--; } });
    return s;
  }
  const llindar = (v, u) => { const T = v.reduce((a, b) => a + b, 0); return v.map(x => (T && x / T * 100 >= u ? x : 0)); };
  // Condorcet amb tres opcions: ordres X>Y>Z, X>Z>Y, Y>X>Z, Y>Z>X, Z>X>Y, Z>Y>X.
  const ORDRES = ['XYZ', 'XZY', 'YXZ', 'YZX', 'ZXY', 'ZYX'];
  function recompte(g) {
    const pr = { X: 0, Y: 0, Z: 0 }, bo = { X: 0, Y: 0, Z: 0 }, cc = {};
    ORDRES.forEach((o, i) => { const n = g[i] || 0; pr[o[0]] += n; bo[o[0]] += 2 * n; bo[o[1]] += n; for (let a = 0; a < 3; a++) for (let b = a + 1; b < 3; b++) cc[o[a] + o[b]] = (cc[o[a] + o[b]] || 0) + n; });
    const cara = (a, b) => cc[a + b] || 0;
    const condorcet = ['X', 'Y', 'Z'].find(a => ['X', 'Y', 'Z'].every(b => b === a || cara(a, b) > cara(b, a))) || null;
    const max = o => { const m = Math.max(...Object.values(o)); const w = Object.keys(o).filter(k => o[k] === m); return w.length === 1 ? w[0] : null; };
    return { pr, bo, cara, condorcet, mes: max(pr), borda: max(bo) };
  }
  if (typeof module !== 'undefined') { module.exports = { dhondt, santelague, hamilton, llindar, recompte }; return; }

  const arrel = document.getElementById('dhondt');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const PRESETS = { a: [41000, 29000, 15000, 9000, 6000], b: [34000, 33000, 18000, 2900, 12100], c: [60000, 25000, 10000, 3000, 2000] };
  const CPRE = { cicle: [1, 0, 0, 1, 1, 0], tres: [6, 0, 0, 4, 0, 5], clar: [5, 2, 1, 3, 1, 0] };
  const E = { tab: 'rep', v: PRESETS.a.slice(), e: 7, u: 3, g: CPRE.tres.slice() };
  const marca = (sel, b) => arrel.querySelectorAll(sel).forEach(x => { const on = x === b; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); });
  const nf = x => x.toLocaleString(LOC);
  function entrades() {
    $('#dh-vots').innerHTML = TX.noms.map((n, i) => `<label class="dh-p"><span class="by-l" style="background:${COLS[i]}"></span>${n}<input type="number" min="0" step="100" inputmode="numeric" data-i="${i}" value="${E.v[i]}" aria-label="${TX.vots} ${n}"></label>`).join('');
    $('#dh-vots').querySelectorAll('input').forEach(x => x.addEventListener('input', () => { E.v[+x.dataset.i] = Math.max(0, +x.value || 0); pintaRep(); }));
  }
  function pintaRep() {
    const T = E.v.reduce((a, b) => a + b, 0), v = llindar(E.v, E.u), e = E.e;
    const R = { dh: dhondt(v, e), sl: santelague(v, e), hm: hamilton(v, e) };
    const iguals = R.dh.every((x, i) => x === R.sl[i] && x === R.hm[i]);
    $('#dh-res').innerHTML = `<tr><th>${TX.part}</th><th>${TX.vots}</th>${Object.keys(R).map(k => `<th>${TX.met[k]}</th>`).join('')}</tr>` + TX.noms.map((n, i) => {
      const fora = E.v[i] > 0 && !v[i], pc = T ? (100 * E.v[i] / T).toLocaleString(LOC, { maximumFractionDigits: 1 }) + ' %' : '—';
      const cel = k => { const d = !iguals && (R[k][i] !== R.dh[i] || R[k][i] !== R.sl[i] || R[k][i] !== R.hm[i]); return `<td class="dh-e${d ? ' dif' : ''}"><span class="dh-barra">${'<i></i>'.repeat(R[k][i])}</span>${R[k][i]}</td>`; };
      return `<tr style="--c:${COLS[i]}"><th><span class="by-l" style="background:${COLS[i]}"></span>${n}</th><td>${pc}${fora ? ` <small>${TX.sota}</small>` : ''}</td>${Object.keys(R).map(cel).join('')}</tr>`;
    }).join('');
    $('#dh-msg').textContent = iguals ? TX.dif : TX.noDif; $('#dh-msg').className = 'kb-msg' + (iguals ? ' ok' : '');
    // Taula de quocients de D'Hondt.
    const nd = Math.min(e, 10), qs = [];
    v.forEach((x, i) => { for (let d = 1; d <= e; d++) if (x) qs.push(x / d); });
    qs.sort((a, b) => b - a); const tall = qs[e - 1] || Infinity;
    $('#dh-q').innerHTML = `<caption>${TX.taula(e)}</caption><tr><th></th>${Array.from({ length: nd }, (_, d) => `<th>÷${d + 1}</th>`).join('')}</tr>` + TX.noms.map((n, i) => `<tr><th><span class="by-l" style="background:${COLS[i]}"></span>${n}</th>${Array.from({ length: nd }, (_, d) => { const q = v[i] / (d + 1); return `<td class="${v[i] && q >= tall && d < R.dh[i] ? 'on' : ''}">${v[i] ? nf(Math.round(q)) : '—'}</td>`; }).join('')}</tr>`).join('');
    $('#dh-e-val').textContent = e;
  }
  function pintaCond() {
    const r = recompte(E.g);
    $('#dh-g').innerHTML = `<tr><th>${TX.ordre}</th><th>${TX.grups}</th></tr>` + ['XYZ', 'XZY', 'YXZ', 'YZX', 'ZXY', 'ZYX'].map((o, i) => `<tr><td class="dh-o">${o.split('').join(' > ')}</td><td><input type="number" min="0" max="999" inputmode="numeric" data-g="${i}" value="${E.g[i]}" aria-label="${o}"></td></tr>`).join('');
    $('#dh-g').querySelectorAll('input').forEach(x => x.addEventListener('input', () => { E.g[+x.dataset.g] = Math.max(0, Math.min(999, +x.value || 0)); resultat(); }));
    resultat();
  }
  function resultat() {
    const r = recompte(E.g), w = k => k || TX.empat;
    const parells = [['X', 'Y'], ['Y', 'Z'], ['X', 'Z']].map(([a, b]) => `<li>${TX.vs(a, b, r.cara(a, b), r.cara(b, a))}</li>`).join('');
    $('#dh-c').innerHTML = `<ul class="dh-cc">${parells}</ul><dl class="gl-dades"><div><dt>${TX.mes}</dt><dd>${w(r.mes)} <span>X ${r.pr.X} · Y ${r.pr.Y} · Z ${r.pr.Z}</span></dd></div><div><dt>${TX.borda}</dt><dd>${w(r.borda)} <span>X ${r.bo.X} · Y ${r.bo.Y} · Z ${r.bo.Z}</span></dd></div><div><dt>${TX.cond}</dt><dd>${r.condorcet || TX.cicle}</dd></div></dl>`;
    const m = $('#dh-c-msg'); m.textContent = r.condorcet ? '' : TX.cicleTxt; m.className = 'kb-msg';
  }
  function pinta() { arrel.dataset.tab = E.tab; marca('button[data-tab]', arrel.querySelector(`button[data-tab="${E.tab}"]`)); if (E.tab === 'rep') pintaRep(); else pintaCond(); }
  arrel.querySelectorAll('button[data-tab]').forEach(b => b.addEventListener('click', () => { E.tab = b.dataset.tab; pinta(); }));
  arrel.querySelectorAll('button[data-u]').forEach(b => b.addEventListener('click', () => { E.u = +b.dataset.u; marca('button[data-u]', b); pintaRep(); }));
  arrel.querySelectorAll('button[data-pre]').forEach(b => b.addEventListener('click', () => { E.v = PRESETS[b.dataset.pre].slice(); entrades(); pintaRep(); }));
  arrel.querySelectorAll('button[data-cpre]').forEach(b => b.addEventListener('click', () => { E.g = CPRE[b.dataset.cpre].slice(); pintaCond(); }));
  $('#dh-e').addEventListener('input', () => { E.e = +$('#dh-e').value; pintaRep(); });
  marca('button[data-u]', arrel.querySelector('button[data-u="3"]'));
  entrades(); pinta();
})();
