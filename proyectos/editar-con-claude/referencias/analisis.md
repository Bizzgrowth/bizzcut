# Reel "Cómo editamos videos con Claude": referencias y guion (Fase A)

## 1. Referencias descargadas

Todas están en esta carpeta, con su `.info.json`. Las 8 que analicé a fondo están marcadas con ●.

| # | Archivo | Qué es | Fecha | Vistas |
|---|---|---|---|---|
| ● 01 | `01_en0GuyhieQk.mp4` | Claude: *Introducing Claude Dashboards and Claude Motion* (82 s) | oct 2026 | 1,55 M |
| ● 02 | `02_guv2-EoGUXw.mp4` | Google: *How to edit & create videos with Gemini Omni* (88 s) | may 2026 | 22,9 M |
| 03 | `03_pDZcScnZ8Zc.mp4` | Animación cinematográfica con Claude Code + Remotion (30 s) | oct 2026 | 14 k |
| 04 | `04_iShab28B_ak.mp4` | Motion de lanzamiento con Claude Code + Remotion (36 s) | jul 2026 | 4,7 k |
| ● 05 | `05_09DB0Wr071U.mp4` | Anuncio de HyperFrames: "Claude Code made this launch video" (50 s) | abr 2026 | 19 k |
| ● 06 | `06_Fksq7RMrpVY.mp4` | ChatCut: "ChatGPT is now a full video editor" (55 s) | jul 2026 | 40 k |
| ● 07 | `07_0iue8nTrGIw.mp4` | *Introducing HyperFrames Studio* (81 s) | nov 2026 | 4,2 k |
| 08 | `08_iQq8xo6Xc2Q.mp4` | En español: recorrido inmobiliario con Claude + Higgsfield (43 s) | ago 2026 | 6,4 k |
| ● 09 | `09_xOhh274Ayac_gancho.mp4` | MoSidd: *I Made This Viral Reel Using ONLY Remotion & Claude Code* (primeros 50 s) | jul 2026 | 170 k |
| ● 10 | `10_HzXD4GVqXwM_gancho.mp4` | Peverelli: *I Fully Automated My Video Editing Using Claude Code* (primeros 50 s) | oct 2026 | 1,13 M |
| 11 | `11_7wuYBfE131U_gancho.mp4` | MoSidd: explicativo estilo Vox con Claude Code (primeros 50 s) | jun 2026 | 305 k |
| ● 12 | `12_tYBXBUG0g0g_gancho.mp4` | Jack Roberts: *Claude Video Editing is So Good… It Feels Illegal* (primeros 50 s) | nov 2026 | 130 k |

**Limitación.** La búsqueda de yt-dlp en YouTube no devuelve Shorts. TikTok no se puede buscar con yt-dlp, e Instagram pide sesión; no usé cookies. Por eso todas las referencias son horizontales. Para los videos largos más virales (09–12) bajé solo los primeros 50 s, porque ahí está el gancho de reel. Lo que copiamos es la **forma**, que funciona igual en 9:16.

## 2. Análisis de cada una

Medí los cortes con `ffmpeg` (`select=gt(scene,0.3)`) en los primeros 30 s y revisé hojas de 1 foto por segundo y del gancho (6 fps durante 1,5 s). Ese umbral cuenta poco en motion graphics, porque ahí todo es movimiento continuo; por eso también anoto el ritmo que se ve.

**01 · Claude Motion (oficial)**
- **Gancho (0–1,5 s):** mapa 3D isométrico en tonos crema, con la hora que avanza (6:10 → 6:35). Te enseña el resultado sin explicar nada.
- **Recurso clave:** a los 3 s la cámara se aleja y el video resulta estar dentro de un reproductor con su barra de tiempo. "Lo que viste lo hizo la herramienta".
- **Ritmo:** 0 cortes duros en 30 s. Todo es un movimiento continuo; las tarjetas (Name / Team / 17) aparecen a un lado de la persona.
- **Tipografía y color:** serif editorial, fondo crema, rosa y verde suaves. Es casi nuestra paleta `#f6f3ec`.
- **Sonido:** música suave de fondo y la voz de la persona a cámara.

