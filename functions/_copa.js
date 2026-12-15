// La Copa Cangur per equips: el marcador en directe.
//
// L'Àlex hi entra les targetes que li porten els equips (equip, problema i
// resposta) des de la zona privada de la matèria, i el marcador públic
// (/copa/) les ensenya en directe. Les solucions no surten MAI de la zona
// privada: cada targeta es corregeix en entrar i el que es desa és si era
// correcta; el marcador públic no rep ni les solucions ni les respostes.
//
// Les normes són les del reglament oficial de la Copa Cangur (SCM, gener de
// 2024):
//   · Cada problema val 20 punts a l'inici, i puja 1 punt per minut i 2 per
//     cada resposta errònia de qualsevol equip fins que algú l'encerta; en
//     aquell moment el valor es congela.
//   · Cada equip comença amb 200 punts. Encertar suma el valor del problema
//     més una bonificació (+15 el primer equip, +10 el segon, +5 el tercer).
//     Cada error resta 10. No es pot baixar de 0.
//   · Comodí: cada equip tria un problema els primers 15 minuts (si no, se li
//     posa l'1). Allà es dobla el que guanya i el que perd. Les targetes
//     d'aquell problema lliurades abans de triar-lo no es doblen.
//   · Desempat: més problemes resolts, menys errors, més punts al comodí.
// Dues coses que el reglament no diu i que va decidir l'Àlex (14/12/2026):
// al comodí es dobla el valor MÉS la bonificació, i un cop un equip ha
// resolt un problema, les targetes que porti després d'aquell problema no
// compten.
//
// No hi ha cap dada d'alumnes: els equips són números (i, si de cas, un nom
// d'equip). Viu a la mateixa base D1 que la resta de zones (TUTORIA_DB), en
// taules pròpies que es creen soles la primera vegada.

import { json, unauthorized, privateHeaders } from "./_sessio.js";

// Les regles per defecte són les de la SCM. Cada partida les pot canviar
// (columna `regles`, només les claus que canvien): així la mateixa eina serveix
// per a altres competicions, com fa el BrainStorm amb els seus reglaments.
export const REGLES = {
  valorInicial: 20,
  valorsInicials: [],          // valor inicial propi d'un problema (buit = valorInicial)
  perMinut: 1,
  aturaMinut: 0,               // minut en què deixa de pujar el valor (0 = mai)
  perError: 2,
  puntsInicials: 200,
  bonificacions: [15, 10, 5],
  superbonificacions: [],      // als primers equips que ho resolen tot
  penalitzacio: 10,
  negatius: false,             // si els punts poden baixar de 0
  comodi: true,
  minutsComodi: 15,
  comodiPerDefecte: 1,         // 0 = no se n'assigna cap
  amagaComodins: true,         // no es veuen al marcador fins als minutsComodi
};

const ENTER = (v, min, max, def) => {
  const n = Number(v);
  return Number.isInteger(n) && n >= min && n <= max ? n : def;
};
const LLISTA = (v, max) => Array.isArray(v)
  ? v.slice(0, 40).map((x) => ENTER(x, 0, max, null)).filter((x) => x !== null) : null;

// Les regles d'una partida: les per defecte amb el que ella canvia, net.
export function reglesDe(p) {
  let r = {};
  try { r = JSON.parse(p.regles || "{}") || {}; } catch (e) { r = {}; }
  return netejaRegles(r);
}

export function netejaRegles(r) {
  const D = REGLES;
  const vi = Array.isArray(r.valorsInicials) ? r.valorsInicials.slice(0, 40).map((x) =>
    x === null || x === "" || x === undefined ? null : ENTER(x, 0, 9999, null)) : D.valorsInicials;
  return {
    valorInicial: ENTER(r.valorInicial, 0, 9999, D.valorInicial),
    valorsInicials: vi,
    perMinut: ENTER(r.perMinut, 0, 100, D.perMinut),
    aturaMinut: ENTER(r.aturaMinut, 0, 300, D.aturaMinut),
    perError: ENTER(r.perError, 0, 100, D.perError),
    puntsInicials: ENTER(r.puntsInicials, 0, 99999, D.puntsInicials),
    bonificacions: LLISTA(r.bonificacions, 9999) ?? D.bonificacions,
    superbonificacions: LLISTA(r.superbonificacions, 9999) ?? D.superbonificacions,
    penalitzacio: ENTER(r.penalitzacio, 0, 9999, D.penalitzacio),
    negatius: typeof r.negatius === "boolean" ? r.negatius : D.negatius,
    comodi: typeof r.comodi === "boolean" ? r.comodi : D.comodi,
    minutsComodi: ENTER(r.minutsComodi, 0, 300, D.minutsComodi),
    comodiPerDefecte: ENTER(r.comodiPerDefecte, 0, 40, D.comodiPerDefecte),
    amagaComodins: typeof r.amagaComodins === "boolean" ? r.amagaComodins : D.amagaComodins,
  };
}

const MINUT = 60000;

