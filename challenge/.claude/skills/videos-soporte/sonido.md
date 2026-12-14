# Sonido de los videos de soporte (motor de efectos del kit)

Son efectos de **editor profesional**: sonidos de interfaz diseñados (Boom Library, Epic Stock Media) y teclas reales. Van **sincronizados al fotograma**, porque las mismas funciones del motor de animación emiten el evento con su tiempo exacto. **Sin música** (la decide Dayanne en la edición) y, por ahora, los videos se entregan **sin audio**: la versión `_con_audio` es opcional y solo sale con `AUDIO=1`.

## Uso rápido
- **Escenas con el motor:** `AUDIO=1 ./render.sh` (o `AUDIO=1 ./render.sh 03_safari`). Por cada escena salen, además del MP4 mudo de siempre:
  - `salida/NN_nombre_con_audio.mp4`;
  - `_sfx.wav`, la pista sola para el editor;
  - `.sonidos.json`, la hoja de eventos.
- **Control de calidad antes de entregar:**
  - `kit/sonido/.venv/bin/python kit/sonido/calidad.py mezcla salida/NN_nombre_sfx.wav salida/NN_nombre.sonidos.json`;
  - si algo falla, sale con código 1.
- **Escenas que no usan el motor** (como el hook del Día 1): se escribe la hoja de eventos a mano, con los mismos nombres de evento. El ejemplo es `kit/ejemplos/dia-01/sonido_hook.py`. Para mezclar:
  - `kit/sonido/.venv/bin/python kit/sonido/motor_sonido.py mezclar cues.json DUR out.wav --video in.mp4 --salida out_con_audio.mp4`;
  - opciones: `--informe` (qué raleó y por qué) y `--stems dir` (una pista por bus para el editor).
- **Apagar o ajustar en una escena:**
  - `Motor.iniciar("escena", fn, { sonido: false })` apaga todos los automáticos (los manuales siguen);
  - `{ silenciar: ["zoom", "linea"] }` apaga solo esos eventos.
- **Manual:** `M.sonido(t, "pop", { db: -3, tono: 0.5, pan: 0.3 })`. Acepta un evento o un tipo del banco. Una serie diseñada (cascada o contador hecho a mano) lleva `{ serie: true }`.

## Cómo funciona
1. **Eventos semánticos.** Cada helper del motor emite lo que pasa en pantalla ("clic", "dialogo", "linea", "clawd_salta"…), **también lo que va en silencio** ("menu", "spinner", "arrastre").
2. **PRESETS** (`kit/sonido/motor_sonido.py`) dicen qué suena en cada evento, a qué nivel, o si va en silencio.
   - Así se cambia un sonido para todos los videos sin tocar escenas.
   - Tabla actual: `motor_sonido.py eventos`.
3. **Raleo** (anti-ametralladora):
   - separación mínima por tipo;
   - fatiga: el mismo tipo repetido en menos de 0,7 s baja 1 dB por repetición, hasta -4;
   - enmascarado: un evento más importante a menos de 90 ms baja 6 dB al otro, y un flick de movimiento a menos de 150 ms de algo más importante se descarta;
   - densidad: como mucho 3 sonidos sueltos en 300 ms;
   - tramos de tecleo pegados se unen en uno;
   - las series diseñadas y los gestos de varios sonidos (doble clic, ⌘V) no se ralean por dentro, y una serie no tapa a nadie.
4. **Buses** (ui, aparicion, accion, objeto, movimiento, personaje, teclado): `BUSES` sube o baja una familia entera; `--stems` las exporta por separado.
5. **Máster:**
   - pasa-altos de 35 Hz;
   - compresión suave;
   - **ganancia fija calibrada** (+20 dB: el mismo clic suena igual en todos los videos, nunca se normaliza por clip);
   - techo de -1,5 dBTP medido a 4x, con limitador solo si hace falta;
   - fundidos de 10 ms.

## Mapa componente → sonido (lo emite el motor automáticamente)
Nivel relativo antes del máster (más alto = más presente). Jerarquía: clic > pop, ventana, envío, copiar, aceptar > íconos, archivo, soltar, Clawd > tic, éxito, listo, error > línea, flicks > teclado.

