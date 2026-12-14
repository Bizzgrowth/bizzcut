#!/usr/bin/env bash
# Sexta sesión corta (pila completa con Chatwoot, para que las líneas salgan conectadas): WhatsApp y conexiones.
# Los volúmenes ya tienen los datos; al final, docker compose down SIN -v.
set -uo pipefail
H="$(cd "$(dirname "$0")" && pwd)"; C="$H/../capturas/restrepo6"; mkdir -p "$C"
cd "$H/../marca"
N="nice -n 15 ionice -c3"
echo "== $(date +%T) subir"
$N docker compose up -d postgres redis api worker web redis-volatil chatwoot-postgres chatwoot-redis chatwoot chatwoot-sidekiq meta-simulador
for _ in $(seq 1 120); do curl -fsS http://127.0.0.1:4000/api/salud >/dev/null 2>&1 && break; sleep 3; done
for _ in $(seq 1 60); do curl -fsS http://127.0.0.1:4301/salud >/dev/null 2>&1 && break; sleep 3; done
for _ in $(seq 1 60); do curl -fsS http://127.0.0.1:3000/entrar >/dev/null 2>&1 && break; sleep 3; done
for _ in $(seq 1 100); do [ "$(curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:3010/api)" = "200" ] && break; sleep 3; done
sleep 25
echo "== $(date +%T) fotos"
export FECHA_FALSA="2026-12-14T09:10:00-05:00"
mapfile -t PASOS < <(grep -v '^#' "$H/pasos_sesion6.txt" | grep -v '^$'); node "$H/capturar.js" "$C" "${PASOS[@]}"
echo "== $(date +%T) bajar (sin borrar volúmenes)"
docker compose down
echo "FIN $(date +%T)"
