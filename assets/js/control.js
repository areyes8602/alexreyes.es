// ─── DÍGITS DE CONTROL, al racó «Jocs i curiositats» (/docencia/juegos/digitos-control/).
// La lletra del DNI (mòdul 23), l'últim dígit de l'ISBN (pesos 1 i 3, mòdul 10) i els dos
// de l'IBAN (mòdul 97). Es pot espatllar una xifra o girar-ne dues i veure si es detecta.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const TT = {
    es: { ok: 'Es correcto: el dígito de control cuadra.', ko: 'No cuadra: hay un error en el número.', dniF: n => `${n} : 23 da de resto`, lletra: 'que corresponde a la letra', isbnF: 'Suma con pesos 1, 3, 1, 3…', isbnC: 'Dígito de control', ibanF: 'Se mueve «ES» y los dos dígitos al final, E = 14 y S = 28, y se divide entre 97', resta: 'Resto', mal: { dni: 'Escribe los 8 números del DNI (y la letra, si quieres comprobarla).', isbn: 'Escribe los 13 dígitos de un ISBN.', iban: 'Escribe un IBAN español: ES y 22 dígitos.' }, nou: 'Nuevo número de ejemplo (inventado)', canvi: c => `Se ha cambiado una cifra (posición ${c}).`, gir: (c, ok) => `Se han intercambiado las cifras ${c} y ${c + 1}.` + (ok ? ' ¡Y no se detecta! Pasa cuando las dos cifras se diferencian en 5.' : '') },
    ca: { ok: 'És correcte: el dígit de control quadra.', ko: 'No quadra: hi ha un error al número.', dniF: n => `${n} : 23 dona de residu`, lletra: 'que correspon a la lletra', isbnF: 'Suma amb pesos 1, 3, 1, 3…', isbnC: 'Dígit de control', ibanF: 'Es passen «ES» i els dos dígits al final, E = 14 i S = 28, i es divideix entre 97', resta: 'Residu', mal: { dni: 'Escriu els 8 números del DNI (i la lletra, si la vols comprovar).', isbn: 'Escriu els 13 dígits d\'un ISBN.', iban: 'Escriu un IBAN espanyol: ES i 22 dígits.' }, nou: 'Número d\'exemple nou (inventat)', canvi: c => `S'ha canviat una xifra (posició ${c}).`, gir: (c, ok) => `S'han intercanviat les xifres ${c} i ${c + 1}.` + (ok ? ' I no es detecta! Passa quan les dues xifres es diferencien en 5.' : '') },
    en: { ok: 'It is correct: the check digit matches.', ko: 'It does not match: the number has an error.', dniF: n => `${n} ÷ 23 leaves a remainder of`, lletra: 'which gives the letter', isbnF: 'Sum with weights 1, 3, 1, 3…', isbnC: 'Check digit', ibanF: '“ES” and the two check digits move to the end, E = 14 and S = 28, and it is divided by 97', resta: 'Remainder', mal: { dni: 'Type the 8 digits of a Spanish ID (and the letter, if you want to check it).', isbn: 'Type the 13 digits of an ISBN.', iban: 'Type a Spanish IBAN: ES and 22 digits.' }, nou: 'New example number (made up)', canvi: c => `One digit was changed (position ${c}).`, gir: (c, ok) => `Digits ${c} and ${c + 1} were swapped.` + (ok ? ' And it goes unnoticed! That happens when the two digits differ by 5.' : '') },
  };
  const TX = TT[L] || TT.es;
  const LLETRES = 'TRWAGMYFPDXBNJZSQVHLCKE';
  const lletraDNI = n => LLETRES[n % 23];
  const sumaISBN = d => d.slice(0, 12).split('').reduce((s, c, i) => s + (+c) * (i % 2 ? 3 : 1), 0);
  const controlISBN = d => (10 - sumaISBN(d) % 10) % 10;
  const okISBN = d => /^\d{13}$/.test(d) && controlISBN(d) === +d[12];
  // IBAN: es mouen les 4 primeres posicions al final i les lletres passen a nombres.
  const ibanNum = s => (s.slice(4) + s.slice(0, 4)).split('').map(c => /\d/.test(c) ? c : String(c.charCodeAt(0) - 55)).join('');
  const restaIBAN = s => Number(BigInt(ibanNum(s)) % 97n);
  const controlIBAN = compte => String(98 - restaIBAN('ES00' + compte)).padStart(2, '0');
  if (typeof module !== 'undefined') { module.exports = { lletraDNI, controlISBN, okISBN, restaIBAN, controlIBAN }; return; }

  const arrel = document.getElementById('control');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const E = { tab: 'dni' };
  const nets = s => s.toUpperCase().replace(/[\s.-]/g, '');
  const xifres = n => Array.from({ length: n }, () => Math.floor(Math.random() * 10)).join('');
  function exemple() {
    if (E.tab === 'dni') { const n = String(10000000 + Math.floor(Math.random() * 89999999)); return n + lletraDNI(+n); }
    if (E.tab === 'isbn') { const d = '978' + xifres(9); return d + controlISBN(d); }
    const c = xifres(20); return 'ES' + controlIBAN(c) + c;
  }
  function comprova() {
    const v = nets($('#dc-in').value), m = $('#dc-msg'), pas = $('#dc-passos');
    let ok = null, h = '';
    if (E.tab === 'dni' && /^\d{8}[A-Z]?$/.test(v)) {
      const n = +v.slice(0, 8), r = n % 23; h = `<li>${TX.dniF(v.slice(0, 8))} <b>${r}</b>, ${TX.lletra} <b>${LLETRES[r]}</b></li>`;
      $('#dc-taula').innerHTML = LLETRES.split('').map((c, i) => `<span class="${i === r ? 'on' : ''}"><small>${i}</small>${c}</span>`).join('');
      ok = v.length === 9 ? v[8] === LLETRES[r] : null;
    } else if (E.tab === 'isbn' && /^\d{13}$/.test(v)) {
      const s = sumaISBN(v), c = controlISBN(v);
      h = `<li>${TX.isbnF} = <b>${s}</b></li><li>${TX.isbnC}: (10 − ${s % 10}) mod 10 = <b>${c}</b></li>`; ok = c === +v[12];
    } else if (E.tab === 'iban' && /^ES\d{22}$/.test(v)) {
      const r = restaIBAN(v); h = `<li>${TX.ibanF}</li><li><code>${ibanNum(v)}</code></li><li>${TX.resta}: <b>${r}</b> (${r === 1 ? '= 1' : '≠ 1'})</li>`; ok = r === 1;
    }
    pas.innerHTML = h;
    if (!h) { m.textContent = TX.mal[E.tab]; m.className = 'kb-msg'; return; }
    m.textContent = ok === null ? '' : ok ? TX.ok : TX.ko; m.className = 'kb-msg' + (ok ? ' ok' : '');
    return ok;
  }
  function espatlla(gira) {
    let v = nets($('#dc-in').value); if (comprova() !== true) v = exemple();
    const ini = E.tab === 'iban' ? 2 : 0, fi = E.tab === 'dni' ? 8 : v.length;
    const a = v.split(''); let i, extra = '';
    if (gira) { do { i = ini + Math.floor(Math.random() * (fi - ini - 1)); } while (a[i] === a[i + 1]); [a[i], a[i + 1]] = [a[i + 1], a[i]]; }
    else { i = ini + Math.floor(Math.random() * (fi - ini)); let d; do { d = String(Math.floor(Math.random() * 10)); } while (d === a[i]); a[i] = d; }
    $('#dc-in').value = a.join(''); const ok = comprova();
    $('#dc-msg').textContent = (gira ? TX.gir(i + 1, ok) : TX.canvi(i + 1)) + ' ' + (ok ? TX.ok : TX.ko);
  }
  function pinta() {
    arrel.dataset.tab = E.tab; arrel.querySelectorAll('button[data-tab]').forEach(b => { const on = b.dataset.tab === E.tab; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    $('#dc-in').value = E.tab === 'dni' ? '12345678Z' : exemple(); comprova();
  }
  arrel.querySelectorAll('button[data-tab]').forEach(b => b.addEventListener('click', () => { E.tab = b.dataset.tab; pinta(); }));
  $('#dc-in').addEventListener('input', comprova);
  $('#dc-nou').addEventListener('click', () => { $('#dc-in').value = exemple(); comprova(); });
  $('#dc-canvi').addEventListener('click', () => espatlla(false));
  $('#dc-gira').addEventListener('click', () => espatlla(true));
  pinta();
})();