| Acción en pantalla | Helper del motor | Evento | Suena | Nivel |
|---|---|---|---|---|
| Clic izquierdo | `clic` | clic | clic de UI seco (Boom/Epic) | -10 |
| Clic derecho | `clicDerecho` | clic_derecho | clic, 1 dB más suave | -11 |
| Doble clic | `dobleClic` | doble_clic | dos clics; el segundo, -2 dB | -10/-12 |
| Mover el cursor, pasar por encima, flecha ↔ mano | `curTo`, `mano` | mano | **silencio** | — |
| Escribir | `type` | escribir | cama continua de tecleo real | -29 |
| Pegar (⌘V) | `pegar` | atajo | dos teclas reales: ⌘, y V cuando aparece el texto | -20/-17 |
| Enter (ejecutar o mandar) | `enter` | enter | una tecla real, algo más presente | -14 |
| Abrir menú | `menu` | menu | **silencio** (lo carga el clic) | — |
| Resaltar ítem de menú | `resaltar` | menu_item | **silencio** | — |
| Seleccionar fila o ícono | `seleccionar` | seleccion | **silencio** (lo carga el clic) | — |
| Aparece un diálogo u hoja | `dialogo` | dialogo | "ventana": burbuja suave, sin whoosh | -13 |
| Cerrar diálogo, menú o popover | `cerrar` | cerrar | **silencio** | — |
| Algo aparece (tarjeta, chip) | `pop` | pop | pop corto (Epic UI Pop) | -12 |
| Salida de terminal por líneas | `lineas` | linea | tic diminuto, con raleo (140 ms o más entre líneas) | -27 |
| Claude Code pensando (spinner) | `spin` | spinner | **silencio**: suena lo que llega después | — |
| Llega la respuesta | `respuesta` | respuesta | pop suave | -18 |
| Permiso aceptado | `permiso` | permiso | confirmación corta (Boom "I Like") | -15 |
| Archivo creado o que aparece | `archivo` | archivo | "select" brillante y corto | -15 |
| Zoom de cámara grande (0,3 de escala o más) | `cam`, `camL`, `camReset` | zoom | flick de aire de 110 ms | -32 |
| Zoom chico | ídem | zoom_suave | **silencio** | — |
| Cambiar de app | `cambiarApp` | cambiar_app | flick de aire | -27 |
| Safari cargando | `cargar` | carga | **silencio** | — |
| Descarga en progreso | `descarga` | descarga | **silencio** (lo carga el clic) | — |
| Descarga completa | `descarga` (al final) | descarga_lista | "listo": cristal corto | -17 |
| Tomar un ícono para arrastrar | `arrastrar` (inicio) | agarrar | pick-up suave | -20 |
| El trayecto del arrastre | `arrastrar` | arrastre | **silencio** (un whoosh sonaba a arrastre) | — |
| Soltar en el destino | `arrastrar` (llegada) | soltar | "lock" de pieza que encaja | -15 |
| Contador | `contador` | contador | tic que sube de tono (serie) | -15 |
| Logro grande o error | `exito`, `error` | exito / error | afirmación seca / negación suave (nunca alarma) | -15 / -17 |
| Clawd aterriza | `aterriza` | clawd_aterriza | cae en silencio y se apoya ("pose") | -12 |
| Clawd salta | `salta` | clawd_salta + clawd_apoya | plop aprobado, y se apoya suave | -14 / -16 |
| Clawd camina, parpadea, flota, piensa | `walk`, `blink`, `bob`, `spin` | clawd_* | **silencio** | — |
| Mostrar u ocultar algo genérico | `fin`, `fout`, `up`, `on`, `off`, `clase` | (ninguno) | silencio; si hace falta, `M.sonido` | — |

**Por qué hay tanto silencio:** la guía de sonido de Material Design dice que el silencio es parte del diseño y que hay que limitar la frecuencia de los sonidos decorativos para no cansar. Si el clic ya cuenta que se abrió un menú, un segundo sonido solo ensucia. Lo mismo pasa con el cursor, los hovers, los spinners y las barras de carga.

## Criterios (investigación aplicada)
- **Corto y seco.** Los clics y las teclas duran entre 30 y 150 ms; los avisos, hasta unos 300 ms. Sin delay ni reverb (regla de Jonathan). Fuente: guía de UI sounds de Violet Recording.
- **Variación sin cambiar el carácter:**
  - un sonido idéntico repetido cansa;
  - el mezclador rota variantes (nunca la misma dos veces seguidas) y aplica micro-variación de nivel y paneo;
  - el tono varía 0 a 0,2 semitonos, siempre con soxr.
- **Debajo de la voz:**
  - la voz se mezcla alrededor de -16 LUFS;
  - los efectos quedan 10 a 15 dB por debajo: el hook da -26 LUFS integrado y -20 LUFS como máximo en 3 s;
  - pico real por debajo de -1 dBTP, como pide YouTube (aquí -1,5).
