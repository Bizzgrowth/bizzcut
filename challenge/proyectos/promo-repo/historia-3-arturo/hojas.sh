#!/usr/bin/env bash
# Hojas de revisión POR NÚMERO DE FOTOGRAMA (sin reproductor):
#   salida/hoja_final.jpg  → 1 fotograma cada 90 (3 s) del final
#   salida/hojas/NN_*.jpg  → 12 fotogramas repartidos en cada escena
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p salida/hojas
N=$(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 salida/final.mp4)
ffmpeg -v error -y -i salida/final.mp4 -vf "select='not(mod(n\,90))',scale=270:480,tile=7x4:padding=4:color=black" -frames:v 1 -vsync vfr salida/hoja_final.jpg
for f in salida/0[1-9]_*.mp4; do
  b=$(basename "$f" .mp4); n=$(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 "$f")
  paso=$(( (n + 11) / 12 ))
  ffmpeg -v error -y -i "$f" -vf "select='not(mod(n\,$paso))',scale=270:480,tile=6x2:padding=4:color=black" -frames:v 1 -vsync vfr "salida/hojas/$b.jpg"
  echo "$b: $n fotogramas, uno cada $paso"
done
echo "final: $N fotogramas"
