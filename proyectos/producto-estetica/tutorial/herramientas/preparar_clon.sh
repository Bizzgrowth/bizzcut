#!/usr/bin/env bash
# Copia local de trabajo para el tutorial (no toca repo/ ni GitHub): clona repo/ en tutorial/marca, aplica el diff del
# árbol de trabajo de rediseno-dayanne (más los archivos nuevos) y deja ese estado en el índice (git add -A, sin commit),
# para que `git diff` muestre solo lo que se cambia para Serena Spa.
set -euo pipefail
P=/home/dikay/Documentos/bizzcut/proyectos/producto-estetica
SRC=$P/repo; DST=$P/tutorial/marca
[ -e "$DST" ] && { echo "ya existe $DST"; exit 1; }
git clone -q --no-hardlinks "$SRC" "$DST"
git -C "$DST" remote remove origin   # sin remoto: nada se puede empujar
git -C "$DST" checkout -q -b tutorial-serena "$(git -C "$SRC" rev-parse rediseno-dayanne)"
git -C "$SRC" diff HEAD --binary > /tmp/bizzcut-tmp/rediseno.patch
git -C "$DST" apply --whitespace=nowarn /tmp/bizzcut-tmp/rediseno.patch
( cd "$SRC" && git ls-files --others --exclude-standard -z ) | ( cd "$SRC" && xargs -0 -r cp --parents -t "$DST" )
cp "$SRC/.env" "$DST/.env"; chmod 600 "$DST/.env"
[ -f "$SRC/docker-compose.override.yml" ] && cp "$SRC/docker-compose.override.yml" "$DST/"
git -C "$DST" add -A
echo "listo: $DST ($(git -C "$DST" diff --cached --stat | tail -1))"