**02 · Gemini Omni (22,9 M)**
- **Gancho:** a 1 s, una mano toca la ventana y la imagen se vuelve cromo líquido. Desde ahí, el **mismo plano cambia de look cada segundo**: peluche, boceto, malla 3D y circuito de canicas.
- **Recurso clave:** la cara de la presentadora queda en un recuadro con esquinas redondeadas mientras pasan las transformaciones. Al final, rejilla 2×2 con variantes del mismo clip.
- **Ritmo:** un cambio visual por segundo en el gancho. Después baja a un cambio cada 3–5 s.
- **Estructura:** gancho visual, "soy X y te enseño 3 usos", luego la demostración.

**05 · HyperFrames (anuncio)**
- **Gancho:** "Imagine you could make videos like this", en serif condensada que aparece **palabra por palabra** sobre crema. La palabra que entra llega en gris y se oscurece.
- **Ritmo:** unos 14 cortes en 30 s (≈0,5/s) y, de 17 a 22 s, una **galería de capacidades**: cada tarjeta dura 1 s (CSS, GSAP, Lottie, shaders, Three.js, sonido, footage).
- **Recurso clave:** la persona a cámara con paneles de código de vidrio flotando y el subtítulo-claim "Claude Code made this launch video".
- **Cierre:** el lema y la llamada a la acción.

**06 · ChatCut (el más parecido a lo que queremos)**
- **Gancho:** un cursor real en la app: elige el modo y escribe **"edit this video for me"**, resaltado en verde. Abajo, subtítulo en **serif itálica blanca**.
- **Ritmo:** unos 18 cortes en 30 s (≈0,6/s).
- **Recursos clave:**
  - *antes/después* literal: muestra "UH AH" en grande y lo tacha;
  - tarjetas recortadas en papel que una mano mueve en stop-motion ("Edit this video" + logo);
  - la respuesta del agente: "Added a **Whip Pan** at 6.9 s and a **Simple Whoosh**…";
  - una línea de tiempo con pistas de verdad.
- **Estructura:** el pedido, lo que hace, la galería (motion, música, voz, SFX), "puedes ajustarlo a mano" y el cierre.

**07 · HyperFrames Studio**
- **Gancho:** plano de espaldas frente al monitor, con la hora en pantalla (11:54 PM) y una notificación de Slack: "we need to launch studio tomorrow". Es una mini historia con problema.
- **Recursos clave:**
  - el pedido se escribe en un cuadro y al enviarlo la flecha ↑ llena la pantalla (zoom-through);
  - una mascota;
  - las escenas caen en la línea de tiempo una tras otra;
  - el usuario dibuja un óvalo y escribe "make this bigger", y el agente lo cambia.
- **Ritmo:** una idea cada 2–3 s, conectadas con zooms.

**09 · MoSidd, reel viral con Claude Code (170 k)**
- **Gancho:** a 0 s, la persona habla y a su lado **aparecen reels verticales con brillo y su número de vistas** ("50 MILLION"). Es prueba social desde el primer cuadro.
- **Ritmo:** a los 4 s pasa a un carrusel 3D de reels hechos con la herramienta.
- **Recursos clave:**
  - pantallas de claim en mayúsculas gruesas con resplandor ("HIRE A MOTION DESIGNER");
  - subtítulos en mayúsculas blancas con la palabra clave en **azul** y subrayado;
  - una lista de "lo que no necesitas / lo que sí".

**10 · Peverelli (1,13 M)**
- **Gancho:** "Edited by AI **while I slept**", con la palabra clave en otro color, y 4 tarjetas de interfaz flotando alrededor de la cara.
- **Recursos clave:**
  - la web de la herramienta en 3D inclinada;
  - un **diagrama de nodos**: Raw clip → Cuts / Sound / Animations → Finished video, con líneas que se encienden;
  - viñetas que entran una a una ("The tools / The setup / My style / The exact cost") y el número "$901".
- **Ritmo:** unos 8 cortes en 30 s, más los elementos que entran sobre la toma.

