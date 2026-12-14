#!/usr/bin/env bash
# Levanta la pila local SOLO con lo necesario para capturar (sin Evolution ni LiteLLM), bajo app.lock (lo toma quien llama).
set -euo pipefail
cd "$(dirname "$0")/../repo"
N="nice -n 15 ionice -c3"
$N docker compose up -d postgres redis api worker web redis-volatil chatwoot-postgres chatwoot-redis chatwoot-preparar chatwoot chatwoot-sidekiq
api="http://127.0.0.1:$(grep ^API_PUERTO= .env | cut -d= -f2)/api/salud"
for _ in $(seq 1 120); do curl -fsS "$api" >/dev/null 2>&1 && break; sleep 3; done
curl -fsS "$api" >/dev/null && echo "API lista"
$N bash ./ops/chatwoot/configurar.sh --sin-reiniciar
$N docker compose up -d --force-recreate api worker
for _ in $(seq 1 120); do curl -fsS "$api" >/dev/null 2>&1 && break; sleep 3; done
$N docker compose restart web
echo "pila lista"
