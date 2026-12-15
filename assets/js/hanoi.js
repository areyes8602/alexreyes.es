// ─── LES TORRES DE HANOI, al racó «Jocs i curiositats» (/docencia/juegos/hanoi/).
// Es passa la torre de la primera vareta a l'última movent un disc cada cop i
// sense posar-ne mai un de gran sobre un de petit. Es toca la vareta d'on surt
// i la d'on va (o s'arrossega el disc). El mínim és 2ⁿ − 1, i «Resol» ho fa
// amb la recursió. L'idioma surt de <html lang>.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const TT = {
    es: { tria: 'Toca la varilla de la que quieres sacar un disco.', on: 'Ahora toca la varilla adonde lo llevas.', gran: 'No se puede poner un disco grande sobre uno pequeño.', fet: (m, n) => m === n ? `¡Hecho en ${m} movimientos, el mínimo posible!` : `¡Hecho en ${m} movimientos! El mínimo es ${n}: ¿lo consigues?`, resolent: 'Resolviendo…' },
    ca: { tria: "Toca la vareta d'on vols treure un disc.", on: 'Ara toca la vareta on el portes.', gran: 'No es pot posar un disc gran sobre un de petit.', fet: (m, n) => m === n ? `Fet en ${m} moviments, el mínim possible!` : `Fet en ${m} moviments! El mínim és ${n}: t'hi atreveixes?`, resolent: 'Resolent…' },
    en: { tria: 'Tap the rod you want to take a disc from.', on: 'Now tap the rod you are moving it to.', gran: 'You cannot put a big disc on a smaller one.', fet: (m, n) => m === n ? `Done in ${m} moves, the minimum possible!` : `Done in ${m} moves! The minimum is ${n}: can you do it?`, resolent: 'Solving…' },
  };
  const TX = TT[L] || TT.es;
  const arrel = document.getElementById('hanoi');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const E = { n: 4, v: [[], [], []], sel: null, moviments: 0, avis: '', fet: false, resol: null };

  function nova() {
    clearTimeout(E.resol); E.resol = null;
    E.v = [[], [], []]; for (let d = E.n; d >= 1; d--) E.v[0].push(d);
    E.sel = null; E.moviments = 0; E.avis = ''; E.fet = false;
    pinta();
  }
  function mou(a, b) {
    const d = E.v[a][E.v[a].length - 1], t = E.v[b][E.v[b].length - 1];
    if (d == null || a === b) return false;
    if (t != null && t < d) { E.avis = TX.gran; return false; }
    E.v[b].push(E.v[a].pop()); E.moviments++; E.avis = '';
    if (E.v[2].length === E.n) E.fet = true;
    return true;
  }
  function toca(i) {
    if (E.fet || E.resol) return;
    if (E.sel == null) { if (E.v[i].length) { E.sel = i; E.avis = ''; } }
    else { if (E.sel !== i) mou(E.sel, i); E.sel = null; }
    pinta();
  }
  // La recursió: n−1 discos a la vareta del mig, el gran al final, i els n−1 a sobre.
  function passos(n, a, b, c, out) { if (!n) return out; passos(n - 1, a, c, b, out); out.push([a, c]); passos(n - 1, b, a, c, out); return out; }
  function resol() {
    nova();
    const ps = passos(E.n, 0, 1, 2, []);
    const ms = Math.max(60, Math.min(500, 6000 / ps.length));
    let i = 0;
    (function seg() {
      if (i >= ps.length) { E.resol = null; return pinta(); }
      mou(ps[i][0], ps[i][1]); i++; pinta();
      E.resol = setTimeout(seg, ms);
    })();
  }

  function pinta() {
    const minim = 2 ** E.n - 1;
    arrel.style.setProperty('--hn-n', E.n);
    $('#hn-torres').innerHTML = E.v.map((pila, i) =>
      `<button type="button" class="hn-vareta${E.sel === i ? ' sel' : ''}" data-v="${i}" aria-label="${i + 1}"><span class="hn-pal"></span>` +
      pila.map((d, k) => `<span class="hn-disc${E.sel === i && k === pila.length - 1 ? ' amunt' : ''}" style="--d:${d}" data-d="${d}"></span>`).join('') +
      `</button>`).join('');
    $('#hn-mov').textContent = E.moviments;
    $('#hn-min').textContent = minim;
    let msg = E.avis || (E.resol ? TX.resolent : E.sel == null ? TX.tria : TX.on), ok = false;
    if (E.fet) { msg = TX.fet(E.moviments, minim); ok = true; }
    $('#hn-msg').textContent = msg;
    $('#hn-msg').className = 'hn-msg' + (ok ? ' ok' : E.avis ? ' ko' : '');
    arrel.querySelectorAll('[data-n]').forEach(b => { const on = +b.dataset.n === E.n; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
  }

  // Arrossegar el disc de dalt fins a una altra vareta.
  let ar = null;
  arrel.addEventListener('pointerdown', ev => {
    const v = ev.target.closest('.hn-vareta'); if (!v || E.fet || E.resol) return;
    const i = +v.dataset.v; if (!E.v[i].length) return;
    ar = { i, x: ev.clientX, y: ev.clientY, mogut: false };
  });
  window.addEventListener('pointermove', ev => { if (ar && Math.hypot(ev.clientX - ar.x, ev.clientY - ar.y) > 12) ar.mogut = true; });
  window.addEventListener('pointerup', ev => {
    if (!ar) return; const a = ar; ar = null;
    if (!a.mogut) return;
    const el = document.elementFromPoint(ev.clientX, ev.clientY), v = el && el.closest('.hn-vareta');
    const atura = e => { e.stopPropagation(); e.preventDefault(); };
    arrel.addEventListener('click', atura, { capture: true, once: true });
    setTimeout(() => arrel.removeEventListener('click', atura, { capture: true }), 0);
    if (v) { mou(a.i, +v.dataset.v); E.sel = null; pinta(); }
  });
  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button'); if (!b) return;
    if (b.dataset.v != null) toca(+b.dataset.v);
    else if (b.dataset.n) { E.n = +b.dataset.n; nova(); }
    else if (b.id === 'hn-nova') nova();
    else if (b.id === 'hn-resol') resol();
  });
  document.addEventListener('keydown', ev => { if (['1', '2', '3'].includes(ev.key) && !ev.target.closest('input, select, textarea')) toca(+ev.key - 1); });
  nova();
})();
