#!/usr/bin/env bash
# Hoja de 1 foto por segundo del MP4 final: salida/hoja_1fps.jpg (completa) + partes de 50 s para revisar.
set -euo pipefail
cd "$(dirname "$0")/.."
D=video/salida/hoja1; rm -rf "$D"; mkdir -p "$D"
ffmpeg -v error -i salida/bizzgrowth_estetica.mp4 -vf "fps=1,scale=320:-1,drawtext=text='%{eif\:t*1+0.5\:d}':x=6:y=6:fontsize=22:fontcolor=white:box=1:boxcolor=black@0.6" -start_number 0 "$D/%03d.jpg" 2>/dev/null || \
ffmpeg -v error -i salida/bizzgrowth_estetica.mp4 -vf "fps=1,scale=320:-1" -start_number 0 "$D/%03d.jpg"
N=$(ls "$D" | wc -l); F=$(( (N + 9) / 10 ))
ffmpeg -v error -y -start_number 0 -i "$D/%03d.jpg" -vf "tile=10x${F}:padding=3:color=0x333333" -frames:v 1 -q:v 3 salida/hoja_1fps.jpg
for p in 0 1 2; do
  ffmpeg -v error -y -start_number $((p * 50)) -i "$D/%03d.jpg" -vf "tile=10x5:padding=3:color=0x333333" -frames:v 1 -q:v 3 "$D/parte$p.jpg" || true
done
echo "$N fotos → salida/hoja_1fps.jpg"
