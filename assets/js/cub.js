// ─── EL CUB MÀGIC, al racó «Jocs i curiositats» (/docencia/juegos/cubo/).
// Un cub de 2×2 o 3×3 que es gira cara a cara i es fa voltar arrossegant. Cada adhesiu és
// un punt (centre del cubet) i una normal; un gir fa rodar 90° els de la capa. També calcula
// l'ordre d'una seqüència: quantes vegades s'ha de repetir per tornar a l'inici.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { inici: 'Gira las caras con los botones o con el teclado (U D L R F B; con mayúsculas, al revés). Arrastra el cubo para verlo por detrás.', resolt: 'El cubo está resuelto.', moviments: 'Movimientos', ordre: (s, k) => `La secuencia «${s}» vuelve al cubo inicial después de repetirla ${k.toLocaleString(LOC)} ${k === 1 ? 'vez' : 'veces'}.`, malSeq: 'Escribe una secuencia con las letras U D L R F B, y un apóstrofo para girar al revés: R U R\' U\'', massa: 'Esta secuencia no vuelve al inicio antes de 10 000 repeticiones.' },
    ca: { inici: 'Gira les cares amb els botons o amb el teclat (U D L R F B; amb majúscules, al revés). Arrossega el cub per veure\'l per darrere.', resolt: 'El cub està resolt.', moviments: 'Moviments', ordre: (s, k) => `La seqüència «${s}» torna al cub inicial després de repetir-la ${k.toLocaleString(LOC)} ${k === 1 ? 'vegada' : 'vegades'}.`, malSeq: 'Escriu una seqüència amb les lletres U D L R F B, i un apòstrof per girar al revés: R U R\' U\'', massa: 'Aquesta seqüència no torna a l\'inici abans de 10 000 repeticions.' },
    en: { inici: 'Turn the faces with the buttons or the keyboard (U D L R F B; with Shift, the other way). Drag the cube to see the back.', resolt: 'The cube is solved.', moviments: 'Moves', ordre: (s, k) => `The sequence “${s}” brings the cube back to the start after ${k.toLocaleString(LOC)} ${k === 1 ? 'repetition' : 'repetitions'}.`, malSeq: 'Type a sequence with the letters U D L R F B, and an apostrophe to turn the other way: R U R\' U\'', massa: 'This sequence does not return to the start within 10,000 repetitions.' },
  };
  const TX = TT[L] || TT.es;
  // Cares: eix (0 x, 1 y, 2 z) i sentit. U dalt, D baix, R dreta, L esquerra, F davant, B darrere.
  const CARES = { U: [1, 1], D: [1, -1], R: [0, 1], L: [0, -1], F: [2, 1], B: [2, -1] };
  const COLORS = ['#ffffff', '#facc15', '#dc2626', '#f97316', '#16a34a', '#2563eb'];   // U D R L F B
  const ORDRE_CARES = ['U', 'D', 'R', 'L', 'F', 'B'];
  function nou(N) {
    const m = (N - 1) / 2, S = [];
    ORDRE_CARES.forEach((c, ci) => {
      const [e, s] = CARES[c], u = (e + 1) % 3, w = (e + 2) % 3;
      for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) {
        const p = [0, 0, 0], n = [0, 0, 0]; p[e] = s * m; p[u] = i - m; p[w] = j - m; n[e] = s;
        S.push({ p, n, c: ci, id: S.length });
      }
    });
    return S;
  }
  // Gira 90° el vector v al voltant de l'eix e; q = +1 en sentit antihorari mirant des de la punta.
  function roda(v, e, q) {
    const r = v.slice(), u = (e + 1) % 3, w = (e + 2) % 3;
    r[u] = -q * v[w]; r[w] = q * v[u]; return r;
  }
  // Un gir de cara: horari vist des de fora; prima = al revés.
  function gira(S, N, cara, prima) {
    const [e, s] = CARES[cara], m = (N - 1) / 2, q = -s * (prima ? -1 : 1);
    for (const x of S) if (Math.abs(x.p[e] - s * m) < 1e-9) { x.p = roda(x.p, e, q); x.n = roda(x.n, e, q); }
  }
  const llegeix = txt => { const t = txt.replace(/[’´`]/g, "'").toUpperCase().match(/[UDLRFB]['2]?|\S/g) || []; if (!t.length || t.some(x => !/^[UDLRFB]['2]?$/.test(x))) return null; return t; };
  function aplica(S, N, seq) { for (const m of seq) { const c = m[0]; if (m[1] === '2') { gira(S, N, c); gira(S, N, c); } else gira(S, N, c, m[1] === "'"); } }
  const clauEstat = S => S.map(x => x.p.join(',') + '|' + x.n.join(',')).join(';');
  function ordre(N, seq, max = 10000) {
    const S = nou(N), ini = clauEstat(S);
    for (let k = 1; k <= max; k++) { aplica(S, N, seq); if (clauEstat(S) === ini) return k; }
    return null;
  }
  // Resolt si cada cara (per normal) té un sol color.
  function resolt(S) { const cara = {}; for (const x of S) { const k = x.n.join(','); if (k in cara && cara[k] !== x.c) return false; cara[k] = x.c; } return true; }
  if (typeof module !== 'undefined') { module.exports = { nou, gira, ordre, resolt, llegeix, aplica }; return; }

  const arrel = document.getElementById('cub');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#cb-cv'), cx = cv.getContext('2d'); const CW = cv.width = 640, CH = cv.height = 520;
  const E = { N: 3, S: nou(3), yaw: -0.62, pitch: 0.5, hist: [], arr: null };
  const dk = () => document.documentElement.dataset.theme === 'dark';
  function proj(v) {
    const cy = Math.cos(E.yaw), sy = Math.sin(E.yaw), cp = Math.cos(E.pitch), sp = Math.sin(E.pitch);
    const x1 = v[0] * cy + v[2] * sy, z1 = -v[0] * sy + v[2] * cy;
    const y2 = v[1] * cp - z1 * sp, z2 = v[1] * sp + z1 * cp;
    return [x1, y2, z2];
  }
  function pinta() {
    cx.clearRect(0, 0, CW, CH);
    const esc = 250 / E.N, X0 = CW / 2, Y0 = CH / 2, mig = E.N / 2;
    const quads = [];
    for (const x of E.S) {
      const nz = proj(x.n)[2]; if (nz <= 0.02) continue;
      const e = x.n.findIndex(a => a !== 0), u = (e + 1) % 3, w = (e + 2) % 3;
      const c = x.p.slice(); c[e] = x.n[e] * mig;
      const cant = (a, b) => { const q = c.slice(); q[u] += a * 0.45; q[w] += b * 0.45; return proj(q); };
      quads.push({ col: COLORS[x.c], pts: [cant(-1, -1), cant(1, -1), cant(1, 1), cant(-1, 1)], z: proj(c)[2] });
      // el fons negre de la cel·la
      const fons = (a, b) => { const q = c.slice(); q[u] += a * 0.5; q[w] += b * 0.5; return proj(q); };
      quads.push({ col: dk() ? '#0b0f17' : '#1f2937', pts: [fons(-1, -1), fons(1, -1), fons(1, 1), fons(-1, 1)], z: proj(c)[2] - 0.001, fons: true });
    }
    quads.sort((a, b) => (a.z - b.z) || (a.fons ? -1 : 1));
    for (const q of quads) {
      cx.beginPath(); q.pts.forEach(([x, y], i) => cx[i ? 'lineTo' : 'moveTo'](X0 + esc * x, Y0 - esc * y)); cx.closePath();
      cx.fillStyle = q.col; cx.fill();
      if (!q.fons) { cx.strokeStyle = 'rgba(0,0,0,0.25)'; cx.lineWidth = 1; cx.stroke(); }
    }
    const ok = resolt(E.S);
    $('#cb-dades').innerHTML = `<div><dt>${TX.moviments}</dt><dd>${E.hist.length}</dd></div>`;
    if (ok && E.hist.length) { $('#cb-msg').textContent = TX.resolt; $('#cb-msg').className = 'kb-msg ok'; }
  }
  function mou(cara, prima, desa = true) {
    gira(E.S, E.N, cara, prima); if (desa) E.hist.push([cara, prima]);
    if ($('#cb-msg').classList.contains('ok')) { $('#cb-msg').textContent = ''; $('#cb-msg').className = 'kb-msg'; }
    pinta();
  }
  arrel.querySelectorAll('button[data-m]').forEach(b => b.addEventListener('click', () => mou(b.dataset.m[0], b.dataset.m.length > 1)));
  $('#cb-barreja').addEventListener('click', () => {
    let ant = '';
    for (let i = 0; i < (E.N === 2 ? 15 : 25); i++) { let c; do c = ORDRE_CARES[Math.floor(Math.random() * 6)]; while (c === ant); ant = c; gira(E.S, E.N, c, Math.random() < 0.5); }
    E.hist = []; $('#cb-msg').textContent = TX.inici; $('#cb-msg').className = 'kb-msg'; pinta();
  });
  $('#cb-desfes').addEventListener('click', () => { const u = E.hist.pop(); if (u) mou(u[0], !u[1], false); });
  $('#cb-reinicia').addEventListener('click', () => { E.S = nou(E.N); E.hist = []; $('#cb-msg').textContent = TX.inici; $('#cb-msg').className = 'kb-msg'; pinta(); });
  $('#cb-ordre').addEventListener('click', () => {
    const seq = llegeix($('#cb-seq').value), m = $('#cb-o-msg');
    if (!seq) { m.textContent = TX.malSeq; return; }
    const k = ordre(E.N, seq); m.textContent = k ? TX.ordre(seq.join(' '), k) : TX.massa;
  });
  $('#cb-aplica').addEventListener('click', () => {
    const seq = llegeix($('#cb-seq').value); if (!seq) { $('#cb-o-msg').textContent = TX.malSeq; return; }
    for (const s of seq) { if (s[1] === '2') { mou(s[0], false); mou(s[0], false); } else mou(s[0], s[1] === "'"); }
  });
  arrel.querySelectorAll('button[data-n]').forEach(b => b.addEventListener('click', () => {
    E.N = +b.dataset.n; E.S = nou(E.N); E.hist = [];
    arrel.querySelectorAll('button[data-n]').forEach(x => { const on = x === b; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); });
    $('#cb-msg').textContent = TX.inici; $('#cb-msg').className = 'kb-msg'; $('#cb-o-msg').textContent = ''; pinta();
  }));
  // Arrossegar per fer voltar el cub.
  cv.addEventListener('pointerdown', e => { E.arr = [e.clientX, e.clientY, E.yaw, E.pitch]; cv.setPointerCapture(e.pointerId); });
  cv.addEventListener('pointermove', e => {
    if (!E.arr) return;
    E.yaw = E.arr[2] - (e.clientX - E.arr[0]) * 0.01; E.pitch = Math.max(-1.4, Math.min(1.4, E.arr[3] + (e.clientY - E.arr[1]) * 0.01)); pinta();
  });
  const solta = () => { E.arr = null; }; cv.addEventListener('pointerup', solta); cv.addEventListener('pointercancel', solta);
  // Teclat: només si el focus no és en un camp de text.
  document.addEventListener('keydown', e => {
    if (e.ctrlKey || e.metaKey || e.altKey || /INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)) return;
    const k = e.key.toUpperCase(); if (!CARES[k]) return;
    e.preventDefault(); mou(k, e.shiftKey);
  });
  new MutationObserver(pinta).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  arrel.querySelector('button[data-n="3"]').classList.add('on');
  $('#cb-msg').textContent = TX.inici;
  pinta();
})();
