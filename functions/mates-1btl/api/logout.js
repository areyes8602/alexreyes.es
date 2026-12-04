// Generat per scripts/build_quaderns.py: no s'edita aquí.
// /mates-1btl/api/logout — tanca la sessió d'aquesta zona i torna a la matèria.
import { fesLogout } from "../../_entrada.js";
import { clearCookie } from "../_auth.js";

export const onRequest = fesLogout({ clearCookie }, "/docencia/ccss-1btl/");
