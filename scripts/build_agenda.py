#!/usr/bin/env python3
"""build_agenda.py — Només l'agenda de les assignatures vives.

Escriu assets/data/docencia-unitats.json i assets/data/docencia-agenda.json
(classes de data/manuscrits.json; deures, exàmens i entregues de
data/agenda.json) sense tornar a generar cap hub. És el que ha d'executar la
pasada de després de cada classe de GoodNotes.

Uso:
    python3 scripts/build_agenda.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_active_subjects as b  # noqa: E402

if __name__ == "__main__":
    b.escriu_unitats_docencia()
