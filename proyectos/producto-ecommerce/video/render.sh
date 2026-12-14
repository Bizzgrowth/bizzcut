#!/usr/bin/env bash
# ./render.sh [escena ...] → salida/<escena>.mp4 (sin audio), una escena a la vez, bajo el lock de render.
# Salta las escenas cuyo HTML y capturas no cambiaron desde el último render (salida/<escena>.hash).
set -euo pipefail
cd "$(dirname "$0")"
python3 build.py "$@" >/dev/null
for n in ${@:-$(ls escenas/[0-9]*.py | xargs -n1 basename | sed 's/\.py$//')}; do
  h=$(cat "$n.html" capturas/*.png assets/* 2>/dev/null | sha1sum | cut -c1-16)
  if [ -f "salida/$n.mp4" ] && [ "$(cat "salida/$n.hash" 2>/dev/null)" = "$h" ]; then echo "= $n (sin cambios)"; continue; fi
  echo "> $n"
  flock /tmp/bizzcut-rend.lock nice -n 15 ionice -c3 node /home/dikay/Documentos/bizzcut/challenge/kit/herramientas/render.js . "$n.html" "salida/$n.mp4" --workers 1
  echo "$h" > "salida/$n.hash"
done
