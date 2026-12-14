#!/bin/bash
# Imagen de revisión: onda estéreo de la mezcla + espectrograma + onda de cada stem (ffmpeg, 30 s a lo ancho).
cd "$(dirname "$0")/../salida"
W=2400
ffmpeg -v error -y -i audio_final.wav -filter_complex "showwavespic=s=${W}x360:split_channels=1:colors=#5b6cff|#ff5fb8:scale=lin" -frames:v 1 /tmp/bizzcut-tmp/b_w.png
ffmpeg -v error -y -i audio_final.wav -lavfi "showspectrumpic=s=${W}x420:legend=0:fscale=log:color=intensity:scale=log" -frames:v 1 /tmp/bizzcut-tmp/b_s.png
i=0; ins=""; for g in golpes fx ui musica; do ffmpeg -v error -y -i stems/$g.wav -filter_complex "aformat=channel_layouts=mono,showwavespic=s=${W}x110:colors=#333333:scale=lin,drawtext=text=$g:x=10:y=8:fontsize=22:fontcolor=red" -frames:v 1 /tmp/bizzcut-tmp/b_g$i.png; ins="$ins -i /tmp/bizzcut-tmp/b_g$i.png"; i=$((i+1)); done
# rejilla de segundos
ffmpeg -v error -y -f lavfi -i color=c=white:s=${W}x40 -vf "$(for s in $(seq 0 29); do x=$((s*W/30)); printf "drawtext=text=%s:x=%s:y=8:fontsize=22:fontcolor=black," $s $x; done | sed 's/,$//')" -frames:v 1 /tmp/bizzcut-tmp/b_r.png
ffmpeg -v error -y -i /tmp/bizzcut-tmp/b_r.png -i /tmp/bizzcut-tmp/b_w.png -i /tmp/bizzcut-tmp/b_s.png $ins -filter_complex "[0][1][2][3][4][5][6]vstack=inputs=7,drawgrid=w=$((W/30)):h=2000:color=gray@0.35" revision_audio.png
echo listo
