#!/bin/bash
# Sesión 2a (con app.lock): instalar Calzado Rivera desde la copia local (perfil completo), salida real al registro.
set -u
M=/home/dikay/Documentos/bizzcut/proyectos/producto-ecommerce/tutorial/marca
L=/home/dikay/Documentos/bizzcut/proyectos/producto-ecommerce/tutorial/registro
cd $M
nice -n 10 bash instalar.sh --completo > $L/instalar_rivera.log 2>&1; echo "salida $?"
if grep -q "fully subnetted" $L/instalar_rivera.log; then
  nice -n 10 bash instalar.sh --completo --subred 10.86.0.0/24 > $L/instalar_rivera2.log 2>&1; echo "salida2 $?"
fi
