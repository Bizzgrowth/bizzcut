#!/usr/bin/env bash
# Arranca el Estudio (si no está corriendo) y lo abre en el navegador.
cd "$(dirname "$0")"
URL=http://127.0.0.1:4800
if ! curl -s -o /dev/null "$URL/api/proyectos"; then
  nohup node servidor.js > /tmp/estudio.log 2>&1 &
  for _ in $(seq 20); do curl -s -o /dev/null "$URL/api/proyectos" && break; sleep 0.3; done
fi
echo "Estudio → $URL"
xdg-open "$URL" >/dev/null 2>&1 &
