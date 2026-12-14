#!/bin/bash
# cand.sh salida.jpg "D t x0" ...   -> 3 cuadros (inicio, medio, fin de 2,2 s) por candidato
R=/home/dikay/Documentos/bizzcut/challenge
declare -A S=([D1]="Dia_01/Camera Recording - Oct 30, 2026 (1).mp4" [D2]="Dia_02/Camera Recording - Oct 28, 2026.mp4" [D3]="Dia_03/Camera Recording - Oct 30, 2026 (2).mp4" [D4]="Dia_03/Camera Recording - Oct 30, 2026 (3).mp4" [D5]="Dia_04/Camera Recording - Oct 31, 2026.mp4" [D6]="Dia_05/Camera Recording - Oct 31, 2026 (1).mp4")
out=$1; shift; L=${L:-2.2}; rm -f cand/c_*.jpg; k=0
for c in "$@"; do set -- $c; for f in 0 0.5 1; do k=$((k+1)); t=$(python3 -c "print($2+$L*$f)")
  nice -n 15 ffmpeg -v error -y -ss $t -i "$R/${S[$1]}" -frames:v 1 -vf "crop=608:1080:$3:0,scale=216:384,drawtext=text='$1 $t':fontcolor=yellow:fontsize=18:box=1:boxcolor=black" cand/c_$(printf %03d $k).jpg; done; done
ffmpeg -v error -y -pattern_type glob -i 'cand/c_*.jpg' -vf "tile=9x$(( (k+8)/9 )):padding=4" -frames:v 1 $out
