// Generat per scripts/build_quaderns.py: no s'edita aquí.
// /mates-ib/api/quadern — el quadern d'avaluació (functions/_quadern.js).
import { fesQuadern } from "../../_quadern.js";
import { requireSession } from "../_auth.js";

export const { onRequestGet, onRequestPost } = fesQuadern({
  ...{"materia": "mates-ib", "grup": "IB AI 2025-27"},
  requireSession,
});
