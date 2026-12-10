// Guarda /ib-preguntas/*: sense el testimoni d'Access vàlid no se serveix
// res, ni la pàgina ni els PDF (vegeu _access.js).
import { verificaAccess, capcaleresPrivades } from "./_access.js";

export async function onRequest(context) {
  const { request, env, next } = context;
  if (!env.ACCESS_TEAM_DOMAIN || !env.ACCESS_AUD) {
    return new Response("Zona no configurada.", {
      status: 503, headers: capcaleresPrivades({ "content-type": "text/plain; charset=utf-8" }) });
  }
  const correu = await verificaAccess(request, env);
  if (!correu) {
    return new Response("Acceso restringido.", {
      status: 403, headers: capcaleresPrivades({ "content-type": "text/plain; charset=utf-8" }) });
  }
  const resposta = await next();
  const r = new Response(resposta.body, resposta);
  for (const [k, v] of Object.entries(capcaleresPrivades())) r.headers.set(k, v);
  return r;
}
