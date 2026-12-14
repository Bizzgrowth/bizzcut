#!/usr/bin/env bash
# Captura una página web REAL como la vería Safari en un Mac (1536x788 lógicos, x1.25 → 1920x985).
# Sirve para el contenido de safari(): <img class="shot" src="assets/<archivo>">.
# Uso: ./capturar_web.sh https://code.visualstudio.com ../recursos/assets/vscode-site.png
set -euo pipefail
URL="$1"; OUT="$2"
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15"
# Vulkan: el backend GL-EGL cuelga la RX 560 (ver kit/README.md)
timeout 60 google-chrome --headless --hide-scrollbars --use-angle=vulkan --enable-features=Vulkan \
  --user-agent="$UA" --window-size=1536,788 --force-device-scale-factor=1.25 --virtual-time-budget=9000 \
  --screenshot="$OUT" "$URL" >/dev/null 2>&1
file "$OUT"
