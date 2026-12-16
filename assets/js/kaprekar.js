// ─── LA CONSTANT DE KAPREKAR, al racó «Jocs i curiositats» (/docencia/juegos/kaprekar/).
// Ordenar les xifres d'un nombre de gran a petit i de petit a gran, i restar. Amb quatre
// xifres sempre s'arriba a 6174 (en 7 passos com a molt); amb tres, a 495.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { mal: d => `Escribe un número de ${d} cifras que no sean todas iguales.`, fi: (n, k) => `Llegas a ${n} en ${k} ${k === 1 ? 'paso' : 'pasos'}. Y de ahí ya no sale: ${n === 6174 ? '7641 − 1467 = 6174' : '954 − 459 = 495'}.`, passos: 'Pasos', nums: 'Números', hist: d => `Cuántos pasos necesita cada uno de los números de ${d} cifras (sin contar los de cifras iguales).` },
    ca: { mal: d => `Escriu un nombre de ${d} xifres que no siguin totes iguals.`, fi: (n, k) => `Arribes a ${n} en ${k} ${k === 1 ? 'pas' : 'passos'}. I d'aquí ja no en surt: ${n === 6174 ? '7641 − 1467 = 6174' : '954 − 459 = 495'}.`, passos: 'Passos', nums: 'Nombres', hist: d => `Quants passos necessita cadascun dels nombres de ${d} xifres (sense comptar els de xifres iguals).` },
    en: { mal: d => `Type a ${d}-digit number whose digits are not all the same.`, fi: (n, k) => `You reach ${n} in ${k} ${k === 1 ? 'step' : 'steps'}. And it never leaves: ${n === 6174 ? '7641 − 1467 = 6174' : '954 − 459 = 495'}.`, passos: 'Steps', nums: 'Numbers', hist: d => `How many steps each ${d}-digit number needs (leaving out those with all digits equal).` },
  };
  const TX = TT[L] || TT.es;
  const pas = (n, d) => { const s = String(n).padStart(d, '0').split('').sort(); const p = +s.join(''), g = +s.slice().reverse().join(''); return { g, p, r: g - p }; };
  function cami(n, d) { const K = d === 4 ? 6174 : 495, c = []; let x = n; while (x !== K && c.length < 12) { const s = pas(x, d); c.push(s); x = s.r; } return c; }
  function histograma(d) { const h = {}; for (let n = 0; n < Math.pow(10, d); n++) { const s = String(n).padStart(d, '0'); if (new Set(s).size === 1) continue; const k = cami(n, d).length; h[k] = (h[k] || 0) + 1; } return h; }
  if (typeof module !== 'undefined') { module.exports = { pas, cami, histograma }; return; }

  const arrel = document.getElementById('kaprekar');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const E = { d: 4 }, H = {};
  const fmt = (x, d) => String(x).padStart(d, '0');
  function calcula() {
    const d = E.d, v = $('#kp-n').value.replace(/\D/g, '').slice(0, d), m = $('#kp-msg');
    if (v.length !== d || new Set(v).size === 1) { $('#kp-passos').innerHTML = ''; m.textContent = TX.mal(d); m.className = 'kb-msg'; return; }
    const c = cami(+v, d);
    $('#kp-passos').innerHTML = c.map((s, i) => `<li><span>${i + 1}.</span> ${fmt(s.g, d)} − ${fmt(s.p, d)} = <b>${fmt(s.r, d)}</b></li>`).join('');
    m.textContent = TX.fi(d === 4 ? 6174 : 495, c.length); m.className = 'kb-msg ok';
  }
  function hist() {
    const h = H[E.d] || (H[E.d] = histograma(E.d)), ks = Object.keys(h).map(Number).sort((a, b) => a - b), mx = Math.max(...Object.values(h));
    $('#kp-hist').innerHTML = ks.map(k => `<div class="kp-b"><span>${h[k].toLocaleString(LOC)}</span><i style="height:${Math.max(2, 100 * h[k] / mx)}%"></i><b>${k}</b></div>`).join('');
    $('#kp-hist-t').textContent = TX.hist(E.d);
  }
  arrel.querySelectorAll('button[data-d]').forEach(b => b.addEventListener('click', () => {
    E.d = +b.dataset.d; arrel.querySelectorAll('button[data-d]').forEach(x => { const on = x === b; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); });
    $('#kp-n').maxLength = E.d; $('#kp-n').value = E.d === 4 ? '2026' : '732'; calcula(); hist();
  }));
  $('#kp-n').addEventListener('input', calcula);
  $('#kp-atzar').addEventListener('click', () => { let s; do { s = String(Math.floor(Math.random() * Math.pow(10, E.d))).padStart(E.d, '0'); } while (new Set(s).size === 1); $('#kp-n').value = s; calcula(); });
  arrel.querySelector('button[data-d="4"]').classList.add('on');
  $('#kp-n').value = '2026'; calcula(); hist();
})();