export async function asseguraEsquema(db) {
  await db.batch([
    db.prepare(`CREATE TABLE IF NOT EXISTS copa_partides (
      id TEXT PRIMARY KEY,
      materia TEXT NOT NULL,
      nom TEXT NOT NULL,
      problemes INTEGER NOT NULL,
      equips INTEGER NOT NULL,
      noms TEXT,
      solucions TEXT,
      durada INTEGER NOT NULL,
      inici TEXT,
      fi TEXT,
      creada TEXT NOT NULL,
      vista TEXT DEFAULT 'rotacio',
      revelats INTEGER,
      regles TEXT,
      categories TEXT,
      noms_problemes TEXT,
      ocult TEXT)`),
    db.prepare(`CREATE TABLE IF NOT EXISTS copa_targetes (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      partida TEXT NOT NULL,
      equip INTEGER NOT NULL,
      problema INTEGER NOT NULL,
      resposta INTEGER NOT NULL,
      correcta INTEGER NOT NULL,
      ts TEXT NOT NULL,
      anulada INTEGER NOT NULL DEFAULT 0)`),
    db.prepare(`CREATE INDEX IF NOT EXISTS copa_targetes_partida ON copa_targetes (partida, ts)`),
    db.prepare(`CREATE TABLE IF NOT EXISTS copa_comodins (
      partida TEXT NOT NULL,
      equip INTEGER NOT NULL,
      problema INTEGER NOT NULL,
      ts TEXT NOT NULL,
      PRIMARY KEY (partida, equip))`),
    // Penalitzacions (o ajustos) que posa el jurat: comportament, soroll…
    db.prepare(`CREATE TABLE IF NOT EXISTS copa_penalitzacions (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      partida TEXT NOT NULL,
      equip INTEGER NOT NULL,
      punts INTEGER NOT NULL,
      motiu TEXT,
      ts TEXT NOT NULL,
      anulada INTEGER NOT NULL DEFAULT 0)`),
    // Els PDF de la prova (enunciats i solucions, per categoria si n'hi ha): només a la zona
    // privada. Van a trossos perquè una fila de D1 no passa de 2 MB.
    db.prepare(`CREATE TABLE IF NOT EXISTS copa_fitxers (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      partida TEXT NOT NULL,
      nom TEXT NOT NULL,
      mida INTEGER NOT NULL,
      creat TEXT NOT NULL)`),
    db.prepare(`CREATE TABLE IF NOT EXISTS copa_fitxer_trossos (
      fitxer INTEGER NOT NULL,
      n INTEGER NOT NULL,
      dades BLOB NOT NULL,
      PRIMARY KEY (fitxer, n))`),
  ]);
  // Columnes posteriors a la primera versió de la taula. D1 no té ADD COLUMN
  // IF NOT EXISTS: si ja hi són, l'ALTER falla i es deixa estar.
  if (!esquemaAlDia) {
    for (const sql of [
      `ALTER TABLE copa_partides ADD COLUMN vista TEXT DEFAULT 'rotacio'`,
      `ALTER TABLE copa_partides ADD COLUMN revelats INTEGER`,
      `ALTER TABLE copa_partides ADD COLUMN regles TEXT`,
      `ALTER TABLE copa_partides ADD COLUMN categories TEXT`,
      `ALTER TABLE copa_partides ADD COLUMN noms_problemes TEXT`,
      `ALTER TABLE copa_partides ADD COLUMN ocult TEXT`,
    ]) { try { await db.prepare(sql).run(); } catch (e) { /* ja hi és */ } }
    esquemaAlDia = true;
  }
}
let esquemaAlDia = false;

// Les pantalles del marcador públic, que tria l'Àlex des de la taula del jurat.
export const VISTES = ["rotacio", "classificacio", "problemes", "matriu", "evolucio", "tot"];

// ── El càlcul ─────────────────────────────────────────────────────────
// Es refà sempre de zero a partir de les targetes, en l'ordre en què es van
// entrar: així anul·lar una targeta mal teclejada, o corregir una solució,
// deixa el marcador com si no hagués passat mai.

function fiDeLaPartida(p) {
  if (!p.inici) return null;
  const previst = Date.parse(p.inici) + p.durada * MINUT;
  return p.fi ? Math.min(Date.parse(p.fi), previst) : previst;
}

