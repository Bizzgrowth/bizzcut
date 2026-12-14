#!/bin/bash
# Segunda sesión (bajo app.lock): Pinturas Medina con API (renglones de m² en la orden) y panel (pesos) corregidos.
# partidas --reemplazar → configurar → nota → respuesta → «Aprobar» → PDF → capturas → down (siempre, por el trap).
set -u
T=/home/dikay/Documentos/bizzcut/proyectos/producto-constructora/tutorial
MARCA=$T/marca; CAP=$T/capturas; REG=$T/registro
esperar_api() { for i in $(seq 1 90); do curl -fsS http://127.0.0.1:4200/api/salud >/dev/null 2>&1 && return 0; sleep 3; done; echo "API no responde"; return 1; }
esperar_web() { for i in $(seq 1 60); do curl -fsS http://127.0.0.1:3200/ >/dev/null 2>&1 && return 0; sleep 2; done; return 1; }
cap() { CAP_ENV=$MARCA/.env CAP_TZ=America/Bogota nice -n 10 node $T/herramientas/capturar.js "$@"; }
while pgrep -f "compose --profile crm build" >/dev/null; do sleep 5; done
trap 'cd $MARCA && docker compose --profile crm down >> $REG/down_m2.log 2>&1' EXIT
echo "== Medina 2"; cd $MARCA
docker compose --profile crm up -d > $REG/up_m2.log 2>&1; esperar_api && esperar_web; sleep 5
HORIZONTE_API_URL=http://localhost:4200/api node scripts/horizonte/partidas.mjs --reemplazar 2>&1 | tee $REG/partidas_m2.log
node scripts/medina/configurar.mjs http://localhost:4200 > $REG/configurar_m2.log 2>&1; grep -n "!" $REG/configurar_m2.log | cut -c1-200 | head
node $T/demo/servicios_medina.mjs > $REG/servicios_medina2.log 2>&1 & SRV=$!
sleep 1
cd $T/herramientas
node flujo.mjs nota > $REG/flujo_nota.out 2>&1; tail -3 $REG/flujo_nota.out
ID=$(python3 -c "import json;print(json.load(open('$REG/flujo_nota.json'))['vista']['id'])")
cap $CAP/m1 "/panel/presupuestos-obra?id=$ID" foto:presup_borrador vh:1500 foto:presup_borrador_alto "sel:details.transcripcion > summary" vh:1800 foto:presup_borrador_tx 2>&1 | tee $REG/cap_m1.log
node flujo.mjs texto "Lavable premium en los muros. La ventana es de 2 por 1,20." > $REG/flujo_resp.out 2>&1
cap $CAP/m1 "/panel/presupuestos-obra?id=$ID" foto:presup_borrador2 vh:1500 foto:presup_borrador2_alto 2>&1 | tee -a $REG/cap_m1.log
node flujo.mjs texto "Aprobar" > $REG/flujo_aprobar.out 2>&1; tail -5 $REG/flujo_aprobar.out
kill $SRV
cap $CAP/m entrar:entrar / foto:inicio "/panel/presupuestos-obra?id=$ID" foto:presup_aprobado vh:1600 foto:presup_aprobado_alto vh:630 \
   /panel/servicios "sel:[data-filtro-estado=activos]" foto:servicios vh:1900 foto:servicios_alto vh:630 \
   /panel/pipeline-asesoras foto:pipeline vh:1100 foto:pipeline_alto vh:630 "info:button" "clic:3 reglas" foto:reglas "js:(()=>{const d=document.querySelector('mat-dialog-content.dt');if(!d)return 'sin dialogo';d.scrollTop=230;return d.scrollHeight+'/'+d.clientHeight})()" foto:reglas_b \
   /panel/agenda foto:agenda /panel/leads foto:leads 2>&1 | tee $REG/cap_m2.log
ls $REG/*.pdf
for f in $REG/*.pdf; do [ -f "$f" ] && pdftoppm -r 200 -png "$f" "$CAP/m/pdf_p"; done
ls $CAP/m | grep pdf
echo FIN
