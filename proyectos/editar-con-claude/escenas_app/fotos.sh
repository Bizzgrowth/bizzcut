#!/bin/bash
# fotos.sh <composicion.html> <carpeta> <tiempos separados por coma>  → PNG a resolución completa + hoja.jpg
cd "$(dirname "$0")"
flock /tmp/bizzcut-rend.lock node /home/dikay/Documentos/bizzcut/challenge/kit/herramientas/render.js . "$1" --fotos "$3" --carpeta "$2" | tail -1
n=$(ls "$2"/f0*.png | wc -l); c=$(( n < 6 ? n : 6 )); r=$(( (n + c - 1) / c ))
ffmpeg -v error -y -pattern_type glob -i "$2/f0*.png" -vf "scale=360:640,tile=${c}x${r}:padding=6:color=0x222222" -frames:v 1 "$2/hoja2.jpg"