- **Jerarquía clara:** cada tipo tiene prioridad (`prio`) y lo importante tapa lo decorativo, nunca al revés.
- **Densidad:** más de 8 sonidos sueltos por segundo es ametralladora (lo marca `calidad.py`); las series diseñadas como el contador se cuentan como un solo gesto.
- **El sonido nunca es el único que informa:** todo lo que suena también se ve, así que el video funciona mudo, que es como se entrega.

## Banco (`kit/sonido/banco/`)
Se rehace con `kit/sonido/.venv/bin/python kit/sonido/motor_sonido.py banco`, con el disco de librerías montado. Para mezclar no hace falta el disco: el banco ya procesado queda en el kit. `banco/ORIGEN.json` dice de qué archivo y variación sale cada sonido.

| Tipo | Fuente | Uso |
|---|---|---|
| clic | Boom · CLICK Shutter Pop y Tacky, Epic · Item Click 2 | clics de cursor |
| tecla | 5 teclas aisladas de una grabación real de laptop (CC0, rylandbrooks), cada una con su cola | Enter, ⌘V |
| linea | Epic · Accent Small B/C | líneas de terminal |
| tic | Epic · Button 01/02 e Item Click 1 | contador |
| pop | Epic · UI Pop B 01/03/04 y UI Pop 04 | algo aparece |
| ventana | Epic · UI Bubble 02 | diálogos, ventanas y hojas |
| icono | Boom · POP UP Classic Call (3 variaciones, sin cambio de tono) | íconos o tarjetas en fila |
| archivo | Epic · Item Select 01/03 y Select Bubble 03 | archivo creado |
| envio | Boom · MATCH Bubble Blop | enviar un mensaje |
| copiar | Epic · Accent Bubble 01 | copiar |
| aceptar | Boom · CONFIRM I Like | permiso aceptado |
| listo | Boom · MATCH Crystal Drop | descarga completa |
| exito | Epic · Affirmation Positive y Dry Metal | logro |
| error | Epic · Affirmation Negative, Boom · DENY No Way y Nobody Home | error suave |
| zap | Boom · ZAP Power Up | energía |
| agarrar | Epic · Item Pick Up/Down Small 1 y 3 | tomar un ícono |
| soltar | Epic · Lock Small 01/02 y Lock Medium 01 | soltar en el destino |
| whip | flick de 110 ms de Boom Swiftrush (más de 2,5 kHz, caída exponencial) | zooms grandes, cambio de app |
| whoosh | flick de 220 ms de Boom Rush Ripple y Wind Slash | transición grande |
| salto | Boom · CLICK Plop Star (variación 3) | Clawd despega |
| pose | Epic · Item Pick Up/Down Small 2 y Medium 3 | Clawd se apoya |
| aterriza | Epic · Menu Impact 01/02 | "bombeo" de una carpeta |
| teclado | grabación real y seca de MacBook Air (CC0), con compuerta rápida | cama de tecleo |

**Regla:** un mismo sonido de librería no se usa en dos tipos. El banco anterior tenía "pop" repetido con "icono" y con "copiar"; ya está corregido, y `motor_sonido.py banco` y `calidad.py banco` avisan si vuelve a pasar.

## Muestrario: elegir de oído
Archivos en `kit/sonido/muestrario/`. Cada sonido suena solo, en un casillero de 1 s, al mismo nivel que tendría en un video. El `.txt` es el índice: número, segundo, sonido y archivo de origen.

```bash
P=kit/sonido/.venv/bin/python
$P kit/sonido/muestrario.py banco                 # un WAV por tipo + todo.wav
$P kit/sonido/muestrario.py eventos --video       # cada evento del motor con su sonido o su silencio (MP4 con el número en pantalla)
$P kit/sonido/muestrario.py candidatos soltar "/media/dikay/Archivos/Sounds/Epic*/**/Puzzle_Game_Lock_*.wav"   # alternativas
$P kit/sonido/motor_sonido.py vetar pop_3         # "el pop 3 no": sale de la mezcla y no vuelve al reconstruir el banco
$P kit/sonido/motor_sonido.py desvetar pop_3
```
- El MP4 se renderiza con `render.js` (GPU por Vulkan, nivel 4.0). Nunca se abre en un reproductor para revisarlo.
- Para cambiar un sonido por un candidato: pon el archivo en `RECETA` y reconstruye el banco.
- Para que un evento suene o calle: cámbialo en `PRESETS`.

