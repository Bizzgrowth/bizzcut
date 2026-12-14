#!/bin/bash
# fotos de las escenas de app para el storyboard: sb_app.sh <html> <nombre> <desfase> t1,t2,...  (tiempos del reel)
set -e; cd "$(dirname "$0")/app"; H=$1; N=$2; D=$3; TS=$4
LOC=$(python3 -c "print(','.join(f'{round(float(t)*30)/30-$D:.4f}' for t in '$TS'.split(',')))")
rm -rf fotos/tmp_$N; mkdir -p fotos/sb
nice -n 15 ionice -c3 flock /tmp/bizzcut-rend.lock node /home/dikay/Documentos/bizzcut/challenge/kit/herramientas/render.js . $H --fotos $LOC --carpeta fotos/tmp_$N > /dev/null
i=0; for t in ${TS//,/ }; do i=$((i+1)); f=$(ls fotos/tmp_$N/f$(printf %03d $i)_*.png); tt=$(python3 -c "print(f'{round(float($t)*30)/30:.3f}')"); mv "$f" fotos/sb/${N}_$tt.png; done
rm -rf fotos/tmp_$N; ls fotos/sb | grep ^$N
