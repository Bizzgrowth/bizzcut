#!/usr/bin/env bash
# Capturas de exploración de Restrepo Contadores (pila arriba). Navegador al 125 %, reloj del navegador el lunes 9:10.
set -uo pipefail
H="$(cd "$(dirname "$0")" && pwd)"; C="$H/../capturas"
export FECHA_FALSA="2026-12-14T09:10:00-05:00"
SIN_LOGIN=1 node "$H/capturar.js" "$C/restrepo"
node "$H/capturar.js" "$C/restrepo" \
  "/panel=inicio" "alto:1400=inicio_alto" \
  "/panel/pipeline-asesoras=procesos" "alto:1100=procesos_alto" \
  "/panel/agenda=agenda" \
  "/panel/agenda/horario-profesionales=horario" "alto:1300=horario_alto" \
  "/panel/servicios=servicios" "alto:1300=servicios_alto" \
  "/panel/ia/asesoria=ia_asesoria" "alto:1300=ia_asesoria_alto" \
  "/panel/ia/comportamiento=ia_comportamiento" "alto:2600=ia_comportamiento_alto" \
  "/panel/ia/conocimiento-del-negocio=ia_conocimiento" "alto:1600=ia_conocimiento_alto" \
  "/panel/ia/probar=ia_probar" \
  "/panel/conexiones=conexiones" "alto:1500=conexiones_alto" \
  "/panel/ia/proveedores-y-claves=ia_claves" "alto:1300=ia_claves_alto" \
  "/panel/seguimiento=vencimientos" \
  "/panel/pagos=pagos" \
  "/panel/clientes=clientes"
