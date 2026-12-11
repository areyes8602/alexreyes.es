// GET /ib-preguntas/qui — qui ha entrat i, si és l'Àlex, l'adreça per als alumnes
// i quants correus hi ha a la llista (mai quins). El middleware ja ha comprovat la sessió.
import { qui, codiClasse, correus, capcaleresPrivades } from "./_porta.js";

export async function onRequestGet({ request, env }) {
  const q = await qui(request, env);
  const dades = { qui: q };
  if (q === "profe") {
    const codi = await codiClasse(env);
    dades.codi = codi;
    dades.correus = correus(env).length; // quants, no quins
    dades.entrada = new URL("/ib-preguntas/", request.url).toString();
    dades.enllac = new URL(`/ib-preguntas/entra?c=${codi}`, request.url).toString();
  }
  return new Response(JSON.stringify(dades), {
    headers: capcaleresPrivades({ "content-type": "application/json; charset=utf-8" }),
  });
}
