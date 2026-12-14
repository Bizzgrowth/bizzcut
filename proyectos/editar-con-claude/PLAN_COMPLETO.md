# Plan completo · Reel "Editar con Claude" (v3)

Este plan **reemplaza todo lo anterior**, incluido `BRIEF_V3.md`. Las versiones v0 y v1 quedan como lo que **no** hay que hacer.

## 1. Meta
Un reel 9:16 de 22,8 s que provoque "¡buah!". Tiene que dar la sensación de que Claude editó a Dayanne, con todo el sabor de la referencia aprobada (@vibha.in.progress): la persona en el centro y alrededor de ella una edición pro, rápida, limpia y llena de recursos. No se acepta ningún efecto "por hacer".

**Por qué el usuario rechazó la v1**, y qué no se repite:
- "Editado por un niño".
- Efectos encima de la cara.
- Efectos rotos: una línea suelta, un cuadro a medio armar.
- Efectos que no correspondían a la palabra.
- Una sola toma de Dayanne.
- Sin la app de Claude.
- No se veían la cámara, montones de videos, los filtros ni los banners.
- La referencia se ignoró.

## 2. Referencia obligatoria
`/tmp/bizzcut-tmp/refs_vibha/preview.jpg` reúne 36 fórmulas.
- **Fórmulas que se usan aquí, en versión propia:**
  - texto gigante detrás de la persona;
  - visor de cámara;
  - checklist de Claude;
  - timeline AUTO-EDIT;
  - abanico de teléfonos;
  - muro de reels;
  - collage B/N con palabra de color detrás;
  - filtros con su etiqueta;
  - widgets de vidrio al lado de la cabeza;
  - caja de titular;
  - comentario de IG;
  - sello.
- **Licencia no comercial:** no se usa su código, sus textos, sus imágenes ni su marca ("CLAUDIT", "VIBHA", etc.).
- **Más referencias (opcional, máximo 20 min):** buscar 2–3 Shorts verticales de "Claude edits my reels" con el yt-dlp nuevo del proyecto (`.venv/bin/yt-dlp`), para estudiar el ritmo. Instagram no, porque pide sesión.

## 3. Material verificado
- **Voz:** `voz/voz_reel.mp3`, 22,4 s. Los tiempos por palabra están en `voz/voz_reel.json` y en la tabla de la sección 4. No hay sincronización de labios.
- **Tomas de Dayanne** (1920×1080, cámara del challenge). Se recortan a 9:16 centradas en ella:

  | Id | Archivo | Look |
  |---|---|---|
  | D1 | `ai_challenge/Dia_01/Camera Recording - Oct 30, 2026 (1).mp4` (468 s) | De día, ventana, suéter negro. |
  | D2 | `ai_challenge/Dia_02/Camera Recording - Oct 28, 2026.mp4` (595 s) | De día, ventana, negro. |
  | D3 | `ai_challenge/Dia_03/Camera Recording - Oct 30, 2026 (2).mp4` (328 s) | De día, camisa blanca. |
  | D4 | `ai_challenge/Dia_03/Camera Recording - Oct 30, 2026 (3).mp4` (469 s) | De noche, luz morada, blanco. |
  | D5 | `ai_challenge/Dia_04/Camera Recording - Oct 31, 2026.mp4` (948 s) | De noche, gafas. |
  | D6 | `ai_challenge/Dia_05/Camera Recording - Oct 31, 2026 (1).mp4` (801 s) | De noche, gafas, gestos. |

  - **Tramos sin hablar de D1**, ideales para planos de más de 1 s:
    - 2,3–3,6 s (ríe);
    - 4,4–5,05 s;
    - 6,0–7,2 s;
    - 54,2–56,9 s;
    - 57,2–58,0 s;
    - 465,4–467,7 s (gran sonrisa).
  - **Busca tramos así en D2–D6** con la transcripción (`kit/montaje/transcribir.py`) y los niveles de audio: huecos entre palabras de más de 0,6 s, con sonrisas o gestos.
  - **PROHIBIDO** que aparezca la persona que se ve al fondo, a la izquierda, en las tomas nocturnas (D4–D6). El recorte 9:16 centrado en ella la deja fuera: verifícalo en cada plano.
