// GET /ib-preguntas/qui — qui ha entrat i, si és l'Àlex, l'enllaç de classe
// per passar-lo als alumnes. El middleware ja ha comprovat la sessió.
import { qui, codiClasse, capcaleresPrivades } from "./_porta.js";

export async function onRequestGet({ request, env }) {
  const q = await qui(request, env);
  const dades = { qui: q };
  if (q === "profe") {
    const codi = await codiClasse(env);
    dades.codi = codi;
    dades.enllac = new URL(`/ib-preguntas/entra?c=${codi}`, request.url).toString();
  }
  return new Response(JSON.stringify(dades), {
    headers: capcaleresPrivades({ "content-type": "application/json; charset=utf-8" }),
  });
}
