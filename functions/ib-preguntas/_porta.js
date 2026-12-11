// L'accés a /ib-preguntas/, sense Cloudflare Access (l'Àlex, 10/12/2026: «no
// me gusta entrar dos veces; en Aunova lo hace sin ello»).
//
// Com a Aunova amb els grups: la identitat és la classe, no la persona.
//  - L'alumnat entra escrivint el SEU CORREU (l'Àlex, 11/12/2026: «solo
//    poniendo el mail de mis 3 alumnos»), si és a la llista IB_CORREUS de Pages.
//    També val l'enllaç de classe (/ib-preguntas/entra?c=<codi>), de reserva.
//  - L'Àlex hi entra des del seu quadern (/mates-ib/api/preguntes), que ja
//    exigeix el seu usuari i contrasenya: no torna a fer login.
//
// El codi no és cap variable nova: surt del TUTORIA_SECRET (HMAC). Si cal
// canviar-lo (un enllaç que ha corregut), es posa IB_PREGUNTES_VERSIO a Pages
// amb un valor nou: el codi canvia i les sessions d'alumnes velles moren.
import { makeToken, verifyToken, timingEqual } from "../_sessio.js";
import { getCookie } from "../panel/_auth.js";

export const COOKIE = "ibpreg_session";
const DIES = 60 * 60 * 24 * 30; // un mes: és material de classe, no dades personals

const enc = new TextEncoder();

async function hmacHex(secret, msg) {
  const key = await crypto.subtle.importKey("raw", enc.encode(secret),
    { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const sig = new Uint8Array(await crypto.subtle.sign("HMAC", key, enc.encode(msg)));
  return [...sig].map((b) => b.toString(16).padStart(2, "0")).join("");
}

// El codi de classe vigent: 10 caràcters, sense lletres que es confonguin.
export async function codiClasse(env) {
  const h = await hmacHex(env.TUTORIA_SECRET, `ib-preguntas|${env.IB_PREGUNTES_VERSIO || "1"}`);
  const alfabet = "abcdefghjkmnpqrstuvwxyz23456789";
  let c = "";
  for (let i = 0; i < 10; i++) c += alfabet[parseInt(h.slice(i * 2, i * 2 + 2), 16) % alfabet.length];
  return c;
}

// La llista de correus que poden entrar: variable IB_CORREUS de Pages (separats
// per comes, espais o salts de línia). NO va al repositori, que és públic.
export function correus(env) {
  return String(env.IB_CORREUS || "").toLowerCase().split(/[\s,;]+/).filter((c) => c.includes("@"));
}

export function netejaCorreu(c) {
  return String(c || "").trim().toLowerCase();
}

// La sessió d'un alumne no porta el correu, sinó una empremta (HMAC): si se'l
// treu de la llista, la seva sessió deixa de valer.
export async function empremta(correu, env) {
  return (await hmacHex(env.TUTORIA_SECRET, `ib-correu|${correu}`)).slice(0, 24);
}

export async function correuPermes(correu, env) {
  const net = netejaCorreu(correu);
  return !!net && correus(env).some((c) => timingEqual(c, net));
}

// Qui és: "profe", "alumne", "classe" o null.
export async function qui(request, env) {
  if (!env.TUTORIA_SECRET) return null;
  const u = await verifyToken(getCookie(request, COOKIE), env.TUTORIA_SECRET);
  if (u === "profe") return "profe";
  if (u && u.startsWith("alumne:")) {
    const e = u.slice(7);
    for (const c of correus(env)) if (timingEqual(e, await empremta(c, env))) return "alumne";
    return null;
  }
  if (u && u.startsWith("classe:") && timingEqual(u.slice(7), await codiClasse(env))) return "classe";
  return null;
}

export async function cookieDe(usuari, env) {
  const t = await makeToken(usuari, env.TUTORIA_SECRET);
  return `${COOKIE}=${t}; Path=/ib-preguntas; HttpOnly; Secure; SameSite=Lax; Max-Age=${DIES}`;
}

export function cookieFora() {
  return `${COOKIE}=; Path=/ib-preguntas; HttpOnly; Secure; SameSite=Lax; Max-Age=0`;
}

// Capçaleres de tot el que surt d'aquí: res a la memòria cau ni als cercadors.
export function capcaleresPrivades(extra = {}) {
  return {
    "cache-control": "no-store, private",
    "x-robots-tag": "noindex, nofollow, noarchive",
    "referrer-policy": "no-referrer",
    ...extra,
  };
}
