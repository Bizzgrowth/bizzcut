#!/usr/bin/env bash
# Todo lo del panel en UNA toma de app.lock: Aura (diseño nuevo) → Serena (base nueva) → prueba y QR. Luego deja el stack
# «serena» arriba hasta que exista $S/serena_soltar (o 45 min como máximo) para capturas puntuales, y hace down (sin -v).
P=/home/dikay/Documentos/bizzcut/proyectos/producto-estetica; T=$P/tutorial; S=/tmp/bizzcut-tmp; mkdir -p $S
echo "== lock tomado $(date +%T)"
"$T/herramientas/sesion_aura.sh" "/panel=inicio" "alto:1700=inicio_alto" "/panel/pagos=pagos" "/panel/seguimiento=seguimiento" "/panel/servicios=servicios" "/panel/agenda=agenda" "/panel/ia/comportamiento=ia_comportamiento"
echo "== aura lista $(date +%T)"
MANTENER=1 "$T/herramientas/sesion_serena.sh" "/panel=inicio" "alto:1700=inicio_alto" "/panel/servicios=servicios" "alto:1500=servicios_alto" "/panel/ordenes=paquetes" "/panel/agenda/horario-profesionales=horario" "/panel/agenda=agenda" "/panel/pagos=pagos" "/panel/seguimiento=seguimiento" "/panel/ia/comportamiento=ia_comportamiento" "alto:2600=ia_comportamiento_alto" "/panel/ia/conocimiento-del-negocio=ia_conocimiento" "/panel/ia/mensajes-fijos=ia_mensajes" "/panel/ia/probar=ia_probar" "/panel/ia/proveedores-y-claves=ia_claves" "/panel/conexiones=conexiones"
echo "== serena lista $(date +%T)"
"$T/herramientas/sesion_serena2.sh"
echo "== serena2 lista $(date +%T); esperando $S/serena_soltar"
touch "$S/serena_arriba"
for i in $(seq 1 540); do [ -e "$S/serena_soltar" ] && break; sleep 5; done
cd "$T/marca" && docker compose down 2>&1 | tail -2
mv "$S/serena_arriba" "$S/papelera/serena_arriba_$(date +%s)" 2>/dev/null
echo "== lock suelto $(date +%T)"
