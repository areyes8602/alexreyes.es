// ─── CONTRARELLOTGE DE CÀLCUL MENTAL, al racó «Jocs i curiositats»
// (/docencia/juegos/contrarreloj/). Tantes operacions com puguis en el temps
// triat. Es respon amb el teclat de la pantalla o el de l'ordinador; quan la
// resposta és bona, passa sola a la següent. Cada mode guarda el seu rècord.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const TT = {
    es: { de: 'de', mitad: 'La mitad de', doble: 'El doble de', fi: (n, e) => `¡Tiempo! ${n} ${n === 1 ? 'acierto' : 'aciertos'}${e ? ` y ${e} ${e === 1 ? 'fallo' : 'fallos'}` : ''}.`, record: '¡Nuevo récord!', rec: 'Récord', ara: 'Pulsa «Empezar».', era: (q, r) => `${q} = ${r}` },
    ca: { de: 'de', mitad: 'La meitat de', doble: 'El doble de', fi: (n, e) => `Temps! ${n} ${n === 1 ? 'encert' : 'encerts'}${e ? ` i ${e} ${e === 1 ? 'errada' : 'errades'}` : ''}.`, record: 'Rècord nou!', rec: 'Rècord', ara: 'Prem «Comença».', era: (q, r) => `${q} = ${r}` },
    en: { de: 'of', mitad: 'Half of', doble: 'Double', fi: (n, e) => `Time's up! ${n} correct${e ? `, ${e} wrong` : ''}.`, record: 'New record!', rec: 'Record', ara: 'Press “Start”.', era: (q, r) => `${q} = ${r}` },
  };
  const TX = TT[L] || TT.es;
  const arrel = document.getElementById('contrarellotge');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const a = (m, n) => m + Math.floor(Math.random() * (n - m + 1));
  const tria = l => l[Math.floor(Math.random() * l.length)];
  const sup = n => String(n).split('').map(c => '⁰¹²³⁴⁵⁶⁷⁸⁹'[c]).join('');

  // Cada generador torna [enunciat, resposta]. Resultats sempre naturals.
  const MODES = {
    taules: () => { const x = a(2, 10), y = a(2, 10); return Math.random() < 0.7 ? [`${x} × ${y}`, x * y] : [`${x * y} ÷ ${x}`, y]; },
    sumes: () => { if (Math.random() < 0.5) { const x = a(12, 99), y = a(12, 99); return [`${x} + ${y}`, x + y]; } const x = a(30, 150), y = a(11, x - 1); return [`${x} − ${y}`, x - y]; },
    mescla: () => tria([MODES.taules, MODES.sumes, () => { const x = a(2, 9), y = a(11, 25); return [`${y} × ${x}`, x * y]; }, () => { const x = a(2, 9) * 10, y = a(2, 9); return [`${x} × ${y}`, x * y]; }])(),
    potencies: () => tria([() => { const x = a(2, 15); return [`${x}²`, x * x]; }, () => { const x = a(2, 5); return [`${x}³`, x ** 3]; }, () => { const x = a(2, 15); return [`√${x * x}`, x]; }, () => { const e = a(2, 10); return [`2${sup(e)}`, 2 ** e]; }])(),
    percent: () => { const p = tria([10, 20, 25, 50, 75, 5, 30, 40]); const base = p === 25 || p === 75 ? a(1, 20) * 4 : p === 5 ? a(1, 20) * 20 : a(1, 30) * 10; return [`${p} % ${TX.de} ${base}`, base * p / 100]; },
    fraccions: () => { const d = a(2, 8), n = a(1, d - 1), k = a(1, 12) * d; return [`${n}/${d} ${TX.de} ${k}`, n * k / d]; },
  };
  const E = { mode: 'taules', durada: 60, q: null, r: 0, entrada: '', encerts: 0, errades: 0, queda: 0, rellotge: null, fase: 'inici', ultims: [] };
  const clauRec = () => `contrarellotge-${E.mode}-${E.durada}`;
  const rec = () => { try { return +localStorage.getItem(clauRec()) || 0; } catch (e) { return 0; } };

  function següent() { let q; do { q = MODES[E.mode](); } while (E.q && q[0] === E.q); [E.q, E.r] = q; E.entrada = ''; }
  function comença() {
    clearInterval(E.rellotge);
    E.encerts = E.errades = 0; E.ultims = []; E.queda = E.durada; E.fase = 'joc'; E.q = null; següent();
    E.rellotge = setInterval(() => { E.queda--; if (E.queda <= 0) acaba(); pinta(); }, 1000);
    pinta();
  }
  function acaba() {
    clearInterval(E.rellotge); E.fase = 'fi';
    E.nouRec = false;
    if (E.encerts > rec()) { try { localStorage.setItem(clauRec(), E.encerts); } catch (e) {} E.nouRec = true; }
  }
  function tecla(k) {
    if (E.fase !== 'joc') return;
    if (k === 'esb') E.entrada = E.entrada.slice(0, -1);
    else if (k === 'ok') { if (E.entrada) { if (+E.entrada === E.r) encert(); else { E.errades++; arrel.classList.remove('cr-mal'); void arrel.offsetWidth; arrel.classList.add('cr-mal'); E.entrada = ''; } } }
    else if (E.entrada.length < 6) { E.entrada += k; if (+E.entrada === E.r) return encert(); }
    pinta();
  }
  function encert() { arrel.classList.remove('cr-mal'); E.encerts++; E.ultims.unshift(TX.era(E.q, E.r)); E.ultims = E.ultims.slice(0, 5); següent(); pinta(); }

  function pinta() {
    arrel.dataset.fase = E.fase;
    $('#cr-q').textContent = E.fase === 'joc' ? E.q : E.fase === 'fi' ? TX.fi(E.encerts, E.errades) : TX.ara;
    $('#cr-entrada').textContent = E.fase === 'joc' ? (E.entrada || ' ') : ' ';
    $('#cr-seg').textContent = E.fase === 'joc' ? E.queda : E.durada;
    $('#cr-barra').style.transform = `scaleX(${E.fase === 'joc' ? E.queda / E.durada : 1})`;
    $('#cr-encerts').textContent = E.encerts;
    $('#cr-rec').textContent = rec();
    $('#cr-nou').textContent = E.fase === 'fi' && E.nouRec ? TX.record : '';
    $('#cr-ultims').innerHTML = E.ultims.map(t => `<li>${t}</li>`).join('');
    arrel.querySelectorAll('[data-mode]').forEach(b => { const on = b.dataset.mode === E.mode; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); b.disabled = E.fase === 'joc'; });
    arrel.querySelectorAll('[data-durada]').forEach(b => { const on = +b.dataset.durada === E.durada; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); b.disabled = E.fase === 'joc'; });
    $('#cr-comenca').hidden = E.fase === 'joc';
    $('#cr-para').hidden = E.fase !== 'joc';
  }
  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button'); if (!b || b.disabled) return;
    if (b.dataset.k) tecla(b.dataset.k);
    else if (b.dataset.mode) { E.mode = b.dataset.mode; E.fase = 'inici'; pinta(); }
    else if (b.dataset.durada) { E.durada = +b.dataset.durada; E.fase = 'inici'; pinta(); }
    else if (b.id === 'cr-comenca') comença();
    else if (b.id === 'cr-para') { acaba(); pinta(); }
  });
  document.addEventListener('keydown', ev => {
    if (ev.target.closest && ev.target.closest('input, select, textarea')) return;
    if (/^[0-9]$/.test(ev.key)) { tecla(ev.key); ev.preventDefault(); }
    else if (ev.key === 'Backspace') { tecla('esb'); ev.preventDefault(); }
    else if (ev.key === 'Enter') { if (E.fase === 'joc') tecla('ok'); else comença(); ev.preventDefault(); }
  });
  pinta();
})();
