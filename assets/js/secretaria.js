// ─── EL PROBLEMA DE LA SECRETÀRIA, al racó «Jocs i curiositats» (/docencia/juegos/secretaria/).
// Els candidats passen d'un en un i cal decidir a l'acte, sense tornar enrere. La millor
// estratègia: deixar passar el 37 % (n/e) i quedar-se amb el primer que superi tots els anteriors.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { cand: (i, n) => `Candidato ${i} de ${n}`, millor: 'Es el mejor de todos los que has visto.', lloc: (k, m) => `Es el ${k}.º de los ${m} que has visto.`, primer: 'Es el primero: todavía no tienes con quién compararlo.',
      ultim: 'Es el último: te lo quedas sí o sí.', encert: 'Has elegido al mejor de todos.', error: k => `Has elegido al ${k}.º de todos. El mejor era el marcado en verde.`, partides: 'Partidas', encerts: 'Aciertos',
      salta: 'Dejar pasar', prob: 'Probabilidad de elegir al mejor', sim: 'Simulado', teo: 'Teórico', opt: (r, p) => `El mejor resultado se consigue dejando pasar ${r} y da ${p}.` },
    ca: { cand: (i, n) => `Candidat ${i} de ${n}`, millor: 'És el millor de tots els que has vist.', lloc: (k, m) => `És el ${k}è dels ${m} que has vist.`, primer: 'És el primer: encara no tens amb qui comparar-lo.',
      ultim: 'És l\'últim: te\'l quedes sí o sí.', encert: 'Has triat el millor de tots.', error: k => `Has triat el ${k}è de tots. El millor era el marcat en verd.`, partides: 'Partides', encerts: 'Encerts',
      salta: 'Deixar passar', prob: 'Probabilitat de triar el millor', sim: 'Simulat', teo: 'Teòric', opt: (r, p) => `El millor resultat s'aconsegueix deixant-ne passar ${r} i dona ${p}.` },
    en: { cand: (i, n) => `Candidate ${i} of ${n}`, millor: 'Best of all you have seen so far.', lloc: (k, m) => `Ranked ${k} of the ${m} you have seen.`, primer: 'The first one: nothing to compare it with yet.',
      ultim: 'The last one: you have to take it.', encert: 'You chose the best of all.', error: k => `You chose number ${k} overall. The best one is marked in green.`, partides: 'Games', encerts: 'Successes',
      salta: 'Let pass', prob: 'Chance of choosing the best', sim: 'Simulated', teo: 'Theoretical', opt: (r, p) => `The best result comes from letting ${r} pass, and gives ${p}.` },
  };
  const TX = TT[L] || TT.es;
  if (L === 'ca') TX.lloc = (k, m) => `És el ${k === 1 ? '1r' : k === 2 ? '2n' : k === 3 ? '3r' : k === 4 ? '4t' : k + 'è'} dels ${m} que has vist.`;
  // Probabilitat d'èxit deixant passar els r primers de n.
  const P = (n, r) => { if (r === 0) return 1 / n; let s = 0; for (let i = r + 1; i <= n; i++) s += 1 / (i - 1); return r / n * s; };
  const millorR = n => { let b = 0; for (let r = 1; r < n; r++) if (P(n, r) > P(n, b)) b = r; return b; };
  const barreja = n => { const a = Array.from({ length: n }, (_, i) => i + 1); for (let i = n - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  // Una partida amb l'estratègia r: torna si s'encerta el millor (valor n).
  function juga(n, r) { const a = barreja(n); let m = 0; for (let i = 0; i < r; i++) m = Math.max(m, a[i]); for (let i = r; i < n; i++) if (a[i] > m) return a[i] === n; return a[n - 1] === n; }
  if (typeof module !== 'undefined') { module.exports = { P, millorR, juga }; return; }

  const arrel = document.getElementById('secretaria');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#sc-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 420;
  const E = { tab: 'joc', n: 10, a: [], i: 0, fi: false, part: 0, enc: 0, sn: 20, r: 7, sim: null };
  const dk = () => document.documentElement.dataset.theme === 'dark';
  const pc = x => (100 * x).toLocaleString(LOC, { maximumFractionDigits: 1 }) + ' %';
  const marca = (sel, b) => arrel.querySelectorAll(sel).forEach(x => { const on = x === b; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); });
  function nova() { E.a = barreja(E.n); E.i = 0; E.fi = false; pintaJoc(); }
  function pintaJoc() {
    const vist = E.a.slice(0, E.i + 1), act = E.a[E.i], k = vist.filter(v => v > act).length + 1;
    $('#sc-fila').innerHTML = E.a.map((v, j) => {
      let c = 'sc-c';
      if (j < E.i) c += ' passat'; else if (j === E.i) c += ' actual'; else c += ' futur';
      if (E.fi && v === E.n) c += ' millor';
      // Abans d'acabar només es veu l'ordre entre els ja vistos, no la puntuació real.
      const rel = vist.filter(w => w <= v).length / vist.length, alt = E.fi ? Math.round(18 + 82 * v / E.n) : j <= E.i ? Math.round(18 + 82 * rel) : 0;
      return `<span class="${c}"><i style="height:${alt}%"></i><b>${E.fi ? v : j + 1}</b></span>`;
    }).join('');
    $('#sc-cand').textContent = TX.cand(E.i + 1, E.n);
    const m = $('#sc-msg');
    if (E.fi) { const pos = E.n - act + 1; m.textContent = pos === 1 ? TX.encert : TX.error(pos); m.className = 'kb-msg' + (pos === 1 ? ' ok' : ''); }
    else { m.textContent = E.i === E.n - 1 ? TX.ultim : E.i === 0 ? TX.primer : k === 1 ? TX.millor : TX.lloc(k, vist.length); m.className = 'kb-msg'; }
    $('#sc-tria').disabled = E.fi; $('#sc-seg').disabled = E.fi || E.i === E.n - 1;
    $('#sc-dades').innerHTML = `<div><dt>${TX.partides}</dt><dd>${E.part}</dd></div><div><dt>${TX.encerts}</dt><dd>${E.enc}${E.part ? ` <span>${pc(E.enc / E.part)}</span>` : ''}</dd></div>`;
  }
  function tria() { E.fi = true; E.part++; if (E.a[E.i] === E.n) E.enc++; pintaJoc(); }
  function pintaEst() {
    const n = E.sn, r = Math.min(E.r, n - 1), X0 = 70, Y0 = 20, W = CW - 100, H = CH - 70, X = k => X0 + k / (n - 1) * W, Y = p => Y0 + H - p / 0.6 * H;
    cx.clearRect(0, 0, CW, CH);
    cx.font = '13px system-ui, sans-serif'; cx.fillStyle = dk() ? '#aaa' : '#666'; cx.strokeStyle = dk() ? '#444' : '#ddd'; cx.lineWidth = 1; cx.textAlign = 'right';
    for (let p = 0; p <= 0.6001; p += 0.1) { cx.beginPath(); cx.moveTo(X0, Y(p)); cx.lineTo(X0 + W, Y(p)); cx.stroke(); cx.fillText(Math.round(p * 100) + ' %', X0 - 8, Y(p) + 4); }
    cx.textAlign = 'center'; for (const k of [0, Math.round((n - 1) / 4), Math.round((n - 1) / 2), Math.round(3 * (n - 1) / 4), n - 1]) cx.fillText(k, X(k), Y0 + H + 20);
    cx.fillText(TX.salta, X0 + W / 2, Y0 + H + 42);
    cx.setLineDash([5, 5]); cx.strokeStyle = dk() ? '#999' : '#888'; cx.beginPath(); cx.moveTo(X0, Y(1 / Math.E)); cx.lineTo(X0 + W, Y(1 / Math.E)); cx.stroke(); cx.setLineDash([]);
    cx.textAlign = 'left'; cx.fillText('1/e', X0 + W + 4, Y(1 / Math.E) + 4);
    cx.strokeStyle = '#2a9d8f'; cx.lineWidth = 3; cx.beginPath();
    for (let k = 0; k < n; k++) cx[k ? 'lineTo' : 'moveTo'](X(k), Y(P(n, k)));
    cx.stroke();
    cx.fillStyle = '#e76f51'; cx.beginPath(); cx.arc(X(r), Y(P(n, r)), 7, 0, 2 * Math.PI); cx.fill();
    if (E.sim && E.sim.n === n && E.sim.r === r) { cx.strokeStyle = '#7c3aed'; cx.lineWidth = 3; cx.beginPath(); cx.arc(X(r), Y(E.sim.p), 9, 0, 2 * Math.PI); cx.stroke(); }
    const b = millorR(n);
    $('#sc-r-val').textContent = r; $('#sc-n-val').textContent = n;
    $('#sc-e-dades').innerHTML = `<div><dt><span class="sf-l" style="border-color:#e76f51"></span>${TX.teo}</dt><dd>${pc(P(n, r))}</dd></div>` +
      (E.sim && E.sim.n === n && E.sim.r === r ? `<div><dt><span class="sf-l" style="border-color:#7c3aed"></span>${TX.sim}</dt><dd>${pc(E.sim.p)} <span>(${E.sim.k.toLocaleString(LOC)})</span></dd></div>` : '');
    $('#sc-e-msg').textContent = TX.opt(b, pc(P(n, b)));
  }
  function pinta() { arrel.dataset.tab = E.tab; marca('button[data-tab]', arrel.querySelector(`button[data-tab="${E.tab}"]`)); if (E.tab === 'joc') pintaJoc(); else pintaEst(); }
  arrel.querySelectorAll('button[data-tab]').forEach(b => b.addEventListener('click', () => { E.tab = b.dataset.tab; pinta(); }));
  arrel.querySelectorAll('button[data-n]').forEach(b => b.addEventListener('click', () => { E.n = +b.dataset.n; marca('button[data-n]', b); nova(); }));
  $('#sc-seg').addEventListener('click', () => { if (E.i < E.n - 1) { E.i++; pintaJoc(); } });
  $('#sc-tria').addEventListener('click', tria);
  $('#sc-nova').addEventListener('click', nova);
  $('#sc-n').addEventListener('input', () => { E.sn = +$('#sc-n').value; const s = $('#sc-r'); s.max = E.sn - 1; if (E.r > E.sn - 1) E.r = E.sn - 1; s.value = E.r; pintaEst(); });
  $('#sc-r').addEventListener('input', () => { E.r = +$('#sc-r').value; pintaEst(); });
  $('#sc-sim').addEventListener('click', () => { const K = 5000; let ok = 0; for (let i = 0; i < K; i++) if (juga(E.sn, E.r)) ok++; E.sim = { n: E.sn, r: E.r, p: ok / K, k: K }; pintaEst(); });
  new MutationObserver(() => { if (E.tab === 'est') pintaEst(); }).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  marca('button[data-n]', arrel.querySelector('button[data-n="10"]'));
  E.a = barreja(E.n); pinta();
})();
