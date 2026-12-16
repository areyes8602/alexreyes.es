// ─── FES 24, al racó «Jocs i curiositats» (/docencia/juegos/haz-24/).
// Quatre nombres, les quatre operacions i s'han de fer servir tots quatre, un
// sol cop cadascun, per arribar a 24 (o a l'objectiu triat). Es resol en files
// «nombre signe nombre = resultat», com a Xifres. Als nivells normal i difícil
// es pot passar per fraccions i negatius. Només surten mans que tenen solució.
(function () {
  'use strict';
  const L = typeof document !== 'undefined' ? (document.documentElement.lang || 'es').slice(0, 2) : 'es';
  const TT = {
    es: { fes: o => `Usa los cuatro números, una vez cada uno, para llegar a ${o}.`, ok: o => `¡Bien! Has llegado a ${o}.`, no: (r, o) => `Da ${r}, no ${o}. Deshaz y prueba otro camino.`, div0: 'No se puede dividir entre 0.', nat: 'En el nivel fácil, solo números naturales.', pista: 'Primer paso:', sol: 'Una solución:', fetes: n => n === 1 ? 'resuelta' : 'resueltas', temps: 's' },
    ca: { fes: o => `Fes servir els quatre nombres, un cop cadascun, per arribar a ${o}.`, ok: o => `Molt bé! Has arribat a ${o}.`, no: (r, o) => `Dona ${r}, no ${o}. Desfés i prova un altre camí.`, div0: 'No es pot dividir entre 0.', nat: 'Al nivell fàcil, només nombres naturals.', pista: 'Primer pas:', sol: 'Una solució:', fetes: n => n === 1 ? 'resolta' : 'resoltes', temps: 's' },
    en: { fes: o => `Use all four numbers, once each, to make ${o}.`, ok: o => `Well done! You made ${o}.`, no: (r, o) => `That gives ${r}, not ${o}. Undo and try another way.`, div0: 'You cannot divide by 0.', nat: 'On the easy level, whole numbers only.', pista: 'First step:', sol: 'One solution:', fetes: () => 'solved', temps: 's' },
  };
  const TX = TT[L] || TT.es;

  // ─── Racionals: [numerador, denominador], denominador positiu i reduïts.
  const mcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) [a, b] = [b, a % b]; return a || 1; };
  const R = (n, d = 1) => { if (d < 0) { n = -n; d = -d; } const g = mcd(n, d); return [n / g, d / g]; };
  const OPS = {
    '+': (a, b) => R(a[0] * b[1] + b[0] * a[1], a[1] * b[1]),
    '−': (a, b) => R(a[0] * b[1] - b[0] * a[1], a[1] * b[1]),
    '×': (a, b) => R(a[0] * b[0], a[1] * b[1]),
    '÷': (a, b) => b[0] === 0 ? null : R(a[0] * b[1], a[1] * b[0]),
  };
  const igual = (a, b) => a[0] === b[0] && a[1] === b[1];
  const natural = a => a[1] === 1 && a[0] >= 0;
  const txt = a => a[1] === 1 ? String(a[0]).replace('-', '−') : `${String(a[0]).replace('-', '−')}/${a[1]}`;

  // El solucionador: totes les maneres de combinar dos nombres. Torna una
  // solució que només passa per naturals (si n'hi ha) i una qualsevol.
  function resol(nums, obj) {
    const o = R(obj);
    let nat = null, qualsevol = null;
    (function rec(vals, passos, nomesNat) {
      if (nat) return;
      if (vals.length === 1) {
        if (igual(vals[0], o)) { if (nomesNat) nat = passos; else if (!qualsevol) qualsevol = passos; }
        return;
      }
      for (let i = 0; i < vals.length; i++) for (let j = 0; j < vals.length; j++) {
        if (i === j) continue;
        const resta = vals.filter((_, k) => k !== i && k !== j);
        for (const op of ['+', '−', '×', '÷']) {
          if ((op === '+' || op === '×') && i > j) continue;
          const r = OPS[op](vals[i], vals[j]);
          if (!r) continue;
          rec(resta.concat([r]), passos.concat([[vals[i], op, vals[j], r]]), nomesNat && natural(r));
          if (nat) return;
        }
      }
    })(nums.map(n => R(n)), [], true);
    return { nat, qualsevol: nat || qualsevol };
  }
  if (typeof module !== 'undefined') { module.exports = { resol }; return; }

  const arrel = document.getElementById('fes24');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const NIVELLS = { facil: { max: 9 }, normal: { max: 9 }, dificil: { max: 13 } };
  const E = { nivell: 'facil', obj: 24, nums: [], fitxes: [], files: [], avis: '', ok: false, sol: null, fetes: 0, inici: 0, rellotge: null, ajuda: '' };

  function mà() {
    const max = NIVELLS[E.nivell].max;
    for (let t = 0; t < 20000; t++) {
      const ns = Array.from({ length: 4 }, () => 1 + Math.floor(Math.random() * max));
      const s = resol(ns, E.obj);
      if (E.nivell === 'facil' && s.nat) return [ns, s];
      if (E.nivell === 'normal' && s.qualsevol) return [ns, s];
      if (E.nivell === 'dificil' && s.qualsevol && !s.nat) return [ns, s];
    }
    const ns = [4, 6, 1, 1]; return [ns, resol(ns, E.obj)];
  }
  function nova() {
    const [ns, s] = mà();
    E.nums = ns; E.sol = s; E.fitxes = ns.map(v => ({ v: R(v) }));
    E.files = [{ a: null, op: null, b: null, r: null }];
    E.avis = ''; E.ok = false; E.ajuda = ''; E.inici = Date.now();
    clearInterval(E.rellotge); E.rellotge = setInterval(() => { if (!E.ok) $('#f24-temps').textContent = Math.floor((Date.now() - E.inici) / 1000) + ' ' + TX.temps; }, 500);
    pinta();
  }
  const activa = () => E.files[E.files.length - 1];
  const feta = f => f.r != null;
  function posa(i) {
    const f = activa(); if (E.ok || !f || feta(f)) return;
    const x = E.fitxes[i]; if (!x || x.usada || x.fila) return;
    const lloc = f.a == null ? 'a' : f.b == null ? 'b' : null; if (!lloc) return;
    f[lloc] = i; x.fila = true; E.avis = ''; comprova();
  }
  function signe(op) { const f = activa(); if (E.ok || !f || feta(f)) return; f.op = op; E.avis = ''; comprova(); }
  function buida(tipus) {
    const f = activa(); if (!f || feta(f) || E.ok) return;
    if (tipus === 'op') f.op = null; else if (f[tipus] != null) { E.fitxes[f[tipus]].fila = false; f[tipus] = null; }
    pinta();
  }
  function comprova() {
    const f = activa();
    if (f.a == null || f.b == null || !f.op) return pinta();
    const r = OPS[f.op](E.fitxes[f.a].v, E.fitxes[f.b].v);
    if (!r) { E.avis = TX.div0; return pinta(); }
    if (E.nivell === 'facil' && !natural(r)) { E.avis = TX.nat; return pinta(); }
    E.fitxes[f.a].fila = E.fitxes[f.b].fila = false;
    E.fitxes[f.a].usada = E.fitxes[f.b].usada = true;
    E.fitxes.push({ v: r, nou: true }); f.r = r;
    const lliures = E.fitxes.filter(x => !x.usada);
    if (lliures.length === 1) {
      if (igual(r, R(E.obj))) { E.ok = true; E.fetes++; E.avis = TX.ok(E.obj); }
      else E.avis = TX.no(txt(r), E.obj);
    } else E.files.push({ a: null, op: null, b: null, r: null });
    pinta();
  }
  function desfes() {
    if (E.ok) return;
    let f = activa();
    if (f && !feta(f) && (f.a != null || f.b != null || f.op)) { ['a', 'b'].forEach(k => { if (f[k] != null) E.fitxes[f[k]].fila = false; f[k] = null; }); f.op = null; E.avis = ''; return pinta(); }
    if (f && !feta(f)) E.files.pop();
    f = activa(); if (!f) { E.files = [{ a: null, op: null, b: null, r: null }]; return pinta(); }
    E.fitxes.pop(); E.fitxes[f.a].usada = E.fitxes[f.b].usada = false; f.r = null; f.a = f.b = f.op = null;
    E.avis = ''; pinta();
  }
  const pas = p => `${txt(p[0])} ${p[1]} ${txt(p[2])} = ${txt(p[3])}`;

  function pinta() {
    arrel.dataset.ok = E.ok;
    $('#f24-obj').textContent = E.obj;
    $('#f24-enunciat').textContent = TX.fes(E.obj);
    $('#f24-fitxes').innerHTML = E.fitxes.map((x, i) => x.usada || x.fila ? '' : `<button type="button" class="dn-f${x.nou ? ' nou' : ''}" data-f="${i}"${E.ok ? ' disabled' : ''}>${txt(x.v)}</button>`).join('');
    $('#f24-files').innerHTML = E.files.map(f => {
      if (feta(f)) return `<li class="dn-fila feta">${txt(E.fitxes[f.a].v)} ${f.op} ${txt(E.fitxes[f.b].v)} = <strong>${txt(f.r)}</strong></li>`;
      if (E.ok) return '';
      const c = (t, v) => `<button type="button" class="dn-cas${v == null ? ' buida' : ''}${t === 'op' ? ' dn-cas-op' : ''}" data-cas="${t}">${v ?? ''}</button>`;
      return `<li class="dn-fila activa">${c('a', f.a != null ? txt(E.fitxes[f.a].v) : null)}${c('op', f.op)}${c('b', f.b != null ? txt(E.fitxes[f.b].v) : null)}<span class="dn-igual">=</span><span class="dn-res">?</span></li>`;
    }).join('');
    $('#f24-avis').textContent = E.avis;
    $('#f24-avis').className = 'dn-avis' + (E.ok ? ' ok' : '');
    $('#f24-ajuda').innerHTML = E.ajuda;
    $('#f24-fetes').textContent = `${E.fetes} ${TX.fetes(E.fetes)}`;
    arrel.querySelectorAll('.dn-sg').forEach(b => { b.disabled = E.ok; });
    arrel.querySelectorAll('[data-nivell]').forEach(b => { const on = b.dataset.nivell === E.nivell; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    arrel.querySelectorAll('[data-obj]').forEach(b => { const on = +b.dataset.obj === E.obj; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
  }

  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button'); if (!b || b.disabled) return;
    if (b.dataset.f != null) posa(+b.dataset.f);
    else if (b.dataset.sg) signe(b.dataset.sg);
    else if (b.dataset.cas) buida(b.dataset.cas);
    else if (b.dataset.nivell) { E.nivell = b.dataset.nivell; nova(); }
    else if (b.dataset.obj) { E.obj = +b.dataset.obj; nova(); }
    else if (b.id === 'f24-desfes') desfes();
    else if (b.id === 'f24-nova') nova();
    else if (b.id === 'f24-pista') { const s = E.sol.qualsevol; E.ajuda = `${TX.pista} <strong>${pas(s[0])}</strong>`; pinta(); }
    else if (b.id === 'f24-sol') { const s = E.sol.qualsevol; E.ajuda = `${TX.sol}<ol class="dn-llista">${s.map(p => `<li>${pas(p)}</li>`).join('')}</ol>`; pinta(); }
  });
  nova();
})();
