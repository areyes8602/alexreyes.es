#!/usr/bin/env bash
# Puja els PDF de preguntes de l'IB al bucket R2 privat «ib-preguntas».
#
#   scripts/ib_preguntas_puja.sh <carpeta-amb-els-pdf>
#
# Van a u13/, que és on els busca functions/ib-preguntas/pdf/[nom].js.
#
# Els PDF NO entren mai al repositori (és públic i té forks): la carpeta ha
# d'estar fora del repo, i l'script s'hi nega si no ho està.
set -euo pipefail
DIR="${1:?Cal la carpeta amb els PDF}"
PREFIX="u13"
REPO="$(cd "$(dirname "$0")/.." && pwd)"
ABS="$(cd "$DIR" && pwd)"
case "$ABS/" in "$REPO"/*) echo "La carpeta és dins del repositori: no es puja res." >&2; exit 1;; esac
n=0
for f in "$ABS"/*.pdf; do
  npx wrangler r2 object put "ib-preguntas/$PREFIX/$(basename "$f")" \
    --file "$f" --content-type application/pdf --remote >/dev/null
  n=$((n+1))
done
echo "$n PDF pujats a ib-preguntas/$PREFIX/"
