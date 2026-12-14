#!/usr/bin/env bash
# Sesión de la pila de Restrepo Contadores (copia local tutorial/marca). La llama quien tiene app.lock:
#   flock app.lock bash sesion_restrepo.sh <fase>   fases: instalar (primera vez) · capturas · todo
set -uo pipefail
H="$(cd "$(dirname "$0")" && pwd)"; M="$H/../marca"; R="$H/../registro"; mkdir -p "$R"
cd "$M"
N="nice -n 15 ionice -c3"
fase="${1:-todo}"
api="http://127.0.0.1:$(grep ^API_PUERTO= .env | cut -d= -f2)/api/salud"
esperar_api() { for _ in $(seq 1 150); do curl -fsS "$api" >/dev/null 2>&1 && return 0; sleep 3; done; return 1; }
echo "== $(date +%T) subir pila"
$N docker compose up -d postgres redis api worker web redis-volatil chatwoot-postgres chatwoot-redis chatwoot-preparar chatwoot chatwoot-sidekiq meta-simulador
esperar_api && echo "API lista" || echo "API NO RESPONDE"
if [ "$fase" = instalar ] || [ "$fase" = todo ]; then
  echo "== $(date +%T) chatwoot"
  for _ in $(seq 1 100); do docker compose ps chatwoot-preparar --format '{{.State}}' | grep -q exited && break; sleep 6; done
  for _ in $(seq 1 100); do curl -fsS "http://127.0.0.1:$(grep ^CHATWOOT_PUERTO= .env | cut -d= -f2)/auth/sign_in" -o /dev/null 2>&1 && break; sleep 5; done
  $N bash ./ops/chatwoot/configurar.sh --sin-reiniciar
  $N bash ./ops/simulador/crear-bandeja.sh && $N bash ./ops/chatwoot/configurar.sh --sin-reiniciar --bandeja "WhatsApp simulado"
  $N docker compose up -d --force-recreate api worker
  esperar_api; $N docker compose restart web
  echo "== $(date +%T) datos"
  node scripts/datos-restrepo.mjs; node scripts/ia-restrepo.mjs; node scripts/sincronizar-ia.mjs
fi
if [ "$fase" = capturas ] || [ "$fase" = todo ]; then
  echo "== $(date +%T) capturas"
  bash "$H/capturas_restrepo.sh"
fi
echo "== $(date +%T) bajar pila (sin borrar volúmenes)"
docker compose down
echo "FIN $(date +%T)"
