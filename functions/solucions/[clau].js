// /solucions/<clau>?lang=es|ca|en — solucions que s'obren a una hora.
//
// El repositori és públic: les solucions d'una fitxa que no s'han de veure fins
// a una hora concreta (per exemple, un repàs que es fa a classe en una guàrdia)
// no poden ser a l'HTML ni al JS. Són a la base D1 (TUTORIA_DB, taula
// `solucions_programades`) i aquest endpoint només les torna quan l'hora del
// servidor ha passat `obre` (mil·lisegons UTC). Abans torna només l'hora
// d'obertura, perquè la pàgina ensenyi un compte enrere.
//
// La taula (es crea a mà, una sola vegada):
//   CREATE TABLE solucions_programades (clau TEXT NOT NULL, idioma TEXT NOT NULL,
//     obre INTEGER NOT NULL, contingut TEXT NOT NULL, PRIMARY KEY (clau, idioma));
// `contingut` és un JSON { id_de_l_apartat: html_de_la_solucio }.
// No hi ha cap dada d'alumnes.

const CAPS = {
  "content-type": "application/json; charset=utf-8",
  "cache-control": "no-store",
  "x-robots-tag": "noindex, nofollow",
};

const resposta = (cos, status = 200) => new Response(JSON.stringify(cos), { status, headers: CAPS });

export async function onRequestGet({ params, request, env }) {
  if (!env.TUTORIA_DB) return resposta({ error: "no_db" }, 503);
  const clau = String(params.clau || "");
  if (!/^[a-z0-9-]{1,60}$/.test(clau)) return resposta({ error: "not_found" }, 404);
  let idioma = new URL(request.url).searchParams.get("lang") || "es";
  if (!["es", "ca", "en"].includes(idioma)) idioma = "es";
  try {
    const fila = await env.TUTORIA_DB
      .prepare("SELECT obre, contingut FROM solucions_programades WHERE clau = ? AND idioma = ?")
      .bind(clau, idioma)
      .first();
    if (!fila) return resposta({ error: "not_found" }, 404);
    const ara = Date.now();
    if (ara < fila.obre) return resposta({ obert: false, obre: fila.obre, ara });
    return resposta({ obert: true, obre: fila.obre, ara, solucions: JSON.parse(fila.contingut) });
  } catch (e) {
    return resposta({ error: "db" }, 500);
  }
}
