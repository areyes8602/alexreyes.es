// La porta de /ib-preguntas/: Cloudflare Access + comprovació aquí mateix.
//
// Les preguntes són d'exàmens oficials de l'IB (amb copyright). Qui hi pot
// entrar ho decideix l'aplicació de Cloudflare Access d'aquesta ruta: una
// llista de correus que viu NOMÉS a Cloudflare, mai en aquest repositori,
// que és públic.
//
// Access atura la petició a l'edge, però aquí es torna a comprovar el
// testimoni que Access hi afegeix (Cf-Access-Jwt-Assertion): signatura,
// audiència, emissor i caducitat. Així, si algun dia la regla d'Access es
// desactiva o s'hi entra per un altre domini (per exemple *.pages.dev, que
// Access no cobreix si no s'hi afegeix), no surt res igualment.
//
// Variables a Cloudflare Pages (projecte alexreyes-web):
//   ACCESS_TEAM_DOMAIN  p. ex. «nomdelequip.cloudflareaccess.com»
//   ACCESS_AUD          l'«Application Audience (AUD) Tag» de l'aplicació
// Sense totes dues no se serveix res.

const b64url = (s) => {
  s = s.replace(/-/g, "+").replace(/_/g, "/");
  while (s.length % 4) s += "=";
  return Uint8Array.from(atob(s), (c) => c.charCodeAt(0));
};
const llegeixJson = (s) => JSON.parse(new TextDecoder().decode(b64url(s)));

async function clausDelEquip(equip) {
  const r = await fetch(`https://${equip}/cdn-cgi/access/certs`, {
    cf: { cacheTtl: 3600, cacheEverything: true },
  });
  if (!r.ok) return [];
  return (await r.json()).keys || [];
}

// Testimoni vàlid → torna el correu de qui entra; si no, null.
export async function verificaAccess(request, env) {
  const equip = env.ACCESS_TEAM_DOMAIN, aud = env.ACCESS_AUD;
  if (!equip || !aud) return null;
  const testimoni = request.headers.get("Cf-Access-Jwt-Assertion");
  if (!testimoni) return null;
  const parts = testimoni.split(".");
  if (parts.length !== 3) return null;
  let cap, cos;
  try { cap = llegeixJson(parts[0]); cos = llegeixJson(parts[1]); } catch { return null; }
  if (cap.alg !== "RS256") return null;

  const jwk = (await clausDelEquip(equip)).find((k) => k.kid === cap.kid);
  if (!jwk) return null;
  const clau = await crypto.subtle.importKey(
    "jwk", jwk, { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" }, false, ["verify"]);
  const bo = await crypto.subtle.verify(
    "RSASSA-PKCS1-v1_5", clau, b64url(parts[2]),
    new TextEncoder().encode(`${parts[0]}.${parts[1]}`));
  if (!bo) return null;

  const ara = Math.floor(Date.now() / 1000);
  const auds = Array.isArray(cos.aud) ? cos.aud : [cos.aud];
  if (!auds.includes(aud)) return null;
  if (cos.iss !== `https://${equip}`) return null;
  if (!cos.exp || cos.exp < ara) return null;
  return cos.email || null;
}

export function capcaleresPrivades(extra = {}) {
  return {
    "cache-control": "no-store, no-cache, must-revalidate, private",
    "x-robots-tag": "noindex, nofollow, noarchive",
    "referrer-policy": "no-referrer",
    ...extra,
  };
}
