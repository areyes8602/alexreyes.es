// ─── EL CODI SECRET, al racó «Jocs i curiositats» (/docencia/juegos/codigo-secreto/).
// Cal endevinar un codi de 3 o 4 xifres de l'1 al 6 amb pistes: quantes xifres són al lloc
// bo i quantes hi són però en un altre lloc. Es pot veure quants codis queden possibles i
// deixar que l'ordinador acabi la partida amb el mètode de Knuth (minimax).
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { queden: n => n === 1 ? 'queda 1 código posible' : `quedan ${n.toLocaleString(LOC)} códigos posibles`, inici: 'Elige las cifras y pulsa «Probar». Cada intento te dice cuántas están en su sitio (●) y cuántas están pero en otro sitio (○).', falta: n => `Faltan cifras: el código tiene ${n}.`, guanya: k => `¡Código descubierto en ${k} ${k === 1 ? 'intento' : 'intentos'}!`, ordre: k => `El ordenador lo ha descubierto: ${k} intentos en total. Con el método de Knuth nunca hacen falta más de 5 (con 4 cifras).`, prova: 'Intento', pista: 'Pista' },
    ca: { queden: n => n === 1 ? 'queda 1 codi possible' : `queden ${n.toLocaleString(LOC)} codis possibles`, inici: 'Tria les xifres i prem «Provar». Cada intent et diu quantes són al seu lloc (●) i quantes hi són però en un altre lloc (○).', falta: n => `Falten xifres: el codi en té ${n}.`, guanya: k => `Codi descobert en ${k} ${k === 1 ? 'intent' : 'intents'}!`, ordre: k => `L'ordinador l'ha descobert: ${k} intents en total. Amb el mètode de Knuth mai no en calen més de 5 (amb 4 xifres).`, prova: 'Intent', pista: 'Pista' },
    en: { queden: n => n === 1 ? '1 possible code left' : `${n.toLocaleString(LOC)} possible codes left`, inici: 'Choose the digits and press “Try”. Each guess tells you how many are in the right place (●) and how many are in the code but in another place (○).', falta: n => `Missing digits: the code has ${n}.`, guanya: k => `Code cracked in ${k} ${k === 1 ? 'guess' : 'guesses'}!`, ordre: k => `The computer cracked it: ${k} guesses in total. With Knuth's method 5 are always enough (with 4 digits).`, prova: 'Guess', pista: 'Clue' },
  };
  const TX = TT[L] || TT.es;
  const C = 6;
  // Tots els codis de n xifres (1..6).
  function tots(n) { const r = []; const f = (a) => { if (a.length === n) { r.push(a); return; } for (let d = 1; d <= C; d++) f([...a, d]); }; f([]); return r; }
  // Pista: [al lloc, en un altre lloc].
  function pista(a, b) {
    let n = 0; const ca = Array(C + 1).fill(0), cb = Array(C + 1).fill(0);
    for (let i = 0; i < a.length; i++) { if (a[i] === b[i]) n++; else { ca[a[i]]++; cb[b[i]]++; } }
    let m = 0; for (let d = 1; d <= C; d++) m += Math.min(ca[d], cb[d]);
    return [n, m];
  }
  const clau = p => p[0] * 10 + p[1];
  // Knuth: el codi (de tots) que minimitza el pitjor cas; s'escullen primer els que encara són possibles.
  function knuth(T, S) {
    if (S.length === 1) return S[0];
    let millor = null, pit = Infinity, dinsS = false;
    const enS = new Set(S.map(c => c.join('')));
    for (const g of T) {
      const comp = new Map(); let mx = 0;
      for (const s of S) { const k = clau(pista(g, s)); const v = (comp.get(k) || 0) + 1; comp.set(k, v); if (v > mx) mx = v; if (mx > pit) break; }
      const d = enS.has(g.join(''));
      if (mx < pit || (mx === pit && d && !dinsS)) { pit = mx; millor = g; dinsS = d; }
    }
    return millor;
  }
  function resol(secret, inici) {
    const n = secret.length, T = tots(n); let S = T.slice(); const passos = [];
    let g = inici || (n === 4 ? [1, 1, 2, 2] : [1, 1, 2]);
    for (let k = 0; k < 12; k++) {
      const p = pista(g, secret); passos.push([g, p]);
      if (p[0] === n) return passos;
      S = S.filter(s => { const q = pista(g, s); return q[0] === p[0] && q[1] === p[1]; });
      g = knuth(T, S);
    }
    return passos;
  }
  if (typeof module !== 'undefined') { module.exports = { tots, pista, knuth, resol }; return; }

  const arrel = document.getElementById('codi');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const E = { n: 4, secret: [], actual: [], files: [], S: [], fi: false };
  const bola = d => `<span class="cs-b cs-${d}">${d}</span>`;
  function nou() {
    E.secret = Array.from({ length: E.n }, () => 1 + Math.floor(Math.random() * C));
    E.actual = []; E.files = []; E.S = tots(E.n); E.fi = false;
    $('#cs-msg').textContent = TX.inici; $('#cs-msg').className = 'kb-msg';
    pinta();
  }
  function pinta() {
    const slots = Array.from({ length: E.n }, (_, i) => E.actual[i] ? bola(E.actual[i]) : '<span class="cs-b cs-buit"></span>').join('');
    $('#cs-actual').innerHTML = slots;
    const veure = $('#cs-veure').checked;
    $('#cs-files').innerHTML = E.files.map(([g, p, q], i) => `<li><span class="cs-i">${i + 1}</span><span class="cs-codi">${g.map(bola).join('')}</span>` +
      `<span class="cs-p" aria-label="${p[0]} ● ${p[1]} ○">${'<i class="cs-n"></i>'.repeat(p[0])}${'<i class="cs-o"></i>'.repeat(p[1])}</span>` +
      (veure ? `<span class="cs-q">${TX.queden(q)}</span>` : '') + '</li>').join('');
    $('#cs-quants').textContent = veure ? TX.queden(E.S.length) : '';
    arrel.querySelectorAll('.cs-pad button[data-d]').forEach(b => { b.disabled = E.fi; });
    $('#cs-prova').disabled = E.fi; $('#cs-ordinador').disabled = E.fi;
  }
  function juga(g) {
    const p = pista(g, E.secret);
    E.S = E.S.filter(s => { const q = pista(g, s); return q[0] === p[0] && q[1] === p[1]; });
    E.files.push([g, p, E.S.length]);
    if (p[0] === E.n) E.fi = true;
    return p;
  }
  arrel.querySelectorAll('.cs-pad button[data-d]').forEach(b => b.addEventListener('click', () => { if (E.fi || E.actual.length >= E.n) return; E.actual.push(+b.dataset.d); pinta(); }));
  $('#cs-esborra').addEventListener('click', () => { E.actual.pop(); pinta(); });
  $('#cs-prova').addEventListener('click', () => {
    if (E.actual.length < E.n) { $('#cs-msg').textContent = TX.falta(E.n); $('#cs-msg').className = 'kb-msg'; return; }
    const p = juga(E.actual); E.actual = [];
    if (E.fi) { $('#cs-msg').textContent = TX.guanya(E.files.length); $('#cs-msg').className = 'kb-msg ok'; }
    else $('#cs-msg').textContent = `${TX.prova} ${E.files.length}: ${p[0]} ● · ${p[1]} ○`;
    pinta();
  });
  $('#cs-ordinador').addEventListener('click', () => {
    if (E.fi) return;
    const T = tots(E.n); let g = E.files.length ? knuth(T, E.S) : (E.n === 4 ? [1, 1, 2, 2] : [1, 1, 2]);
    while (!E.fi && E.files.length < 15) { juga(g); if (!E.fi) g = knuth(T, E.S); }
    E.actual = [];
    $('#cs-msg').textContent = TX.ordre(E.files.length); $('#cs-msg').className = 'kb-msg ok';
    pinta();
  });
  $('#cs-nou').addEventListener('click', nou);
  $('#cs-veure').addEventListener('change', pinta);
  arrel.querySelectorAll('button[data-n]').forEach(b => b.addEventListener('click', () => {
    E.n = +b.dataset.n; arrel.querySelectorAll('button[data-n]').forEach(x => { const on = x === b; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); }); nou();
  }));
  arrel.querySelector('button[data-n="4"]').classList.add('on');
  nou();
})();
