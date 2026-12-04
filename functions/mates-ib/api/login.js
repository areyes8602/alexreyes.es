// Generat per scripts/build_quaderns.py: no s'edita aquí.
// POST /mates-ib/api/login — valida credencials i obre la sessió de la zona.
import { fesLogin } from "../../_entrada.js";
import { sessionCookie } from "../_auth.js";

export const { onRequestPost, onRequestGet } = fesLogin({ sessionCookie }, "/mates-ib");
