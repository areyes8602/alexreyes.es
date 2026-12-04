// El quadern d'avaluació de les zones privades de les matèries.
//
//   GET  <zona>/api/quadern?grups=1        els grups de la matèria (nivell, professor, aula)
//   GET  <zona>/api/quadern?nivell=<grup>  el grup, els seus alumnes, les activitats i les notes
//   POST <zona>/api/quadern                desar aula, activitats, notes i alumnes
//
// Totes les matèries fan servir les mateixes taules (mates_*): eren les del
// quadern de 2n d'ESO i n'hi ha prou amb saber de quina matèria és cada grup.
// Per això cada zona només veu i només escriu els grups que són seus
// (`mates_grups.materia`): una sessió de /mates-4eso/ no pot tocar una nota
// de 2n.
//
// La tutoria només consulta a quin grup va cada alumne, i ho fa pel seu propi
// endpoint de només lectura (functions/tutoria/api/nivells.js).
import { unauthorized, json } from "./_sessio.js";

const CURS = "2026-27";
const SAFE_ID = /^[a-z0-9-]{1,80}$/;

// El mateix slug que fan tutoria_import_orla.py i mates_import_nivells.py
// amb «Cognoms Nom»: és la clau que creua el quadern amb la tutoria.
export function slug(text) {
  return String(text || "").normalize("NFKD").replace(/[̀-ͯ]/g, "")
    .replace(/[^\x00-\x7f]/g, "").replace(/[^a-zA-Z0-9]+/g, "-")
    .replace(/^-+|-+$/g, "").toLowerCase().replace(/-{2,}/g, "-");
}

// ── L'esquema es posa al dia sol ─────────────────────────────────
// Les columnes noves (de quina matèria és cada grup i de quin trimestre és
// cada activitat) s'afegeixen la primera vegada que es fa servir el quadern,
// sense haver de passar cap fitxer per wrangler. D1 no té ADD COLUMN IF NOT
// EXISTS: si ja hi és, l'ALTER falla amb «duplicate column» i es deixa estar.
//
// Els grups que ja hi havia són tots de 2n d'ESO, que és el que val per
// defecte; les activitats que ja hi havia són del primer trimestre.
const ESQUEMA = [
  `CREATE TABLE IF NOT EXISTS mates_grups (
     curs TEXT NOT NULL, nivell TEXT NOT NULL, professor TEXT, aula TEXT,
     ordre INTEGER DEFAULT 0, updated_at TEXT, PRIMARY KEY (curs, nivell))`,
  `CREATE TABLE IF NOT EXISTS mates_alumnes (
     curs TEXT NOT NULL, id TEXT NOT NULL, nivell TEXT NOT NULL, grup_origen TEXT,
     cognoms TEXT NOT NULL, nom TEXT NOT NULL, updated_at TEXT, PRIMARY KEY (curs, id))`,
  `CREATE TABLE IF NOT EXISTS mates_activitats (
     id TEXT PRIMARY KEY, curs TEXT NOT NULL, nivell TEXT NOT NULL, nom TEXT NOT NULL,
     data TEXT, pes REAL DEFAULT 1, ordre INTEGER DEFAULT 0, creada TEXT)`,
  `CREATE TABLE IF NOT EXISTS mates_notes (
     activitat TEXT NOT NULL, alumne TEXT NOT NULL, nota TEXT, updated_at TEXT,
     PRIMARY KEY (activitat, alumne))`,
];
const COLUMNES = [
  `ALTER TABLE mates_grups ADD COLUMN materia TEXT DEFAULT 'mates-2eso'`,
  `ALTER TABLE mates_activitats ADD COLUMN trimestre INTEGER DEFAULT 1`,
];
let esquemaAlDia = false;

async function asseguraEsquema(db) {
  if (esquemaAlDia) return;
  for (const sql of ESQUEMA) await db.prepare(sql).run();
  for (const sql of COLUMNES) {
    try { await db.prepare(sql).run(); }
    catch (e) {
      if (!/duplicate column/i.test(String((e && e.message) || e))) throw e;
    }
  }
  esquemaAlDia = true;
}

