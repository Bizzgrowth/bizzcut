# Reel "Editar con Claude" · brief único v3

Este es el **único** brief. Todo lo anterior (mensajes, guiones viejos, versiones v0 y v1) queda anulado.

## Objetivo
Reel vertical de 1080×1920 a 30 fps, de unos 22 s, para las redes de Dayanne (IG/TikTok). Tiene que verse **cool, wow, de nivel pro** y promocional. El usuario rechazó la v1 (`salida/editar_con_claude_v1.mp4`) porque:
- parecía "editado por un niño";
- tenía efectos encima de la cara;
- tenía efectos rotos;
- tenía efectos fuera de lugar;
- usaba una sola toma;
- no salía la app de Claude;
- no se veían la cámara, muchos videos, los filtros ni los banners;
- no se usó la referencia.

## Referencia: hay que seguirla, es lo que el usuario aprobó
`/tmp/bizzcut-tmp/refs_vibha/preview.jpg` es una hoja con 36 efectos de @vibha.in.progress. Estúdiala antes de empezar.

**Esencia:** la persona habla a cámara y alrededor de ella pasan widgets de vidrio junto a la cabeza, reels en órbita, un abanico de teléfonos, un muro de reels, un collage rojo/B/N, una portada de revista, un timeline "AUTO-EDIT", un checklist "Claude está editando tu clip", cajas de titular, banners y un comentario de IG.

**Licencia:** su repo es *no comercial*. No se usa su código, sus textos ni sus imágenes: se hacen **versiones propias** de las fórmulas.

## Material
- **Voz:** `voz/voz_reel.mp3` (22,4 s, voz clonada de Dayanne). Es la narración y **no** se sincronizan labios.
- **Guion:** está en `guion.md`. Cierra con "Comenta REEL y te lo envío."
- **Tomas de Dayanne:** de **varios días**, con distintas ropas y lugares. Las fuentes están en `/home/dikay/Documentos/bizzcut/challenge/Dia_0N/` y los medios se encuentran con `filmcraft-cli --project Dia_0N/Dia_0N.fcproj inspect project`.
  - **Del Día 1, tramos sin hablar** (son los mejores para planos largos):
    - 2,3–3,6 s (ríe);
    - 4,4–5,05 s;
    - 6,0–7,2 s;
    - 54,2–56,9 s;
    - 57,2–58,0 s;
    - 465,4–467,7 s (gran sonrisa).
  - Como no hay sincronización de labios, cuando hable en pantalla, corta cada 0,5–1 s.
  - No uses `gyg` ni nada de clientes.
- **reel-studio** (`/home/dikay/Documentos/reel-studio`) es la herramienta principal. Lee su `AGENTS.md`, `docs/AI.md` y `.claude/skills/reel-edit`.
  - **Recetas** (`knowledge/recipes/`): `title-behind-an-object`, `checklist`, `countdown`, `comment-answered`, `before-after`, `kinetic-hook`, `edit-in-a-style`, `depth-cards`, `split-screen`, `stat-punch`, `end-card-cta`, `keyword-callouts`.
  - **Plantillas** (`studio/templates/`): `hook-orbit-refs`, `stat-punch`, `cta-follow`, `list-3-points`.
  - **Motor:** `python -m studio` con `.venv/bin/python`, que trae matting, grade, motion y sound.
  - **Matting:** el modelo es `vendor/models/rvm_mobilenetv3.onnx`.
  - **Reglas del repo:** no hagas commits. Si necesitas cambiar una plantilla, cópiala al proyecto.
- **El pipeline de la v1 sirve de base técnica**, no estética. Está en `final/` (`montaje.py`, `plan.py`, `montaje.studio/`).
- **App de escritorio de Claude:** adapta el componente `claude_web` de `/home/dikay/Documentos/bizzcut/challenge/kit/componentes/componentes_web.py`, con sus estilos en `kit/estilos/base.css`.
  - Lleva barra lateral, el **logo naranja de Claude** y la caja de mensaje con el clip.
  - Es una escena HTML/GSAP propia que se renderiza con `render.js --alfa` y se compone encima.
  - Es la **app, nunca el terminal**.
- **Sonido:** SFX **sutiles**, 12–18 dB por debajo de la voz y en las pausas, nunca tapando palabras. Si falta un sonido, o hace falta un beat suave de fondo, se genera con ElevenLabs. La key se carga con `set -a; . ~/.config/elevenlabs.env; set +a` y nunca se imprime. La voz queda a −14 LUFS.

## Storyboard sobre la voz
Ajusta los tiempos con la transcripción de `voz_reel.mp3`, que puedes obtener con `kit/montaje/transcribir.py`.

