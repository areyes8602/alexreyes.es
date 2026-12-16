// ─── ESTIMA!, al racó «Jocs i curiositats» (/docencia/juegos/estimacion/).
// Deu rondes: surt una operació i, en pocs segons, s'escriu una aproximació.
// Com més a prop, més punts: menys del 2 % → 10, del 5 % → 7, del 10 % → 4,
// del 20 % → 1. Després de cada ronda es veu el resultat exacte.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { de: 'de', ronda: (i, n) => `Ronda ${i} de ${n}`, exacte: 'Exacto', tard: 'Se ha acabado el tiempo.', fi: p => `Has hecho ${p} puntos de 100.`, punts: 'puntos', era: 'Exacto:', teu: 'Tú:', ara: 'Pulsa «Empezar».' },
    ca: { de: 'de', ronda: (i, n) => `Ronda ${i} de ${n}`, exacte: 'Exacte', tard: "S'ha acabat el temps.", fi: p => `Has fet ${p} punts de 100.`, punts: 'punts', era: 'Exacte:', teu: 'Tu:', ara: 'Prem «Comença».' },
    en: { de: 'of', ronda: (i, n) => `Round ${i} of ${n}`, exacte: 'Exact', tard: 'Time is up.', fi: p => `You scored ${p} points out of 100.`, punts: 'points', era: 'Exact:', teu: 'You:', ara: 'Press “Start”.' },
  };
  const TX = TT[L] || TT.es;
  const arrel = document.getElementById('estimacio');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const a = (m, n) => m + Math.floor(Math.random() * (n - m + 1));
  const nf = (x, d = 0) => x.toLocaleString(LOC, { maximumFractionDigits: d });
  const NIVELLS = {
    facil: [() => { const x = a(21, 99), y = a(3, 9); return [`${x} × ${y}`, x * y]; }, () => { const x = a(120, 980), y = a(120, 980); return [`${x} + ${y}`, x + y]; }, () => { const x = a(300, 999), y = a(3, 9); return [`${x} ÷ ${y}`, x / y]; }],
    normal: [() => { const x = a(21, 99), y = a(21, 99); return [`${x} × ${y}`, x * y]; }, () => { const x = a(1000, 9999), y = a(11, 99); return [`${nf(x)} ÷ ${y}`, x / y]; }, () => { const p = a(11, 49), b = a(120, 990); return [`${p} % ${TX.de} ${b}`, p * b / 100]; }, () => { const x = a(1200, 9800), y = a(1200, 9800); return [`${nf(x)} + ${nf(y)}`, x + y]; }],
    dificil: [() => { const x = a(101, 999), y = a(21, 99); return [`${x} × ${y}`, x * y]; }, () => { const x = a(50, 999); return [`√${x}`, Math.sqrt(x)]; }, () => { const x = a(11, 39); return [`${x}²`, x * x]; }, () => { const x = (a(11, 99) / 10), y = (a(11, 99) / 10); return [`${nf(x, 1)} × ${nf(y, 1)}`, x * y]; }, () => { const p = a(3, 97), b = a(1000, 9999); return [`${p} % ${TX.de} ${nf(b)}`, p * b / 100]; }],
  };
  const RONDES = 10;
  const E = { nivell: 'normal', segons: 8, ronda: 0, q: null, r: 0, punts: 0, fase: 'inici', t: null, queda: 0, hist: [] };
  const puntua = (x, r) => { const e = Math.abs(x - r) / Math.abs(r); return e < 0.02 ? 10 : e < 0.05 ? 7 : e < 0.1 ? 4 : e < 0.2 ? 1 : 0; };

  function ronda() {
    E.ronda++; const g = NIVELLS[E.nivell]; [E.q, E.r] = g[Math.floor(Math.random() * g.length)]();
    E.fase = 'joc'; E.queda = E.segons; $('#es-entrada').value = ''; $('#es-entrada').focus({ preventScroll: true });
    clearInterval(E.t); E.t = setInterval(() => { E.queda--; if (E.queda <= 0) respon(null); else pinta(); }, 1000);
    pinta();
  }
  function respon(v) {
    clearInterval(E.t);
    const x = v == null || v === '' ? null : +String(v).replace(',', '.');
    const p = x == null || isNaN(x) ? 0 : puntua(x, E.r);
    E.punts += p; E.hist.push({ q: E.q, r: E.r, x, p });
    E.fase = E.ronda >= RONDES ? 'fi' : 'entre';
    pinta();
  }
  function comença() { E.ronda = 0; E.punts = 0; E.hist = []; ronda(); }

  function pinta() {
    arrel.dataset.fase = E.fase;
    $('#es-q').textContent = E.fase === 'inici' ? TX.ara : E.q;
    $('#es-seg').textContent = E.fase === 'joc' ? E.queda : '';
    $('#es-ronda').textContent = E.fase === 'inici' ? '' : TX.ronda(E.ronda, RONDES);
    $('#es-punts').textContent = E.punts;
    const u = E.hist[E.hist.length - 1];
    $('#es-res').innerHTML = (E.fase === 'entre' || E.fase === 'fi') && u ?
      `${TX.era} <strong>${nf(u.r, 2)}</strong> · ${TX.teu} ${u.x == null ? '—' : nf(u.x, 2)} · <span class="es-p p${u.p}">+${u.p}</span>${u.x == null ? ' · ' + TX.tard : ''}` : '';
    $('#es-fi').textContent = E.fase === 'fi' ? TX.fi(E.punts) : '';
    $('#es-hist').innerHTML = E.fase === 'fi' ? E.hist.map(h => `<li>${h.q} ≈ ${h.x == null ? '—' : nf(h.x, 2)} <span class="dn-gris">(${nf(h.r, 2)})</span> <span class="es-p p${h.p}">+${h.p}</span></li>`).join('') : '';
    $('#es-comenca').hidden = E.fase === 'joc' || E.fase === 'entre';
    $('#es-seguent').hidden = E.fase !== 'entre';
    $('#es-envia').hidden = E.fase !== 'joc';
    arrel.querySelectorAll('[data-nivell]').forEach(b => { const on = b.dataset.nivell === E.nivell; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); b.disabled = E.fase === 'joc' || E.fase === 'entre'; });
    arrel.querySelectorAll('[data-segons]').forEach(b => { const on = +b.dataset.segons === E.segons; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); b.disabled = E.fase === 'joc' || E.fase === 'entre'; });
  }
  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button'); if (!b || b.disabled) return;
    if (b.dataset.nivell) { E.nivell = b.dataset.nivell; pinta(); }
    else if (b.dataset.segons) { E.segons = +b.dataset.segons; pinta(); }
    else if (b.id === 'es-comenca') comença();
    else if (b.id === 'es-seguent') ronda();
    else if (b.id === 'es-envia') respon($('#es-entrada').value.trim());
  });
  $('#es-entrada').addEventListener('keydown', ev => {
    if (ev.key !== 'Enter') return;
    if (E.fase === 'joc') respon(ev.target.value.trim()); else if (E.fase === 'entre') ronda();
  });
  pinta();
})();
