#!/usr/bin/env bash
# Capturas del panel ORIGINAL (Vega & Andrade, repo/ del promo) para el tutorial. La llama quien tiene app.lock.
set -uo pipefail
H="$(cd "$(dirname "$0")" && pwd)"; RP="$H/../../repo"; C="$H/../capturas/vega"
cd "$RP"
N="nice -n 15 ionice -c3"
echo "== $(date +%T) subir pila Vega (solo CRM)"
$N docker compose up -d postgres redis api worker web
api="http://127.0.0.1:$(grep ^API_PUERTO= .env | cut -d= -f2)/api/salud"
for _ in $(seq 1 120); do curl -fsS "$api" >/dev/null 2>&1 && break; sleep 3; done
for _ in $(seq 1 40); do curl -fsS http://127.0.0.1:3000/entrar >/dev/null 2>&1 && break; sleep 3; done
sleep 5
export ENV_FILE="$RP/.env" FECHA_FALSA="2026-12-14T09:06:00-05:00"
SIN_LOGIN=1 node "$H/capturar.js" "$C"
node "$H/capturar.js" "$C" \
  "/panel=inicio" \
  "/panel/pipeline-asesoras=expedientes" "alto:1100=expedientes_alto" \
  "/panel/agenda=agenda" \
  "/panel/pagos=pagos" \
  "/panel/ia/comportamiento=ia_comportamiento"
echo "== $(date +%T) bajar pila Vega (sin borrar volúmenes)"
docker compose down
echo "FIN $(date +%T)"