// `zona` porta:
//   materia     "mates-2eso", "mates-4eso"… (la carpeta de la zona)
//   grup        el nom del grup que es crea sol si la matèria encara no en té
//               cap ("4t ESO D"). A 2n no cal: els grups de nivell els porta
//               scripts/mates_import_nivells.py.
//   requireSession
export function fesQuadern(zona) {
  const { materia, requireSession } = zona;

  // Un grup és de la zona si a mates_grups diu que és d'aquesta matèria.
  async function esDeLaZona(db, curs, nivell) {
    const r = await db.prepare(
      `SELECT 1 FROM mates_grups WHERE curs = ? AND nivell = ? AND materia = ?`)
      .bind(curs, nivell, materia).first();
    return !!r;
  }
  async function nivellDeLActivitat(db, id) {
    const r = await db.prepare(`SELECT curs, nivell FROM mates_activitats WHERE id = ?`)
      .bind(id).first();
    return r || null;
  }

  async function onRequestGet(context) {
    const { request, env } = context;
    if (!(await requireSession(request, env))) return unauthorized();
    if (!env.TUTORIA_DB) return json({ error: "no_db" }, 503);

    const url = new URL(request.url);
    const curs = url.searchParams.get("curs") || CURS;
    const db = env.TUTORIA_DB;

    try {
      await asseguraEsquema(db);

      if (url.searchParams.get("grups")) {
        // La primera vegada, la matèria encara no té el seu grup: es crea
        // buit i els alumnes els posa ell des de la pàgina.
        if (zona.grup) {
          await db.prepare(
            `INSERT OR IGNORE INTO mates_grups (curs, nivell, materia, ordre, updated_at)
                  VALUES (?, ?, ?, 0, ?)`)
            .bind(curs, zona.grup, materia, new Date().toISOString()).run();
        }
        const { results } = await db.prepare(
          `SELECT nivell, professor, aula FROM mates_grups
            WHERE curs = ? AND materia = ? ORDER BY ordre, nivell`).bind(curs, materia).all();
        return json({ grups: results });
      }

      const nivell = url.searchParams.get("nivell");
      if (!nivell) return json({ error: "falta_nivell" }, 400);

      const grup = await db.prepare(
        `SELECT nivell, professor, aula FROM mates_grups
          WHERE curs = ? AND nivell = ? AND materia = ?`)
        .bind(curs, nivell, materia).first();
      if (!grup) return json({ error: "not_found" }, 404);

      const { results: alumnes } = await db.prepare(
        `SELECT id, cognoms, nom, grup_origen FROM mates_alumnes
          WHERE curs = ? AND nivell = ? ORDER BY cognoms, nom`).bind(curs, nivell).all();
      const { results: activitats } = await db.prepare(
        `SELECT id, nom, data, pes, ordre, trimestre FROM mates_activitats
          WHERE curs = ? AND nivell = ? ORDER BY ordre, creada`).bind(curs, nivell).all();
      // Només les notes d'aquest grup: la clau de mates_notes és global.
      const { results: notes } = await db.prepare(
        `SELECT n.activitat, n.alumne, n.nota FROM mates_notes n
           JOIN mates_activitats a ON a.id = n.activitat
          WHERE a.curs = ? AND a.nivell = ?`).bind(curs, nivell).all();

      return json({ grup, alumnes, activitats, notes });
    } catch (e) {
      return json({ error: "db", detall: String(e && e.message || e) }, 500);
    }
  }

  async function onRequestPost(context) {
    const { request, env } = context;
    if (!(await requireSession(request, env))) return unauthorized();
    if (!env.TUTORIA_DB) return json({ error: "no_db" }, 503);

    let body;
    try { body = await request.json(); } catch (e) { return json({ error: "bad_json" }, 400); }
    const db = env.TUTORIA_DB;
    const curs = (body.curs || CURS).toString();
    const ara = new Date().toISOString();
    const txt = (v, n) => (v ?? "").toString().slice(0, n);
    const trimestre = (v) => [1, 2, 3].includes(Number(v)) ? Number(v) : 1;
    const fora = () => json({ error: "no_es_daquesta_materia" }, 403);

    try {
      await asseguraEsquema(db);

      switch (body.accio) {
        // L'aula de cada grup: no ve del centre, la va posant ell.
        case "aula": {
          const nivell = txt(body.nivell, 40);
          if (!(await esDeLaZona(db, curs, nivell))) return fora();
          await db.prepare(
            `UPDATE mates_grups SET aula = ?, updated_at = ? WHERE curs = ? AND nivell = ?`)
            .bind(txt(body.aula, 60), ara, curs, nivell).run();
          return json({ ok: true });
        }

        // Una columna nova del quadern, o canviar-ne el nom, el pes o el
        // trimestre.
        case "activitat": {
          const nom = txt(body.nom, 80).trim();
          if (!nom) return json({ error: "falta_nom" }, 400);
          // El pes és el percentatge de la nota del trimestre que val la columna.
          const pes = Math.min(100, Math.max(0, Number(body.pes) || 0));
          const data = /^\d{4}-\d{2}-\d{2}$/.test(body.data || "") ? body.data : null;
          const trim = trimestre(body.trimestre);
          if (body.id) {
            if (!SAFE_ID.test(body.id)) return json({ error: "bad_id" }, 400);
            const a = await nivellDeLActivitat(db, body.id);
            if (!a) return json({ error: "not_found" }, 404);
            if (!(await esDeLaZona(db, a.curs, a.nivell))) return fora();
            await db.prepare(
              `UPDATE mates_activitats SET nom = ?, data = ?, pes = ?, trimestre = ? WHERE id = ?`)
              .bind(nom, data, pes, trim, body.id).run();
            return json({ ok: true, id: body.id });
          }
          const nivell = txt(body.nivell, 40);
          if (!(await esDeLaZona(db, curs, nivell))) return fora();
          // L'ordre el marca l'hora de creació: les columnes noves van al final.
          // L'identificador porta a més una cua a l'atzar, que dues activitats
          // fetes dins del mateix segon xocaven de clau primària.
          const seg = Math.floor(Date.now() / 1000);
          const cua = Math.random().toString(36).slice(2, 6);
          const id = `${curs.replace("-", "")}-${nivell.toLowerCase().replace(/[^a-z0-9]+/g, "")}-${seg}${cua}`;
          if (!SAFE_ID.test(id)) return json({ error: "bad_id" }, 400);
          await db.prepare(
            `INSERT INTO mates_activitats (id, curs, nivell, nom, data, pes, ordre, creada, trimestre)
                  VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`)
            .bind(id, curs, nivell, nom, data, pes, seg, ara, trim).run();
          return json({ ok: true, id });
        }

        case "esborra-activitat": {
          if (!SAFE_ID.test(body.id || "")) return json({ error: "bad_id" }, 400);
          const a = await nivellDeLActivitat(db, body.id);
          if (!a) return json({ ok: true });
          if (!(await esDeLaZona(db, a.curs, a.nivell))) return fora();
          // Primer les notes: si es quedessin, tornarien a sortir amb una
          // activitat nova que reutilitzés l'identificador.
          await db.prepare(`DELETE FROM mates_notes WHERE activitat = ?`).bind(body.id).run();
          await db.prepare(`DELETE FROM mates_activitats WHERE id = ?`).bind(body.id).run();
          return json({ ok: true });
        }

        // Les notes van totes juntes: es tecleja la columna sencera i es desa
        // un cop, que anar guardant casella a casella són cent peticions.
        case "notes": {
          const notes = Array.isArray(body.notes) ? body.notes.slice(0, 2000) : [];
          const permeses = new Map();
          let desades = 0, esborrades = 0;
          for (const n of notes) {
            if (!SAFE_ID.test(n.activitat || "") || !SAFE_ID.test(n.alumne || "")) continue;
            if (!permeses.has(n.activitat)) {
              const a = await nivellDeLActivitat(db, n.activitat);
              permeses.set(n.activitat, !!a && await esDeLaZona(db, a.curs, a.nivell));
            }
            if (!permeses.get(n.activitat)) continue;
            const v = txt(n.nota, 12).trim();
            if (v === "") {
              await db.prepare(`DELETE FROM mates_notes WHERE activitat = ? AND alumne = ?`)
                .bind(n.activitat, n.alumne).run();
              esborrades++;
            } else {
              await db.prepare(
                `INSERT INTO mates_notes (activitat, alumne, nota, updated_at)
                      VALUES (?, ?, ?, ?)
                 ON CONFLICT(activitat, alumne) DO UPDATE SET
                      nota = excluded.nota, updated_at = excluded.updated_at`)
                .bind(n.activitat, n.alumne, v, ara).run();
              desades++;
            }
          }
          return json({ ok: true, desades, esborrades });
        }

        // Un alumne nou al grup. La clau és l'slug de «Cognoms Nom», la
        // mateixa que a la tutoria. Un alumne només és a un grup per curs: si
        // ja és en un altre, es diu i no es mou sense que ell ho vulgui.
        case "alumne": {
          const nivell = txt(body.nivell, 40);
          if (!(await esDeLaZona(db, curs, nivell))) return fora();
          const cognoms = txt(body.cognoms, 80).trim();
          const nom = txt(body.nom, 60).trim();
          if (!cognoms || !nom) return json({ error: "falta_nom" }, 400);
          const id = slug(`${cognoms} ${nom}`);
          if (!SAFE_ID.test(id)) return json({ error: "bad_id" }, 400);
          const ja = await db.prepare(
            `SELECT nivell FROM mates_alumnes WHERE curs = ? AND id = ?`).bind(curs, id).first();
          if (ja) {
            return json({ error: ja.nivell === nivell ? "ja_hi_es" : "ja_es_a_un_altre_grup",
                          detall: ja.nivell === nivell
                            ? `${cognoms}, ${nom} ja és en aquest grup.`
                            : `${cognoms}, ${nom} ja és al grup «${ja.nivell}».` }, 409);
          }
          await db.prepare(
            `INSERT INTO mates_alumnes (curs, id, nivell, grup_origen, cognoms, nom, updated_at)
                  VALUES (?, ?, ?, ?, ?, ?, ?)`)
            .bind(curs, id, nivell, txt(body.grup_origen, 20).trim() || null, cognoms, nom, ara).run();
          return json({ ok: true, id });
        }

        // Treure un alumne del grup se'n porta també les seves notes d'aquest
        // grup: si es quedessin, tornarien a sortir si mai el tornés a posar.
        case "esborra-alumne": {
          const nivell = txt(body.nivell, 40);
          if (!SAFE_ID.test(body.id || "")) return json({ error: "bad_id" }, 400);
          if (!(await esDeLaZona(db, curs, nivell))) return fora();
          await db.prepare(
            `DELETE FROM mates_notes WHERE alumne = ? AND activitat IN
               (SELECT id FROM mates_activitats WHERE curs = ? AND nivell = ?)`)
            .bind(body.id, curs, nivell).run();
          await db.prepare(
            `DELETE FROM mates_alumnes WHERE curs = ? AND id = ? AND nivell = ?`)
            .bind(curs, body.id, nivell).run();
          return json({ ok: true });
        }

        default:
          return json({ error: "accio_desconeguda" }, 400);
      }
    } catch (e) {
      return json({ error: "db", detall: String(e && e.message || e) }, 500);
    }
  }

  return { onRequestGet, onRequestPost };
}
