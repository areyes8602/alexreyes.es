// Generat per scripts/build_quaderns.py: no s'edita aquí.
// Guarda /mates-4eso/*: sense sessió vàlida no se serveix res.
import { porta } from "../_zona.js";
import { requireSession } from "./_auth.js";

export const ZONA = {
  ...{"base": "/mates-4eso", "titol": "Matemàtiques · 4t d'ESO", "subtitol": "Acceso privado", "emoji": "📐"},
  requireSession,
};

export async function onRequest(context) {
  return porta(context, ZONA);
}