export function calcula(p, targetes, comodins, araMs, penalitzacions = []) {
  const R = reglesDe(p);
  const terra = (x) => (R.negatius ? x : Math.max(0, x));
  const valorBase = (n) => R.valorsInicials[n - 1] ?? R.valorInicial;
  const minutsQueCompten = (m) => (R.aturaMinut > 0 ? Math.min(m, R.aturaMinut) : m);
  const inici = p.inici ? Date.parse(p.inici) : null;
  const fi = fiDeLaPartida(p);
  const ara = araMs;
  const noms = llegeixNoms(p);
  // Categories (l'Àlex, 14/12/2026): cada equip en té una i cada categoria
  // té la seva prova, amb el mateix nombre de problemes. El P3 d'una
  // categoria és un problema diferent del P3 d'una altra: el seu valor, les
  // bonificacions i el superbonus van per categoria. Classificació conjunta.
  const cats = llegeixCategories(p);
  const nCats = cats ? cats.noms.length : 1;
  const catDe = (e) => (cats ? cats.equip[e - 1] : 0);

  // Comodí de cada equip: el que ha triat o, passats els 15 minuts, l'1.
  const comodi = {};
  for (const c of (R.comodi ? comodins : [])) {
    comodi[c.equip] = { problema: c.problema, ts: Math.max(Date.parse(c.ts), inici ?? 0), triat: true };
  }
  if (inici !== null && R.comodi && R.comodiPerDefecte > 0 && R.comodiPerDefecte <= p.problemes) {
    const limit = inici + R.minutsComodi * MINUT;
    for (let e = 1; e <= p.equips; e++) {
      if (!comodi[e] && ara >= limit) {
        comodi[e] = { problema: R.comodiPerDefecte, ts: limit, triat: false };
      }
    }
  }

  const perCat = [];
  for (let c = 0; c < nCats; c++) {
    const llista = [];
    for (let n = 1; n <= p.problemes; n++) llista.push({ n, errors: 0, resolt: false, valor: null, resolts: 0 });
    perCat.push(llista);
  }
  const problemes = perCat[0];
  const superbonusDonats = new Array(nCats).fill(0);
  const equips = [];
  for (let e = 1; e <= p.equips; e++) {
    const cel = {};
    for (let n = 1; n <= p.problemes; n++) cel[n] = { ok: false, punts: 0, errors: 0 };
    equips.push({
      equip: e, nom: noms[e - 1] || "", categoria: cats ? cats.noms[catDe(e)] : null, punts: R.puntsInicials, resolts: 0, errors: 0,
      historia: [[0, R.puntsInicials]],
      puntsComodi: 0, comodi: comodi[e] ? comodi[e].problema : null,
      comodiTriat: comodi[e] ? comodi[e].triat : false, cel,
    });
  }

  // Targetes i penalitzacions del jurat, totes en l'ordre en què es van entrar.
  const ordenades = [
    ...targetes.filter((t) => !t.anulada),
    ...penalitzacions.filter((x) => !x.anulada).map((x) => ({ ...x, penalitzacio: true })),
  ].sort((a, b) => (Date.parse(a.ts) - Date.parse(b.ts)) || (a.penalitzacio ? 1 : 0) - (b.penalitzacio ? 1 : 0) || (a.id - b.id));

  const fets = [];
  const detall = {};
  const detallPen = {};
  // L'evolució dels punts de cada equip: [minut, punts] després de cada fet.
  const apunta = (eq, ts) => {
    const m = inici === null ? 0 : Math.max(0, (Date.parse(ts) - inici) / MINUT);
    eq.historia.push([Math.round(m * 100) / 100, eq.punts]);
  };
  for (const t of ordenades) {
    if (t.penalitzacio) {
      // Una penalització (o un ajust) del jurat: punts amb signe, sense
      // comodí, i tampoc no es baixa de 0.
      const eq = equips[t.equip - 1];
      if (!eq) continue;
      const abans = eq.punts;
      eq.punts = terra(eq.punts + t.punts);
      eq.penalitzacions = (eq.penalitzacions || 0) + (eq.punts - abans);
      detallPen[t.id] = { punts: eq.punts - abans };
      fets.push({ id: "p" + t.id, ts: t.ts, equip: t.equip, penalitzacio: true, motiu: t.motiu || "", punts: eq.punts - abans });
      apunta(eq, t.ts);
      continue;
    }
    const eq = equips[t.equip - 1];
    const pr = (perCat[catDe(t.equip)] || [])[t.problema - 1];
    if (!eq || !pr) continue;
    const ts = Date.parse(t.ts);
    const cel = eq.cel[t.problema];
    if (cel.ok) { detall[t.id] = { estat: "repetida", punts: 0 }; continue; }

    const c = comodi[t.equip];
    const doble = !!(c && c.problema === t.problema && ts >= c.ts);
    const f = doble ? 2 : 1;
    let punts;
    if (t.correcta) {
      if (!pr.resolt) {
        const minuts = inici === null ? 0 : Math.max(0, Math.floor((ts - inici) / MINUT));
        pr.valor = valorBase(pr.n) + R.perMinut * minutsQueCompten(minuts) + R.perError * pr.errors;
        pr.resolt = true;
      }
      const bonus = R.bonificacions[pr.resolts] || 0;
      pr.resolts++;
      punts = (pr.valor + bonus) * f;
      eq.punts += punts;
      eq.resolts++;
      // Superbonificació: als primers equips que resolen tots els problemes.
      if (eq.resolts === p.problemes && R.superbonificacions.length) {
        const sb = R.superbonificacions[superbonusDonats[catDe(t.equip)]++] || 0;
        if (sb) { punts += sb; eq.punts += sb; eq.superbonus = sb; }
      }
      cel.ok = true;
      cel.punts += punts;
      cel.ordre = pr.resolts;
    } else {
      if (!pr.resolt) pr.errors++;
      const abans = eq.punts;
      eq.punts = terra(eq.punts - R.penalitzacio * f);
      punts = eq.punts - abans;
      eq.errors++;
      cel.errors++;
      cel.punts += punts;
    }
    if (doble) eq.puntsComodi += punts;
    detall[t.id] = { estat: t.correcta ? "correcta" : "errada", punts, doble };
    fets.push({ id: t.id, ts: t.ts, equip: t.equip, problema: t.problema, ok: !!t.correcta, punts, doble });
    apunta(eq, t.ts);
  }

  // El valor que té ara cada problema que encara no ha resolt ningú.
  const rellotge = inici === null ? null : Math.min(ara, fi);
  for (const pr of perCat.flat()) {
    if (!pr.resolt) {
      const minuts = rellotge === null ? 0 : Math.max(0, Math.floor((rellotge - inici) / MINUT));
      pr.valor = valorBase(pr.n) + R.perMinut * minutsQueCompten(minuts) + R.perError * pr.errors;
    }
  }

  // Classificació amb els desempats del reglament.
  const cmp = (a, b) => (b.punts - a.punts) || (b.resolts - a.resolts) ||
    (a.errors - b.errors) || (b.puntsComodi - a.puntsComodi);
  const classificacio = equips.slice().sort((a, b) => cmp(a, b) || (a.equip - b.equip));
  classificacio.forEach((e, i) => {
    e.posicio = i > 0 && cmp(classificacio[i - 1], e) === 0 ? classificacio[i - 1].posicio : i + 1;
  });

  let estat = "preparada";
  if (inici !== null) estat = ara >= fi ? "acabada" : "en_joc";

  return {
    estat,
    inici: p.inici,
    fi: fi === null ? null : new Date(fi).toISOString(),
    minutsComodi: R.minutsComodi,
    regles: R,
    // `bonus`: la bonificació que encara s'endurà el pròxim que l'encerti.
    problemes: problemes.map(publicaProblema(R)),
    // Amb categories, els problemes de cadascuna (`problemes` és la primera).
    categories: cats ? cats.noms.map((nom, c) => ({ nom, problemes: perCat[c].map(publicaProblema(R)) })) : null,
    classificacio,
    fets: fets.slice(-12).reverse(),
    detall,
    detallPen,
  };
}

const publicaProblema = (R) => ({ n, errors, resolt, valor, resolts }) =>
  ({ n, errors, resolt, valor, resolts, bonus: R.bonificacions[resolts] || 0 });

// Les categories d'una partida: { noms, equip (índex de la categoria de cada
// equip, des de 0), solucions (una llista per categoria) }. Amb menys de dues,
// no n'hi ha: null.
export function llegeixCategories(p) {
  try {
    const v = JSON.parse(p.categories || "null");
    if (!v || !Array.isArray(v.noms) || v.noms.length < 2) return null;
    const equip = [];
    for (let e = 0; e < p.equips; e++) {
      const c = Number(v.equip && v.equip[e]);
      equip.push(Number.isInteger(c) && c >= 0 && c < v.noms.length ? c : 0);
    }
    const solucions = v.noms.map((_, c) => (Array.isArray(v.solucions && v.solucions[c]) ? v.solucions[c] : []));
    return { noms: v.noms, equip, solucions };
  } catch (e) { return null; }
}