**12 · Jack Roberts (130 k)**
- **Gancho:** la persona a cámara y un **asterisco naranja de Claude** que estalla detrás de ella.
- **Recursos clave:**
  - una carpeta **"Edited"** (serif itálica) a la que vuelan íconos de cámara, audio y sparkle;
  - de 9 a 13 s, **el fondo cambia cada segundo** (estudio, ciudad, playa, estudio oscuro) con la misma toma: el efecto se ve en él;
  - tarjetas 3D con "22 *beautiful animations*" en serif itálica;
  - una órbita de capacidades alrededor del logo.
- **Ritmo:** unos 8 cortes en 30 s, más los cambios de fondo.

**Secundarias.**
- **03 y 04:** motion bonito, pero sin la parte de "cómo se edita".
- **08:** la única en español, pero es una grabación de pantalla oscura y lenta: un ejemplo de qué no hacer.
- **11:** collage de papel estilo Vox. Es útil como textura, no como estructura.

**Transcripción.** Usé `kit/montaje/transcribir.py` (faster-whisper medium); el JSON está en el scratchpad (`reel-editar/trans/`). Como el script fuerza el idioma `es`, para las referencias en inglés usé una copia con detección automática y los subtítulos de YouTube como apoyo rápido.

## 3. Qué los hace llamativos y qué copiamos de su forma

1. **Muestran el resultado o la magia antes de explicar** (01, 02, 12). En el primer segundo ya cambia algo en pantalla. → Abrimos con un cambio visible: la toma en crudo que se convierte en reel, o el fondo que cambia.
2. **El pedido en pantalla, en lenguaje normal** (06, 07). "Edit this video for me" con cursor real. → Claude Code real recibiendo el pedido **en español**, letra por letra.
3. **Una galería rápida: una capacidad por segundo** (05, 06, 12). → Una ráfaga de 4–5 s con nuestros efectos reales: whip, crash zoom, punch-in, cambio de fondo, captions y pantalla de Mac.
4. **Prueba de que es real**: la respuesta del agente nombrando el efecto que puso y en qué segundo (06), y la línea de tiempo (07). → Mostrar el `inventario.md` con la ★ en la última toma y la respuesta de Claude Code.
5. **Serif editorial en itálica sobre fondo crema** para las palabras clave (01, 05, 06, 12). Es exactamente nuestro estilo caso-cliente (Tinos 700, violeta `#D05AF7`), así que no hay que inventar nada.
6. **La persona en un recuadro redondeado mientras pasa la demostración** (02). → Dayanne en recuadro durante la galería.
7. **Nodos que se encienden** (10): crudo → cortes / subtítulos / efectos → reel. → Sirve como resumen de 2 s del flujo.
8. **Sonido:** música de fondo constante y baja en todos ([music] en las transcripciones). Las entradas de tarjetas van marcadas; los whoosh y pops se notan en los cambios de escena.

**Lo que no copiamos:** fondos oscuros con neón (09, 10), estética futurista y marcas de terceros en pantalla.

## 4. Guion A: "Este reel no lo edité yo" (recomendado)

85 palabras, unos 30 s.

> Este reel no lo edité yo. Lo editó Claude Code, y solo se lo pedí en español. Le paso mis tomas en crudo: corta silencios, quita las retomas y se queda con la última toma buena. Le enseño reels que me gustan: mide su ritmo, sus subtítulos y sus colores, y los copia. Tiene más de ochenta efectos: whip, crash zoom, punch-in, cambio de fondo, pantallas de Mac reales. ¿Y esta voz? Tampoco la grabé. Es mi voz clonada. Comenta qué video quieres que edite.

