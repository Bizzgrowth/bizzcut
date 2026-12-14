#!/usr/bin/env bash
# Crea el proyecto de videos de un día desde la plantilla del kit.
# Uso: ./nuevo_dia.sh 02 conectores-mcp-apis "Conectores, MCP y APIs"
set -euo pipefail
NUM="$1"; SLUG="$2"; TITULO="$3"
KIT=/home/dikay/Documentos/bizzcut/challenge/kit
DIR=/home/dikay/Documentos/bizzcut/challenge/proyectos/dia-$NUM-$SLUG
[ -e "$DIR" ] && { echo "ya existe: $DIR"; exit 1; }
mkdir -p "$DIR"
cp -r "$KIT/plantilla_dia/." "$DIR/"
cp -r "$KIT/recursos/fonts" "$KIT/recursos/assets" "$KIT/recursos/capturas" "$DIR/"
rm -f "$DIR"/fonts/menlo*.ttf   # fuentes que el kit ya no usa (la monoespaciada es JetBrains Mono)
sed -i "s/__NUM__/$NUM/g; s/__TITULO__/$TITULO/g" "$DIR"/escenas/*.py "$DIR/render.sh" "$DIR/entregar.sh"
echo "listo: $DIR"
echo "  1) una escena = escenas/NN_nombre.py + .js   2) ./fotos.sh NN_nombre 1,3   3) ./render.sh   4) ./entregar.sh"
