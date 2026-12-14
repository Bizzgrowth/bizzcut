#!/bin/sh
# Render de escenas: ./render.sh t01_github t02_clonar … → salida/escenas/<escena>.mp4 (H.264 nivel 4.0, BT.709, GPU por Vulkan)
cd "$(dirname "$0")"
mkdir -p salida/escenas /tmp/bizzcut-papelera/escenas
for e in "$@"; do
  [ -f salida/escenas/$e.mp4 ] && mv salida/escenas/$e.mp4 /tmp/bizzcut-papelera/escenas/${e}_$(date +%s).mp4
  python3 escenas/$e.py > /dev/null || exit 1
  flock /tmp/bizzcut-rend.lock nice -n 15 ionice -c3 node /home/dikay/Documentos/bizzcut/challenge/kit/herramientas/render.js . $e.html salida/escenas/$e.mp4 --workers 1 2>&1 | tail -2
done
