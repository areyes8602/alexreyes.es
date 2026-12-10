// Guarda /ib-preguntas/*: sense sessió (de classe o de l'Àlex) no surt res.
import { qui, capcaleresPrivades } from "./_porta.js";

export async function onRequest(context) {
  const { request, env, next } = context;
  const url = new URL(request.url);

  if (!env.TUTORIA_SECRET) {
    return new Response("Zona no configurada.", { status: 503, headers: capcaleresPrivades() });
  }
  // Entrar i sortir es gestionen sols.
  if (url.pathname === "/ib-preguntas/entra" || url.pathname === "/ib-preguntas/surt") return next();

  if (await qui(request, env)) {
    const res = await next();
    const out = new Response(res.body, res);
    for (const [k, v] of Object.entries(capcaleresPrivades())) out.headers.set(k, v);
    return out;
  }

  if (url.pathname.startsWith("/ib-preguntas/banco/") || url.pathname.startsWith("/ib-preguntas/pdf/")) {
    return new Response(JSON.stringify({ error: "unauthorized" }), {
      status: 401, headers: capcaleresPrivades({ "content-type": "application/json; charset=utf-8" }),
    });
  }
  return new Response(paginaEntrada(url.searchParams.get("e")), {
    status: 200, headers: capcaleresPrivades({ "content-type": "text/html; charset=utf-8" }),
  });
}

function paginaEntrada(err) {
  const msg = err === "1" ? '<p class="err">Ese código no es válido. Pídeselo a tu profesor.</p>' : "";
  return `<!DOCTYPE html><html lang="es"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>IB AI · Preguntas de examen</title>
<style>
 *{box-sizing:border-box}
 body{margin:0;min-height:100vh;display:flex;align-items:center;justify-content:center;
   background:linear-gradient(135deg,#0f766e,#065f46);
   font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;padding:20px}
 .card{background:#fff;border-radius:18px;padding:30px 26px;width:100%;max-width:360px;
   box-shadow:0 20px 60px rgba(0,0,0,.25);text-align:center}
 h1{font-size:1.15rem;margin:.2rem 0 .3rem}
 p{color:#555;font-size:.9rem;margin:.3rem 0 1.1rem}
 input{width:100%;padding:12px;border:1px solid #d6d6d6;border-radius:10px;font-size:1.05rem;
   text-align:center;letter-spacing:.12em}
 button{width:100%;margin-top:12px;padding:12px;border:0;border-radius:10px;background:#0f766e;
   color:#fff;font-weight:600;font-size:1rem;cursor:pointer}
 .err{color:#b91c1c;font-weight:600}
 .profe{display:block;margin-top:16px;font-size:.8rem;color:#777}
</style></head><body><div class="card">
<h1>IB Mathematics: AI · Preguntas de examen</h1>
<p>Entra con el enlace de clase o escribe el código que te ha dado tu profesor.</p>
${msg}
<form method="post" action="/ib-preguntas/entra">
<input name="c" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="Código de clase" required>
<button type="submit">Entrar</button>
</form>
<a class="profe" href="/mates-ib/">Soy el profesor</a>
</div></body></html>`;
}