| t (aprox.) | Frase | Qué se ve | Efecto o transición | SFX |
|---|---|---|---|---|
| 0,0–1,6 | "Este reel no lo edité yo." | Dayanne a cámara. A los 0,4 s, punch-in y, sobre ella, la palabra **"yo"** en serif violeta se tacha | punch-in de 1,12× + subtítulo caso-cliente | pop seco al tachar |
| 1,6–4,2 | "Lo editó Claude Code, y solo se lo pedí en español." | Zoom-through a una Mac real con Claude Code. Se escribe el pedido en español, letra por letra ("Edita mis tomas como reel…") | crash zoom hacia la pantalla, cursor real, Enter | teclas + clic en Enter |
| 4,2–9,5 | "Le paso mis tomas en crudo: corta silencios, quita las retomas y se queda con la última toma buena." | Pantalla dividida: arriba, la onda de la toma en crudo; los silencios se ponen grises y desaparecen; las retomas se tachan; la ★ marca la última completa (sale de `inventario.md`). Abajo, el mismo clip ya cortado | los trozos colapsan hacia el centro con cortes secos | una tijera o clic corto por corte (3) |
| 9,5–14,5 | "Le enseño reels que me gustan: mide su ritmo, sus subtítulos y sus colores, y los copia." | Tres reels verticales entran en abanico. Se miden: cortes/min, muestras de paleta, caja de subtítulo. Esos valores vuelan hacia la toma de Dayanne y se aplican (subtítulo violeta y ritmo) | abanico de tarjetas (`phone-fan`) y medidas que se dibujan | whoosh suave al abrir y pops al aplicar |
| 14,5–20,0 | "Tiene más de ochenta efectos: whip, crash zoom, punch-in, cambio de fondo, pantallas de Mac reales." | **Galería, un efecto por palabra (~1 s)** sobre la misma toma de Dayanne: whip, crash zoom, punch-in, fondo que cambia (estudio, oficina, color de marca) y la toma dentro de una ventana de Mac. Encima, un contador que sube hasta "+80" | los efectos reales de la librería, cada uno en su palabra | whoosh en el whip, impacto corto en el crash zoom, clic en el punch-in |
| 20,0–24,5 | "¿Y esta voz? Tampoco la grabé. Es mi voz clonada." | Se congela la toma. Aparece la onda de la voz que se dibuja al ritmo del audio, con "voz clonada" en serif violeta. Dayanne pasa a un recuadro redondeado | congelado + dip a crema | "record scratch" suave al congelar y pop |
| 24,5–30,0 | "Comenta qué video quieres que edite." | Collage final de trabajos reales en tarjetas: promo BizzSound 3D, tutorial ARM y una clase del AI Challenge con apoyos. Dayanne vuelve a pantalla completa y dice la llamada a la acción | carrusel de tarjetas + punch-out | whoosh final + nota de cierre de la música |

## 5. Guion B: "Antes y después"

78 palabras, unos 29 s.

> Esta toma la grabé con tres errores. Y así quedó después de pedírselo a Claude Code. No abrí ningún editor. Le escribí en español lo que quería: corta los silencios, quita las retomas, pon subtítulos con mi estilo y mete zooms y transiciones. Detrás hay skills y agentes que ya conocen mi marca, así que cada video sale con el mismo cuidado. Y antes de entregármelo, lo revisa foto por foto. Comenta qué parte quieres ver de cerca.

| t (aprox.) | Frase | Qué se ve | Efecto o transición | SFX |
|---|---|---|---|---|
| 0,0–2,2 | "Esta toma la grabé con tres errores." | La toma en crudo, sin color ni subtítulos. Etiqueta **"CRUDO"** y el contador ✕1, ✕2, ✕3 en cada traba | ninguno: plano y feo a propósito | un "buzz" corto por cada error |
| 2,2–4,8 | "Y así quedó después de pedírselo a Claude Code." | **La misma frase ya editada.** Cortina diagonal de crudo a editado (mitad y mitad 0,6 s, luego todo editado), con subtítulo violeta y punch-in | wipe de antes/después + punch-in | whoosh + pop |
| 4,8–7,5 | "No abrí ningún editor. Le escribí en español lo que quería:" | Una Mac real con Claude Code; se escribe el pedido | zoom-through a la pantalla | teclas + Enter |
| 7,5–13,5 | "corta los silencios, quita las retomas, pon subtítulos con mi estilo y mete zooms y transiciones." | Cada instrucción se vuelve un nodo (crudo → cortes / subtítulos / efectos → reel) y cada nodo dispara su efecto sobre la toma: silencios que colapsan, retoma tachada, subtítulo, crash zoom y whip | nodos que se encienden + galería real | clic por nodo, whoosh en el whip |
| 13,5–19,5 | "Detrás hay skills y agentes que ya conocen mi marca, así que cada video sale con el mismo cuidado." | Las carpetas de skills (`videos-soporte`, `montaje-soporte`, `preparar-dia`) y los agentes (`animador`, `revisor-visual`) en el Finder real. Luego, el muro de trabajos hechos (promo 3D, tutorial, clase) | zoom en el Finder y carrusel de tarjetas | pops suaves |
| 19,5–25,0 | "Y antes de entregármelo, lo revisa foto por foto." | La hoja de revisión real (1 foto por segundo con zonas seguras) se llena casilla a casilla y aparece una ✓ | aparición escalonada de la rejilla | tic-tic rápido + "ding" de la ✓ |
| 25,0–29,0 | "Comenta qué parte quieres ver de cerca." | Dayanne a cámara, editada, con la llamada a la acción en serif violeta | punch-out | cierre musical |

