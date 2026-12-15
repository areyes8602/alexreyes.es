// ─── EL NIM, al racó «Jocs i curiositats» (/docencia/juegos/nim/).
// Hi ha uns quants munts de fitxes; per torns, cada jugador en treu tantes com
// vulgui d'un sol munt. Qui treu l'última guanya. Es juga contra l'ordinador
// (que, en mode difícil, fa servir la suma nim: el XOR dels munts) o entre
// dues persones. Es pot ensenyar la suma nim en binari. L'idioma surt de <html lang>.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const TT = {
    es: { tu: 'Te toca: toca una ficha y te llevas esa y las que tiene a la derecha.', ordi: 'Piensa el ordenador…', j: n => `Turno del jugador ${n}: toca una ficha.`, guanyes: '¡Has ganado! Te has llevado la última.', perds: 'Gana el ordenador: se ha llevado la última.', guanya: n => `¡Gana el jugador ${n}!`, ha: (k, m) => `El ordenador se ha llevado ${k} del montón ${m}.`, munt: 'Montón', suma: 'Suma nim', zero: 'La suma nim es 0: quien mueve ahora pierde si el otro juega bien.', nozero: 'La suma nim no es 0: quien mueve ahora puede ganar dejándola en 0.' },
    ca: { tu: "Et toca: toca una fitxa i t'emportes aquesta i les que té a la dreta.", ordi: "L'ordinador pensa…", j: n => `Torn del jugador ${n}: toca una fitxa.`, guanyes: "Has guanyat! T'has emportat l'última.", perds: "Guanya l'ordinador: s'ha emportat l'última.", guanya: n => `Guanya el jugador ${n}!`, ha: (k, m) => `L'ordinador s'ha emportat ${k} del munt ${m}.`, munt: 'Munt', suma: 'Suma nim', zero: "La suma nim és 0: qui mou ara perd si l'altre juga bé.", nozero: 'La suma nim no és 0: qui mou ara pot guanyar deixant-la a 0.' },
    en: { tu: 'Your turn: tap a counter to take it and everything to its right.', ordi: 'The computer is thinking…', j: n => `Player ${n}'s turn: tap a counter.`, guanyes: 'You win! You took the last one.', perds: 'The computer wins: it took the last one.', guanya: n => `Player ${n} wins!`, ha: (k, m) => `The computer took ${k} from heap ${m}.`, munt: 'Heap', suma: 'Nim sum', zero: 'The nim sum is 0: whoever moves now loses against good play.', nozero: 'The nim sum is not 0: whoever moves now can win by making it 0.' },
  };
  const TX = TT[L] || TT.es;
  const arrel = document.getElementById('nim');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const E = { munts: [], torn: 0, rival: 'dificil', comença: 0, fi: false, avis: '', espera: null, inici: '1357' };
  const INICIS = { '1357': [1, 3, 5, 7], '345': [3, 4, 5], atzar: null };

  function nova() {
    clearTimeout(E.espera);
    E.munts = (INICIS[E.inici] || Array.from({ length: 3 + Math.floor(Math.random() * 2) }, () => 1 + Math.floor(Math.random() * 7))).slice();
    E.torn = E.comença; E.fi = false; E.avis = '';
    pinta();
    if (E.rival !== 'huma' && E.torn === 1) jugaOrdi();
  }
  const xor = ms => ms.reduce((a, b) => a ^ b, 0);
  function treu(m, k) {
    E.munts[m] -= k;
    if (E.munts.every(x => !x)) { E.fi = true; return; }
    E.torn = 1 - E.torn;
  }
  function jugaOrdi() {
    pinta();
    E.espera = setTimeout(() => {
      let m = -1, k = 0;
      const s = xor(E.munts);
      if (E.rival === 'dificil' || (E.rival === 'facil' && Math.random() < 0.4)) {
        if (s) { m = E.munts.findIndex(x => (x ^ s) < x); k = E.munts[m] - (E.munts[m] ^ s); }
      }
      if (m < 0) { const ok = E.munts.map((x, i) => i).filter(i => E.munts[i]); m = ok[Math.floor(Math.random() * ok.length)]; k = 1 + Math.floor(Math.random() * Math.min(E.munts[m], 3)); }
      treu(m, k); E.avis = TX.ha(k, m + 1);
      pinta();
    }, 800);
  }
  function toca(m, j) {
    if (E.fi || (E.rival !== 'huma' && E.torn === 1)) return;
    const k = E.munts[m] - j; if (k <= 0) return;
    treu(m, k); E.avis = '';
    pinta();
    if (!E.fi && E.rival !== 'huma' && E.torn === 1) jugaOrdi();
  }

  function pinta() {
    const bits = Math.max(3, ...E.munts.map(x => x.toString(2).length));
    $('#nm-munts').innerHTML = E.munts.map((x, m) => `<div class="nm-munt"><span class="nm-et">${m + 1}</span><span class="nm-fitxes">` +
      Array.from({ length: x }, (_, j) => `<button type="button" class="nm-f" data-m="${m}" data-j="${j}" aria-label="${TX.munt} ${m + 1}: ${x - j}"></button>`).join('') +
      `</span><span class="nm-num">${x}</span></div>`).join('');
    let msg, ok = false, ko = false;
    if (E.fi) {
      if (E.rival === 'huma') { msg = TX.guanya(E.torn + 1); ok = true; }
      else if (E.torn === 0) { msg = TX.guanyes; ok = true; } else { msg = TX.perds; ko = true; }
    } else if (E.rival === 'huma') msg = TX.j(E.torn + 1);
    else msg = E.torn === 0 ? (E.avis ? E.avis + ' ' : '') + TX.tu : TX.ordi;
    $('#nm-msg').textContent = msg;
    $('#nm-msg').className = 'nm-msg' + (ok ? ' ok' : ko ? ' ko' : '');
    arrel.classList.toggle('nm-espera', E.rival !== 'huma' && E.torn === 1 && !E.fi);
    // La suma nim en binari.
    const fila = (nom, x, cls) => `<tr class="${cls || ''}"><th>${nom}</th><td>${x}</td>${x.toString(2).padStart(bits, '0').split('').map(b => `<td class="b${b}">${b}</td>`).join('')}</tr>`;
    const s = xor(E.munts);
    $('#nm-binari').innerHTML = `<table class="nm-taula"><tbody>${E.munts.map((x, m) => fila(`${TX.munt} ${m + 1}`, x)).join('')}${fila(TX.suma, s, 'suma')}</tbody></table><p class="nm-nota">${E.fi ? '' : s ? TX.nozero : TX.zero}</p>`;
    arrel.querySelectorAll('[data-rival]').forEach(b => { const on = b.dataset.rival === E.rival; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    arrel.querySelectorAll('[data-comenca]').forEach(b => { const on = +b.dataset.comenca === E.comença; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); b.closest('.dn-nivell').hidden = E.rival === 'huma'; });
  }

  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button'); if (!b) return;
    if (b.dataset.m != null) toca(+b.dataset.m, +b.dataset.j);
    else if (b.dataset.rival) { E.rival = b.dataset.rival; nova(); }
    else if (b.dataset.comenca) { E.comença = +b.dataset.comenca; nova(); }
    else if (b.id === 'nm-nova') nova();
  });
  // Passar per sobre d'una fitxa marca les que se n'aniran.
  arrel.addEventListener('pointerover', ev => {
    arrel.querySelectorAll('.nm-f.surt').forEach(x => x.classList.remove('surt'));
    const f = ev.target.closest('.nm-f'); if (!f) return;
    arrel.querySelectorAll(`.nm-f[data-m="${f.dataset.m}"]`).forEach(x => { if (+x.dataset.j >= +f.dataset.j) x.classList.add('surt'); });
  });
  $('#nm-inici').addEventListener('change', ev => { E.inici = ev.target.value; nova(); });
  $('#nm-veure').addEventListener('change', ev => { $('#nm-binari').hidden = !ev.target.checked; });
  nova();
})();
