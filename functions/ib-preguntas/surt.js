// /ib-preguntas/surt — tanca la sessió d'aquest navegador.
import { cookieFora, capcaleresPrivades } from "./_porta.js";

export async function onRequest({ request }) {
  const headers = new Headers(capcaleresPrivades());
  headers.append("Set-Cookie", cookieFora());
  headers.set("Location", new URL("/ib-preguntas/", request.url).toString());
  return new Response(null, { status: 303, headers });
}
