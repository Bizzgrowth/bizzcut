#!/usr/bin/env bash
# Pieza 9:16 → <salida>/<nombre>.png (2160×3840) y <nombre>.jpg (1080×1920).
#   ./render.sh ejemplos/f1.html salida/
# Objeto solo, con fondo transparente (plantilla ejemplos/solo1.html; #sombra agrega la sombra al piso):
#   ./render.sh --solo ejemplos/solo1.html salida/ [sombra]
set -euo pipefail
cd "$(dirname "$0")"
if [ "$1" = "--solo" ]; then
  f=$(realpath "$2"); out=$(realpath -m "$3"); mkdir -p "$out"; n=$(basename "$f" .html)${4:+_$4}
  google-chrome --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=3 --window-size=1500,1500 \
    --default-background-color=00000000 --virtual-time-budget=3000 --allow-file-access-from-files \
    --screenshot="$out/$n.png" "file://$f#${4:-}" 2>/dev/null
  python3 -c "
from PIL import Image
im=Image.open('$out/$n.png').convert('RGBA'); bb=im.split()[3].point(lambda v:255 if v>2 else 0).getbbox()
im.crop((max(bb[0]-40,0),max(bb[1]-40,0),min(bb[2]+40,im.width),min(bb[3]+40,im.height))).save('$out/$n.png'); print('$out/$n.png')"
  exit 0
fi
f=$(realpath "$1"); out=$(realpath -m "$2"); mkdir -p "$out"; n=$(basename "$f" .html)
google-chrome --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=2 --window-size=1080,1920 \
  --virtual-time-budget=3000 --allow-file-access-from-files --screenshot="$out/$n.png" "file://$f" 2>/dev/null
python3 -c "
from PIL import Image
im=Image.open('$out/$n.png').convert('RGB'); im.resize((1080,1920),Image.LANCZOS).save('$out/$n.jpg',quality=93); print('$out/$n.jpg')"