// Les solucions que corregeixen les targetes d'un equip.
function solucionsDe(p, equip) {
  const cats = llegeixCategories(p);
  return cats ? cats.solucions[cats.equip[equip - 1]] : llegeixSolucions(p);
}

function llegeixNoms(p) {
  try { const v = JSON.parse(p.noms || "[]"); return Array.isArray(v) ? v : []; } catch (e) { return []; }
}

// El nom de cada problema (opcional, l'Àlex 15/12/2026): si no en té, «P1», «P2»…
function llegeixNomsProblemes(p) {
  try { const v = JSON.parse(p.noms_problemes || "[]"); return Array.isArray(v) ? v.map((x) => (x ?? "").toString()) : []; }
  catch (e) { return []; }
}

function llegeixSolucions(p) {
  try { const v = JSON.parse(p.solucions || "[]"); return Array.isArray(v) ? v : []; } catch (e) { return []; }
}

async function carrega(db, id) {
  const p = await db.prepare(`SELECT * FROM copa_partides WHERE id = ?`).bind(id).first();
  if (!p) return null;
  const { results: targetes } = await db.prepare(
    `SELECT id, equip, problema, resposta, correcta, ts, anulada FROM copa_targetes
      WHERE partida = ? ORDER BY ts, id`).bind(id).all();
  const { results: comodins } = await db.prepare(
    `SELECT equip, problema, ts FROM copa_comodins WHERE partida = ?`).bind(id).all();
  const { results: penalitzacions } = await db.prepare(
    `SELECT id, equip, punts, motiu, ts, anulada FROM copa_penalitzacions WHERE partida = ? ORDER BY ts, id`).bind(id).all();
  return { p, targetes, comodins, penalitzacions };
}

// El que pot veure tothom: sense solucions ni respostes. Com fa el
// BrainStorm a la Copa Kangourou, els comodins no es veuen fins que s'acaba
// el temps de lliurar-los: si no, els altres equips sabrien on va cadascú.
export function vistaPublica(p, calc, araMs) {
  const { detall, detallPen, ...resta } = calc;
  resta.vista = VISTES.includes(p.vista) ? p.vista : "rotacio";
  // La revelació final (l'Àlex, 14/12/2026): la classificació surt de pitjor a
  // millor, un equip cada cop que ell ho diu. Mentre dura, el marcador només
  // rep els equips ja revelats: ni la matriu ni les últimes respostes, que
  // deixarien endevinar qui guanya.
  if (p.revelats !== null && p.revelats !== undefined) {
    const total = calc.classificacio.length;
    const n = Math.max(0, Math.min(total, p.revelats));
    const revelats = calc.classificacio.slice(total - n);
    return {
      partida: { id: p.id, nom: p.nom, problemes: p.problemes, equips: p.equips, durada: p.durada, nomsProblemes: llegeixNomsProblemes(p) },
      ara: new Date(araMs).toISOString(),
      estat: calc.estat, inici: calc.inici, fi: calc.fi, vista: "final",
      revelacio: { revelats: n, total, equips: revelats },
      classificacio: [], problemes: [], fets: [],
    };
  }
  const amaga = calc.regles.comodi && calc.regles.amagaComodins && calc.inici && calc.estat === "en_joc" &&
    araMs < Date.parse(calc.inici) + calc.regles.minutsComodi * MINUT;
  if (amaga) {
    resta.comodinsAmagats = true;
    resta.classificacio = calc.classificacio.map((e) => ({ ...e, comodi: null, comodiTriat: false, puntsComodi: 0 }));
    resta.fets = calc.fets.map((f) => ({ ...f, doble: false }));
  }
  return {
    partida: { id: p.id, nom: p.nom, problemes: p.problemes, equips: p.equips, durada: p.durada, nomsProblemes: llegeixNomsProblemes(p) },
    ara: new Date(araMs).toISOString(),
    ...resta,
  };
}

export async function estatPublic(db, id, araMs) {
  await asseguraEsquema(db);
  let fila;
  if (id) {
    if (!ID_VALID.test(id)) return null;
    fila = await db.prepare(`SELECT id FROM copa_partides WHERE id = ?`).bind(id).first();
  } else {
    // Sense identificador: la darrera que ha començat.
    fila = await db.prepare(
      `SELECT id FROM copa_partides WHERE inici IS NOT NULL ORDER BY inici DESC LIMIT 1`).first();
  }
  if (!fila) return null;
  const d = await carrega(db, fila.id);
  const calc = calcula(d.p, d.targetes, d.comodins, araMs, d.penalitzacions);
  // El mode ocult (l'Àlex, 15/12/2026): per donar suspens als últims minuts,
  // el marcador públic es queda com estava en amagar-lo. Només hi compta el
  // que s'havia entrat fins llavors; el rellotge segueix. La revelació final
  // ja surt de la classificació de veritat.
  const ocultMs = d.p.ocult ? Date.parse(d.p.ocult) : NaN;
  if (Number.isFinite(ocultMs) && (d.p.revelats === null || d.p.revelats === undefined)) {
    const fins = (x) => Date.parse(x.ts) <= ocultMs;
    const congelat = calcula(d.p, d.targetes.filter(fins), d.comodins.filter(fins), Math.min(araMs, ocultMs),
      d.penalitzacions.filter(fins));
    const v = vistaPublica(d.p, { ...congelat, estat: calc.estat, inici: calc.inici, fi: calc.fi }, araMs);
    v.ocult = { minut: calc.inici ? Math.max(0, Math.floor((ocultMs - Date.parse(calc.inici)) / MINUT)) : 0 };
    return v;
  }
  return vistaPublica(d.p, calc, araMs);
}

// ── L'API privada de cada zona ────────────────────────────────────────

const ID_VALID = /^[a-z0-9]{6,16}$/;
const MAX_PDF = 20 * 1024 * 1024;   // 20 MB per PDF
const TROS = 900 * 1024;            // trossos de menys d'1 MB

