#!/usr/bin/env bash
# Segunda parte de Serena (con el stack «serena» arriba): franjas libres reales del sábado para el masaje relajante
# (la misma consulta que usa el agente), la prueba en «Probar» con esa respuesta, la conexión de WhatsApp por QR
# (Evolution → bandeja de Chatwoot) y sus capturas.
set -uo pipefail
P=/home/dikay/Documentos/bizzcut/proyectos/producto-estetica; M=$P/tutorial/marca; C=$P/tutorial/video/capturas/serena; R=$P/tutorial/video/salida
cd "$M"
SAB=$(python3 -c "import datetime as d; t=d.date.today(); print(t+d.timedelta(days=(5-t.weekday())%7 or 7))")
docker compose exec -T api node -e "
fetch('http://127.0.0.1:4000/api/interno/agente/agenda-ia/franjas?desde=$SAB&dias=1&servicio='+encodeURIComponent('Masaje relajante'),{headers:{authorization:'Bearer '+process.env.AGENTE_TOKEN_SERVICIO}}).then(r=>r.text()).then(t=>console.log(t))" > "$R/serena_franjas.json" 2>&1
echo "franjas del $SAB:"; python3 -c "import json;d=json.load(open('$R/serena_franjas.json'));print(d.get('activa'), [ (f.get('inicio') or f) for f in d.get('franjas',[])][:12])"
node "$P/tutorial/herramientas/texto_prueba.mjs" "$R/serena_franjas.json" > "$R/serena_prueba.txt"; cat "$R/serena_prueba.txt"
node "$P/tutorial/herramientas/capturar.js" "$C" "/panel/ia/probar" "js:$(node "$P/tutorial/herramientas/inyectar_prueba.mjs" "$R/serena_prueba.txt")=ia_probar_respuesta"
./ops/evolution/conectar-numero.sh "Serena Spa" > "$R/serena_qr.log" 2>&1; echo "qr: $?"; grep -iv "token\|clave\|apikey" "$R/serena_qr.log" | tail -5
sleep 8
