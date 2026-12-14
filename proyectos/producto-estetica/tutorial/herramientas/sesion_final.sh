#!/usr/bin/env bash
# Capturas definitivas a 1440x900 CSS (2x), como el rediseño aprobado, en UNA toma de app.lock: Aura (proyecto «estetica») y
# Serena Spa (proyecto «serena2», su base nueva). En Serena la dueña entra con su correo de marca. down sin -v; nada se borra.
set -uo pipefail
P=/home/dikay/Documentos/bizzcut/proyectos/producto-estetica; M=$P/tutorial/marca; V=$P/tutorial/video; H=$P/tutorial/herramientas
cd "$M"
echo "== lock $(date +%T)"
[ -f .env.serena2 ] || cp -p .env .env.serena2
arriba() { COMPOSE_PROFILES=crm nice -n 10 docker compose up -d 2>&1 | tail -1
  for i in $(seq 1 120); do curl -sf http://localhost:4000/api/salud >/dev/null && curl -sf http://localhost:3000 >/dev/null && break; sleep 2; done
  docker compose restart web >/dev/null 2>&1; sleep 6; echo "arriba ($i)"; }
# ---------- Aura
cp -p .env.aura .env
arriba
node "$P/tutorial/marca_prep/renombrar-ejemplo.mjs"
ENTRAR=1 node "$H/capturar.js" "$V/capturas/aura3" "/panel=inicio" "/panel/servicios=servicios" "/panel/agenda=agenda" "/panel/pagos=pagos" \
  "/panel/seguimiento=seguimiento" "/panel/ia/comportamiento=ia_comportamiento"
docker compose down 2>&1 | tail -1
# ---------- Serena
cp -p .env.serena2 .env
arriba
docker compose exec -T postgres sh -c 'psql -U "$POSTGRES_USER" -d crm -tA' <<'SQL'
UPDATE usuarios SET email = 'direccion@serenaspa.co', nombre_completo = 'Lucía Restrepo', nombre_corto = 'Lucía' WHERE email = 'owner@crm.local';
SQL
sed -i 's/^SEED_OWNER_EMAIL=.*/SEED_OWNER_EMAIL=direccion@serenaspa.co/' .env .env.serena2
R=$V/salida
ENTRAR=1 node "$H/capturar.js" "$V/capturas/serena3" "/panel=inicio" \
  "/panel/servicios" "js:[...document.querySelectorAll('button,a,span,div,[role=tab]')].filter(e=>/^Activos\s*\d+$/.test(e.textContent.trim())).pop()?.click()" "espera:1200" "foto=servicios_activos" \
  "/panel/ordenes=paquetes" "/panel/agenda/horario-profesionales=horario" "/panel/agenda=agenda" "/panel/pagos=pagos" "/panel/seguimiento=seguimiento" \
  "/panel/ia/comportamiento=ia_comportamiento" "alto:2400=ia_comportamiento_alto" \
  "/panel/ia/mensajes-fijos" "js:[...document.querySelectorAll('button,a,div,li')].filter(e=>/^Agenda\s*7 mensajes$/.test(e.textContent.trim())).pop()?.click()" "espera:1200" "foto=ia_mensajes_agenda" "alto:1500=ia_mensajes_agenda_alto" \
  "/panel/ia/conocimiento-del-negocio=ia_conocimiento" "alto:1600=ia_conocimiento_alto" \
  "/panel/ia/proveedores-y-claves=ia_claves" "alto:1600=ia_claves_alto" "/panel/conexiones=conexiones" \
  "/panel/ia/probar=ia_probar" "js:$(node "$H/inyectar_prueba.mjs" "$R/serena_prueba.txt")" "foto=ia_probar_respuesta" "alto:1150=ia_probar_alto"
docker compose down 2>&1 | tail -1
echo "== listo $(date +%T)"
