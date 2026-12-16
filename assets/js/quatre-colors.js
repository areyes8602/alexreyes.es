// ─── QUATRE COLORS, al racó «Jocs i curiositats» (/docencia/juegos/cuatro-colores/).
// Un mapa de regions (cel·les de Voronoi sobre una graella) per pintar amb quatre
// colors sense que dues regions veïnes en comparteixin cap. Dues regions són
// veïnes si comparteixen un tros de frontera, no només un punt. L'ordinador el
// pot acolorir amb 4 i diu si n'hi ha prou amb 3.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const TT = {
    es: { estat: (f, n, c) => `${f} de ${n} regiones pintadas${c ? ` · ${c} ${c === 1 ? 'frontera' : 'fronteras'} con el mismo color` : ''}`, ok: n => `¡Mapa pintado con ${n} ${n === 1 ? 'color' : 'colores'} sin vecinos iguales!`, tres: 'Con 3 colores sí se puede: aquí tienes una manera.', notres: 'Con 3 colores no se puede: este mapa necesita 4.', quatre: 'Una manera con 4 colores.', usa: n => `Has usado ${n} colores.` },
    ca: { estat: (f, n, c) => `${f} de ${n} regions pintades${c ? ` · ${c} ${c === 1 ? 'frontera' : 'fronteres'} amb el mateix color` : ''}`, ok: n => `Mapa pintat amb ${n} ${n === 1 ? 'color' : 'colors'} sense veïns iguals!`, tres: 'Amb 3 colors sí que es pot: aquí tens una manera.', notres: 'Amb 3 colors no es pot: aquest mapa en necessita 4.', quatre: 'Una manera amb 4 colors.', usa: n => `Has fet servir ${n} colors.` },
    en: { estat: (f, n, c) => `${f} of ${n} regions coloured${c ? ` · ${c} ${c === 1 ? 'border' : 'borders'} with the same colour` : ''}`, ok: n => `Map coloured with ${n} ${n === 1 ? 'colour' : 'colours'} and no matching neighbours!`, tres: 'It can be done with 3 colours: here is one way.', notres: 'It cannot be done with 3 colours: this map needs 4.', quatre: 'One way with 4 colours.', usa: n => `You have used ${n} colours.` },
  };
  const TX = TT[L] || TT.es;
  const COLORS = ['#f4a261', '#2a9d8f', '#e9c46a', '#8ecae6'];
  const W = 180, H = 112, P = 4; // graella i píxels per cel·la

  const arrel = document.getElementById('quatre-colors');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#qc-mapa'), cx = cv.getContext('2d');
  cv.width = W * P; cv.height = H * P;
  const E = { n: 16, id: new Int16Array(W * H), nr: 0, veins: [], col: [], pinzell: 0, msg: '', ok: false };

  // Regions: llavors a l'atzar (o les de la roda, que necessita 4), un pas de
  // Lloyd perquè no surtin regions massa petites, i la cel·la més propera.
  function llavors(n) {
    let s = Array.from({ length: n }, () => [Math.random() * W, Math.random() * H]);
    for (let it = 0; it < 2; it++) {
      assigna(s);
      const sx = new Float64Array(n), sy = new Float64Array(n), c = new Float64Array(n);
      for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const r = E.id[y * W + x]; sx[r] += x; sy[r] += y; c[r]++; }
      s = s.map((p, i) => c[i] ? [sx[i] / c[i], sy[i] / c[i]] : p);
    }
    return s;
  }
  function roda() {
    // Una regió al mig envoltada de cinc: un cicle senar al voltant d'una regió.
    const cxm = W / 2, cym = H / 2, s = [[cxm, cym]];
    for (let k = 0; k < 5; k++) { const a = k * 2 * Math.PI / 5 - Math.PI / 2; s.push([cxm + 30 * Math.cos(a), cym + 30 * Math.sin(a)]); }
    for (let k = 0; k < 7; k++) { const a = k * 2 * Math.PI / 7; s.push([cxm + 85 * Math.cos(a), cym + 60 * Math.sin(a)]); }
    return s;
  }
  function assigna(s) {
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
      let m = 1e9, k = 0;
      for (let i = 0; i < s.length; i++) { const dx = s[i][0] - x, dy = s[i][1] - y, d = dx * dx + dy * dy; if (d < m) { m = d; k = i; } }
      E.id[y * W + x] = k;
    }
  }
  function nou(rodaF) {
    const s = rodaF ? roda() : llavors(E.n);
    assigna(s);
    E.nr = s.length;
    // Veïns: parelles amb prou frontera comuna (més de 2 cel·les), no un sol punt.
    const comp = new Map();
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
      const a = E.id[y * W + x];
      for (const [dx, dy] of [[1, 0], [0, 1]]) {
        if (x + dx >= W || y + dy >= H) continue;
        const b = E.id[(y + dy) * W + x + dx];
        if (a !== b) { const k = a < b ? a * 1000 + b : b * 1000 + a; comp.set(k, (comp.get(k) || 0) + 1); }
      }
    }
    E.veins = Array.from({ length: E.nr }, () => []);
    for (const [k, c] of comp) if (c > 2) { const a = Math.floor(k / 1000), b = k % 1000; E.veins[a].push(b); E.veins[b].push(a); }
    E.col = new Array(E.nr).fill(-1); E.msg = ''; E.ok = false;
    pinta();
  }

  // Acoloriment amb k colors per tornada enrere (les regions amb més veïns primer).
  function acoloreix(k) {
    const ordre = [...Array(E.nr).keys()].sort((a, b) => E.veins[b].length - E.veins[a].length);
    const c = new Array(E.nr).fill(-1);
    let passos = 0;
    (function rec(i) {
      if (i === ordre.length) return true;
      if (++passos > 2e6) return false;
      const r = ordre[i];
      for (let q = 0; q < k; q++) {
        if (E.veins[r].some(v => c[v] === q)) continue;
        c[r] = q; if (rec(i + 1)) return true;
      }
      c[r] = -1; return false;
    })(0) ? (E.sol = c) : (E.sol = null);
    return E.sol;
  }

  function conflictes() { let n = 0; E.col.forEach((c, a) => { if (c >= 0) E.veins[a].forEach(b => { if (b > a && E.col[b] === c) n++; }); }); return n; }

  function pinta() {
    const img = cx.createImageData(W * P, H * P), d = img.data;
    const rgb = COLORS.map(h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)));
    const fosc = document.documentElement.dataset.theme === 'dark';
    const buit = fosc ? [38, 38, 38] : [248, 248, 246];
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
      const r = E.id[y * W + x];
      const vora = (x + 1 < W && E.id[y * W + x + 1] !== r) || (y + 1 < H && E.id[(y + 1) * W + x] !== r);
      let c = E.col[r] >= 0 ? rgb[E.col[r]] : buit;
      if (vora) {
        const s = x + 1 < W && E.id[y * W + x + 1] !== r ? E.id[y * W + x + 1] : E.id[(y + 1) * W + x];
        c = E.col[r] >= 0 && E.col[r] === E.col[s] && E.veins[r].includes(s) ? [220, 38, 38] : (fosc ? [200, 200, 200] : [40, 40, 40]);
      }
      for (let py = 0; py < P; py++) for (let px = 0; px < P; px++) {
        const o = ((y * P + py) * W * P + x * P + px) * 4;
        d[o] = c[0]; d[o + 1] = c[1]; d[o + 2] = c[2]; d[o + 3] = 255;
      }
    }
    cx.putImageData(img, 0, 0);
    const f = E.col.filter(c => c >= 0).length, cf = conflictes();
    const usats = new Set(E.col.filter(c => c >= 0)).size;
    E.ok = f === E.nr && cf === 0;
    $('#qc-estat').textContent = TX.estat(f, E.nr, cf) + (f ? ' · ' + TX.usa(usats) : '');
    $('#qc-msg').textContent = E.msg || (E.ok ? TX.ok(usats) : '');
    $('#qc-msg').className = 'kb-msg' + (E.ok ? ' ok' : '');
    arrel.querySelectorAll('[data-pinzell]').forEach(b => { const on = +b.dataset.pinzell === E.pinzell; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    arrel.querySelectorAll('[data-n]').forEach(b => { const on = +b.dataset.n === E.n; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
  }

  // Tocar una regió la pinta amb el pinzell triat (−1 = esborrar).
  cv.addEventListener('pointerdown', ev => {
    const rc = cv.getBoundingClientRect();
    const x = Math.floor((ev.clientX - rc.left) / rc.width * W), y = Math.floor((ev.clientY - rc.top) / rc.height * H);
    if (x < 0 || y < 0 || x >= W || y >= H) return;
    const r = E.id[y * W + x];
    E.col[r] = E.col[r] === E.pinzell ? -1 : E.pinzell;
    E.msg = ''; pinta();
  });
  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button'); if (!b) return;
    if (b.dataset.pinzell != null) { E.pinzell = +b.dataset.pinzell; pinta(); }
    else if (b.dataset.n) { E.n = +b.dataset.n; nou(false); }
    else if (b.id === 'qc-nou') nou(false);
    else if (b.id === 'qc-roda') nou(true);
    else if (b.id === 'qc-buida') { E.col.fill(-1); E.msg = ''; pinta(); }
    else if (b.id === 'qc-quatre') { const s = acoloreix(4); if (s) { E.col = s.slice(); E.msg = TX.quatre; } pinta(); }
    else if (b.id === 'qc-tres') { const s = acoloreix(3); if (s) { E.col = s.slice(); E.msg = TX.tres; } else E.msg = TX.notres; pinta(); }
  });
  nou(false);
})();
