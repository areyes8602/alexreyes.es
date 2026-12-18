/* Mòdul de grafs dels apunts fixos d'IB AI HL (unitat Xarxes i grafs).
 *
 * Cada <div class="mini-app" data-app="grafo" data-modo="…" data-g='{…}'> de la
 * pàgina és un graf que es pot tocar: els vèrtexs s'arrosseguen, les arestes es
 * poden afegir, esborrar i canviar de pes, i cada «modo» hi afegeix una eina
 * (graus, matriu d'adjacència i potències, matriu de transició, Euler,
 * Kruskal i Prim pas a pas, carter xinès, viatjant). SVG propi, sense
 * biblioteques; colors de les variables de apunts.css, així el mode fosc va sol.
 *
 * data-g: { "v": [["A", x, y], …] (x, y de 0 a 100), "e": [["A", "B", pes], …],
 *           "dir": false, "pesos": true, "edita": true, "inici": "A" }
 * Els textos s'escriuen en castellà i es tradueixen a TR; en anglès, punt decimal.
 */
(function () {
  'use strict';
  var NS = 'http://www.w3.org/2000/svg';
  var LANG = (typeof document !== 'undefined' && (document.documentElement.lang || 'es').slice(0, 2)) || 'es';
  var TR = {
    ca: {
      'Mover': 'Moure', 'Añadir arista': 'Afegir aresta', 'Borrar': 'Esborrar', 'Añadir vértice': 'Afegir vèrtex', 'Restablecer': 'Restableix',
      'Pesos': 'Pesos', 'Peso de': 'Pes de', 'Toca dos vértices para unirlos.': 'Toca dos vèrtexs per unir-los.',
      'Toca un vértice o una arista para borrarlo.': 'Toca un vèrtex o una aresta per esborrar-lo.',
      'Toca un espacio vacío para añadir un vértice.': 'Toca un espai buit per afegir un vèrtex.',
      'Arrastra los vértices; toca un peso para cambiarlo.': 'Arrossega els vèrtexs; toca un pes per canviar-lo.',
      'Arrastra los vértices.': 'Arrossega els vèrtexs.',
      'vértices': 'vèrtexs', 'aristas': 'arestes', 'Suma de grados': 'Suma de graus', 'grado': 'grau',
      'Grado de entrada': "Grau d'entrada", 'Grado de salida': 'Grau de sortida',
      'Fuertemente conexo': 'Fortament connex', 'Simple': 'Simple', 'Completo': 'Complet', 'Conexo': 'Connex', 'Árbol': 'Arbre', 'sí': 'sí', 'no': 'no',
      'Potencia': 'Potència', 'Matriz de adyacencia': "Matriu d'adjacència",
      'Toca una casilla para ver los recorridos que cuenta.': 'Toca una casella per veure els recorreguts que compta.',
      'recorridos de longitud': 'recorreguts de longitud', 'de': 'de', 'a': 'a', 'y más': 'i més',
      'Suma de potencias': 'Suma de potències', 'recorridos de longitud ≤': 'recorreguts de longitud ≤',
      'Matriz de transición': 'Matriu de transició', 'desde': 'des de', 'hacia': 'cap a',
      'Estado estacionario': 'Estat estacionari', 'Pasear': 'Passeja', 'Parar': 'Atura', 'pasos': 'passos',
      'Visitas': 'Visites', 'Proporción de visitas': 'Proporció de visites',
      'Vértices impares': 'Vèrtexs senars', 'ninguno': 'cap',
      'Tiene circuito euleriano: todos los grados son pares.': 'Té circuit eulerià: tots els graus són parells.',
      'Tiene sendero euleriano (no circuito): empieza en un vértice impar y acaba en el otro.': 'Té sender eulerià (no circuit): comença en un vèrtex senar i acaba en l\'altre.',
      'No tiene sendero euleriano: hay más de dos vértices impares.': 'No té sender eulerià: hi ha més de dos vèrtexs senars.',
      'No es conexo.': 'No és connex.', 'Ciclo hamiltoniano': 'Cicle hamiltonià', 'no hay': 'no n\'hi ha',
      'Recorre: toca aristas seguidas.': 'Recorre: toca arestes seguides.', 'Tu recorrido': 'El teu recorregut',
      'Has pasado por todas las aristas una sola vez.': 'Has passat per totes les arestes un sol cop.',
      'Esa arista no sale de donde estás o ya la has usado.': "Aquesta aresta no surt d'on ets o ja l'has fet servir.",
      'Siguiente paso': 'Pas següent', 'Todo': 'Tot', 'Empezar de nuevo': 'Torna a començar',
      'Empieza en': 'Comença a', 'Peso total': 'Pes total',
      'se añade': "s'afegeix", 'se descarta: formaría un ciclo': 'es descarta: formaria un cicle',
      'Ordena las aristas por peso y añade la más ligera que no forme un ciclo.': "Ordena les arestes per pes i afegeix la més lleugera que no formi un cicle.",
      'Desde los vértices ya conectados, añade la arista más ligera que llega a un vértice nuevo.': 'Des dels vèrtexs ja connectats, afegeix l\'aresta més lleugera que arriba a un vèrtex nou.',
      'Árbol generador minimal terminado.': 'Arbre generador minimal acabat.', 'El grafo no es conexo.': 'El graf no és connex.',
      'Tabla': 'Taula', 'Peso de las aristas': 'Pes de les arestes', 'Emparejamientos': 'Aparellaments',
      'mejor': 'millor', 'Ruta mínima': 'Ruta mínima', 'aristas que se repiten': 'arestes que es repeteixen',
      'Distancias mínimas': 'Distàncies mínimes', 'Vecino más cercano': 'Veí més proper', 'Vértice borrado': 'Vèrtex esborrat',
      'Límite superior': 'Límit superior', 'Límite inferior': 'Límit inferior', 'Borra': 'Esborra',
      'Árbol generador minimal del resto': 'Arbre generador minimal de la resta', 'las dos aristas más ligeras de': 'les dues arestes més lleugeres de',
      'vuelve a': 'torna a', 'El ciclo óptimo está entre las dos cotas': 'El cicle òptim és entre les dues cotes',
      'Óptimo (probando todos)': 'Òptim (provant-los tots)', 'No se ha podido cargar la mini-app.': "No s'ha pogut carregar la mini-app.",
      'más corto': 'més curt', 'por': 'per',
      'Desde': 'Des de', 'Hasta': 'Fins a', 'actualiza': 'actualitza', 'Ruta más corta': 'Ruta més curta', 'no hay': 'no n\'hi ha',
      'Cada paso fija el vértice con la etiqueta provisional más pequeña y actualiza sus vecinos. Etiqueta: orden | distancia; entre paréntesis, la provisional.': 'Cada pas fixa el vèrtex amb l\'etiqueta provisional més petita i n\'actualitza els veïns. Etiqueta: ordre | distància; entre parèntesis, la provisional.'
    },
    en: {
      'Mover': 'Move', 'Añadir arista': 'Add edge', 'Borrar': 'Delete', 'Añadir vértice': 'Add vertex', 'Restablecer': 'Reset',
      'Pesos': 'Weights', 'Peso de': 'Weight of', 'Toca dos vértices para unirlos.': 'Tap two vertices to join them.',
      'Toca un vértice o una arista para borrarlo.': 'Tap a vertex or an edge to delete it.',
      'Toca un espacio vacío para añadir un vértice.': 'Tap an empty space to add a vertex.',
      'Arrastra los vértices; toca un peso para cambiarlo.': 'Drag the vertices; tap a weight to change it.',
      'Arrastra los vértices.': 'Drag the vertices.',
      'vértices': 'vertices', 'aristas': 'edges', 'Suma de grados': 'Sum of degrees', 'grado': 'degree',
      'Grado de entrada': 'In-degree', 'Grado de salida': 'Out-degree',
      'Fuertemente conexo': 'Strongly connected', 'Simple': 'Simple', 'Completo': 'Complete', 'Conexo': 'Connected', 'Árbol': 'Tree', 'sí': 'yes', 'no': 'no',
      'Potencia': 'Power', 'Matriz de adyacencia': 'Adjacency matrix',
      'Toca una casilla para ver los recorridos que cuenta.': 'Tap an entry to see the walks it counts.',
      'recorridos de longitud': 'walks of length', 'de': 'from', 'a': 'to', 'y más': 'and more',
      'Suma de potencias': 'Sum of powers', 'recorridos de longitud ≤': 'walks of length ≤',
      'Matriz de transición': 'Transition matrix', 'desde': 'from', 'hacia': 'to',
      'Estado estacionario': 'Steady state', 'Pasear': 'Walk', 'Parar': 'Stop', 'pasos': 'steps',
      'Visitas': 'Visits', 'Proporción de visitas': 'Proportion of visits',
      'Vértices impares': 'Odd vertices', 'ninguno': 'none',
      'Tiene circuito euleriano: todos los grados son pares.': 'It has an Eulerian circuit: every degree is even.',
      'Tiene sendero euleriano (no circuito): empieza en un vértice impar y acaba en el otro.': 'It has an Eulerian trail (not a circuit): start at one odd vertex and finish at the other.',
      'No tiene sendero euleriano: hay más de dos vértices impares.': 'It has no Eulerian trail: there are more than two odd vertices.',
      'No es conexo.': 'It is not connected.', 'Ciclo hamiltoniano': 'Hamiltonian cycle', 'no hay': 'none',
      'Recorre: toca aristas seguidas.': 'Trace it: tap edges one after another.', 'Tu recorrido': 'Your trail',
      'Has pasado por todas las aristas una sola vez.': 'You have used every edge exactly once.',
      'Esa arista no sale de donde estás o ya la has usado.': 'That edge does not start where you are, or you have already used it.',
      'Siguiente paso': 'Next step', 'Todo': 'All', 'Empezar de nuevo': 'Start again',
      'Empieza en': 'Start at', 'Peso total': 'Total weight',
      'se añade': 'added', 'se descarta: formaría un ciclo': 'rejected: it would form a cycle',
      'Ordena las aristas por peso y añade la más ligera que no forme un ciclo.': 'Sort the edges by weight and add the lightest one that does not form a cycle.',
      'Desde los vértices ya conectados, añade la arista más ligera que llega a un vértice nuevo.': 'From the vertices already connected, add the lightest edge that reaches a new vertex.',
      'Árbol generador minimal terminado.': 'Minimum spanning tree complete.', 'El grafo no es conexo.': 'The graph is not connected.',
      'Tabla': 'Table', 'Peso de las aristas': 'Weight of the edges', 'Emparejamientos': 'Pairings',
      'mejor': 'best', 'Ruta mínima': 'Least-weight route', 'aristas que se repiten': 'edges repeated',
      'Distancias mínimas': 'Least distances', 'Vecino más cercano': 'Nearest neighbour', 'Vértice borrado': 'Deleted vertex',
      'Límite superior': 'Upper bound', 'Límite inferior': 'Lower bound', 'Borra': 'Delete',
      'Árbol generador minimal del resto': 'Minimum spanning tree of the rest', 'las dos aristas más ligeras de': 'the two lightest edges from',
      'vuelve a': 'back to', 'El ciclo óptimo está entre las dos cotas': 'The optimal cycle lies between the two bounds',
      'Óptimo (probando todos)': 'Optimal (trying them all)', 'No se ha podido cargar la mini-app.': 'The mini-app could not be loaded.',
      'más corto': 'shortest', 'por': 'via',
      'Desde': 'From', 'Hasta': 'To', 'actualiza': 'updates', 'Ruta más corta': 'Shortest route', 'no hay': 'none',
      'Cada paso fija el vértice con la etiqueta provisional más pequeña y actualiza sus vecinos. Etiqueta: orden | distancia; entre paréntesis, la provisional.': 'Each step makes permanent the vertex with the smallest working value and updates its neighbours. Label: order | distance; in brackets, the working value.'
    }
  };
  function T(s) { var d = TR[LANG]; return d && d[s] !== undefined ? d[s] : s; }
  function fmt(x, d) {
    if (!isFinite(x)) return '∞';
    var s = Number(x).toFixed(d === undefined ? 3 : d);
    if (s.indexOf('.') >= 0) s = s.replace(/0+$/, '').replace(/\.$/, '');
    return s.replace('-', '−').replace('.', LANG === 'en' ? '.' : ',');
  }
  function num(v) { v = String(v || '').trim().replace(',', '.'); var n = Number(v); return v !== '' && isFinite(n) ? n : null; }

  // ─── Algorismes (purs: també es proven amb node) ──────────────────────────
  // Un graf: { n, nom[], e: [[i, j, w]], dir }.
  function adjacencia(g) {
    var M = [], i, j;
    for (i = 0; i < g.n; i++) { M.push([]); for (j = 0; j < g.n; j++) M[i].push(0); }
    // Com l'Oxford: en un graf no dirigit un bucle compta 2 (es pot recórrer en tots dos sentits); en un de dirigit, 1.
    g.e.forEach(function (a) { M[a[0]][a[1]]++; if (!g.dir) M[a[1]][a[0]]++; });
    return M;
  }
  function producte(A, B) {
    var n = A.length, C = [];
    for (var i = 0; i < n; i++) { C.push([]); for (var j = 0; j < n; j++) { var s = 0; for (var k = 0; k < n; k++) s += A[i][k] * B[k][j]; C[i].push(s); } }
    return C;
  }
  function potencia(M, k) { var R = M; for (var i = 1; i < k; i++) R = producte(R, M); return R; }
  function graus(g) {
    var gi = [], go = [], i;
    for (i = 0; i < g.n; i++) { gi.push(0); go.push(0); }
    g.e.forEach(function (a) {
      if (g.dir) { go[a[0]]++; gi[a[1]]++; }
      else if (a[0] === a[1]) go[a[0]] += 2;
      else { go[a[0]]++; go[a[1]]++; }
    });
    return g.dir ? { entra: gi, surt: go } : { grau: go };
  }
  function connex(g, fora) {
    var vist = [], i, pila, comp = 0, primer = -1;
    for (i = 0; i < g.n; i++) vist.push(false);
    for (i = 0; i < g.n; i++) if (i !== fora) { primer = i; break; }
    if (primer < 0) return true;
    pila = [primer]; vist[primer] = true;
    while (pila.length) {
      var u = pila.pop(); comp++;
      g.e.forEach(function (a) {
        var v = a[0] === u ? a[1] : (a[1] === u ? a[0] : -1);
        if (v >= 0 && v !== fora && !vist[v]) { vist[v] = true; pila.push(v); }
      });
    }
    return comp === g.n - (fora === undefined || fora < 0 ? 0 : 1);
  }
  // Fortament connex: des de cada vèrtex s'arriba a tots seguint el sentit de les arestes.
  function fortConnex(g) {
    for (var s0 = 0; s0 < g.n; s0++) {
      var vist = [], pila = [s0], c = 1, i;
      for (i = 0; i < g.n; i++) vist.push(i === s0);
      while (pila.length) { var u = pila.pop(); g.e.forEach(function (a) { if (a[0] === u && !vist[a[1]]) { vist[a[1]] = true; c++; pila.push(a[1]); } }); }
      if (c < g.n) return false;
    }
    return true;
  }
  // Recorreguts (walks) de longitud k de i a j, com a llistes de vèrtexs; fins a max.
  function recorreguts(g, i, j, k, max) {
    var out = [], cami = [i];
    (function rec(u, l) {
      if (out.length >= max) return;
      if (l === k) { if (u === j) out.push(cami.slice()); return; }
      g.e.forEach(function (a) {
        var vs = [];
        if (a[0] === u) vs.push(a[1]);
        if (!g.dir && a[1] === u) vs.push(a[0]); // un bucle no dirigit surt dues vegades, com a la matriu
        vs.forEach(function (v) { cami.push(v); rec(v, l + 1); cami.pop(); });
      });
    })(i, 0);
    return out;
  }
  // Matriu de transició per columnes (columna = des d'on, fila = cap on), com a l'IB.
  function transicio(g) {
    var M = adjacencia(g), n = g.n, T = [], i, j;
    for (i = 0; i < n; i++) { T.push([]); for (j = 0; j < n; j++) T[i].push(0); }
    for (j = 0; j < n; j++) {
      var s = 0; for (i = 0; i < n; i++) s += M[j][i];
      for (i = 0; i < n; i++) T[i][j] = s ? M[j][i] / s : 0;
    }
    return T;
  }
  function estacionari(T) {
    var n = T.length, s = [], i, k;
    for (i = 0; i < n; i++) s.push(1 / n);
    for (k = 0; k < 5000; k++) { // amb (I + T)/2 convergeix també si el passeig és periòdic
      var t = [];
      for (i = 0; i < n; i++) { var x = 0; for (var j = 0; j < n; j++) x += T[i][j] * s[j]; t.push((x + s[i]) / 2); }
      s = t;
    }
    return s;
  }
  function kruskal(g) {
    var pare = [], i, passos = [], pes = 0, triades = [];
    for (i = 0; i < g.n; i++) pare.push(i);
    function arrel(x) { while (pare[x] !== x) x = pare[x] = pare[pare[x]]; return x; }
    var ord = g.e.map(function (a, k) { return k; }).sort(function (p, q) { return g.e[p][2] - g.e[q][2] || p - q; });
    ord.forEach(function (k) {
      if (triades.length === g.n - 1) return;
      var a = g.e[k], x = arrel(a[0]), y = arrel(a[1]);
      if (x === y) passos.push({ e: k, ok: false });
      else { pare[x] = y; triades.push(k); pes += a[2]; passos.push({ e: k, ok: true }); }
    });
    return { passos: passos, arestes: triades, pes: pes, complet: triades.length === g.n - 1 };
  }
  function prim(g, inici, fora) {
    var dins = [], passos = [], pes = 0, arestes = [], i, total = 0;
    for (i = 0; i < g.n; i++) { dins.push(false); if (i !== fora) total++; }
    dins[inici] = true;
    var ordre = [inici];
    for (;;) {
      var millor = -1, mw = Infinity, nou = -1;
      g.e.forEach(function (a, k) {
        if (a[0] === fora || a[1] === fora) return;
        var u = a[0], v = a[1];
        if (dins[u] && !dins[v] && a[2] < mw) { mw = a[2]; millor = k; nou = v; }
        else if (dins[v] && !dins[u] && a[2] < mw) { mw = a[2]; millor = k; nou = u; }
      });
      if (millor < 0) break;
      dins[nou] = true; ordre.push(nou); arestes.push(millor); pes += mw; passos.push({ e: millor, v: nou });
    }
    return { passos: passos, arestes: arestes, pes: pes, ordre: ordre, complet: ordre.length === total };
  }
  // Distàncies mínimes (Floyd–Warshall) i el camí per reconstruir-les.
  function distancies(g) {
    var n = g.n, D = [], S = [], i, j, k;
    for (i = 0; i < n; i++) { D.push([]); S.push([]); for (j = 0; j < n; j++) { D[i].push(i === j ? 0 : Infinity); S[i].push(j); } }
    g.e.forEach(function (a) {
      if (a[2] < D[a[0]][a[1]]) { D[a[0]][a[1]] = a[2]; }
      if (!g.dir && a[2] < D[a[1]][a[0]]) { D[a[1]][a[0]] = a[2]; }
    });
    for (k = 0; k < n; k++) for (i = 0; i < n; i++) for (j = 0; j < n; j++) if (D[i][k] + D[k][j] < D[i][j] - 1e-12) { D[i][j] = D[i][k] + D[k][j]; S[i][j] = S[i][k]; }
    return { D: D, cami: function (a, b) { if (!isFinite(D[a][b])) return []; var c = [a]; while (a !== b) { a = S[a][b]; c.push(a); } return c; } };
  }
  function carter(g) {
    var gr = graus(g).grau, senars = [], i, pes = 0;
    for (i = 0; i < g.n; i++) if (gr[i] % 2) senars.push(i);
    g.e.forEach(function (a) { pes += a[2]; });
    var dd = distancies(g), apar = [];
    if (senars.length === 2) apar.push([[senars[0], senars[1]]]);
    else if (senars.length === 4) {
      var s = senars; apar.push([[s[0], s[1]], [s[2], s[3]]], [[s[0], s[2]], [s[1], s[3]]], [[s[0], s[3]], [s[1], s[2]]]);
    }
    var opcions = apar.map(function (p) { var t = 0; p.forEach(function (q) { t += dd.D[q[0]][q[1]]; }); return { parells: p, extra: t }; });
    var millor = null; opcions.forEach(function (o) { if (!millor || o.extra < millor.extra) millor = o; });
    return { senars: senars, pes: pes, opcions: opcions, millor: millor, total: pes + (millor ? millor.extra : 0), dd: dd };
  }
  function veiProper(D, inici) {
    var n = D.length, cicle = [inici], usat = [], i, pes = 0;
    for (i = 0; i < n; i++) usat.push(i === inici);
    var u = inici;
    while (cicle.length < n) {
      var b = -1, bd = Infinity;
      for (i = 0; i < n; i++) if (!usat[i] && D[u][i] < bd) { bd = D[u][i]; b = i; }
      if (b < 0) return null;
      usat[b] = true; cicle.push(b); pes += bd; u = b;
    }
    pes += D[u][inici]; cicle.push(inici);
    return { cicle: cicle, pes: pes };
  }
  // Vèrtex esborrat sobre la taula de distàncies (graf complet).
  function vertexEsborrat(D, v) {
    var n = D.length, e = [], i, j;
    for (i = 0; i < n; i++) for (j = i + 1; j < n; j++) if (i !== v && j !== v) e.push([i, j, D[i][j]]);
    var inici = v === 0 ? 1 : 0, p = prim({ n: n, e: e, dir: false }, inici, v);
    var des = []; for (i = 0; i < n; i++) if (i !== v) des.push([i, D[v][i]]);
    des.sort(function (a, b) { return a[1] - b[1]; });
    return { arbre: p, e: e, dues: des.slice(0, 2), pes: p.pes + des[0][1] + des[1][1] };
  }
  function viatjantOptim(D) {
    var n = D.length, millor = Infinity, cicle = null, r = [0], usat = [true];
    for (var i = 1; i < n; i++) usat.push(false);
    (function rec(l) {
      if (l >= millor) return;
      if (r.length === n) { var t = l + D[r[n - 1]][0]; if (t < millor) { millor = t; cicle = r.concat([0]); } return; }
      for (var k = 1; k < n; k++) if (!usat[k]) { usat[k] = true; r.push(k); rec(l + D[r[r.length - 2]][k]); r.pop(); usat[k] = false; }
    })(0);
    return { pes: millor, cicle: cicle };
  }
  function hamiltonia(g) {
    if (g.n > 9) return null;
    var M = adjacencia(g), n = g.n, r = [0], usat = [true], i;
    for (i = 1; i < n; i++) usat.push(false);
    var ok = (function rec() {
      if (r.length === n) return M[r[n - 1]][0] > 0;
      for (var k = 1; k < n; k++) if (!usat[k] && M[r[r.length - 1]][k] > 0) { usat[k] = true; r.push(k); if (rec()) return true; r.pop(); usat[k] = false; }
      return false;
    })();
    return ok && n > 2 ? r.concat([0]) : null;
  }
  // Dijkstra (complement): cada pas fa definitiu el vèrtex amb l'etiqueta provisional més petita.
  function dijkstra(g, s) {
    var n = g.n, d = [], prev = [], perm = [], passos = [], i;
    for (i = 0; i < n; i++) { d.push(Infinity); prev.push(-1); perm.push(false); }
    d[s] = 0;
    for (;;) {
      var u = -1;
      for (i = 0; i < n; i++) if (!perm[i] && isFinite(d[i]) && (u < 0 || d[i] < d[u])) u = i;
      if (u < 0) break;
      perm[u] = true;
      var upd = [];
      g.e.forEach(function (a) {
        var v = a[0] === u ? a[1] : (!g.dir && a[1] === u ? a[0] : -1);
        if (v >= 0 && !perm[v] && d[u] + a[2] < d[v] - 1e-12) { d[v] = d[u] + a[2]; prev[v] = u; upd.push([v, d[v]]); }
      });
      passos.push({ v: u, d: d[u], upd: upd });
    }
    return { d: d, prev: prev, passos: passos, cami: function (b) { if (!isFinite(d[b])) return []; var c = [b]; while (prev[c[0]] >= 0) c.unshift(prev[c[0]]); return c; } };
  }
  // ─── Geometria del dibuix (la fan servir les mini-apps i les figures fixes) ──
  // P: [[x, y]] en píxels; E: [[i, j, pes]]; op: { pesos, etiq: { i: text } }.
  // Torna el traç de cada aresta, on va el pes, on va l'etiqueta de cada vèrtex i la caixa que ho conté tot.
  var RV = 16;
  function angleDe(a, b) { return Math.atan2(b[1] - a[1], b[0] - a[0]); }
  function normA(a) { a %= 2 * Math.PI; return a < 0 ? a + 2 * Math.PI : a; }
  function distA(a, b) { var d = Math.abs(normA(a) - normA(b)); return Math.min(d, 2 * Math.PI - d); }
  // Bisectriu del buit angular més gran; entre buits gairebé iguals, el més proper a «pref».
  function forat(angs, pref) {
    if (!angs.length) return pref;
    var s = angs.map(normA).sort(function (a, b) { return a - b; }), bu = [], mx = 0;
    for (var k = 0; k < s.length; k++) { var g = (k + 1 < s.length ? s[k + 1] : s[0] + 2 * Math.PI) - s[k]; bu.push([s[k] + g / 2, g]); if (g > mx) mx = g; }
    var millor = null;
    bu.forEach(function (b) { if (b[1] >= mx - 0.3 && (!millor || distA(b[0], pref) < distA(millor[0], pref))) millor = b; });
    return millor[0];
  }
  function geometria(P, E, op) {
    op = op || {};
    var inc = P.map(function () { return []; }), grups = {}, cp = {}, th = {}, res = { arestes: [], etiq: {}, caixa: null };
    E.forEach(function (a, k) { if (a[0] === a[1]) return; var key = Math.min(a[0], a[1]) + '-' + Math.max(a[0], a[1]); (grups[key] = grups[key] || []).push(k); });
    E.forEach(function (a, k) {
      if (a[0] === a[1]) return;
      var lo = Math.min(a[0], a[1]), hi = Math.max(a[0], a[1]), grup = grups[lo + '-' + hi], n = grup.length;
      var p = P[lo], q = P[hi], dx = q[0] - p[0], dy = q[1] - p[1], L = Math.hypot(dx, dy) || 1;
      var off = (grup.indexOf(k) - (n - 1) / 2) * 64;
      cp[k] = [(p[0] + q[0]) / 2 - dy / L * off, (p[1] + q[1]) / 2 + dx / L * off, off];
      inc[a[0]].push(angleDe(P[a[0]], off ? cp[k] : P[a[1]]));
      inc[a[1]].push(angleDe(P[a[1]], off ? cp[k] : P[a[0]]));
    });
    // Els bucles van cap al buit més gran que deixen les arestes del vèrtex.
    E.forEach(function (a, k) { if (a[0] !== a[1]) return; var t = forat(inc[a[0]], -Math.PI / 2); th[k] = t; inc[a[0]].push(t, t - 0.5, t + 0.5); });
    var mostres = [], traç = [];
    E.forEach(function (a, k) {
      var p = P[a[0]], q = P[a[1]], d, B;
      if (a[0] === a[1]) {
        var t = th[k], c = Math.cos, s = Math.sin, r = RV, D = 70;
        var p0 = [p[0] + r * c(t - 0.42), p[1] + r * s(t - 0.42)], p3 = [p[0] + r * c(t + 0.42), p[1] + r * s(t + 0.42)];
        var c1 = [p[0] + D * c(t - 0.78), p[1] + D * s(t - 0.78)], c2 = [p[0] + D * c(t + 0.78), p[1] + D * s(t + 0.78)];
        d = 'M' + p0[0].toFixed(1) + ' ' + p0[1].toFixed(1) + 'C' + c1[0].toFixed(1) + ' ' + c1[1].toFixed(1) + ' ' + c2[0].toFixed(1) + ' ' + c2[1].toFixed(1) + ' ' + p3[0].toFixed(1) + ' ' + p3[1].toFixed(1);
        B = function (u) { var v = 1 - u; return [v * v * v * p0[0] + 3 * v * v * u * c1[0] + 3 * v * u * u * c2[0] + u * u * u * p3[0], v * v * v * p0[1] + 3 * v * v * u * c1[1] + 3 * v * u * u * c2[1] + u * u * u * p3[1]]; };
        traç.push({ d: d, B: B, bucle: t });
      } else {
        var C = cp[k], off = C[2], dx = q[0] - p[0], dy = q[1] - p[1], L = Math.hypot(dx, dy) || 1, sx, sy, ex, ey;
        if (off) { var l1 = Math.hypot(C[0] - p[0], C[1] - p[1]) || 1, l2 = Math.hypot(C[0] - q[0], C[1] - q[1]) || 1; sx = p[0] + (C[0] - p[0]) / l1 * RV; sy = p[1] + (C[1] - p[1]) / l1 * RV; ex = q[0] + (C[0] - q[0]) / l2 * RV; ey = q[1] + (C[1] - q[1]) / l2 * RV; }
        else { sx = p[0] + dx / L * RV; sy = p[1] + dy / L * RV; ex = q[0] - dx / L * RV; ey = q[1] - dy / L * RV; }
        d = 'M' + sx.toFixed(1) + ' ' + sy.toFixed(1) + 'Q' + C[0].toFixed(1) + ' ' + C[1].toFixed(1) + ' ' + ex.toFixed(1) + ' ' + ey.toFixed(1);
        B = function (u) { var v = 1 - u; return [v * v * p[0] + 2 * u * v * C[0] + u * u * q[0], v * v * p[1] + 2 * u * v * C[1] + u * u * q[1]]; };
        traç.push({ d: d, B: B });
      }
      var m = []; for (var i = 1; i < 24; i++) m.push(B(i / 24)); mostres.push(m);
    });
    // Caixes ocupades: vèrtexs i pesos ja posats.
    var caixes = P.map(function (p) { return [p[0] - RV - 3, p[1] - RV - 3, p[0] + RV + 3, p[1] + RV + 3]; });
    function xoca(b, c) { return b[0] < c[2] && c[0] < b[2] && b[1] < c[3] && c[1] < b[3]; }
    var bx = [Infinity, Infinity, -Infinity, -Infinity];
    function amplia(b) { bx[0] = Math.min(bx[0], b[0]); bx[1] = Math.min(bx[1], b[1]); bx[2] = Math.max(bx[2], b[2]); bx[3] = Math.max(bx[3], b[3]); }
    caixes.forEach(amplia);
    E.forEach(function (a, k) {
      var r = { d: traç[k].d, pes: null };
      mostres[k].forEach(function (m) { amplia([m[0] - 3, m[1] - 3, m[0] + 3, m[1] + 3]); });
      if (op.pesos && a[2] !== undefined && a[2] !== null) {
        var t = String(op.fmt ? op.fmt(a[2]) : a[2]), w = 8 + 7.2 * t.length, h = 20, millor = null;
        var cand = traç[k].bucle !== undefined ? [0.5] : [0.5, 0.42, 0.58, 0.34, 0.66, 0.27, 0.73];
        cand.forEach(function (u) {
          var c = traç[k].B(u);
          if (traç[k].bucle !== undefined) c = [P[a[0]][0] + 56 * Math.cos(traç[k].bucle), P[a[0]][1] + 56 * Math.sin(traç[k].bucle)];
          var b = [c[0] - w / 2, c[1] - h / 2, c[0] + w / 2, c[1] + h / 2], pen = Math.abs(u - 0.5) * 40;
          caixes.forEach(function (o) { if (xoca(b, o)) pen += 1000; });
          mostres.forEach(function (ms, j) { if (j === k) return; ms.forEach(function (m) { if (m[0] > b[0] - 2 && m[0] < b[2] + 2 && m[1] > b[1] - 2 && m[1] < b[3] + 2) pen += 25; }); });
          if (!millor || pen < millor.pen) millor = { pen: pen, c: c, b: b };
        });
        caixes.push(millor.b); amplia(millor.b);
        r.pes = { x: millor.c[0], y: millor.c[1], w: w, text: t };
      }
      res.arestes.push(r);
    });
    // Etiquetes dels vèrtexs (grau, distància…): al buit més gran, millor a dalt a la dreta.
    Object.keys(op.etiq || {}).forEach(function (i) {
      var p = P[i]; if (!p) return;
      var t = forat(inc[i], -Math.PI / 4), c = Math.cos(t), s = Math.sin(t), x = p[0] + 24 * c, y = p[1] + 24 * s;
      var anc = c > 0.35 ? 'start' : c < -0.35 ? 'end' : 'middle', w = 7.5 * String(op.etiq[i]).length + 4;
      if (anc === 'start') x = p[0] + 20 * c; if (anc === 'end') x = p[0] + 20 * c;
      res.etiq[i] = { x: x, y: y, anc: anc };
      var x0 = anc === 'start' ? x : anc === 'end' ? x - w : x - w / 2;
      amplia([x0, y - 9, x0 + w, y + 9]);
    });
    res.caixa = [bx[0] - 6, bx[1] - 6, bx[2] - bx[0] + 12, bx[3] - bx[1] + 12];
    return res;
  }
  var ALG = { adjacencia: adjacencia, potencia: potencia, graus: graus, connex: connex, recorreguts: recorreguts, transicio: transicio,
    estacionari: estacionari, kruskal: kruskal, prim: prim, distancies: distancies, carter: carter, veiProper: veiProper,
    vertexEsborrat: vertexEsborrat, viatjantOptim: viatjantOptim, hamiltonia: hamiltonia, dijkstra: dijkstra, fortConnex: fortConnex, geometria: geometria };
  if (typeof window !== 'undefined') window.GrafosALG = ALG; // markov.js (U09) en reutilitza la geometria
  if (typeof module !== 'undefined' && module.exports) { module.exports = ALG; return; }

  // ─── Dibuix ───────────────────────────────────────────────────────────────
  function el(tag, attrs, html) {
    var e = document.createElement(tag);
    for (var k in attrs || {}) e.setAttribute(k, attrs[k]);
    if (html !== undefined) e.innerHTML = html;
    return e;
  }
  function boto(cont, text, f, cls) {
    var b = el('button', { type: 'button', 'class': 'btn btn-secondary ma-btn' + (cls ? ' ' + cls : '') }, text);
    b.addEventListener('click', f); cont.appendChild(b); return b;
  }
  function selector(cont, etiqueta, opcions, val) {
    var lab = el('label', { 'class': 'ma-ctl ma-num' });
    lab.appendChild(el('span', { 'class': 'ma-lab' }, etiqueta));
    var s = el('select', {}, opcions.map(function (o) { return '<option value="' + o[0] + '"' + (String(o[0]) === String(val) ? ' selected' : '') + '>' + o[1] + '</option>'; }).join(''));
    lab.appendChild(s); cont.appendChild(lab); return s;
  }
  function taulaHTML(nom, M, f, opts) {
    opts = opts || {};
    var h = '<table class="gr-taula">' + (opts.cap ? '<caption>' + opts.cap + '</caption>' : '') + '<tr><th></th>' + nom.map(function (x) { return '<th>' + x + '</th>'; }).join('') + '</tr>';
    M.forEach(function (fila, i) {
      h += '<tr><th>' + nom[i] + '</th>' + fila.map(function (x, j) {
        var c = opts.classe ? opts.classe(i, j) : '';
        return '<td data-i="' + i + '" data-j="' + j + '"' + (c ? ' class="' + c + '"' : '') + '>' + f(x, i, j) + '</td>';
      }).join('') + '</tr>';
    });
    return h + '</table>';
  }

  function Grafo(arrel) {
    var spec = JSON.parse(arrel.getAttribute('data-g') || '{}');
    var modo = arrel.getAttribute('data-modo') || 'grado';
    var inicial = JSON.stringify(spec);
    var S; // estat: { V: [[nom, x, y]], E: [[i, j, w]] }
    function carrega(sp) {
      var idx = {};
      S = { V: sp.v.map(function (v, i) { idx[v[0]] = i; return [v[0], v[1], v[2]]; }), E: [] };
      sp.e.forEach(function (a) { S.E.push([idx[a[0]], idx[a[1]], a[2] === undefined ? 1 : a[2]]); });
    }
    carrega(spec);
    var dir = !!spec.dir, ambPesos = spec.pesos !== undefined ? spec.pesos : ['kruskal', 'prim', 'carter', 'viajante', 'distancias', 'camino'].indexOf(modo) >= 0;
    var edita = spec.edita !== false;
    var g = function () { return { n: S.V.length, nom: S.V.map(function (v) { return v[0]; }), e: S.E, dir: dir }; };

    var barra = el('div', { 'class': 'ma-ctls gr-barra' });
    var svg = document.createElementNS(NS, 'svg'); svg.setAttribute('class', 'gr-svg'); svg.setAttribute('role', 'img');
    var eines = el('div', { 'class': 'ma-ctls gr-eines' });
    var out = el('div', { 'class': 'ma-out gr-out', 'aria-live': 'polite' });
    arrel.appendChild(barra); arrel.appendChild(svg); arrel.appendChild(eines); arrel.appendChild(out);
    arrel.classList.add('gr-app');

    var W = 600, H = 300, eina = 'mou', sel = -1, pesSel = -1, ressalta = { e: {}, v: {}, ecol: {} }, extra = null;
    var X = function (x) { return 24 + x / 100 * (W - 48); }, Y = function (y) { return 22 + y / 100 * (H - 44); };
    var IX = function (px) { return (px - 24) / (W - 48) * 100; }, IY = function (py) { return (py - 22) / (H - 44) * 100; };
    // La caixa del dibuix: la del graf inicial (amb lloc per a les etiquetes); no es mou mentre s'arrossega.
    var vb = null;
    function unio(a, b) { var x0 = Math.min(a[0], b[0]), y0 = Math.min(a[1], b[1]); return [x0, y0, Math.max(a[0] + a[2], b[0] + b[2]) - x0, Math.max(a[1] + a[3], b[1] + b[3]) - y0]; }
    var base = null;
    function caixaBase() {
      if (!base) { var et = {}; S.V.forEach(function (v, i) { et[i] = '00/00'; }); base = geometria(S.V.map(function (v) { return [X(v[1]), Y(v[2])]; }), S.E, { pesos: ambPesos, fmt: fmt, etiq: et }).caixa; }
      return base;
    }

    // Barra d'edició
    var ajuda = el('span', { 'class': 'ma-lab gr-ajuda' });
    var botons = {};
    if (edita) {
      [['mou', 'Mover'], ['aresta', 'Añadir arista'], ['vertex', 'Añadir vértice'], ['esborra', 'Borrar']].forEach(function (b) {
        botons[b[0]] = boto(barra, T(b[1]), function () { eina = b[0]; sel = -1; pinta(); });
      });
      boto(barra, T('Restablecer'), function () { carrega(JSON.parse(inicial)); reinicia(); });
    }
    var pesBox = el('label', { 'class': 'ma-ctl ma-num gr-pes', style: 'display:none' });
    var pesLab = el('span', { 'class': 'ma-lab' }), pesIn = el('input', { type: 'text', inputmode: 'decimal', size: 4 });
    pesBox.appendChild(pesLab); pesBox.appendChild(pesIn); barra.appendChild(pesBox);
    pesIn.addEventListener('input', function () { var v = num(pesIn.value); if (pesSel >= 0 && v !== null && v >= 0) { S.E[pesSel][2] = v; reinicia(true); } });
    barra.appendChild(ajuda);

    function nouNom() {
      var usats = S.V.map(function (v) { return v[0]; });
      for (var c = 65; c < 91; c++) { var s = String.fromCharCode(c); if (usats.indexOf(s) < 0) return s; }
      return 'V' + S.V.length;
    }
    function puntSVG(ev) {
      var m = svg.getScreenCTM(); if (!m) return [0, 0];
      var p = svg.createSVGPoint(); p.x = ev.clientX; p.y = ev.clientY; p = p.matrixTransform(m.inverse());
      return [p.x, p.y];
    }
    var arrossega = -1, mogut = false;
    svg.addEventListener('pointerdown', function (ev) {
      var t = ev.target, vi = t.getAttribute('data-v'), ei = t.getAttribute('data-e'), pi = t.getAttribute('data-p');
      if (pi !== null && ambPesos && edita) { pesSel = Number(pi); obrePes(); pinta(); return; }
      if (eina === 'mou' && vi !== null) { arrossega = Number(vi); mogut = false; svg.setPointerCapture(ev.pointerId); ev.preventDefault(); return; }
      if (eina === 'aresta' && vi !== null) {
        vi = Number(vi);
        if (sel < 0) sel = vi;
        else if (sel !== vi || dir) { S.E.push([sel, vi, 1]); pesSel = S.E.length - 1; sel = -1; if (ambPesos) obrePes(); reinicia(true); return; }
        pinta(); return;
      }
      if (eina === 'esborra') {
        if (vi !== null) { vi = Number(vi); S.V.splice(vi, 1); S.E = S.E.filter(function (a) { return a[0] !== vi && a[1] !== vi; }).map(function (a) { return [a[0] > vi ? a[0] - 1 : a[0], a[1] > vi ? a[1] - 1 : a[1], a[2]]; }); reinicia(); return; }
        if (ei !== null || pi !== null) { S.E.splice(Number(ei !== null ? ei : pi), 1); pesSel = -1; reinicia(); return; }
      }
      if (eina === 'vertex' && vi === null && ei === null) {
        if (S.V.length >= 12) return;
        var p = puntSVG(ev); S.V.push([nouNom(), Math.max(0, Math.min(100, IX(p[0]))), Math.max(0, Math.min(100, IY(p[1])))]); reinicia(); return;
      }
    });
    svg.addEventListener('pointermove', function (ev) {
      if (arrossega < 0) return;
      var p = puntSVG(ev); mogut = true;
      S.V[arrossega][1] = Math.max(0, Math.min(100, IX(p[0]))); S.V[arrossega][2] = Math.max(0, Math.min(100, IY(p[1])));
      pinta();
    });
    ['pointerup', 'pointercancel'].forEach(function (t) { svg.addEventListener(t, function () { if (arrossega >= 0) { arrossega = -1; pinta(); } }); });
    svg.style.touchAction = 'none';
    function obrePes() {
      if (pesSel < 0 || !S.E[pesSel]) { pesBox.style.display = 'none'; return; }
      var a = S.E[pesSel]; pesBox.style.display = '';
      pesLab.textContent = T('Peso de') + ' ' + S.V[a[0]][0] + S.V[a[1]][0];
      pesIn.value = fmt(a[2]); pesIn.focus(); pesIn.select();
    }

    function add(tag, a, pare) { var e = document.createElementNS(NS, tag); for (var k in a) e.setAttribute(k, a[k]); (pare || svg).appendChild(e); return e; }
    function text(x, y, t, cls, a) { var e = add('text', Object.assign({ x: x, y: y, 'class': cls, 'text-anchor': 'middle', 'dominant-baseline': 'central' }, a || {})); e.textContent = t; return e; }

    function pinta() {
      svg.innerHTML = '';
      var defs = add('defs', {});
      ['', 'on', 'ii', 'no'].forEach(function (c) {
        var m = add('marker', { id: 'gr-f' + c + uid, viewBox: '0 0 10 10', refX: 9, refY: 5, markerWidth: 7, markerHeight: 7, orient: 'auto-start-reverse' }, defs);
        add('path', { d: 'M0 0L10 5L0 10z', 'class': 'gr-fletxa' + (c ? ' ' + c : '') }, m);
      });
      var P = S.V.map(function (v) { return [X(v[1]), Y(v[2])]; });
      var geo = geometria(P, S.E, { pesos: ambPesos, fmt: fmt, etiq: extra && extra.etiq ? extra.etiq : {} });
      if (arrossega < 0 || !vb) vb = unio(caixaBase(), geo.caixa);
      svg.setAttribute('viewBox', vb.map(function (x) { return x.toFixed(1); }).join(' '));
      svg.style.maxWidth = Math.round(vb[2] * 1.12) + 'px';
      S.E.forEach(function (a, k) {
        var cls = 'gr-aresta' + (ressalta.ecol[k] ? ' ' + ressalta.ecol[k] : (ressalta.e[k] ? ' on' : '')), r = geo.arestes[k];
        add('path', { d: r.d, 'class': 'gr-toc', 'data-e': k });
        var pth = add('path', { d: r.d, 'class': cls, 'data-e': k });
        if (dir) pth.setAttribute('marker-end', 'url(#gr-f' + (ressalta.ecol[k] || (ressalta.e[k] ? 'on' : '')) + uid + ')');
        if (r.pes) {
          add('rect', { x: r.pes.x - r.pes.w / 2, y: r.pes.y - 10, width: r.pes.w, height: 20, rx: 5, 'class': 'gr-pesfons' + (k === pesSel ? ' sel' : ''), 'data-p': k });
          text(r.pes.x, r.pes.y, r.pes.text, 'gr-pestxt', { 'data-p': k });
        }
      });
      S.V.forEach(function (v, i) {
        var c = 'gr-vertex' + (i === sel ? ' sel' : '') + (ressalta.v[i] ? ' ' + ressalta.v[i] : '');
        add('circle', { cx: P[i][0], cy: P[i][1], r: RV, 'class': c, 'data-v': i, style: eina === 'mou' ? 'cursor:grab' : 'cursor:pointer' });
        text(P[i][0], P[i][1], v[0], 'gr-nom', { 'data-v': i, style: 'pointer-events:none' });
        var et = geo.etiq[i];
        if (et && extra.etiq[i] !== '') text(et.x, et.y, extra.etiq[i], 'gr-etiq', { 'text-anchor': et.anc });
      });
      Object.keys(botons).forEach(function (k) { botons[k].classList.toggle('on', k === eina); });
      ajuda.textContent = !edita ? T('Arrastra los vértices.') : eina === 'aresta' ? T('Toca dos vértices para unirlos.') : eina === 'esborra' ? T('Toca un vértice o una arista para borrarlo.') : eina === 'vertex' ? T('Toca un espacio vacío para añadir un vértice.') : (ambPesos ? T('Arrastra los vértices; toca un peso para cambiarlo.') : T('Arrastra los vértices.'));
    }

    // ─── Les eines de cada mode ─────────────────────────────────────────────
    var MODES = {};
    var estat = {};

    MODES.grado = function () {
      var G = g(), gr = graus(G), n = G.n, m = G.e.length, M = adjacencia(G), simple = true, complet = n > 1, i, j;
      G.e.forEach(function (a) { if (a[0] === a[1]) simple = false; });
      for (i = 0; i < n; i++) for (j = 0; j < n; j++) { if (i !== j && M[i][j] > 1 && !dir) simple = false; if (i !== j && M[i][j] === 0) complet = false; }
      var etiq = {};
      if (dir) { for (i = 0; i < n; i++) etiq[i] = gr.entra[i] + '/' + gr.surt[i]; }
      else for (i = 0; i < n; i++) etiq[i] = gr.grau[i];
      extra = { etiq: etiq };
      var conn = connex(G), arbre = conn && m === n - 1 && !dir;
      var h = n + ' ' + T('vértices') + ' · ' + m + ' ' + T('aristas');
      if (dir) {
        h += '<br>' + T('Grado de entrada') + ' / ' + T('Grado de salida') + ': ' + G.nom.map(function (x, k) { return x + ' ' + gr.entra[k] + '/' + gr.surt[k]; }).join(', ')
          + '<br>Σ ' + T('Grado de entrada') + ' = Σ ' + T('Grado de salida') + ' = <b>' + m + '</b>';
      } else {
        var s = gr.grau.reduce(function (a, b) { return a + b; }, 0);
        h += '<br>' + T('Suma de grados') + ' = ' + gr.grau.join(' + ') + ' = <b>' + s + '</b> = 2 × ' + m;
      }
      h += '<br>' + T('Simple') + ': ' + T(simple ? 'sí' : 'no') + ' · ' + T('Completo') + ': ' + T(complet && simple ? 'sí' : 'no') + ' · ' + T('Conexo') + ': ' + T(conn ? 'sí' : 'no') + (dir ? ' · ' + T('Fuertemente conexo') + ': ' + T(fortConnex(G) ? 'sí' : 'no') : ' · ' + T('Árbol') + ': ' + T(arbre ? 'sí' : 'no'));
      out.innerHTML = h;
    };

    MODES.adyacencia = function () {
      if (!estat.k) {
        eines.innerHTML = '';
        estat.k = selector(eines, T('Potencia'), [[1, 'M'], [2, 'M²'], [3, 'M³'], [4, 'M⁴'], [5, 'M⁵']], spec.k || 1);
        estat.suma = el('label', { 'class': 'ma-ctl' }); estat.sumaC = el('input', { type: 'checkbox' });
        estat.suma.appendChild(estat.sumaC); estat.suma.appendChild(el('span', { 'class': 'ma-lab' }, ' ' + T('Suma de potencias') + ' M + … + Mᵏ'));
        eines.appendChild(estat.suma);
        estat.k.addEventListener('change', MODES.adyacencia); estat.sumaC.addEventListener('change', MODES.adyacencia);
        estat.cel = null;
      }
      var G = g(), M = adjacencia(G), k = Number(estat.k.value), R = potencia(M, k), i, j, suma = estat.sumaC.checked;
      if (suma) { R = M.map(function (f) { return f.slice(); }); var P = M; for (var q = 2; q <= k; q++) { P = producte(P, M); for (i = 0; i < G.n; i++) for (j = 0; j < G.n; j++) R[i][j] += P[i][j]; } }
      var exp = ['', '', '²', '³', '⁴', '⁵'][k];
      var cap = suma ? 'M' + (k > 1 ? ' + … + M' + exp : '') : 'M' + exp;
      var c = estat.cel;
      out.innerHTML = '<div class="gr-matrius">' + taulaHTML(G.nom, R, function (x) { return String(x); }, { cap: cap, classe: function (a, b) { return c && c[0] === a && c[1] === b ? 'sel' : ''; } }) + '<div class="gr-walks"></div></div>';
      var wk = out.querySelector('.gr-walks');
      ressalta = { e: {}, v: {}, ecol: {} }; extra = null;
      if (c && c[0] < G.n && c[1] < G.n) {
        var llistes = [], tot = 0, L;
        for (L = suma ? 1 : k; L <= k; L++) { var w = recorreguts(G, c[0], c[1], L, 40); llistes = llistes.concat(w); tot += potencia(M, L)[c[0]][c[1]]; }
        ressalta.v[c[0]] = 'on'; ressalta.v[c[1]] = 'on';
        wk.innerHTML = '<b>' + tot + '</b> ' + (suma ? T('recorridos de longitud ≤') + ' ' + k : T('recorridos de longitud') + ' ' + k) + ' ' + T('de') + ' ' + G.nom[c[0]] + ' ' + T('a') + ' ' + G.nom[c[1]] + ':<br>'
          + llistes.slice(0, 24).map(function (w) { return w.map(function (x) { return G.nom[x]; }).join(''); }).join(', ') + (tot > 24 ? ', … ' : '');
      } else wk.innerHTML = '<span class="ma-lab">' + T('Toca una casilla para ver los recorridos que cuenta.') + '</span>';
      out.querySelectorAll('td[data-i]').forEach(function (td) {
        td.addEventListener('click', function () { estat.cel = [Number(td.getAttribute('data-i')), Number(td.getAttribute('data-j'))]; MODES.adyacencia(); pinta(); });
      });
    };

    MODES.transicion = function () {
      if (!estat.bt) {
        eines.innerHTML = '';
        estat.bt = boto(eines, T('Pasear'), function () {
          if (estat.timer) { clearInterval(estat.timer); estat.timer = null; estat.bt.textContent = T('Pasear'); return; }
          estat.bt.textContent = T('Parar');
          estat.timer = setInterval(function () { for (var r = 0; r < 25; r++) MODES.transicion.pas(); MODES.transicion(); pinta(); }, 120);
        });
        estat.visites = null; estat.pos = 0; estat.passos = 0;
      }
      var G = g(), Tm = transicio(G), st = estacionari(Tm), i;
      if (!estat.visites || estat.visites.length !== G.n) { estat.visites = G.nom.map(function () { return 0; }); estat.pos = 0; estat.passos = 0; }
      function pas() {
        var c = []; for (var j = 0; j < G.n; j++) c.push(Tm[j][estat.pos]);
        var u = Math.random(), s = 0;
        for (j = 0; j < G.n; j++) { s += c[j]; if (u < s) { estat.pos = j; break; } }
        estat.visites[estat.pos]++; estat.passos++;
      }
      MODES.transicion.pas = pas;
      extra = { etiq: {} }; ressalta = { e: {}, v: {}, ecol: {} };
      ressalta.v[estat.pos] = 'on';
      for (i = 0; i < G.n; i++) extra.etiq[i] = estat.passos ? fmt(estat.visites[i] / estat.passos, 2) : '';
      var vec = '<table class="gr-taula"><caption>' + T('Estado estacionario') + '</caption>' + G.nom.map(function (x, k) { return '<tr><th>' + x + '</th><td>' + fmt(st[k], 4) + '</td></tr>'; }).join('') + '</table>';
      out.innerHTML = '<div class="gr-matrius">' + taulaHTML(G.nom, Tm, function (x) { return x === 0 ? '0' : fmt(x, 3); }, { cap: T('Matriz de transición') + ' (' + T('desde') + ' → ' + T('columna') + ')' }) + vec + '</div>'
        + (estat.passos ? T('Proporción de visitas') + ' (' + estat.passos + ' ' + T('pasos') + '): ' + G.nom.map(function (x, k) { return x + ' ' + fmt(estat.visites[k] / estat.passos, 3); }).join(' · ') : '');
      out.querySelector('caption').textContent = T('Matriz de transición') + ': ' + T('desde') + ' = ' + (LANG === 'en' ? 'column' : LANG === 'ca' ? 'columna' : 'columna') + ', ' + T('hacia') + ' = ' + (LANG === 'en' ? 'row' : 'fila');
    };

    MODES.euler = function () {
      if (!estat.bt) {
        eines.innerHTML = '';
        estat.bt = boto(eines, T('Empezar de nuevo'), function () { estat.cami = []; MODES.euler(); pinta(); });
        estat.cami = [];
        svg.addEventListener('click', function (ev) {
          if (eina !== 'mou') return;
          var ei = ev.target.getAttribute('data-e'); if (ei === null) return;
          ei = Number(ei); var a = S.E[ei], c = estat.cami;
          if (c.indexOf(ei) >= 0) { estat.msg = T('Esa arista no sale de donde estás o ya la has usado.'); MODES.euler(); return; }
          if (!c.length) estat.pos = null;
          var pos = estat.pos;
          if (pos === null || pos === undefined) {
            // primera aresta: comença pel vèrtex senar si n'hi ha
            var gr = graus(g()).grau; pos = gr[a[0]] % 2 ? a[0] : (gr[a[1]] % 2 ? a[1] : a[0]);
          }
          if (a[0] !== pos && a[1] !== pos) { estat.msg = T('Esa arista no sale de donde estás o ya la has usado.'); MODES.euler(); return; }
          if (!c.length) estat.ini = pos;
          estat.pos = a[0] === pos ? a[1] : a[0]; c.push(ei); estat.msg = '';
          MODES.euler(); pinta();
        });
      }
      var G = g(), gr = graus(G).grau, senars = [], i;
      for (i = 0; i < G.n; i++) if (gr[i] % 2) senars.push(G.nom[i]);
      extra = { etiq: {} }; for (i = 0; i < G.n; i++) extra.etiq[i] = gr[i];
      ressalta = { e: {}, v: {}, ecol: {} };
      for (i = 0; i < G.n; i++) if (gr[i] % 2) ressalta.v[i] = 'senar';
      estat.cami.forEach(function (k) { ressalta.e[k] = true; });
      if (estat.cami.length) ressalta.v[estat.pos] = 'on';
      var conn = connex(G), h;
      if (!conn) h = T('No es conexo.');
      else if (!senars.length) h = T('Tiene circuito euleriano: todos los grados son pares.');
      else if (senars.length === 2) h = T('Tiene sendero euleriano (no circuito): empieza en un vértice impar y acaba en el otro.');
      else h = T('No tiene sendero euleriano: hay más de dos vértices impares.');
      var ham = hamiltonia(G);
      h = T('Vértices impares') + ': ' + (senars.length ? senars.join(', ') : T('ninguno')) + '<br>' + h
        + (ham !== undefined ? '<br>' + T('Ciclo hamiltoniano') + ': ' + (ham ? ham.map(function (x) { return G.nom[x]; }).join('') : T('no hay')) : '')
        + '<br><span class="ma-lab">' + T('Recorre: toca aristas seguidas.') + '</span>';
      if (estat.cami.length) {
        var nomCami = [G.nom[estat.ini]], p = estat.ini;
        estat.cami.forEach(function (k) { var a = S.E[k]; p = a[0] === p ? a[1] : a[0]; nomCami.push(G.nom[p]); });
        h += ' ' + T('Tu recorrido') + ': <b>' + nomCami.join('') + '</b>' + (estat.cami.length === G.e.length ? ' · <b class="ma-bien">' + T('Has pasado por todas las aristas una sola vez.') + '</b>' : '');
      }
      if (estat.msg) h += '<br><span class="ma-mal">' + estat.msg + '</span>';
      out.innerHTML = h;
    };

    function controlsPas(f) {
      eines.innerHTML = '';
      estat.n = 0;
      boto(eines, T('Siguiente paso'), function () { estat.n++; f(); pinta(); });
      boto(eines, T('Todo'), function () { estat.n = 999; f(); pinta(); });
      boto(eines, T('Empezar de nuevo'), function () { estat.n = 0; f(); pinta(); });
    }

    MODES.kruskal = function () {
      if (estat.n === undefined) controlsPas(MODES.kruskal);
      var G = g(), K = kruskal(G), n = Math.min(estat.n, K.passos.length), pes = 0, llista = [];
      ressalta = { e: {}, v: {}, ecol: {} }; extra = null;
      K.passos.slice(0, n).forEach(function (p, i) {
        var a = G.e[p.e], nm = G.nom[a[0]] + G.nom[a[1]] + ' (' + fmt(a[2]) + ')';
        if (p.ok) { ressalta.ecol[p.e] = 'on'; pes += a[2]; } else ressalta.ecol[p.e] = 'no';
        llista.push((i + 1) + '. ' + nm + ': ' + (p.ok ? T('se añade') : '<span class="ma-mal">' + T('se descarta: formaría un ciclo') + '</span>'));
      });
      var fi = n >= K.passos.length;
      out.innerHTML = '<span class="ma-lab">' + T('Ordena las aristas por peso y añade la más ligera que no forme un ciclo.') + '</span><br>' + llista.join('<br>')
        + (n ? '<br>' + T('Peso total') + ' = <b>' + fmt(pes) + '</b>' : '') + (fi ? (K.complet ? ' · <b class="ma-bien">' + T('Árbol generador minimal terminado.') + '</b>' : ' · <span class="ma-mal">' + T('El grafo no es conexo.') + '</span>') : '');
    };

    MODES.prim = function () {
      if (estat.n === undefined) {
        controlsPas(MODES.prim);
        estat.ini = selector(eines, T('Empieza en'), S.V.map(function (v, i) { return [i, v[0]]; }), Math.max(0, S.V.map(function (v) { return v[0]; }).indexOf(spec.inici || S.V[0][0])));
        estat.ini.addEventListener('change', function () { estat.n = 0; MODES.prim(); pinta(); });
        if (spec.taula) { estat.tb = el('label', { 'class': 'ma-ctl' }); estat.tbC = el('input', { type: 'checkbox', checked: 'checked' }); estat.tb.appendChild(estat.tbC); estat.tb.appendChild(el('span', { 'class': 'ma-lab' }, ' ' + T('Tabla'))); eines.appendChild(estat.tb); estat.tbC.addEventListener('change', MODES.prim); }
      }
      var G = g(), ini = Math.min(Number(estat.ini.value), G.n - 1), P = prim(G, ini), n = Math.min(estat.n, P.passos.length), pes = 0, llista = [], dins = {};
      dins[ini] = 1;
      ressalta = { e: {}, v: {}, ecol: {} }; extra = null; ressalta.v[ini] = 'on';
      P.passos.slice(0, n).forEach(function (p, i) {
        var a = G.e[p.e]; ressalta.ecol[p.e] = 'on'; ressalta.v[p.v] = 'on'; pes += a[2]; dins[p.v] = 1;
        llista.push((i + 1) + '. ' + G.nom[a[0]] + G.nom[a[1]] + ' (' + fmt(a[2]) + ') → ' + G.nom[p.v]);
      });
      var fi = n >= P.passos.length, h = '<span class="ma-lab">' + T('Desde los vértices ya conectados, añade la arista más ligera que llega a un vértice nuevo.') + '</span><br>' + llista.join('<br>')
        + (n ? '<br>' + T('Peso total') + ' = <b>' + fmt(pes) + '</b>' : '') + (fi ? (P.complet ? ' · <b class="ma-bien">' + T('Árbol generador minimal terminado.') + '</b>' : ' · <span class="ma-mal">' + T('El grafo no es conexo.') + '</span>') : '');
      if (estat.tbC && estat.tbC.checked) {
        // Prim des de la taula: columnes dels vèrtexs connectats marcades; files dels connectats ratllades; el mínim encerclat.
        var D = G.nom.map(function () { return G.nom.map(function () { return Infinity; }); });
        G.e.forEach(function (a) { D[a[0]][a[1]] = Math.min(D[a[0]][a[1]], a[2]); D[a[1]][a[0]] = Math.min(D[a[1]][a[0]], a[2]); });
        var tria = {}; P.passos.slice(0, n).forEach(function (p) { var a = G.e[p.e], de = a[0] === p.v ? a[1] : a[0]; tria[p.v + '-' + de] = 1; });
        h = '<div class="gr-matrius">' + taulaHTML(G.nom, D, function (x, i, j) { return i === j ? '—' : (isFinite(x) ? fmt(x) : '–'); }, {
          classe: function (i, j) { var c = []; if (dins[i]) c.push('ratllat'); if (dins[j]) c.push('col'); if (tria[i + '-' + j]) c.push('cercle'); return c.join(' '); }
        }) + '<div>' + h + '</div></div>';
      }
      out.innerHTML = h;
    };

    MODES.carter = function () {
      if (estat.n === undefined) { eines.innerHTML = ''; estat.n = 0; }
      var G = g(), C = carter(G), dd = C.dd;
      ressalta = { e: {}, v: {}, ecol: {} }; extra = null;
      C.senars.forEach(function (v) { ressalta.v[v] = 'senar'; });
      var h = T('Vértices impares') + ': ' + (C.senars.length ? C.senars.map(function (v) { return G.nom[v]; }).join(', ') : T('ninguno'))
        + '<br>' + T('Peso de las aristas') + ' = <b>' + fmt(C.pes) + '</b>';
      if (C.opcions.length) {
        h += '<br>' + T('Emparejamientos') + ':<br>' + C.opcions.map(function (o) {
          return o.parells.map(function (p) { return G.nom[p[0]] + G.nom[p[1]] + ' (' + fmt(dd.D[p[0]][p[1]]) + (dd.cami(p[0], p[1]).length > 2 ? ', ' + T('por') + ' ' + dd.cami(p[0], p[1]).map(function (x) { return G.nom[x]; }).join('') : '') + ')'; }).join(' + ')
            + ' = ' + fmt(o.extra) + (o === C.millor ? ' ← <b>' + T('mejor') + '</b>' : '');
        }).join('<br>');
        // les arestes que es repeteixen, en ambre
        C.millor.parells.forEach(function (p) {
          var c = dd.cami(p[0], p[1]);
          for (var i = 0; i + 1 < c.length; i++) {
            var u = c[i], v = c[i + 1], best = -1;
            G.e.forEach(function (a, k) { if (((a[0] === u && a[1] === v) || (a[0] === v && a[1] === u)) && (best < 0 || a[2] < G.e[best][2])) best = k; });
            if (best >= 0) ressalta.ecol[best] = 'ii';
          }
        });
        h += '<br>' + T('aristas que se repiten') + ': <span class="gr-ll ii"></span>';
      } else if (C.senars.length > 4) h += '<br>(&gt; 4)';
      h += '<br>' + T('Ruta mínima') + ' = ' + fmt(C.pes) + (C.millor ? ' + ' + fmt(C.millor.extra) : '') + ' = <b>' + fmt(C.total) + '</b>';
      out.innerHTML = h;
    };

    MODES.viajante = function () {
      var G = g(), dd = distancies(G), D = dd.D;
      if (estat.m === undefined) {
        eines.innerHTML = '';
        estat.m = selector(eines, '', [['vecino', T('Vecino más cercano')], ['borrado', T('Vértice borrado')], ['tabla', T('Distancias mínimas')]], spec.metode || 'vecino');
        estat.v = selector(eines, T('Empieza en') + ' / ' + T('Borra'), S.V.map(function (v, i) { return [i, v[0]]; }), Math.max(0, S.V.map(function (v) { return v[0]; }).indexOf(spec.inici || S.V[0][0])));
        estat.m.addEventListener('change', function () { MODES.viajante(); pinta(); });
        estat.v.addEventListener('change', function () { MODES.viajante(); pinta(); });
      }
      var m = estat.m.value, v = Math.min(Number(estat.v.value), G.n - 1), h = '';
      ressalta = { e: {}, v: {}, ecol: {} }; extra = null;
      var tb = taulaHTML(G.nom, D, function (x, i, j) { return i === j ? '—' : fmt(x); }, { cap: T('Distancias mínimas') });
      function marcaCami(a, b, col) {
        var c = dd.cami(a, b);
        for (var i = 0; i + 1 < c.length; i++) {
          var u = c[i], w = c[i + 1], best = -1;
          G.e.forEach(function (e, k) { if (((e[0] === u && e[1] === w) || (!dir && e[0] === w && e[1] === u)) && (best < 0 || e[2] < G.e[best][2])) best = k; });
          if (best >= 0) ressalta.ecol[best] = col;
        }
      }
      var complet = D.every(function (f) { return f.every(isFinite); });
      if (!complet) { out.innerHTML = T('El grafo no es conexo.'); return; }
      if (m === 'vecino') {
        var V = veiProper(D, v);
        for (var i = 0; i + 1 < V.cicle.length; i++) marcaCami(V.cicle[i], V.cicle[i + 1], 'on');
        ressalta.v[v] = 'on';
        h = T('Vecino más cercano') + ': <b>' + V.cicle.map(function (x) { return G.nom[x]; }).join('') + '</b><br>'
          + V.cicle.slice(1).map(function (x, k) { return fmt(D[V.cicle[k]][x]); }).join(' + ') + ' = <b>' + fmt(V.pes) + '</b> → ' + T('Límite superior');
      } else if (m === 'borrado') {
        var B = vertexEsborrat(D, v);
        ressalta.v[v] = 'senar';
        // dibuixa sobre el graf: l'arbre de la resta (índigo) i les dues arestes de v (ambre)
        B.arbre.arestes.forEach(function (k) { var a = B.e[k]; marcaCami(a[0], a[1], 'on'); });
        B.dues.forEach(function (d) { marcaCami(v, d[0], 'ii'); });
        h = T('Borra') + ' ' + G.nom[v] + '. ' + T('Árbol generador minimal del resto') + ': ' + B.arbre.arestes.map(function (k) { var a = B.e[k]; return G.nom[a[0]] + G.nom[a[1]] + ' (' + fmt(a[2]) + ')'; }).join(', ') + ' = ' + fmt(B.arbre.pes)
          + '<br>+ ' + T('las dos aristas más ligeras de') + ' ' + G.nom[v] + ': ' + B.dues.map(function (d) { return G.nom[v] + G.nom[d[0]] + ' (' + fmt(d[1]) + ')'; }).join(', ')
          + '<br>' + T('Límite inferior') + ' = ' + fmt(B.arbre.pes) + ' + ' + fmt(B.dues[0][1]) + ' + ' + fmt(B.dues[1][1]) + ' = <b>' + fmt(B.pes) + '</b>';
      }
      var O = G.n <= 9 ? viatjantOptim(D) : null;
      if (O && m !== 'tabla') h += '<br><span class="ma-lab">' + T('Óptimo (probando todos)') + ': ' + O.cicle.map(function (x) { return G.nom[x]; }).join('') + ' = ' + fmt(O.pes) + '</span>';
      out.innerHTML = '<div class="gr-matrius">' + tb + '<div>' + h + '</div></div>';
    };

    MODES.camino = function () {
      if (estat.n === undefined) {
        controlsPas(MODES.camino);
        var ops = S.V.map(function (v, i) { return [i, v[0]]; }), noms = S.V.map(function (v) { return v[0]; });
        estat.ini = selector(eines, T('Desde'), ops, Math.max(0, noms.indexOf(spec.inici || noms[0])));
        estat.fi = selector(eines, T('Hasta'), ops, Math.max(0, noms.indexOf(spec.fi || noms[noms.length - 1])));
        estat.ini.addEventListener('change', function () { estat.n = 0; MODES.camino(); pinta(); });
        estat.fi.addEventListener('change', function () { MODES.camino(); pinta(); });
      }
      var G = g(), s0 = Math.min(Number(estat.ini.value), G.n - 1), f0 = Math.min(Number(estat.fi.value), G.n - 1);
      var R = dijkstra(G, s0), n = Math.min(estat.n, R.passos.length), prov = G.nom.map(function () { return Infinity; }), llista = [], etiq = {};
      prov[s0] = 0;
      ressalta = { e: {}, v: {}, ecol: {} };
      R.passos.slice(0, n).forEach(function (p, k) {
        ressalta.v[p.v] = 'on'; etiq[p.v] = (k + 1) + ' | ' + fmt(p.d);
        p.upd.forEach(function (q) { prov[q[0]] = q[1]; });
        llista.push((k + 1) + '. ' + G.nom[p.v] + ' = ' + fmt(p.d) + (p.upd.length ? ' · ' + T('actualiza') + ' ' + p.upd.map(function (q) { return G.nom[q[0]] + ' → ' + fmt(q[1]); }).join(', ') : ''));
      });
      G.nom.forEach(function (x, i) { if (etiq[i] === undefined && isFinite(prov[i]) && n) etiq[i] = '(' + fmt(prov[i]) + ')'; });
      extra = { etiq: etiq };
      var fi = n >= R.passos.length, h = '<span class="ma-lab">' + T('Cada paso fija el vértice con la etiqueta provisional más pequeña y actualiza sus vecinos. Etiqueta: orden | distancia; entre paréntesis, la provisional.') + '</span><br>' + llista.join('<br>');
      if (fi || ressalta.v[f0]) {
        var c = R.cami(f0);
        for (var i = 0; i + 1 < c.length; i++) {
          var u = c[i], w = c[i + 1], best = -1;
          G.e.forEach(function (e, k) { if (((e[0] === u && e[1] === w) || (!dir && e[0] === w && e[1] === u)) && (best < 0 || e[2] < G.e[best][2])) best = k; });
          if (best >= 0) ressalta.ecol[best] = 'ii';
        }
        h += '<br>' + T('Ruta más corta') + ' ' + G.nom[s0] + '–' + G.nom[f0] + ': ' + (c.length ? '<b>' + c.map(function (x) { return G.nom[x]; }).join('') + '</b> = <b>' + fmt(R.d[f0]) + '</b> <span class="gr-ll ii"></span>' : T('no hay'));
      }
      out.innerHTML = h;
    };

    var uid = 'g' + Math.random().toString(36).slice(2, 8);
    function reinicia(mantéPes) {
      if (!mantéPes) pesSel = -1;
      if (estat.timer) clearInterval(estat.timer);
      var conserva = {};
      if (modo === 'adyacencia' && estat.k) conserva = { k: estat.k, suma: estat.suma, sumaC: estat.sumaC };
      if ((modo === 'kruskal' || modo === 'prim') && estat.n !== undefined) conserva = { n: 0, ini: estat.ini, tb: estat.tb, tbC: estat.tbC };
      if (modo === 'camino' && estat.n !== undefined) conserva = { n: 0, ini: estat.ini, fi: estat.fi };
      if (modo === 'viajante' && estat.m) conserva = { m: estat.m, v: estat.v };
      if (modo === 'euler' && estat.bt) conserva = { bt: estat.bt, cami: [] };
      if (modo === 'transicion' && estat.bt) { estat.bt.textContent = T('Pasear'); conserva = { bt: estat.bt, visites: null, pos: 0, passos: 0 }; }
      estat = conserva;
      if (modo === 'camino' && estat.ini) [estat.ini, estat.fi].forEach(function (sl) { var v2 = sl.value; sl.innerHTML = S.V.map(function (v, i) { return '<option value="' + i + '"' + (String(i) === v2 ? ' selected' : '') + '>' + v[0] + '</option>'; }).join(''); });
      if (modo === 'prim' && estat.ini) { // els noms dels vèrtexs poden haver canviat
        var v0 = estat.ini.value; estat.ini.innerHTML = S.V.map(function (v, i) { return '<option value="' + i + '"' + (String(i) === v0 ? ' selected' : '') + '>' + v[0] + '</option>'; }).join('');
      }
      if (modo === 'viajante' && estat.v) { var v1 = estat.v.value; estat.v.innerHTML = S.V.map(function (v, i) { return '<option value="' + i + '"' + (String(i) === v1 ? ' selected' : '') + '>' + v[0] + '</option>'; }).join(''); }
      if (!mantéPes) obrePes();
      (MODES[modo] || MODES.grado)();
      pinta();
    }
    reinicia();
  }

  var CSS = '.gr-app{position:relative}.gr-svg{display:block;width:100%;height:auto;margin:.4rem auto;user-select:none;-webkit-user-select:none}'
    + '.gr-aresta{fill:none;stroke:var(--text-faint);stroke-width:2.2}.gr-aresta.on{stroke:var(--ap-teoria);stroke-width:4}.gr-aresta.ii{stroke:#d97706;stroke-width:4}.gr-aresta.no{stroke:#dc2626;stroke-dasharray:5 4;stroke-width:2.2}'
    + '.gr-toc{fill:none;stroke:transparent;stroke-width:16;cursor:pointer}.gr-fletxa{fill:var(--text-faint)}.gr-fletxa.on{fill:var(--ap-teoria)}.gr-fletxa.ii{fill:#d97706}.gr-fletxa.no{fill:#dc2626}'
    + '.gr-vertex{fill:var(--bg);stroke:var(--text);stroke-width:2}.gr-vertex.sel{stroke:var(--ap-teoria);stroke-width:3.5}.gr-vertex.on{fill:var(--ap-teoria);stroke:var(--ap-teoria)}.gr-vertex.senar{fill:#fde68a;stroke:#d97706}'
    + '.gr-vertex.on+.gr-nom{fill:#fff}.gr-nom{fill:var(--text);font:600 14px var(--font,Inter,sans-serif)}.gr-etiq{fill:var(--ap-teoria-txt,var(--ap-teoria));font:600 12px var(--font,Inter,sans-serif)}'
    + '.gr-pesfons{fill:var(--bg);stroke:var(--border-strong);cursor:pointer}.gr-pesfons.sel{stroke:var(--ap-teoria);stroke-width:2}.gr-pestxt{fill:var(--text);font:500 12px var(--mono,monospace);cursor:pointer}'
    + '.gr-barra .ma-btn.on{border-color:var(--ap-teoria);color:var(--ap-teoria-txt,var(--ap-teoria));font-weight:600}.gr-ajuda{font-size:.82rem}'
    + '.gr-matrius{display:flex;flex-wrap:wrap;gap:.6rem 1.6rem;align-items:flex-start;margin:.2rem 0 .4rem}'
    + '.gr-taula{border-collapse:collapse;font-variant-numeric:tabular-nums;font-size:.86rem}.gr-taula caption{caption-side:top;text-align:left;font-size:.8rem;color:var(--text-faint);padding-bottom:.2rem}'
    + '.gr-taula th{color:var(--text-soft);font-weight:600;padding:.15rem .4rem}.gr-taula td{border:1px solid var(--border);padding:.15rem .45rem;text-align:center;min-width:1.8rem;cursor:default}'
    + '.gr-taula td[data-i]{cursor:pointer}.gr-taula td.sel{background:var(--ap-teoria);color:#fff;font-weight:700}.gr-taula td.ratllat{text-decoration:line-through;color:var(--text-faint)}'
    + '.gr-taula td.col{background:color-mix(in srgb,var(--ap-teoria) 9%,transparent)}.gr-taula td.cercle{outline:2px solid var(--ap-teoria);outline-offset:-3px;border-radius:50%;text-decoration:none;color:var(--text);font-weight:700}'
    + '.gr-walks{max-width:26rem;font-size:.88rem;line-height:1.55}.gr-ll{display:inline-block;width:1.4rem;height:4px;vertical-align:middle;border-radius:2px}.gr-ll.ii{background:#d97706}';

  function arrenca() {
    if (!document.getElementById('gr-css')) { var s = document.createElement('style'); s.id = 'gr-css'; s.textContent = CSS; document.head.appendChild(s); }
    document.querySelectorAll('.mini-app[data-app="grafo"]').forEach(function (a) {
      try { Grafo(a); } catch (err) { a.textContent = T('No se ha podido cargar la mini-app.'); if (window.console) console.error(err); }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', arrenca); else arrenca();
})();
