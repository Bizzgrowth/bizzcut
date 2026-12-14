#!/bin/sh
# Revisión rápida de una escena: ./fotos.sh t01_github 0.5,3,8 → salida/fotos/t01_github/hoja.jpg
# (la revisión anterior se aparta a la papelera: nunca se borra nada)
cd "$(dirname "$0")"
P=/tmp/bizzcut-papelera/fotos
mkdir -p $P
[ -d salida/fotos/$1 ] && mv salida/fotos/$1 $P/$1_$(date +%s%N)
mkdir -p salida/fotos/$1
flock /tmp/bizzcut-rend.lock nice -n 15 ionice -c3 node /home/dikay/Documentos/bizzcut/challenge/kit/herramientas/render.js . $1.html --fotos $2 --carpeta salida/fotos/$1 2>&1 | tail -1
