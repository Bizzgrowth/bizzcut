#!/usr/bin/env bash
# Vuelve un momento a la marca original (git stash), captura las vistas altas de "antes" y restaura la marca Faro.
set -e
cd "$(dirname "$0")/repo"
git stash
docker compose up -d --build web > ../registro/rebuild_antes.log 2>&1
cd ..
ALTO=1500 node capturar.js capturas/antes_alto 2 "/panel/leads?vista=temperatura=03_pipeline_alto" /panel/leads=03b_leads_alto
cd repo && git stash pop
docker compose up -d --build web > ../registro/rebuild_despues.log 2>&1
cd .. && ALTO=1500 node capturar.js capturas/despues_alto 2 /panel=02_inicio_alto
echo FIN
