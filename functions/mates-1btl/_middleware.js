// Generat per scripts/build_quaderns.py: no s'edita aquí.
// Guarda /mates-1btl/*: sense sessió vàlida no se serveix res.
import { porta } from "../_zona.js";
import { requireSession } from "./_auth.js";

export const ZONA = {
  ...{"base": "/mates-1btl", "titol": "Matemàtiques Aplicades a les CCSS · 1r de Batxillerat", "subtitol": "Acceso privado", "emoji": "📊"},
  requireSession,
};

export async function onRequest(context) {
  return porta(context, ZONA);
}
