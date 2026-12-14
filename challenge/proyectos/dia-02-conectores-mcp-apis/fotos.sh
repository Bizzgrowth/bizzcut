#!/usr/bin/env bash
# Revisión rápida sin renderizar video: ./fotos.sh 02_vscode_terminal 0.5,2.5,4  → salida/fotos/02_vscode_terminal/hoja.jpg
set -euo pipefail
cd "$(dirname "$0")"
python3 build.py "$1" >/dev/null
rm -rf "salida/fotos/$1"   # sin fotos de corridas anteriores en la hoja
node /home/dikay/Documentos/bizzcut/challenge/kit/herramientas/render.js . "$1.html" --fotos "$2" --carpeta "salida/fotos/$1"
