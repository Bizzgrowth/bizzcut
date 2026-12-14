#!/usr/bin/env bash
# Segunda sesión de Restrepo (la llama quien tiene app.lock): la prueba en el simulador de WhatsApp y las medidas
# de las pantallas que se animan. Los volúmenes ya tienen los datos; al final, docker compose down SIN -v.
set -uo pipefail
H="$(cd "$(dirname "$0")" && pwd)"; C="$H/../capturas/restrepo"
cd "$H/../marca"
N="nice -n 15 ionice -c3"
echo "== $(date +%T) subir"
$N docker compose up -d postgres redis api worker web redis-volatil chatwoot-postgres chatwoot-redis chatwoot chatwoot-sidekiq meta-simulador
for _ in $(seq 1 120); do curl -fsS http://127.0.0.1:4000/api/salud >/dev/null 2>&1 && break; sleep 3; done
for _ in $(seq 1 60); do curl -fsS http://127.0.0.1:4301/salud >/dev/null 2>&1 && break; sleep 3; done
for _ in $(seq 1 60); do curl -fsS http://127.0.0.1:3000/entrar >/dev/null 2>&1 && break; sleep 3; done
for _ in $(seq 1 60); do [ "$(curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:3010/)" != "000" ] && break; sleep 3; done
sleep 8
echo "== $(date +%T) completar datos"
FORZAR=1 COMPLETAR=1 $N node scripts/datos-restrepo.mjs
echo "== $(date +%T) simulador"
node "$H/capturar_simulador.js" "$C" || echo "FALLO simulador"
echo "== $(date +%T) medidas"
export FECHA_FALSA="2026-12-14T09:10:00-05:00"
if [ -f "$H/medidas_restrepo.txt" ]; then mapfile -t PASOS < <(grep -v '^#' "$H/medidas_restrepo.txt" | grep -v '^$'); node "$H/capturar.js" "$C" "${PASOS[@]}"; fi
echo "== $(date +%T) bajar (sin borrar volúmenes)"
docker compose down
echo "FIN $(date +%T)"
