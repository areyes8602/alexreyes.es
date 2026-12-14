// /copa/api/estat — el marcador públic de la Copa Cangur.
//
// Ho pot llegir tothom: és el que es projecta a classe. No porta ni les
// solucions ni les respostes dels equips, només punts, encerts i errors
// (vegeu vistaPublica a functions/_copa.js). Sense ?p=, la darrera partida
// que ha començat.
import { estatPublic } from "../../_copa.js";

const CAPS = {
  "content-type": "application/json; charset=utf-8",
  "cache-control": "no-store",
  "x-robots-tag": "noindex, nofollow",
};

export async function onRequestGet({ request, env }) {
  if (!env.TUTORIA_DB) return new Response(JSON.stringify({ error: "no_db" }), { status: 503, headers: CAPS });
  try {
    const id = new URL(request.url).searchParams.get("p");
    const estat = await estatPublic(env.TUTORIA_DB, id, Date.now());
    if (!estat) return new Response(JSON.stringify({ error: "not_found" }), { status: 404, headers: CAPS });
    return new Response(JSON.stringify(estat), { headers: CAPS });
  } catch (e) {
    return new Response(JSON.stringify({ error: "db" }), { status: 500, headers: CAPS });
  }
}
