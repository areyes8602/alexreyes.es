// ─── LES DOTZE MONEDES, al racó «Jocs i curiositats» (/docencia/juegos/doce-monedas/).
// Una moneda és falsa i pesa diferent. Amb una balança de dos plats i tres pesades,
// cal saber quina és i si pesa més o menys. La balança és «tramposa»: no hi ha cap
// moneda falsa decidida, sinó que respon sempre el que deixa més possibilitats obertes.
// Així només guanya qui té una estratègia que funcioni en tots els casos.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const TT = {
    es: { pesades: 'Pesadas', queden: 'Posibilidades que quedan', esq: 'pesa más la izquierda', dre: 'pesa más la derecha', igual: 'equilibrio', ajuda: n => `Toca las monedas para ponerlas en el plato izquierdo, en el derecho o sacarlas. Pon las mismas en cada plato y pulsa «Pesar». Tienes ${n} pesadas.`, iguals: 'Pon el mismo número de monedas en cada plato.', buit: 'Pon alguna moneda en los platos.', tria: 'Ya no quedan pesadas. Toca la moneda falsa y di si pesa más o menos.', tria9: 'Ya no quedan pesadas. Toca la moneda falsa (pesa más).', guanya: (i, s) => `¡Exacto! La falsa es la ${i}, que pesa ${s}. Lo has deducido sin suerte: no había otra posibilidad.`, perd: (i, s) => `No podías estar seguro: con estas pesadas también podía ser la ${i}, que pesa ${s}. Y era esa.`, mes: 'más', menys: 'menos', pmes: 'Pesa más', pmenys: 'Pesa menos', moneda: 'Moneda' },
    ca: { pesades: 'Pesades', queden: 'Possibilitats que queden', esq: 'pesa més l\'esquerra', dre: 'pesa més la dreta', igual: 'equilibri', ajuda: n => `Toca les monedes per posar-les al plat esquerre, al dret o treure-les. Posa'n les mateixes a cada plat i prem «Pesa». Tens ${n} pesades.`, iguals: 'Posa el mateix nombre de monedes a cada plat.', buit: 'Posa alguna moneda als plats.', tria: 'Ja no queden pesades. Toca la moneda falsa i digues si pesa més o menys.', tria9: 'Ja no queden pesades. Toca la moneda falsa (pesa més).', guanya: (i, s) => `Exacte! La falsa és la ${i}, que pesa ${s}. Ho has deduït sense sort: no hi havia cap altra possibilitat.`, perd: (i, s) => `No en podies estar segur: amb aquestes pesades també podia ser la ${i}, que pesa ${s}. I era aquesta.`, mes: 'més', menys: 'menys', pmes: 'Pesa més', pmenys: 'Pesa menys', moneda: 'Moneda' },
    en: { pesades: 'Weighings', queden: 'Possibilities left', esq: 'the left side is heavier', dre: 'the right side is heavier', igual: 'balanced', ajuda: n => `Tap the coins to put them on the left pan, on the right pan or off. Put the same number on each pan and press “Weigh”. You have ${n} weighings.`, iguals: 'Put the same number of coins on each pan.', buit: 'Put some coins on the pans.', tria: 'No weighings left. Tap the fake coin and say whether it is heavier or lighter.', tria9: 'No weighings left. Tap the fake coin (it is heavier).', guanya: (i, s) => `Exactly! The fake is coin ${i}, which is ${s}. You worked it out without luck: there was no other possibility.`, perd: (i, s) => `You could not be sure: with these weighings it could also be coin ${i}, which is ${s}. And it was that one.`, mes: 'heavier', menys: 'lighter', pmes: 'Heavier', pmenys: 'Lighter', moneda: 'Coin' },
  };
  const TX = TT[L] || TT.es;
  // Una hipòtesi és [moneda, signe]: +1 si pesa més, −1 si pesa menys.
  // Resultat d'una pesada: +1 baixa l'esquerra, −1 baixa la dreta, 0 equilibri.
  const resultat = ([i, s], E, D) => E.includes(i) ? s : D.includes(i) ? -s : 0;
  function respon(H, E, D, rnd = Math.random) {
    const g = { '1': [], '0': [], '-1': [] }; H.forEach(h => g[resultat(h, E, D)].push(h));
    const max = Math.max(...Object.values(g).map(x => x.length));
    const op = Object.keys(g).filter(k => g[k].length === max), k = op[Math.floor(rnd() * op.length)];
    return { r: +k, H: g[k] };
  }
  if (typeof module !== 'undefined') { module.exports = { resultat, respon }; return; }

  const arrel = document.getElementById('monedes');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#mn-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 300;
  const E = { m: 12, max: 3, H: [], lloc: [], hist: [], incl: 0, vis: 0, anim: null, tria: null, fi: null };
  const plat = k => E.lloc.map((x, i) => x === k ? i + 1 : 0).filter(Boolean);
  function nou() {
    E.max = E.m === 12 ? 3 : 2; E.lloc = new Array(E.m).fill(0); E.hist = []; E.incl = 0; E.vis = 0; E.tria = null; E.fi = null;
    E.H = []; for (let i = 1; i <= E.m; i++) { E.H.push([i, 1]); if (E.m === 12) E.H.push([i, -1]); }
    tot();
  }
  function pintaBalanca() {
    const dk = document.documentElement.dataset.theme === 'dark', a = E.vis * 0.16, cxm = CW / 2, py = 90, br = 260;
    cx.clearRect(0, 0, CW, CH);
    cx.strokeStyle = dk ? '#bbb' : '#444'; cx.lineWidth = 6; cx.lineCap = 'round';
    cx.beginPath(); cx.moveTo(cxm, py); cx.lineTo(cxm, 270); cx.moveTo(cxm - 70, 275); cx.lineTo(cxm + 70, 275); cx.stroke();
    const ex = cxm - br * Math.cos(a), ey = py + br * Math.sin(a), dx = cxm + br * Math.cos(a), dy = py - br * Math.sin(a);
    cx.beginPath(); cx.moveTo(ex, ey); cx.lineTo(dx, dy); cx.stroke();
    cx.lineWidth = 2;
    [[ex, ey, plat(1)], [dx, dy, plat(2)]].forEach(([x, y, ms]) => {
      cx.beginPath(); cx.moveTo(x, y); cx.lineTo(x - 90, y + 80); cx.moveTo(x, y); cx.lineTo(x + 90, y + 80); cx.stroke();
      cx.lineWidth = 5; cx.beginPath(); cx.moveTo(x - 110, y + 82); cx.lineTo(x + 110, y + 82); cx.stroke(); cx.lineWidth = 2;
      ms.forEach((m, k) => {
        const fila = Math.floor(k / 6), col = k % 6, n = Math.min(6, ms.length - fila * 6), X = x + (col - (n - 1) / 2) * 34, Y = y + 64 - fila * 32;
        cx.fillStyle = dk ? '#b08d3a' : '#e9c46a'; cx.beginPath(); cx.arc(X, Y, 15, 0, 2 * Math.PI); cx.fill();
        cx.fillStyle = '#3d2e05'; cx.font = '700 15px system-ui, sans-serif'; cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.fillText(m, X, Y + 1);
      });
    });
  }
  function anima(obj) {
    const de = E.vis, t0 = performance.now(); if (E.anim) cancelAnimationFrame(E.anim);
    const pas = ara => { const t = Math.min(1, (ara - t0) / 700), e = t * t * (3 - 2 * t); E.vis = de + (obj - de) * e; pintaBalanca(); if (t < 1) E.anim = requestAnimationFrame(pas); };
    E.anim = requestAnimationFrame(pas);
  }
  function pintaMonedes() {
    const el = $('#mn-monedes'); el.innerHTML = '';
    for (let i = 1; i <= E.m; i++) {
      const b = document.createElement('button'); b.type = 'button'; b.className = 'mn-m'; b.textContent = i;
      const ll = E.lloc[i - 1]; b.dataset.lloc = ['', 'e', 'd'][ll];
      if (E.tria === i) b.classList.add('on');
      b.disabled = !!E.fi;
      b.addEventListener('click', () => {
        if (E.hist.length >= E.max) { E.tria = i; if (E.m === 9) decideix(1); else tot(); return; }
        E.lloc[i - 1] = (ll + 1) % 3; E.incl = 0; anima(0); tot();
      });
      el.appendChild(b);
    }
  }
  function decideix(s) {
    const i = E.tria; if (!i) return;
    const bo = E.H.length === 1 && E.H[0][0] === i && E.H[0][1] === s;
    if (bo) E.fi = { ok: true, h: E.H[0] };
    else { const altres = E.H.filter(h => !(h[0] === i && h[1] === s)); E.fi = { ok: false, h: altres[Math.floor(Math.random() * altres.length)] }; }
    tot();
  }
  function info() {
    const m = $('#mn-msg'), sig = s => s > 0 ? TX.mes : TX.menys;
    $('#mn-dades').innerHTML = `<div><dt>${TX.pesades}</dt><dd>${E.hist.length} / ${E.max}</dd></div>` + ($('#mn-veure').checked ? `<div><dt>${TX.queden}</dt><dd>${E.H.length}</dd></div>` : '');
    $('#mn-hist').innerHTML = E.hist.map((h, k) => `<li><b>${k + 1}.</b> ${h.E.join(', ')} | ${h.D.join(', ')} → ${h.r > 0 ? TX.esq : h.r < 0 ? TX.dre : TX.igual}</li>`).join('');
    const fet = E.hist.length >= E.max;
    $('#mn-pesa').disabled = fet || !!E.fi;
    $('#mn-signe').hidden = !(fet && E.m === 12 && E.tria && !E.fi);
    if (E.fi) { m.textContent = E.fi.ok ? TX.guanya(E.fi.h[0], sig(E.fi.h[1])) : TX.perd(E.fi.h[0], sig(E.fi.h[1])); m.className = 'kb-msg ' + (E.fi.ok ? 'ok' : 'ko'); }
    else if (E.incl) { m.textContent = E.incl; m.className = 'kb-msg ko'; }
    else if (fet) { m.textContent = E.m === 12 ? TX.tria : TX.tria9; m.className = 'kb-msg'; }
    else { m.textContent = TX.ajuda(E.max); m.className = 'kb-msg'; }
  }
  function tot() { pintaMonedes(); info(); pintaBalanca(); }
  $('#mn-pesa').addEventListener('click', () => {
    const Es = plat(1), Ds = plat(2);
    if (!Es.length) { E.incl = TX.buit; info(); return; }
    if (Es.length !== Ds.length) { E.incl = TX.iguals; info(); return; }
    E.incl = 0; const r = respon(E.H, Es, Ds); E.H = r.H; E.hist.push({ E: Es, D: Ds, r: r.r });
    anima(r.r); tot();
  });
  $('#mn-mes').addEventListener('click', () => decideix(1));
  $('#mn-menys').addEventListener('click', () => decideix(-1));
  $('#mn-treu').addEventListener('click', () => { E.lloc.fill(0); E.incl = 0; anima(0); tot(); });
  $('#mn-reinicia').addEventListener('click', nou);
  $('#mn-veure').addEventListener('change', info);
  arrel.querySelectorAll('button[data-m]').forEach(b => b.addEventListener('click', () => {
    E.m = +b.dataset.m;
    arrel.querySelectorAll('button[data-m]').forEach(x => { const on = x === b; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); });
    nou();
  }));
  arrel.querySelector('button[data-m="12"]').classList.add('on');
  new MutationObserver(pintaBalanca).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  nou();
})();
