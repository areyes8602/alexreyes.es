// ─── EL JOC DE LA VIDA de Conway, al racó «Jocs i curiositats» (/docencia/juegos/vida/).
// Una graella de cel·les vives o mortes. A cada generació: una cel·la viva amb 2
// o 3 veïnes viu; una morta amb exactament 3 veïnes neix; la resta mor o
// continua morta. Es dibuixa tocant, i hi ha figures conegudes per començar.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const TT = {
    es: { gen: 'Generación', pob: 'Población', juga: 'Empezar', para: 'Parar' },
    ca: { gen: 'Generació', pob: 'Població', juga: 'Comença', para: 'Para' },
    en: { gen: 'Generation', pob: 'Population', juga: 'Start', para: 'Stop' },
  };
  const TX = TT[L] || TT.es;
  const arrel = document.getElementById('vida');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#vd-cv'), cx = cv.getContext('2d');
  const W = 96, H = 60, P = 10;
  cv.width = W * P; cv.height = H * P;
  let A = new Uint8Array(W * H), B = new Uint8Array(W * H);
  const E = { gen: 0, juga: false, vel: 8, t: 0, tor: true };

  // Les figures, en text: «O» viva, «.» morta.
  const FIG = {
    planador: ['.O.', '..O', 'OOO'],
    nau: ['.O..O', 'O....', 'O...O', 'OOOO.'],
    pulsar: ['..OOO...OOO..', '.............', 'O....O.O....O', 'O....O.O....O', 'O....O.O....O', '..OOO...OOO..', '.............', '..OOO...OOO..', 'O....O.O....O', 'O....O.O....O', 'O....O.O....O', '.............', '..OOO...OOO..'],
    canó: ['........................O...........', '......................O.O...........', '............OO......OO............OO', '...........O...O....OO............OO', 'OO........O.....O...OO..............', 'OO........O...O.OO....O.O...........', '..........O.....O.......O...........', '...........O...O....................', '............OO......................'],
    rpento: ['.OO', 'OO.', '.O.'],
    acorn: ['.O.....', '...O...', 'OO..OOO'],
  };
  function posa(nom) {
    A.fill(0); E.gen = 0;
    if (nom === 'atzar') { for (let i = 0; i < A.length; i++) A[i] = Math.random() < 0.22 ? 1 : 0; }
    else {
      const f = FIG[nom], h = f.length, w = f[0].length;
      const x0 = nom === 'canó' ? 4 : Math.floor((W - w) / 2), y0 = nom === 'canó' ? 4 : Math.floor((H - h) / 2);
      f.forEach((fila, y) => [...fila].forEach((c, x) => { if (c === 'O') A[(y0 + y) * W + x0 + x] = 1; }));
    }
    dibuixa();
  }
  function pas() {
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
      let n = 0;
      for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) {
        if (!dx && !dy) continue;
        let xx = x + dx, yy = y + dy;
        if (E.tor) { xx = (xx + W) % W; yy = (yy + H) % H; } else if (xx < 0 || yy < 0 || xx >= W || yy >= H) continue;
        n += A[yy * W + xx];
      }
      const v = A[y * W + x];
      B[y * W + x] = (v && (n === 2 || n === 3)) || (!v && n === 3) ? 1 : 0;
    }
    [A, B] = [B, A]; E.gen++;
  }
  function dibuixa() {
    const fosc = document.documentElement.dataset.theme === 'dark';
    cx.fillStyle = fosc ? '#1c1c1c' : '#fbfbf9'; cx.fillRect(0, 0, W * P, H * P);
    cx.strokeStyle = fosc ? '#2c2c2c' : '#ecece7'; cx.lineWidth = 1;
    cx.beginPath();
    for (let x = 0; x <= W; x++) { cx.moveTo(x * P + 0.5, 0); cx.lineTo(x * P + 0.5, H * P); }
    for (let y = 0; y <= H; y++) { cx.moveTo(0, y * P + 0.5); cx.lineTo(W * P, y * P + 0.5); }
    cx.stroke();
    cx.fillStyle = fosc ? '#34d399' : '#047857';
    let pob = 0;
    for (let i = 0; i < A.length; i++) if (A[i]) { pob++; cx.fillRect((i % W) * P + 1, Math.floor(i / W) * P + 1, P - 1, P - 1); }
    $('#vd-gen').textContent = E.gen; $('#vd-pob').textContent = pob;
    $('#vd-juga').textContent = E.juga ? TX.para : TX.juga;
    $('#vd-vel-val').textContent = E.vel;
  }
  function bucle(t) {
    if (E.juga) { if (t - E.t > 1000 / E.vel) { pas(); dibuixa(); E.t = t; } requestAnimationFrame(bucle); }
  }
  // Dibuixar: tocar canvia una cel·la; arrossegar pinta amb el mateix valor.
  let valor = null;
  const cella = ev => { const r = cv.getBoundingClientRect(); return [Math.floor((ev.clientX - r.left) / r.width * W), Math.floor((ev.clientY - r.top) / r.height * H)]; };
  cv.addEventListener('pointerdown', ev => { const [x, y] = cella(ev); if (x < 0 || y < 0 || x >= W || y >= H) return; valor = A[y * W + x] ? 0 : 1; A[y * W + x] = valor; cv.setPointerCapture(ev.pointerId); dibuixa(); });
  cv.addEventListener('pointermove', ev => { if (valor == null) return; const [x, y] = cella(ev); if (x < 0 || y < 0 || x >= W || y >= H) return; A[y * W + x] = valor; dibuixa(); });
  cv.addEventListener('pointerup', () => { valor = null; });
  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button'); if (!b) return;
    if (b.id === 'vd-juga') { E.juga = !E.juga; if (E.juga) requestAnimationFrame(bucle); dibuixa(); }
    else if (b.id === 'vd-pas') { E.juga = false; pas(); dibuixa(); }
    else if (b.id === 'vd-buida') { E.juga = false; A.fill(0); E.gen = 0; dibuixa(); }
    else if (b.dataset.fig) { posa(b.dataset.fig); }
  });
  $('#vd-vel').addEventListener('input', ev => { E.vel = +ev.target.value; dibuixa(); });
  $('#vd-tor').addEventListener('change', ev => { E.tor = ev.target.checked; });
  posa('planador');
})();
