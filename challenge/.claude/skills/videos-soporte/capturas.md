# Capturas reales (para que no parezca inventado)

## Pantallas de Claude Code → `term_screen()`
```bash
cd kit/herramientas
# usuario nuevo (config temporal, no toca la sesión real ni abre navegador)
.venv/bin/python capturar_claude.py --modo onboarding --pasos "8:inicio,4:down:tema_light,4:enter:login,6:enter:url"
# con la sesión real en una carpeta nueva (confianza → pantalla principal). NO envía prompts.
.venv/bin/python capturar_claude.py --modo sesion --pasos "8:confianza,3:down:confianza_si,10:enter:principal"
```
- Se guardan en `kit/recursos/capturas/cc_<nombre>.json` y `.txt`. `nuevo_dia.sh` las copia al día; en la escena se usan con `term_screen("cc_<nombre>", (fila_ini, fila_fin))`.
- **Ya capturadas (v2.1.310):**
  - `cc_01_start`: tema, con Dark seleccionado.
  - `cc_02_down`: Light mode.
  - `cc_03_after_theme`: método de login.
  - `cc_04_after_enter2`: URL y "Paste code here if prompted".
- **Colores del tema claro:**
  - naranja Claude `#d77757`;
  - gris `#666666`;
  - selección `#5769f7`;
  - éxito `#2c7a39`;
  - aviso `#966c1e`.
- **Símbolos que la fuente mono no tiene:** ⏺ → ●, ⎿ → └ (`tspan` ya los reemplaza).
- **No envíes prompts** a Claude con la cuenta real para capturar respuestas, porque gasta el uso. Arma esas pantallas con `banner_claude`, `input_box`, `permiso_crear` y `tl_`, siguiendo el formato real.

## Salida de instaladores
- Lee el script (`curl -fsSL URL -o archivo` y busca los `echo`). Si el binario imprime algo, córrelo en un HOME falso:
  `env -i HOME=$TMP PATH=/usr/bin:/bin SHELL=/bin/zsh TERM=xterm-256color ~/.local/bin/claude install`
  Así se capturó el aviso real del PATH en Mac.

## Webs → contenido de `safari()`
```bash
kit/herramientas/capturar_web.sh https://code.visualstudio.com kit/recursos/assets/vscode-site.png
```
- Usa el user agent de Safari en Mac, con lo que la página ofrece "Download for macOS", a 1536x788 x1.25.
- En la escena va `<img class="shot" src="assets/x.png">` y una zona `.hot` transparente encima del botón para medirla y hacer clic.
- Lo que pide sesión (claude.ai/authorize, por ejemplo) no se puede capturar: se replica con su estilo (ver `kit/ejemplos/dia-01/build.py`, AUTH_PAGE) y se avisa a Jonathan qué es réplica.
