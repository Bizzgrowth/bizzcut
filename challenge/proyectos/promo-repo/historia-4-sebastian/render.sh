#!/usr/bin/env bash
# Renderiza cada escena a su propio MP4 en ./salida/ con el renderizador seguro (GPU por Vulkan). No toca Dia_XX.
# Uso: ./render.sh                     → todas las escenas
#      ./render.sh 03_safari           → solo esa escena
#      PORTADA="01_titulo 3.5" ./render.sh   → además guarda salida/Dia___NUM___Promo.png de esa escena y segundo
#      AUDIO=1 ./render.sh             → además salida/NN_nombre_con_audio.mp4 + _sfx.wav (efectos sincronizados)
#      VERTICAL=1 ./render.sh          → además salida/NN_nombre.vertical.mp4 (sin los zooms de la escena) + .foco.json, para reels con kit/editor
set -euo pipefail
cd "$(dirname "$0")"
KIT="$(cd ../../../kit && pwd)"   # proyectos/dia-XX-slug → kit (Linux o Windows con Git Bash)
PY="$(command -v python3 >/dev/null && python3 -c "" 2>/dev/null && echo python3 || echo python)"; export PYTHONUTF8=1
R="$KIT/herramientas/render.js"
"$PY" build.py "$@"
mkdir -p salida
# la escena "promo" solo sirve para la portada (PORTADA="promo 0.5"): no se renderiza como video
for n in ${@:-$(ls escenas/*.py | xargs -n1 basename | sed 's/\.py$//' | grep -v '^promo$' | grep -v '^comun$' | grep -v '^orbita$')}; do
  node "$R" . "$n.html" "salida/$n.mp4" --workers "${WORKERS:-1}" ${AUDIO:+--audio}
  if [ -n "${VERTICAL:-}" ]; then node "$R" . "$n.html" "salida/$n.vertical.mp4" --workers "${WORKERS:-1}" --sin-camara; fi
done
if [ -n "${PORTADA:-}" ]; then
  set -- $PORTADA
  "$PY" build.py "$1"
  node "$R" . "$1.html" --fotos "$2" --carpeta salida/.portada >/dev/null && cp salida/.portada/f001_*.png "salida/Dia___NUM___Promo.png" && rm -rf salida/.portada
  echo "portada → salida/Dia___NUM___Promo.png"
fi
