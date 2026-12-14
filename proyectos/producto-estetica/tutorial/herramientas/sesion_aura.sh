#!/usr/bin/env bash
# Capturas de Aura con el diseño nuevo, bajo app.lock: levanta el CRM del clon (proyecto «estetica», volúmenes con los datos
# de Aura ya cargados), renombra lo «(ejemplo)», toma las capturas y hace docker compose down (sin -v).
set -uo pipefail
P=/home/dikay/Documentos/bizzcut/proyectos/producto-estetica; M=$P/tutorial/marca; C=$P/tutorial/video/capturas/aura
cd "$M"
export COMPOSE_PROFILES=crm
nice -n 10 docker compose up -d 2>&1 | tail -3
for i in $(seq 1 90); do curl -sf http://localhost:4000/api/salud >/dev/null && curl -sf http://localhost:3000 >/dev/null && break; sleep 2; done
echo "api y panel arriba ($i)"
node "$P/tutorial/marca_prep/renombrar-ejemplo.mjs"
ENTRAR=1 node "$P/tutorial/herramientas/capturar.js" "$C" "$@"
docker compose down 2>&1 | tail -2