- **reel-studio** (`/home/dikay/Documentos/reel-studio`) es la herramienta principal.
  - Lee `AGENTS.md`, `docs/AI.md`, `.claude/skills/reel-edit/SKILL.md` (sus reglas son buenas: un gráfico a la vez, nunca tapar la cara, una transición por corte), `knowledge/recipes/` y `studio/templates/`.
  - **Motor:** `.venv/bin/python -m studio …`, con su servidor y MCP si hace falta.
  - **Matting:** `vendor/models/rvm_mobilenetv3.onnx` (`studio/matting.py`), y profundidad en `studio/depth.py`.
  - **Repo:** no hagas commits. Si cambias una plantilla, que sea una copia dentro del proyecto.
  - Su skill rechaza `whip` salvo que se pida por nombre: aquí **se pide** en los cortes indicados.
- **App de escritorio de Claude:** el componente `claude_web` de `ai_challenge/kit/componentes/componentes_web.py`, con estilos en `kit/estilos/base.css`.
  - Lleva el logo naranja de Claude.
  - Es **la app, nunca el terminal**.
- **Pipeline técnico de la v1**, reutilizable: `final/` (`montaje.py`, `plan.py`, `montaje.studio/`).
- **ElevenLabs:** SFX y música de fondo. La key se carga con `set -a; . ~/.config/elevenlabs.env; set +a` y nunca se imprime.

## 4. Guion de planos (tiempos exactos de la voz)
"Face-safe" significa la caja de la cara con un margen del 15 %: nada se cruza con ella.

