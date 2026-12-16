// ─── EL TEOREMA DE PITÀGORES, al racó «Jocs i curiositats» (/docencia/juegos/pitagoras/).
// Quatre demostracions que es mouen: el trencaclosques dels quatre triangles,
// la d'Euclides amb cisallaments i un gir, la cadira de Bhaskara i el trapezi de
// Garfield. Cada triangle es mou com un sòlid rígid (gir + translació).
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: {
      pas: { puzzle: ['Cuatro triángulos iguales dentro de un cuadrado de lado a + b. Lo que queda libre es un cuadrado de lado c.', 'Movemos los triángulos sin girarlos. El cuadrado grande no cambia, y lo que queda libre ahora son dos cuadrados: a² y b².', 'Lo que queda libre mide lo mismo en los dos casos: c² = a² + b².'],
        euclides: ['El cuadrado de cada cateto se inclina sin cambiar su base ni su altura: el área no cambia.', 'Cada paralelogramo gira 90° alrededor de un vértice del triángulo.', 'Se vuelve a inclinar hasta ser un rectángulo dentro del cuadrado de la hipotenusa. Los dos rectángulos llenan c².'],
        bhaskara: ['El cuadrado de la hipotenusa se parte en cuatro triángulos y un cuadradito de lado b − a.', 'Dos triángulos se mueven y giran; los otros dos y el cuadradito se quedan quietos.', 'Las mismas piezas forman ahora una «silla»: un cuadrado a² junto a un cuadrado b².'],
        garfield: ['Dos copias del triángulo y un triángulo rectángulo isósceles de catetos c forman un trapecio.', 'Área del trapecio: (a + b)/2 · (a + b). Área de las piezas: ab/2 + ab/2 + c²/2.', 'Igualando: (a + b)² = 2ab + c², es decir, a² + b² = c².'] },
      a: 'Cateto a', b: 'Cateto b', c: 'Hipotenusa c', suma: 'a² + b²', c2: 'c²',
    },
    ca: {
      pas: { puzzle: ['Quatre triangles iguals dins d\'un quadrat de costat a + b. El que queda lliure és un quadrat de costat c.', 'Movem els triangles sense girar-los. El quadrat gran no canvia, i ara el que queda lliure són dos quadrats: a² i b².', 'El que queda lliure fa el mateix en els dos casos: c² = a² + b².'],
        euclides: ['El quadrat de cada catet s\'inclina sense canviar-ne la base ni l\'altura: l\'àrea no canvia.', 'Cada paral·lelogram gira 90° al voltant d\'un vèrtex del triangle.', 'Es torna a inclinar fins a ser un rectangle dins del quadrat de la hipotenusa. Els dos rectangles omplen c².'],
        bhaskara: ['El quadrat de la hipotenusa es parteix en quatre triangles i un quadradet de costat b − a.', 'Dos triangles es mouen i giren; els altres dos i el quadradet es queden quiets.', 'Les mateixes peces formen ara una «cadira»: un quadrat a² al costat d\'un quadrat b².'],
        garfield: ['Dues còpies del triangle i un triangle rectangle isòsceles de catets c formen un trapezi.', 'Àrea del trapezi: (a + b)/2 · (a + b). Àrea de les peces: ab/2 + ab/2 + c²/2.', 'Igualant: (a + b)² = 2ab + c², és a dir, a² + b² = c².'] },
      a: 'Catet a', b: 'Catet b', c: 'Hipotenusa c', suma: 'a² + b²', c2: 'c²',
    },
    en: {
      pas: { puzzle: ['Four equal triangles inside a square of side a + b. The free space is a square of side c.', 'We slide the triangles without turning them. The big square does not change, and the free space is now two squares: a² and b².', 'The free space is the same in both cases: c² = a² + b².'],
        euclides: ['The square on each leg is sheared without changing its base or height: the area stays the same.', 'Each parallelogram turns 90° about a vertex of the triangle.', 'It is sheared again into a rectangle inside the square on the hypotenuse. The two rectangles fill c².'],
        bhaskara: ['The square on the hypotenuse is cut into four triangles and a small square of side b − a.', 'Two triangles move and turn; the other two and the small square stay put.', 'The same pieces now make a “chair”: a square a² next to a square b².'],
        garfield: ['Two copies of the triangle and an isosceles right triangle with legs c make a trapezoid.', 'Area of the trapezoid: (a + b)/2 · (a + b). Area of the pieces: ab/2 + ab/2 + c²/2.', 'Setting them equal: (a + b)² = 2ab + c², that is, a² + b² = c².'] },
      a: 'Leg a', b: 'Leg b', c: 'Hypotenuse c', suma: 'a² + b²', c2: 'c²',
    },
  };
  const TX = TT[L] || TT.es;
  const f = (x, d = 2) => x.toLocaleString(LOC, { minimumFractionDigits: d, maximumFractionDigits: d });
  const lerp = (p, q, t) => [p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t];
  const rot = (p, c, th) => { const s = Math.sin(th), k = Math.cos(th), x = p[0] - c[0], y = p[1] - c[1]; return [c[0] + x * k - y * s, c[1] + x * s + y * k]; };
  const ease = t => t < 0 ? 0 : t > 1 ? 1 : t * t * (3 - 2 * t);
  // Triangle rectangle rígid: angle recte a R, catet a en la direcció th, catet b a th + 90°.
  const tri = (R, th, a, b) => [R, [R[0] + a * Math.cos(th), R[1] + a * Math.sin(th)], [R[0] - b * Math.sin(th), R[1] + b * Math.cos(th)]];
  const cen = T => [(T[0][0] + T[1][0] + T[2][0]) / 3, (T[0][1] + T[1][1] + T[2][1]) / 3];
  // Interpola dos posicions del mateix triangle: gir pel camí curt i el centre en línia recta.
  function moviment(R1, th1, R2, th2, a, b, t) {
    let d = th2 - th1; while (d > Math.PI) d -= 2 * Math.PI; while (d < -Math.PI) d += 2 * Math.PI;
    const T1 = tri(R1, th1, a, b), T2 = tri(R2, th1 + d, a, b), c1 = cen(T1), c2 = cen(T2);
    const c = lerp(c1, c2, t), th = d * t;
    return T1.map(p => { const q = rot(p, c1, th); return [q[0] + c[0] - c1[0], q[1] + c[1] - c1[1]]; });
  }

  // Cada demostració torna les peces per a un temps t de 0 a 1.
  const DEM = {
    puzzle(a, b, t) {
      const S = a + b, u = ease(t), P = [];
      P.push({ q: [[0, 0], [S, 0], [S, S], [0, S]], c: 'vora' });
      const ini = [[[0, 0], 0], [[S, 0], Math.PI / 2], [[S, S], Math.PI], [[0, S], -Math.PI / 2]];
      const fi = [[[0, a], 0], [[S, 0], Math.PI / 2], [[a, S], Math.PI], [[a, a], -Math.PI / 2]];
      if (u < 0.02) P.push({ q: [[a, 0], [S, a], [b, S], [0, b]], c: 'c', t: 'c²' });
      if (u > 0.98) { P.push({ q: [[0, 0], [a, 0], [a, a], [0, a]], c: 'a', t: 'a²' }); P.push({ q: [[a, a], [S, a], [S, S], [a, S]], c: 'b', t: 'b²' }); }
      ini.forEach((x, i) => P.push({ q: moviment(x[0], x[1], fi[i][0], fi[i][1], a, b, u), c: 'tri' }));
      return P;
    },
    euclides(a, b, t) {
      // C a l'origen, B sobre l'eix x, A sobre l'eix y.
      const C = [0, 0], B = [a, 0], A = [0, b], c = Math.hypot(a, b);
      const H = [a * b * b / (c * c), a * a * b / (c * c)]; // peu de l'altura des de C
      const P = [{ q: [C, B, A], c: 'tri' }];
      const nAB = [b / c, a / c]; // normal a AB cap a fora
      const D = [B[0] + nAB[0] * c, B[1] + nAB[1] * c], E = [A[0] + nAB[0] * c, A[1] + nAB[1] * c];
      P.push({ q: [B, D, E, A], c: 'vora' });
      const s = t * 3, k = Math.min(Math.floor(s), 2), u = ease(s - k);
      const fase = (X, Y, F, G, th, Hf) => {
        // Quadrat X, Y, G, F sobre el catet XY (X = vèrtex agut, Y = C).
        let q;
        if (k === 0) q = [X, F, lerp(G, Hf.Z1, u), lerp(Y, Hf.Z2, u)];
        else if (k === 1) q = [X, F, Hf.Z1, Hf.Z2].map(p => rot(p, X, th * u));
        else q = [X, Hf.W1, lerp(Hf.W2, Hf.W3, u), lerp(Hf.W4, Hf.W5, u)];
        return q;
      };
      // Catet a (B, C): quadrat cap avall.
      const Fa = [a, -a], Ga = [0, -a];
      // Paral·lelogram B, F, F + (A − B), A; girat −90° al voltant de B: F → C, A → D.
      const pa = fase(B, C, Fa, Ga, Math.PI / 2, { Z1: [Fa[0] - a, Fa[1] + b], Z2: A, W1: C, W2: [C[0] + D[0] - B[0], C[1] + D[1] - B[1]], W3: [H[0] + D[0] - B[0], H[1] + D[1] - B[1]], W4: D, W5: D });
      // A la fase 2 el rectangle és B, H, H + (D − B), D.
      const qa = k === 2 ? [B, lerp(C, H, u), lerp([C[0] + D[0] - B[0], C[1] + D[1] - B[1]], [H[0] + D[0] - B[0], H[1] + D[1] - B[1]], u), D] : pa;
      // Catet b (A, C): quadrat cap a l'esquerra.
      const Fb = [-b, b], Gb = [-b, 0];
      const pb = k === 2 ? [A, lerp(C, H, u), lerp([C[0] + E[0] - A[0], C[1] + E[1] - A[1]], [H[0] + E[0] - A[0], H[1] + E[1] - A[1]], u), E]
        : k === 0 ? [A, Fb, lerp(Gb, [Fb[0] + a, Fb[1] - b], u), lerp(C, B, u)]
          : [A, Fb, [Fb[0] + a, Fb[1] - b], B].map(p => rot(p, A, -Math.PI / 2 * u));
      P.push({ q: qa, c: 'a', t: k === 2 && u > 0.98 ? 'a²' : k === 0 && u < 0.02 ? 'a²' : '' });
      P.push({ q: pb, c: 'b', t: k === 2 && u > 0.98 ? 'b²' : k === 0 && u < 0.02 ? 'b²' : '' });
      return P;
    },
    bhaskara(a, b, t) {
      if (a > b) { const r = this.bhaskara(b, a, t); r.forEach(p => { p.q = p.q.map(q => [q[0], q[1]]); if (p.c === 'a') p.c = 'b'; else if (p.c === 'b') p.c = 'a'; p.t = p.t === 'a²' ? 'b²' : p.t === 'b²' ? 'a²' : p.t; }); return r; }
      const u = ease(t), P = [];
      // Quadrat c: (0, b), (a, 0), (a + b, a), (b, a + b). Els dos de dalt van a baix.
      P.push({ q: [[a, b], [b, b], [b, a], [a, a]].map(p => [p[0], p[1]]), c: 'peti' });
      P.push({ q: tri([a, b], Math.PI, a, b), c: 'tri' }); // el tallat de baix a l'esquerra, girat 180°
      P.push({ q: tri([a, a], -Math.PI / 2, a, b), c: 'tri' }); // el tallat de baix a la dreta, girat 180°
      P.push({ q: moviment([b, b], Math.PI / 2, [0, 0], 0, a, b, u), c: 'tri2' });
      P.push({ q: moviment([b, a], 0, [a + b, 0], Math.PI / 2, a, b, u), c: 'tri2' });
      if (u < 0.02) P.push({ q: [[0, b], [a, 0], [a + b, a], [b, a + b]], c: 'vora', t: 'c²' });
      if (u > 0.98) { P.push({ q: [[0, 0], [b, 0], [b, b], [0, b]], c: 'vora', t: 'b²' }); P.push({ q: [[b, 0], [a + b, 0], [a + b, a], [b, a]], c: 'vora', t: 'a²' }); }
      return P;
    },
    garfield(a, b, t) {
      // Trapezi amb els costats paral·lels verticals (a i b) i amplada a + b.
      const s = t * 3, P = [{ q: [[0, 0], [a + b, 0], [a + b, b], [0, a]], c: 'vora' }];
      P.push({ q: [[0, 0], [b, 0], [0, a]], c: 'tri', t: 'ab/2' });
      if (s > 0.5) P.push({ q: [[b, 0], [a + b, 0], [a + b, b]], c: 'tri', t: 'ab/2' });
      if (s > 1.2) P.push({ q: [[0, a], [b, 0], [a + b, b]], c: 'c', t: 'c²/2' });
      return P;
    },
  };

  if (typeof module !== 'undefined') { module.exports = { DEM, tri, moviment }; return; }

  const arrel = document.getElementById('pitagoras');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#pt-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 520;
  const E = { d: 'puzzle', t: 0, juga: false, ant: 0 };
  const col = dk => ({ a: dk ? '#c57a12' : '#f4a261', b: dk ? '#2b6f60' : '#2a9d8f', c: dk ? '#4b6fa5' : '#8ecae6', tri: dk ? '#8a7a3a' : '#e9c46a', tri2: dk ? '#a5673a' : '#f6bd60', peti: dk ? '#666' : '#d8d8d8', vora: 'none' });
  function caixa(ps) { let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9; for (const p of ps) for (const q of p.q) { x0 = Math.min(x0, q[0]); y0 = Math.min(y0, q[1]); x1 = Math.max(x1, q[0]); y1 = Math.max(y1, q[1]); } return [x0, y0, x1, y1]; }
  function pinta() {
    const ang = +$('#pt-f').value * Math.PI / 180, c = 1, a = c * Math.cos(ang), b = c * Math.sin(ang);
    const dk = document.documentElement.dataset.theme === 'dark', C = col(dk);
    // Escala fixa per a tota l'animació: caixa de l'inici i del final (i del mig a Euclides).
    const tots = [0, 0.34, 0.5, 0.67, 1].flatMap(t => DEM[E.d](a, b, t));
    const [x0, y0, x1, y1] = caixa(tots), S = Math.min((CW - 60) / (x1 - x0), (CH - 60) / (y1 - y0));
    const ox = (CW - S * (x1 + x0)) / 2, oy = (CH + S * (y1 + y0)) / 2, P = p => [ox + S * p[0], oy - S * p[1]];
    cx.clearRect(0, 0, CW, CH);
    const peces = DEM[E.d](a, b, E.t);
    for (const p of peces) {
      cx.beginPath(); p.q.forEach((q, i) => { const r = P(q); i ? cx.lineTo(...r) : cx.moveTo(...r); }); cx.closePath();
      if (C[p.c] !== 'none') { cx.fillStyle = C[p.c]; cx.globalAlpha = p.c === 'a' || p.c === 'b' || p.c === 'c' ? 0.85 : 1; cx.fill(); cx.globalAlpha = 1; }
      cx.strokeStyle = dk ? '#ddd' : '#333'; cx.lineWidth = p.c === 'vora' ? 1.4 : 1.6; if (p.c === 'vora') cx.setLineDash([6, 5]); cx.stroke(); cx.setLineDash([]);
    }
    cx.fillStyle = dk ? '#fff' : '#111'; cx.font = '600 22px system-ui, sans-serif'; cx.textAlign = 'center'; cx.textBaseline = 'middle';
    for (const p of peces) if (p.t) { const m = p.q.reduce((s, q) => [s[0] + q[0] / p.q.length, s[1] + q[1] / p.q.length], [0, 0]); cx.fillText(p.t, ...P(m)); }
    cx.textAlign = 'left'; cx.textBaseline = 'alphabetic';
    const pas = TX.pas[E.d], k = E.t < 0.02 ? 0 : E.t > 0.98 ? 2 : 1;
    $('#pt-msg').textContent = pas[E.d === 'euclides' ? Math.min(2, Math.floor(E.t * 3)) : E.d === 'garfield' ? Math.min(2, Math.floor(E.t * 3)) : k];
    $('#pt-t').value = Math.round(E.t * 1000);
    const A = a * 5, B = b * 5, Cc = 5;
    $('#pt-dades').innerHTML = `<div><dt>${TX.a}</dt><dd>${f(A)}</dd></div><div><dt>${TX.b}</dt><dd>${f(B)}</dd></div><div><dt>${TX.c}</dt><dd>${f(Cc)}</dd></div><div><dt>${TX.suma}</dt><dd>${f(A * A)} + ${f(B * B)} = ${f(A * A + B * B)}</dd></div><div><dt>${TX.c2}</dt><dd>${f(Cc * Cc)}</dd></div>`;
  }
  function pas(ara) {
    if (!E.juga) return;
    const dt = Math.min(0.05, (ara - E.ant) / 1000); E.ant = ara;
    E.t = Math.min(1, E.t + dt / (E.d === 'puzzle' || E.d === 'bhaskara' ? 3 : 6));
    pinta();
    if (E.t >= 1) { E.juga = false; return; }
    requestAnimationFrame(pas);
  }
  function juga() { if (E.t >= 1) E.t = 0; E.juga = true; E.ant = performance.now(); requestAnimationFrame(pas); }
  function tria() { arrel.querySelectorAll('[data-d]').forEach(b => { const on = b.dataset.d === E.d; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); }); }
  arrel.querySelectorAll('[data-d]').forEach(b => b.addEventListener('click', () => { E.d = b.dataset.d; E.t = 0; E.juga = false; tria(); pinta(); }));
  $('#pt-juga').addEventListener('click', juga);
  $('#pt-t').addEventListener('input', () => { E.juga = false; E.t = +$('#pt-t').value / 1000; pinta(); });
  $('#pt-f').addEventListener('input', pinta);
  new MutationObserver(pinta).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  tria(); pinta();
})();
