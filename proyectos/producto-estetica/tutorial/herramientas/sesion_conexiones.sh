#!/usr/bin/env bash
# Conexiones de Serena con la plataforma completa arriba (Chatwoot y Evolution responden: sin «Falla»). down sin -v.
set -uo pipefail
P=/home/dikay/Documentos/bizzcut/proyectos/producto-estetica; M=$P/tutorial/marca; V=$P/tutorial/video
cd "$M"; grep -q '^COMPOSE_PROJECT_NAME=serena2' .env || cp -p .env.serena2 .env
COMPOSE_PROFILES=completo nice -n 10 docker compose up -d 2>&1 | tail -1
for i in $(seq 1 150); do curl -sf http://localhost:4000/api/salud >/dev/null && curl -sf http://localhost:3000 >/dev/null && curl -sf -o /dev/null http://localhost:3010 && break; sleep 2; done
docker compose restart web >/dev/null 2>&1; sleep 25; echo "arriba ($i)"
node "$P/tutorial/herramientas/capturar.js" "$V/capturas/serena3" "/panel/conexiones" "espera:4000" "foto=conexiones" "alto:1300=conexiones_alto"
COMPOSE_PROFILES=completo docker compose down 2>&1 | tail -1
