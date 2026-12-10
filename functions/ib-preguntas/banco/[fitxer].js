// GET /ib-preguntas/banco/<fitxer>.json — el banc de preguntes, des de R2.
//
// Les preguntes transcrites dels exàmens de l'IB NO són al repositori (és
// públic): viuen al bucket R2 privat «ib-preguntas» (binding IB_PREGUNTAS),
// a banco/index.json (les unitats) i banco/<unitat>.json (les preguntes), i
// només surten per aquí, després del middleware (functions/ib-preguntas/_porta.js).
import { capcaleresPrivades } from "../_porta.js";

const NOM_SEGUR = /^[a-z0-9-]{1,40}\.json$/;

export async function onRequestGet(context) {
  const { params, env } = context;
  const nom = String(params.fitxer || "");
  if (!NOM_SEGUR.test(nom)) return new Response("No trobat.", { status: 404 });
  if (!env.IB_PREGUNTAS) return new Response("Falta el bucket.", { status: 503 });

  const obj = await env.IB_PREGUNTAS.get(`banco/${nom}`);
  if (!obj) return new Response("No trobat.", { status: 404 });

  return new Response(obj.body, {
    headers: capcaleresPrivades({ "content-type": "application/json; charset=utf-8" }),
  });
}
