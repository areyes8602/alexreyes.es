// L'accés a /ib-preguntas/, sense Cloudflare Access (l'Àlex, 10/12/2026: «no
// me gusta entrar dos veces; en Aunova lo hace sin ello»).
//
// Com a Aunova amb els grups: la identitat és la classe, no la persona.
//  - L'alumnat entra amb l'ENLLAÇ DE CLASSE (/ib-preguntas/entra?c=<codi>) o
//    escrivint el codi. No hi ha comptes ni contrasenyes ni cap dada seva.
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

// Qui és: "profe", "classe" o null. La sessió de classe porta el codi amb què
// es va obrir: si el codi canvia, deixa de valer.
export async function qui(request, env) {
  if (!env.TUTORIA_SECRET) return null;
  const u = await verifyToken(getCookie(request, COOKIE), env.TUTORIA_SECRET);
  if (u === "profe") return "profe";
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
