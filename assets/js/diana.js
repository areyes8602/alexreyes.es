// ─── CIFRAS: el joc de xifres del racó «Jocs i curiositats» (/docencia/juegos/cifras/).
// L'ordre (l'Àlex, 16/12/2026): primer surt l'objectiu; després es trien els
// nombres tocant només la categoria; quan hi ha tots, arrenca el temps. Es
// resol escrivint operacions en files, «nombre signe nombre = resultat», com al
// paper: arrossegant (o tocant) els nombres i els signes a les caselles de la
// fila. Cada nombre es fa servir un sol cop; només naturals (res de negatius ni
// de fraccions); s'hi pot arribar sense fer-los servir tots, però si s'hi arriba
// fent-los servir tots és «perfecte». En acabar, el solucionador ensenya la
// millor solució i, si n'hi ha, la perfecta. L'idioma surt de <html lang>.
(function () {
  'use strict';
  const L = typeof document !== 'undefined' ? (document.documentElement.lang || 'es').slice(0, 2) : 'es';
  const NOMBRE = { es: ['', '', '', '', '', '', 'seis', 'siete'], ca: ['', '', '', '', '', '', 'sis', 'set'], en: ['', '', '', '', '', '', 'six', 'seven'] };
  const TT = {
    es: {
      treu: 'Sacar el objetivo', tria: n => `Elige ${NOMBRE.es[n]} números tocando las categorías`,
      falten: n => n === 1 ? 'Falta 1' : `Faltan ${n}`,
      seg: 's', pausa: 'Pausa', sigue: 'Seguir',
      a: d => d === 0 ? '¡exacto!' : `a ${d}`,
      sol: 'La mejor solución', perfecta: 'Solución perfecta, con todos los números',
      noPerfecta: 'No hay ninguna solución exacta que use todos los números.',
      solExacta: 'Se puede llegar exactamente:', solCerca: d => `No se puede llegar exactamente. Lo más cerca posible, a ${d}:`,
      yaEsta: 'El objetivo ya está entre los números.', fin: '¡Tiempo!',
      exacte: '¡Diana! Has llegado al objetivo. ¿Y usando todos los números?',
      perfecte: '¡Perfecto! Has llegado al objetivo usando todos los números.',
      neg: 'Solo números naturales: pon el mayor delante para restar.',
      div: 'La división tiene que ser exacta.',
      buscando: 'Buscando la mejor solución…',
      siEs: 'Sí: se puede llegar exactamente.', noEs: d => `No exactamente: como mucho, a ${d}.`,
    },
    ca: {
      treu: "Treu l'objectiu", tria: n => `Tria ${NOMBRE.ca[n]} nombres tocant les categories`,
      falten: n => n === 1 ? 'En falta 1' : `En falten ${n}`,
      seg: 's', pausa: 'Pausa', sigue: 'Continua',
      a: d => d === 0 ? 'exacte!' : `a ${d}`,
      sol: 'La millor solució', perfecta: 'Solució perfecta, amb tots els nombres',
      noPerfecta: 'No hi ha cap solució exacta que faci servir tots els nombres.',
      solExacta: "S'hi pot arribar exactament:", solCerca: d => `No s'hi pot arribar exactament. El més a prop possible, a ${d}:`,
      yaEsta: "L'objectiu ja és entre els nombres.", fin: 'Temps!',
      exacte: "Diana! Has arribat a l'objectiu. I fent servir tots els nombres?",
      perfecte: "Perfecte! Has arribat a l'objectiu fent servir tots els nombres.",
      neg: 'Només nombres naturals: posa el més gran davant per restar.',
      div: 'La divisió ha de ser exacta.',
      buscando: 'Buscant la millor solució…',
      siEs: "Sí: s'hi pot arribar exactament.", noEs: d => `No exactament: com a molt, a ${d}.`,
    },
    en: {
      treu: 'Draw the target', tria: n => `Pick ${NOMBRE.en[n]} numbers by tapping the categories`,
      falten: n => `${n} left`,
      seg: 's', pausa: 'Pause', sigue: 'Resume',
      a: d => d === 0 ? 'exact!' : `${d} away`,
      sol: 'The best solution', perfecta: 'Perfect solution, using every number',
      noPerfecta: 'There is no exact solution that uses every number.',
      solExacta: 'It can be reached exactly:', solCerca: d => `It can't be reached exactly. The closest possible, ${d} away:`,
      yaEsta: 'The target is already one of the numbers.', fin: "Time's up!",
      exacte: 'On target! Can you do it using every number?',
      perfecte: 'Perfect! You reached the target using every number.',
      neg: 'Whole numbers only: put the bigger number first to subtract.',
      div: 'The division must be exact.',
      buscando: 'Looking for the best solution…',
      siEs: 'Yes: it can be reached exactly.', noEs: d => `Not exactly: ${d} away at best.`,
    },
  };
  const TX = TT[L] || TT.es;

  // Les categories, de petita a gran (l'Àlex, 15/12/2026). Cada toc en treu un a l'atzar.
  const CATS = [[1, 2, 3], [4, 5, 6], [7, 8, 9, 10], [25, 50, 75, 100]];
  // Els dos nivells. El difícil afegeix una cinquena categoria, un setè
  // nombre i un objectiu de quatre xifres.
  const NIVELLS = {
    normal: { cats: CATS, n: 6, min: 100, max: 999, durada: 45 },
    dificil: { cats: CATS.concat([[150, 200, 250, 500]]), n: 7, min: 1000, max: 9999, durada: 90 },
  };
  const OPS = { '+': (a, b) => a + b, '−': (a, b) => a - b, '×': (a, b) => a * b, '÷': (a, b) => a / b };
  const DURADES = [30, 45, 60, 90, 120, 180];

  // ─── El solucionador: cerca exhaustiva. Cada pas treu dos nombres i hi posa
  // el resultat, així que dos estats amb els mateixos nombres (ordenats) són
  // equivalents i es visiten un sol cop. Torna la distància mínima i, d'entre
  // les solucions que hi arriben, la de menys passos i, a igualtat, nombres pel
  // camí més petits. Primer sense passar de SOSTRE als passos intermedis (que
  // es pugui fer a mà) i, si així no s'hi arriba, sense límit.
  const SOSTRE = 2000;
  function resol(nums, objectiu) {
    const s = Math.max(SOSTRE, 2 * objectiu);
    let a = cerca(nums, objectiu, s);
    if (a.d !== 0) { const b = cerca(nums, objectiu, Infinity); if (b.d < a.d) a = b; }
    // La perfecta: exacta i amb tots els nombres.
    a.perfecta = a.d !== 0 ? null
      : a.passos.length === nums.length - 1 ? a.passos
      : (perfecta(nums, objectiu, s) || perfecta(nums, objectiu, Infinity));
    return a;
  }
  function cerca(nums, objectiu, sostre) {
    let millor = { d: Infinity, passos: null, valor: null, max: Infinity };
    const vist = new Set();
    const maxDe = passos => passos.reduce((m, p) => Math.max(m, p[3]), 0);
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
  // Una solució exacta que fa servir tots els nombres, o null.
  function perfecta(nums, objectiu, sostre) {
    const vist = new Set();
    let trobada = null;
    (function rec(vals, passos) {
      if (trobada) return;
      if (vals.length === 1) { if (vals[0] === objectiu) trobada = passos; return; }
      const clau = vals.slice().sort((x, y) => x - y).join(',');
      if (vist.has(clau)) return;
      vist.add(clau);
      for (let i = 0; i < vals.length && !trobada; i++) for (let j = i + 1; j < vals.length && !trobada; j++) {
        const a = Math.max(vals[i], vals[j]), b = Math.min(vals[i], vals[j]);
        const resta = vals.filter((_, k) => k !== i && k !== j);
        const prova = (op, r) => {
          if (trobada || r > sostre) return;
          resta.push(r); rec(resta, passos.concat([[a, op, b, r]])); resta.pop();
        };
        prova('+', a + b);
        if (a > b) prova('−', a - b);
        prova('×', a * b);
        if (a % b === 0) prova('÷', a / b);
      }
    })(nums.slice(), []);
    return trobada;
  }
  if (typeof module !== 'undefined') { module.exports = { resol, perfecta, CATS, NIVELLS }; return; }
  window.Diana = { resol };

  const arrel = document.getElementById('diana');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const atzar = arr => arr[Math.floor(Math.random() * arr.length)];

  // fase: inici → roda → tria → joc → fi
  const E = {
    fase: 'inici', nivell: 'normal', nums: [], objectiu: null, durada: 45, queda: 0, rellotge: null, roda: null, pausa: false,
    fitxes: [], files: [], millor: null, solucio: null, so: true, avis: '', avisOk: false, pista: '',
  };
  try {
    const nv = localStorage.getItem('diana-nivell'); if (NIVELLS[nv]) E.nivell = nv;
    E.durada = NIVELLS[E.nivell].durada;
    const d = +localStorage.getItem('diana-durada-' + E.nivell); if (DURADES.includes(d)) E.durada = d;
    E.so = localStorage.getItem('diana-so') !== '0';
  } catch (e) {}
  const NV = () => NIVELLS[E.nivell];

  // ─── El solucionador va en un Worker (amb set nombres pot trigar un parell
  // de segons i el rellotge no s'ha d'aturar). Si no n'hi ha, aquí mateix.
  let worker = null, torn = 0;
  try {
    const codi = `const SOSTRE = ${SOSTRE};\n${cerca.toString()}\n${perfecta.toString()}\n${resol.toString()}\n` +
      'onmessage = e => postMessage({ torn: e.data.torn, s: resol(e.data.nums, e.data.obj) });';
    worker = new Worker(URL.createObjectURL(new Blob([codi], { type: 'text/javascript' })));
    worker.onmessage = e => { if (e.data.torn === torn) { E.solucio = e.data.s; if (E.pista) pista(); else pinta(); } };
  } catch (e) { worker = null; }
  function demanaSolucio() {
    E.solucio = null; torn++;
    if (worker) worker.postMessage({ torn, nums: E.nums.slice(), obj: E.objectiu });
    else setTimeout(() => { E.solucio = resol(E.nums, E.objectiu); pinta(); }, 0);
  }

  // ─── So: un toc curt els últims cinc segons i un de llarg en acabar.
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

  const filaActiva = () => E.files[E.files.length - 1];
  const fet = f => f.r != null;
  const avis = (t, ok) => { E.avis = t || ''; E.avisOk = !!ok; };

  // ─── Pintar.
  function pinta() {
    arrel.dataset.fase = E.fase;
    arrel.dataset.nivell = E.nivell;
    arrel.querySelectorAll('[data-nivell]').forEach(b => {
      const on = b.dataset.nivell === E.nivell;
      b.classList.toggle('on', on); b.setAttribute('aria-pressed', on);
      b.disabled = E.fase === 'joc' || E.fase === 'roda';
    });
    $('#dn-obj').textContent = E.objectiu == null ? '?' : E.objectiu;
    $('#dn-treu').hidden = E.fase !== 'inici';
    pintaTemps();
    // La tria: les caselles dels nombres i les categories.
    const n = NV().n, falten = n - E.nums.length;
    $('#dn-tria-txt').textContent = E.fase === 'tria' ? (falten ? `${TX.tria(n)} · ${TX.falten(falten)}` : '') : '';
    arrel.querySelectorAll('[data-cat]').forEach(b => {
      b.hidden = +b.dataset.cat >= NV().cats.length;
      b.disabled = E.fase !== 'tria' || falten === 0;
    });
    // Els nombres: a la tria, els triats; al joc, els que queden lliures.
    if (E.fase === 'joc' || E.fase === 'fi') {
      $('#dn-fitxes').innerHTML = E.fitxes.map((f, i) => f.usada || f.fila ? '' :
        `<button type="button" class="dn-f${f.nou ? ' nou' : ''}" data-f="${i}"${E.fase !== 'joc' ? ' disabled' : ''}>${f.v}</button>`).join('');
    } else {
      const cs = [];
      for (let i = 0; i < n; i++) cs.push(`<span class="dn-f${E.nums[i] == null ? ' buit' : ''}">${E.nums[i] ?? ''}</span>`);
      $('#dn-fitxes').innerHTML = cs.join('');
    }
    arrel.querySelectorAll('.dn-sg').forEach(b => { b.disabled = E.fase !== 'joc'; });
    pintaFiles();
    $('#dn-millor').innerHTML = E.millor == null ? '—'
      : `<strong>${E.millor}</strong> <span>${TX.a(Math.abs(E.millor - E.objectiu))}</span>`;
    $('#dn-avis').textContent = E.avis;
    $('#dn-avis').classList.toggle('ok', E.avisOk);
    $('#dn-pista-txt').textContent = E.pista;
    $('#dn-desfes').disabled = E.fase !== 'joc' || !E.files.some(f => fet(f) || f.a != null || f.b != null || f.op);
    $('#dn-pausa').textContent = E.pausa ? TX.sigue : TX.pausa;
    $('#dn-pausa').disabled = E.fase !== 'joc';
    $('#dn-pista').disabled = E.fase !== 'joc';
    $('#dn-acaba').disabled = E.fase !== 'joc';
    pintaSolucio();
  }

  function pintaTemps() {
    const total = E.durada, q = E.fase === 'joc' || E.fase === 'fi' ? E.queda : total;
    $('#dn-seg').textContent = q;
    $('#dn-barra-in').style.transform = `scaleX(${Math.max(0, q / total)})`;
    arrel.classList.toggle('dn-urgent', E.fase === 'joc' && q <= 10);
  }

  // Les files de càlcul: les fetes, com al paper; l'activa, amb caselles.
  function pintaFiles() {
    const ul = $('#dn-files');
    if (E.fase !== 'joc' && E.fase !== 'fi') { ul.innerHTML = ''; return; }
    ul.innerHTML = E.files.map(f => {
      if (fet(f)) return `<li class="dn-fila feta">${E.fitxes[f.a].v} ${f.op} ${E.fitxes[f.b].v} = <strong>${f.r}</strong></li>`;
      if (E.fase !== 'joc') return '';
      const cas = (tipus, val) => `<button type="button" class="dn-cas${val == null ? ' buida' : ''}${tipus === 'op' ? ' dn-cas-op' : ''}" data-cas="${tipus}">${val ?? ''}</button>`;
      return `<li class="dn-fila activa">${cas('a', f.a != null ? E.fitxes[f.a].v : null)}${cas('op', f.op)}${cas('b', f.b != null ? E.fitxes[f.b].v : null)}<span class="dn-igual">=</span><span class="dn-res">?</span></li>`;
    }).join('');
  }

  function pintaSolucio() {
    const caixa = $('#dn-sol');
    if (E.fase !== 'fi') { caixa.hidden = true; return; }
    caixa.hidden = false;
    const s = E.solucio;
    if (!s) { caixa.innerHTML = `<p>${TX.buscando}</p>`; return; }
    const llista = ps => `<ol class="dn-llista">${ps.map(p => `<li>${p[0]} ${p[1]} ${p[2]} = <strong>${p[3]}</strong></li>`).join('')}</ol>`;
    const intro = !s.passos.length ? TX.yaEsta : s.d === 0 ? TX.solExacta : TX.solCerca(s.d);
    let html = `<div class="dn-sol-bloc"><h2>${TX.sol}</h2><p>${intro}</p>${llista(s.passos)}</div>`;
    if (s.d === 0 && s.perfecta && s.perfecta !== s.passos) html += `<div class="dn-sol-bloc"><h2>${TX.perfecta}</h2>${llista(s.perfecta)}</div>`;
    else if (s.d === 0 && !s.perfecta) html += `<div class="dn-sol-bloc"><p class="dn-gris">${TX.noPerfecta}</p></div>`;
    caixa.innerHTML = html;
  }

  // ─── Les fases.
  function treu() {
    E.fase = 'roda'; pinta();
    const { min, max } = NV(), aObj = () => min + Math.floor(Math.random() * (max - min + 1));
    const fi = aObj();
    let n = 0;
    E.roda = setInterval(() => {
      $('#dn-obj').textContent = aObj();
      if (++n >= 14) {
        clearInterval(E.roda); E.roda = null;
        E.objectiu = fi; E.fase = 'tria'; pinta();
      }
    }, 60);
  }

  let espera = null;
  function triaCat(c) {
    if (E.fase !== 'tria' || E.nums.length >= NV().n) return;
    E.nums.push(atzar(NV().cats[c]));
    pinta();
    if (E.nums.length === NV().n) espera = setTimeout(comença, 600);
  }

  function comença() {
    espera = null;
    if (E.fase !== 'tria') return;
    E.fitxes = E.nums.map(v => ({ v }));
    E.files = [{ a: null, op: null, b: null, r: null }];
    E.pausa = false; avis(''); E.pista = '';
    E.millor = millorDe();
    demanaSolucio();
    E.queda = E.durada; E.fase = 'joc';
    pinta();
    E.rellotge = setInterval(tic, 1000);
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
    if (perTemps) { to(523, 700); avis(TX.fin); }
    // El que hi hagi a la fila a mig fer torna als nombres.
    const f = filaActiva();
    if (f && !fet(f)) { buidaFila(f); E.files.pop(); }
    E.fase = 'fi'; E.pausa = false;
    pinta();
  }

  function nova() {
    clearInterval(E.rellotge); clearInterval(E.roda); clearTimeout(espera); E.roda = null;
    Object.assign(E, { fase: 'inici', nums: [], objectiu: null, fitxes: [], files: [], millor: null, solucio: null, pausa: false, pista: '' });
    avis('');
    torn++;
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

  // ─── Les files. Una fitxa a la fila activa té `fila: true` i surt dels lliures.
  function posaNombre(i, lloc) {
    const f = filaActiva();
    if (E.fase !== 'joc' || !f || fet(f)) return;
    const fx = E.fitxes[i];
    if (!fx || fx.usada || fx.fila) return;
    lloc = lloc || (f.a == null ? 'a' : f.b == null ? 'b' : null);
    if (!lloc || lloc === 'op') return;
    if (f[lloc] != null) E.fitxes[f[lloc]].fila = false;
    f[lloc] = i; fx.fila = true;
    avis('');
    comprova();
  }
  function posaSigne(op) {
    const f = filaActiva();
    if (E.fase !== 'joc' || !f || fet(f)) return;
    f.op = op; avis('');
    comprova();
  }
  function treuDeCasella(tipus) {
    const f = filaActiva();
    if (!f || fet(f)) return;
    if (tipus === 'op') f.op = null;
    else if (f[tipus] != null) { E.fitxes[f[tipus]].fila = false; f[tipus] = null; }
    avis(''); pinta();
  }
  function buidaFila(f) {
    ['a', 'b'].forEach(k => { if (f[k] != null) E.fitxes[f[k]].fila = false; f[k] = null; });
    f.op = null;
  }
  // Quan la fila és plena: si l'operació val, es fa i se n'obre una altra.
  function comprova() {
    const f = filaActiva();
    if (f.a == null || f.b == null || !f.op) return pinta();
    const a = E.fitxes[f.a].v, b = E.fitxes[f.b].v, r = OPS[f.op](a, b);
    if (f.op === '−' && r <= 0) { avis(TX.neg); return pinta(); }
    if (f.op === '÷' && !Number.isInteger(r)) { avis(TX.div); return pinta(); }
    E.fitxes[f.a].fila = E.fitxes[f.b].fila = false;
    E.fitxes[f.a].usada = E.fitxes[f.b].usada = true;
    E.fitxes.forEach(x => { x.nou = false; });
    E.fitxes.push({ v: r, nou: true });
    f.r = r;
    E.millor = millorDe();
    const lliures = E.fitxes.filter(x => !x.usada).length;
    if (r === E.objectiu && lliures === 1) { avis(TX.perfecte, true); return acaba(); }
    if (r === E.objectiu) avis(TX.exacte, true);
    if (lliures > 1) E.files.push({ a: null, op: null, b: null, r: null });
    pinta();
  }
  function desfes() {
    const f = filaActiva();
    if (f && !fet(f) && (f.a != null || f.b != null || f.op)) { buidaFila(f); avis(''); return pinta(); }
    // La darrera fila feta: se'n treu el resultat i tornen els dos nombres.
    if (f && !fet(f)) E.files.pop();
    const g = filaActiva();
    if (!g) { E.files = [{ a: null, op: null, b: null, r: null }]; return pinta(); }
    E.fitxes.pop();
    E.fitxes[g.a].usada = E.fitxes[g.b].usada = false;
    g.r = null; buidaFila(g);
    E.millor = millorDe(); avis('');
    pinta();
  }
  // El millor nombre que s'ha tingut a la mà (també els de partida).
  function millorDe() {
    let m = null;
    E.fitxes.forEach(f => { if (m == null || Math.abs(f.v - E.objectiu) < Math.abs(m - E.objectiu)) m = f.v; });
    return m;
  }
  function pista() {
    E.pista = !E.solucio ? TX.buscando : E.solucio.d === 0 ? TX.siEs : TX.noEs(E.solucio.d);
    pinta();
  }

  // ─── Clics i tocs.
  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button');
    if (!b || b.disabled) return;
    if (b.dataset.cat != null) triaCat(+b.dataset.cat);
    else if (b.dataset.nivell) canviaNivell(b.dataset.nivell);
    else if (b.dataset.f != null) posaNombre(+b.dataset.f);
    else if (b.dataset.sg) posaSigne(b.dataset.sg);
    else if (b.dataset.cas) treuDeCasella(b.dataset.cas);
    else if (b.id === 'dn-treu') treu();
    else if (b.id === 'dn-desfes') desfes();
    else if (b.id === 'dn-pausa') { E.pausa = !E.pausa; pinta(); }
    else if (b.id === 'dn-pista') pista();
    else if (b.id === 'dn-acaba') acaba();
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

  // ─── Arrossegar: un nombre o un signe fins a una casella de la fila (o a
  // qualsevol lloc de la fila: va a la primera casella buida). Amb punter, així
  // serveix amb ratolí, al mòbil i a la pissarra digital.
  let ar = null;
  arrel.addEventListener('pointerdown', ev => {
    const el = ev.target.closest('.dn-f[data-f], .dn-sg');
    if (!el || el.disabled || E.fase !== 'joc' || ev.button) return;
    ar = { el, x: ev.clientX, y: ev.clientY, fantasma: null };
  });
  window.addEventListener('pointermove', ev => {
    if (!ar) return;
    if (!ar.fantasma) {
      if (Math.hypot(ev.clientX - ar.x, ev.clientY - ar.y) < 8) return;
      ar.fantasma = ar.el.cloneNode(true);
      ar.fantasma.classList.add('dn-fantasma');
      document.body.appendChild(ar.fantasma);
      ar.el.classList.add('dn-arrossegada');
    }
    ev.preventDefault();
    ar.fantasma.style.transform = `translate(${ev.clientX}px, ${ev.clientY}px) translate(-50%, -50%)`;
    arrel.querySelectorAll('.dn-sobre').forEach(x => x.classList.remove('dn-sobre'));
    const d = desti(ev);
    if (d) d.classList.add('dn-sobre');
  }, { passive: false });
  window.addEventListener('pointerup', ev => {
    if (!ar) return;
    const a = ar; ar = null;
    if (!a.fantasma) return;
    a.fantasma.remove(); a.el.classList.remove('dn-arrossegada');
    arrel.querySelectorAll('.dn-sobre').forEach(x => x.classList.remove('dn-sobre'));
    // El clic que ve després d'arrossegar no compta com a toc.
    const atura = e => { e.stopPropagation(); e.preventDefault(); };
    arrel.addEventListener('click', atura, { capture: true, once: true });
    setTimeout(() => arrel.removeEventListener('click', atura, { capture: true }), 0);
    const d = desti(ev);
    if (!d) return;
    const cas = d.dataset.cas;
    if (a.el.dataset.sg) posaSigne(a.el.dataset.sg);
    else posaNombre(+a.el.dataset.f, cas && cas !== 'op' ? cas : null);
  });
  window.addEventListener('pointercancel', () => {
    if (ar && ar.fantasma) { ar.fantasma.remove(); ar.el.classList.remove('dn-arrossegada'); }
    ar = null;
  });
  function desti(ev) {
    const el = document.elementFromPoint(ev.clientX, ev.clientY);
    if (!el) return null;
    return el.closest('.dn-cas') || el.closest('.dn-fila.activa');
  }

  function pantalla() {
    if (document.fullscreenElement) document.exitFullscreen();
    else if (document.documentElement.requestFullscreen) document.documentElement.requestFullscreen();
  }
  document.addEventListener('fullscreenchange', () => document.body.classList.toggle('dn-pantalla', !!document.fullscreenElement));

  $('#dn-durada').innerHTML = DURADES.map(d => `<option value="${d}"${d === E.durada ? ' selected' : ''}>${d} ${TX.seg}</option>`).join('');
  $('#dn-so').checked = E.so;
  pinta();
})();
