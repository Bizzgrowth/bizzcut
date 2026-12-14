#!/usr/bin/env bash
# Montaje final: une las escenas (sin recodificar), voz normalizada (-16 LUFS, -1,5 dBTP) + efectos → AAC 48 kHz.
# Salida: salida/promo_final.mp4 y las pistas sueltas voz.wav y sfx.wav en la carpeta del proyecto.
set -euo pipefail
cd "$(dirname "$0")"
ESC="01_gancho 02_persona 03_palabras 04_montaje 05_cierre 06_tarjeta"
: > salida/lista.txt; for e in $ESC; do echo "file '$PWD/salida/$e.mp4'" >> salida/lista.txt; done
ffmpeg -v error -y -f concat -safe 0 -i salida/lista.txt -c copy salida/video_unido.mp4
# voz limpia y normalizada (dos pasadas de loudnorm)
F="highpass=f=70,lowpass=f=15000,afftdn=nf=-50"
J=$(ffmpeg -hide_banner -i voz/voz_bruta.wav -af "$F,loudnorm=I=-16:TP=-1.5:LRA=9:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
g() { echo "$J" | python3 -c "import json,sys; print(json.load(sys.stdin)['$1'])"; }
ffmpeg -v error -y -i voz/voz_bruta.wav -af "$F,loudnorm=I=-16:TP=-1.5:LRA=9:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,aresample=48000" -ar 48000 -ac 2 -c:a pcm_s24le voz.wav
cp sonido/sfx.wav sfx.wav
DV=$(ffprobe -v error -show_entries format=duration -of csv=p=0 salida/video_unido.mp4)
ffmpeg -v error -y -i salida/video_unido.mp4 -i voz.wav -i sfx.wav \
  -filter_complex "[1:a][2:a]amix=inputs=2:normalize=0:duration=longest,alimiter=limit=0.84:level=false,atrim=0:$DV,apad=whole_dur=$DV[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest salida/promo_final.mp4
ffprobe -v error -select_streams v:0 -show_entries stream=codec_name,profile,level,pix_fmt,width,height,r_frame_rate,color_primaries,color_transfer,color_space,color_range -of default=nw=1 salida/promo_final.mp4
ffprobe -v error -select_streams a:0 -show_entries stream=codec_name,sample_rate,channels -of default=nw=1 salida/promo_final.mp4
ffprobe -v error -show_entries format=duration -of default=nw=1 salida/promo_final.mp4
