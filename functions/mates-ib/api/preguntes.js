// GET /mates-ib/api/preguntes — de la zona privada a les preguntes d'examen.
//
// Aquí només s'hi arriba amb la sessió de /mates-ib/ (el middleware de la zona
// ja l'ha comprovada), així que l'Àlex no ha de tornar a fer login: se li obre
// la sessió de professor de /ib-preguntas/ i hi va. No el genera
// build_quaderns.py: és només d'aquesta zona.
import { cookieDe, capcaleresPrivades } from "../../ib-preguntas/_porta.js";

export async function onRequestGet({ request, env }) {
  const headers = new Headers(capcaleresPrivades());
  headers.append("Set-Cookie", await cookieDe("profe", env));
  headers.set("Location", new URL("/ib-preguntas/", request.url).toString());
  return new Response(null, { status: 303, headers });
}
