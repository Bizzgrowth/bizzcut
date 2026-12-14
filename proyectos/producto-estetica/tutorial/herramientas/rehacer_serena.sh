#!/usr/bin/env bash
# Serena otra vez sobre una base NUEVA (proyecto «serena2», volúmenes nuevos; los de «serena» quedan, nada se borra), con los
# colores de profesional válidos. Corre mientras sesion_completa.sh mantiene app.lock (espera de serena_soltar).
set -uo pipefail
P=/home/dikay/Documentos/bizzcut/proyectos/producto-estetica; M=$P/tutorial/marca; S=/tmp/bizzcut-tmp; mkdir -p $S
[ -e "$S/serena_arriba" ] || { echo "sesion_completa no está esperando: no hay lock"; exit 1; }
cd "$M"
docker compose down 2>&1 | tail -1
mv .env ".env.serena1"; cp .env.example .env; chmod 600 .env
sed -i 's/^VERSION=.*/VERSION=serena/' .env; printf '\nCOMPOSE_PROJECT_NAME=serena2\n' >> .env
MANTENER=1 "$P/tutorial/herramientas/sesion_serena.sh" "$@"
"$P/tutorial/herramientas/sesion_serena2.sh"
echo "== rehacer listo $(date +%T)"
