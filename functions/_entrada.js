// Entrar i sortir d'una zona privada de matèria: el login i el logout de
// totes són el mateix, només canvia la carpeta i la pàgina pública on es torna.
//
// Les credencials són les de la tutoria (TUTORIA_USER, TUTORIA_PASS): és la
// mateixa persona entrant a coses seves. La sessió, en canvi, és de cada zona.
import { makeToken, timingEqual, privateHeaders } from "./_sessio.js";

// POST <base>/api/login — valida credencials i obre la sessió de la zona.
export function fesLogin(sessio, base) {
  async function onRequestPost(context) {
    const { request, env } = context;
    let user = "", pass = "";
    try {
      const form = await request.formData();
      user = (form.get("user") || "").toString();
      pass = (form.get("pass") || "").toString();
    } catch (e) { /* cos buit */ }

    const ok =
      env.TUTORIA_USER && env.TUTORIA_PASS && env.TUTORIA_SECRET &&
      timingEqual(user, env.TUTORIA_USER) &&
      timingEqual(pass, env.TUTORIA_PASS);

    const headers = new Headers(privateHeaders());
    if (!ok) {
      // Fre al provat de contrasenyes: un segon per intent fallat. No
      // substitueix una contrasenya llarga i aleatòria, la completa.
      await new Promise((r) => setTimeout(r, 1000));
      headers.set("Location", new URL(`${base}/?e=1`, request.url).toString());
      return new Response(null, { status: 303, headers });
    }
    headers.append("Set-Cookie", sessio.sessionCookie(await makeToken(user, env.TUTORIA_SECRET)));
    headers.set("Location", new URL(`${base}/`, request.url).toString());
    return new Response(null, { status: 303, headers });
  }

  async function onRequestGet(context) {
    return new Response(null, {
      status: 303,
      headers: { Location: new URL(`${base}/`, context.request.url).toString() },
    });
  }

  return { onRequestPost, onRequestGet };
}

// <base>/api/logout — tanca la sessió d'aquesta zona i torna a la pàgina
// pública de la matèria: tancar sessió és sortir, no tornar a intentar entrar.
export function fesLogout(sessio, sortida) {
  return async function onRequest(context) {
    const headers = new Headers(privateHeaders());
    headers.append("Set-Cookie", sessio.clearCookie());
    headers.set("Location", new URL(sortida, context.request.url).toString());
    return new Response(null, { status: 303, headers });
  };
}
