// Generat per scripts/build_quaderns.py: no s'edita aquí.
// /mates-4eso/api/quadern — el quadern d'avaluació (functions/_quadern.js).
import { fesQuadern } from "../../_quadern.js";
import { requireSession } from "../_auth.js";

export const { onRequestGet, onRequestPost } = fesQuadern({
  ...{"materia": "mates-4eso", "grup": "4t ESO D"},
  requireSession,
});
