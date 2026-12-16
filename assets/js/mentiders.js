// ─── MENTIDERS I VERAÇOS, al racó «Jocs i curiositats» (/docencia/juegos/mentirosos/).
// Dues pestanyes: les dues portes amb dos guardians (un sempre diu la veritat, l'altre
// sempre menteix; només hi ha una pregunta) i l'illa, amb enigmes de qui menteix.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const TT = {
    es: {
      q: ['¿La puerta de la izquierda es la buena?', '¿Tú siempre dices la verdad?', 'Si le preguntara a tu compañero si la puerta de la izquierda es la buena, ¿qué me diría?', 'Si te preguntara si la puerta de la izquierda es la buena, ¿me dirías que sí?'],
      si: 'Sí', no: 'No', diu: g => `El guardián ${g} contesta:`, inici: 'Elige a qué guardián preguntas y qué le preguntas. Solo puedes hacer una pregunta; después, abre una puerta.', ja: 'Ya has hecho tu pregunta: ahora abre una puerta.',
      lliure: 'Era la puerta buena: ¡libre!', pres: 'Era la puerta mala.', revela: (v, b) => `El guardián ${v} decía la verdad y la buena era la de la ${b}.`, esq: 'izquierda', dre: 'derecha', compte: (k, n) => `Has acertado ${k} de ${n}.`,
      verac: 'Veraz', ment: 'Mentiroso', falta: 'Elige qué es cada habitante antes de comprobar.', bo: 'Correcto: es la única forma de que todas las frases cuadren.',
      mal: (x, si) => si ? `Si ${x} dice la verdad, su frase tendría que ser cierta, pero con tu elección es falsa.` : `Si ${x} miente, su frase tendría que ser falsa, pero con tu elección es cierta.`,
      enig: [
        [['A', 'Los dos somos mentirosos.']],
        [['A', 'Al menos uno de los dos miente.']],
        [['A', 'B dice la verdad.'], ['B', 'A y yo somos de tipos distintos.']],
        [['A', 'Yo miento o B dice la verdad.']],
        [['A', 'B y C dicen la verdad.'], ['B', 'A miente.'], ['C', 'B y yo somos del mismo tipo.']],
        [['A', 'Exactamente dos de los tres decimos la verdad.'], ['B', 'A miente.'], ['C', 'A y B son del mismo tipo.']],
      ],
    },
    ca: {
      q: ['La porta de l\'esquerra és la bona?', 'Tu sempre dius la veritat?', 'Si preguntés al teu company si la porta de l\'esquerra és la bona, què em diria?', 'Si et preguntés si la porta de l\'esquerra és la bona, em diries que sí?'],
      si: 'Sí', no: 'No', diu: g => `El guardià ${g} contesta:`, inici: 'Tria a quin guardià preguntes i què li preguntes. Només pots fer una pregunta; després, obre una porta.', ja: 'Ja has fet la pregunta: ara obre una porta.',
      lliure: 'Era la porta bona: lliure!', pres: 'Era la porta dolenta.', revela: (v, b) => `El guardià ${v} deia la veritat i la bona era la de la ${b}.`, esq: 'esquerra', dre: 'dreta', compte: (k, n) => `N'has encertat ${k} de ${n}.`,
      verac: 'Veraç', ment: 'Mentider', falta: 'Tria què és cada habitant abans de comprovar.', bo: 'Correcte: és l\'única manera que totes les frases quadrin.',
      mal: (x, si) => si ? `Si ${x} diu la veritat, la seva frase hauria de ser certa, però amb la teva tria és falsa.` : `Si ${x} menteix, la seva frase hauria de ser falsa, però amb la teva tria és certa.`,
      enig: [
        [['A', 'Tots dos som mentiders.']],
        [['A', 'Almenys un de nosaltres dos menteix.']],
        [['A', 'B diu la veritat.'], ['B', 'A i jo som de tipus diferents.']],
        [['A', 'Jo menteixo o B diu la veritat.']],
        [['A', 'B i C diuen la veritat.'], ['B', 'A menteix.'], ['C', 'B i jo som del mateix tipus.']],
        [['A', 'Exactament dos dels tres diem la veritat.'], ['B', 'A menteix.'], ['C', 'A i B són del mateix tipus.']],
      ],
    },
    en: {
      q: ['Is the left door the good one?', 'Do you always tell the truth?', 'If I asked your partner whether the left door is the good one, what would they say?', 'If I asked you whether the left door is the good one, would you say yes?'],
      si: 'Yes', no: 'No', diu: g => `Guard ${g} answers:`, inici: 'Choose which guard to ask and what to ask. You only get one question; then open a door.', ja: 'You have asked your question: now open a door.',
      lliure: 'It was the good door: free!', pres: 'It was the bad door.', revela: (v, b) => `Guard ${v} told the truth and the good door was on the ${b}.`, esq: 'left', dre: 'right', compte: (k, n) => `You got ${k} out of ${n}.`,
      verac: 'Truth-teller', ment: 'Liar', falta: 'Choose what each islander is before checking.', bo: 'Correct: it is the only way for all the sentences to fit.',
      mal: (x, si) => si ? `If ${x} tells the truth, their sentence should be true, but with your choice it is false.` : `If ${x} lies, their sentence should be false, but with your choice it is true.`,
      enig: [
        [['A', 'We are both liars.']],
        [['A', 'At least one of us two is lying.']],
        [['A', 'B tells the truth.'], ['B', 'A and I are of different types.']],
        [['A', 'I am lying or B tells the truth.']],
        [['A', 'B and C tell the truth.'], ['B', 'A is lying.'], ['C', 'B and I are of the same type.']],
        [['A', 'Exactly two of the three of us tell the truth.'], ['B', 'A is lying.'], ['C', 'A and B are of the same type.']],
      ],
    },
  };
  const TX = TT[L] || TT.es;
  // Les dues portes. m = {ver: guardià veraç (0 = A, 1 = B), bona: porta bona (0 = esquerra)}.
  // Cada pregunta, el valor de veritat del que es pregunta, vist pel guardià g.
  const PREG = [
    (m) => m.bona === 0,
    (m, g) => g === m.ver,
    (m, g) => { const altre = 1 - g, t = m.bona === 0; return altre === m.ver ? t : !t; },
    (m, g) => { const t = m.bona === 0; return g === m.ver ? t : !t; },
  ];
  const resposta = (m, g, q) => { const v = PREG[q](m, g); return g === m.ver ? v : !v; };
  // L'illa: x[i] = cert si l'habitant i diu la veritat. Cada frase: [qui parla, valor de veritat].
  const FR = [
    [[0, x => !x[0] && !x[1]]],
    [[0, x => !x[0] || !x[1]]],
    [[0, x => x[1]], [1, x => x[0] !== x[1]]],
    [[0, x => !x[0] || x[1]]],
    [[0, x => x[1] && x[2]], [1, x => !x[0]], [2, x => x[1] === x[2]]],
    [[0, x => x.filter(Boolean).length === 2], [1, x => !x[0]], [2, x => x[0] === x[1]]],
  ];
  const gent = k => Math.max(...FR[k].map(f => f[0])) + 1 + (k === 0 || k === 1 || k === 3 ? 1 : 0);
  const quadra = (k, x) => FR[k].every(([q, f]) => x[q] === f(x));
  function solucions(k) {
    const n = gent(k), r = [];
    for (let c = 0; c < 1 << n; c++) { const x = Array.from({ length: n }, (_, i) => !!(c >> i & 1)); if (quadra(k, x)) r.push(x); }
    return r;
  }
  if (typeof module !== 'undefined') { module.exports = { resposta, solucions, gent }; return; }

  const arrel = document.getElementById('mentiders');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const marca = (sel, b) => arrel.querySelectorAll(sel).forEach(x => { const on = x === b; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); });
  // ── Les portes
  const P = { m: null, g: 0, fet: false, obert: false, enc: 0, tot: 0 };
  $('#mt-preg').innerHTML = TX.q.map((q, i) => `<button type="button" class="mt-q" data-q="${i}">${q}</button>`).join('');
  function ronda() {
    P.m = { ver: Math.random() < 0.5 ? 0 : 1, bona: Math.random() < 0.5 ? 0 : 1 }; P.fet = false; P.obert = false;
    $('#mt-resp').textContent = ''; $('#mt-msg').textContent = TX.inici; $('#mt-msg').className = 'kb-msg';
    arrel.querySelectorAll('.mt-porta').forEach(p => p.classList.remove('bona', 'dolenta'));
    arrel.querySelectorAll('.mt-q, .mt-porta').forEach(b => { b.disabled = false; });
  }
  arrel.querySelectorAll('button[data-g]').forEach(b => b.addEventListener('click', () => { P.g = +b.dataset.g; marca('button[data-g]', b); }));
  arrel.querySelectorAll('.mt-q').forEach(b => b.addEventListener('click', () => {
    if (P.fet) return; P.fet = true;
    const r = resposta(P.m, P.g, +b.dataset.q);
    $('#mt-resp').innerHTML = `<span>${TX.diu('AB'[P.g])}</span> <b>«${r ? TX.si : TX.no}»</b>`;
    $('#mt-msg').textContent = TX.ja;
    arrel.querySelectorAll('.mt-q').forEach(x => { x.disabled = true; });
  }));
  arrel.querySelectorAll('.mt-porta').forEach(b => b.addEventListener('click', () => {
    if (P.obert) return; P.obert = true; P.tot++;
    const d = +b.dataset.porta, ok = d === P.m.bona; if (ok) P.enc++;
    arrel.querySelectorAll('.mt-porta').forEach(p => { p.classList.add(+p.dataset.porta === P.m.bona ? 'bona' : 'dolenta'); p.disabled = true; });
    arrel.querySelectorAll('.mt-q').forEach(x => { x.disabled = true; });
    $('#mt-msg').textContent = `${ok ? TX.lliure : TX.pres} ${TX.revela('AB'[P.m.ver], P.m.bona ? TX.dre : TX.esq)} ${TX.compte(P.enc, P.tot)}`;
    $('#mt-msg').className = 'kb-msg' + (ok ? ' ok' : '');
  }));
  $('#mt-nova').addEventListener('click', ronda);
  marca('button[data-g]', arrel.querySelector('button[data-g="0"]'));
  ronda();
  // ── L'illa
  const I = { k: 0, x: [] };
  function enigma(k) {
    I.k = k; const n = gent(k); I.x = Array(n).fill(null);
    $('#mt-frases').innerHTML = TX.enig[k].map(([q, f]) => `<li><b>${q}:</b> «${f}»</li>`).join('');
    $('#mt-tria').innerHTML = Array.from({ length: n }, (_, i) => `<div class="mt-hab"><span class="mt-lletra">${'ABC'[i]}</span>` +
      `<div class="dn-nivell" role="group" aria-label="${'ABC'[i]}"><button type="button" data-i="${i}" data-v="1">${TX.verac}</button><button type="button" data-i="${i}" data-v="0">${TX.ment}</button></div></div>`).join('');
    $('#mt-i-msg').textContent = ''; $('#mt-i-msg').className = 'kb-msg';
    arrel.querySelectorAll('#mt-tria button').forEach(b => b.addEventListener('click', () => {
      const i = +b.dataset.i; I.x[i] = b.dataset.v === '1';
      arrel.querySelectorAll(`#mt-tria button[data-i="${i}"]`).forEach(x => { const on = x === b; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); });
      $('#mt-i-msg').textContent = '';
    }));
  }
  $('#mt-comprova').addEventListener('click', () => {
    const m = $('#mt-i-msg');
    if (I.x.some(v => v === null)) { m.textContent = TX.falta; m.className = 'kb-msg'; return; }
    const mal = FR[I.k].find(([q, f]) => I.x[q] !== f(I.x));
    if (!mal) { m.textContent = TX.bo; m.className = 'kb-msg ok'; return; }
    m.textContent = TX.mal('ABC'[mal[0]], I.x[mal[0]]); m.className = 'kb-msg';
  });
  arrel.querySelectorAll('button[data-k]').forEach(b => b.addEventListener('click', () => { marca('button[data-k]', b); enigma(+b.dataset.k); }));
  marca('button[data-k]', arrel.querySelector('button[data-k="0"]'));
  enigma(0);
  arrel.querySelectorAll('button[data-tab]').forEach(b => b.addEventListener('click', () => { arrel.dataset.tab = b.dataset.tab; marca('button[data-tab]', b); }));
  marca('button[data-tab]', arrel.querySelector('button[data-tab="portes"]'));
})();
