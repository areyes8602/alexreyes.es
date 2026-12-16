// ─── ELS BARRETS, al racó «Jocs i curiositats» (/docencia/juegos/sombreros/).
// Una fila de persones amb barrets negres o blancs: cadascuna veu els de davant, no el seu.
// Des del final, cadascuna diu un color. Amb l'estratègia de la paritat se salven totes
// menys, potser, la primera que parla.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { negre: 'negro', blanc: 'blanco', inici: 'Pulsa «Siguiente» para que hable la persona del final de la fila. Cada una ve los sombreros de las que tiene delante, pero no el suyo.', atzar: 'Dice un color al azar.', primer: (n, c) => `Ve ${n} sombreros negros delante: es ${n % 2 ? 'impar' : 'par'}, así que dice «${c}». Es la señal para los demás; ella tiene un 50 % de acertar.`, deduc: (v, s, c) => `Ve ${v} negros delante y ha oído decir «negro» ${s} ${s === 1 ? 'vez' : 'veces'} después de la señal. Con la paridad que dio la primera, su sombrero tiene que ser ${c}.`, fi: (k, n) => `Se han salvado ${k} de ${n}.`, sim: (a, p, n, r) => `En ${r.toLocaleString(LOC)} filas de ${n}: al azar se salvan ${a.toLocaleString(LOC, { maximumFractionDigits: 2 })} de media; con la paridad, ${p.toLocaleString(LOC, { maximumFractionDigits: 2 })}.`, salva: 'Salvados', dits: 'Han hablado' },
    ca: { negre: 'negre', blanc: 'blanc', inici: 'Prem «Següent» perquè parli la persona del final de la fila. Cadascuna veu els barrets de les que té davant, però no el seu.', atzar: 'Diu un color a l\'atzar.', primer: (n, c) => `Veu ${n} barrets negres davant: és ${n % 2 ? 'senar' : 'parell'}, així que diu «${c}». És el senyal per als altres; ella té un 50 % d'encertar.`, deduc: (v, s, c) => `Veu ${v} negres davant i ha sentit dir «negre» ${s} ${s === 1 ? 'cop' : 'cops'} després del senyal. Amb la paritat que va donar la primera, el seu barret ha de ser ${c}.`, fi: (k, n) => `S'han salvat ${k} de ${n}.`, sim: (a, p, n, r) => `En ${r.toLocaleString(LOC)} files de ${n}: a l'atzar se'n salven ${a.toLocaleString(LOC, { maximumFractionDigits: 2 })} de mitjana; amb la paritat, ${p.toLocaleString(LOC, { maximumFractionDigits: 2 })}.`, salva: 'Salvats', dits: 'Han parlat' },
    en: { negre: 'black', blanc: 'white', inici: 'Press “Next” to let the person at the back of the line speak. Each one sees the hats of everyone in front, but not their own.', atzar: 'Says a colour at random.', primer: (n, c) => `Sees ${n} black hats ahead: that is ${n % 2 ? 'odd' : 'even'}, so says “${c}”. It is the signal for the others; this person has a 50% chance.`, deduc: (v, s, c) => `Sees ${v} black ahead and has heard “black” ${s} ${s === 1 ? 'time' : 'times'} after the signal. With the parity given by the first, the hat must be ${c}.`, fi: (k, n) => `${k} of ${n} saved.`, sim: (a, p, n, r) => `In ${r.toLocaleString(LOC)} lines of ${n}: at random, ${a.toLocaleString(LOC, { maximumFractionDigits: 2 })} are saved on average; with parity, ${p.toLocaleString(LOC, { maximumFractionDigits: 2 })}.`, salva: 'Saved', dits: 'Have spoken' },
  };
  const TX = TT[L] || TT.es;
  // Barrets: 1 = negre, 0 = blanc. La persona i veu les de davant: índexs 0..i-1. Parla primer la n-1.
  // Torna el que diu cadascuna, en ordre de parla (de n-1 a 0).
  function paritat(b) {
    const n = b.length, dit = Array(n);
    const negresDavant = i => { let s = 0; for (let j = 0; j < i; j++) s += b[j]; return s; };
    dit[n - 1] = negresDavant(n - 1) % 2;
    let oits = 0;                                  // «negre» dits després del senyal
    for (let i = n - 2; i >= 0; i--) { dit[i] = (dit[n - 1] + negresDavant(i) + oits) % 2; oits += dit[i]; }
    return dit;
  }
  const atzar = b => b.map(() => Math.random() < 0.5 ? 1 : 0);
  const salvats = (b, d) => b.reduce((s, x, i) => s + (x === d[i] ? 1 : 0), 0);
  if (typeof module !== 'undefined') { module.exports = { paritat, salvats }; return; }

  const arrel = document.getElementById('barrets');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const E = { n: 10, est: 'par', b: [], dit: [], torn: 0 };
  const color = x => x ? TX.negre : TX.blanc;
  function nova() {
    E.b = Array.from({ length: E.n }, () => Math.random() < 0.5 ? 1 : 0);
    E.dit = E.est === 'par' ? paritat(E.b) : atzar(E.b); E.torn = 0;
    $('#bt-msg').textContent = TX.inici; $('#bt-msg').className = 'kb-msg';
    $('#bt-seg').disabled = false; $('#bt-tots').disabled = false;
    pinta();
  }
  function pinta() {
    // La fila: la primera de l'array és la de davant de tot (a la dreta); parla primer la del final (a l'esquerra).
    const parla = E.torn ? E.n - E.torn : -1;
    let h = '';
    for (let i = E.n - 1; i >= 0; i--) {
      const ja = i >= E.n - E.torn, ok = ja && E.dit[i] === E.b[i];
      h += `<li class="${i === parla ? 'ara' : ''}${ja ? (ok ? ' ok' : ' ko') : ''}"><span class="bt-barret ${E.b[i] ? 'neg' : 'bla'}${ja || $('#bt-veure').checked ? '' : ' amagat'}"></span>` +
        `<span class="bt-cap"></span><span class="bt-dit">${ja ? color(E.dit[i]) : ''}</span></li>`;
    }
    $('#bt-fila').innerHTML = h;
    const fets = E.torn, s = salvats(E.b.slice(E.n - fets), E.dit.slice(E.n - fets));
    $('#bt-dades').innerHTML = `<div><dt>${TX.dits}</dt><dd>${fets} / ${E.n}</dd></div><div><dt>${TX.salva}</dt><dd>${s}</dd></div>`;
  }
  function explica(i) {
    if (E.est !== 'par') return TX.atzar;
    if (i === E.n - 1) { let v = 0; for (let j = 0; j < i; j++) v += E.b[j]; return TX.primer(v, color(E.dit[i])); }
    let v = 0; for (let j = 0; j < i; j++) v += E.b[j];
    let s = 0; for (let j = i + 1; j < E.n - 1; j++) s += E.dit[j];
    return TX.deduc(v, s, color(E.dit[i]));
  }
  function seguent() {
    if (E.torn >= E.n) return;
    E.torn++; const i = E.n - E.torn;
    $('#bt-msg').textContent = explica(i);
    if (E.torn === E.n) { $('#bt-msg').textContent += ' ' + TX.fi(salvats(E.b, E.dit), E.n); $('#bt-seg').disabled = true; $('#bt-tots').disabled = true; }
    pinta();
  }
  $('#bt-seg').addEventListener('click', seguent);
  $('#bt-tots').addEventListener('click', () => { while (E.torn < E.n) seguent(); });
  $('#bt-nova').addEventListener('click', nova);
  $('#bt-veure').addEventListener('change', pinta);
  $('#bt-sim').addEventListener('click', () => {
    const R = 10000; let a = 0, p = 0;
    for (let r = 0; r < R; r++) { const b = Array.from({ length: E.n }, () => Math.random() < 0.5 ? 1 : 0); a += salvats(b, atzar(b)); p += salvats(b, paritat(b)); }
    $('#bt-msg').textContent = TX.sim(a / R, p / R, E.n, R); $('#bt-msg').className = 'kb-msg';
  });
  const tria = (sel, f) => arrel.querySelectorAll(sel).forEach(b => b.addEventListener('click', () => {
    arrel.querySelectorAll(sel).forEach(x => { const on = x === b; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); }); f(b); nova();
  }));
  tria('button[data-n]', b => { E.n = +b.dataset.n; });
  tria('button[data-e]', b => { E.est = b.dataset.e; });
  arrel.querySelector('button[data-n="10"]').classList.add('on'); arrel.querySelector('button[data-e="par"]').classList.add('on');
  nova();
})();
