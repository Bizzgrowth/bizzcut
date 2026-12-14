#!/bin/bash
# Sesión 2b (con app.lock, Calzado Rivera en marcha): capturas antes del catálogo → datos-rivera → capturas → ia-rivera → capturas.
set -u
T=/home/dikay/Documentos/bizzcut/proyectos/producto-ecommerce/tutorial
M=$T/marca; C=$T/video/capturas/rivera; L=$T/registro
export CAP_REPO=$M
cd $T
node capturar.js $C /entrar foto:entrar llenar foto:entrar_lleno info:'input,button'
node capturar.js $C login /panel foto:inicio_vacio info:'nav a' /panel/inventario foto:inventario_vacio info:'h1,h2,p,.crm-tarjeta,button'
cd $M && node scripts/datos-rivera.mjs > $L/datos_rivera.log 2>&1; echo "datos-rivera: $?"; tail -22 $L/datos_rivera.log
cd $M && node scripts/ia-rivera.mjs > $L/ia_rivera.log 2>&1; echo "ia-rivera: $?"; tail -8 $L/ia_rivera.log
