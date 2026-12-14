#!/usr/bin/env bash
# Copia los videos aprobados de ./salida/ a la carpeta de entrega del día. NUNCA sobrescribe sin --forzar:
# lo que ya está en Dia_XX/ puede haber sido enviado a Dayanne.
set -euo pipefail
cd "$(dirname "$0")"
DEST=/home/dikay/Documentos/bizzcut/challenge/Dia_02
mkdir -p "$DEST"
for f in salida/*.mp4 salida/*.png; do
  [ -e "$f" ] || continue
  d="$DEST/$(basename "$f")"
  if [ -e "$d" ] && [ "${1:-}" != "--forzar" ]; then echo "existe, no se toca: $d"; continue; fi
  cp "$f" "$d" && echo "entregado: $d"
done
