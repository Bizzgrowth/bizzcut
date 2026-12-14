#!/usr/bin/env bash
# ./fotos.sh 02_subida 0.5,2,4 → salida/fotos/02_subida/ (bajo el lock de la GPU)
set -euo pipefail
cd "$(dirname "$0")"
python3 build.py "$1" >/dev/null
rm -rf "salida/fotos/$1"
nice -n 15 ionice -c3 flock /tmp/bizzcut-rend.lock node /home/dikay/Documentos/bizzcut/challenge/kit/herramientas/render.js . "$1.html" --fotos "$2" --carpeta "salida/fotos/$1"
