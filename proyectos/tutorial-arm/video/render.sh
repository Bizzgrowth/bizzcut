#!/usr/bin/env bash
# ./render.sh [escena ...] → salida/<escena>.mp4 + salida/<escena>_sfx.wav, un proceso, bajo el lock de la GPU.
# Salta las escenas cuyo HTML no cambió desde el último render (salida/<escena>.hash).
set -euo pipefail
cd "$(dirname "$0")"
python3 build.py "$@" >/dev/null
for n in ${@:-$(ls escenas/[0-9]*.py | xargs -n1 basename | sed 's/\.py$//')}; do
  h=$(cat "$n.html" capturas/*.png capturas/v3/*.png assets/*.* assets/readme/* 2>/dev/null | sha1sum | cut -c1-16)
  if [ -f "salida/$n.mp4" ] && [ "$(cat "salida/$n.hash" 2>/dev/null)" = "$h" ]; then echo "= $n (sin cambios)"; continue; fi
  echo "> $n"
  flock /tmp/bizzcut-rend.lock node /home/dikay/Documentos/bizzcut/challenge/kit/herramientas/render.js . "$n.html" "salida/$n.mp4" --workers 1 --audio
  echo "$h" > "salida/$n.hash"
done