1. **"Este reel no lo edité yo"**
   - Dayanne con visor de cámara: ● REC, timecode y esquinas de encuadre.
   - "NO LO EDITÉ YO" gigante **detrás** de ella, con matting limpio.
2. **"Lo editó Claude"**
   - Whip a la **app de Claude** a pantalla completa en 9:16, con tilt 3D y cámara que se mueve.
   - Se ven el logo naranja y el saludo.
3. **"Le pasé esta toma en crudo, le dije qué quería…"**
   - Una carpeta "Tomas" con 12 o más clips reales de ella, de distintos días, se arrastra al chat.
   - Los adjuntos se apilan, se escribe el pedido y se envía.
4. **"y me devolvió esto:"**
   - Claude responde con pasos y las miniaturas se escanean una por una: "Leyendo 14 tomas…", "Cortando silencios ✓".
   - El reel sale de la app con un whip hacia la edición.
5. **"cortes, subtítulos, zooms y transiciones"**: una demostración limpia por palabra, con tomas de distintos días.
   - **CORTES:** timeline AUTO-EDIT.
   - **SUBTÍTULOS:** karaoke grande.
   - **ZOOMS:** crash zoom.
   - **TRANSICIONES:** whip entre días.
6. **"Le mostré un reel que me gusta y copió su estilo"**
   - Abanico de teléfonos con "referencias" (tomas suyas estilizadas). Se elige una.
   - Pantalla dividida en la que su toma adopta el estilo.
   - Filtros **visibles** que cambian, cada uno con su etiqueta: moody, B/N, película cálida, duotono.
7. **"Tiene más de ochenta efectos"**
   - Muro con decenas de clips suyos, cada uno con un efecto distinto.
   - Contador "80+" con "EFECTOS" debajo.
8. **"y yo no abrí ni una sola app de edición"**
   - Collage B/N con un "0 APPS" gigante **detrás** de ella.
   - Íconos genéricos de editor, sin marcas, que se tachan o desinstalan **al lado** de ella.
9. **"Y antes de entregármelo, lo revisa cuadro por cuadro"**
   - En la app de Claude, una hoja de fotogramas con ✓ que se barren.
   - Termina con el sello APROBADO.
10. **"Comenta REEL y te lo envío"**
    - Dayanne sonriendo, sin hablar, y la caja de titular **"COMENTA «REEL»"**.
    - Un comentario de IG que se publica: avatar genérico "M", "@marce.design" y "REEL".
    - Respuesta: "Te lo envío por DM ✓".

## Reglas duras (se verifican antes de renderizar)
1. **La cara es intocable.** Detecta la caja de la cara en cada fotograma y añade un margen del 15 %. Nada se cruza con esa caja: ni texto, ni widget, ni banner, ni sello, ni comentario.
   - Sobre ella solo van filtros de color o textos **detrás** con matting limpio: sin halo, sin bordes y sin cortes en el pelo.
   - Si el matting falla en una toma, cambia la toma.
2. **Nada roto.** Cada efecto se revisa a resolución completa en su primer cuadro, en el del medio y en el último. No puede haber:
   - líneas sueltas;
   - cuadros a medio armar;
   - textos cortados o desbordados;
   - cuadros negros o blancos;
   - zonas vacías de más del 30 % entre los 270 y los 1440 px.
3. **Cada efecto en su sitio.** El efecto ilustra la palabra que suena en ese momento. Nada decorativo al azar.
4. **Uno a la vez.** Un solo efecto protagonista: entra limpio, se lee y sale limpio.
5. **Composición como en la referencia.** Con widgets o banners, ella queda a un lado o abajo y el gráfico ocupa el espacio libre.
6. **Movimiento y ritmo.** Movimiento constante y cortes cada 0,5–1 s. Gradación cálida y pro.
7. **Textos y nombres.** Todos los textos van en español. No aparece ninguna marca de terceros.

## Proceso
1. **Storyboard primero.** Haz una foto a resolución completa por cada una de las 10 frases, más una copia de control con la caja de la cara dibujada.
   - Guárdalas en `salida/storyboard_v3/`.
   - **Detente y avísame**: el coordinador lo revisa antes de renderizar.
2. **Render, con el OK del coordinador.**
   - Usa `/home/dikay/Documentos/bizzcut/challenge/kit/herramientas/render.js --workers 1` bajo `flock /tmp/bizzcut-rend.lock`. **Nunca** HyperFrames con GPU.
   - Salida en H.264 nivel 4.0, BT.709.
3. **Revisión del video.**
   - Haz una hoja de 2 fotos por segundo y arregla todo lo que encuentres.
   - Entrega `salida/editar_con_claude.mp4`. La v1 ya está guardada como `_v1`, no la pises.
4. **Nada en Descargas.** No hagas commits.
