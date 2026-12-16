// ─── CRIPTOGRAFIA: el xifratge de Cèsar i l'anàlisi de freqüències, al racó «Jocs i
// curiositats» (/docencia/juegos/criptografia/). Dues parts: xifrar i desxifrar un
// text amb un desplaçament, i trencar un missatge secret comparant les
// freqüències de les seves lletres amb les de l'idioma.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const AB = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';
  // Freqüències aproximades (%) de cada lletra, sense accents (taules habituals).
  const FREQ = {
    es: [12.5, 1.4, 4.7, 5.9, 13.7, 0.7, 1.0, 0.7, 6.3, 0.4, 0.0, 5.0, 3.2, 7.0, 8.7, 2.5, 0.9, 6.9, 8.0, 4.6, 3.9, 0.9, 0.0, 0.2, 0.9, 0.5],
    ca: [12.8, 1.5, 3.9, 4.3, 13.2, 0.9, 1.2, 0.8, 7.1, 0.3, 0.0, 6.0, 3.2, 6.9, 5.4, 2.6, 1.0, 6.4, 7.5, 6.8, 4.1, 1.3, 0.0, 0.4, 0.2, 0.1],
    en: [8.2, 1.5, 2.8, 4.3, 12.7, 2.2, 2.0, 6.1, 7.0, 0.2, 0.8, 4.0, 2.4, 6.7, 7.5, 1.9, 0.1, 6.0, 6.3, 9.1, 2.8, 1.0, 2.4, 0.2, 2.0, 0.1],
  }[L] || null;
  // Missatges per desxifrar: frases pròpies. Els accents es perden en xifrar.
  const MISS = {
    es: ['Julio César escondía sus mensajes desplazando cada letra tres posiciones en el alfabeto. Parece seguro, pero solo hay veintiséis claves posibles.',
      'Las letras más frecuentes del castellano son la e y la a. Si en un mensaje cifrado una letra aparece muchísimas veces, seguramente es una de las dos.',
      'En la Segunda Guerra Mundial, un equipo de matemáticos rompió el código de la máquina Enigma y acortó la guerra.'],
    ca: ["Juli Cèsar amagava els seus missatges desplaçant cada lletra tres posicions a l'alfabet. Sembla segur, però només hi ha vint-i-sis claus possibles.",
      'Les lletres més freqüents del català són la e i la a. Si en un missatge xifrat una lletra hi surt moltíssimes vegades, segurament és una de les dues.',
      "A la Segona Guerra Mundial, un equip de matemàtics va trencar el codi de la màquina Enigma i va escurçar la guerra."],
    en: ['Julius Caesar hid his messages by shifting every letter three places along the alphabet. It looks safe, but there are only twenty-six possible keys.',
      'The most common letters in English are e and t. If one letter turns up again and again in a coded message, it is probably one of them.',
      'In the Second World War a team of mathematicians broke the code of the Enigma machine and shortened the war.'],
  }[L];
  const TT = {
    es: { ok: '¡Descifrado! Ahora el texto se lee.', clau: k => `Clave: ${k}`, ajuda: 'La clave con las barras más parecidas al idioma es', idioma: 'Castellano', missatge: 'Mensaje' },
    ca: { ok: 'Desxifrat! Ara el text es llegeix.', clau: k => `Clau: ${k}`, ajuda: "La clau amb les barres més semblants a l'idioma és", idioma: 'Català', missatge: 'Missatge' },
    en: { ok: 'Cracked! Now the text can be read.', clau: k => `Key: ${k}`, ajuda: 'The key whose bars best match the language is', idioma: 'English', missatge: 'Message' },
  };
  const TX = TT[L] || TT.es;
  const net = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '');
  const cesar = (s, k) => net(s).replace(/[a-z]/gi, c => { const M = c === c.toUpperCase(), i = (AB.indexOf(c.toUpperCase()) + k + 26) % 26; return M ? AB[i] : AB[i].toLowerCase(); });
  const compta = s => { const f = new Array(26).fill(0); for (const c of net(s).toUpperCase()) { const i = AB.indexOf(c); if (i >= 0) f[i]++; } const t = f.reduce((a, b) => a + b, 0) || 1; return f.map(x => 100 * x / t); };
  // La clau que fa que les freqüències s'assemblin més a les de l'idioma (χ²).
  const millor = s => { const f = compta(s); let m = 1e18, kk = 0; for (let k = 0; k < 26; k++) { let x = 0; for (let i = 0; i < 26; i++) { const e = FREQ[i] + 0.1; x += (f[(i + k) % 26] - e) ** 2 / e; } if (x < m) { m = x; kk = k; } } return kk; };
  if (typeof module !== 'undefined') { module.exports = { cesar, compta, millor }; return; }

  const arrel = document.getElementById('cripto');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const E = { k: 3, secret: '', clau: 0, prova: 0, idx: -1 };

  function xifra() {
    const k = E.k, t = $('#cp-text').value;
    $('#cp-k-val').textContent = k;
    $('#cp-sortida').textContent = cesar(t, $('#cp-mode').value === 'des' ? -k : k);
    $('#cp-abc').innerHTML = [...AB].map((c, i) => `<span><b>${c}</b>${AB[(i + k) % 26]}</span>`).join('');
  }
  function nou() {
    E.idx = (E.idx + 1) % MISS.length;
    E.clau = 3 + Math.floor(Math.random() * 21);
    E.secret = cesar(MISS[E.idx], E.clau); E.prova = 0; $('#cp-prova').value = 0; $('#cp-ajuda').textContent = '';
    repta();
  }
  function barres(el, f, color) {
    const mx = Math.max(...f, 14);
    el.innerHTML = f.map((v, i) => `<span class="cp-b" title="${AB[i]} ${v.toFixed(1)} %"><i style="height:${(v / mx * 100).toFixed(1)}%;background:${color}"></i><small>${AB[i]}</small></span>`).join('');
  }
  function repta() {
    const k = E.prova, prova = cesar(E.secret, -k);
    $('#cp-prova-val').textContent = TX.clau(k);
    $('#cp-secret').textContent = prova;
    const ok = k === E.clau;
    $('#cp-msg').textContent = ok ? TX.ok : '';
    $('#cp-msg').className = 'kb-msg' + (ok ? ' ok' : '');
    $('#cp-secret').classList.toggle('ok', ok);
    barres($('#cp-f-msg'), compta(prova), 'var(--accent-ink)');
    barres($('#cp-f-idi'), FREQ, 'var(--text-faint)');
  }
  $('#cp-k').addEventListener('input', ev => { E.k = +ev.target.value; xifra(); });
  $('#cp-text').addEventListener('input', xifra);
  $('#cp-mode').addEventListener('change', xifra);
  $('#cp-prova').addEventListener('input', ev => { E.prova = +ev.target.value; repta(); });
  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button'); if (!b) return;
    if (b.id === 'cp-nou') nou();
    else if (b.id === 'cp-auto') { const k = millor(E.secret); $('#cp-ajuda').textContent = `${TX.ajuda} ${k}.`; E.prova = k; $('#cp-prova').value = k; repta(); }
  });
  xifra(); nou();
})();
