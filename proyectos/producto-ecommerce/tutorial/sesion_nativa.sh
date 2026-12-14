#!/bin/bash
# Sesión 1 (con app.lock tomado): Nativa Moda tal como queda tras instalar → capturas que faltan → down (sin -v).
set -u
R=/home/dikay/Documentos/bizzcut/proyectos/producto-ecommerce/repo
C=/home/dikay/Documentos/bizzcut/proyectos/producto-ecommerce/tutorial/video/capturas/nativa
cd $R && docker compose up -d 2>&1 | tail -3
for i in $(seq 1 90); do curl -sf -o /dev/null http://localhost:4000/api/salud && curl -sf -o /dev/null http://localhost:3000/ && break; sleep 2; done
echo "listo tras $i"
cd /home/dikay/Documentos/bizzcut/proyectos/producto-ecommerce/tutorial
export CAP_REPO=$R
node capturar.js $C /entrar foto:entrar llenar foto:entrar_lleno
node capturar.js $C login /panel foto:inicio2 /panel/inventario foto:inventario info:'[role=tab]' clic:'Tallas y colores' foto:tallas info:'th' \
  /panel/ordenes foto:pedidos info:'[role=tab],button' clic:Envíos foto:envios2 info:'th' /panel/campanas foto:recompra info:'nav a'
