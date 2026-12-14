# Catálogo de efectos para el editor con IA

Investigación de octubre de 2026. Complementa, sin repetirla, [`../edicion-profesional/investigacion.md`](../edicion-profesional/investigacion.md), que ya tiene las recetas de tiempos, easing, sonido, subtítulos, zonas seguras, loudness y herramientas. Este documento cubre:
- el **catálogo**: qué ofrecen CapCut y los programas profesionales, y cómo se construye cada cosa;
- la **parte legal** (resumen; el detalle está en [`licencias.md`](licencias.md));
- el **diseño de nuestra biblioteca**, en [`catalogo.json`](catalogo.json).

## Cómo leer este documento

- **[DOC]**: dato de una fuente primaria (página oficial, licencia, documentación). El enlace va al lado.
- **[PRÁCTICA]**: tutoriales o guías de terceros coinciden, pero no es oficial.
- **[CONOCIMIENTO]**: nombres o comportamientos de menús que conozco de las apps y que **no pude confirmar** en una página oficial; los nombres de CapCut cambian entre versiones y plataformas.
- **[CRITERIO]**: decisión mía de diseño. Validar con hojas de contacto, nunca abriendo el video en un reproductor.
- Tiempos a 30 fps: 1 f = 33,3 ms.
- Motores: **(a) html** = HTML+GSAP renderizado con Chrome (`render.js`) · **(b) mlt** = melt por CPU (`mlt.py`) · **(c) ffmpeg** = filtros por CPU. Nada depende de OpenGL (se excluyen `movit.*`, `glsl.*`, `*_vulkan`, `*_opencl` y `xfade_vulkan`).

---

## 1. CapCut: el catálogo

### 1.1 Estructura general

CapCut organiza casi todo por **categorías con pestañas**, y estas cambian según la plataforma:

| Biblioteca | Categorías confirmadas | Fuente |
|---|---|---|
| Transiciones | Trending, Basic, Camera, Overlay, Light Effect, Split, Distortion, Glitch, Blur, Social Media, Slide, MG, Mask | [DOC, CapCut](https://capcut.com/tools/free-video-transitions) |
| Transiciones (tendencias 2026) | Velocity (speed ramp), Beat Sync, Glitch & Digital Distortion, Cinematic Fade & Zoom, AI-Powered Smart, Smooth Swipe & Motion, Before & After, Slow Motion + Blur | [DOC, CapCut](https://www.capcut.com/help/capcut-transitions) |
| Efectos (online) | All, Trending, Cinematic, Retro, Glitch, AI Effects | [DOC, CapCut](https://www.capcut.com/help/recommended-alternative-effects) |
| Efectos (escritorio) | Stylize, Distort, Blur, Color Grading, Transitions, AI Effects, con etiquetas "Popular" y "Trending This Week" | [DOC, CapCut](https://www.capcut.com/help/recommended-alternative-effects) |
| Efectos (móvil) | Trending, Cinematic, Anime, Glitch, VHS, Dreamy, AI Effects + Editor's Picks | [DOC, CapCut](https://www.capcut.com/help/recommended-alternative-effects) |
| Efectos nombrados | Glitch, RGB Split, Zoom Shake (viral); Dreamy Glow, Soft Focus, Pastel Tone (estético); Cinematic, Movie Grain; Cyberpunk, Neon Grid, Synthwave | [DOC, CapCut](https://www.capcut.com/help/recommended-alternative-effects) |
| Efectos de cuerpo | Pestaña Trending + categorías por tema; ejemplos: stroke (contorno), portrait, mood, funny face; "Phantom Face" para anonimizar | [PRÁCTICA, Tuts+](https://photography.tutsplus.com/tutorials/a-complete-guide-to-body-effects-in-capcut--cms-108858) · [Tuts+](https://photography.tutsplus.com/tutorials/how-to-blur-faces-on-capcut-phantom-face-effect--cms-108872) |
| Texto | Animaciones **In, Out y Loop** + text templates + efectos de estilo (trazo, sombra, fondo, degradado) | [PRÁCTICA, MiraCamp](https://www.miracamp.com/learn/capcut/how-to-add-text) · [CapCut](https://www.capcut.com/resource/text-animation-online) |
| Subtítulos (estilos) | Glow, Trending, Word, Frame, Aesthetic, Monoline, Multiline + "Style Captions with AI" | [DOC, CapCut](https://www.capcut.com/resource/types-of-captions) |
| Filtros | Categorías como Life, Movies, Retro y escenas nocturnas (Night) | [DOC, CapCut](https://capcut.com/resource/capcut-filter) |
| Curva de velocidad | Presets Montage, Hero, Bullet, Jump Cut, Flash In, Flash Out + Custom | [PRÁCTICA, FlexClip](https://flexclip.com/learn/how-to-make-a-velocity-edit-on-capcut.html) · [CapCut](https://www.capcut.com/tools/speed-ramp) |

CapCut **no publica** duraciones ni parámetros de sus efectos. Lo que sigue describe cada *familia* en términos técnicos para poder recrearla, con nombres genéricos. Ningún valor sale de sus archivos (sus términos prohíben la ingeniería inversa; ver §3).

### 1.2 Animaciones de texto

CapCut separa **In** (entrada), **Out** (salida) y **Loop** (mientras está en pantalla), con duración ajustable por slider. Están confirmadas fade, zoom, pop-up, typewriter, bounce y slide (In); fade out, slide out, glitch y dissolve (Out); wave, bounce y shake (Loop) ([MiraCamp](https://www.miracamp.com/learn/capcut/how-to-add-text)). Otras páginas de CapCut citan flutter, ink printing, flicker y donut ([CapCut](https://www.capcut.com/es-es/resource/text-animation-online)).

| Familia | Qué se ve | Receta técnica para recrearla | Dur. típica | Motor |
|---|---|---|---|---|
| Fundido | Aparece o desaparece por opacidad | `opacity 0→1` | 6–10 f | html |
| Subir / deslizar | Entra desde abajo o un lado | `y +24…40 px→0` + opacidad, `power3.out` | 6–10 f | html |
| Pop | Crece con rebote | `scale 0.8→1.12→1.0`, `back.out(1.7)` | 6 f | html / ASS |
| Zoom de entrada | Llega desde grande y desenfocado | `scale 1.4→1` + `blur 8→0 px`, `expo.out` | 8–12 f | html |
| Enfoque | Pasa de borroso a nítido | `filter: blur(12px)→0` + opacidad | 8–12 f | html |
| Máquina de escribir | Carácter a carácter con cursor | revelado por carácter con `steps`, 1–2 f por carácter | variable | html / mlt `typewriter` |
| Escalonado (por letra o palabra) | Cada unidad entra con retardo | split en spans + `stagger` de 1 f (letras) o 2–3 f (palabras) | 10 f por unidad | html |
| Revelado con máscara (wipe) | El texto "sale" de detrás de una línea | `clip-path: inset()` o contenedor con `overflow:hidden` + `y 100 %→0` | 8–12 f | html |
| Giro 3D (flip) | Rota sobre el eje X o Y | `rotationX 90→0`, `transformPerspective 600` | 8–12 f | html |
| Rebote al caer | Cae y rebota | `y −60→0` con `bounce.out` | 12–18 f | html |
| Glitch de entrada/salida | Desplazamientos RGB y saltos | 2–3 copias del texto con `mix-blend-mode` y offsets aleatorios por fotograma, `steps` | 4–8 f | html |
| Tinta / pincel | Se pinta con trazo | máscara SVG con `stroke-dashoffset` sobre el texto | 12–20 f | html |
| **Loop** onda | Las letras ondulan | `y = A·sin(2π f t + i·φ)`, A 4–8 px, 1–1,5 Hz | continuo | html |
| **Loop** latido | Pulsa | `scale 1→1.06→1`, 1–1,5 Hz, `sine.inOut` | continuo | html |
| **Loop** temblor | Vibra | ruido ±2–3 px a 12–15 Hz | continuo | html |
| **Loop** balanceo | Péndulo | `rotation ±3–5°`, 1 Hz, `sine.inOut` | continuo | html |
| **Loop** parpadeo | Neón que falla | opacidad por pasos aleatorios 1→0.4→1 | continuo | html |

[CRITERIO] En reels educativos, los loops se usan poco y solo en elementos pequeños (una insignia o un emoji). El texto que hay que leer no se mueve.

### 1.3 Subtítulos automáticos

- **Cómo funciona**: se elige el idioma hablado, se genera la transcripción, se corrige a mano (falla con términos técnicos y nombres propios) y se aplica un estilo a toda la pista ([FreeAcademy](https://freeacademy.ai/lessons/ai-video-editing-auto-captions), [MiraCamp](https://www.miracamp.com/learn/capcut/how-to-add-text)). CapCut Web añade "Style Captions with AI", que "will automatically read your content and apply a style that fits your video" ([CapCut](https://www.capcut.com/resource/types-of-captions)).
- **Estilos**: Glow, Trending, Word, Frame, Aesthetic, Monoline y Multiline ([CapCut](https://www.capcut.com/resource/types-of-captions)). Los más imitados son tres ([Kapwing](https://www.kapwing.com/resources/how-to-get-capcut-caption-styles-and-best-alternatives/)):
  1. negrita con contorno de alto contraste;
  2. texto en caja de color sólido;
  3. **palabra activa resaltada** (karaoke), "highlight" en las plantillas.
- **Traducción técnica de los estilos** [CONOCIMIENTO + CRITERIO]:
  - *Glow*: `text-shadow` de 0 0 12–24 px del color del texto.
  - *Word*: una palabra por bloque.
  - *Frame*: caja con borde o pastilla.
  - *Monoline/Multiline*: 1 frente a 2–3 líneas.
  - *Trending*: mayúsculas pesadas + palabra clave de color + pop.
- **Lo nuestro** ya está especificado en `investigacion.md` §3: pastilla clara, palabra activa por color o pastilla, palabra clave en amarillo, verde o rojo, y la caja segura. En el catálogo: `sub_bloque`, `sub_palabra_activa` y `sub_palabra_clave`.

### 1.4 Transiciones

| Categoría (CapCut) | Familias típicas | Receta técnica | Dur. | Nuestro equivalente |
|---|---|---|---|---|
| Basic | Mix (disolvencia), fundido a negro o blanco, wipe lineal | `xfade=fade`, `fadeblack`, `fadewhite`, `wipeleft` | 8–15 f | `trn_disolver_desenfoque`, `trn_destello` |
| Camera | Pull in / pull out (zoom), whip, rotación | escala 1→3 / 3→1 con corte en la máxima velocidad; desplazamiento ±1 ancho + blur direccional | 8–14 f | `trn_zoom_atravesar`, `trn_barrido` |
| Slide | Empujar, cubrir, revelar | `xfade=slide*`, `cover*`, `reveal*` con easing | 8–14 f | `trn_empujar` |
| Blur | Disolver con blur, zoom blur | `gblur` 0→20→0 + fade; blur radial (escala promediada) | 8–15 f | `trn_disolver_desenfoque` |
| Glitch | RGB split, bloques, flicker | `rgbashift` + franjas desplazadas + `noise`, por tramos | 4–10 f | `trn_glitch` |
| Light Effect | Flash, destello, lens flare, fuga de luz | sobreexposición hacia blanco; gradientes en `screen` | 6–20 f | `trn_destello`, `img_fuga_luz` |
| Overlay | Quemado de película, tinta, humo, polvo | clip superpuesto en `screen` o `multiply`; **en nuestro caso, generado** | 15–30 f | `img_fuga_luz` (el humo y la tinta no entran en el núcleo) |
| Split | La pantalla se parte en franjas o paneles | 2–4 rects con `clip-path` que se desplazan en direcciones opuestas con stagger | 10–16 f | variante futura de `trn_empujar` |
| Distortion | Ondas, remolino, estirado | desplazamiento por función (seno, radial); `xfade` custom o `geq` | 10–16 f | no esencial |
| Mask | Círculo, corazón, estrella, formas que crecen | `clip-path` animado; `xfade=circleopen` | 10–18 f | `trn_iris` |
| MG (motion graphics) | Barras o formas de color que barren la pantalla | 2–3 rects de colores de la paleta que cruzan con stagger de 2 f y tapan el corte | 12–18 f | variante futura (encaja con la paleta) |
| Social Media | Transiciones con estética de interfaz | — | — | fuera de alcance (riesgo de imitar interfaces con marca) |
| Velocity / Beat Sync | Rampa de velocidad y cortes al ritmo | curva de velocidad + rejilla de beats | — | `img_rampa_velocidad`, `fn_sincronia_beat` |

Lumas en melt (`luma` con PGM propio y `softness`) para cortinillas editoriales: `trn_cortinilla_luma`. Las recetas exactas de whip, zoom, glitch, luz, push, spin e iris están en `investigacion.md` §1.

### 1.5 Efectos de video

| Familia | Ejemplos de la familia | Qué hace técnicamente | Motor | ¿En el núcleo? |
|---|---|---|---|---|
| Zoom / lente | Zoom lens, zoom shake, ojo de pez | escala animada; `lenscorrection` k1 negativo (barril) | mlt / ffmpeg | Sí: `cam_*` |
| Sacudida | Shake, soft shake | ruido de posición y rotación con decaimiento | mlt (keyframes) | Sí: `cam_sacudida` |
| Flash | Destello blanco | `eq=brightness` o mezcla con blanco 2–4 f | ffmpeg | Sí, como transición |
| Desenfoque | Blur, radial blur, motion blur | `gblur`, `dblur`; radial = promedio de N copias escaladas | ffmpeg / html | Parcial (foco, transiciones) |
| Aberración / glitch | RGB split, glitch, scanlines | `rgbashift`, frei0r `glitch0r`, `scanline0r` | ffmpeg / mlt | Sí: `img_golpe_rgb`, `trn_glitch` |
| Retro VHS | Sangrado de color, líneas, ruido de tracking, fecha | `chromashift` + `noise` + franja desplazada aleatoria + `drawtext` con fuente monoespaciada | ffmpeg | No (no es nuestro tono) |
| Película antigua | Sepia, grano, rayas, temblor de ventanilla, viñeta | `colorchannelmixer` sepia + `noise` + líneas aleatorias + jitter ±1 px | ffmpeg / mlt `oldfilm` | No |
| Grano de cine | Movie grain | `noise=alls=3-5:allf=t` | ffmpeg | Look global (`look_grano_sutil`) |
| Brillo / glow | Dreamy glow, soft focus | copia desenfocada (`gblur` 20–40) mezclada en `screen` al 20–40 % | ffmpeg (`split`+`blend`) / html | No esencial |
| Fugas de luz | Light leak, lens flare | gradientes radiales en `screen` | html | Sí: `img_fuga_luz` |
| Fiesta | Confeti, destellos, estrellas, luces disco | partículas (Canvas 2D) con gravedad y giro | html | Opcional (celebraciones) |
| Pantalla dividida / espejo | 2, 3, 4 o 9 pantallas; espejo | `tile`/`hstack`/`vstack`; `hflip` | ffmpeg / mlt | No esencial |
| Cine (Cinematic) | Barras, grade, grano | `pad`/`drawbox` letterbox + LUT + grano | ffmpeg | No (16:9 ya es "cine") |
| Estilos IA | Anime, pintura, cyberpunk | modelos generativos | — | No (fuera de alcance; GPU) |

### 1.6 Efectos de cuerpo y cara

Dependen de **segmentar a la persona** o de detectar la cara. Los más vistos [CONOCIMIENTO]:
- **Contorno** (stroke) blanco o de neón alrededor de la silueta;
- **resplandor** detrás de la persona;
- **clones** o estelas;
- **cabeza grande**;
- **difuminar la cara** (Phantom Face);
- **retoque**: piel, ojos, nariz o boca ([Tuts+](https://photography.tutsplus.com/tutorials/how-to-retouch-faces-in-capcut-the-complete-guide--cms-108852)).

Cómo recrearlos sin GPU [CRITERIO]:
1. Máscara por fotograma con MediaPipe Selfie Segmentation (Apache 2.0) en CPU.
2. Suavizado temporal de la máscara (media de 3 f) para que no tiemble.
3. Según el efecto:
   - **contorno**: dilatar la máscara 8–14 px, restar la original y rellenar de color;
   - **resplandor**: máscara dilatada + `gblur` grande + color en `screen` detrás de la persona;
   - **cara difuminada**: rect de la cara (YuNet) + `boxblur`.
4. Componer en melt.

Para reels educativos, solo el **contorno en un congelado** (`img_congelar`) y el **difuminado de caras de terceros** tienen sentido. El retoque de piel queda fuera: es subjetivo y Dayanne graba con buena luz.

### 1.7 Filtros y LUTs

- CapCut agrupa los filtros por categorías de uso (Life, Movies, Retro, Night…) ([CapCut](https://capcut.com/resource/capcut-filter)) y distingue filtro, un grade de toda la imagen, de efecto, con animación o distorsión ([CapCut](https://www.capcut.com/pl-pl/resource/video-effects-guidance)).
- Un **filtro** es casi siempre una LUT 3D más una intensidad (mezcla con el original). Recreación: `.cube` propio generado en Python (curvas, temperatura, saturación, separación de tonos) + `ffmpeg lut3d=file.cube` + `blend` para la intensidad, o `haldclut`.
- [CRITERIO] Para el challenge basta con 2–3 looks propios (`look_claro`, `look_calido_suave`, `look_grano_sutil`). Las LUTs de terceros tienen licencias de todo tipo (ver `licencias.md` §3.5).

### 1.8 Stickers

La biblioteca se organiza por categorías (trending, animados, emojis, GIFs "HOT", stickers con IA) ([Tuts+](https://photography.tutsplus.com/tutorials/how-to-add-stickers-to-videos-in-capcut--cms-108820)). En contenido tech o educativo lo más útil es:
- **flechas y círculos dibujados a mano**: tan populares que hay usuarios que los exportan con alfa para usarlos en After Effects ([foro de Adobe](https://community.adobe.com/feature-requests-530/feature-request-for-ae-add-capcut-stickers-like-animated-hand-drawn-arrowheads-and-circles-1214441)), algo que los términos de CapCut prohíben;
- emojis;
- checks y cruces;
- insignias de "suscríbete" o "sígueme";
- iconos.

Todo eso lo generamos nosotros en SVG + GSAP: `ano_flecha`, `ano_circulo`, `stk_emoji` (Noto/Fluent), `stk_check_cruz`, `stk_icono` (Lucide/Tabler/Phosphor) y `stk_insignia_cta` (genérica, sin logos de plataformas).

### 1.9 Funciones inteligentes

| Función CapCut | Qué hace | Cómo la hacemos (CPU, licencias limpias) | En el JSON |
|---|---|---|---|
| Auto captions | Transcribe y subtitula | WhisperX (BSD-2) con tiempos por palabra | `fn_transcripcion` |
| Auto reframe | Cambia la proporción manteniendo al sujeto centrado ([CapCut](https://www.capcut.com/tools/video)) | caras con YuNet o MediaPipe → trayectoria suavizada con zona muerta → recorte con `affine` en melt | `fn_reencuadre` |
| Remove background | Quita el fondo sin croma | MediaPipe Selfie Segmentation o rembg + u2net → alfa | `fn_quitar_fondo` |
| Chroma key | Croma con fuerza, sombra y spill ([CapCut](https://www.capcut.com/resource/how-to-remove-background-in-capcut)) | `chromakey` + `despill` | `fn_croma` |
| Auto cut / quitar silencios | Corta tiempos muertos ([CapCut](https://capcut.com/tools/auto-video-editor)) | auto-editor + WhisperX | `fn_recorte_silencios` |
| Beat sync (Auto Beats) | Marca los beats en la línea de tiempo ([CapCut](https://capcut.com/tools/auto-video-editor)) | librosa `beat_track` (ISC) | `fn_sincronia_beat` |
| Keyframes | Animación libre por fotogramas clave | nativo: GSAP (html) y keyframes de MLT | todo el catálogo |
| Speed curve | Curva de velocidad con presets | curva → mapa de tiempos → `setpts` por tramos | `fn_curva_velocidad` (presets con nombres propios) |
| Motion tracking | Texto o efecto que sigue a un objeto | OpenCV CSRT/KCF (Apache 2.0) | `fn_seguimiento` |
| Voice effects | Ardilla, grave, robot, eco… ([Voxbooster](https://voxbooster.com/blog/capcut-voice-changer-guide)) | `rubberband`, `asetrate`+`atempo`, `afftfilt`, `aecho` | `fn_efecto_voz` |
| Enhance voice / Reduce noise | Limpia la voz ([CapCut](https://www.capcut.com/tools/video)) | cadena ffmpeg de `investigacion.md` §5.5 (`afftdn` o DeepFilterNet) | `fn_limpieza_voz` |
| Estabilización | Quita el temblor | `vidstabdetect` + `vidstabtransform` (shakiness 5 y smoothing 10 por defecto) ([vid.stab](https://github.com/georgmartius/vid.stab)) | `fn_estabilizar` |

---

## 2. After Effects y los programas profesionales

### 2.1 Presets de animación de texto de After Effects

AE trae una carpeta *Animation Presets › Text* que se aplica desde el panel Effects & Presets o desde Bridge ([Adobe, Animating text](https://helpx.adobe.com/ca/after-effects/desktop/animating-text/text-animation/animating-text.html)). Está confirmado que existen las categorías *Fill and Stroke* y *Animate In* (con el preset "Fade Up Words") ([LinkedIn Learning](https://www.lynda.com/After-Effects-tutorials/Text-animators-presets/2822033/2267625-4.html)). El resto de carpetas que recuerdo [CONOCIMIENTO]: 3D Text, Animate Out, Blurs, Curves and Spins, Expressions, Graphical, Lights and Optical, Mechanical, Miscellaneous, Multi-Line, Organic, Paths, Rotation, Scale y Tracking.

**La idea clave no es el preset sino el mecanismo**: el *Text Animator* aplica propiedades (posición, escala, rotación, opacidad, blur, tracking) a un **rango** de caracteres, palabras o líneas, y el *Range Selector* desplaza ese rango en el tiempo con una forma (cuadrada, rampa, triángulo, suave). Casi todos los presets son "propiedad X + rango que barre de 0 a 100 %".

**Equivalente nuestro** [CRITERIO]: un helper `animarTexto(el, {unidad, desde, stagger, orden, forma})` que parte el texto en spans y llama a `gsap.from(spans, {...desde, stagger: {each, from: 'start'|'center'|'end'|'random'}})`. El parámetro `from` de stagger reproduce las formas del Range Selector (desde el centro, aleatorio…). Con eso se cubren 3D Text (rotationX/Y + perspective), Blurs, Scale, Rotation, Tracking (letterSpacing) y Animate In/Out.

### 2.2 Expresiones clásicas y su traducción

| Expresión | Firma documentada | Qué hace | Cómo la escribimos nosotros (fórmula propia) |
|---|---|---|---|
| `wiggle` | `wiggle(freq, amp, octaves=1, amp_mult=0.5, t=time)` ([docsforadobe](https://ae-expressions.docsforadobe.dev/objects/property/)) | Ruido suave: `freq` oscilaciones por segundo, `amp` en unidades de la propiedad; las octavas suman capas de ruido | Ruido de valor o de Perlin 1D con semilla: `v(t) = Σ_k amp·m^k·noise(freq·2^k·t)`. Sirve para cámara en mano sutil (`freq` 1–2, `amp` 2–4 px) y para temblor (`freq` 12–20, `amp` 8–15 px con decaimiento) |
| Inertial bounce / overshoot | (expresión de la comunidad, no nativa) | Tras el último keyframe, el valor oscila y se asienta: `valor + v·amp·sin(2π·freq·t)/e^(decay·t)`, con v = velocidad justo antes del keyframe; valores típicos amp 0.05–0.1, freq 1.5–2, decay 2–6 ([Tuts+](https://photography.tutsplus.com/tutorials/how-to-animate-inertial-bounce-expressions-in-after-effects--cms-41469)). AE no tiene overshoot nativo ([MTMograph](https://mtmograph.com/blogs/tools/the-bounce-and-overshoot-animation-trick-every-motion-designer-should-know)) | En GSAP: `back.out(s)` para un solo sobrepaso y `elastic.out(amp, periodo)` para varios. Si se necesita exacto, un `CustomEase` generado muestreando el oscilador amortiguado. Para la cámara de melt, python genera los keyframes con la misma fórmula |
| `loopOut` / `loopIn` | `loopOut(type="cycle", numKeyframes=0)`; tipos `cycle`, `pingpong`, `offset` y `continue` ([docsforadobe](https://ae-expressions.docsforadobe.dev/objects/property/)) | Repite la animación: en ciclo, ida y vuelta, acumulando (offset) o siguiendo con la velocidad final | `repeat: -1` y `yoyo: true` (pingpong) en GSAP; offset = `repeat` con `+=` relativo; continue = extrapolar linealmente con la velocidad final |
| `valueAtTime` | `valueAtTime(t)` y `velocityAtTime(t)` ([docsforadobe](https://ae-expressions.docsforadobe.dev/objects/property/)) | Leer la propiedad en otro instante: retardos en cadena, estelas, "seguir al líder" | Una sola timeline maestra y capas que la leen con desfase: `capa_i(t) = maestra(t − i·Δ)`, que es lo mismo que el `stagger`. Para las estelas, N copias con opacidad decreciente leyendo `t − i·2 f` |
| `smooth` | `smooth(width=.2, samples=5, t=time)` ([docsforadobe](https://ae-expressions.docsforadobe.dev/objects/property/)) | Filtro de caja temporal | Media móvil en python sobre trayectorias (reencuadre, seguimiento, cursor) |

### 2.3 Paquetes populares: qué categorías traen

| Paquete | Qué trae | Fuente |
|---|---|---|
| Animation Composer (Mister Horse) | Plugin gratuito con *starter pack* de cajas de texto, transiciones y efectos de sonido; packs de pago como Shape Elements (formas animadas) e Iconic Style (354 ilustraciones animadas); hoy funciona por suscripción | [aescripts](https://aescripts.com/animation-composer-pro/) · [Flashback Japan](https://flashbackj.com/product/animation-composer) · [Shape Elements](https://aescripts.com/shape-elements-pack-for-animation-composer/) |
| Motion Bro | Plugin gratuito que carga packs: el bundle gratis trae más de 1.000 transiciones (de corte y de solape), elementos gráficos, overlays y SFX; los packs de pago traen unas 5.000 transiciones en 23 estilos (3D Box, Glass Wipe, Parallax Wipe, Seamless Camera…) | [Videolancer](https://videolancer.gumroad.com/l/aepack) · [bundle](https://digitalmajesty1.gumroad.com/l/motionbrobundle) |
| Envato Elements / Motion Array | Plantillas de títulos, lower thirds, transiciones, logos y overlays, con licencia por proyecto | [Envato](https://help.elements.envato.com/hc/en-us/articles/360000628966-License-Terms) |
| Film Impact (Premiere) | Transiciones "Impacts": Push Impacts (desliza en cualquier dirección), Blur Dissolve, Film Roll, Page Peel, Cross Zoom… hoy integradas en Premiere | [Adobe, lista de transiciones](https://helpx.adobe.com/premiere/desktop/add-video-effects/types-of-effects/transitions.html) |

**Patrón común** [CRITERIO]: todos venden las mismas 6 categorías:
1. transiciones;
2. tipografía y títulos;
3. formas o elementos gráficos;
4. overlays de luz, polvo o película;
5. iconos y emojis animados;
6. SFX emparejados con cada preset.

Nuestro catálogo sigue esa misma estructura, pero con implementación propia y menos variantes: pocas, bien elegidas por la IA, en vez de miles para elegir a mano.

### 2.4 Premiere, Resolve y Final Cut: lo más usado en contenido corto

| Herramienta | Qué hace | Cómo lo hacemos |
|---|---|---|
| Warp Stabilizer (Premiere/AE) | Estabiliza; método por defecto *Subspace Warp* (puede deformar); "Smoothness": valores más altos suavizan más y pasar de 100 obliga a recortar más ([Adobe](https://helpx.adobe.com/premiere/desktop/add-video-effects/commonly-used-effects/warp-stabilizer-settings.html)) | `vidstab` en ffmpeg (`fn_estabilizar`) |
| Lumetri Color | Corrección básica (balance de blancos, exposición, contraste), Creative (looks e intensidad), curvas, ruedas de color, HSL secundario y viñeta [CONOCIMIENTO] | `eq`, `colortemperature`, `curves`, `colorbalance`, `huesaturation`/`selectivecolor`, `lut3d` en ffmpeg |
| Transiciones de Premiere | Dissolve, Blur Dissolve, Film Dissolve, Luma Fade, Push, Cross Zoom… ([Adobe](https://helpx.adobe.com/premiere/desktop/add-video-effects/types-of-effects/transitions.html)) | `xfade` + `xfade-easing`, `luma` de melt |
| Fusion Titles (Resolve) | Títulos preanimados: lower thirds, callouts, créditos y openers; Text+ con rotación 3D y sombreado ([Uncle](https://tryuncle.com/learn/davinci-resolve/add-text-titles), [Boris FX](https://borisfx.com/blog/how-to-add-text-in-davinci-resolve-titles-5-methods/)) | Nuestro motor html (`txt_rotulo_herramienta`, `ano_etiqueta`, `txt_entrada_escalonada`) |
| Smart Reframe, Magic Mask, Voice Isolation (Resolve) | Reencuadre, máscara de persona y aislamiento de voz con IA [CONOCIMIENTO] | `fn_reencuadre`, `fn_quitar_fondo`, Demucs o DeepFilterNet |
| Final Cut: títulos, generadores, Ken Burns | Títulos básicos y lower thirds; el "Ken Burns" es un paneo y zoom sobre una imagen fija [CONOCIMIENTO] | `cam_paneo_imagen`, sin usar ese nombre |

### 2.5 Técnicas de VFX accesibles: qué son y cómo se construyen

Las duraciones de speed ramp, motion blur, camera shake, light leak, aberración, lens distortion y grano ya están en `investigacion.md` §2 y §4. Aquí va la **construcción**:

| Técnica | Qué es | Construcción desde cero | Motor |
|---|---|---|---|
| Speed ramp | Cambio de velocidad con rampas | curva v(t) → integral → mapa de tiempos → `setpts` por tramos; `tmix` en la parte rápida | ffmpeg + python |
| Motion blur | Estela de movimiento | submuestreo temporal (render a 120 fps + `tmix=frames=2` + `select`) o `dblur` proporcional a la velocidad | ffmpeg / html |
| Camera shake | Temblor | ruido con semilla sobre x, y y rotación, amplitud con decaimiento exponencial y la capa escalada a 1.04 | mlt / html |
| Light leaks | Manchas de luz | 2–3 gradientes radiales grandes con `blur` en `screen`, animados con semilla | html |
| Glow | Halo de luz | `split` → `gblur` 20–40 → `blend=screen` al 20–40 %; en html, `filter: drop-shadow()` o una copia desenfocada detrás | ffmpeg / html |
| Chromatic aberration | Bordes RGB separados | `rgbashift` (desplazamiento uniforme) o, para que crezca hacia los bordes, escalar R y B ±0,5 % por separado y recombinar | ffmpeg |
| Lens distortion | Barril o cojín | `lenscorrection=k1=-0.1:k2=0` (barril) dentro de una transición de zoom | ffmpeg |
| Film grain | Grano animado | `noise=alls=3-5:allf=t`, mejor sobre luma que sobre RGB | ffmpeg |
| Mask reveal | Algo aparece de detrás de una forma o un borde | html: `clip-path` / `mask-image` animados; mlt: `mask_start` + `shape` con luma | html / mlt |
| Parallax 2.5D | Capas a distinta profundidad que se mueven a distinta velocidad | separar fondo y figura (máscara de MediaPipe o capas del kit) → mover cada capa con un factor de profundidad (fondo 0.3×, figura 1×) y una leve escala; en html, `transform: translateZ()` con perspectiva | html (capas) / mlt |
| Kinetic typography | El texto se mueve con el ritmo de la voz | palabras colocadas en sus onsets (WhisperX), escalas por énfasis (prosodia) y cortes de "cámara" entre grupos | html |
| Liquid motion | Formas que se deforman como líquido (blobs, transiciones de gota) | SVG `path` con morphing (interpolar puntos o MorphSVG) o metaballs en Canvas 2D (círculos con `blur` + umbral de contraste, el truco "gooey" de CSS/SVG `feColorMatrix`) | html |
| Trim paths | Un trazo se dibuja o se borra (líneas, iconos, subrayados) | `stroke-dasharray` = longitud y `stroke-dashoffset` animado de L a 0; para "recortar" ambos extremos, animar dasharray y offset a la vez (start/end/offset como en AE) | html |

---

## 3. Legal: resumen

El detalle, con enlaces a cada licencia, está en [`licencias.md`](licencias.md). Lo esencial:

1. **Las técnicas no tienen dueño; los assets sí.** La ley protege la expresión, no las ideas ni los métodos ([17 U.S.C. §102(b)](https://www.law.cornell.edu/uscode/text/17/102); [Decisión Andina 351, art. 7](https://www.tribunalandino.org.ec/decisiones/normativa/DEC351.pdf), aplicable en Colombia). Un "zoom con rebote" o un "karaoke de palabras" se pueden recrear. Un sticker, un preset `.ffx`, un JSON de Lottie, un sonido o un `.cube` ajeno no se copian.
2. **CapCut lo prohíbe expresamente.** Su [Materials License Agreement](https://www.capcut.com/clause/material-license-agreement?lang=en) (22-01-2026):
   - solo permite editar sus materiales "only on the Platform";
   - prohíbe extraerlos, redistribuirlos, usarlos en competencia con CapCut y hacerles ingeniería inversa;
   - si un video mezcla materiales comerciales y no comerciales, todo queda en uso no comercial;
   - sus sonidos comerciales solo valen en CapCut y TikTok.
   
   Sus [ToS](https://www.capcut.com/clause/terms-of-service?lang=en) (15-04-2026) prohíben intentar determinar los "methods or techniques" del servicio por ingeniería inversa. **Nada de CapCut entra en nuestro editor**: ni assets, ni capturas de sus efectos para clonar, ni nombres.
3. **Dos usos**: un asset que se puede meter en *un video* (Pixabay, Sonniss, Envato con licencia) a menudo **no** se puede meter en *la biblioteca de un editor* (redistribución). La biblioteca solo admite lo propio, CC0, MIT/ISC/Apache y OFL.
4. **Lista blanca corta para la biblioteca**:
   - fuentes OFL de Google Fonts;
   - iconos Lucide, Tabler y Phosphor;
   - emojis Noto y Fluent;
   - SFX propios, Kenney (CC0) y Freesound/OpenGameArt solo CC0;
   - gl-transitions (MIT) y xfade-easing (MIT);
   - lumas, LUTs y fugas de luz generados por nosotros.
5. **Ojo con GSAP**: desde 2025 es gratis, pero su licencia prohíbe sin permiso escrito de Webflow los productos con "a visual interface or builder" para crear o editar animaciones que compitan con Webflow ([texto](https://scancode-licensedb.aboutcode.org/gsap-standard-no-charge-2025.html)). Para uso interno no hay problema; si el editor se comercializa con una interfaz visual de animación, hay que pedir aclaración o migrar a anime.js o Motion (MIT).
6. **Revisar en el kit**:
   - `kit/recursos/fonts/menlo*.ttf` es una fuente de Apple: solo dentro de pantallas de Mac recreadas;
   - los codicons de VS Code (CC-BY 4.0) piden atribución;
   - la investigación anterior sugería "emoji de Apple": cambiar a Noto o Fluent.

---

## 4. Diseño de nuestra biblioteca

### 4.1 Principios [CRITERIO]

1. **Pocos efectos, bien elegidos.** 40 efectos cubren lo que hace un reel educativo o tech (§4.3). Los packs comerciales venden miles porque eligen humanos; aquí elige la IA, y cada efecto extra es una oportunidad de equivocarse.
2. **Cada efecto responde a una señal del contenido.** Ningún efecto se aplica "porque queda bonito". El JSON enlaza efecto ↔ señales (`disparadores`) y define cuándo no aplicarlo (`evitar_si`).
3. **Nombres propios genéricos**: "Barrido rápido", no "whip de CapCut"; "Subtítulo por bloques", no "estilo Hormozi".
4. **Paleta y tono del challenge**: claro (`#f6f3ec`), nada oscuro. El foco usa velo claro, el destello es blanco hueso y las fugas de luz son crema.
5. **Motor por naturaleza del efecto**:
   - lo que es **capa gráfica** (texto, SVG, stickers) va a **html** y se compone con alfa;
   - lo que es **mover el plano** (zooms, cortes, congelados, lumas) va a **mlt**;
   - lo que es **tratar píxeles o audio** (aberración, blur por tramos, LUT, croma, estabilizar, voz) va a **ffmpeg**.
6. **Funciones aparte**: lo "inteligente" de CapCut (subtítulos, reencuadre, quitar fondo, silencios, beats, tracking) no son efectos que la IA "elige", sino **preprocesos** que producen datos (`funciones` en el JSON).

### 4.2 Categorías

| Categoría | Para qué | Nº |
|---|---|---|
| `subtitulos` | Lo que se dice, por palabra | 3 |
| `texto` | Títulos, cifras, listas, rótulos y correcciones | 7 |
| `camara` | Punch-in, push-in, zoom al clic, escalera, sacudida y paneo | 6 |
| `transicion` | Cambio de tema o capítulo | 8 |
| `anotacion` | Señalar, enfocar, etiquetar, atajos y ocultar datos | 6 |
| `sticker` | Emoji, icono de concepto, check/cruz y CTA | 4 |
| `imagen` | Golpe RGB, fuga de luz, rampa y congelado | 4 |
| `audio` | Subida y golpe, silencio dramático | 2 |
| + `funciones` | 12 preprocesos (transcripción, reencuadre, fondo, croma, estabilizar, voz, ducking, beats, tracking, curvas, efectos de voz, silencios) | — |
| + `looks` | 3 looks globales | — |

### 4.3 Los 40 efectos

Duraciones en fotogramas a 30 fps. Sonidos con los nombres del banco (`kit/sonido/banco`); *riser*, *impacto* y *brillo* **faltan** en el banco: hay que sintetizarlos o traerlos de Kenney/Freesound CC0.

| # | id | Nombre | Motor | Duración | Easing | Sonido | La IA lo elige cuando… |
|---|---|---|---|---|---|---|---|
| 1 | `sub_bloque` | Subtítulo por bloques | html (ASS de respaldo) | entrada 6 f | back.out(1.7) / power3.out | — | Siempre que hay voz |
| 2 | `sub_palabra_activa` | Palabra activa | html | cambio 2 f | linear | — | Reels y ganchos; menos en clases 16:9 |
| 3 | `sub_palabra_clave` | Palabra clave enfatizada | html | 4 f | back.out(2) | pop (30 %) | Palabra clave, cifra, herramienta; rojo si es error, verde si es éxito |
| 4 | `txt_entrada_escalonada` | Título escalonado | html | 10 f/unidad, stagger 2 f | power3.out | swoosh (40 %) | Inicio de capítulo o tema; gancho |
| 5 | `txt_maquina_escribir` | Máquina de escribir | html / mlt | 1,5 f por carácter | steps | tecla cada 2–3 caracteres | Se dice o se muestra un comando, prompt o URL |
| 6 | `txt_contador` | Contador animado | html | 24 f + remate 6 f | power2.out → back.out | tic cada 3 f + aterriza | **Dato numérico** relevante (no años ni versiones) |
| 7 | `txt_palabra_gigante` | Palabra a pantalla completa | html | 18 f | expo.out | impacto (60 %) | Revelación o énfasis emocional fuerte (solo 9:16) |
| 8 | `txt_rotulo_herramienta` | Rótulo de herramienta | html | 12 f, se sostiene 2,5 s | power3.out | ventana (50 %) | Primera mención de una herramienta o app |
| 9 | `txt_lista_progresiva` | Lista que se construye | html | 8 f por ítem | power3.out | tic (50 %) | "Primero… segundo…", "tres cosas" |
| 10 | `txt_tachar_corregir` | Tachar y corregir | html | 20 f | power2.out + back.out | linea + pop | "No es X, es Y"; mito frente a realidad |
| 11 | `cam_punch_in` | Corte a zoom | mlt | 0 f (corte), ×1.15 | — | impacto suave (15 %) | **Énfasis**, remate o humor con la presentadora en cámara |
| 12 | `cam_push_in` | Acercamiento lento | mlt | 105 f, ×1.08 | sine.inOut | (riser muy bajo) | Tesis del bloque; pausa dramática |
| 13 | `cam_zoom_clic` | Zoom al clic | html (kit) / mlt | 18 f de entrada, 8 f antes del clic | power3.inOut | clic en el press | **Paso a paso en pantalla**, clic o escritura |
| 14 | `cam_zoom_escalera` | Zoom en escalera | mlt | cortes, +0,08 por ítem | — | tic (30 %) | Enumeración con la presentadora |
| 15 | `cam_sacudida` | Sacudida de impacto | mlt | 9 f, ±12 px, decaimiento de 4 f | exponencial | impacto | Revelación fuerte o error grave (máximo 2 por pieza) |
| 16 | `cam_paneo_imagen` | Recorrido por imagen | mlt | 120 f, ×1.12 | sine.inOut | — | Captura o foto fija de más de 2 s |
| 17 | `trn_barrido` | Barrido rápido | mlt / ffmpeg | 10 f | expo in/out | whoosh con pico en el corte | **Cambio de tema** (reels) |
| 18 | `trn_zoom_atravesar` | Zoom a través | mlt | 12 f (6+6) | power3 in/out | whoosh | Entrar en el detalle; cambio de tema |
| 19 | `trn_empujar` | Empujar | ffmpeg / mlt | 10 f | power3.inOut | swoosh (60 %) | Siguiente paso de una secuencia |
| 20 | `trn_disolver_desenfoque` | Disolver con desenfoque | ffmpeg | 12 f | sine.inOut | — | Cambio de idea tranquilo |
| 21 | `trn_destello` | Destello claro | ffmpeg | 8 f | power2 in/out | brillo (50 %) | Antes y después; revelación |
| 22 | `trn_iris` | Apertura desde un punto | html / ffmpeg | 14 f | expo.out | pop (50 %) | Un clic abre algo nuevo |
| 23 | `trn_glitch` | Corte con fallo digital | ffmpeg / mlt | 6 f | steps | zap | Error, bug o seguridad (máximo 2 por pieza) |
| 24 | `trn_cortinilla_luma` | Cortinilla de luminancia | mlt | 15 f, softness 0.2 | sine.inOut | — | **Cambio de capítulo** (sobre todo en clases 16:9) |
| 25 | `ano_flecha` | Flecha dibujada | html | 12 f + punta 4 f | power2.out | linea (40 %) | **Deíctico**: "aquí", "este botón", "arriba a la derecha" |
| 26 | `ano_circulo` | Círculo a mano | html | 15 f | power2.out | linea (40 %) | Igual que la flecha, para elementos pequeños (alternar) |
| 27 | `ano_foco` | Foco con velo claro | html → mlt | 10 f, se sostiene ≥1,5 s | power2.out | swoosh (20 %) | Hay que mirar una zona de una pantalla cargada |
| 28 | `ano_etiqueta` | Etiqueta con línea guía | html | 12 f | power2.out + back.out | pop (40 %) | Nombrar una parte visible de la interfaz |
| 29 | `ano_difuminar_dato` | Difuminar dato sensible | ffmpeg / mlt | mientras sea visible | corte | — | **Siempre** que aparece una clave, token o correo |
| 30 | `ano_atajo_teclado` | Teclas del atajo | html | 6 f + pulsación de 3 f | back.out | tecla | Se menciona un atajo ("Cmd + K") |
| 31 | `stk_emoji` | Emoji con pop | html | 8 f | back.out(2) | pop (40 %) | Emoción explícita o humor |
| 32 | `stk_icono` | Icono de concepto | html | 12 f | back.out(1.7) | pop (40 %) | Concepto con icono claro (seguridad, velocidad, tiempo) |
| 33 | `stk_check_cruz` | Check o cruz animados | html | 14 f | power2.out + back.out | exito / error | Éxito o error; correcto frente a incorrecto |
| 34 | `stk_insignia_cta` | Insignia de llamada a la acción | html | 12 f, se sostiene 2,5 s | back.out | pop | Cierre: "guárdalo", "comenta X" (1 por pieza) |
| 35 | `img_golpe_rgb` | Golpe cromático | ffmpeg | 4 f, 3 px | corte | — | Acompaña a un impacto (tech) |
| 36 | `img_fuga_luz` | Fuga de luz generada | html | 20 f | sine in/out | brillo (40 %) | Cierre emotivo o capítulo (máximo 2) |
| 37 | `img_rampa_velocidad` | Rampa de velocidad | ffmpeg | rampas de 9 f, ×4 | bezier | whoosh o tic-tic | **Espera o carga** en una grabación de pantalla |
| 38 | `img_congelar` | Congelado con marca | mlt + html | 45 f | power2.out | pose | "Fíjate en esto" sobre algo que pasa rápido |
| 39 | `aud_riser_impacto` | Subida y golpe | audio | riser de 45 f | exponencial | riser + impacto | Gran revelación (máximo 2) |
| 40 | `aud_silencio_dramatico` | Silencio dramático | audio | 45 f | corte | — | Frase clave con música de fondo |

**Reparto por motor**: html 22, mlt 9, ffmpeg 7, audio 2 (motor principal; 22 tienen alternativo).

**Cobertura** [CRITERIO]: estos 40 cubren las familias de CapCut que aparecen en reels educativos o tech:
- texto In/Out: pop, subir, escalonado, máquina de escribir, zoom;
- subtítulos: bloque, karaoke, palabra clave;
- transiciones: Basic, Camera, Slide, Blur, Glitch, Light, Mask y luma;
- efectos: zoom, shake, flash, RGB, fuga de luz y congelado;
- stickers: flechas, círculos, emojis, checks e iconos;
- velocidad y funciones inteligentes, vía `funciones`.

Quedan fuera a propósito: retro/VHS, película antigua, fiesta, estilos de IA, efectos de cuerpo salvo el contorno, distortion, split y social media. Son 3 o 4 variantes que se pueden añadir después sin cambiar el esquema.

### 4.4 Cómo decide la IA

**Tabla rápida de contexto → efecto** (lo mismo que codifica `disparadores` en el JSON):

| Si en el contenido hay… | Primera opción | Segunda opción | Nunca |
|---|---|---|---|
| Un dato numérico relevante ("ahorra 3 horas", "el 80 %") | `txt_contador` | `sub_palabra_clave` (si hay más de 2 cifras en la frase) | contador para años o versiones ("2026", "GPT-4") |
| Paso a paso en pantalla con clics | `cam_zoom_clic` + `ano_etiqueta` o `ano_flecha` (cuando ya terminó el zoom) | `ano_foco` | zoom encima de un video de soporte que ya trae el suyo |
| "Aquí", "este botón", "arriba a la derecha" | `ano_flecha` o `ano_circulo` (alternando) | `ano_foco` | flecha + círculo + foco a la vez |
| Cambio de tema | Corte seco (por defecto); con energía, `trn_barrido` | `trn_zoom_atravesar` | más de 2 familias de transición por pieza |
| Cambio de capítulo (bloque del guion) | `trn_cortinilla_luma` (16:9) o `trn_barrido` (9:16) + `txt_entrada_escalonada` | `trn_disolver_desenfoque` | glitch como transición genérica |
| Énfasis emocional | `cam_punch_in` (+ pop si es palabra clave) | `txt_palabra_gigante` (9:16) | punch-in sobre una grabación de pantalla |
| Revelación preparada ("resulta que…") | `aud_riser_impacto` + `txt_palabra_gigante` o `cam_sacudida` | `trn_destello`, `aud_silencio_dramatico` | 3 efectos de impacto juntos |
| Tesis del bloque | `cam_push_in` | `sub_palabra_clave` | push-in más de una vez cada 20 s |
| Enumeración | `txt_lista_progresiva` (pantalla) o `cam_zoom_escalera` (presentadora) | `trn_empujar` entre pantallas | ambos a la vez |
| Primera mención de una herramienta | `txt_rotulo_herramienta` | `ano_etiqueta` si se ve en pantalla | logos de terceros sin permiso |
| Comando, prompt o URL dicho en voz | `txt_maquina_escribir` | `sub_palabra_clave` | máquina de escribir en subtítulos de voz |
| Atajo de teclado | `ano_atajo_teclado` | — | — |
| Error o advertencia | `stk_check_cruz` (cruz) + palabra clave en rojo | `trn_glitch`, `cam_sacudida` | — |
| Éxito ("listo, funciona") | `stk_check_cruz` (check) + `exito` | `sub_palabra_clave` en verde | — |
| "No es X, es Y" | `txt_tachar_corregir` | `trn_destello` | — |
| Espera o carga en pantalla | `img_rampa_velocidad` | corte | rampa con la presentadora hablando |
| Captura fija de más de 2 s | `cam_paneo_imagen` | `ano_foco` | — |
| Emoción o humor explícitos | `stk_emoji` | `cam_punch_in` | emojis decorativos |
| Concepto abstracto con icono claro | `stk_icono` | — | — |
| Clave, token o correo visible | `ano_difuminar_dato` (**obligatorio**, gana a todo) | — | — |
| Cierre | `stk_insignia_cta` | `img_fuga_luz` | "eso es todo, chao" |

**Reglas globales** (en `reglas_globales` del JSON, sacadas de `investigacion.md` y de mi criterio):
- corte seco por defecto (80–90 % de los cambios);
- un acento cada 1,5–3 s en los primeros 10 s y cada 3–5 s después (en clases 16:9, cada 4–8 s);
- como mucho **2 elementos animándose a la vez** y "una cosa nueva a la vez";
- como mucho 2 familias de transición por pieza;
- cámara quieta al menos el 70 % del tiempo;
- sonido en el 30–50 % de los eventos;
- golpes a 0 / +1 f; whoosh y riser con el pico en el evento;
- nunca zoom sobre un video de soporte;
- dentro de la caja segura 9:16 (x 120–888, y 288–1248).

**Algoritmo** (también en el JSON):
1. Detectar señales.
2. Generar candidatos por `disparadores` con puntuación = peso × prioridad.
3. Filtrar por `evitar_si`, formato y `limites` (por pieza, por minuto y separación mínima).
4. Resolver choques por `capa` y por `incompatible_con`.
5. Aplicar densidad y el máximo de elementos simultáneos.
6. Asignar sonido con raleo.
7. Emitir eventos `{t_f, id, parametros}` y validar con hoja de contacto.

### 4.5 Esquema del JSON

```jsonc
{
  "version": "1.0.0",
  "convenciones": { "fps": 30, "unidad_tiempo": "f", "desfase_sonido_f": "…", "formatos": ["9:16","16:9"] },
  "motores":   { "html": {…}, "mlt": {…}, "ffmpeg": {…}, "python": {…}, "audio": {…} },
  "sonidos":   { "<tipo>": { "banco": "<nombre en kit/sonido/banco> | null", "falta": bool, "nivel_db": n } },
  "senales":   { "<id>": { "descripcion": "…", "deteccion": "cómo se detecta (regex, LLM, prosodia, eventos de motor.js)" } },
  "reglas_globales": { densidad, límites simultáneos, paleta, zona segura, prioridad_de_capas, algoritmo },
  "categorias": [ { "id", "nombre", "descripcion" } ],
  "efectos": [ {
    "id": "txt_contador",                 // snake_case, prefijo = categoría
    "nombre": "Contador animado",         // nombre visible, sin marcas
    "categoria": "texto",
    "capa": "texto",                      // para resolver choques: un efecto por capa a la vez
    "descripcion": "…",
    "motor": { "principal": "html|mlt|ffmpeg|audio", "alternativo": "…|null", "implementacion": "receta técnica" },
    "formatos": ["9:16","16:9"],
    "duracion": { "defecto_f": 24, "min_f": 15, "max_f": 36, "sostener": "…", "origen": "documentado|practica|criterio" },
    "easing": { "entrada": "power2.out", "salida": "…" },   // nombres de GSAP como lengua franca
    "parametros": { "<nombre>": { "tipo": "int|float|bool|enum|string|color|point|rect|array<…>",
                                  "min": n, "max": n, "defecto": v, "opciones": [...], "unidad": "…", "descripcion": "…" } },
    "sonido": { "tipo": "<clave de sonidos>", "desfase_f": 0, "probabilidad": 0.7, "nota": "…" } | null,
    "disparadores": [ { "senal": "<id de senales>", "peso": 0..1, "condicion": "opcional" } ],
    "evitar_si": [ "señal o condición en texto" ],
    "incompatible_con": [ "<id de efecto>" ],                // simétrico (validado)
    "limites": { "max_por_pieza": n|null, "por_minuto": n|null, "separacion_min_s": s },
    "prioridad": 1..5
  } ],
  "funciones": [ { "id", "nombre", "equivale_a", "motor", "implementacion", "salida" } ],
  "looks": [ { "id", "nombre", "motor", "implementacion", "por_defecto" } ]
}
```

Decisiones del esquema [CRITERIO]:
- **Easing con nombres de GSAP** (`power3.out`, `back.out(1.7)`, `expo.inOut`) como lengua franca. Para melt y ffmpeg se traducen a keyframes muestreados o a las curvas de xfade-easing, que usan los mismos nombres de Penner.
- **`senales` es un vocabulario cerrado** con método de detección. La IA no inventa señales; si una no existe, se añade al vocabulario.
- **`capa` + `incompatible_con` + `limites`** bastan para evitar el exceso, que es lo que delata a un amateur.
- **`origen`** en la duración separa los valores documentados de los de criterio, para saber qué hay que validar.
- **El JSON no contiene assets**, solo recetas: no hay nada que licenciar en él.

### 4.6 Qué falta para implementarlo

1. Sonidos que faltan en el banco: *riser*, *impacto* y *brillo* (sintetizarlos con `motor_sonido.py` o traerlos de Kenney o Freesound CC0).
2. Lumas PGM generados (lineal, radial, reloj, barras, diagonal) en 1080×1920 y 1920×1080.
3. Helper html de texto (`animarTexto`) con split y stagger, componentes SVG de flecha, círculo, check y teclas, y contador con `Intl.NumberFormat('es')`.
4. Confirmar que **MLT 7.22** acepta keyframes con easing (los tipos que añadió hacia la 7.20); si no, python muestrea la curva y emite keyframes lineales densos.
5. Probar `xfade-easing` en modo expresión con `-filter_complex_threads 1` y medir el tiempo por transición en nuestro equipo.
6. Detector de señales: reglas regex (cifras, atajos, URLs, datos sensibles) + LLM para palabra clave, tesis, revelación, cambio de tema y humor + prosodia para el énfasis.

---

## 5. Qué es documentado y qué es criterio

**Documentado** (fuente primaria con enlace):
- Categorías de transiciones de CapCut (13) y tendencias 2026; pestañas de efectos por plataforma y efectos nombrados; estilos de subtítulos; categorías de filtros; herramientas de la web de CapCut (auto captions, reduce noise, enhance voice, remove background, chroma key, keyframes).
- Textos del Materials License Agreement (22-01-2026) y de los ToS (15-04-2026) de CapCut.
- Firmas de `wiggle`, `loopIn`/`loopOut`, `valueAtTime`, `velocityAtTime` y `smooth`, y los tipos de loop (docsforadobe).
- Warp Stabilizer (Subspace Warp por defecto, Smoothness); transiciones de Premiere (Push, Blur Dissolve, Cross Zoom).
- Valores por defecto de vid.stab.
- Licencias: OFL, Lottie Simple License, Pixabay (20-10-2026), Sonniss, Freesound, OpenGameArt, Kenney, Noto, Twemoji, OpenMoji, Lucide, Tabler, Phosphor, Fluent, gl-transitions, GSAP, BRIA, Ultralytics, codicons.
- 17 U.S.C. §102(b), 37 CFR 202.1(e) y Decisión 351, art. 7.

**Práctica** (tutoriales o guías de terceros):
- nombres de las animaciones de texto In/Out/Loop de CapCut;
- presets de curva de velocidad (Montage, Hero, Bullet, Jump Cut, Flash In/Out);
- los tres estilos de subtítulo más imitados;
- fórmula y valores del inertial bounce;
- contenido de Animation Composer y Motion Bro;
- Resolve Fusion Titles;
- Content ID en la música de Pixabay;
- "Smoothness 50 %" como valor por defecto de Warp Stabilizer (inferido).

**Conocimiento no confirmado**:
- carpetas de Animation Presets de AE más allá de *Fill and Stroke* y *Animate In*;
- secciones de Lumetri;
- funciones de IA de Resolve;
- detalles de los efectos de cuerpo de CapCut.

**Criterio mío**:
- todas las recetas técnicas de §1.2–1.6 y §2.5 (son la forma estándar de construir cada técnica, no lo que hace CapCut por dentro);
- la selección de 40 efectos, sus nombres, duraciones, parámetros, pesos, límites y reglas de decisión;
- la división efectos / funciones / looks;
- el esquema JSON;
- la regla de los "dos usos" (A en la salida / B en la biblioteca) como lectura práctica de las licencias;
- el aviso sobre GSAP para un producto comercial;
- las adaptaciones a la paleta clara (velo claro, destello hueso, fuga crema).

Nada de esto es asesoría legal: antes de vender el editor, que un abogado revise `licencias.md` §2 (CapCut), la cláusula de GSAP y el cumplimiento GPL si se distribuyen binarios.
