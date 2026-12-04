// Generat per scripts/build_quaderns.py: no s'edita aquí.
// La sessió de /mates-ib/: la seva cookie, amb Path=/mates-ib.
//
// Mateix usuari, mateixa contrasenya i mateix secret que la tutoria: és la
// mateixa persona entrant a coses seves. El que no comparteixen és la sessió:
// cada zona s'obre i es tanca per separat.
import { fesSessio } from "../_sessio.js";

export { makeToken, verifyToken, timingEqual, privateHeaders, json, unauthorized, MAX_AGE }
  from "../_sessio.js";

export const COOKIE = "matesib_session";
const sessio = fesSessio(COOKIE, "/mates-ib");

export const getSessionCookie = sessio.getSessionCookie;
export const sessionCookie = sessio.sessionCookie;
export const clearCookie = sessio.clearCookie;
export const requireSession = sessio.requireSession;
