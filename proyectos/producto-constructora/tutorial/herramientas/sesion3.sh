#!/bin/bash
# Tercera sesión (bajo app.lock): la prueba limpia. El borrador anterior ya está aprobado, así que la nota de voz crea un
# presupuesto nuevo: nota → respuesta → «Aprobar» → PDF; captura del presupuesto aprobado → down (siempre, por el trap).
set -u
T=/home/dikay/Documentos/bizzcut/proyectos/producto-constructora/tutorial
MARCA=$T/marca; CAP=$T/capturas; REG=$T/registro
esperar_api() { for i in $(seq 1 90); do curl -fsS http://127.0.0.1:4200/api/salud >/dev/null 2>&1 && return 0; sleep 3; done; echo "API no responde"; return 1; }
esperar_web() { for i in $(seq 1 60); do curl -fsS http://127.0.0.1:3200/ >/dev/null 2>&1 && return 0; sleep 2; done; return 1; }
cap() { CAP_ENV=$MARCA/.env CAP_TZ=America/Bogota nice -n 10 node $T/herramientas/capturar.js "$@"; }
trap 'cd $MARCA && docker compose --profile crm down >> $REG/down_m3.log 2>&1' EXIT
echo "== Medina 3"; cd $MARCA
docker compose --profile crm up -d > $REG/up_m3.log 2>&1; esperar_api && esperar_web; sleep 5
node $T/demo/servicios_medina.mjs > $REG/servicios_medina3.log 2>&1 & SRV=$!
sleep 1
cd $T/herramientas
mkdir -p $REG/r3
node flujo.mjs nota > $REG/flujo_nota.out 2>&1; tail -2 $REG/flujo_nota.out
python3 -c "import json;d=json.load(open('$REG/flujo_nota.json'));print('NOTA', d['vista']['folio'], d['vista']['estado'], d['respuesta'][:80])"
ID=$(python3 -c "import json;print(json.load(open('$REG/flujo_nota.json'))['vista']['id'])")
cap $CAP/m1 "/panel/presupuestos-obra?id=$ID" foto:presup_borrador vh:1500 foto:presup_borrador_alto 2>&1 | tail -2
node flujo.mjs texto "Lavable premium en los muros. La ventana es de 2 por 1,20." > $REG/flujo_resp.out 2>&1
python3 -c "import json;d=json.load(open('$REG/flujo_texto_respuesta.json'));print('RESP', d['vista']['folio'], d['respuesta'][:80])"
node flujo.mjs texto "Aprobar" > $REG/flujo_aprobar.out 2>&1; tail -3 $REG/flujo_aprobar.out
python3 -c "import json;d=json.load(open('$REG/flujo_texto_aprobar.json'));print('APROB', d['vista']['folio'], d['vista']['estado'], d['respuesta'][:120])"
kill $SRV
cap $CAP/m "/panel/presupuestos-obra?id=$ID" foto:presup_aprobado vh:1600 foto:presup_aprobado_alto 2>&1 | tail -3
F=$(python3 -c "import json;print(json.load(open('$REG/flujo_texto_aprobar.json')).get('pdfNombre') or '')")
echo "PDF $F"; [ -f "$REG/$F" ] && pdftoppm -r 200 -png "$REG/$F" "$CAP/m/pdf_n"
ls $CAP/m | grep pdf
echo FIN
