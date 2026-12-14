# Kit del AI Challenge

Todo lo que hizo funcionar el Día 1, separado para reutilizarlo en los próximos días. Incluye dos entregables por día:

1. **Guion de narración (.docx)**: lo que Dayanne dice a cámara. Es un documento vivo y ella puede ajustar frases al grabar.
2. **Videos de soporte (.mp4)**: ayuda visual que se usa en pantalla dividida o a pantalla completa mientras ella habla. **Nunca** llevan sus frases, solo pantallas, pasos y palabras clave.

```
kit/
  componentes/componentes.py   piezas HTML: macOS, VS Code (claro/oscuro), Safari, navegador genérico, Terminal viva, Finder, diálogos, formularios web, Claude Code, Clawd, íconos
  componentes/componentes_web.py  páginas web dentro de safari(): claude.ai (chat, Settings → Connectors), Google (cuenta, permisos), Calendar, Gmail
  estilos/base.css             estilos de todo lo anterior (medidas y colores reales)
  motor/motor.js               animación: cámara/zoom, cursor y clics, escritura, apps, Clawd, spinner
  herramientas/
    render.js                  renderizador seguro y rápido (GPU por Vulkan) + modo --fotos
    nuevo_dia.sh               crea proyectos/dia-XX-slug desde la plantilla
    capturar_claude.py         pantallas REALES de Claude Code (pty aislado, .venv con pyte; --antes/--despues/--archivo preparan la carpeta, p. ej. un MCP)
    capturar_web.sh            capturas REALES de páginas web como en Safari de Mac
  guiones/generar_docx.js      guion.md → .docx con el formato aprobado
  sonido/                      efectos de UI sincronizados al fotograma (opcionales; venv propio sonido/.venv) · guía: skill videos-soporte/sonido.md
    motor_sonido.py            banco (librerías de Jonathan, secas) + eventos→PRESETS + raleo + buses + máster con ganancia fija
    calidad.py                 control de calidad sin oír (seco, un solo sonido, picos, graves, agudos, sincronía)
    muestrario.py              audición por categoría con índice (segundo → sonido) para elegir de oído; vetar con motor_sonido.py
    explorar.py                mide las variaciones de un archivo de librería antes de meterlo al banco
  plantilla_dia/               escenas/NN_nombre.py+.js (una por video) + build.py + render.sh + fotos.sh + entregar.sh
  recursos/                    fuentes (licencias en recursos/fonts/LICENCIAS.md), íconos, capturas reales (se copian a cada día)
  ejemplos/dia-01/             fuente completa del Día 1 (referencia de escenas reales) + guion.md
```

## Flujo de un día

Cada escena del video es una composición independiente: `escenas/NN_nombre.py` arma el HTML y `escenas/NN_nombre.js` lo anima, con tiempo desde 0. Cada una se renderiza a su propio MP4. Así varios agentes pueden trabajar escenas en paralelo sin pisarse.

```bash
kit/herramientas/nuevo_dia.sh 02 conectores-mcp-apis "Conectores, MCP y APIs"
cd proyectos/dia-02-conectores-mcp-apis
# guion: escribir guion.md → node ../../kit/guiones/generar_docx.js guion.md ../../Dia_02/Dia_02_<Titulo>.docx
# videos: una escena = escenas/NN_nombre.py + escenas/NN_nombre.js (ver plantilla y kit/ejemplos/dia-01)
./fotos.sh 02_vscode_terminal 0.5,2,4     # revisión rápida → salida/fotos/<escena>/hoja.jpg
./render.sh                               # todas las escenas → salida/NN_nombre.mp4  (./render.sh 03_safari = una sola)
AUDIO=1 ./render.sh                       # + salida/NN_nombre_con_audio.mp4 y _sfx.wav (efectos sincronizados)
PORTADA="promo 0.5" ./render.sh          # + salida/Dia_02_Promo.png (escenas/promo.py: portada, no se renderiza como video)
./entregar.sh                             # copia a Dia_02/ (NUNCA sobrescribe lo ya entregado)
```

## Reglas que no se negocian

- **GPU / crashes:** HyperFrames en Linux renderiza con GL-EGL y eso **cuelga la RX 560** ("ring gfx timeout · GPU reset" en journalctl). Por eso:
  - Renderiza siempre con `herramientas/render.js`, que usa el Chrome del sistema con **Vulkan**, como `~/Documentos/estudio-promo`.
  - Si hace falta HyperFrames, córrelo con `--no-browser-gpu` o con `PRODUCER_BROWSER_GPU_MODE=software`.
  - No uses `npx hyperframes snapshot` ni `preview` sin modo software; usa `./fotos.sh`.
