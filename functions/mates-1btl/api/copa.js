// Generat per scripts/build_quaderns.py: no s'edita aquí.
// /mates-1btl/api/copa — la taula del jurat de la Copa Cangur (functions/_copa.js).
// Aquí sí que hi ha les solucions: només amb la sessió de la zona.
import { fesCopa } from "../../_copa.js";
import { requireSession } from "../_auth.js";

export const { onRequestGet, onRequestPost } = fesCopa({ materia: "mates-1btl", requireSession });
