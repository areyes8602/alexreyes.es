// Generat per scripts/build_quaderns.py: no s'edita aquí.
// Guarda /mates-ib/*: sense sessió vàlida no se serveix res.
import { porta } from "../_zona.js";
import { requireSession } from "./_auth.js";

export const ZONA = {
  ...{"base": "/mates-ib", "titol": "IB Mathematics: AI · Promoció 2025-2027", "subtitol": "Acceso privado", "emoji": "🎓"},
  requireSession,
};

export async function onRequest(context) {
  return porta(context, ZONA);
}
