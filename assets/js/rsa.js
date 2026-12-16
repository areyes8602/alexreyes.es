// ─── RSA AMB NOMBRES PETITS, al racó «Jocs i curiositats» (/docencia/juegos/rsa/).
// Tries dos primers, es construeixen la clau pública (n, e) i la privada d, es xifra un
// missatge lletra a lletra i es veu per què trencar-lo és factoritzar n.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { pub: 'Clave pública', priv: 'Clave privada', fi: 'φ(n) = (p − 1)(q − 1)', xif: 'Cifrado (cada letra, mᵉ mod n)', desx: 'Descifrado (cᵈ mod n)', igual: 'p y q tienen que ser distintos.', fact: (n, p, q, k) => `${n} = ${p} × ${q}. Han hecho falta ${k} divisiones de prueba.`, primer: n => `${n} es primo: no se puede factorizar.`, mal: 'Escribe un número entero entre 4 y 10¹⁵.', massa: 'Con números así, probar divisores es muy rápido. Con primos de 300 cifras, no acabaría ni en millones de años.' },
    ca: { pub: 'Clau pública', priv: 'Clau privada', fi: 'φ(n) = (p − 1)(q − 1)', xif: 'Xifrat (cada lletra, mᵉ mod n)', desx: 'Desxifrat (cᵈ mod n)', igual: 'p i q han de ser diferents.', fact: (n, p, q, k) => `${n} = ${p} × ${q}. Han calgut ${k} divisions de prova.`, primer: n => `${n} és primer: no es pot factoritzar.`, mal: 'Escriu un nombre enter entre 4 i 10¹⁵.', massa: 'Amb nombres així, provar divisors és molt ràpid. Amb primers de 300 xifres, no s\'acabaria ni en milions d\'anys.' },
    en: { pub: 'Public key', priv: 'Private key', fi: 'φ(n) = (p − 1)(q − 1)', xif: 'Encrypted (each letter, mᵉ mod n)', desx: 'Decrypted (cᵈ mod n)', igual: 'p and q must be different.', fact: (n, p, q, k) => `${n} = ${p} × ${q}. It took ${k} trial divisions.`, primer: n => `${n} is prime: it cannot be factorised.`, mal: 'Type a whole number between 4 and 10¹⁵.', massa: 'With numbers this size, trying divisors is very fast. With 300-digit primes it would not finish in millions of years.' },
  };
  const TX = TT[L] || TT.es;
  const ABC = ' ABCDEFGHIJKLMNÑOPQRSTUVWXYZ';
  const mcd = (a, b) => { while (b) [a, b] = [b, a % b]; return a; };
  function inversa(e, m) { let [r0, r1, s0, s1] = [m, e, 0, 1]; while (r1) { const q = Math.floor(r0 / r1); [r0, r1] = [r1, r0 - q * r1]; [s0, s1] = [s1, s0 - q * s1]; } return ((s0 % m) + m) % m; }
  function potmod(b, e, m) { let r = 1n, x = BigInt(b) % BigInt(m), k = BigInt(e); const M = BigInt(m); while (k > 0n) { if (k & 1n) r = r * x % M; x = x * x % M; k >>= 1n; } return Number(r); }
  function claus(p, q) { const n = p * q, fi = (p - 1) * (q - 1); let e = 3; while (mcd(e, fi) !== 1) e += 2; return { n, fi, e, d: inversa(e, fi) }; }
  function factoritza(n) { let k = 0; if (n % 2 === 0) return [2, n / 2, 1]; for (let d = 3; d * d <= n; d += 2) { k++; if (n % d === 0) return [d, n / d, k + 1]; } return [n, 1, k + 1]; }
  const esPrimer = n => { if (n < 2) return false; for (let d = 2; d * d <= n; d++) if (n % d === 0) return false; return true; };
  if (typeof module !== 'undefined') { module.exports = { claus, potmod, factoritza, esPrimer }; return; }

  const arrel = document.getElementById('rsa');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const PR = []; for (let n = 11; n < 1000; n++) if (esPrimer(n)) PR.push(n);
  const nf = x => x.toLocaleString(LOC);
  ['#rs-p', '#rs-q'].forEach((s, i) => { $(s).innerHTML = PR.map(p => `<option value="${p}">${p}</option>`).join(''); $(s).value = i ? 53 : 61; });
  function calcula() {
    const p = +$('#rs-p').value, q = +$('#rs-q').value, m = $('#rs-msg');
    if (p === q) { m.textContent = TX.igual; m.className = 'kb-msg'; $('#rs-dades').innerHTML = ''; $('#rs-xif').textContent = $('#rs-desx').textContent = ''; return; }
    const K = claus(p, q); m.textContent = ''; m.className = 'kb-msg';
    $('#rs-dades').innerHTML = `<div><dt>n = p · q</dt><dd>${K.n}</dd></div><div><dt>${TX.fi}</dt><dd>${K.fi}</dd></div><div><dt>${TX.pub}</dt><dd>(n, e) = (${K.n}, ${K.e})</dd></div><div><dt>${TX.priv}</dt><dd>d = ${K.d} <span>e · d ≡ 1 (mod φ)</span></dd></div>`;
    const txt = $('#rs-txt').value.toUpperCase().normalize('NFC').replace(/\u00D1/g, '\u0001').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/\u0001/g, '\u00D1').split('').filter(c => ABC.includes(c));
    const ms = txt.map(c => ABC.indexOf(c)), cs = ms.map(x => potmod(x, K.e, K.n)), ds = cs.map(c => potmod(c, K.d, K.n));
    $('#rs-num').textContent = ms.join(' ');
    $('#rs-xif').textContent = cs.join(' ');
    $('#rs-desx').textContent = ds.map(x => ABC[x] || '?').join('');
    $('#rs-n').value = K.n;
  }
  function trenca() {
    const n = Number($('#rs-n').value.replace(/\D/g, '')), m = $('#rs-f-msg');
    if (!Number.isSafeInteger(n) || n < 4 || n > 1e15) { m.textContent = TX.mal; m.className = 'kb-msg'; return; }
    const [a, b, k] = factoritza(n);
    m.textContent = (b === 1 ? TX.primer(nf(n)) : TX.fact(nf(n), nf(a), nf(b), nf(k))) + ' ' + TX.massa; m.className = 'kb-msg ok';
  }
  ['#rs-p', '#rs-q'].forEach(s => $(s).addEventListener('change', calcula));
  $('#rs-txt').addEventListener('input', calcula);
  $('#rs-atzar').addEventListener('click', () => { let a, b; do { a = PR[Math.floor(Math.random() * PR.length)]; b = PR[Math.floor(Math.random() * PR.length)]; } while (a === b); $('#rs-p').value = a; $('#rs-q').value = b; calcula(); });
  $('#rs-trenca').addEventListener('click', trenca);
  $('#rs-gran').addEventListener('click', () => { $('#rs-n').value = String(999983 * 999979); trenca(); });
  calcula();
})();
