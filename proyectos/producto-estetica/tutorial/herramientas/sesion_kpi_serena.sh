#!/usr/bin/env bash
# Serena (serena2): su propia actividad reciente, distinta de la de Aura (la siembra comparte la forma): más citas de la IA,
# menos leads en la quincena y una cita más hoy. Recaptura Inicio y Agenda. down sin -v.
set -uo pipefail
P=/home/dikay/Documentos/bizzcut/proyectos/producto-estetica; M=$P/tutorial/marca; V=$P/tutorial/video
cd "$M"; grep -q '^COMPOSE_PROJECT_NAME=serena2' .env || cp -p .env.serena2 .env
COMPOSE_PROFILES=crm nice -n 10 docker compose up -d 2>&1 | tail -1
for i in $(seq 1 120); do curl -sf http://localhost:4000/api/salud >/dev/null && curl -sf http://localhost:3000 >/dev/null && break; sleep 2; done
docker compose restart web >/dev/null 2>&1; sleep 6; echo "arriba ($i)"
docker compose exec -T postgres sh -c 'psql -U "$POSTGRES_USER" -d crm -v ON_ERROR_STOP=1' <<'SQL'
-- ajuste 4: el profesional desactivado de la plantilla pasa a ser una exempleada del spa (sin «de ejemplo» a la vista)
SELECT id, nombre_visible, activo FROM profesionales WHERE nombre_visible ILIKE '%ejemplo%';
UPDATE profesionales SET nombre_visible = 'Natalia Vélez · Esteticista' WHERE nombre_visible ILIKE '%ejemplo%';
SQL
node "$P/tutorial/herramientas/capturar.js" "$V/capturas/serena3" "/panel/agenda/horario-profesionales=horario"
docker compose down 2>&1 | tail -1
