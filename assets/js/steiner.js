// ─── SUPERFÍCIES MÍNIMES, al racó «Jocs i curiositats» (/docencia/juegos/superficies-minimas/).
// Tres coses que fa una pel·lícula de sabó: dues bombolles que s'ajunten amb una paret
// comuna (a 120°), unir uns pobles amb el camí més curt (arbre de
// Steiner, amb angles de 120°) i la catenoide entre dos anells, que es trenca quan els anells
// se separen massa.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { pm1: 'Dos pompas sueltas son esferas: es la forma con menos superficie para el aire que llevan dentro. Arrastra la de la derecha hasta que toque la otra.', pm2: 'Se han juntado: comparten una pared y las tres películas se encuentran a 120°. ', pla: 'Son iguales: la pared es plana.', corba: 'La pared se curva hacia la grande, porque la pequeña tiene más presión.', r1: 'Radio de la primera', r2: 'Radio de la segunda', rp: 'Radio de la pared', inf: 'plana', mst: 'Uniendo solo pueblos', st: 'Con puntos de Steiner', estalvi: 'Ahorro', sep: 'Separación entre aros', area: 'Área de la pompa', discs: 'Área de los dos discos', trenca: 'Los aros están demasiado separados: la pompa se rompe y quedan dos discos planos.', meta: 'La pompa aguanta, aunque dos discos tendrían menos área: está a punto de romperse.', ok: 'La pompa toma la forma de una catenoide, la superficie de área mínima entre los dos aros.',
      mc: { tetra: 'Al sacar un tetraedro de alambre del agua jabonosa, seis películas triangulares van de cada arista al centro.', cub: 'Con un cubo aparecen trece películas y un cuadradito en el medio, que no toca ninguna arista.', prisma: 'Con un prisma triangular, las películas se juntan en una línea vertical en el centro.' }, mcg: 'Arrastra para girarlo.', pel: 'Películas', lin: 'Líneas de Plateau', ang: 'Ángulos', angv: '120° y 109,5°' },
    ca: { pm1: 'Dues bombolles soltes són esferes: és la forma amb menys superfície per a l\'aire que porten a dins. Arrossega la de la dreta fins que toqui l\'altra.', pm2: 'S\'han ajuntat: comparteixen una paret i les tres pel·lícules es troben a 120°. ', pla: 'Són iguals: la paret és plana.', corba: 'La paret es corba cap a la gran, perquè la petita té més pressió.', r1: 'Radi de la primera', r2: 'Radi de la segona', rp: 'Radi de la paret', inf: 'plana', mst: 'Unint només pobles', st: 'Amb punts de Steiner', estalvi: 'Estalvi', sep: 'Separació entre anells', area: 'Àrea de la bombolla', discs: 'Àrea dels dos discos', trenca: 'Els anells estan massa separats: la bombolla es trenca i queden dos discos plans.', meta: 'La bombolla aguanta, tot i que dos discos tindrien menys àrea: és a punt de trencar-se.', ok: "La bombolla pren la forma d'una catenoide, la superfície d'àrea mínima entre els dos anells.",
      mc: { tetra: "En treure un tetraedre de filferro de l'aigua sabonosa, sis pel·lícules triangulars van de cada aresta al centre.", cub: 'Amb un cub apareixen tretze pel·lícules i un quadradet al mig, que no toca cap aresta.', prisma: 'Amb un prisma triangular, les pel·lícules s\'ajunten en una línia vertical al centre.' }, mcg: 'Arrossega per girar-lo.', pel: 'Pel·lícules', lin: 'Línies de Plateau', ang: 'Angles', angv: '120° i 109,5°' },
    en: { pm1: 'Two free bubbles are spheres: the shape with the least surface for the air inside them. Drag the one on the right until it touches the other.', pm2: 'They have joined: they share a wall and the three films meet at 120°. ', pla: 'They are equal: the wall is flat.', corba: 'The wall bulges into the bigger one, because the smaller one has more pressure.', r1: 'Radius of the first', r2: 'Radius of the second', rp: 'Radius of the wall', inf: 'flat', mst: 'Joining towns only', st: 'With Steiner points', estalvi: 'Saving', sep: 'Distance between rings', area: 'Area of the film', discs: 'Area of the two discs', trenca: 'The rings are too far apart: the film breaks and two flat discs remain.', meta: 'The film holds, although two discs would have less area: it is about to break.', ok: 'The film takes the shape of a catenoid, the surface of least area between the two rings.',
      mc: { tetra: 'Lift a wire tetrahedron out of soapy water and six triangular films run from each edge to the centre.', cub: 'A cube gives thirteen films and a little square in the middle that touches no edge.', prisma: 'With a triangular prism, the films meet along a vertical line in the centre.' }, mcg: 'Drag to turn it.', pel: 'Films', lin: 'Plateau lines', ang: 'Angles', angv: '120° and 109.5°' },
  };
  const TX = TT[L] || TT.es;
  const f = (x, d) => x.toLocaleString(LOC, { maximumFractionDigits: d, minimumFractionDigits: d });
  const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]);
  // Mediana geomètrica de tres punts (Weiszfeld), amb un punt inicial.
  function weber(P, x) {
    for (let it = 0; it < 60; it++) {
      let sx = 0, sy = 0, sw = 0;
      for (const p of P) { const d = Math.max(dist(p, x), 1e-9); sx += p[0] / d; sy += p[1] / d; sw += 1 / d; }
      x = [sx / sw, sy / sw];
    }
    return x;
  }
  function mst(P) {
    const n = P.length, dins = [0], E = []; let tot = 0;
    while (dins.length < n) {
      let m = Infinity, a = -1, b = -1;
      for (const i of dins) for (let j = 0; j < n; j++) if (!dins.includes(j) && dist(P[i], P[j]) < m) { m = dist(P[i], P[j]); a = i; b = j; }
      dins.push(b); E.push([P[a], P[b]]); tot += m;
    }
    return { E, tot, S: [] };
  }
  // Arbre de Steiner per a 3 o 4 pobles (topologies completes, que es degeneren soles si cal).
  function steiner(P) {
    let millor = mst(P);
    if (P.length === 3) {
      const ang = i => { const a = P[i], b = P[(i + 1) % 3], c = P[(i + 2) % 3]; const u = [b[0] - a[0], b[1] - a[1]], v = [c[0] - a[0], c[1] - a[1]]; return Math.acos((u[0] * v[0] + u[1] * v[1]) / (Math.hypot(...u) * Math.hypot(...v))); };
      if ([0, 1, 2].every(i => ang(i) < 2 * Math.PI / 3)) {
        const s = weber(P, [(P[0][0] + P[1][0] + P[2][0]) / 3, (P[0][1] + P[1][1] + P[2][1]) / 3]);
        const tot = P.reduce((t, p) => t + dist(p, s), 0);
        if (tot < millor.tot) millor = { E: P.map(p => [p, s]), tot, S: [s] };
      }
      return millor;
    }
    // Quatre pobles: ordenats al voltant del centre, les dues maneres d'aparellar-los.
    const c = [P.reduce((s, p) => s + p[0], 0) / 4, P.reduce((s, p) => s + p[1], 0) / 4];
    const Q = P.slice().sort((a, b) => Math.atan2(a[1] - c[1], a[0] - c[0]) - Math.atan2(b[1] - c[1], b[0] - c[0]));
    for (const [a, b, d, e] of [[0, 1, 2, 3], [1, 2, 3, 0]]) {
      let s1 = [(Q[a][0] + Q[b][0] + c[0]) / 3, (Q[a][1] + Q[b][1] + c[1]) / 3], s2 = [(Q[d][0] + Q[e][0] + c[0]) / 3, (Q[d][1] + Q[e][1] + c[1]) / 3];
      for (let it = 0; it < 80; it++) { s1 = weber([Q[a], Q[b], s2], s1); s2 = weber([Q[d], Q[e], s1], s2); }
      const tot = dist(Q[a], s1) + dist(Q[b], s1) + dist(s1, s2) + dist(Q[d], s2) + dist(Q[e], s2);
      if (tot < millor.tot - 1e-9) millor = { E: [[Q[a], s1], [Q[b], s1], [s1, s2], [Q[d], s2], [Q[e], s2]], tot, S: [s1, s2] };
    }
    return millor;
  }
  // Catenoide entre dos anells de radi 1 separats h: 1 = c·cosh(h/(2c)); la solució gran o null.
  function catenoide(h) {
    let lo = 0.05, hi = 1, g = c => c * Math.cosh(h / (2 * c)) - 1;
    // g té un mínim; busquem la solució més gran (c més proper a 1).
    let cm = lo, gm = Infinity; for (let c = 0.02; c <= 1; c += 0.001) { const v = g(c); if (v < gm) { gm = v; cm = c; } }
    if (gm > 0) return null;
    lo = cm; hi = 1; for (let i = 0; i < 60; i++) { const m = (lo + hi) / 2; if (g(m) < 0) lo = m; else hi = m; }
    return (lo + hi) / 2;
  }
  // Doble bombolla (tall pel pla dels centres): radis r1 ≤ r2. Distància entre centres
  // d² = r1² + r2² − r1·r2 (les tres pel·lícules a 120°) i paret de radi r1·r2/(r2 − r1).
  function doble(r1, r2) {
    const d = Math.sqrt(r1 * r1 + r2 * r2 - r1 * r2), p = (d * d + r1 * r1 - r2 * r2) / (2 * d), h = Math.sqrt(r1 * r1 - p * p);
    const rp = Math.abs(r2 - r1) < 1e-9 ? Infinity : r1 * r2 / Math.abs(r2 - r1);
    return { d, p, h, rp };
  }
  // Armazons de filferro i la pel·lícula que hi queda (lleis de Plateau). Cares planes:
  // a la realitat algunes es corben una mica. V: vèrtexs del filferro; A: arestes;
  // F: pel·lícules (polígons); B: línies de Plateau (on es troben tres pel·lícules).
  function marc(nom) {
    if (nom === 'tetra') {
      const V = [[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]], O = [0, 0, 0], A = [], F = [];
      for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) { A.push([V[i], V[j]]); F.push([V[i], V[j], O]); }
      return { V, A, F, B: V.map(v => [O, v]) };
    }
    if (nom === 'cub') {
      const s = 0.3, Vx = (x, y, z) => [x, y, z], S = (x, z) => [s * x, 0, s * z], A = [], F = [], B = [];
      const C = [[1, 1], [1, -1], [-1, -1], [-1, 1]];
      for (let k = 0; k < 4; k++) {
        const [x, z] = C[k], [x2, z2] = C[(k + 1) % 4];
        for (const y of [1, -1]) { A.push([Vx(x, y, z), Vx(x2, y, z2)]); F.push([Vx(x, y, z), Vx(x2, y, z2), S(x2, z2), S(x, z)]); B.push([S(x, z), Vx(x, y, z)]); }
        A.push([Vx(x, 1, z), Vx(x, -1, z)]); F.push([Vx(x, 1, z), Vx(x, -1, z), S(x, z)]); B.push([S(x, z), S(x2, z2)]);
      }
      F.push(C.map(([x, z]) => S(x, z)));
      const V = []; for (const x of [1, -1]) for (const y of [1, -1]) for (const z of [1, -1]) V.push([x, y, z]);
      return { V, A, F, B };
    }
    // Prisma triangular: dos punts on es troben quatre línies a 109,47° (tan 19,47° = 0,354).
    const H = 1.15, R = 1.05, dz = R * Math.SQRT2 / 4, T = [0, 1, 2].map(k => { const a = Math.PI / 2 + 2 * Math.PI * k / 3; return [R * Math.cos(a), H, R * Math.sin(a)]; });
    const Bt = T.map(([x, , z]) => [x, -H, z]), P = [0, H - dz, 0], Q = [0, -H + dz, 0], A = [], F = [], B = [[P, Q]];
    for (let k = 0; k < 3; k++) {
      const j = (k + 1) % 3;
      A.push([T[k], T[j]], [Bt[k], Bt[j]], [T[k], Bt[k]]);
      F.push([T[k], T[j], P], [Bt[k], Bt[j], Q], [T[k], Bt[k], Q, P]);
      B.push([P, T[k]], [Q, Bt[k]]);
    }
    return { V: T.concat(Bt), A, F, B };
  }
  if (typeof module !== 'undefined') { module.exports = { steiner, mst, catenoide, doble, marc }; return; }

  const arrel = document.getElementById('superficies');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#sf-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 500;
  const INI = { 3: [[220, 380], [680, 380], [450, 90]], 4: [[230, 110], [670, 110], [670, 400], [230, 400]] };
  const E = { tab: 'marcs', m: 'tetra', rx: -0.45, ry: 0.6, gir: null, auto: true, rot: null,  n: 4, P: INI[4].map(p => p.slice()), drag: -1, bx: 640, juntes: false, arr: false, anim: null };
  // Irisació de pel·lícula prima: franges de colors suaus, amb un toc de llum.
  function irisa(x0, y0, x1, y1, a) {
    const g = cx.createLinearGradient(x0, y0, x1, y1);
    [['#ff7eb6', 0], ['#ffd36e', 0.2], ['#8ff0c8', 0.4], ['#7cc7ff', 0.6], ['#c29bff', 0.8], ['#ff9ad5', 1]].forEach(([c, t]) => g.addColorStop(t, c + Math.round(a * 255).toString(16).padStart(2, '0')));
    return g;
  }
  function brillantor(x, y, r) {
    const g = cx.createRadialGradient(x - r * 0.4, y - r * 0.45, 0, x - r * 0.4, y - r * 0.45, r * 0.5);
    g.addColorStop(0, 'rgba(255,255,255,0.85)'); g.addColorStop(1, 'rgba(255,255,255,0)');
    cx.fillStyle = g; cx.beginPath(); cx.arc(x - r * 0.4, y - r * 0.45, r * 0.5, 0, 2 * Math.PI); cx.fill();
  }
  function fons(dk) {
    const g = cx.createLinearGradient(0, 0, 0, CH); g.addColorStop(0, dk ? '#16212b' : '#eaf4fb'); g.addColorStop(1, dk ? '#0e151c' : '#d6e8f5');
    cx.fillStyle = g; cx.fillRect(0, 0, CW, CH);
  }
  function pintaPompes() {
    const dk = document.documentElement.dataset.theme === 'dark';
    fons(dk);
    const r1 = 130, r2 = 130 * +$('#sf-r').value / 100, a = Math.min(r1, r2), b = Math.max(r1, r2), D = doble(a, b);
    // La primera (radi r1) a l'esquerra; la segona, on s'arrossega o enganxada.
    const c1 = [300, CH / 2];
    if (E.juntes) E.bx = c1[0] + D.d;
    const c2 = [E.bx, CH / 2];
    const ombra = (c, r) => { cx.fillStyle = dk ? 'rgba(0,0,0,0.35)' : 'rgba(30,60,90,0.12)'; cx.beginPath(); cx.ellipse(c[0] + 10, CH - 22, r * 0.8, 10, 0, 0, 2 * Math.PI); cx.fill(); };
    ombra(c1, r1); ombra(c2, r2);
    if (!E.juntes) {
      for (const [c, r] of [[c1, r1], [c2, r2]]) {
        cx.fillStyle = irisa(c[0] - r, c[1] - r, c[0] + r, c[1] + r, 0.28); cx.beginPath(); cx.arc(c[0], c[1], r, 0, 2 * Math.PI); cx.fill();
        cx.strokeStyle = irisa(c[0] + r, c[1] - r, c[0] - r, c[1] + r, 0.9); cx.lineWidth = 3; cx.stroke();
        brillantor(c[0], c[1], r);
      }
    } else {
      // Punts d'unió i arcs exteriors (mesurats des de la bombolla 1).
      const p = r1 <= r2 ? D.p : D.d - D.p, h = D.h, xi = c1[0] + p, t1 = Math.atan2(h, p), t2 = Math.atan2(h, D.d - p);
      cx.beginPath(); cx.arc(c1[0], c1[1], r1, t1, 2 * Math.PI - t1); cx.arc(c2[0], c2[1], r2, Math.PI + t2, Math.PI - t2); cx.closePath();
      cx.fillStyle = irisa(c1[0] - r1, c1[1] - r1, c2[0] + r2, c2[1] + r2, 0.28); cx.fill();
      cx.strokeStyle = irisa(c2[0] + r2, c1[1] - r1, c1[0] - r1, c1[1] + r1, 0.95); cx.lineWidth = 3; cx.stroke();
      // La paret: recta si són iguals; si no, un arc que entra a la gran.
      cx.beginPath();
      if (!isFinite(D.rp)) { cx.moveTo(xi, c1[1] - h); cx.lineTo(xi, c1[1] + h); }
      else {
        const gran = r2 > r1 ? 1 : -1, k = Math.sqrt(D.rp * D.rp - h * h), cxp = xi - gran * k, t = Math.atan2(h, k);
        if (gran > 0) cx.arc(cxp, c1[1], D.rp, -t, t); else cx.arc(cxp, c1[1], D.rp, Math.PI - t, Math.PI + t);
      }
      cx.strokeStyle = dk ? 'rgba(200,220,255,0.9)' : 'rgba(90,110,170,0.85)'; cx.lineWidth = 2.5; cx.stroke();
      // Els 120° a la unió de dalt.
      cx.fillStyle = dk ? '#eee' : '#334155'; cx.font = '600 16px system-ui, sans-serif'; cx.textAlign = 'center';
      cx.beginPath(); cx.arc(xi, c1[1] - h, 5, 0, 2 * Math.PI); cx.fill(); cx.fillText('120°', xi, c1[1] - h - 14);
      cx.beginPath(); cx.arc(xi, c1[1] + h, 5, 0, 2 * Math.PI); cx.fill();
      brillantor(c1[0], c1[1], r1); brillantor(c2[0], c2[1], r2);
    }
    const u = v => f(v / 100, 2);
    $('#sf-dades').innerHTML = `<div><dt>${TX.r1}</dt><dd>${u(r1)}</dd></div><div><dt>${TX.r2}</dt><dd>${u(r2)}</dd></div>` + (E.juntes ? `<div><dt>${TX.rp}</dt><dd>${isFinite(D.rp) ? u(D.rp) : TX.inf}</dd></div>` : '');
    $('#sf-msg').textContent = !E.juntes ? TX.pm1 : TX.pm2 + (isFinite(D.rp) ? TX.corba : TX.pla);
  }

  function pintaMarc() {
    const dk = document.documentElement.dataset.theme === 'dark';
    fons(dk);
    const M = marc(E.m), S = E.m === 'cub' ? 118 : 150, D = 5.5, X0 = CW / 2, Y0 = CH / 2 + 5;
    const cy = Math.cos(E.ry), sy = Math.sin(E.ry), cxr = Math.cos(E.rx), sxr = Math.sin(E.rx);
    const gira = ([x, y, z]) => { const x1 = cy * x + sy * z, z1 = -sy * x + cy * z, y1 = cxr * y - sxr * z1, z2 = sxr * y + cxr * z1; return [x1, y1, z2]; };
    const pr = p => { const [x, y, z] = gira(p), k = D / (D - z); return [X0 + S * x * k, Y0 - S * y * k, z]; };
    const prof = ps => ps.reduce((a, p) => a + gira(p)[2], 0) / ps.length;
    // Ombra a terra.
    cx.fillStyle = dk ? 'rgba(0,0,0,0.35)' : 'rgba(30,60,90,0.12)'; cx.beginPath(); cx.ellipse(X0, CH - 26, 190, 14, 0, 0, 2 * Math.PI); cx.fill();
    const fil = (a, b, front) => { const p = pr(a), q = pr(b); cx.strokeStyle = dk ? (front ? '#d4d4d8' : '#71717a') : (front ? '#3f3f46' : '#a1a1aa'); cx.lineWidth = front ? 5 : 3.5; cx.lineCap = 'round'; cx.beginPath(); cx.moveTo(p[0], p[1]); cx.lineTo(q[0], q[1]); cx.stroke(); };
    const ar = M.A.map(a => [a, prof(a)]);
    for (const [a, z] of ar) if (z < 0) fil(a[0], a[1], false);
    // Pel·lícules de darrere cap endavant, irisades i molt transparents.
    M.F.map(f => [f, prof(f)]).sort((a, b) => a[1] - b[1]).forEach(([f], i) => {
      const ps = f.map(pr), xs = ps.map(p => p[0]), ys = ps.map(p => p[1]);
      const x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
      cx.beginPath(); ps.forEach((p, k) => cx[k ? 'lineTo' : 'moveTo'](p[0], p[1])); cx.closePath();
      cx.fillStyle = i % 2 ? irisa(x0, y0, x1, y1, 0.3) : irisa(x1, y0, x0, y1, 0.3); cx.fill();
      cx.strokeStyle = dk ? 'rgba(255,255,255,0.18)' : 'rgba(255,255,255,0.55)'; cx.lineWidth = 1; cx.stroke();
    });
    // Línies de Plateau: on es troben tres pel·lícules.
    for (const [a, b] of M.B) { const p = pr(a), q = pr(b); cx.strokeStyle = irisa(p[0], p[1], q[0], q[1], 1); cx.lineWidth = 3; cx.beginPath(); cx.moveTo(p[0], p[1]); cx.lineTo(q[0], q[1]); cx.stroke(); }
    for (const [a, z] of ar) if (z >= 0) fil(a[0], a[1], true);
    $('#sf-dades').innerHTML = `<div><dt>${TX.pel}</dt><dd>${M.F.length}</dd></div><div><dt>${TX.lin}</dt><dd>${M.B.length}</dd></div><div><dt>${TX.ang}</dt><dd>${TX.angv}</dd></div>`;
    $('#sf-msg').textContent = TX.mc[E.m] + ' ' + TX.mcg;
  }
  function pintaSteiner() {
    const dk = document.documentElement.dataset.theme === 'dark';
    fons(dk);
    const M = mst(E.P), S = steiner(E.P);
    cx.setLineDash([7, 7]); cx.strokeStyle = dk ? '#777' : '#b5b5b5'; cx.lineWidth = 3;
    for (const [a, b] of M.E) { cx.beginPath(); cx.moveTo(...a); cx.lineTo(...b); cx.stroke(); }
    cx.setLineDash([]); cx.lineCap = 'round';
    // La pel·lícula, vista des de dalt entre les dues plaques: una franja irisada amb vora fosca.
    for (const [a, b] of S.E) { cx.strokeStyle = dk ? 'rgba(255,255,255,0.12)' : 'rgba(255,255,255,0.9)'; cx.lineWidth = 16; cx.beginPath(); cx.moveTo(...a); cx.lineTo(...b); cx.stroke(); }
    for (const [a, b] of S.E) { cx.strokeStyle = irisa(a[0], a[1], b[0], b[1], 0.95); cx.lineWidth = 7; cx.beginPath(); cx.moveTo(...a); cx.lineTo(...b); cx.stroke(); }
    for (const [a, b] of S.E) { cx.strokeStyle = dk ? '#5fc3ad' : '#15803d'; cx.lineWidth = 1.5; cx.beginPath(); cx.moveTo(...a); cx.lineTo(...b); cx.stroke(); }
    for (const s of S.S) { cx.fillStyle = dk ? '#5fc3ad' : '#15803d'; cx.beginPath(); cx.arc(s[0], s[1], 7, 0, 2 * Math.PI); cx.fill(); cx.font = '13px system-ui, sans-serif'; const dr = s[0] > CW / 2 + 5; cx.textAlign = dr ? 'right' : 'left'; cx.fillText('120°', s[0] + (dr ? -10 : 10), s[1] - 10); cx.textAlign = 'left'; }
    for (const p of E.P) {
      const g = cx.createRadialGradient(p[0] - 4, p[1] - 4, 1, p[0], p[1], 14); g.addColorStop(0, '#f8d2b0'); g.addColorStop(1, dk ? '#b45309' : '#c2410c');
      cx.fillStyle = 'rgba(0,0,0,0.2)'; cx.beginPath(); cx.arc(p[0] + 3, p[1] + 4, 14, 0, 2 * Math.PI); cx.fill();
      cx.fillStyle = g; cx.beginPath(); cx.arc(p[0], p[1], 13, 0, 2 * Math.PI); cx.fill();
    }
    const u = 100 / 440; // 440 px = 100 km (només per donar nombres)
    $('#sf-dades').innerHTML = `<div><dt><span class="sf-l sf-l-m"></span>${TX.mst}</dt><dd>${f(M.tot * u, 1)} km</dd></div><div><dt><span class="sf-l sf-l-s"></span>${TX.st}</dt><dd>${f(S.tot * u, 1)} km</dd></div><div><dt>${TX.estalvi}</dt><dd>${f(100 * (1 - S.tot / M.tot), 1)} %</dd></div>`;
    $('#sf-msg').textContent = '';
  }
  function pintaBombolla() {
    const dk = document.documentElement.dataset.theme === 'dark';
    fons(dk);
    const h = +$('#sf-h').value / 100, c = catenoide(h), S = 170, X0 = CW / 2, Y0 = CH / 2;
    $('#sf-h-val').textContent = f(h, 2);
    const anell = x => { cx.strokeStyle = dk ? '#cbd5e1' : '#64748b'; cx.lineWidth = 5; cx.beginPath(); cx.ellipse(X0 + x * S, Y0, 0.28 * S, S, 0, 0, 2 * Math.PI); cx.stroke(); };
    if (c) {
      // Perfil r(z) = c·cosh(z/c), amb el·lipses per veure-la en 3D.
      cx.fillStyle = irisa(X0 - h / 2 * S, Y0 - S, X0 + h / 2 * S, Y0 + S, 0.32); cx.strokeStyle = irisa(X0 + h / 2 * S, Y0 - S, X0 - h / 2 * S, Y0 + S, 0.9); cx.lineWidth = 2.5;
      cx.beginPath();
      for (let i = 0; i <= 60; i++) { const z = -h / 2 + h * i / 60; cx.lineTo(X0 + z * S, Y0 - c * Math.cosh(z / c) * S); }
      for (let i = 60; i >= 0; i--) { const z = -h / 2 + h * i / 60; cx.lineTo(X0 + z * S, Y0 + c * Math.cosh(z / c) * S); }
      cx.closePath(); cx.fill(); cx.stroke();
      cx.lineWidth = 1.2;
      for (let i = 1; i < 10; i++) { const z = -h / 2 + h * i / 10, r = c * Math.cosh(z / c); cx.strokeStyle = irisa(X0, Y0 - S * r, X0, Y0 + S * r, 0.55); cx.beginPath(); cx.ellipse(X0 + z * S, Y0, 0.28 * S * r, S * r, 0, -Math.PI / 2, Math.PI / 2); cx.stroke(); }
      // Reflex de llum al coll de la bombolla.
      const g = cx.createLinearGradient(0, Y0 - c * S, 0, Y0 - c * S + 40); g.addColorStop(0, 'rgba(255,255,255,0.7)'); g.addColorStop(1, 'rgba(255,255,255,0)');
      cx.fillStyle = g; cx.beginPath(); cx.ellipse(X0, Y0 - c * S + 14, Math.max(10, h * S * 0.3), 9, 0, 0, 2 * Math.PI); cx.fill();
    } else {
      for (const x of [-h / 2, h / 2]) { cx.fillStyle = irisa(X0 + x * S, Y0 - S, X0 + x * S, Y0 + S, 0.4); cx.beginPath(); cx.ellipse(X0 + x * S, Y0, 0.28 * S, S, 0, 0, 2 * Math.PI); cx.fill(); }
    }
    anell(-h / 2); anell(h / 2);
    const Ad = 2 * Math.PI, Ac = c ? Math.PI * c * (h + c * Math.sinh(h / c)) : null;
    $('#sf-dades').innerHTML = `<div><dt>${TX.sep}</dt><dd>${f(h, 2)}</dd></div><div><dt>${TX.area}</dt><dd>${Ac ? f(Ac, 2) : '—'}</dd></div><div><dt>${TX.discs}</dt><dd>${f(Ad, 2)}</dd></div>`;
    $('#sf-msg').textContent = !c ? TX.trenca : Ac > Ad ? TX.meta : TX.ok;
  }
  function pinta() {
    arrel.dataset.tab = E.tab;
    arrel.querySelectorAll('[data-tab]').forEach(b => { if (b === arrel) return; const on = b.dataset.tab === E.tab; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    arrel.querySelectorAll('[data-n]').forEach(b => { const on = +b.dataset.n === E.n; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    arrel.querySelectorAll('[data-m]').forEach(b => { const on = b.dataset.m === E.m; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    E.tab === 'marcs' ? pintaMarc() : E.tab === 'steiner' ? pintaSteiner() : E.tab === 'aros' ? pintaBombolla() : pintaPompes();
    if (E.tab === 'marcs' && E.auto && !E.rot) E.rot = setInterval(() => { if (E.tab !== 'marcs' || !E.auto) { clearInterval(E.rot); E.rot = null; return; } E.ry += 0.012; pintaMarc(); }, 40);
  }
  const punt = ev => { const r = cv.getBoundingClientRect(); return [(ev.clientX - r.left) * CW / r.width, (ev.clientY - r.top) * CH / r.height]; };
  cv.addEventListener('pointerdown', ev => { if (E.tab === 'pompes') { const p = punt(ev), r2 = 130 * +$('#sf-r').value / 100; if (dist(p, [E.bx, CH / 2]) < r2 + 10) { E.arr = true; cv.setPointerCapture(ev.pointerId); } return; } }, true);
  cv.addEventListener('pointermove', ev => {
    if (!E.arr) return;
    const x = punt(ev)[0], r2 = 130 * +$('#sf-r').value / 100, D = doble(Math.min(130, r2), Math.max(130, r2));
    if (E.juntes) { if (x > 300 + 130 + r2 + 40) { E.juntes = false; E.bx = Math.min(CW - r2 - 5, x); } }
    else { E.bx = Math.max(300 + D.d, Math.min(CW - r2 - 5, x)); if (E.bx <= 300 + 130 + r2) E.juntes = true; }
    pinta();
  });
  cv.addEventListener('pointerup', () => { E.arr = false; });
  cv.addEventListener('pointerdown', ev => { if (E.tab !== 'marcs') return; E.auto = false; E.gir = [ev.clientX, ev.clientY]; cv.setPointerCapture(ev.pointerId); });
  cv.addEventListener('pointermove', ev => { if (!E.gir) return; const r = cv.getBoundingClientRect(); E.ry += (ev.clientX - E.gir[0]) / r.width * 4; E.rx = Math.max(-1.4, Math.min(1.4, E.rx + (ev.clientY - E.gir[1]) / r.height * 3)); E.gir = [ev.clientX, ev.clientY]; pintaMarc(); });
  cv.addEventListener('pointerup', () => { E.gir = null; });
  cv.addEventListener('pointerdown', ev => { if (E.tab !== 'steiner') return; const p = punt(ev); let m = 40; E.P.forEach((q, i) => { const d = dist(p, q); if (d < m) { m = d; E.drag = i; } }); if (E.drag >= 0) cv.setPointerCapture(ev.pointerId); });
  cv.addEventListener('pointermove', ev => { if (E.drag < 0) return; const p = punt(ev); E.P[E.drag] = [Math.max(15, Math.min(CW - 15, p[0])), Math.max(15, Math.min(CH - 15, p[1]))]; pinta(); });
  cv.addEventListener('pointerup', () => { E.drag = -1; });
  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button'); if (!b) return;
    if (b.dataset.tab) { E.tab = b.dataset.tab; pinta(); }
    else if (b.dataset.m) { E.m = b.dataset.m; pinta(); }
    else if (b.dataset.n) { E.n = +b.dataset.n; E.P = INI[E.n].map(p => p.slice()); pinta(); }
  });
  $('#sf-h').addEventListener('input', pinta);
  $('#sf-r').addEventListener('input', () => { if (!E.juntes) E.bx = Math.max(E.bx, Math.min(CW - 135, 300 + 130 + 130 * +$('#sf-r').value / 100 + 30)); pinta(); });
  $('#sf-separa').addEventListener('click', () => { E.juntes = false; E.bx = 300 + 130 + 130 * +$('#sf-r').value / 100 + 60; pinta(); });
  new MutationObserver(pinta).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  pinta();
})();
