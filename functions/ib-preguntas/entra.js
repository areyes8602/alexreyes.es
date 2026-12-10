// /ib-preguntas/entra — l'alumnat entra amb el codi de classe:
//   GET  ?c=<codi>   (l'enllaç de classe)
//   POST c=<codi>    (el codi escrit a mà)
import { codiClasse, cookieDe, capcaleresPrivades } from "./_porta.js";
import { timingEqual } from "../_sessio.js";

async function entra(request, env, codi) {
  const net = String(codi || "").trim().toLowerCase();
  const headers = new Headers(capcaleresPrivades());
  if (env.TUTORIA_SECRET && net && timingEqual(net, await codiClasse(env))) {
    headers.append("Set-Cookie", await cookieDe(`classe:${net}`, env));
    headers.set("Location", new URL("/ib-preguntas/", request.url).toString());
  } else {
    // Fre a l'endevinar codis.
    await new Promise((r) => setTimeout(r, 1000));
    headers.set("Location", new URL("/ib-preguntas/?e=1", request.url).toString());
  }
  return new Response(null, { status: 303, headers });
}

export async function onRequestGet({ request, env }) {
  return entra(request, env, new URL(request.url).searchParams.get("c"));
}

export async function onRequestPost({ request, env }) {
  let c = "";
  try { c = (await request.formData()).get("c"); } catch (e) { /* cos buit */ }
  return entra(request, env, c);
}