function nouId() {
  const a = new Uint8Array(6);
  crypto.getRandomValues(a);
  return Array.from(a, (b) => (b % 36).toString(36)).join("") + Date.now().toString(36).slice(-4);
}

function enter(v, min, max) {
  const n = Number(v);
  return Number.isInteger(n) && n >= min && n <= max ? n : null;
}

// Les solucions: una llista de nombres naturals de fins a 4 xifres.
function netejaSolucions(llista, problemes) {
  if (!Array.isArray(llista)) return null;
  const s = [];
  for (let i = 0; i < problemes; i++) {
    const v = llista[i];
    if (v === "" || v === null || v === undefined) { s.push(null); continue; }
    const n = enter(v, 0, 9999);
    if (n === null) return null;
    s.push(n);
  }
  return s;
}

// Les categories que arriben de la taula del jurat. Menys de dues: cap (null).
function netejaCategories(c, problemes, equips) {
  if (!c || !Array.isArray(c.noms)) return null;
  const noms = c.noms.map((n) => (n ?? "").toString().trim().slice(0, 20)).filter(Boolean).slice(0, 8);
  if (noms.length < 2) return null;
  const equip = [];
  for (let e = 0; e < equips; e++) {
    const v = Number(c.equip && c.equip[e]);
    equip.push(Number.isInteger(v) && v >= 0 && v < noms.length ? v : 0);
  }
  const solucions = [];
  for (let i = 0; i < noms.length; i++) {
    const s = netejaSolucions((c.solucions && c.solucions[i]) || [], problemes);
    if (!s) return undefined;
    solucions.push(s);
  }
  return JSON.stringify({ noms, equip, solucions });
}

function netejaNomsProblemes(llista, problemes) {
  if (!Array.isArray(llista)) return "[]";
  return JSON.stringify(Array.from({ length: problemes }, (_, i) => (llista[i] ?? "").toString().trim().slice(0, 40)));
}

function netejaNoms(llista, equips) {
  if (!Array.isArray(llista)) return [];
  return llista.slice(0, equips).map((n) => (n ?? "").toString().trim().slice(0, 40));
}

