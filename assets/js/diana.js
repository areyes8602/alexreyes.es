// ─── LA DIANA: joc de xifres del racó «Jocs i curiositats» (/docencia/juegos/diana/).
// Es trien sis nombres de quatre categories segons la mida, surt a l'atzar un
// objectiu de tres xifres i, amb les quatre operacions i abans que s'acabi el
// temps, s'hi ha d'arribar o quedar-s'hi tan a prop com es pugui. En acabar, el
// solucionador ensenya la millor solució (la més curta, si n'hi ha d'exacta).
// Regles: cada nombre es fa servir com a molt un cop, només naturals (res de
// negatius ni de fraccions: la divisió ha de ser exacta) i no cal fer-los servir
// tots. L'idioma surt de <html lang>.
(function () {
  'use strict';
  const L = typeof document !== 'undefined' ? (document.documentElement.lang || 'es').slice(0, 2) : 'es';
  const TT = {
    es: {
      pick: n => `Elige ${['', '', '', '', '', '', 'seis', 'siete'][n]} números`, faltan: n => n === 1 ? 'Falta 1 número' : `Faltan ${n} números`,
      azar: 'Completar al azar', borrar: 'Vaciar', lanzar: 'Sacar el objetivo',
      objetivo: 'Objetivo', tiempo: 'Tiempo', seg: 's', pausa: 'Pausa', sigue: 'Seguir',
      acabar: 'Ver la solución', nueva: 'Nueva partida', deshacer: 'Deshacer', reiniciar: 'Volver a empezar',
      tuyo: 'Tu mejor número', ninguno: '—', a: d => d === 0 ? '¡exacto!' : `a ${d}`,
      sol: 'La mejor solución', solExacta: 'Se puede llegar exactamente:', solCerca: d => `No se puede llegar exactamente. Lo más cerca posible, a ${d}:`,
      yaEsta: 'El objetivo ya está entre los números.', fin: '¡Tiempo!', ganaste: '¡Diana! Has llegado al objetivo.',
      igual: 'Has llegado tan cerca como se podía.', neg: 'Solo números naturales: el resultado no puede ser negativo ni cero.',
      div: 'La división tiene que ser exacta.', pasos: 'Tus operaciones', sinPasos: 'Arrastra un número encima de otro, o toca un número, una operación y otro número.',
      buscando: 'Buscando la mejor solución…', siEs: 'Sí: se puede llegar exactamente.', noEs: d => `No se puede llegar exactamente: lo más cerca posible queda a ${d}.`, menu: 'Elige la operación', cancela: 'Cancelar', pantalla: 'Pantalla completa', sonido: 'Sonido',
      durada: 'Tiempo por ronda', objetivoOculto: '¿?',
    },
    ca: {
      pick: n => `Tria ${['', '', '', '', '', '', 'sis', 'set'][n]} nombres`, faltan: n => n === 1 ? 'Falta 1 nombre' : `Falten ${n} nombres`,
      azar: "Completa a l'atzar", borrar: 'Buida', lanzar: "Treu l'objectiu",
      objetivo: 'Objectiu', tiempo: 'Temps', seg: 's', pausa: 'Pausa', sigue: 'Continua',
      acabar: 'Mostra la solució', nueva: 'Partida nova', deshacer: 'Desfés', reiniciar: 'Torna a començar',
      tuyo: 'El teu millor nombre', ninguno: '—', a: d => d === 0 ? 'exacte!' : `a ${d}`,
      sol: 'La millor solució', solExacta: "S'hi pot arribar exactament:", solCerca: d => `No s'hi pot arribar exactament. El més a prop possible, a ${d}:`,
      yaEsta: "L'objectiu ja és entre els nombres.", fin: 'Temps!', ganaste: "Diana! Has arribat a l'objectiu.",
      igual: "Hi has arribat tan a prop com es podia.", neg: 'Només nombres naturals: el resultat no pot ser negatiu ni zero.',
      div: 'La divisió ha de ser exacta.', pasos: 'Les teves operacions', sinPasos: "Arrossega un nombre damunt d'un altre, o toca un nombre, una operació i un altre nombre.",
      buscando: 'Buscant la millor solució…', siEs: "Sí: s'hi pot arribar exactament.", noEs: d => `No s'hi pot arribar exactament: el més a prop possible queda a ${d}.`, menu: "Tria l'operació", cancela: 'Cancel·la', pantalla: 'Pantalla completa', sonido: 'So',
      durada: 'Temps per ronda', objetivoOculto: '?',
    },
    en: {
      pick: n => `Pick ${['', '', '', '', '', '', 'six', 'seven'][n]} numbers`, faltan: n => n === 1 ? '1 number left' : `${n} numbers left`,
      azar: 'Fill at random', borrar: 'Clear', lanzar: 'Draw the target',
      objetivo: 'Target', tiempo: 'Time', seg: 's', pausa: 'Pause', sigue: 'Resume',
      acabar: 'Show the solution', nueva: 'New game', deshacer: 'Undo', reiniciar: 'Start over',
      tuyo: 'Your best number', ninguno: '—', a: d => d === 0 ? 'exact!' : `${d} away`,
      sol: 'The best solution', solExacta: 'It can be reached exactly:', solCerca: d => `It can't be reached exactly. The closest possible, ${d} away:`,
      yaEsta: 'The target is already one of the numbers.', fin: "Time's up!", ganaste: 'On target! You reached it.',
      igual: 'You got as close as possible.', neg: 'Whole numbers only: the result cannot be negative or zero.',
      div: 'The division must be exact.', pasos: 'Your operations', sinPasos: 'Drag one number onto another, or tap a number, an operation and another number.',
      buscando: 'Looking for the best solution…', siEs: 'Yes: it can be reached exactly.', noEs: d => `It can't be reached exactly: the closest possible is ${d} away.`, menu: 'Choose the operation', cancela: 'Cancel', pantalla: 'Full screen', sonido: 'Sound',
      durada: 'Time per round', objetivoOculto: '?',
    },
  };
  const TX = TT[L] || TT.es;

  // Les quatre categories, de petita a gran (l'Àlex, 15/12/2026). Cada clic
  // en treu un a l'atzar.
  const CATS = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9, 10],
    [25, 50, 75, 100],
  ];
  // Els dos nivells (l'Àlex, 15/12/2026). El difícil afegeix una cinquena
  // categoria, un setè nombre i un objectiu de quatre xifres.
  const NIVELLS = {
    normal: { cats: CATS, n: 6, min: 100, max: 999, durada: 45 },
    dificil: { cats: CATS.concat([[150, 200, 250, 500]]), n: 7, min: 1000, max: 9999, durada: 90 },
  };
  const OPS = { '+': (a, b) => a + b, '−': (a, b) => a - b, '×': (a, b) => a * b, '÷': (a, b) => a / b };
  const DURADES = [30, 45, 60, 90, 120, 180];

  // ─── El solucionador: cerca exhaustiva sobre els sis nombres. Cada pas treu
  // dos nombres i hi posa el resultat, de manera que tots els estats amb els
  // mateixos nombres (ordenats) són equivalents i es visiten un sol cop. Torna
  // la distància mínima a l'objectiu i, d'entre les solucions amb aquella
  // distància, la que té menys passos i, a igualtat, nombres pel camí més
  // petits. Primer es busca sense passar de SOSTRE als passos intermedis (una
  // solució que es pugui fer a mà, sense 150 × 100 = 15000) i només si així no
  // s'hi arriba exactament es busca sense límit, per si hi ha res millor.
  const SOSTRE = 2000;
  function resol(nums, objectiu) {
    const a = cerca(nums, objectiu, Math.max(SOSTRE, 2 * objectiu));
    if (a.d === 0) return a;
    const b = cerca(nums, objectiu, Infinity);
    return b.d < a.d ? b : a;
  }
  function cerca(nums, objectiu, sostre) {
    let millor = { d: Infinity, passos: null, valor: null, max: Infinity };
    const maxDe = passos => passos.reduce((m, p) => Math.max(m, p[3]), 0);
    const vist = new Set();
    const mira = (v, passos) => {
      const d = Math.abs(v - objectiu);
      if (d > millor.d) return;
      if (d === millor.d && passos.length > millor.passos.length) return;
      const m = maxDe(passos);
      if (d === millor.d && passos.length === millor.passos.length && m >= millor.max) return;
      millor = { d, passos: passos.slice(), valor: v, max: m };
    };
    nums.forEach(v => mira(v, []));
    (function rec(vals, passos) {
      if (vals.length < 2) return;
      if (millor.d === 0 && passos.length + 1 > millor.passos.length) return;
      const clau = vals.slice().sort((x, y) => x - y).join(',');
      if (vist.has(clau)) return;
      vist.add(clau);
      for (let i = 0; i < vals.length; i++) for (let j = i + 1; j < vals.length; j++) {
        const a = Math.max(vals[i], vals[j]), b = Math.min(vals[i], vals[j]);
        const resta = vals.filter((_, k) => k !== i && k !== j);
        const prova = (op, r) => {
          if (r > sostre) return;
          const p = passos.concat([[a, op, b, r]]);
          mira(r, p);
          resta.push(r); rec(resta, p); resta.pop();
        };
        prova('+', a + b);
        if (a > b && a - b !== b) prova('−', a - b);
        if (b > 1) prova('×', a * b);
        if (b > 1 && a % b === 0 && a / b !== b) prova('÷', a / b);
      }
    })(nums.slice(), []);
    return millor;
  }
  // Per a les proves des de la consola o node.
  if (typeof module !== 'undefined') { module.exports = { resol, CATS, NIVELLS }; return; }
  window.Diana = { resol };

  const arrel = document.getElementById('diana');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const atzar = arr => arr[Math.floor(Math.random() * arr.length)];

  const E = {
    fase: 'tria', nivell: 'normal', nums: [], objectiu: null, durada: 45, queda: 0, rellotge: null, pausa: false,
    fitxes: [], passos: [], sel: null, op: null, millor: null, solucio: null, so: true,
  };
  try {
    const nv = localStorage.getItem('diana-nivell'); if (NIVELLS[nv]) E.nivell = nv;
    E.durada = NIVELLS[E.nivell].durada;
    const d = +localStorage.getItem('diana-durada-' + E.nivell); if (DURADES.includes(d)) E.durada = d;
    E.so = localStorage.getItem('diana-so') !== '0';
  } catch (e) {}
  const NV = () => NIVELLS[E.nivell];

  // ─── El solucionador va en un Worker: amb set nombres pot trigar un segon i
  // el rellotge no s'ha d'aturar. Si no n'hi ha, es fa aquí mateix.
  let worker = null, torn = 0;
  try {
    const codi = `const SOSTRE = ${SOSTRE};\n${cerca.toString()}\n${resol.toString()}\n` +
      'onmessage = e => postMessage({ torn: e.data.torn, s: resol(e.data.nums, e.data.obj) });';
    worker = new Worker(URL.createObjectURL(new Blob([codi], { type: 'text/javascript' })));
    worker.onmessage = e => { if (e.data.torn === torn) { E.solucio = e.data.s; pintaSolucio(); } };
  } catch (e) { worker = null; }
  function demanaSolucio() {
    E.solucio = null; torn++;
    if (worker) worker.postMessage({ torn, nums: E.nums.slice(), obj: E.objectiu });
    else setTimeout(() => { E.solucio = resol(E.nums, E.objectiu); pintaSolucio(); }, 0);
  }

  // ─── So: un toc curt els últims cinc segons i un altre de més llarg en acabar.
  let ctx = null;
  function to(freq, ms) {
    if (!E.so) return;
    try {
      ctx = ctx || new (window.AudioContext || window.webkitAudioContext)();
      const o = ctx.createOscillator(), g = ctx.createGain();
      o.frequency.value = freq; o.type = 'sine';
      g.gain.setValueAtTime(0.15, ctx.currentTime);
      g.gain.exponentialRampToValueAtTime(0.0001, ctx.currentTime + ms / 1000);
      o.connect(g).connect(ctx.destination); o.start(); o.stop(ctx.currentTime + ms / 1000);
    } catch (e) {}
  }

  function pinta() {
    arrel.dataset.fase = E.fase;
    // Els sis nombres triats.
    const caselles = [];
    for (let i = 0; i < NV().n; i++) caselles.push(`<span class="dn-n${E.nums[i] == null ? ' buit' : ''}">${E.nums[i] ?? ''}</span>`);
    $('#dn-tria-nums').innerHTML = caselles.join('');
    const falten = NV().n - E.nums.length;
    $('#dn-pick').textContent = TX.pick(NV().n);
    arrel.dataset.nivell = E.nivell;
    arrel.querySelectorAll('[data-nivell]').forEach(b => { b.classList.toggle('on', b.dataset.nivell === E.nivell); b.disabled = E.fase === 'joc' || E.fase === 'roda'; b.setAttribute('aria-pressed', b.dataset.nivell === E.nivell); });
    $('#dn-falten').textContent = falten ? TX.faltan(falten) : '';
    arrel.querySelectorAll('[data-cat]').forEach(b => { b.disabled = falten === 0; b.hidden = +b.dataset.cat >= NV().cats.length; });
    $('#dn-azar').disabled = falten === 0;
    $('#dn-borrar').disabled = E.nums.length === 0;
    $('#dn-lanzar').disabled = falten !== 0;
    // L'objectiu.
    $('#dn-obj').textContent = E.objectiu == null ? TX.objetivoOculto : E.objectiu;
    pintaTemps();
    if (E.fase === 'tria') return;
    // Les fitxes de joc.
    $('#dn-fitxes').innerHTML = E.fitxes.map((f, i) => f.usada ? '' :
      `<button type="button" class="dn-f${f.nou ? ' nou' : ''}${E.sel === i ? ' on' : ''}" data-f="${i}"${E.fase !== 'joc' ? ' disabled' : ''}>${f.v}</button>`).join('');
    arrel.querySelectorAll('[data-op]').forEach(b => {
      b.classList.toggle('on', E.op === b.dataset.op);
      b.disabled = E.fase !== 'joc' || E.sel == null;
    });
    $('#dn-desfes').disabled = E.fase !== 'joc' || !E.passos.length;
    $('#dn-reinicia').disabled = E.fase !== 'joc' || !E.passos.length;
    $('#dn-passos').innerHTML = E.passos.length
      ? E.passos.map(p => `<li>${p[0]} ${p[1]} ${p[2]} = <strong>${p[3]}</strong></li>`).join('')
      : `<li class="dn-buit">${TX.sinPasos}</li>`;
    $('#dn-millor').innerHTML = E.millor == null ? TX.ninguno
      : `<strong>${E.millor}</strong> <span>(${TX.a(Math.abs(E.millor - E.objectiu))})</span>`;
    $('#dn-pausa').textContent = E.pausa ? TX.sigue : TX.pausa;
    $('#dn-pista').disabled = E.fase !== 'joc';
    if (E.fase !== 'joc') { $('#dn-pista-txt').textContent = ''; tancaMenu(); }
    $('#dn-pausa').disabled = E.fase !== 'joc';
    $('#dn-acaba').hidden = E.fase !== 'joc';
    pintaSolucio();
  }

  function pintaTemps() {
    const total = E.durada, q = E.fase === 'tria' ? total : E.queda;
    $('#dn-seg').textContent = q;
    $('#dn-barra-in').style.transform = `scaleX(${Math.max(0, q / total)})`;
    arrel.classList.toggle('dn-urgent', E.fase === 'joc' && q <= 10);
  }

  function pintaSolucio() {
    const caixa = $('#dn-sol');
    if (E.fase !== 'fi') { caixa.hidden = true; return; }
    caixa.hidden = false;
    const s = E.solucio;
    if (!s) { caixa.innerHTML = `<h2>${TX.sol}</h2><p>${TX.buscando}</p>`; return; }
    let cap = '';
    const dUsuari = E.millor == null ? Infinity : Math.abs(E.millor - E.objectiu);
    if (dUsuari === 0) cap = `<p class="dn-ok">${TX.ganaste}</p>`;
    else if (dUsuari === s.d) cap = `<p class="dn-ok">${TX.igual}</p>`;
    const intro = !s.passos.length ? TX.yaEsta : s.d === 0 ? TX.solExacta : TX.solCerca(s.d);
    caixa.innerHTML = `<h2>${TX.sol}</h2>${cap}<p>${intro}</p>
      <ol class="dn-llista">${s.passos.map(p => `<li>${p[0]} ${p[1]} ${p[2]} = <strong>${p[3]}</strong></li>`).join('')}</ol>
      <p class="dn-final"><strong>${s.valor}</strong>${s.d ? ` <span>(${TX.a(s.d)})</span>` : ''}</p>`;
  }

  // ─── La fase de tria.
  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button');
    if (!b || b.disabled) return;
    if (b.dataset.cat != null && E.nums.length < NV().n) { E.nums.push(atzar(NV().cats[+b.dataset.cat])); pinta(); }
    else if (b.dataset.nivell) canviaNivell(b.dataset.nivell);
    else if (b.id === 'dn-azar') { while (E.nums.length < NV().n) E.nums.push(atzar(atzar(NV().cats))); pinta(); }
    else if (b.id === 'dn-borrar') { E.nums = []; pinta(); }
    else if (b.id === 'dn-lanzar') comença();
    else if (b.dataset.f != null) triaFitxa(+b.dataset.f);
    else if (b.dataset.op) { E.op = b.dataset.op; pinta(); }
    else if (b.id === 'dn-desfes') desfes();
    else if (b.id === 'dn-reinicia') { while (E.passos.length) desfes(true); pinta(); }
    else if (b.id === 'dn-pausa') { E.pausa = !E.pausa; pinta(); }
    else if (b.id === 'dn-acaba') acaba();
    else if (b.id === 'dn-pista') pista();
    else if (b.dataset.menu != null) { const [i, j, op] = b.dataset.menu.split('|'); tancaMenu(); aplica(+i, +j, op); }
    else if (b.id === 'dn-menu-no') tancaMenu();
    else if (b.id === 'dn-nova') nova();
    else if (b.id === 'dn-pantalla') pantalla();
  });
  $('#dn-durada').addEventListener('change', ev => {
    E.durada = +ev.target.value;
    try { localStorage.setItem('diana-durada-' + E.nivell, E.durada); } catch (e) {}
    pinta();
  });
  $('#dn-so').addEventListener('change', ev => {
    E.so = ev.target.checked;
    try { localStorage.setItem('diana-so', E.so ? '1' : '0'); } catch (e) {}
  });

  function comença() {
    // L'objectiu «roda» uns instants abans de quedar-se quiet.
    E.fase = 'roda'; arrel.dataset.fase = 'roda';
    const { min, max } = NV(), aObj = () => min + Math.floor(Math.random() * (max - min + 1));
    const fi = aObj();
    let n = 0;
    const roda = E.roda = setInterval(() => {
      $('#dn-obj').textContent = aObj();
      if (++n >= 14) {
        clearInterval(roda); E.roda = null;
        E.objectiu = fi;
        E.fitxes = E.nums.map(v => ({ v, usada: false }));
        E.passos = []; E.sel = null; E.op = null; E.pausa = false;
        E.millor = millorDe();
        demanaSolucio();
        E.queda = E.durada; E.fase = 'joc';
        pinta();
        E.rellotge = setInterval(tic, 1000);
      }
    }, 60);
  }

  function tic() {
    if (E.pausa) return;
    E.queda--;
    if (E.queda > 0 && E.queda <= 5) to(880, 120);
    pintaTemps();
    if (E.queda <= 0) acaba(true);
  }

  function acaba(perTemps) {
    clearInterval(E.rellotge);
    if (perTemps) to(523, 700);
    E.fase = 'fi'; E.sel = null; E.op = null; E.pausa = false;
    if (perTemps) avis(TX.fin);
    pinta();
  }

  function canviaNivell(nv) {
    if (!NIVELLS[nv] || nv === E.nivell) return;
    E.nivell = nv;
    E.durada = NIVELLS[nv].durada;
    try {
      localStorage.setItem('diana-nivell', nv);
      const d = +localStorage.getItem('diana-durada-' + nv); if (DURADES.includes(d)) E.durada = d;
    } catch (e) {}
    $('#dn-durada').value = E.durada;
    nova();
  }

  function nova() {
    clearInterval(E.rellotge); clearInterval(E.roda); E.roda = null;
    Object.assign(E, { fase: 'tria', nums: [], objectiu: null, fitxes: [], passos: [], sel: null, op: null, millor: null, solucio: null, pausa: false }); torn++;
    $('#dn-avis').textContent = '';
    pinta();
  }

  // ─── El tauler: nombre, operació, nombre.
  function triaFitxa(i) {
    if (E.fase !== 'joc') return;
    if (E.sel == null || E.op == null) { E.sel = E.sel === i ? null : i; E.op = null; pinta(); return; }
    if (i === E.sel) { E.sel = null; E.op = null; pinta(); return; }
    aplica(E.sel, i, E.op);
  }

  // Fa l'operació entre dues fitxes (en aquest ordre) i hi posa el resultat.
  function aplica(i, j, op) {
    const a = E.fitxes[i].v, b = E.fitxes[j].v;
    const r = OPS[op](a, b);
    if (op === '−' && r <= 0) return avis(TX.neg);
    if (op === '÷' && !Number.isInteger(r)) return avis(TX.div);
    E.fitxes[i].usada = true; E.fitxes[j].usada = true;
    E.fitxes.forEach(f => { f.nou = false; });
    E.fitxes.push({ v: r, usada: false, nou: true, de: [i, j] });
    E.passos.push([a, op, b, r]);
    E.sel = null; E.op = null;
    $('#dn-avis').textContent = '';
    E.millor = millorDe();
    pinta();
    if (r === E.objectiu) acaba();
  }

  function desfes(callat) {
    const f = E.fitxes.pop();
    if (!f || !f.de) { if (f) E.fitxes.push(f); return; }
    f.de.forEach(k => { E.fitxes[k].usada = false; });
    E.passos.pop();
    E.sel = null; E.op = null;
    E.millor = millorDe();
    if (!callat) pinta();
  }

  // El millor nombre que s'ha tingut a la mà (també els de partida).
  function millorDe() {
    let m = null;
    E.fitxes.forEach(f => { if (m == null || Math.abs(f.v - E.objectiu) < Math.abs(m - E.objectiu)) m = f.v; });
    return m;
  }

  function avis(t) { $('#dn-avis').textContent = t; }

  // Si es pot arribar exactament, sense dir com.
  function pista() {
    if (!E.solucio) { avis(TX.buscando); setTimeout(() => { if (E.fase === 'joc') pista(); }, 400); return; }
    $('#dn-avis').textContent = '';
    $('#dn-pista-txt').textContent = E.solucio.d === 0 ? TX.siEs : TX.noEs(E.solucio.d);
  }

  // ─── Arrossegar: una fitxa damunt d'una altra obre el menú amb les quatre
  // operacions, ja fetes, i s'hi tria la bona. Amb punter (ratolí, dit o
  // llapis): serveix igual a l'ordinador, a la tauleta i a la pissarra digital.
  // Al menú, la resta i la divisió van en l'ordre que dona un natural.
  let ar = null;
  arrel.addEventListener('pointerdown', ev => {
    const f = ev.target.closest('.dn-f');
    if (!f || f.disabled || E.fase !== 'joc' || ev.button) return;
    ar = { i: +f.dataset.f, el: f, x: ev.clientX, y: ev.clientY, fantasma: null };
  });
  window.addEventListener('pointermove', ev => {
    if (!ar) return;
    if (!ar.fantasma) {
      if (Math.hypot(ev.clientX - ar.x, ev.clientY - ar.y) < 8) return;
      ar.fantasma = ar.el.cloneNode(true);
      ar.fantasma.classList.add('dn-fantasma');
      document.body.appendChild(ar.fantasma);
      ar.el.classList.add('dn-arrossegada');
      tancaMenu();
    }
    ev.preventDefault();
    ar.fantasma.style.transform = `translate(${ev.clientX}px, ${ev.clientY}px) translate(-50%, -50%)`;
    const sota = dessota(ev);
    arrel.querySelectorAll('.dn-f.dn-diana').forEach(x => x !== sota && x.classList.remove('dn-diana'));
    if (sota) sota.classList.add('dn-diana');
  }, { passive: false });
  window.addEventListener('pointerup', ev => {
    if (!ar) return;
    const a = ar; ar = null;
    if (!a.fantasma) return;
    a.fantasma.remove(); a.el.classList.remove('dn-arrossegada');
    arrel.querySelectorAll('.dn-diana').forEach(x => x.classList.remove('dn-diana'));
    // El clic que ve després d'arrossegar no compta com a tria.
    const atura = e => { e.stopPropagation(); e.preventDefault(); };
    arrel.addEventListener('click', atura, { capture: true, once: true });
    setTimeout(() => arrel.removeEventListener('click', atura, { capture: true }), 0);
    const sota = dessota(ev);
    if (sota) obreMenu(a.i, +sota.dataset.f, sota);
  });
  window.addEventListener('pointercancel', () => {
    if (ar && ar.fantasma) { ar.fantasma.remove(); ar.el.classList.remove('dn-arrossegada'); }
    ar = null;
  });
  function dessota(ev) {
    const el = document.elementFromPoint(ev.clientX, ev.clientY);
    const f = el && el.closest('.dn-f');
    return f && !f.disabled && !f.classList.contains('dn-arrossegada') && !f.classList.contains('dn-fantasma') ? f : null;
  }
  function obreMenu(i, j, el) {
    if (i === j) return;
    tancaMenu();
    const a = E.fitxes[i].v, b = E.fitxes[j].v;
    const [g, p, ig, ip] = a >= b ? [a, b, i, j] : [b, a, j, i];
    const opcions = [[i, '+', j, a + b], [i, '×', j, a * b]];
    if (g > p) opcions.splice(1, 0, [ig, '−', ip, g - p]);
    if (g % p === 0 && p > 1) opcions.push([ig, '÷', ip, g / p]);
    const m = document.createElement('div');
    m.className = 'dn-menu'; m.id = 'dn-menu'; m.setAttribute('role', 'dialog'); m.setAttribute('aria-label', TX.menu);
    m.innerHTML = opcions.map(([x, op, y, rr]) =>
      `<button type="button" data-menu="${x}|${y}|${op}">${E.fitxes[x].v} ${op} ${E.fitxes[y].v} = <strong>${rr}</strong></button>`).join('') +
      `<button type="button" id="dn-menu-no" class="dn-menu-no">${TX.cancela}</button>`;
    el.closest('.dn-tauler > div').appendChild(m);
    const caixa = el.getBoundingClientRect(), pare = m.parentElement.getBoundingClientRect();
    m.style.left = Math.max(0, caixa.left - pare.left) + 'px';
    m.style.top = (caixa.bottom - pare.top + 8) + 'px';
    m.querySelector('button').focus();
  }
  function tancaMenu() { const m = document.getElementById('dn-menu'); if (m) m.remove(); }
  document.addEventListener('keydown', ev => { if (ev.key === 'Escape') tancaMenu(); });

  function pantalla() {
    const el = document.documentElement;
    if (document.fullscreenElement) document.exitFullscreen();
    else if (el.requestFullscreen) el.requestFullscreen();
  }
  document.addEventListener('fullscreenchange', () => document.body.classList.toggle('dn-pantalla', !!document.fullscreenElement));

  // Les durades al desplegable.
  $('#dn-durada').innerHTML = DURADES.map(d => `<option value="${d}"${d === E.durada ? ' selected' : ''}>${d} ${TX.seg}</option>`).join('');
  $('#dn-so').checked = E.so;
  pinta();
})();
