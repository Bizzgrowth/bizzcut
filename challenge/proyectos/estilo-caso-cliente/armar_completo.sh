#!/usr/bin/env bash
# Arma la versión completa en el estilo "caso cliente violeta" y la comparación lado a lado con el original.
#   base sin subtítulos quemados (kit/montaje/borrar_textos.py) + escenas nuevas en su tiempo + capa de subtítulos (alfa)
#   + audio original normalizado con techo de -1,5 dBTP (el original llegaba a +1,6 dBFS).
# Uso: ./armar_completo.sh <original.mov> <carpeta con base_limpia.mp4, escena_*.mp4, capa_subs.mov> <salida_dir>
set -euo pipefail
ORIG="$1"; W="$2"; OUT="$3"; mkdir -p "$OUT"
V="-c:v libx264 -profile:v high -level:v 4.0 -preset medium -crf 17 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart"
ffmpeg -nostdin -v error -y \
  -i "$W/base_limpia.mp4" -i "$ORIG" \
  -i "$W/escena_bandeja.mp4" -i "$W/escena_voz.mp4" -i "$W/escena_resultado.mp4" -i "$W/capa_subs.mov" \
  -filter_complex "
    [0:v]fps=30,format=yuv420p[b];
    [2:v]tpad=stop_mode=clone:stop_duration=0.1,setpts=PTS+24.0/TB[e1];
    [3:v]tpad=start_mode=clone:start_duration=0.07:stop_mode=clone:stop_duration=0.2,setpts=PTS+43.33/TB[e2];
    [4:v]tpad=stop_mode=clone:stop_duration=0.2,setpts=PTS+67.2/TB[e3];
    color=white:s=1080x1920:r=30:d=0.24,format=rgba,fade=in:st=0:d=0.1:alpha=1,fade=out:st=0.12:d=0.12:alpha=1,setpts=PTS+54.0/TB[f1];
    color=white:s=1080x1920:r=30:d=0.24,format=rgba,fade=in:st=0:d=0.1:alpha=1,fade=out:st=0.12:d=0.12:alpha=1,setpts=PTS+76.0/TB[f2];
    [b][e1]overlay=eof_action=pass:enable='between(t,24.0,37.14)'[v1];
    [v1][e2]overlay=eof_action=pass:enable='between(t,43.33,54.13)'[v2];
    [v2][e3]overlay=eof_action=pass:enable='between(t,67.2,76.15)'[v3];
    [v3][f1]overlay=eof_action=pass:enable='between(t,54.0,54.24)'[v4];
    [v4][f2]overlay=eof_action=pass:enable='between(t,76.0,76.24)'[v5];
    [v5][5:v]overlay=format=auto:eof_action=pass[v];
    [1:a]aresample=48000,loudnorm=I=-14:TP=-1.5:LRA=11[a]" \
  -map "[v]" -map "[a]" -t 81.2 $V -c:a aac -b:a 192k "$OUT/caso_cliente_completo.mp4"
ffmpeg -nostdin -v error -y -i "$ORIG" -i "$OUT/caso_cliente_completo.mp4" \
  -filter_complex "[0:v]fps=30,scale=540:960[a];[1:v]scale=540:960[b];[a][b]hstack=2,setsar=1[v]" \
  -map "[v]" -map 1:a -t 81.2 $V -c:a aac -b:a 160k "$OUT/comparar_completo.mp4"
for f in "$OUT/caso_cliente_completo.mp4" "$OUT/comparar_completo.mp4"; do
  echo "$(basename "$f"): $(ffprobe -v error -show_entries stream=level,color_space -show_entries format=duration -of csv=p=0 "$f" | tr '\n' ' ')"
done
ffmpeg -nostdin -hide_banner -i "$OUT/caso_cliente_completo.mp4" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)" | tail -2
