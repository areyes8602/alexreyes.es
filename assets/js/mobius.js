// ─── LA BANDA DE MÖBIUS, al racó «Jocs i curiositats» (/docencia/juegos/mobius/).
// Una banda amb k mitges voltes, en 3D (es gira arrossegant). Es pot pintar una
// cara (amb k senar s'acaba pintant tota la banda: només en té una) i es pot
// tallar pel mig o a un terç: cada tros que en surt va d'un color.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const TT = {
    es: {
      dades: (k, c, v) => `${k} ${k === 1 ? 'media vuelta' : 'medias vueltas'} · ${c === 1 ? '1 cara' : '2 caras'} · ${v === 1 ? '1 borde' : '2 bordes'}`,
      pinta1: 'Pintando por una cara… y sin cruzar ningún borde se ha pintado la banda entera: solo tiene una cara.',
      pinta2: 'Una cara pintada. La otra sigue en blanco: la banda tiene dos caras.',
      talls: {
        mig: k => k % 2 ? `Sale una sola banda, el doble de larga, con ${2 * k + 2} medias vueltas${k >= 3 ? ' y anudada' : ''}.` : (k === 0 ? 'Salen dos bandas separadas, como dos anillos.' : `Salen dos bandas, cada una con ${k} medias vueltas, enlazadas entre sí.`),
        terc: k => k % 2 ? 'Salen dos bandas enlazadas: una de Möbius como la de antes (la del centro) y otra el doble de larga.' : 'Salen tres bandas.',
      },
    },
    ca: {
      dades: (k, c, v) => `${k} ${k === 1 ? 'mitja volta' : 'mitges voltes'} · ${c === 1 ? '1 cara' : '2 cares'} · ${v === 1 ? '1 vora' : '2 vores'}`,
      pinta1: "Pintant per una cara… i sense creuar cap vora s'ha pintat la banda sencera: només té una cara.",
      pinta2: "Una cara pintada. L'altra continua en blanc: la banda té dues cares.",
      talls: {
        mig: k => k % 2 ? `En surt una sola banda, el doble de llarga, amb ${2 * k + 2} mitges voltes${k >= 3 ? ' i nuada' : ''}.` : (k === 0 ? 'En surten dues bandes separades, com dos anells.' : `En surten dues bandes, cadascuna amb ${k} mitges voltes, enllaçades entre si.`),
        terc: k => k % 2 ? "En surten dues bandes enllaçades: una de Möbius com la d'abans (la del centre) i una altra el doble de llarga." : 'En surten tres bandes.',
      },
    },
    en: {
      dades: (k, c, v) => `${k} half ${k === 1 ? 'twist' : 'twists'} · ${c === 1 ? '1 side' : '2 sides'} · ${v === 1 ? '1 edge' : '2 edges'}`,
      pinta1: 'Painting one side… and without crossing any edge the whole band is painted: it only has one side.',
      pinta2: 'One side painted. The other is still white: the band has two sides.',
      talls: {
        mig: k => k % 2 ? `You get a single band, twice as long, with ${2 * k + 2} half twists${k >= 3 ? ', and knotted' : ''}.` : (k === 0 ? 'You get two separate bands, like two rings.' : `You get two bands, each with ${k} half twists, linked together.`),
        terc: k => k % 2 ? 'You get two linked bands: a Möbius band like the first one (the middle) and another twice as long.' : 'You get three bands.',
      },
    },
  };
  const TX = TT[L] || TT.es;
  const arrel = document.getElementById('mobius');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#mb-cv'), cx = cv.getContext('2d');
  const CW = 900, CH = 520; cv.width = CW; cv.height = CH;
  const E = { k: 1, yaw: 0.6, pitch: 0.9, pinta: -1, tall: 'cap', msg: '', anim: null, gir: true };
  const NU = 160, NV = 6, RC = 1, WB = 0.38;
  const COL = ['#2a9d8f', '#f4a261', '#8ecae6'];

  // Punt de la banda: u ∈ [0, 2π), v ∈ [−1, 1] (de vora a vora).
  function punt(u, v) {
    const a = E.k * u / 2, r = RC + v * WB * Math.cos(a);
    return [r * Math.cos(u), r * Math.sin(u), v * WB * Math.sin(a)];
  }
  function proj(p) {
    const cy = Math.cos(E.yaw), sy = Math.sin(E.yaw), cp = Math.cos(E.pitch), sp = Math.sin(E.pitch);
    const x = p[0] * cy - p[1] * sy, y = p[0] * sy + p[1] * cy, z = p[2];
    const y2 = y * cp - z * sp, z2 = y * sp + z * cp;
    const s = 600 / (3.6 - y2 * 0.35);
    return [CW / 2 + x * s, CH / 2 - z2 * s, y2];
  }
  // Els trossos després d'un tall: franges de v i a quin tros va cadascuna.
  function franges() {
    const k = E.k;
    if (E.tall === 'mig') return [[-1, -0.06, 0], [0.06, 1, k % 2 ? 0 : 1]];
    if (E.tall === 'terc') return [[-1, -0.38, 0], [-0.28, 0.28, 1], [0.38, 1, k % 2 ? 0 : 2]];
    return [[-1, 1, 0]];
  }
  function dibuixa() {
    cx.clearRect(0, 0, CW, CH);
    const fosc = document.documentElement.dataset.theme === 'dark';
    const quads = [];
    for (const [v0, v1, tros] of franges()) {
      for (let i = 0; i < NU; i++) for (let j = 0; j < NV; j++) {
        const u0 = i / NU * 2 * Math.PI, u1 = (i + 1) / NU * 2 * Math.PI;
        const a = v0 + (v1 - v0) * j / NV, b = v0 + (v1 - v0) * (j + 1) / NV;
        const P = [punt(u0, a), punt(u1, a), punt(u1, b), punt(u0, b)];
        const Q = P.map(proj);
        // Quina cara es veu: el signe de l'àrea projectada (normal cap a l'observador o no).
        const ar = (Q[1][0] - Q[0][0]) * (Q[3][1] - Q[0][1]) - (Q[3][0] - Q[0][0]) * (Q[1][1] - Q[0][1]);
        const cara = ar > 0 ? 1 : -1;
        const fons = (Q[0][2] + Q[1][2] + Q[2][2] + Q[3][2]) / 4;
        quads.push({ Q, cara, fons, u: (u0 + u1) / 2, tros });
      }
    }
    quads.sort((p, q) => p.fons - q.fons);
    for (const q of quads) {
      let col;
      if (E.tall !== 'cap') col = COL[q.tros];
      else if (E.pinta >= 0) {
        // La cara «+» es pinta fins a u ≤ pinta; amb k senar continua per la cara «−» (u + 2π).
        const pintat = q.cara > 0 ? q.u <= E.pinta : (E.k % 2 === 1 && q.u + 2 * Math.PI <= E.pinta);
        col = pintat ? COL[0] : (fosc ? '#3a3a3a' : '#f1f1ee');
      } else col = q.cara > 0 ? (fosc ? '#4a4a4a' : '#e9e9e4') : (fosc ? '#5a5a5a' : '#d6d6cf');
      cx.beginPath(); q.Q.forEach((p, i) => i ? cx.lineTo(p[0], p[1]) : cx.moveTo(p[0], p[1])); cx.closePath();
      cx.fillStyle = col; cx.fill();
      cx.strokeStyle = col; cx.lineWidth = 0.6; cx.stroke();
    }
    // Les vores, en fosc.
    cx.strokeStyle = fosc ? '#ddd' : '#333'; cx.lineWidth = 2;
    const vores = E.tall === 'cap' ? [-1, 1] : franges().flatMap(f => [f[0], f[1]]);
    for (const v of vores) { cx.beginPath(); for (let i = 0; i <= NU; i++) { const p = proj(punt(i / NU * 2 * Math.PI, v)); i ? cx.lineTo(p[0], p[1]) : cx.moveTo(p[0], p[1]); } cx.stroke(); }
  }
  function pinta() {
    const k = E.k, cares = k % 2 ? 1 : 2, vores = k % 2 ? 1 : 2;
    $('#mb-dades').textContent = TX.dades(k, cares, vores);
    $('#mb-msg').textContent = E.msg;
    arrel.querySelectorAll('[data-k]').forEach(b => { const on = +b.dataset.k === k; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    arrel.querySelectorAll('[data-tall]').forEach(b => { const on = b.dataset.tall === E.tall; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    dibuixa();
  }
  function pintaCara() {
    cancelAnimationFrame(E.anim); E.tall = 'cap'; E.pinta = 0; E.msg = '';
    const fi = E.k % 2 ? 4 * Math.PI : 2 * Math.PI;
    (function pas() {
      E.pinta += 0.06; pinta();
      if (E.pinta < fi) E.anim = requestAnimationFrame(pas); else { E.msg = E.k % 2 ? TX.pinta1 : TX.pinta2; pinta(); }
    })();
  }

  // Girar arrossegant (ratolí o dit). Mentre no es toca, gira a poc a poc.
  let ant = null;
  cv.addEventListener('pointerdown', ev => { ant = [ev.clientX, ev.clientY]; E.gir = false; cv.setPointerCapture(ev.pointerId); });
  cv.addEventListener('pointermove', ev => {
    if (!ant) return;
    E.yaw += (ev.clientX - ant[0]) * 0.01; E.pitch = Math.max(0.1, Math.min(1.5, E.pitch + (ev.clientY - ant[1]) * 0.01));
    ant = [ev.clientX, ev.clientY]; dibuixa();
  });
  cv.addEventListener('pointerup', () => { ant = null; });
  (function gira() { if (E.gir && !document.hidden) { E.yaw += 0.003; dibuixa(); } requestAnimationFrame(gira); })();

  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button'); if (!b) return;
    if (b.dataset.k) { cancelAnimationFrame(E.anim); E.k = +b.dataset.k; E.pinta = -1; E.tall = 'cap'; E.msg = ''; pinta(); }
    else if (b.dataset.tall) { cancelAnimationFrame(E.anim); E.pinta = -1; E.tall = b.dataset.tall; E.msg = E.tall === 'cap' ? '' : TX.talls[E.tall](E.k); pinta(); }
    else if (b.id === 'mb-pinta') pintaCara();
  });
  pinta();
})();
