// GET /ib-preguntas/pdf/<nom>.pdf — serveix un PDF des de R2.
//
// Els PDF de l'IB NO són fitxers estàtics del lloc ni passen pel repositori:
// viuen al bucket R2 privat «ib-preguntas» (binding IB_PREGUNTAS) i només
// surten per aquí, després del middleware (functions/ib-preguntas/_porta.js).
import { capcaleresPrivades } from "../_porta.js";

const NOM_SEGUR = /^[A-Za-z0-9_-]{1,80}\.pdf$/;

export async function onRequestGet(context) {
  const { params, env } = context;
  const nom = String(params.nom || "");
  if (!NOM_SEGUR.test(nom)) return new Response("No trobat.", { status: 404 });
  if (!env.IB_PREGUNTAS) return new Response("Falta el bucket.", { status: 503 });

  const obj = await env.IB_PREGUNTAS.get(`u13/${nom}`);
  if (!obj) return new Response("No trobat.", { status: 404 });

  return new Response(obj.body, {
    headers: capcaleresPrivades({
      "content-type": "application/pdf",
      "content-disposition": `inline; filename="${nom}"`,
    }),
  });
}
