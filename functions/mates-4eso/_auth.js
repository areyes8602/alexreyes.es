// Generat per scripts/build_quaderns.py: no s'edita aquí.
// La sessió de /mates-4eso/: la seva cookie, amb Path=/mates-4eso.
//
// Mateix usuari, mateixa contrasenya i mateix secret que la tutoria: és la
// mateixa persona entrant a coses seves. El que no comparteixen és la sessió:
// cada zona s'obre i es tanca per separat.
import { fesSessio } from "../_sessio.js";

export { makeToken, verifyToken, timingEqual, privateHeaders, json, unauthorized, MAX_AGE }
  from "../_sessio.js";

export const COOKIE = "mates4eso_session";
const sessio = fesSessio(COOKIE, "/mates-4eso");

export const getSessionCookie = sessio.getSessionCookie;
export const sessionCookie = sessio.sessionCookie;
export const clearCookie = sessio.clearCookie;
export const requireSession = sessio.requireSession;
