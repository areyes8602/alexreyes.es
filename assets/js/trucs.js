// ─── TRUCS DE XIFRES, al racó «Jocs i curiositats» (/docencia/juegos/trucos-cifras/).
// El 1089 (girar i restar, girar i sumar), les cartes binàries que endevinen un nombre
// i el 142857, que es fa voltes quan es multiplica.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { mal: 'Escribe un número de tres cifras en el que la primera y la última se diferencien en 2 o más.', gira: 'Le das la vuelta', resta: 'Restas el pequeño del grande', gira2: 'Le das la vuelta al resultado', suma: 'Y los sumas', fi: 'Siempre sale 1089.', tria: 'Piensa un número del 1 al 63. Toca las cartas en las que aparece.', endev: n => n ? `Tu número es el ${n}.` : 'Toca al menos una carta.', revela: 'Adivinar', torna: 'Otra vez', rota: (k, v) => `142857 × ${k} = ${v}: las mismas cifras, en el mismo orden circular.`, set: '142857 × 7 = 999999: aquí se acaba el truco, porque 142857 es el periodo de 1/7 = 0,142857142857…' },
    ca: { mal: 'Escriu un nombre de tres xifres en què la primera i l\'última es diferenciïn en 2 o més.', gira: 'Li dones la volta', resta: 'Restes el petit del gran', gira2: 'Li dones la volta al resultat', suma: 'I els sumes', fi: 'Sempre surt 1089.', tria: 'Pensa un nombre de l\'1 al 63. Toca les cartes on apareix.', endev: n => n ? `El teu nombre és el ${n}.` : 'Toca almenys una carta.', revela: 'Endevina', torna: 'Una altra vegada', rota: (k, v) => `142857 × ${k} = ${v}: les mateixes xifres, en el mateix ordre circular.`, set: '142857 × 7 = 999999: aquí s\'acaba el truc, perquè 142857 és el període d\'1/7 = 0,142857142857…' },
    en: { mal: 'Type a three-digit number whose first and last digits differ by 2 or more.', gira: 'Reverse it', resta: 'Subtract the smaller from the larger', gira2: 'Reverse the result', suma: 'And add them', fi: 'It always comes out as 1089.', tria: 'Think of a number from 1 to 63. Tap the cards it appears on.', endev: n => n ? `Your number is ${n}.` : 'Tap at least one card.', revela: 'Guess', torna: 'Again', rota: (k, v) => `142857 × ${k} = ${v}: the same digits, in the same circular order.`, set: '142857 × 7 = 999999: here the trick ends, because 142857 is the repeating block of 1/7 = 0.142857142857…' },
  };
  const TX = TT[L] || TT.es;
  const gira = n => +String(n).padStart(3, '0').split('').reverse().join('');
  function t1089(n) { const g = gira(n), r = Math.abs(n - g), r2 = gira(r); return { g, r, r2, s: r + r2 }; }
  // Carta k: els nombres de l'1 al 63 amb el bit k encès.
  const carta = k => Array.from({ length: 63 }, (_, i) => i + 1).filter(n => n >> k & 1);
  if (typeof module !== 'undefined') { module.exports = { t1089, carta }; return; }

  const arrel = document.getElementById('trucs');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const E = { tab: 'mil', triades: new Set() };
  function mil() {
    const v = $('#tr-n').value.replace(/\D/g, '').slice(0, 3), m = $('#tr-msg');
    const ok = v.length === 3 && Math.abs(+v[0] - +v[2]) >= 2;
    if (!ok) { $('#tr-passos').innerHTML = ''; m.textContent = TX.mal; m.className = 'kb-msg'; return; }
    const n = +v, t = t1089(n), p = x => String(x).padStart(3, '0');
    $('#tr-passos').innerHTML = `<li><span>1.</span> ${TX.gira}: ${p(n)} → ${p(t.g)}</li><li><span>2.</span> ${TX.resta}: ${Math.max(n, t.g)} − ${p(Math.min(n, t.g))} = <b>${p(t.r)}</b></li><li><span>3.</span> ${TX.gira2}: ${p(t.r)} → ${p(t.r2)}</li><li><span>4.</span> ${TX.suma}: ${p(t.r)} + ${p(t.r2)} = <b>${t.s}</b></li>`;
    m.textContent = TX.fi; m.className = 'kb-msg ok';
  }
  function cartes() {
    const el = $('#tr-cartes'); el.innerHTML = '';
    for (let k = 0; k < 6; k++) {
      const b = document.createElement('button'); b.type = 'button'; b.className = 'tr-carta' + (E.triades.has(k) ? ' on' : '');
      b.innerHTML = carta(k).map(n => `<span>${n}</span>`).join('');
      b.addEventListener('click', () => { E.triades.has(k) ? E.triades.delete(k) : E.triades.add(k); $('#tr-msg').textContent = TX.tria; $('#tr-msg').className = 'kb-msg'; cartes(); });
      el.appendChild(b);
    }
  }
  function rota() {
    const k = +$('#tr-k').value, v = 142857 * k;
    $('#tr-k-val').textContent = k;
    $('#tr-cicle').innerHTML = String(v).split('').map(c => `<span>${c}</span>`).join('');
    const m = $('#tr-msg'); m.textContent = k === 7 ? TX.set : TX.rota(k, v.toLocaleString(LOC)); m.className = 'kb-msg ok';
  }
  function pinta() {
    arrel.dataset.tab = E.tab; arrel.querySelectorAll('button[data-tab]').forEach(b => { const on = b.dataset.tab === E.tab; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    if (E.tab === 'mil') mil(); else if (E.tab === 'car') { cartes(); $('#tr-msg').textContent = TX.tria; $('#tr-msg').className = 'kb-msg'; } else rota();
  }
  arrel.querySelectorAll('button[data-tab]').forEach(b => b.addEventListener('click', () => { E.tab = b.dataset.tab; pinta(); }));
  $('#tr-n').addEventListener('input', mil);
  $('#tr-revela').addEventListener('click', () => { const n = [...E.triades].reduce((s, k) => s + (1 << k), 0); const m = $('#tr-msg'); m.textContent = TX.endev(n); m.className = 'kb-msg' + (n ? ' ok' : ''); });
  $('#tr-torna').addEventListener('click', () => { E.triades.clear(); pinta(); });
  $('#tr-k').addEventListener('input', rota);
  $('#tr-n').value = '742'; pinta();
})();