## 6. Recomendación

**El A.**
- **El gancho funciona por sí solo.** "Este reel no lo edité yo" se entiende con o sin audio. Además tiene recompensa al final: "esta voz tampoco la grabé". Eso invita a verlo dos veces y a comentar.
- **Responde lo que pidió el usuario.** Cubre lo que usamos (Claude Code), cómo se pide (en español) y la galería de efectos, plantillas y estilos, que en el B queda en segundo plano.
- **No depende de una toma con errores.** El B necesita una toma real de Dayanne con tres trabas. Si no la hay, el gancho se cae.

## 7. Verificado en el código (cada promesa del guion)

| Promesa | Dónde está |
|---|---|
| Corta silencios y retomas y se queda con la última toma completa | `bizzcut/kit/herramientas/inventario.py` (★ = última completa, línea 181) y `armar.py --solo-corte` (pausas de más de 0,40 s y punch-in de 1,12× alterno) |
| Mide el estilo de reels que te gustan y lo aplica | `reel-studio/server/src/services/styles.ts`: `measure_style` con 3–6 referencias (cortes, zooms, subtítulos, paleta, sonido, gancho) y `apply_style` |
| Subtítulos con estilo | `bizzcut/kit/estilos/caso-cliente/` (serif Tinos 700, violeta `#D05AF7`, medido de un reel real) |
| "Más de ochenta efectos" | `reel-studio/studio/catalog_specs.py`: 88 en el catálogo (22 transiciones, 11 de cámara, 14 de texto, captions…), más `bg-replace` (`effects_bg.py`) y 14 de color. Vistas previas reales en `~/.reel-studio/fx-thumbs/v1-40f3490fcb/` (121 mp4: whip, crash-zoom, lean-in, captions…) |
| Whip, crash zoom, punch-in, cambio de fondo | `whip`, `crash-zoom` y `punch-in`/`lean-in` en `catalog_specs.py`; `bg-replace` en `effects_bg.py` |
| Pantallas de Mac reales | `ai_challenge/kit/componentes/componentes.py` (macOS, Safari, VS Code, Finder, Claude Code) y la plantilla `reel-studio/scenes/templates/mac-app-window` |
| Skills y agentes | `ai_challenge/.claude/skills/` (videos-soporte, montaje-soporte, preparar-dia, guion-clase) y `.claude/agents/` (animador, revisor-visual, guionista) |
| Revisa foto por foto | `bizzcut/kit/herramientas/revisar.py` (hoja de fotos con zonas seguras) |
| Voz clonada | `bizzcut/kit/herramientas/voz.py` y los `tts.py` de los proyectos (ElevenLabs text-to-speech) |

**Lo que NO prometo en el guion, porque no está en el código:**
- **Música y SFX generados con ElevenLabs:** los scripts solo usan text-to-speech. Los SFX salen del banco de sonidos local (`sonido.py`, `mezcla.py`).
- **Demucs:** no está instalado ni aparece en ningún repo.
- **Componente iPhone:** no existe en `ai_challenge/kit`; solo están las plantillas `phone-*` de reel-studio.
- **El reel de Fede no tiene render en `salida/`.** Además es de un cliente (consultorio), así que no lo uso como prueba.
