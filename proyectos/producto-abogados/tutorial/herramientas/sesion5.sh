#!/usr/bin/env bash
# Quinta sesión corta: Inicio, Servicios en Activos, textos de Clara y Conexiones, con la web reconstruida.
set -uo pipefail
H="$(cd "$(dirname "$0")" && pwd)"; C="$H/../capturas/restrepo5"; mkdir -p "$C"
cd "$H/../marca"
N="nice -n 15 ionice -c3"
echo "== $(date +%T) subir"
$N docker compose up -d postgres redis redis-volatil api worker web
for _ in $(seq 1 120); do curl -fsS http://127.0.0.1:4000/api/salud >/dev/null 2>&1 && break; sleep 3; done
for _ in $(seq 1 60); do curl -fsS http://127.0.0.1:3000/entrar >/dev/null 2>&1 && break; sleep 3; done
sleep 6
echo "== $(date +%T) ia"
nice -n 15 ionice -c3 node scripts/ia-restrepo.mjs
echo "== $(date +%T) fotos"
export FECHA_FALSA="2026-12-14T09:10:00-05:00"
mapfile -t PASOS < <(grep -v '^#' "$H/pasos_sesion5.txt" | grep -v '^$'); node "$H/capturar.js" "$C" "${PASOS[@]}"
echo "== $(date +%T) bajar (sin borrar volúmenes)"
docker compose down
echo "FIN $(date +%T)"