| # | Tiempo | Voz | Imagen | Efecto principal | SFX (sutil) |
|---|---|---|---|---|---|
| S1 | 0,00–1,80 | "Este reel no lo edité yo," | D1 riendo (2,3–3,6 s), 9:16, gradación cálida | **Visor de cámara** (● REC, timecode que corre, esquinas de encuadre y batería). **"NO LO / EDITÉ / YO"** gigante **detrás** de ella con matting limpio: "NO LO" en 0,66, "EDITÉ" en 1,26 y "YO" en 1,50. Punch-in suave de 1,00 a 1,08. | obturador suave en 0,0 y golpe grave en 1,5 |
| S2 | 1,80–3,00 | "lo editó Claude." | **App de Claude** a pantalla completa en 9:16 | Whip de entrada en 1,80. Ventana con tilt 3D y cámara que avanza. El logo naranja late en "Claude" (2,48), con un saludo tipo "¿Qué editamos hoy?". | whoosh en 1,80 |
| S3 | 3,00–5,66 | "Le pasé esta toma en crudo, le dije qué quería" | App de Claude y carpeta del Finder | En "pasé" (3,20) se arrastra al chat una carpeta **"Tomas"** con **14 clips reales** de D1–D6 en miniatura. De 3,56 a 4,60 los adjuntos se abren en abanico con la insignia "14 videos". En "le dije" (4,80) se escribe el pedido: *"Edítalas como reel: cortes, subtítulos, zooms y transiciones, con el estilo de mi referencia"*. Se envía en 5,60. | soltar archivo en 3,3, tecleo muy suave y envío en 5,6 |
| S4 | 5,66–7,10 | "y me devolvió esto." | App de Claude respondiendo | Pasos con ✓ que salen en streaming: "Leyendo 14 tomas", "Cortando silencios", "Eligiendo las mejores". Las miniaturas se escanean con una línea de luz. En "devolvió" (6,24) aparece la tarjeta de video "reel_final.mp4". En "esto" (6,74) la tarjeta crece hasta pantalla completa con un zoom-through. | ding suave en 6,24 y whoosh en 6,9 |
| S5a | 7,10–8,05 | "Cortes," | D2 | **Timeline AUTO-EDIT** abajo, nunca sobre la cara: bloques rojos que se cortan y se juntan. Banner de vidrio al lado: "CORTES". | clic de tijera en 7,4 |
| S5b | 8,05–9,00 | "subtítulos," | D3 | **Subtítulo karaoke** grande debajo de la barbilla, palabra por palabra. Banner "SUBTÍTULOS". | pop en 8,2 |
| S5c | 9,00–9,55 | "zooms y" | D5 | **Crash zoom** en "zooms" (9,04) con blur radial. Banner "ZOOMS". | impacto suave en 9,04 |
| S5d | 9,55–10,30 | "transiciones." | D6, luego D1 | **Whip/zoom-through** real entre las dos tomas en 9,9. Banner "TRANSICIONES". Un widget de vidrio al lado lleva el progreso 1/4…4/4 durante todo el S5. | whoosh en 9,9 |
| S6 | 10,30–13,40 | "Le mostré un reel que me gusta y copió su estilo." | D4 y tarjetas | En "mostré" (10,64) un **abanico de 5 teléfonos** con reels "de referencia" (clips suyos con looks distintos) entra por debajo o al lado de ella. En "reel" (11,14) una tarjeta se eleva con la etiqueta "REFERENCIA". En "copió" (12,34) una **pantalla dividida**: arriba la referencia, abajo su toma cruda. En "estilo" (12,94) un barrido aplica el look a su toma. Entre 12,3 y 13,3 los chips de **filtro** cambian sobre ella: MOODY → B/N → CINE CÁLIDO → DUOTONO, cada uno visible un instante. | swish de tarjeta en 10,7 y clic de filtro suave en cada cambio |
| S7 | 13,40–15,14 | "Tiene más de 80 efectos" | Muro de clips | **Muro de 24 o más clips de Dayanne**, cada uno con un efecto o filtro distinto y en movimiento. La cámara se aleja y revela el muro. En "80" (14,22) el contador crece a **"80+"** y en "efectos" (14,60) aparece "EFECTOS" debajo. | tic-tic del contador y golpe suave en 14,22 |
| S8 | 15,14–17,40 | "y yo no abrí ni una sola app de edición." | D5 o D6 en B/N | **Collage B/N** con **"0 APPS"** naranja gigante **detrás** de ella (matting), que entra en "ni una sola" (15,80–16,54). Al lado, nunca encima, 3 íconos genéricos de editor (timeline, claqueta y tijera, sin marcas) que reciben una ✕ roja o una barra de desinstalación en "app" (16,54). | glitch suave en 16,54 |
| S9 | 17,40–20,70 | "Y antes de entregármelo, lo revisa cuadro por cuadro." | App de Claude | Mensaje "Revisando 669 cuadros…" sobre una **hoja de fotogramas** del propio reel. En "cuadro por cuadro" (19,40–20,54) un barrido de ✓ verdes recorre los cuadros. En 20,30 cae el sello **APROBADO**, dentro de la app. | tic suave por fila y sello en 20,3 |
| S10 | 20,70–22,80 | "Comenta REEL y te lo envío." | D1 con su gran sonrisa (465,4–467,7 s) | Caja de titular **"COMENTA «REEL»"** arriba de la cabeza, en la franja de 270–520 px. Caja de comentario de IG **al lado o abajo**, nunca sobre la cara: avatar genérico "M", usuario "@marce.design", escribe "REEL" y se publica en 21,10. En 22,00 llega la respuesta "Te lo envío por DM ✓". El último cuadro debe enlazar bien con el primero para que el reel se repita en bucle. | pop en 21,1 y en 22,0 |

**Música:** un beat moderno suave (house/lo-fi de 110–120 bpm, 25 s, instrumental) generado con ElevenLabs, que va 18 dB por debajo de la voz y baja cuando ella habla.
**Mezcla:** la voz a −14 LUFS. Los SFX, 12–18 dB por debajo de la voz y fuera de las palabras cuando se pueda.

