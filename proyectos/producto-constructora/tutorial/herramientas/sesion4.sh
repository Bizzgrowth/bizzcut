#!/bin/bash
# Cuarta sesión (bajo app.lock): el panel en localhost:3000 (como dice el instalador), Chatwoot con la conversación de
# Marcela Rojas (el PDF le llega al aprobar), la cédula que faltaba, el QR real de Evolution y la prueba limpia con la
# nota de voz de verdad → capturas → espera registro/s4_fin (capturas extra a mano) → down (siempre, por el trap).
set -u
T=/home/dikay/Documentos/bizzcut/proyectos/producto-constructora/tutorial
MARCA=$T/marca; CAP=$T/capturas; REG=$T/registro
DC="docker compose --profile crm --profile completo"
esperar_api() { for i in $(seq 1 90); do curl -fsS http://127.0.0.1:4200/api/salud >/dev/null 2>&1 && return 0; sleep 3; done; echo "API no responde"; return 1; }
esperar_web() { for i in $(seq 1 60); do curl -fsS http://127.0.0.1:3000/ >/dev/null 2>&1 && return 0; sleep 2; done; echo "web no responde"; return 1; }
cap() { CAP_ENV=$MARCA/.env CAP_TZ=America/Bogota nice -n 10 node $T/herramientas/capturar.js "$@"; }
trap 'cd $MARCA && $DC down >> $REG/down_m4.log 2>&1; echo BAJADO' EXIT
echo "== Medina 4 $(date +%T)"; cd $MARCA
if ss -ltn | grep -q ':3000 '; then echo "el puerto 3000 está ocupado"; exit 1; fi
python3 - <<'EOF'
import re
p='/home/dikay/Documentos/bizzcut/proyectos/producto-constructora/tutorial/marca/.env'
s=open(p).read()
for k,v in [('PANEL_URL','http://localhost:3000'),('PANEL_PUERTO','3000'),('HORIZONTE_PANEL_URL','http://localhost:3000')]:
    s=re.sub(rf'(?m)^{k}=.*$', f'{k}={v}', s)
open(p,'w').write(s)
EOF
docker image inspect crm-agente:medina >/dev/null 2>&1 || docker tag crm-agente:estetica crm-agente:medina
docker compose --profile crm up -d > $REG/up_m4.log 2>&1
$DC up -d chatwoot chatwoot-sidekiq evolution-api >> $REG/up_m4.log 2>&1; echo "up: $?"
esperar_api && esperar_web; sleep 3
node scripts/medina/configurar.mjs http://localhost:4200 > $REG/configurar_m4.log 2>&1; grep -n "!\|visitas" $REG/configurar_m4.log | cut -c1-220 | head
./ops/chatwoot/configurar.sh --sin-reiniciar > $REG/chatwoot_m4.log 2>&1; echo "chatwoot: $?"; grep -v -i "token\|clave\|password\|secreto" $REG/chatwoot_m4.log | tail -6
docker compose --profile crm up -d --no-deps --force-recreate api worker >> $REG/up_m4.log 2>&1; esperar_api; sleep 3
node $T/herramientas/chatwoot_marcela.mjs +573900002201 2>&1 | tail -2
node $T/herramientas/chatwoot_marcela.mjs +573900002101 2>&1 | tail -2
# QR real de Evolution para «Pinturas Medina» (la clave va por cabecera desde un archivo, no por la línea de comandos)
python3 - <<'EOF'
import json, base64, urllib.request, time
env={l.split('=',1)[0]:l.split('=',1)[1].strip() for l in open('/home/dikay/Documentos/bizzcut/proyectos/producto-constructora/tutorial/marca/.env') if '=' in l and not l.startswith('#')}
B='http://127.0.0.1:'+(env.get('EVOLUTION_PUERTO') or '8080'); H={'apikey':env['AUTHENTICATION_API_KEY'],'Content-Type':'application/json'}
def ll(m,r,c=None):
    q=urllib.request.Request(B+r,method=m,headers=H,data=json.dumps(c).encode() if c else None)
    try: return json.load(urllib.request.urlopen(q,timeout=60))
    except Exception as e: return {'error':str(e)[:200]}
for i in range(40):
    if 'error' not in ll('GET','/instance/fetchInstances'): break
    time.sleep(3)
d=ll('POST','/instance/create',{'instanceName':'pinturas-medina','integration':'WHATSAPP-BAILEYS','qrcode':True})
b=(d.get('qrcode') or {}).get('base64') if isinstance(d,dict) else None
for i in range(10):
    if b: break
    time.sleep(3); c=ll('GET','/instance/connect/pinturas-medina'); b=c.get('base64') if isinstance(c,dict) else None
if b:
    open('/home/dikay/Documentos/bizzcut/proyectos/producto-constructora/tutorial/video/assets/qr-medina.png','wb').write(base64.b64decode(b.split(',')[-1])); print('QR ok')
else: print('QR no', str(d)[:200])
EOF
node $T/demo/servicios_medina.mjs > $REG/servicios_medina4.log 2>&1 & SRV=$!
sleep 1
cd $T/herramientas
node flujo.mjs nota > $REG/flujo_nota.out 2>&1; tail -2 $REG/flujo_nota.out
python3 -c "import json;d=json.load(open('$REG/flujo_nota.json'));print('NOTA', d['vista']['folio'], d['vista']['estado'], d['respuesta'][:80])"
ID=$(python3 -c "import json;print(json.load(open('$REG/flujo_nota.json'))['vista']['id'])")
cap $CAP/m1 "/panel/presupuestos-obra?id=$ID" foto:presup_borrador vh:1500 foto:presup_borrador_alto 2>&1 | tail -1
node flujo.mjs texto "Lavable premium en los muros. La ventana es de 2 por 1,20." > $REG/flujo_resp.out 2>&1
python3 -c "import json;d=json.load(open('$REG/flujo_texto_respuesta.json'));print('RESP', d['vista']['folio'], d['respuesta'][:80])"
node flujo.mjs texto "Aprobar" > $REG/flujo_aprobar.out 2>&1
python3 -c "import json;d=json.load(open('$REG/flujo_texto_aprobar.json'));print('APROB', d['vista']['folio'], d['vista']['estado']);print(d['respuesta'])"
kill $SRV
cap $CAP/m "/panel/presupuestos-obra?id=$ID" foto:presup_aprobado vh:1600 foto:presup_aprobado_alto vh:630 /panel foto:inicio \
  /panel/ia/modelo-y-proteccion foto:ia_modelo vh:1500 foto:ia_modelo_alto vh:630 /panel/ia/proveedores-y-claves foto:ia_claves vh:1500 foto:ia_claves_alto \
  "info:button" "info:input" 2>&1 | grep -v "^foto" | cut -c1-1500
F=$(python3 -c "import json;print(json.load(open('$REG/flujo_texto_aprobar.json')).get('pdfNombre') or '')")
echo "PDF $F"; [ -f "$REG/$F" ] && pdftoppm -r 200 -png "$REG/$F" "$CAP/m/pdf_f"
echo "LISTO $(date +%T) — esperando registro/s4_fin"
for i in $(seq 1 600); do [ -f $REG/s4_fin ] && break; sleep 3; done
echo FIN