- **Codificación:** H.264 High **nivel 4.0**, yuv420p, BT.709, 30 fps y `+faststart`. Con nivel 5.0 la RX 560 se cuelga al reproducir. `render.js` ya lo hace así; compruébalo con `ffprobe`: level=40 y color_primaries, color_trc y colorspace en bt709; `render.js` lo verifica solo después de cada render y falla si algo no cumple. Los cuelgues al reproducir vienen de Celluloid (OpenGL de Mesa) con cualquier video, no de los archivos: se reproduce con mpv por Vulkan.
- **No abrir videos** en reproductores para revisarlos: se extraen fotogramas con ffmpeg o `--fotos`.
- **Lo entregado no se toca:** lo que está en `Dia_XX/` pudo habérsele enviado a Dayanne. Las pruebas van en `salida/` o `renders/`.

## Componentes (componentes.py)

| Grupo | Funciones |
|---|---|
| Armado | `escribir(nombre, dur, cuerpo)` · `escena(sid, inicio, dur, html, grafica=False)` · `pantalla(cam_id, html)` · `pagina(...)` |
| macOS | `menubar(sid, app, menus, oscuro=False)` (`VSCODE_MENUS`, `SAFARI_MENUS`, `FINDER_MENUS`, `NAVEGADOR_MENUS`, `TERMINAL_MENUS`) · `macmenu(id, left, items)` · `CURSOR(id)` (flecha + mano) · `LIGHTS` · `ventana(html, (x, y, w, h), oscuro)` (ventana flotante con borde fino y sombra doble) · `app_icon("code"/"terminal"/"claude", px)` |
| VS Code | `vscode(sid, explorer_html, editor_html, tabs_html, panel_html, panel_h, maxed, title, oscuro=False)` (panel: filas `tl_` o `terminal_vivo(...)`) · `explorer("none"/"folder", files, carpeta)` · `WELCOME` · `WATERMARK` · `ci(nombre)` (codicons reales) · `menu_contextual_explorer(id)` · `dialogo_confianza_vscode(id)` |
| Safari | `safari(sid, dominio, pagina_html, dl, tinte, favicon)` (barra de carga `#sid-load`, campo enfocable para `M.navegar`) · `popover_descargas(id, nombre, tamaño)` · capturas reales en `assets/` |
| Navegador | `navegador(sid, url, pagina_html, pestanas=[(titulo, favicon)], activa, perfil, color_perfil)` (estilo Chrome sin marcas: pestañas, +, atrás/adelante/recargar, candado, estrella, avatar) · `navegador_inicio(pid)` (pestaña nueva) · `favicon_letra("L", color)` |
| Formularios | `formulario_web(fid, titulo, [(clave, etiqueta, placeholder, valor)], boton, exito=(titulo, texto), subtitulo, acento="r, g, b")` → campos `#fid-clave`, botón `#fid-btn`, éxito `#fid-ok` |
| Finder | `finder(sid, titulo, sidebar_sel, contenido, titulo2)` · `finder_iconos(vid, items)` · `finder_lista(vid, filas)` · `dialogo_abrir(...)` · `dialogo_nueva_carpeta(id, nombre)` · `aviso_app_internet(id)` · `HTML_DOC` |
| Terminal | **viva:** `terminal(sid, usuario, host, carpeta, oscuro, ultimo_acceso, fs, caja)` (app Terminal, título `usuario — -zsh — C×F`, "Last login") y `terminal_vivo(tid, …, tema="vs"/"mac", oscuro)` (dentro del panel de VS Code); las anima `M.terminal`. **Estática:** `tl_(texto, clase, id)` · `prompt(usuario, carpeta)`/`PROMPT` · `CARET` · `term_screen("cc_02_down", (0, 38))` (captura real) |
| Claude Code | `banner_claude()` · `input_box(inner, id)` · `permiso_crear(id, archivo, preview)` · `salida_instalador()` · `notas_seguridad()` · `confianza_claude()` · `spinner(sid, texto)` · `INSTALL_CMD`, `INSTALL_CMD_WIN`, `PATH_CMD` |
| Web (`componentes_web.py`) | `marca("gmail"/"gcal"/"gdrive"/"notion"/"slack"/"claude", px)` · `claude_web(sid, contenido)` · `claude_chat(...)` + `cw_usuario/cw_claude/cw_herramienta/cw_aprobacion` · `claude_ajustes(sid, conectores)` · `google_cuentas` · `google_permisos` · `google_calendar` · `gmail` (todo réplica; ver ejemplos en `proyectos/dia-02-*/escenas/04_conectar.py` y `05_demo.py`) |
| Gráficos | `clawd(id, px, hat)` · `burst(px, color)` (logo Claude) · `doc/pile/big_folder` · clases `.kicker .big .h2 .sub .layer` |

