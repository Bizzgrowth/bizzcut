#!/bin/bash
# render.sh nombre [nombre…] → ../render/<nombre>.png (2160×3840), <nombre>_ig.jpg (1080×1920) y prev_<nombre>.jpg
# El estilo y su render general están en kit/estilos/objeto-3d/ (ver docs/estilos/objeto-3d.md).
cd "$(dirname "$0")"; mkdir -p ../render
for n in "$@"; do
google-chrome --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=2 --window-size=1080,1920 --virtual-time-budget=3000 --allow-file-access-from-files --screenshot=../render/$n.png file://$PWD/$n.html 2>/dev/null
python3 -c "
from PIL import Image
im=Image.open('../render/$n.png').convert('RGB'); print(im.size)
im.resize((1080,1920),Image.LANCZOS).save('../render/${n}_ig.jpg',quality=93)
im.resize((540,960),Image.LANCZOS).save('../render/prev_$n.jpg',quality=90)"
done
