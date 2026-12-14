#!/usr/bin/env bash
# Varias escenas seguidas (para tomar el candado una sola vez): ./fotos_varias.sh 06_tutorial=1,2,3 07_vecinos=0.5,4
set -euo pipefail
cd "$(dirname "$0")"
for a in "$@"; do bash ./fotos.sh "${a%%=*}" "${a#*=}" 2>&1 | tail -1; done
