// /ib-preguntas/entra — l'alumnat entra:
//   POST correu=<el seu correu>  (ha de ser a IB_CORREUS)
//   GET  ?c=<codi> / POST c=<codi> (l'enllaç de classe, de reserva)
import { codiClasse, cookieDe, capcaleresPrivades, correuPermes, netejaCorreu, empremta } from "./_porta.js";
import { timingEqual } from "../_sessio.js";

async function resposta(request, usuari, env) {
  const headers = new Headers(capcaleresPrivades());
  if (usuari) {
    headers.append("Set-Cookie", await cookieDe(usuari, env));
    headers.set("Location", new URL("/ib-preguntas/", request.url).toString());
  } else {
    // Fre a l'endevinar correus o codis.
    await new Promise((r) => setTimeout(r, 1000));
    headers.set("Location", new URL("/ib-preguntas/?e=1", request.url).toString());
  }
  return new Response(null, { status: 303, headers });
}

async function perCodi(codi, env) {
  const net = String(codi || "").trim().toLowerCase();
  return env.TUTORIA_SECRET && net && timingEqual(net, await codiClasse(env)) ? `classe:${net}` : null;
}

async function perCorreu(correu, env) {
  if (!env.TUTORIA_SECRET || !(await correuPermes(correu, env))) return null;
  return `alumne:${await empremta(netejaCorreu(correu), env)}`;
}

export async function onRequestGet({ request, env }) {
  return resposta(request, await perCodi(new URL(request.url).searchParams.get("c"), env), env);
}

export async function onRequestPost({ request, env }) {
  let f = null;
  try { f = await request.formData(); } catch (e) { /* cos buit */ }
  const correu = f && f.get("correu");
  const usuari = correu ? await perCorreu(correu, env) : await perCodi(f && f.get("c"), env);
  return resposta(request, usuari, env);
}
