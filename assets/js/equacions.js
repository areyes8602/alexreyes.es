// ─── EQUACIONS AMB BALANÇA I AMB CAPSES DE LLUMINS, al racó «Jocs i curiositats»
// (/docencia/juegos/ecuaciones/). Una equació ax + b = cx + d amb nombres
// naturals es veu com una balança equilibrada (capses «x» i peses d'1) o com
// dues taules amb capses de llumins i llumins solts. Només es pot treure el
// mateix dels dos costats; quan queda kx = n, es reparteix i les capses s'obren.
(function () {
  'use strict';
  const L = typeof document !== 'undefined' ? (document.documentElement.lang || 'es').slice(0, 2) : 'es';
  const TT = {
    es: {
      treuU: 'Quitas 1 de cada lado', treuX: 'Quitas una x de cada lado', treuUc: 'Quitas una cerilla de cada mesa', treuXc: 'Quitas una caja de cada mesa',
      noU: 'En el otro lado no hay unidades: si solo quitas de un lado, se desequilibra.', noX: 'En el otro lado no hay ninguna x: si solo quitas de un lado, se desequilibra.',
      noUc: 'En la otra mesa no quedan cerillas sueltas: tiene que haber las mismas en las dos.', noXc: 'En la otra mesa no hay cajas: tiene que haber las mismas en las dos.',
      rep: (k, n, x) => `Repartes ${n} entre ${k}: cada x vale ${x}.`, repc: (k, n, x) => `Repartes ${n} cerillas entre ${k} cajas: ${x} en cada una.`,
      noRep: 'Para repartir, en un lado solo deben quedar x y en el otro solo unidades.', noRepc: 'Para repartir, en una mesa solo deben quedar cajas y en la otra solo cerillas sueltas.',
      fi: x => `¡Resuelta! x = ${x}.`, fic: x => `¡Resuelta! Cada caja tiene ${x} cerillas.`, compro: 'Comprobación:',
      inici: 'Toca una x o una unidad para quitarla de los dos lados.', inicic: 'Toca una caja o una cerilla para quitarla de las dos mesas.',
      errProp: 'Escribe una ecuación como 3x + 2 = x + 10, con números naturales.', errSol: 'Con estos números x no es un número natural: prueba otros.', errId: 'Los dos lados son iguales: vale cualquier x.',
      totes: 'Toda x vale: los dos lados son iguales.', cap: 'No hay solución: los dos lados nunca pesan lo mismo.', esq: 'izquierda', dre: 'derecha',
    },
    ca: {
      treuU: 'Treus 1 de cada costat', treuX: 'Treus una x de cada costat', treuUc: "Treus un llumí de cada taula", treuXc: 'Treus una capsa de cada taula',
      noU: "A l'altre costat no hi ha unitats: si només en treus d'un costat, es desequilibra.", noX: "A l'altre costat no hi ha cap x: si només en treus d'un costat, es desequilibra.",
      noUc: "A l'altra taula no hi queden llumins solts: n'hi ha d'haver els mateixos a totes dues.", noXc: "A l'altra taula no hi ha capses: n'hi ha d'haver les mateixes a totes dues.",
      rep: (k, n, x) => `Reparteixes ${n} entre ${k}: cada x val ${x}.`, repc: (k, n, x) => `Reparteixes ${n} llumins entre ${k} capses: ${x} a cadascuna.`,
      noRep: "Per repartir, a un costat només hi han de quedar x i a l'altre només unitats.", noRepc: "Per repartir, a una taula només hi han de quedar capses i a l'altra només llumins solts.",
      fi: x => `Resolta! x = ${x}.`, fic: x => `Resolta! Cada capsa té ${x} llumins.`, compro: 'Comprovació:',
      inici: 'Toca una x o una unitat per treure-la dels dos costats.', inicic: 'Toca una capsa o un llumí per treure-ho de les dues taules.',
      errProp: 'Escriu una equació com 3x + 2 = x + 10, amb nombres naturals.', errSol: 'Amb aquests nombres x no és un nombre natural: prova\'n uns altres.', errId: 'Els dos costats són iguals: val qualsevol x.',
      totes: 'Qualsevol x val: els dos costats són iguals.', cap: 'No hi ha solució: els dos costats no pesen mai el mateix.', esq: 'esquerra', dre: 'dreta',
    },
    en: {
      treuU: 'You take 1 from each side', treuX: 'You take an x from each side', treuUc: 'You take a match from each table', treuXc: 'You take a box from each table',
      noU: 'There are no units on the other side: if you only take from one side, it tips.', noX: 'There is no x on the other side: if you only take from one side, it tips.',
      noUc: 'There are no loose matches left on the other table: both must have the same.', noXc: 'There are no boxes on the other table: both must have the same.',
      rep: (k, n, x) => `You share ${n} among ${k}: each x is ${x}.`, repc: (k, n, x) => `You share ${n} matches among ${k} boxes: ${x} in each.`,
      noRep: 'To share out, one side must have only x and the other only units.', noRepc: 'To share out, one table must have only boxes and the other only loose matches.',
      fi: x => `Solved! x = ${x}.`, fic: x => `Solved! Each box holds ${x} matches.`, compro: 'Check:',
      inici: 'Tap an x or a unit to take it from both sides.', inicic: 'Tap a box or a match to take it from both tables.',
      errProp: 'Type an equation like 3x + 2 = x + 10, with whole numbers.', errSol: 'With these numbers x is not a whole number: try others.', errId: 'Both sides are the same: any x works.',
      totes: 'Any x works: both sides are the same.', cap: 'No solution: the two sides never weigh the same.', esq: 'left', dre: 'right',
    },
  };
  const TX = TT[L] || TT.es;
  const az = (a, b) => a + Math.floor(Math.random() * (b - a + 1));

  // Un costat és {x, u}: quantes x i quantes unitats.
  const expr = c => {
    const p = [];
    if (c.x) p.push((c.x === 1 ? '' : c.x) + 'x');
    if (c.u || !c.x) p.push(String(c.u));
    return p.join(' + ');
  };
  const equacio = (e, d) => `${expr(e)} = ${expr(d)}`;

  // Genera una equació amb solució natural i no gaires peces a la vista.
  function genera(nivell) {
    for (let t = 0; t < 500; t++) {
      const x = az(1, nivell === 'facil' ? 9 : 8);
      let e, d;
      if (nivell === 'facil') {
        if (Math.random() < 0.5) { e = { x: 1, u: az(1, 9) }; d = { x: 0, u: e.u + x }; }
        else { const a = az(2, 4); e = { x: a, u: 0 }; d = { x: 0, u: a * x }; }
      } else if (nivell === 'normal') {
        const a = az(2, 4), b = az(1, 9); e = { x: a, u: b }; d = { x: 0, u: a * x + b };
      } else {
        const c = az(1, 3), k = az(1, 3), b = az(0, 8);
        e = { x: c + k, u: b }; d = { x: c, u: k * x + b };
        if (d.u === b) continue;
      }
      if (d.u > 30 || e.x + d.x > 8) continue;
      return Math.random() < 0.35 ? [d, e] : [e, d];
    }
    return [{ x: 2, u: 3 }, { x: 0, u: 11 }];
  }

  // Llegeix «3x + 2 = x + 10». Accepta termes repetits («x + x + 1»).
  function llegeix(s) {
    s = s.replace(/\s+/g, '').replace(/·|\*/g, '').toLowerCase();
    const m = s.split('=');
    if (m.length !== 2 || !m[0] || !m[1]) return null;
    const costat = t => {
      if (!/^(\d*x|\d+)(\+(\d*x|\d+))*$/.test(t)) return null;
      const c = { x: 0, u: 0 };
      for (const p of t.split('+')) { if (p.endsWith('x')) c.x += p === 'x' ? 1 : +p.slice(0, -1); else c.u += +p; }
      return c;
    };
    const e = costat(m[0]), d = costat(m[1]);
    return e && d ? [e, d] : null;
  }
  // Què passa amb l'equació: 'ok' amb la solució, 'totes', 'cap' o 'frac'.
  function solucio(e, d) {
    const k = e.x - d.x, n = d.u - e.u;
    if (k === 0) return n === 0 ? { tipus: 'totes' } : { tipus: 'cap' };
    if (n % k !== 0 || n / k < 0) return { tipus: 'frac' };
    return { tipus: 'ok', x: n / k };
  }
  if (typeof module !== 'undefined') { module.exports = { genera, llegeix, solucio, expr }; return; }

  const arrel = document.getElementById('equacions');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const E = { vista: 'balanca', nivell: 'normal', e: null, d: null, ini: null, hist: [], passos: [], msg: '', ko: false, x: null, oberta: false, inclina: 0 };

  function nova(eq) {
    const [e, d] = eq || genera(E.nivell);
    E.e = { ...e }; E.d = { ...d }; E.ini = [{ ...e }, { ...d }]; E.hist = []; E.passos = []; E.oberta = false; E.ko = false;
    E.x = solucio(e, d).x; E.msg = ''; pinta();
  }
  const cerilles = () => E.vista === 'cerilles';
  function desa() { E.hist.push([{ ...E.e }, { ...E.d }, E.passos.slice()]); }

  // Treu una peça del tipus t ('x' o 'u') dels dos costats.
  function treu(t, costat) {
    if (E.oberta) return;
    const altre = costat === 'e' ? E.d : E.e;
    if (altre[t] < 1) {
      E.msg = t === 'x' ? (cerilles() ? TX.noXc : TX.noX) : (cerilles() ? TX.noUc : TX.noU); E.ko = true;
      // La balança s'inclina un moment cap al costat que pesaria més.
      if (!cerilles()) { E.inclina = costat === 'e' ? 1 : -1; setTimeout(() => { E.inclina = 0; pinta(); }, 900); }
      pinta(); return;
    }
    desa();
    E.e[t]--; E.d[t]--;
    E.passos.push(`${t === 'x' ? (cerilles() ? TX.treuXc : TX.treuX) : (cerilles() ? TX.treuUc : TX.treuU)}: <strong>${equacio(E.e, E.d)}</strong>`);
    E.msg = ''; E.ko = false;
    acabat();
    pinta();
  }
  function reparteix() {
    if (E.oberta) return;
    const [cx, cu] = E.e.x > 0 && E.e.u === 0 && E.d.x === 0 ? [E.e, E.d] : E.d.x > 0 && E.d.u === 0 && E.e.x === 0 ? [E.d, E.e] : [null, null];
    if (!cx) { E.msg = cerilles() ? TX.noRepc : TX.noRep; E.ko = true; pinta(); return; }
    desa();
    const k = cx.x, n = cu.u, x = n / k;
    E.passos.push(`${(cerilles() ? TX.repc : TX.rep)(k, n, x)} <strong>x = ${x}</strong>`);
    cx.x = 1; cu.u = x;
    acabat(true);
    pinta();
  }
  function acabat(forca) {
    const a = E.e, b = E.d;
    if ((a.x === 1 && a.u === 0 && b.x === 0) || (b.x === 1 && b.u === 0 && a.x === 0) || forca) {
      E.oberta = true; E.ko = false;
      const [i, j] = E.ini;
      const val = c => c.x ? `${c.x === 1 ? '' : c.x + '·'}${E.x}${c.u ? ' + ' + c.u : ''}` : String(c.u);
      const tot = c => c.x * E.x + c.u;
      E.msg = `${(cerilles() ? TX.fic : TX.fi)(E.x)} ${TX.compro} ${val(i)} = ${tot(i)} · ${val(j)} = ${tot(j)}`;
    }
  }
  function desfes() {
    const h = E.hist.pop(); if (!h) return;
    [E.e, E.d, E.passos] = h; E.oberta = false; E.msg = ''; E.ko = false; pinta();
  }

  // ─── Dibuix. Les peces són botons: tocar-ne una la treu dels dos costats.
  function peces(c, costat) {
    let h = '';
    const capsa = cerilles()
      ? `<span class="eq-capsa-tapa"></span><span class="eq-capsa-v">${E.oberta ? E.x : '?'}</span>`
      : `<span class="eq-capsa-v">${E.oberta ? E.x : 'x'}</span>`;
    for (let i = 0; i < c.x; i++) h += `<button type="button" class="eq-capsa${E.oberta ? ' oberta' : ''}" data-t="x" data-c="${costat}" aria-label="x">${capsa}</button>`;
    for (let i = 0; i < c.u; i++) h += cerilles()
      ? `<button type="button" class="eq-llumi" data-t="u" data-c="${costat}" aria-label="1"><span></span></button>`
      : `<button type="button" class="eq-pes" data-t="u" data-c="${costat}" aria-label="1">1</button>`;
    return h;
  }
  function pinta() {
    arrel.dataset.vista = E.vista;
    $('#eq-eq').textContent = equacio(E.e, E.d);
    const esc = $('#eq-escena');
    if (cerilles()) {
      esc.innerHTML = `<div class="eq-taules"><div class="eq-taula" aria-label="${TX.esq}">${peces(E.e, 'e')}</div><span class="eq-igual">=</span><div class="eq-taula" aria-label="${TX.dre}">${peces(E.d, 'd')}</div></div>`;
    } else {
      esc.innerHTML = `<div class="eq-bal" style="--inc:${E.inclina * 5}deg"><div class="eq-biga"><div class="eq-plat" aria-label="${TX.esq}"><div class="eq-pila">${peces(E.e, 'e')}</div></div><div class="eq-plat" aria-label="${TX.dre}"><div class="eq-pila">${peces(E.d, 'd')}</div></div></div><div class="eq-peu"></div></div>`;
    }
    $('#eq-msg').textContent = E.msg || (E.passos.length ? '' : cerilles() ? TX.inicic : TX.inici);
    $('#eq-msg').className = 'kb-msg' + (E.oberta ? ' ok' : E.ko ? ' ko' : '');
    $('#eq-passos').innerHTML = `<li><strong>${equacio(E.ini[0], E.ini[1])}</strong></li>` + E.passos.map(p => `<li>${p}</li>`).join('');
    $('#eq-desfes').disabled = !E.hist.length;
    ['#eq-u', '#eq-x', '#eq-rep'].forEach(s => { $(s).disabled = E.oberta; });
    arrel.querySelectorAll('[data-vista]').forEach(b => { const on = b.dataset.vista === E.vista; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    arrel.querySelectorAll('[data-nivell]').forEach(b => { const on = b.dataset.nivell === E.nivell; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
  }

  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button'); if (!b || b.disabled) return;
    if (b.dataset.t) treu(b.dataset.t, b.dataset.c);
    else if (b.dataset.vista) { E.vista = b.dataset.vista; E.msg = ''; E.ko = false; if (E.oberta) acabat(true); pinta(); }
    else if (b.dataset.nivell) { E.nivell = b.dataset.nivell; nova(); }
    else if (b.id === 'eq-nova') nova();
    else if (b.id === 'eq-desfes') desfes();
    else if (b.id === 'eq-rep') reparteix();
    // Els botons «−1» i «−x» treuen del costat que en tingui.
    else if (b.id === 'eq-u' || b.id === 'eq-x') { const t = b.id === 'eq-u' ? 'u' : 'x'; treu(t, E.e[t] > 0 ? 'e' : 'd'); }
    else if (b.id === 'eq-posa') proposa();
  });
  function proposa() {
    const v = $('#eq-propia').value, q = llegeix(v);
    if (!q) { E.msg = TX.errProp; E.ko = true; pinta(); return; }
    const s = solucio(q[0], q[1]);
    if (s.tipus === 'totes') { E.msg = TX.totes; E.ko = true; pinta(); return; }
    if (s.tipus === 'cap') { E.msg = TX.cap; E.ko = true; pinta(); return; }
    if (s.tipus === 'frac') { E.msg = TX.errSol; E.ko = true; pinta(); return; }
    nova(q);
  }
  $('#eq-propia').addEventListener('keydown', ev => { if (ev.key === 'Enter') proposa(); });
  nova();
})();
