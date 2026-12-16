// ─── HI HA INFINITS NOMBRES PRIMERS, al racó «Jocs i curiositats» (/docencia/juegos/infinitos-primos/).
// Tres vistes: la demostració d'Euclides pas a pas (multiplica els primers que tens,
// suma'n 1 i en surt un de nou), el garbell d'Eratòstenes animat i l'espiral d'Ulam.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: {
      gran: 'Este número ya es demasiado grande para descomponerlo aquí, pero el argumento sigue valiendo: sus factores primos no están en la lista.',
      llista: 'Primos que tienes', prod: 'Producto + 1', es_primer: n => `${n} es primo y no estaba en la lista.`,
      no_primer: (n, f) => `${n} no es primo: ${f}. Ninguno de sus factores estaba en la lista.`,
      nou: p => `Primo nuevo: ${p}`, fi: 'Por mucho que alargues la lista, siempre sale un primo que no estaba. Por eso no se acaban nunca.',
      tatxat: p => `Tachamos los múltiplos de ${p}.`, acabat: (k, n) => `Listo: quedan ${k} primos hasta ${n}. Basta con tachar hasta √${n}.`, inici: 'Pulsa «Paso» o «Animar» para empezar a tachar.',
      fins: 'Primos hasta', num: 'Números en la espiral', primers: 'Primos', densitat: 'Proporción de primos', aprox: 'Aproximación n / ln n',
    },
    ca: {
      gran: 'Aquest nombre ja és massa gran per descompondre\'l aquí, però l\'argument continua valent: els seus factors primers no són a la llista.',
      llista: 'Primers que tens', prod: 'Producte + 1', es_primer: n => `${n} és primer i no era a la llista.`,
      no_primer: (n, f) => `${n} no és primer: ${f}. Cap dels seus factors no era a la llista.`,
      nou: p => `Primer nou: ${p}`, fi: 'Per molt que allarguis la llista, sempre en surt un primer que no hi era. Per això no s\'acaben mai.',
      tatxat: p => `Ratllem els múltiples de ${p}.`, acabat: (k, n) => `Fet: queden ${k} primers fins a ${n}. N'hi ha prou de ratllar fins a √${n}.`, inici: 'Prem «Pas» o «Anima» per començar a ratllar.',
      fins: 'Primers fins a', num: "Nombres a l'espiral", primers: 'Primers', densitat: 'Proporció de primers', aprox: 'Aproximació n / ln n',
    },
    en: {
      gran: 'This number is now too big to factor here, but the argument still holds: its prime factors are not on the list.',
      llista: 'Primes you have', prod: 'Product + 1', es_primer: n => `${n} is prime and was not on the list.`,
      no_primer: (n, f) => `${n} is not prime: ${f}. None of its factors was on the list.`,
      nou: p => `New prime: ${p}`, fi: 'However long you make the list, a prime that was not on it always appears. That is why they never run out.',
      tatxat: p => `We cross out the multiples of ${p}.`, acabat: (k, n) => `Done: ${k} primes up to ${n} remain. Crossing out up to √${n} is enough.`, inici: 'Press “Step” or “Animate” to start crossing out.',
      fins: 'Primes up to', num: 'Numbers in the spiral', primers: 'Primes', densitat: 'Share of primes', aprox: 'Estimate n / ln n',
    },
  };
  const TX = TT[L] || TT.es;
  const f = (x, d = 0) => x.toLocaleString(LOC, { minimumFractionDigits: d, maximumFractionDigits: d });
  // Factors primers d'un BigInt (per divisió de prova: els productes petits hi caben de sobres).
  function factors(n) {
    const out = []; let m = n;
    for (let p = 2n; p * p <= m; p += (p === 2n ? 1n : 2n)) while (m % p === 0n) { out.push(p); m /= p; }
    if (m > 1n) out.push(m);
    return out;
  }
  function garbell(n) { const c = new Uint8Array(n + 1); c[0] = c[1] = 1; for (let p = 2; p * p <= n; p++) if (!c[p]) for (let k = p * p; k <= n; k += p) c[k] = 1; return c; }
  if (typeof module !== 'undefined') { module.exports = { factors, garbell }; return; }

  const arrel = document.getElementById('primers');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const E = { tab: 'eu', P: [2n, 3n, 5n], n: 100, cr: null, crP: 1, juga: null, mida: 151 };

  // ── Euclides
  function pintaEu() {
    $('#pm-llista').textContent = E.P.map(String).join(' · ');
    const N = E.P.reduce((a, b) => a * b, 1n) + 1n;
    if (N > 10n ** 12n) { $('#pm-prod').textContent = `${E.P.map(String).join(' · ')} + 1 = ${N.toLocaleString(LOC)}`; $('#pm-eu-msg').textContent = TX.gran; $('#pm-afegeix').disabled = true; $('#pm-fi').textContent = TX.fi; return; }
    $('#pm-afegeix').disabled = false;
    const F = factors(N);
    $('#pm-prod').textContent = `${E.P.map(String).join(' · ')} + 1 = ${N.toLocaleString(LOC)}`;
    const msg = F.length === 1 ? TX.es_primer(N.toLocaleString(LOC)) : TX.no_primer(N.toLocaleString(LOC), F.map(x => x.toLocaleString(LOC)).join(' · '));
    $('#pm-eu-msg').textContent = msg;
    const nou = F.reduce((a, b) => a < b ? a : b);
    const b = $('#pm-afegeix'); b.textContent = TX.nou(nou.toLocaleString(LOC)); b.dataset.p = String(nou);
    $('#pm-fi').textContent = E.P.length > 3 ? TX.fi : '';
  }
  $('#pm-afegeix').addEventListener('click', ev => { const p = BigInt(ev.currentTarget.dataset.p); { E.P.push(p); E.P.sort((a, b) => (a < b ? -1 : 1)); } pintaEu(); });
  $('#pm-reinicia').addEventListener('click', () => { E.P = [2n]; pintaEu(); });

  // ── Garbell
  const COLS = ['#e76f51', '#2a9d8f', '#e9c46a', '#8ecae6', '#b392ac', '#f4a261', '#90be6d', '#577590'];
  function nouGarbell() {
    if (E.juga) { clearInterval(E.juga); E.juga = null; }
    E.cr = new Int16Array(E.n + 1).fill(-1); E.cr[1] = -2; E.crP = 1; E.fet = false;
    const g = $('#pm-graella'); g.style.setProperty('--cols', E.n <= 100 ? 10 : 20);
    g.innerHTML = Array.from({ length: E.n }, (_, i) => `<span data-k="${i + 1}">${i + 1}</span>`).join('');
    $('#pm-cr-msg').textContent = TX.inici; pintaGarbell();
  }
  function pas() {
    let p = E.crP + 1; while (p <= E.n && E.cr[p] !== -1) p++;
    if (p * p > E.n) { E.fet = true; pintaGarbell(); return false; }
    E.crP = p; E.cr[p] = -3; const c = (E.colors = E.colors || {}); c[p] = COLS[Object.keys(c).length % COLS.length];
    for (let k = p * p; k <= E.n; k += p) if (E.cr[k] === -1) E.cr[k] = p;
    $('#pm-cr-msg').textContent = TX.tatxat(p); pintaGarbell(); return true;
  }
  function pintaGarbell() {
    const g = $('#pm-graella'), c = E.colors || {};
    let k = 0;
    for (const s of g.children) {
      const i = +s.dataset.k, v = E.cr[i];
      s.className = v === -2 ? 'u' : v === -3 || (E.fet && v === -1) ? 'p' : v > 0 ? 'x' : '';
      s.style.setProperty('--c', v > 0 ? c[v] : v === -3 ? c[i] : '');
      if (v === -3 || (E.fet && v === -1)) k++;
    }
    if (E.fet) $('#pm-cr-msg').textContent = TX.acabat(k, E.n);
  }
  arrel.querySelectorAll('[data-n]').forEach(b => b.addEventListener('click', () => { E.n = +b.dataset.n; E.colors = {}; marca(); nouGarbell(); }));
  $('#pm-pas').addEventListener('click', () => { if (E.fet) nouGarbell(); else pas(); });
  $('#pm-juga').addEventListener('click', () => { if (E.juga) return; if (E.fet) { E.colors = {}; nouGarbell(); } E.juga = setInterval(() => { if (!pas()) { clearInterval(E.juga); E.juga = null; } }, 900); });

  // ── Espiral d'Ulam
  const cv = $('#pm-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 900;
  function pintaUlam() {
    const m = E.mida, N = m * m, eu0 = $('#pm-euler').checked, n0 = eu0 ? 41 : 1, cr = garbell(N + n0), dk = document.documentElement.dataset.theme === 'dark', eu = $('#pm-euler').checked;
    $('#pm-mida-val').textContent = `${m} × ${m}`;
    cx.fillStyle = dk ? '#111' : '#fff'; cx.fillRect(0, 0, CW, CH);
    const s = CW / m; let x = Math.floor(m / 2), y = Math.floor(m / 2), dx = 1, dy = 0, tram = 1, fets = 0, gir = 0, primers = 0;
    const euler = new Set(); if (eu) for (let k = 0; k * k + k + 41 < N + n0; k++) euler.add(k * k + k + 41);
    for (let n = n0; n < n0 + N; n++) {
      if (!cr[n]) { primers++; cx.fillStyle = euler.has(n) ? '#e76f51' : dk ? '#7dd3c0' : '#0f5132'; const r = Math.max(1, s * (euler.has(n) ? 0.95 : 0.8)); cx.fillRect(x * s + (s - r) / 2, y * s + (s - r) / 2, r, r); }
      x += dx; y += dy; if (++fets === tram) { fets = 0; [dx, dy] = [dy, -dx]; if (++gir % 2 === 0) tram++; }
    }
    // Amb el polinomi d'Euler l'espiral comença a 41: així els valors de k² + k + 41 cauen en una diagonal.
    $('#pm-dades').innerHTML = `<div><dt>${TX.num}</dt><dd>${f(N)}</dd></div><div><dt>${TX.primers}</dt><dd>${f(primers)}</dd></div><div><dt>${TX.densitat}</dt><dd>${f(100 * primers / N, 1)} %</dd></div><div><dt>${TX.aprox}</dt><dd>${f(N / Math.log(N))}</dd></div>`;
  }
  $('#pm-mida').addEventListener('input', () => { E.mida = +$('#pm-mida').value | 1; pintaUlam(); });
  $('#pm-euler').addEventListener('change', pintaUlam);

  function marca() {
    arrel.dataset.tab = E.tab;
    arrel.querySelectorAll('[data-tab]').forEach(b => { if (b === arrel) return; const on = b.dataset.tab === E.tab; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    arrel.querySelectorAll('[data-n]').forEach(b => { const on = +b.dataset.n === E.n; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
  }
  arrel.querySelectorAll('button[data-tab]').forEach(b => b.addEventListener('click', () => { E.tab = b.dataset.tab; marca(); if (E.tab === 'ul') pintaUlam(); }));
  new MutationObserver(() => { if (E.tab === 'ul') pintaUlam(); }).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  marca(); pintaEu(); nouGarbell(); pintaUlam();
})();
