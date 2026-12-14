#!/usr/bin/env bash
# ./fotos.sh 02_clonar 0.5,2,4 → salida/fotos/02_clonar/ (bajo el lock de la GPU; sobrescribe, no borra)
set -euo pipefail
cd "$(dirname "$0")"
python3 "escenas/$1.py" >/dev/null
[ -d "salida/fotos/$1" ] && mkdir -p /tmp/bizzcut-papelera && mv "salida/fotos/$1" "/tmp/bizzcut-papelera/fotos_$1_$(date +%s%N)"
mkdir -p "salida/fotos/$1"
nice -n 15 ionice -c3 flock /tmp/bizzcut-rend.lock node /home/dikay/Documentos/bizzcut/challenge/kit/herramientas/render.js . "$1.html" --fotos "$2" --carpeta "salida/fotos/$1"
