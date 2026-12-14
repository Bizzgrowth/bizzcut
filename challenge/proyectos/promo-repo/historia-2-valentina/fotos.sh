#!/usr/bin/env bash
# Revisión rápida sin renderizar video: ./fotos.sh 02_vscode_terminal 0.5,2.5,4  → salida/fotos/02_vscode_terminal/hoja.jpg
set -euo pipefail
cd "$(dirname "$0")"
KIT="$(cd ../../../kit && pwd)"   # proyectos/dia-XX-slug → kit (Linux o Windows con Git Bash)
PY="$(command -v python3 >/dev/null && python3 -c "" 2>/dev/null && echo python3 || echo python)"; export PYTHONUTF8=1
"$PY" build.py "$1" >/dev/null
rm -rf "salida/fotos/$1"   # sin fotos de corridas anteriores en la hoja
node "$KIT/herramientas/render.js" . "$1.html" --fotos "$2" --carpeta "salida/fotos/$1"
