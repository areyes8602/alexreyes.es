#!/usr/bin/env bash
# Puja el banc de preguntes de l'IB al bucket R2 privat «ib-preguntas».
#
#   scripts/ib_preguntas_puja.sh <carpeta>
#
# La carpeta (la de la unitat, p. ex. ib-u13/) té:
#   banco/*.json  → ib-preguntas/banco/  (ho llegeix functions/ib-preguntas/banco/)
#   pdf/*.pdf     → ib-preguntas/u13/    (ho llegeix functions/ib-preguntas/pdf/)
#
# Res d'això entra mai al repositori (és públic i té forks): la carpeta ha
# d'estar fora del repo, i l'script s'hi nega si no ho està.
set -euo pipefail
DIR="${1:?Cal la carpeta del banc}"
REPO="$(cd "$(dirname "$0")/.." && pwd)"
ABS="$(cd "$DIR" && pwd)"
case "$ABS/" in "$REPO"/*) echo "La carpeta és dins del repositori: no es puja res." >&2; exit 1;; esac
n=0
for f in "$ABS"/banco/*.json; do
  [ -e "$f" ] || continue
  npx wrangler r2 object put "ib-preguntas/banco/$(basename "$f")" \
    --file "$f" --content-type "application/json; charset=utf-8" --remote >/dev/null
  n=$((n+1))
done
for f in "$ABS"/pdf/*.pdf; do
  [ -e "$f" ] || continue
  npx wrangler r2 object put "ib-preguntas/u13/$(basename "$f")" \
    --file "$f" --content-type application/pdf --remote >/dev/null
  n=$((n+1))
done
echo "$n fitxers pujats a ib-preguntas"
