#!/usr/bin/env bash
# Instala todo lo que necesita Bizzcut (macOS o Linux). Se puede correr las veces que quieras.
#   ./instalar.sh                 kit + reel-studio (en ../reel-studio)
#   ./instalar.sh --sin-reel      solo el kit
set -euo pipefail
cd "$(dirname "$0")"
ok() { printf '  \033[32m✓\033[0m %s\n' "$1"; }
falta() { printf '  \033[31m✗\033[0m %s\n' "$1"; FALTA=1; }
FALTA=0

# Rutas: los scripts traen la ruta de la PC donde se crearon. Si el repo vive en otra carpeta, se ajustan aquí.
AQUI="$(pwd)"; ORIG="/home/dikay/Documentos/bizzcut"
if [[ "$AQUI" != "$ORIG" ]]; then
  git grep -lI "$ORIG" -- . ':!instalar.sh' | while read -r f; do perl -pi -e "s#\\Q$ORIG\\E#$AQUI#g" "$f"; done
  echo "Rutas ajustadas a $AQUI"
fi

echo "1/5 · Programas del sistema"
if [[ "$(uname)" == "Darwin" ]]; then
  command -v brew >/dev/null || { echo "Instala Homebrew primero: https://brew.sh"; exit 1; }
  for p in ffmpeg node python@3.12 git; do brew list "$p" >/dev/null 2>&1 || brew install "$p"; done
  [[ -d "/Applications/Google Chrome.app" ]] || brew install --cask google-chrome
else
  for p in ffmpeg node npm python3 git; do command -v "$p" >/dev/null || falta "$p (instálalo con: sudo apt install ffmpeg nodejs npm python3 python3-venv git)"; done
  command -v google-chrome >/dev/null || command -v chromium >/dev/null || falta "Google Chrome (https://www.google.com/chrome/)"
fi
[[ $FALTA == 0 ]] || exit 1
ok "ffmpeg $(ffmpeg -version | head -1 | cut -d' ' -f3) · node $(node -v) · $(python3 --version)"

echo "2/5 · Renderizador (Node)"
(cd kit/herramientas && npm install --silent --no-fund --no-audit) && ok "puppeteer-core instalado"
(cd challenge/kit/herramientas && npm install --silent --no-fund --no-audit) && ok "renderizador del kit del challenge (challenge/kit) instalado"

echo "3/5 · Entorno de Python (.venv): transcripción, armado y revisión"
[[ -d .venv ]] || python3 -m venv .venv
PIP_USER=0 .venv/bin/pip install -q --upgrade pip
PIP_USER=0 .venv/bin/pip install -q -r kit/herramientas/requirements.txt && ok "faster-whisper y pillow instalados"

echo "4/5 · Prueba de render (3 fotos de la escena de ejemplo)"
node kit/herramientas/render.js proyectos/fede escena_bandeja.html - --fotos 2,9.5,11 --carpeta proyectos/fede/salida/prueba >/dev/null \
  && ok "render OK → proyectos/fede/salida/prueba/hoja.jpg" || falta "el render falló: corre a mano node kit/herramientas/render.js proyectos/fede escena_bandeja.html - --fotos 2 --carpeta /tmp/x"

echo "5/5 · reel-studio (cortes, cámara, transiciones, recorte de persona, música y máster)"
if [[ "${1:-}" == "--sin-reel" ]]; then echo "  (omitido)"
else
  if [[ ! -d ../reel-studio ]]; then
    if command -v gh >/dev/null; then gh repo clone Bizzgrowth/reel-studio ../reel-studio; else git clone https://github.com/Bizzgrowth/reel-studio.git ../reel-studio; fi
  fi
  echo "  Instalando reel-studio (la primera vez descarga modelos; tarda)…"
  (cd ../reel-studio && python3 setup_env.py) && ok "reel-studio listo en $(cd ../reel-studio && pwd)"
  ./reel-studio/importar_estilo.sh
fi
echo
[[ $FALTA == 0 ]] && echo "Todo listo. Empieza por docs/01-flujo.md (o pídele a tu Claude: \"editemos un reel nuevo con el estilo caso-cliente\")."
