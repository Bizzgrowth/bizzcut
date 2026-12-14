#!/bin/bash
# Una sola sesión de captura bajo app.lock: Horizonte (original) → down → Pinturas Medina (adaptada) → down.
# Uso: flock /tmp/bizzcut-app.lock bash sesion.sh [h|m|hm]
set -u
T=/home/dikay/Documentos/bizzcut/proyectos/producto-constructora/tutorial
REPO=$T/../repo; MARCA=$T/marca; CAP=$T/capturas; REG=$T/registro
QUE=${1:-hm}
esperar_api() { for i in $(seq 1 90); do curl -fsS http://127.0.0.1:4200/api/salud >/dev/null 2>&1 && return 0; sleep 3; done; echo "API no responde"; return 1; }
esperar_web() { for i in $(seq 1 60); do curl -fsS http://127.0.0.1:3200/ >/dev/null 2>&1 && return 0; sleep 2; done; return 1; }
cap() { CAP_ENV=$1 CAP_TZ=$2 nice -n 10 node $T/herramientas/capturar.js "${@:3}"; }
if [[ $QUE == *h* ]]; then
  echo "== Horizonte"; cd $REPO
  docker compose --profile crm up -d > $REG/up_h.log 2>&1; esperar_api && esperar_web; sleep 5
  cap $REPO/.env America/Guayaquil $CAP/h entrar:entrar /panel/servicios foto:servicios vh:1700 foto:servicios_alto vh:630 /panel/ia foto:ia vh:2600 foto:ia_alto vh:630 /panel/conexiones foto:conexiones 2>&1 | tee $REG/cap_h.log
  docker compose --profile crm down > $REG/down_h.log 2>&1
fi
if [[ $QUE == *m* ]]; then
  echo "== Medina"; cd $MARCA
  docker compose --profile crm up -d > $REG/up_m.log 2>&1; esperar_api && esperar_web; sleep 5
  HORIZONTE_API_URL=http://localhost:4200/api node scripts/horizonte/partidas.mjs --reemplazar 2>&1 | tee $REG/partidas_m.log
  node scripts/medina/configurar.mjs http://localhost:4200 > $REG/configurar_m.log 2>&1; tail -40 $REG/configurar_m.log
  node $T/demo/servicios_medina.mjs > $REG/servicios_medina.log 2>&1 & SRV=$!
  sleep 1
  cd $T/herramientas
  node flujo.mjs nota > $REG/flujo_nota.out 2>&1; tail -3 $REG/flujo_nota.out
  ID=$(python3 -c "import json;print(json.load(open('$REG/flujo_nota.json'))['vista']['id'])")
  cap $MARCA/.env America/Bogota $CAP/m1 "/panel/presupuestos-obra?id=$ID" foto:presup_borrador vh:1500 foto:presup_borrador_alto 2>&1 | tee $REG/cap_m1.log
  node flujo.mjs texto "Lavable premium en los muros. La ventana es de 2 por 1,20." > $REG/flujo_resp.out 2>&1
  cap $MARCA/.env America/Bogota $CAP/m1 "/panel/presupuestos-obra?id=$ID" foto:presup_borrador2 vh:1500 foto:presup_borrador2_alto 2>&1 | tee -a $REG/cap_m1.log
  node flujo.mjs texto "Aprobar" > $REG/flujo_aprobar.out 2>&1; tail -3 $REG/flujo_aprobar.out
  kill $SRV
  cap $MARCA/.env America/Bogota $CAP/m entrar:entrar / foto:inicio "/panel/presupuestos-obra?id=$ID" foto:presup_aprobado vh:1600 foto:presup_aprobado_alto vh:630 \
     /panel/servicios foto:servicios vh:1700 foto:servicios_alto vh:630 /panel/pipeline-asesoras foto:pipeline "info:button" "clic:3 reglas" foto:reglas \
     /panel/ia foto:ia vh:2600 foto:ia_alto vh:630 /panel/conexiones foto:conexiones vh:1600 foto:conexiones_alto vh:630 /panel/agenda foto:agenda /panel/leads foto:leads 2>&1 | tee $REG/cap_m.log
  docker compose --profile crm down > $REG/down_m.log 2>&1
  for f in $REG/*.pdf; do pdftoppm -r 220 -png "$f" "$CAP/m/pdf_$(basename "$f" .pdf)"; done
fi
echo FIN