## Motor (motor.js)

Ejemplos de todo lo nuevo: `proyectos/dia-99-prueba-realismo/escenas/10_terminal`, `11_navegador`, `12_vscode`, `13_safari_nav`.

`Motor.iniciar("escena", M => { … })`. Primero se mide (`M.medir({...})`) y después se anima. Los tiempos son segundos desde el inicio de la escena (cada escena empieza en 0).

- **Mostrar y ocultar:** `fin fout up pop ocultar on off clase`.
- **Texto:** `type(sel, t, paso?, {pegar, uniforme, cursor})`: ritmo humano determinista (cada tecla 0,72–1,28 × paso, +50 % tras un espacio; sin paso, el paso sale del largo). Con paso explícito dura lo mismo que antes. Mientras se escribe, el puntero se esconde y vuelve con el siguiente movimiento o clic (`{cursor: false}` lo evita, `{uniforme: true}` es el tecleo parejo de antes). `pegar` (⌘V). `parpadeo(sel, t0, t1, queda)` para carets.
- **Terminal viva:** `const T = M.terminal("<sid>-tm")` (o el id de `terminal_vivo`). `T.ejecutar("npm test", lineas, t, {gap, resaltar, carpeta})` escribe el comando (más de 46 caracteres: se pega), Enter 0,28 s después, imprime las líneas de golpe con su color (✓/ok verde, warn ámbar, error rojo, `$`/`#` gris, o `{texto, cls: "ok b", pausa}`), sube por filas enteras, resalta la última línea verde con una barra y deja un prompt nuevo con el caret parpadeando. Por partes: `T.prompt(t)`, `T.escribir(cmd, t)`, `T.imprimir(lineas, t)`, `T.linea`, `T.resaltar(fila, t)`, `T.carpeta(dir)`, `T.punto(fila)` (para `M.cam`/`M.camL`).
- **Navegador:** `M.navegar(sid, t, "dominio/ruta", {sale, entra, titulo, favicon})` (Safari o `navegador`): clic en t → URL vieja seleccionada con anillo de foco, la primera tecla la reemplaza, el texto deja ver su final, Enter, barra azul de 2,5 px (0,9 s) y la página cambia de golpe; devuelve `{enter, cargada, cambio}`.
- **Formularios:** `M.campo("#fid-clave", t)` (foco, placeholder fuera, tecleo; el siguiente campo o `M.desenfocar(t)` le quita el foco) y `M.enviar("fid", t, {espera})` (botón con spinner y éxito).
- **Cursor:** `curIn curTo clic dobleClic mano arrastrar`.
- **Cámara:** `cam` (zoom a un punto), `camL` (zoom anclado a la izquierda, para terminal o código) y `camReset`.
- **Apps:** `cambiarApp`, `cargar` (barra de Safari), `descarga` (anillo de descarga) y `spin` (spinner de Claude Code).
- **Interfaz:** `menu resaltar seleccionar dialogo cerrar` (menús y diálogos), `lineas` (salida de terminal), `enter`, `permiso`, `archivo`, `respuesta`, `exito`, `error` y `clicDerecho`.
- **Clawd:** `blink walk bob aterriza salta`, y `contador` para los números que aceleran.

## Sonido (opcional, los videos se entregan sin audio)

Cada helper del motor emite un **evento semántico** con su tiempo exacto (`clic`, `dialogo`, `linea`, `clawd_salta`…), también los que van en silencio (`menu`, `spinner`, `arrastre`). `kit/sonido/motor_sonido.py` decide qué suena en cada uno (`PRESETS`), ralea lo que se amontona y mezcla con ganancia fija y techo de -1,5 dBTP. El mapa completo y los criterios están en la skill `videos-soporte/sonido.md`.

```bash
AUDIO=1 ./render.sh 03_safari                                   # + salida/03_safari_con_audio.mp4, _sfx.wav y .sonidos.json
P=../../kit/sonido/.venv/bin/python
$P ../../kit/sonido/calidad.py mezcla salida/03_safari_sfx.wav salida/03_safari.sonidos.json   # control de calidad
$P ../../kit/sonido/motor_sonido.py eventos                     # tabla evento → sonido
$P ../../kit/sonido/muestrario.py eventos --video               # audición: kit/sonido/muestrario/eventos.mp4 + índice .txt
$P ../../kit/sonido/motor_sonido.py vetar pop_3                 # "el pop 3 no"
```

En una escena: `Motor.iniciar("escena", fn, { silenciar: ["zoom"] })` calla un evento, `{ sonido: false }` los calla todos y `M.sonido(t, "pop", { db: -3 })` agrega uno a mano.
