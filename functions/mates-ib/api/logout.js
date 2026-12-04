// Generat per scripts/build_quaderns.py: no s'edita aquí.
// /mates-ib/api/logout — tanca la sessió d'aquesta zona i torna a la matèria.
import { fesLogout } from "../../_entrada.js";
import { clearCookie } from "../_auth.js";

export const onRequest = fesLogout({ clearCookie }, "/docencia/ib-ai/2025-2027/");