## 5. Reglas de calidad (sin excepciones)
1. **Face-safe.** Detecta la cara en cada cuadro (mediapipe, o lo que tenga reel-studio) y suaviza la caja.
   - Nada se cruza con ella.
   - Sobre la cara solo pueden ir filtros de color y texto **detrás**.
   - El matting tiene que verse limpio: sin halo, sin borde duro y sin agujeros en el pelo. Si falla, cambia de toma.
2. **Nada roto.** Revisa cada efecto a resolución completa en su primer cuadro, el del medio y el último. No se aceptan:
   - líneas sueltas;
   - cuadros a medio armar;
   - textos cortados o desbordados;
   - cuadros negros o blancos;
   - más del 30 % de zona vacía entre los 270 y los 1440 px.
3. **Uno a la vez.** Un solo efecto protagonista: entra limpio, se lee y sale limpio.
4. **En su palabra.** Cada efecto ilustra lo que suena en ese momento, con una tolerancia de ±80 ms.
5. **Calidad visual.**
   - Tipografía pesada y moderna, como Montserrat Black o una sans condensada de licencia libre.
   - Textos en español, sin marcas de terceros.
   - Gradación pro (cálida de día; en la noche, que el morado quede elegante).
   - Movimiento constante y cortes cada 0,5–1 s.
6. **Zonas seguras de Reels:**
   - textos clave entre los 270 y los 1440 px de alto;
   - nada importante a la derecha de los 940 px en la franja baja.

## 6. Equipo y división del trabajo
**Agente A, "app-claude".** Hace las escenas de la app de Claude: S2, S3, S4 y S9.
- Formato: HTML/GSAP a 1080×1920 y 30 fps, a partir de `claude_web`.
- Las miniaturas de los 14 clips y la hoja de fotogramas salen de fotogramas reales de D1–D6. Las extrae él mismo con ffmpeg.
- Tiempos absolutos de la voz: cada escena lleva su tramo exacto de la tabla.
- Render con `render.js` bajo el lock.
- Salida: `escenas_app/salida/S2.mp4` … `S9.mp4`, a pantalla completa y sin audio.
- Antes de renderizar, fotos clave en `escenas_app/fotos/`.

**Agente B, "montaje-efectos".** Hace todo lo demás:
- la selección y los recortes de las tomas D1–D6;
- el matting y los efectos con reel-studio para S1, S5, S6, S7, S8 y S10;
- la música y los SFX;
- el **montaje final**, en el que integra las escenas de A desde `escenas_app/salida/`.

Mientras A no termine, B usa marcadores de posición en esos tramos y sigue con lo suyo. El coordinador le avisa a B cuando lleguen.

**Coordinador:** revisa los storyboards y la hoja final. Es el único que habla con el usuario.

## 7. Proceso y controles
1. **Control 1, storyboard.** Cada agente entrega fotos a resolución completa en los momentos clave de sus planos, con una copia de control que dibuja la caja de la cara (B). Las guarda en `salida/storyboard_v3/`, con los nombres `S1_*.png`, etc. **Avisa y sigue trabajando** en la preparación mientras el coordinador revisa; no renderiza el video final sin el OK.
2. **Control 2, render.**
   - Todo se renderiza con `/home/dikay/Documentos/bizzcut/challenge/kit/herramientas/render.js --workers 1`, bajo `flock /tmp/bizzcut-rend.lock`. **Nunca** HyperFrames con GPU.
   - Cada plano renderizado se revisa con una tira de 4 fotos por segundo.
3. **Control 3, final.**
   - Salida: `salida/editar_con_claude.mp4`, en H.264 nivel 4.0, BT.709 y 1080×1920 a 30 fps.
   - Revisa una hoja de 2 fotos por segundo, haz el escaneo de cuadros en blanco o negro y comprueba automáticamente que la capa de gráficos no se cruce con la caja de la cara.
   - Arregla todo antes de avisar.
4. **Rutas:** la v1 ya está guardada como `salida/editar_con_claude_v1.mp4` y no se pisa. Nada va a Descargas. No hay commits.
