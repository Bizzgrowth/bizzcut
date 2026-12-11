#!/usr/bin/env bash
# Crea la carpeta de un reel nuevo a partir de la plantilla.
#   ./nuevo_reel.sh clinica-sonrisa
set -euo pipefail
cd "$(dirname "$0")"
N="${1:?Uso: ./nuevo_reel.sh <nombre-del-reel>}"
D="proyectos/$N"
[[ -e "$D" ]] && { echo "Ya existe $D"; exit 1; }
cp -r proyectos/_plantilla "$D"
mkdir -p "$D/tomas" "$D/salida"
echo "Listo: $D"
echo "  1. Copia las tomas en crudo a $D/tomas/"
echo "  2. Sigue docs/01-flujo.md"
