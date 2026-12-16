// ─── EL DILEMA DEL PRESONER, al racó «Jocs i curiositats» (/docencia/juegos/dilema-prisionero/).
// Tres parts: jugar unes rondes contra una estratègia amagada, un torneig de
// totes contra totes (com el d'Axelrod, 1980) i una evolució on les estratègies
// que treuen més punts es fan més abundants.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  // Punts: tots dos cooperen 3 i 3; tots dos trair 1 i 1; qui trau quan l'altre coopera 5 i 0.
  const PUNTS = { CC: [3, 3], CD: [0, 5], DC: [5, 0], DD: [1, 1] };
  const NOMS = {
    es: { coop: 'Siempre coopera', trai: 'Siempre traiciona', tft: 'Toma y daca', gtft: 'Toma y daca generoso', grim: 'Rencoroso', pavlov: 'Pavlov', atzar: 'Al azar', stft: 'Toma y daca desconfiado' },
    ca: { coop: 'Sempre coopera', trai: 'Sempre traeix', tft: 'Tal faràs, tal trobaràs', gtft: 'Tal faràs generós', grim: 'Rancuniós', pavlov: 'Pàvlov', atzar: "A l'atzar", stft: 'Tal faràs desconfiat' },
    en: { coop: 'Always cooperate', trai: 'Always defect', tft: 'Tit for tat', gtft: 'Generous tit for tat', grim: 'Grudger', pavlov: 'Pavlov', atzar: 'Random', stft: 'Suspicious tit for tat' },
  }[L] || {};
  const DESC = {
    es: { coop: 'Coopera siempre, pase lo que pase.', trai: 'Traiciona siempre.', tft: 'Empieza cooperando y luego hace lo que tú hiciste la ronda anterior.', gtft: 'Como toma y daca, pero perdona una traición de cada diez.', grim: 'Coopera hasta que lo traicionas una vez; desde entonces, traiciona siempre.', pavlov: 'Si le fue bien, repite; si le fue mal, cambia.', atzar: 'Tira una moneda.', stft: 'Como toma y daca, pero empieza traicionando.' },
    ca: { coop: 'Coopera sempre, passi el que passi.', trai: 'Traeix sempre.', tft: "Comença cooperant i després fa el que tu vas fer la ronda anterior.", gtft: 'Com el «tal faràs», però perdona una traïció de cada deu.', grim: "Coopera fins que el traeixes un cop; des d'aleshores, traeix sempre.", pavlov: "Si li ha anat bé, repeteix; si li ha anat malament, canvia.", atzar: 'Tira una moneda.', stft: 'Com el «tal faràs», però comença traint.' },
    en: { coop: 'Always cooperates, whatever happens.', trai: 'Always defects.', tft: 'Starts by cooperating, then copies your last move.', gtft: 'Like tit for tat, but forgives one defection in ten.', grim: 'Cooperates until you defect once; from then on it always defects.', pavlov: 'If it did well, it repeats; if it did badly, it switches.', atzar: 'Flips a coin.', stft: 'Like tit for tat, but starts by defecting.' },
  }[L] || {};
  const TT = {
    es: { ronda: (i, n) => `Ronda ${i} de ${n}`, tu: 'Tú', ell: 'Rival', fi: (a, b, nom) => `Final: ${a} a ${b}. Tu rival era «${nom}».`, coop: 'Coopera', trai: 'Traiciona', pos: 'Puesto', estr: 'Estrategia', mitja: 'Puntos por ronda', gen: 'Generación' },
    ca: { ronda: (i, n) => `Ronda ${i} de ${n}`, tu: 'Tu', ell: 'Rival', fi: (a, b, nom) => `Final: ${a} a ${b}. El teu rival era «${nom}».`, coop: 'Coopera', trai: 'Traeix', pos: 'Posició', estr: 'Estratègia', mitja: 'Punts per ronda', gen: 'Generació' },
    en: { ronda: (i, n) => `Round ${i} of ${n}`, tu: 'You', ell: 'Rival', fi: (a, b, nom) => `Final score: ${a} to ${b}. Your rival was “${nom}”.`, coop: 'Cooperate', trai: 'Defect', pos: 'Place', estr: 'Strategy', mitja: 'Points per round', gen: 'Generation' },
  };
  const TX = TT[L] || TT.es;
  const COLORS = { coop: '#2a9d8f', trai: '#e76f51', tft: '#047857', gtft: '#8ecae6', grim: '#6d597a', pavlov: '#e9c46a', atzar: '#adb5bd', stft: '#f4a261' };

  // Cada estratègia: (jugades meves, jugades de l'altre) → 'C' o 'D'.
  const EST = {
    coop: () => 'C',
    trai: () => 'D',
    tft: (m, a) => a.length ? a[a.length - 1] : 'C',
    gtft: (m, a) => !a.length || a[a.length - 1] === 'C' || Math.random() < 0.1 ? 'C' : 'D',
    grim: (m, a) => a.includes('D') ? 'D' : 'C',
    pavlov: (m, a) => { if (!m.length) return 'C'; const p = PUNTS[m[m.length - 1] + a[a.length - 1]][0]; return p >= 3 ? m[m.length - 1] : (m[m.length - 1] === 'C' ? 'D' : 'C'); },
    atzar: () => Math.random() < 0.5 ? 'C' : 'D',
    stft: (m, a) => a.length ? a[a.length - 1] : 'D',
  };
  // Una partida de n rondes; amb soroll, de tant en tant una jugada surt al revés.
  function partida(x, y, n, soroll) {
    const mx = [], my = []; let px = 0, py = 0;
    const gira = c => Math.random() < soroll ? (c === 'C' ? 'D' : 'C') : c;
    for (let i = 0; i < n; i++) {
      const a = gira(EST[x](mx, my)), b = gira(EST[y](my, mx));
      mx.push(a); my.push(b); const [p, q] = PUNTS[a + b]; px += p; py += q;
    }
    return [px, py];
  }
  function torneig(llista, n, soroll) {
    const tot = Object.fromEntries(llista.map(k => [k, 0]));
    for (let i = 0; i < llista.length; i++) for (let j = i; j < llista.length; j++) {
      const [a, b] = partida(llista[i], llista[j], n, soroll);
      tot[llista[i]] += a; if (i !== j) tot[llista[j]] += b; else tot[llista[i]] += 0;
    }
    return llista.map(k => [k, tot[k] / (n * llista.length)]).sort((a, b) => b[1] - a[1]);
  }
  if (typeof module !== 'undefined') { module.exports = { partida, torneig }; return; }

  const arrel = document.getElementById('presoner');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const E = { rival: null, jo: [], ell: [], n: 10 };
  const nf = (x, d = 2) => x.toLocaleString(LOC, { minimumFractionDigits: d, maximumFractionDigits: d });

  // ─── Jugar.
  function nova() { const ks = Object.keys(EST); E.rival = ks[Math.floor(Math.random() * ks.length)]; E.jo = []; E.ell = []; pintaJoc(); }
  function juga(c) {
    if (E.jo.length >= E.n) return;
    const r = EST[E.rival](E.ell, E.jo); E.jo.push(c); E.ell.push(r); pintaJoc();
  }
  function pintaJoc() {
    let a = 0, b = 0; E.jo.forEach((c, i) => { const [p, q] = PUNTS[c + E.ell[i]]; a += p; b += q; });
    const fet = E.jo.length >= E.n;
    $('#pr-ronda').textContent = fet ? TX.fi(a, b, NOMS[E.rival]) : TX.ronda(E.jo.length + 1, E.n);
    $('#pr-ronda').className = 'kb-msg' + (fet ? ' ok' : '');
    const fila = (t, l) => `<tr><th>${t}</th>${Array.from({ length: E.n }, (_, i) => `<td class="${l[i] === 'C' ? 'c' : l[i] === 'D' ? 'd' : ''}">${l[i] === 'C' ? 'C' : l[i] === 'D' ? 'T' : ''}</td>`).join('')}</tr>`;
    $('#pr-hist').innerHTML = fila(TX.tu, E.jo) + fila(TX.ell, E.ell);
    $('#pr-punts').innerHTML = `<div><dt>${TX.tu}</dt><dd>${a}</dd></div><div><dt>${TX.ell}</dt><dd>${b}</dd></div>`;
    $('#pr-c').disabled = $('#pr-d').disabled = fet;
  }

  // ─── Torneig.
  function fesTorneig() {
    const llista = [...arrel.querySelectorAll('[data-est]:checked')].map(i => i.dataset.est);
    if (llista.length < 2) return;
    const soroll = $('#pr-soroll').checked ? 0.05 : 0;
    const r = torneig(llista, 200, soroll);
    $('#pr-taula').innerHTML = `<thead><tr><th>${TX.pos}</th><th>${TX.estr}</th><th>${TX.mitja}</th></tr></thead><tbody>` +
      r.map(([k, v], i) => `<tr><td>${i + 1}</td><td><span class="pr-pt" style="background:${COLORS[k]}"></span>${NOMS[k]}</td><td>${nf(v)}</td></tr>`).join('') + '</tbody>';
  }
  // ─── Evolució: la proporció de cada estratègia creix segons els punts que fa contra la població.
  function evolucio() {
    const ks = [...arrel.querySelectorAll('[data-est]:checked')].map(i => i.dataset.est);
    if (ks.length < 2) return;
    const soroll = $('#pr-soroll').checked ? 0.05 : 0;
    const M = ks.map(a => ks.map(b => { let s = 0; for (let r = 0; r < 4; r++) s += partida(a, b, 60, soroll)[0]; return s / 240; }));
    let x = ks.map(() => 1 / ks.length); const hist = [x];
    for (let g = 0; g < 60; g++) {
      const f = ks.map((_, i) => ks.reduce((s, _, j) => s + M[i][j] * x[j], 0));
      const mitja = f.reduce((s, fi, i) => s + fi * x[i], 0);
      x = x.map((xi, i) => xi * f[i] / mitja); hist.push(x);
    }
    const cv = $('#pr-evo'), cx = cv.getContext('2d'), W = cv.width = 900, H = cv.height = 300;
    cx.clearRect(0, 0, W, H);
    const fosc = document.documentElement.dataset.theme === 'dark';
    for (let i = ks.length - 1; i >= 0; i--) {
      cx.beginPath();
      hist.forEach((h, g) => { const y = H - H * h.slice(0, i + 1).reduce((a, b) => a + b, 0); g ? cx.lineTo(g / 60 * W, y) : cx.moveTo(0, y); });
      cx.lineTo(W, H); cx.lineTo(0, H); cx.closePath(); cx.fillStyle = COLORS[ks[i]]; cx.fill();
    }
    cx.fillStyle = fosc ? '#ddd' : '#333'; cx.font = '14px Inter, sans-serif'; cx.fillText(`${TX.gen} 0`, 6, 18); cx.textAlign = 'right'; cx.fillText('60', W - 6, 18);
    $('#pr-llegenda').innerHTML = ks.map(k => `<li><span class="pr-pt" style="background:${COLORS[k]}"></span>${NOMS[k]}</li>`).join('');
  }
  // Les caselles de les estratègies, amb la descripció.
  $('#pr-tria').innerHTML = Object.keys(EST).map(k => `<label class="pr-op"><input type="checkbox" data-est="${k}" checked> <span class="pr-pt" style="background:${COLORS[k]}"></span><span><b>${NOMS[k]}</b><small>${DESC[k]}</small></span></label>`).join('');
  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button'); if (!b) return;
    if (b.id === 'pr-c') juga('C');
    else if (b.id === 'pr-d') juga('D');
    else if (b.id === 'pr-nova') nova();
    else if (b.id === 'pr-torneig') fesTorneig();
    else if (b.id === 'pr-evol') evolucio();
    else if (b.dataset.n) { E.n = +b.dataset.n; arrel.querySelectorAll('[data-n]').forEach(x => { const on = +x.dataset.n === E.n; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); }); nova(); }
  });
  arrel.querySelectorAll('[data-n]').forEach(x => { const on = +x.dataset.n === E.n; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); });
  nova(); fesTorneig(); evolucio();
})();