## Control de calidad (`kit/sonido/calidad.py`)
- **`calidad.py banco`**, por cada one-shot:
  - seco (`ecos=0`, cola por debajo de -50 dB antes de 450 ms);
  - **un solo sonido** (salvo `TEXTURA_APROBADA`: el plop de salto, aprobado de oído);
  - pico por debajo de -1 dBFS;
  - graves por debajo de 300 Hz bajo el límite del tipo (clic y tic 5 %, tecla 8 %);
  - menos de -15 dB de energía por encima de 15 kHz ("pica");
  - fundidos limpios y sin DC;
  - whip y whoosh tienen que ser flick (pico al principio) y sin silbido;
  - ningún origen repetido entre tipos;
  - además, una prueba del remuestreo de tono: soxr, sin imágenes de aliasing (da -121 dB).
- **`calidad.py mezcla pista.wav [cues.json]`:**
  - pico real de -1,5 dBTP o menos, sin clipping;
  - ningún tramo de 3 s por encima de -20 LUFS;
  - agudos bajo control;
  - densidad de 8 sonidos sueltos por segundo o menos;
  - fundidos;
  - **sincronía:** el pico de cada sonido contra su cue (el hook da 1 ms de mediana y el 100 % dentro de un fotograma).
- Para revisar sin oír: espectrograma con `ffmpeg -lavfi showspectrumpic` (sin franjas graves en clics y teclas, sin rayas horizontales en los flicks, sin colas largas).

## Criterio de ingeniero (lo que Jonathan rechazó y por qué)
- **"Golpe de mesa":** un clic con energía debajo de 300 Hz (el trackpad anterior tenía un 77 % de graves). Todo clic, tecla o tic lleva `HP(f)` de 18 dB/oct.
- **Foley de objetos (papel, tarjeta, almohada):** suena a "arrastre" o a "papel". Un editor usa **UI diseñada** para interfaces y motion graphics. Por eso el banco sale de Boom/Epic. La única grabación real es la del teclado, que es justamente lo que se ve.
- **Tecleo "cortado":** pasaba porque recortaba cada tecla a 70–85 ms y le mataba la cola.
  - La escritura va como **cama continua**, con fundidos de 40 y 90 ms.
  - Las teclas sueltas (Enter, ⌘V) se eligen **aisladas** en la grabación y se cortan donde la cola cae a -45 dB.
- **Sonidos de kit:** nunca uses el archivo entero. `variaciones.py` los separa y `calidad.py banco` verifica que cada archivo tenga un solo sonido.
- **SIN delay ni reverb:** `secar()` corta cada sonido antes de su primer eco (rebote de 6 dB o más, por encima de -30 dB, al menos 25 ms después del golpe) y antes de que la cola baje de -50 dB, con fundido exponencial. Si un sonido tiene ecos por diseño (el Check de Boom, el DENY No, el CONFIRM Pass), se reemplaza.
- **Movimiento de items: FLICK, nunca swell.**
  - Un whoosh que crece suena a arrastre.
  - El arrastre de íconos ahora va **en silencio**, marcando solo el agarre y la llegada.
  - Los zooms grandes llevan un flick casi subliminal (-32), y un flick que choca con un clic se descarta.
- **Cada acción con su sonido:** enviar, copiar, ventana, íconos, archivo, permiso, listo, salto y apoyo tienen su propio tipo.
- **Cambios de tono:** siempre con soxr (`librosa.resample`, `soxr_hq`). La interpolación lineal genera aliasing y suena a **raspado**. Los cambios se mantienen mínimos.
- **"Chirrear" o "picar":**
  - el pasa-bajos de pedalboard es de 6 dB/oct y casi no filtraba;
  - ahora `LP(f)` es de 12 dB/oct en todo el banco (11 kHz en éxito y zap, que son metálicos);
  - los whooshes con tono silban, por eso los flicks son de aire sin tono.
- **Fundidos:** entrada senoidal de 1 a 4 ms (sin clic digital), salida exponencial y 10 ms al inicio y al final del clip.
- **Sin clipping:** ganancia de máster fija y calibrada, compresor suave, limitador solo si hace falta y techo de -1,5 dBTP.
- **Nada de música** en los clips.

## Agregar o cambiar sonidos
1. Busca primero en las librerías de Jonathan (`/media/dikay/Archivos/Sounds`); el metadata de Boom (`00_Casual_UI_DS_Metadata.xlsx`) describe cada archivo. Si no está, en Openverse con licencia CC0, y anótalo en `CREDITOS.json`.
2. Explóralo: `kit/sonido/.venv/bin/python kit/sonido/explorar.py "<archivo o glob>"`. Por variación te da duración, brillo, graves, ecos, cuántos sonidos trae y tonalidad.
3. Escúchalo procesado: `muestrario.py candidatos <tipo> "<glob>"`.
4. Agrégalo a `RECETA` (y su nivel a `PERFIL`, y su evento a `PRESETS` si es nuevo), reconstruye con `motor_sonido.py banco` y pasa `calidad.py banco`.