export function fesCopa(zona) {
  const { materia, requireSession } = zona;

  async function deLaZona(db, id) {
    if (!ID_VALID.test(id || "")) return null;
    return db.prepare(`SELECT * FROM copa_partides WHERE id = ? AND materia = ?`).bind(id, materia).first();
  }

  async function estatPrivat(db, id) {
    const d = await carrega(db, id);
    const ara = Date.now();
    const calc = calcula(d.p, d.targetes, d.comodins, ara, d.penalitzacions);
    return {
      partida: { ...d.p, solucions: llegeixSolucions(d.p), noms: llegeixNoms(d.p), reglesPropies: reglesDe(d.p),
        categories: llegeixCategories(d.p), nomsProblemes: llegeixNomsProblemes(d.p) },
      ara: new Date(ara).toISOString(),
      targetes: d.targetes.map((t) => ({ ...t, ...(calc.detall[t.id] || { estat: t.anulada ? "anulada" : "fora" }) })),
      comodins: d.comodins,
      penalitzacions: d.penalitzacions.map((x) => ({ ...x, efecte: (calc.detallPen[x.id] || {}).punts ?? 0 })),
      fitxers: (await db.prepare(`SELECT id, nom, mida, creat FROM copa_fitxers WHERE partida = ? ORDER BY id`)
        .bind(id).all()).results,
      calc: { ...calc, detall: undefined, detallPen: undefined },
    };
  }

  // Torna a corregir totes les targetes d'una partida (si canvien les solucions).
  // Amb categories, cada targeta amb les solucions de la categoria del seu equip.
  async function recorregeix(db, p) {
    const { results } = await db.prepare(
      `SELECT id, equip, problema, resposta FROM copa_targetes WHERE partida = ?`).bind(p.id).all();
    const canvis = results.map((t) => db.prepare(`UPDATE copa_targetes SET correcta = ? WHERE id = ?`)
      .bind((solucionsDe(p, t.equip) || [])[t.problema - 1] === t.resposta ? 1 : 0, t.id));
    if (canvis.length) await db.batch(canvis);
  }

  async function onRequestGet(context) {
    const { request, env } = context;
    if (!(await requireSession(request, env))) return unauthorized();
    if (!env.TUTORIA_DB) return json({ error: "no_db" }, 503);
    const db = env.TUTORIA_DB;
    try {
      await asseguraEsquema(db);
      const url = new URL(request.url);
      const id = url.searchParams.get("p");
      const fitxer = enter(url.searchParams.get("fitxer"), 1, Number.MAX_SAFE_INTEGER);
      if (id && fitxer) {
        if (!(await deLaZona(db, id))) return json({ error: "not_found" }, 404);
        const f = await db.prepare(`SELECT id, nom, mida FROM copa_fitxers WHERE id = ? AND partida = ?`).bind(fitxer, id).first();
        if (!f) return json({ error: "not_found" }, 404);
        const { results } = await db.prepare(`SELECT dades FROM copa_fitxer_trossos WHERE fitxer = ? ORDER BY n`).bind(f.id).all();
        const parts = results.map((x) => new Uint8Array(x.dades));
        const tot = new Uint8Array(parts.reduce((a, b) => a + b.length, 0));
        let o = 0; for (const x of parts) { tot.set(x, o); o += x.length; }
        const nomFitxer = (f.nom || "prova").replace(/[^\w.\- ]+/g, "_") + ".pdf";
        return new Response(tot, { headers: privateHeaders({ "Content-Type": "application/pdf",
          "Content-Disposition": `inline; filename="${nomFitxer}"` }) });
      }
      if (!id) {
        const { results } = await db.prepare(
          `SELECT id, nom, problemes, equips, durada, inici, fi, creada FROM copa_partides
            WHERE materia = ? ORDER BY creada DESC`).bind(materia).all();
        return json({ partides: results });
      }
      if (!(await deLaZona(db, id))) return json({ error: "not_found" }, 404);
      return json(await estatPrivat(db, id));
    } catch (e) {
      return json({ error: "db", detall: String(e && e.message || e) }, 500);
    }
  }

  async function onRequestPost(context) {
    const { request, env } = context;
    if (!(await requireSession(request, env))) return unauthorized();
    if (!env.TUTORIA_DB) return json({ error: "no_db" }, 503);
    const db = env.TUTORIA_DB;
    const ara = new Date().toISOString();
    // Pujar el PDF d'una prova: el cos és el PDF mateix.
    if ((request.headers.get("content-type") || "").startsWith("application/pdf")) {
      try {
        await asseguraEsquema(db);
        const url = new URL(request.url);
        const p = await deLaZona(db, url.searchParams.get("p"));
        if (!p) return json({ error: "not_found" }, 404);
        const buf = new Uint8Array(await request.arrayBuffer());
        if (!buf.length || buf.length > MAX_PDF) return json({ error: "mida" }, 413);
        if (String.fromCharCode(...buf.slice(0, 5)) !== "%PDF-") return json({ error: "no_pdf" }, 400);
        const nom = (url.searchParams.get("nom") || "Prova").toString().trim().slice(0, 60) || "Prova";
        const r = await db.prepare(`INSERT INTO copa_fitxers (partida, nom, mida, creat) VALUES (?, ?, ?, ?)`)
          .bind(p.id, nom, buf.length, ara).run();
        const fid = r.meta && r.meta.last_row_id;
        const trossos = [];
        for (let i = 0, n = 0; i < buf.length; i += TROS, n++) {
          trossos.push(db.prepare(`INSERT INTO copa_fitxer_trossos (fitxer, n, dades) VALUES (?, ?, ?)`)
            .bind(fid, n, buf.slice(i, i + TROS)));
        }
        await db.batch(trossos);
        return json({ ok: true, id: fid });
      } catch (e) {
        return json({ error: "db", detall: String(e && e.message || e) }, 500);
      }
    }
    let body;
    try { body = await request.json(); } catch (e) { return json({ error: "bad_json" }, 400); }

    try {
      await asseguraEsquema(db);

      if (body.accio === "crea") {
        const nom = (body.nom ?? "").toString().trim().slice(0, 80) || "Copa Cangur";
        const problemes = enter(body.problemes, 1, 40);
        const equips = enter(body.equips, 1, 20);
        const durada = enter(body.durada, 1, 300);
        if (!problemes || !equips || !durada) return json({ error: "dades" }, 400);
        const solucions = netejaSolucions(body.solucions || [], problemes);
        if (!solucions) return json({ error: "solucions" }, 400);
        const categories = netejaCategories(body.categories, problemes, equips);
        if (categories === undefined) return json({ error: "solucions" }, 400);
        const id = nouId();
        const regles = JSON.stringify(netejaRegles(body.regles || {}));
        await db.prepare(
          `INSERT INTO copa_partides (id, materia, nom, problemes, equips, noms, solucions, durada, creada, regles, categories, noms_problemes)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`)
          .bind(id, materia, nom, problemes, equips, JSON.stringify(netejaNoms(body.noms, equips)),
            JSON.stringify(solucions), durada, ara, regles, categories, netejaNomsProblemes(body.nomsProblemes, problemes)).run();
        return json({ ok: true, id });
      }

      const p = await deLaZona(db, body.p);
      if (!p) return json({ error: "not_found" }, 404);
      const fi = fiDeLaPartida(p);

      switch (body.accio) {
        // Nom, equips, noms, durada i solucions. Els problemes i els equips
        // només es canvien abans de començar.
        case "configura": {
          const nom = (body.nom ?? p.nom).toString().trim().slice(0, 80) || p.nom;
          const problemes = p.inici ? p.problemes : (enter(body.problemes, 1, 40) || p.problemes);
          const equips = p.inici ? p.equips : (enter(body.equips, 1, 20) || p.equips);
          const durada = enter(body.durada, 1, 300) || p.durada;
          const solucions = body.solucions ? netejaSolucions(body.solucions, problemes) : llegeixSolucions(p);
          if (!solucions) return json({ error: "solucions" }, 400);
          const noms = body.noms ? netejaNoms(body.noms, equips) : llegeixNoms(p);
          const regles = body.regles ? JSON.stringify(netejaRegles(body.regles)) : (p.regles || null);
          const categories = body.categories !== undefined
            ? netejaCategories(body.categories, problemes, equips) : (p.categories || null);
          if (categories === undefined) return json({ error: "solucions" }, 400);
          const nomsProblemes = body.nomsProblemes ? netejaNomsProblemes(body.nomsProblemes, problemes) : (p.noms_problemes || null);
          await db.prepare(
            `UPDATE copa_partides SET nom = ?, problemes = ?, equips = ?, durada = ?, solucions = ?, noms = ?, regles = ?,
              categories = ?, noms_problemes = ? WHERE id = ?`)
            .bind(nom, problemes, equips, durada, JSON.stringify(solucions), JSON.stringify(noms), regles,
              categories, nomsProblemes, p.id).run();
          await recorregeix(db, { ...p, equips, solucions: JSON.stringify(solucions), categories });
          return json({ ok: true });
        }

        case "comenca": {
          if (p.inici) return json({ error: "ja_comencada" }, 409);
          await db.prepare(`UPDATE copa_partides SET inici = ?, fi = NULL WHERE id = ?`).bind(ara, p.id).run();
          return json({ ok: true });
        }

        // Acabar abans d'hora.
        case "acaba": {
          if (!p.inici) return json({ error: "no_comencada" }, 409);
          await db.prepare(`UPDATE copa_partides SET fi = ? WHERE id = ?`).bind(ara, p.id).run();
          return json({ ok: true });
        }

        // Tornar-la a deixar com abans de començar: s'esborren les targetes.
        case "reinicia": {
          await db.batch([
            db.prepare(`DELETE FROM copa_targetes WHERE partida = ?`).bind(p.id),
            db.prepare(`DELETE FROM copa_comodins WHERE partida = ?`).bind(p.id),
            db.prepare(`DELETE FROM copa_penalitzacions WHERE partida = ?`).bind(p.id),
            db.prepare(`UPDATE copa_partides SET inici = NULL, fi = NULL, revelats = NULL, ocult = NULL WHERE id = ?`).bind(p.id),
          ]);
          return json({ ok: true });
        }

        // Afegir (o treure) minuts a una partida en marxa.
        case "minuts": {
          const n = enter(body.minuts, -120, 120);
          if (!n) return json({ error: "dades" }, 400);
          const durada = Math.max(1, Math.min(300, p.durada + n));
          await db.prepare(`UPDATE copa_partides SET durada = ? WHERE id = ?`).bind(durada, p.id).run();
          return json({ ok: true, durada });
        }

        // Una penalització (punts negatius) o un ajust (positius) a un equip.
        case "penalitza": {
          if (!p.inici) return json({ error: "no_comencada" }, 409);
          const equip = enter(body.equip, 1, p.equips);
          const punts = enter(body.punts, -500, 500);
          if (!equip || !punts) return json({ error: "dades" }, 400);
          const motiu = (body.motiu ?? "").toString().trim().slice(0, 80);
          await db.prepare(
            `INSERT INTO copa_penalitzacions (partida, equip, punts, motiu, ts) VALUES (?, ?, ?, ?, ?)`)
            .bind(p.id, equip, punts, motiu, ara).run();
          return json({ ok: true });
        }

        case "anula_penalitzacio": {
          const id = enter(body.id, 1, Number.MAX_SAFE_INTEGER);
          if (!id) return json({ error: "dades" }, 400);
          await db.prepare(`UPDATE copa_penalitzacions SET anulada = ? WHERE id = ? AND partida = ?`)
            .bind(body.anulada === false ? 0 : 1, id, p.id).run();
          return json({ ok: true });
        }

        // Quina pantalla es veu al marcador públic.
        case "vista": {
          if (!VISTES.includes(body.vista)) return json({ error: "dades" }, 400);
          await db.prepare(`UPDATE copa_partides SET vista = ? WHERE id = ?`).bind(body.vista, p.id).run();
          return json({ ok: true });
        }

        // La revelació final, de pitjor a millor: «inicia» amaga la
        // classificació, «seguent» destapa un equip més, «tot» els destapa
        // tots i «surt» torna al marcador normal.
        case "revela": {
          if (!p.inici) return json({ error: "no_comencada" }, 409);
          const actual = p.revelats ?? null;
          let n;
          if (body.pas === "inicia") n = 0;
          else if (body.pas === "seguent") n = Math.min(p.equips, (actual ?? 0) + 1);
          else if (body.pas === "tot") n = p.equips;
          else if (body.pas === "surt") n = null;
          else return json({ error: "dades" }, 400);
          // En començar (o deixar) la revelació s'acaba el mode ocult: el que surti després ja és la veritat.
          await db.prepare(`UPDATE copa_partides SET revelats = ?${body.pas === "inicia" || body.pas === "surt" ? ", ocult = NULL" : ""} WHERE id = ?`)
            .bind(n, p.id).run();
          return json({ ok: true, revelats: n });
        }

        // El mode ocult: el marcador públic es congela en aquest moment.
        case "oculta": {
          if (!p.inici) return json({ error: "no_comencada" }, 409);
          // Durant la revelació no té sentit (i en sortir-ne deixaria el marcador congelat).
          if (body.ocult && p.revelats !== null && p.revelats !== undefined) return json({ error: "revelacio" }, 409);
          await db.prepare(`UPDATE copa_partides SET ocult = ? WHERE id = ?`).bind(body.ocult ? (p.ocult || ara) : null, p.id).run();
          return json({ ok: true });
        }

        // Canviar la categoria d'un equip, també amb la partida en marxa: les
        // seves targetes es tornen a corregir amb les solucions de la nova.
        case "categoria_equip": {
          const cats = llegeixCategories(p);
          const equip = enter(body.equip, 1, p.equips);
          const c = cats && enter(body.categoria, 0, cats.noms.length - 1);
          if (!cats || !equip || c === null) return json({ error: "dades" }, 400);
          const crua = JSON.parse(p.categories);
          crua.equip = cats.equip; crua.equip[equip - 1] = c;
          const categories = JSON.stringify(crua);
          await db.prepare(`UPDATE copa_partides SET categories = ? WHERE id = ?`).bind(categories, p.id).run();
          await recorregeix(db, { ...p, categories });
          return json({ ok: true });
        }

        case "esborra_fitxer": {
          const fid = enter(body.fitxer, 1, Number.MAX_SAFE_INTEGER);
          const f = fid && await db.prepare(`SELECT id FROM copa_fitxers WHERE id = ? AND partida = ?`).bind(fid, p.id).first();
          if (!f) return json({ error: "not_found" }, 404);
          await db.batch([
            db.prepare(`DELETE FROM copa_fitxer_trossos WHERE fitxer = ?`).bind(f.id),
            db.prepare(`DELETE FROM copa_fitxers WHERE id = ?`).bind(f.id),
          ]);
          return json({ ok: true });
        }

        // Desfer l'última targeta entrada (la que encara compta): per a un
        // error de tecleig amb presses.
        case "desfes": {
          const t = await db.prepare(
            `SELECT id, equip, problema, resposta FROM copa_targetes WHERE partida = ? AND anulada = 0
              ORDER BY id DESC LIMIT 1`).bind(p.id).first();
          if (!t) return json({ error: "cap" }, 409);
          await db.prepare(`UPDATE copa_targetes SET anulada = 1 WHERE id = ?`).bind(t.id).run();
          return json({ ok: true, targeta: t });
        }

        // Una partida nova igual que aquesta (prova, solucions, categories,
        // regles, noms i PDF), sense targetes: per tornar a fer servir una prova.
        case "duplica": {
          const id = nouId();
          const nom = ((body.nom ?? "").toString().trim() || p.nom + " (còpia)").slice(0, 80);
          await db.prepare(
            `INSERT INTO copa_partides (id, materia, nom, problemes, equips, noms, solucions, durada, creada, regles, categories, noms_problemes)
             VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`)
            .bind(id, materia, nom, p.problemes, p.equips, p.noms, p.solucions, p.durada, ara, p.regles || null,
              p.categories || null, p.noms_problemes || null).run();
          const { results: fs } = await db.prepare(`SELECT id, nom, mida FROM copa_fitxers WHERE partida = ? ORDER BY id`).bind(p.id).all();
          for (const f of fs) {
            const r = await db.prepare(`INSERT INTO copa_fitxers (partida, nom, mida, creat) VALUES (?, ?, ?, ?)`)
              .bind(id, f.nom, f.mida, ara).run();
            await db.prepare(`INSERT INTO copa_fitxer_trossos (fitxer, n, dades) SELECT ?, n, dades FROM copa_fitxer_trossos WHERE fitxer = ?`)
              .bind(r.meta.last_row_id, f.id).run();
          }
          return json({ ok: true, id });
        }

        case "esborra": {
          await db.batch([
            db.prepare(`DELETE FROM copa_fitxer_trossos WHERE fitxer IN (SELECT id FROM copa_fitxers WHERE partida = ?)`).bind(p.id),
            db.prepare(`DELETE FROM copa_fitxers WHERE partida = ?`).bind(p.id),
            db.prepare(`DELETE FROM copa_targetes WHERE partida = ?`).bind(p.id),
            db.prepare(`DELETE FROM copa_comodins WHERE partida = ?`).bind(p.id),
            db.prepare(`DELETE FROM copa_penalitzacions WHERE partida = ?`).bind(p.id),
            db.prepare(`DELETE FROM copa_partides WHERE id = ?`).bind(p.id),
          ]);
          return json({ ok: true });
        }

        // Una targeta. Si arriba després del final (la cua de la taula del
        // jurat), només s'accepta si ell diu que es va lliurar a temps, i
        // compta com lliurada a l'últim instant.
        case "targeta": {
          if (!p.inici) return json({ error: "no_comencada" }, 409);
          const equip = enter(body.equip, 1, p.equips);
          const problema = enter(body.problema, 1, p.problemes);
          const resposta = enter(body.resposta, 0, 9999);
          if (!equip || !problema || resposta === null) return json({ error: "dades" }, 400);
          let ts = ara;
          if (Date.parse(ara) >= fi) {
            if (!body.aTemps) return json({ error: "fora_de_temps" }, 409);
            ts = new Date(fi - 1).toISOString();
          }
          const sol = (solucionsDe(p, equip) || [])[problema - 1];
          const correcta = sol !== null && sol !== undefined && sol === resposta ? 1 : 0;
          const r = await db.prepare(
            `INSERT INTO copa_targetes (partida, equip, problema, resposta, correcta, ts)
             VALUES (?, ?, ?, ?, ?, ?)`).bind(p.id, equip, problema, resposta, correcta, ts).run();
          const id = r.meta && r.meta.last_row_id;
          const estat = await estatPrivat(db, p.id);
          const t = estat.targetes.find((x) => x.id === id);
          return json({ ok: true, targeta: t, sensesolucio: sol === null || sol === undefined, ...estat });
        }

        case "anula": {
          const id = enter(body.id, 1, Number.MAX_SAFE_INTEGER);
          if (!id) return json({ error: "dades" }, 400);
          await db.prepare(`UPDATE copa_targetes SET anulada = ? WHERE id = ? AND partida = ?`)
            .bind(body.anulada === false ? 0 : 1, id, p.id).run();
          return json({ ok: true });
        }

        // La targeta del comodí (l'Àlex, 14/12/2026): només es lliura els
        // primers 15 minuts, fa efecte des que es lliura i ha d'anar a un
        // problema que l'equip encara no ha encertat. Dobla el que guanya i
        // el que perd. `corregeix` és per a una targeta mal teclejada: canvia
        // el problema i conserva l'hora en què es va entrar.
        case "comodi": {
          if (!p.inici) return json({ error: "no_comencada" }, 409);
          const equip = enter(body.equip, 1, p.equips);
          if (!equip) return json({ error: "dades" }, 400);
          const previ = await db.prepare(
            `SELECT problema, ts FROM copa_comodins WHERE partida = ? AND equip = ?`).bind(p.id, equip).first();
          if (body.problema === null || body.problema === "") {
            await db.prepare(`DELETE FROM copa_comodins WHERE partida = ? AND equip = ?`).bind(p.id, equip).run();
            return json({ ok: true });
          }
          const problema = enter(body.problema, 1, p.problemes);
          if (!problema) return json({ error: "dades" }, 400);
          const corregeix = !!(body.corregeix && previ);
          const ts = corregeix ? previ.ts : ara;
          const R = reglesDe(p);
          if (!R.comodi) return json({ error: "sense_comodi" }, 409);
          const limit = Date.parse(p.inici) + R.minutsComodi * MINUT;
          // L'hora de la targeta és la que s'ha pres en arribar (`ara`), no
          // la d'ara mateix: la feina de la base no ha de fer-la arribar tard.
          if (!corregeix && Date.parse(ara) > limit) return json({ error: "comodi_tard" }, 409);
          if (previ && !corregeix) return json({ error: "comodi_ja_lliurat" }, 409);
          // Que l'equip no l'hagi encertat abans de l'hora del comodí.
          const encert = await db.prepare(
            `SELECT 1 FROM copa_targetes WHERE partida = ? AND equip = ? AND problema = ?
               AND correcta = 1 AND anulada = 0 AND ts <= ? LIMIT 1`).bind(p.id, equip, problema, ts).first();
          if (encert) return json({ error: "comodi_ja_resolt" }, 409);
          await db.prepare(
            `INSERT INTO copa_comodins (partida, equip, problema, ts) VALUES (?, ?, ?, ?)
             ON CONFLICT (partida, equip) DO UPDATE SET problema = excluded.problema, ts = excluded.ts`)
            .bind(p.id, equip, problema, ts).run();
          return json({ ok: true });
        }

        default:
          return json({ error: "accio" }, 400);
      }
    } catch (e) {
      return json({ error: "db", detall: String(e && e.message || e) }, 500);
    }
  }

  return { onRequestGet, onRequestPost };
}
