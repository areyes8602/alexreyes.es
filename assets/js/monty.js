// ─── LES TRES PORTES (el problema de Monty Hall), al racó «Jocs i curiositats»
// (/docencia/juegos/monty-hall/). Es juga a mà (tries, el presentador obre
// portes amb cabra, et quedes o canvies) i es porta el recompte d'èxits de
// cada estratègia; a més, es pot simular de cop i veure com les freqüències
// s'acosten a 1/n i (n−1)/n. L'idioma surt de <html lang>.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const TT = {
    es: {
      tria: 'Elige una puerta.', porta: n => `Puerta ${n}`,
      obre: (o, a) => o === 1 ? `El presentador abre una puerta con una cabra. ¿Te quedas con la tuya o cambias a la ${a}?` : `El presentador abre ${o} puertas con cabras. ¿Te quedas con la tuya o cambias a la ${a}?`,
      guanya: q => `¡Coche! Has ganado ${q ? 'quedándote' : 'cambiando'}.`,
      perd: q => `Cabra. Has perdido ${q ? 'quedándote' : 'cambiando'}: el coche estaba en la ${'{c}'}.`,
      cotxe: 'coche', cabra: 'cabra', teva: 'tu puerta',
      queda: 'Quedarse', canvia: 'Cambiar', partides: 'partidas', guanyades: 'ganadas', teoric: 'teórico',
      simulant: 'Simulando…',
    },
    ca: {
      tria: 'Tria una porta.', porta: n => `Porta ${n}`,
      obre: (o, a) => o === 1 ? `El presentador obre una porta amb una cabra. Et quedes la teva o canvies a la ${a}?` : `El presentador obre ${o} portes amb cabres. Et quedes la teva o canvies a la ${a}?`,
      guanya: q => `Cotxe! Has guanyat ${q ? 'quedant-te la teva' : 'canviant'}.`,
      perd: q => `Cabra. Has perdut ${q ? 'quedant-te la teva' : 'canviant'}: el cotxe era a la ${'{c}'}.`,
      cotxe: 'cotxe', cabra: 'cabra', teva: 'la teva porta',
      queda: 'Quedar-se', canvia: 'Canviar', partides: 'partides', guanyades: 'guanyades', teoric: 'teòric',
      simulant: 'Simulant…',
    },
    en: {
      tria: 'Pick a door.', porta: n => `Door ${n}`,
      obre: (o, a) => o === 1 ? `The host opens a door with a goat. Do you stick with yours or switch to door ${a}?` : `The host opens ${o} doors with goats. Do you stick with yours or switch to door ${a}?`,
      guanya: q => `A car! You won by ${q ? 'sticking' : 'switching'}.`,
      perd: q => `A goat. You lost by ${q ? 'sticking' : 'switching'}: the car was behind door ${'{c}'}.`,
      cotxe: 'car', cabra: 'goat', teva: 'your door',
      queda: 'Stick', canvia: 'Switch', partides: 'games', guanyades: 'won', teoric: 'theory',
      simulant: 'Simulating…',
    },
  };
  const TX = TT[L] || TT.es;
  const arrel = document.getElementById('monty');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const atzar = n => Math.floor(Math.random() * n);
  const pc = x => (100 * x).toLocaleString(L, { maximumFractionDigits: 1 }) + ' %';

  const E = {
    n: 3, fase: 'tria', cotxe: 0, triada: null, obertes: new Set(), altra: null, final: null, quedat: null,
    jo: { queda: [0, 0], canvia: [0, 0] },
    sim: { queda: [0, 0], canvia: [0, 0], serie: [] },
    simulant: false,
  };

  function nova() {
    E.fase = 'tria'; E.cotxe = atzar(E.n); E.triada = null; E.obertes = new Set(); E.altra = null; E.final = null; E.quedat = null;
    pinta();
  }

  // Tries una porta: el presentador, que sap on és el cotxe, obre totes les
  // altres menys una, i sempre amb cabra.
  function tria(i) {
    if (E.fase === 'tria') {
      E.triada = i;
      E.altra = i !== E.cotxe ? E.cotxe : (i + 1 + atzar(E.n - 1)) % E.n;
      for (let k = 0; k < E.n; k++) if (k !== i && k !== E.altra) E.obertes.add(k);
      E.fase = 'decideix';
      pinta();
    } else if (E.fase === 'decideix') {
      if (i === E.triada) decideix(true);
      else if (i === E.altra) decideix(false);
    }
  }
  function decideix(queda) {
    E.quedat = queda;
    E.final = queda ? E.triada : E.altra;
    const guanya = E.final === E.cotxe;
    const r = E.jo[queda ? 'queda' : 'canvia'];
    r[0]++; if (guanya) r[1]++;
    E.fase = 'fi';
    pinta();
  }

  // ─── La simulació: a cada partida, quedar-se guanya si s'havia encertat el
  // cotxe i canviar guanya si no. Es fan les dues coses a la mateixa partida.
  function simula(total) {
    if (E.simulant) return;
    E.simulant = true; pinta();
    let fetes = 0;
    const pas = Math.max(1, Math.ceil(total / 60));
    (function tros() {
      for (let k = 0; k < pas && fetes < total; k++, fetes++) {
        const encert = atzar(E.n) === atzar(E.n);
        E.sim.queda[0]++; E.sim.canvia[0]++;
        if (encert) E.sim.queda[1]++; else E.sim.canvia[1]++;
        E.sim.serie.push([E.sim.queda[1] / E.sim.queda[0], E.sim.canvia[1] / E.sim.canvia[0]]);
      }
      pintaRecompte(); dibuixa();
      if (fetes < total) requestAnimationFrame(tros);
      else { E.simulant = false; pinta(); }
    })();
  }

  // ─── Pintar.
  function pinta() {
    arrel.dataset.fase = E.fase;
    const portes = [];
    for (let i = 0; i < E.n; i++) {
      const oberta = E.obertes.has(i) || E.fase === 'fi';
      const cls = ['mh-porta'];
      if (i === E.triada) cls.push('triada');
      if (oberta) cls.push('oberta', i === E.cotxe ? 'cotxe' : 'cabra');
      if (E.fase === 'fi' && i === E.final) cls.push('final');
      const pot = E.fase === 'tria' || (E.fase === 'decideix' && (i === E.triada || i === E.altra));
      const dins = oberta ? `<span class="mh-dins">${i === E.cotxe ? TX.cotxe : TX.cabra}</span>` : '';
      const marca = i === E.triada ? `<span class="mh-marca">${TX.teva}</span>` : '';
      portes.push(`<button type="button" class="${cls.join(' ')}" data-porta="${i}"${pot ? '' : ' disabled'} aria-label="${TX.porta(i + 1)}"><span class="mh-num">${i + 1}</span>${dins}${marca}</button>`);
    }
    $('#mh-portes').innerHTML = portes.join('');
    $('#mh-portes').dataset.n = E.n;
    let msg = TX.tria, ok = null;
    if (E.fase === 'decideix') msg = TX.obre(E.obertes.size, E.altra + 1);
    if (E.fase === 'fi') {
      ok = E.final === E.cotxe;
      msg = ok ? TX.guanya(E.quedat) : TX.perd(E.quedat).replace('{c}', E.cotxe + 1);
    }
    $('#mh-msg').textContent = msg;
    $('#mh-msg').className = 'mh-msg' + (ok === true ? ' ok' : ok === false ? ' ko' : '');
    $('#mh-queda').hidden = $('#mh-canvia').hidden = E.fase !== 'decideix';
    $('#mh-altra').hidden = E.fase !== 'fi';
    arrel.querySelectorAll('[data-n]').forEach(b => { if (b.tagName === 'BUTTON') { const on = +b.dataset.n === E.n; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); } });
    arrel.querySelectorAll('[data-sim]').forEach(b => { b.disabled = E.simulant; });
    pintaRecompte(); dibuixa();
  }

  function fila(nom, r, teoric) {
    const f = r[0] ? r[1] / r[0] : 0;
    return `<tr><th scope="row">${nom}</th><td>${r[0]}</td><td>${r[1]}</td><td class="mh-pc">${r[0] ? pc(f) : '—'}</td>` +
      `<td class="mh-barra-td"><span class="mh-barra"><span style="transform:scaleX(${f})"></span><i style="left:${100 * teoric}%"></i></span></td><td class="mh-teo">${pc(teoric)}</td></tr>`;
  }
  function taula(o) {
    const n = E.n;
    return `<table class="mh-taula"><thead><tr><th></th><th>${TX.partides}</th><th>${TX.guanyades}</th><th>%</th><th></th><th>${TX.teoric}</th></tr></thead><tbody>` +
      fila(TX.queda, o.queda, 1 / n) + fila(TX.canvia, o.canvia, (n - 1) / n) + '</tbody></table>';
  }
  function pintaRecompte() {
    $('#mh-jo').innerHTML = taula(E.jo);
    $('#mh-sim').innerHTML = taula(E.sim);
  }

  // La gràfica: la freqüència d'èxit de cada estratègia, partida a partida.
  const canvas = $('#mh-graf');
  function dibuixa() {
    const ctx = canvas.getContext('2d');
    const dpr = window.devicePixelRatio || 1;
    const w = canvas.clientWidth, h = canvas.clientHeight;
    if (canvas.width !== Math.round(w * dpr)) { canvas.width = Math.round(w * dpr); canvas.height = Math.round(h * dpr); }
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, w, h);
    const cs = getComputedStyle(arrel);
    const col = { acc: cs.getPropertyValue('--accent-ink').trim() || '#047857', txt: cs.getPropertyValue('--text-faint').trim() || '#999', vora: cs.getPropertyValue('--border').trim() || '#e8e8e8', queda: '#c2410c' };
    const m = { e: 34, d: 10, t: 8, b: 20 };
    const W = w - m.e - m.d, H = h - m.t - m.b;
    const y = v => m.t + H * (1 - v);
    ctx.font = '11px Inter, sans-serif'; ctx.fillStyle = col.txt; ctx.strokeStyle = col.vora; ctx.lineWidth = 1;
    [0, 0.25, 0.5, 0.75, 1].forEach(v => {
      ctx.beginPath(); ctx.moveTo(m.e, y(v)); ctx.lineTo(m.e + W, y(v)); ctx.stroke();
      ctx.fillText(Math.round(v * 100) + '%', 2, y(v) + 4);
    });
    const s = E.sim.serie, N = s.length;
    ctx.fillText(N ? N.toLocaleString(L) : '0', m.e + W - 30, h - 4);
    ctx.setLineDash([5, 4]);
    [[1 / E.n, col.queda], [(E.n - 1) / E.n, col.acc]].forEach(([v, c]) => {
      ctx.strokeStyle = c; ctx.globalAlpha = 0.6; ctx.beginPath(); ctx.moveTo(m.e, y(v)); ctx.lineTo(m.e + W, y(v)); ctx.stroke();
    });
    ctx.setLineDash([]); ctx.globalAlpha = 1; ctx.lineWidth = 2;
    if (N < 1) return;
    [[0, col.queda], [1, col.acc]].forEach(([k, c]) => {
      ctx.strokeStyle = c; ctx.beginPath();
      const pas = Math.max(1, Math.floor(N / W));
      for (let i = 0; i < N; i += pas) {
        const x = m.e + (N === 1 ? 0 : W * i / (N - 1));
        i ? ctx.lineTo(x, y(s[i][k])) : ctx.moveTo(x, y(s[i][k]));
      }
      ctx.lineTo(m.e + W, y(s[N - 1][k]));
      ctx.stroke();
    });
  }
  window.addEventListener('resize', dibuixa);

  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button');
    if (!b || b.disabled) return;
    if (b.dataset.porta != null) tria(+b.dataset.porta);
    else if (b.id === 'mh-queda') decideix(true);
    else if (b.id === 'mh-canvia') decideix(false);
    else if (b.id === 'mh-altra') nova();
    else if (b.dataset.n) { const n = +b.dataset.n; if (n !== E.n) { E.n = n; E.jo = { queda: [0, 0], canvia: [0, 0] }; E.sim = { queda: [0, 0], canvia: [0, 0], serie: [] }; nova(); } }
    else if (b.dataset.sim) simula(+b.dataset.sim);
    else if (b.id === 'mh-zero-jo') { E.jo = { queda: [0, 0], canvia: [0, 0] }; pinta(); }
    else if (b.id === 'mh-zero-sim') { E.sim = { queda: [0, 0], canvia: [0, 0], serie: [] }; pinta(); }
  });
  nova();
})();
