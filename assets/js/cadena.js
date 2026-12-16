// ─── LA CADENA, al racó «Jocs i curiositats» (/docencia/juegos/cadena/).
// Surt un nombre i, d'un en un, una ristra d'operacions («+ 7», «× 3», «la
// meitat»…) que s'han d'anar fent de cap. En acabar, s'escriu el resultat (o
// es mostra, si es juga tota la classe alhora) i es veuen tots els passos.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const TT = {
    es: { comenca: 'Empezamos con', meitat: 'la mitad', doble: 'el doble', triple: 'el triple', quadrat: 'al cuadrado', resultat: '¿Cuánto da?', be: '¡Exacto!', mal: r => `No: daba ${r}.`, llest: 'Prepárate…', fi: 'Escribe el resultado o muéstralo.' },
    ca: { comenca: 'Comencem amb', meitat: 'la meitat', doble: 'el doble', triple: 'el triple', quadrat: 'al quadrat', resultat: 'Quant dona?', be: 'Exacte!', mal: r => `No: donava ${r}.`, llest: 'Prepara\'t…', fi: "Escriu el resultat o mostra'l." },
    en: { comenca: 'We start with', meitat: 'half', doble: 'double', triple: 'treble', quadrat: 'squared', resultat: 'What do you get?', be: 'Exactly right!', mal: r => `No: it was ${r}.`, llest: 'Get ready…', fi: 'Type the result or show it.' },
  };
  const TX = TT[L] || TT.es;
  const arrel = document.getElementById('cadena');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const a = (m, n) => m + Math.floor(Math.random() * (n - m + 1));

  // Les operacions possibles des d'un valor v, segons el nivell. Sempre naturals i fins a 200.
  function opcions(v, nivell) {
    const o = [];
    for (let k = 2; k <= 9; k++) { if (v + k <= 200) o.push([`+ ${k}`, v + k]); if (v - k >= 0) o.push([`− ${k}`, v - k]); }
    if (nivell === 'facil') return o;
    for (let k = 2; k <= 5; k++) { if (v * k <= 200 && v) o.push([`× ${k}`, v * k]); if (v % k === 0 && v) o.push([`÷ ${k}`, v / k]); }
    if (v % 2 === 0 && v) o.push([TX.meitat, v / 2]);
    if (v * 2 <= 200) o.push([TX.doble, v * 2]);
    if (nivell === 'dificil') {
      if (v * 3 <= 200) o.push([TX.triple, v * 3]);
      if (v <= 14 && v > 1) o.push([TX.quadrat, v * v]);
      for (let k = 11; k <= 25; k++) { if (v + k <= 200) o.push([`+ ${k}`, v + k]); if (v - k >= 0) o.push([`− ${k}`, v - k]); }
      if (v % 10 === 0 && v) o.push([`÷ 10`, v / 10]);
    }
    return o;
  }
  const E = { nivell: 'normal', llarg: 8, ritme: 2.5, inici: 0, passos: [], i: -1, fase: 'inici', t: null, resposta: '' };

  function genera() {
    E.inici = a(2, 20); E.passos = [];
    let v = E.inici;
    for (let k = 0; k < E.llarg; k++) { const o = opcions(v, E.nivell); const p = o[Math.floor(Math.random() * o.length)]; E.passos.push(p); v = p[1]; }
  }
  function juga() {
    clearTimeout(E.t); genera(); E.i = -2; E.fase = 'joc'; E.resposta = ''; $('#cd-entrada').value = '';
    (function pas() {
      E.i++; pinta();
      if (E.i < E.passos.length) E.t = setTimeout(pas, (E.i === -1 ? 1.2 : E.ritme) * 1000);
      else { E.fase = 'resposta'; pinta(); $('#cd-entrada').focus({ preventScroll: true }); }
    })();
  }
  function mostra(prova) {
    E.fase = 'fi';
    const r = E.passos[E.passos.length - 1][1];
    E.resposta = prova == null ? '' : +prova === r ? TX.be : TX.mal(r);
    E.encert = prova != null && +prova === r;
    pinta();
  }

  function pinta() {
    arrel.dataset.fase = E.fase;
    const gran = $('#cd-gran');
    if (E.fase === 'joc') {
      gran.classList.remove('cd-entra'); void gran.offsetWidth; gran.classList.add('cd-entra');
      gran.innerHTML = E.i === -2 ? `<small>${TX.llest}</small>` : '';
      if (E.i === -1) gran.innerHTML = `<small>${TX.comenca}</small> ${E.inici}`;
      else if (E.i >= 0 && E.i < E.passos.length) gran.innerHTML = E.passos[E.i][0];
    } else if (E.fase === 'resposta') gran.innerHTML = `<small>${TX.resultat}</small>`;
    else if (E.fase === 'fi') gran.innerHTML = `<strong>${E.passos[E.passos.length - 1][1]}</strong>`;
    $('#cd-comptador').textContent = E.fase === 'joc' && E.i >= 0 ? `${Math.min(E.i + 1, E.passos.length)} / ${E.passos.length}` : '';
    $('#cd-msg').textContent = E.fase === 'fi' ? E.resposta : E.fase === 'resposta' ? TX.fi : '';
    $('#cd-msg').className = 'kb-msg' + (E.fase === 'fi' && E.resposta ? E.encert ? ' ok' : ' ko' : '');
    $('#cd-passos').innerHTML = E.fase !== 'fi' ? '' : `<li>${E.inici}</li>` + E.passos.map(p => `<li><span>${p[0]}</span> → <strong>${p[1]}</strong></li>`).join('');
    $('#cd-llarg-val').textContent = E.llarg;
    $('#cd-ritme-val').textContent = E.ritme.toLocaleString(L === 'en' ? 'en-US' : L) + ' s';
    arrel.querySelectorAll('[data-nivell]').forEach(b => { const on = b.dataset.nivell === E.nivell; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
  }
  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button'); if (!b) return;
    if (b.dataset.nivell) { E.nivell = b.dataset.nivell; pinta(); }
    else if (b.id === 'cd-juga') juga();
    else if (b.id === 'cd-comprova') { const v = $('#cd-entrada').value.trim(); if (v !== '') mostra(v); }
    else if (b.id === 'cd-mostra') mostra(null);
  });
  $('#cd-entrada').addEventListener('keydown', ev => { if (ev.key === 'Enter') { const v = ev.target.value.trim(); if (v !== '' && E.fase === 'resposta') mostra(v); } });
  $('#cd-llarg').addEventListener('input', ev => { E.llarg = +ev.target.value; pinta(); });
  $('#cd-ritme').addEventListener('input', ev => { E.ritme = +ev.target.value; pinta(); });
  E.llarg = +$('#cd-llarg').value; E.ritme = +$('#cd-ritme').value;
  pinta();
})();
