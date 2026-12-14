#!/usr/bin/env bash
# ./render.sh [escena ...] → salida/<escena>.mp4 + salida/<escena>_sfx.wav, un proceso, bajo el lock de la GPU.
# Salta las escenas cuyo HTML y capturas no cambiaron desde el último render (salida/<escena>.hash).
set -euo pipefail
cd "$(dirname "$0")"
python3 build.py "$@" >/dev/null
for n in ${@:-$(ls escenas/[0-9]*.py | xargs -n1 basename | sed 's/\.py$//')}; do
  h=$( { cat "$n.html"; find -L capturas assets -type f -print0 | sort -z | xargs -0 cat; } | sha1sum | cut -c1-16)
  if [ -f "salida/$n.mp4" ] && [ "$(cat "salida/$n.hash" 2>/dev/null)" = "$h" ]; then echo "= $n (sin cambios)"; continue; fi
  echo "> $n"
  nice -n 15 ionice -c3 flock /tmp/bizzcut-rend.lock node /home/dikay/Documentos/bizzcut/challenge/kit/herramientas/render.js . "$n.html" "salida/$n.mp4" --workers 1
  echo "$h" > "salida/$n.hash"
done
