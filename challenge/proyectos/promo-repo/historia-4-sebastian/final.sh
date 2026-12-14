#!/usr/bin/env bash
# Une las escenas (salida/NN_*.mp4) con la voz y los efectos → salida/final.mp4; ENTREGAR=1 además copia a ~/Vídeos/Promo_Las_notas_de_voz_de_Sebastian.mp4
# H.264 High 4.0, yuv420p, BT.709 completo, +faststart, AAC 48 kHz. Nunca sobrescribe lo que ya está en ~/Vídeos (usa _v2, _v3…).
set -euo pipefail
cd "$(dirname "$0")"
python3 mezcla.py
TOTAL=$(python3 -c "import sys; sys.path.insert(0,'escenas'); from comun import TOTAL; print(f'{TOTAL:.4f}')")
ls salida/[01][0-9]_*.mp4 | grep -v vertical | grep -v con_audio | sed "s/^/file '/; s/$/'/; s#file '#file '$PWD/#" > salida/lista.txt
cat salida/lista.txt
ffmpeg -v error -y -f concat -safe 0 -i salida/lista.txt -i voz.wav -i sfx.wav \
  -filter_complex "[0:v]setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv[v];[1:a][2:a]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.89:level=false,aresample=48000[a]" \
  -map "[v]" -map "[a]" -c:v libx264 -profile:v high -level:v 4.0 -preset medium -crf 16 -pix_fmt yuv420p -g 60 -bf 2 -refs 3 \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv \
  -c:a aac -b:a 192k -ar 48000 -ac 2 -t "$TOTAL" -movflags +faststart salida/final.mp4
echo "→ salida/final.mp4"
if [ "${ENTREGAR:-}" = 1 ]; then   # copia a ~/Vídeos sin sobrescribir nunca
  DEST="$HOME/Vídeos/Promo_Las_notas_de_voz_de_Sebastian.mp4"; k=2
  while [ -e "$DEST" ]; do DEST="$HOME/Vídeos/Promo_Las_notas_de_voz_de_Sebastian_v$k.mp4"; k=$((k + 1)); done
  cp -n salida/final.mp4 "$DEST" && echo "→ $DEST"
fi
