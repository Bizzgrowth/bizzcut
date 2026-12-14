#!/usr/bin/env bash
# Serena Spa sobre una base nueva, bajo app.lock: proyecto de compose «serena» (volúmenes propios), instalación completa,
# datos de Serena (carta, equipo, horario, semana), su asistente, capturas del panel y de Chatwoot, y docker compose down
# (sin -v). Las contraseñas quedan en .env y en los registros, nunca en pantalla.
set -uo pipefail
P=/home/dikay/Documentos/bizzcut/proyectos/producto-estetica; M=$P/tutorial/marca; C=$P/tutorial/video/capturas/serena; R=$P/tutorial/video/salida
cd "$M"
if ! grep -q '^COMPOSE_PROJECT_NAME=serena' .env 2>/dev/null; then
  [ -f .env ] && mv .env .env.aura
  cp .env.example .env; chmod 600 .env
  sed -i 's/^VERSION=.*/VERSION=serena/' .env; printf '\nCOMPOSE_PROJECT_NAME=serena\n' >> .env
fi
nice -n 10 ./instalar.sh --completo --subred 10.84.0.0/24 > "$R/serena_instalar.log" 2>&1; echo "instalar: $?"
grep -E '^\[|^==>|marcha|Panel:|Chatwoot:' "$R/serena_instalar.log" | grep -vi 'contrase' | head -30
docker compose restart web > /dev/null 2>&1; sleep 5   # el nginx del panel guarda la IP vieja de la api recreada (502)
node scripts/datos-serena.mjs > "$R/serena_datos.log" 2>&1; echo "datos: $?"; tail -4 "$R/serena_datos.log"
node scripts/ia-serena.mjs > "$R/serena_ia.log" 2>&1; echo "ia: $?"; tail -3 "$R/serena_ia.log"
node "$P/tutorial/marca_prep/renombrar-ejemplo.mjs"
[ -n "${SOLO_DATOS:-}" ] || {
  ENTRAR=1 node "$P/tutorial/herramientas/capturar.js" "$C" "$@"
}
[ -n "${MANTENER:-}" ] || docker compose down 2>&1 | tail -2
