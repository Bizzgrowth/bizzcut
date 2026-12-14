# Edición profesional para reels 9:16 y videos de clase 16:9

Investigación para el motor de edición automática (octubre de 2026). Todo está pensado para nuestro equipo: Linux, AMD RX 560 sin OpenGL, `kit/editor/mlt.py` (melt por CPU), `kit/herramientas/render.js` (HTML+GSAP en Chrome por Vulkan, con SwiftShader por CPU como respaldo), `kit/sonido/motor_sonido.py` y ffmpeg 8.1.

## Cómo leer este documento

- **[DOC]**: dato documentado por la plataforma, el fabricante o un tutorial con números explícitos. El enlace va al lado.
- **[PRÁCTICA]**: lo repiten varios tutoriales o herramientas, pero ninguno es una norma.
- **[CRITERIO]**: mi recomendación de oficio para arrancar. Hay que validarla con fotos o una hoja de contacto, nunca abriendo el video en un reproductor.
- A 30 fps, **1 fotograma (f) = 33,3 ms**, 3 f = 100 ms, 15 f = 0,5 s y 30 f = 1 s.

---

## 0. Las recetas en una tabla

Duraciones a 30 fps. "Desfase" es dónde cae el sonido respecto al evento visual (0 = mismo fotograma, negativo = antes).

| Efecto | Qué es / cuándo | Duración | Easing | Motion blur | Sonido y desfase | Cómo lo hacemos |
|---|---|---|---|---|---|---|
| Corte seco | La transición por defecto (80–90 % de los cortes) | 0 f | — | — | Ninguno, o el SFX del contenido que entra | `mlt.py`: clips contiguos |
| Whip pan | Cambio de tema o de lugar con energía | 8–12 f en total (4–6 por lado) [PRÁCTICA: 10 f en AE, 15 f en Premiere, 7 f en Shotcut] | In-out fuerte (expo o quart): la velocidad máxima cae justo en el corte | Sí, mucho: blur direccional de unos 50–100 px en el eje del movimiento | Whoosh con el **pico en el corte**, empezando 4–8 f antes [PRÁCTICA] | Chrome/GSAP: `x` ±1080 px con `expo.inOut` y blur por submuestreo (ver 2.6). ffmpeg: `xfade=slideleft` con easing (xfade-easing) + `dblur` |
| Zoom transition | Entrar "dentro" de algo: de la captura al detalle o al siguiente bloque | 12 f (6 + 6) [DOC: 4kshooters, 100 %→300 % seis fotogramas antes y después del corte] | Clip A ease-in (acelera hacia el corte), clip B ease-out | Sí: zoom o radial blur, obturador ≥300° en AE | Whoosh o swoosh con pico en el corte y un sub-impact suave a 0 f | Chrome: `scale` 1→3 con `power3.in`, corte, 3→1 con `power3.out`; los bordes en espejo evitan ver negro |
| Match cut | Continuidad de forma o posición (un círculo pasa a ser un botón, por ejemplo) | 0 f | — | No | Continuo o un "hit" sutil a 0 f | Alinear los centros de los objetos en ambas escenas (planificarlo en el `.py`) |
| J-cut / L-cut | El audio se adelanta (J) o se arrastra (L) al cambiar de plano. Sobre todo en clases 16:9 | 6–15 f de solape (0,2–0,5 s); hasta 2 s para anticipar un bloque grande [DOC: Epidemic/Adobe hablan de ~0,5 s] | — | — | Es audio de diálogo, no SFX | `mlt.py`: la pista de audio empieza antes o termina después que la de video |
| Luma wipe | Cambio de capítulo suave, más editorial que "reel" | 10–20 f | Lineal o sine in-out; softness 0,1–0,3 | No | Nada, o un "air" muy bajo | melt: transición `luma` con `resource=` un PGM propio y `softness=0.2` |
| Glitch | Tema tech o error; solo en cortes puntuales | 4–10 f (2–5 por lado) [PRÁCTICA: filmbro usa 5 + 5] | Escalonado: saltos, sin curva | No: el glitch mismo es el "desenfoque" | Glitch o stutter digital clavado a 0 f, de 2–6 f de largo | frei0r `glitch0r` + `rgbsplit0r` en melt, o ffmpeg `rgbashift` + `noise` por tramos |
| Film burn / light leak | Cierre emotivo o paso de tiempo; máximo 1–2 por reel | 15–30 f; Remotion usa 20 f [DOC] | Sube durante la primera mitad y baja en la segunda; pico de luz en el corte | No | Shimmer o whoosh muy suave, con el pico en el corte | Fuga de luz generada en Chrome (gradientes radiales con `mix-blend-mode: screen`) o clip en `screen`. Ver 4.4 |
| Blur dissolve | Transición tranquila entre dos ideas | 8–15 f | Sine in-out | El blur gaussiano es el efecto | Ninguno o un swell suave | ffmpeg: `gblur` 0→20→0 + `xfade=fade`; Chrome: `filter: blur()` |
| Push / slide | La pantalla nueva empuja a la anterior; listas, pasos | 8–14 f | Cubic o quint in-out | Ligero (20–40 px) | Swoosh con el pico en el punto medio | ffmpeg `xfade=slideleft` / `coverleft` / `revealleft`; Chrome con `power3.inOut` |
| Spin | Golpe de energía, cambio fuerte | 8–12 f | Expo in-out | Sí, rotacional | Whoosh con pico en el corte | Chrome: `rotation` ±90–180° + `scale` 1→1.3 y blur por submuestreo |
| Shape mask / iris | Revelar algo desde un punto (cursor, botón) | 10–18 f | Ease-out (expo o back) | No | Pop o swoosh corto a 0 f | ffmpeg `xfade=circleopen`; Chrome: `clip-path: circle()` |
| Punch-in | Corte a zoom sobre la palabra clave | 0 f (corte), o un "snap" de 2–4 f | Ninguno, o expo.out | No | Opcional: impact grave suave o "thud" a 0 f | `mlt.py` `zoom=[(t, 1.15)]`, anclado al **onset** de la palabra (WhisperX) |
| Push-in suave | Énfasis lento en una tesis o insight. El único movimiento suave permitido | 2–5 s, de 1.00 a 1.06–1.10 | Sine in-out o lineal | No | Ninguno, o un riser muy bajo | `mlt.py` con zoom de varios keyframes; una sola vez por idea |
| Camera shake | Impacto: revelación, número grande | 6–12 f | Decaimiento exponencial | Opcional | Impact o bass hit a 0 f | Chrome: `x/y` aleatorio ±8–20 px y `rotation` ±0,5–1,5°, amplitud × e^(−t/4f) |
| Speed ramp | Solo en b-roll o grabación de pantalla, nunca con la presentadora hablando | Rampa 6–12 f, de 100 % a 200–400 % y de vuelta a 100 % | Bézier in-out | Sí, cuando acelera | Whoosh durante la parte rápida | ffmpeg `setpts` por tramos con `tmix` o melt `timewarp` |
| Subtítulo pop | Entrada de cada bloque | 6 f (100 ms de subida y 100 ms de asentamiento) | back.out(1,7): 80 %→112 %→100 % | No | Pop solo en palabras clave, no en cada bloque, a 0 f | Chrome/GSAP o ASS `\t` (ver 3.6) |
| Palabra activa (karaoke) | Resaltar la palabra que se está diciendo | Cambio a 0 f del onset; transición de color 2–3 f | Lineal | No | Ninguno | ASS: un evento por palabra; Chrome: clase `.activa` |
| Flecha o círculo que se dibuja | Señalar algo en la captura | Flecha 10–15 f, círculo 12–18 f, subrayado 8–12 f | Ease-out (power2/3) | No | Swoosh o marker corto, empezando a 0 f | SVG `stroke-dashoffset` con GSAP |
| Spotlight | Oscurecer o desenfocar el resto de la pantalla | Entrada 8–12 f; se sostiene ≥1,5 s | Ease-out | No | Ninguno, o un swoosh muy suave | Chrome: máscara con `box-shadow: 0 0 0 9999px rgba(...)` o `backdrop-filter` |
| Zoom al clic (grabación de pantalla) | Seguir la acción del cursor | Entrada 15–24 f empezando 6–10 f **antes** del clic; salida 15–24 f | Ease in-out (cubic o expo) | Ligero | Clic a 0 f del "press" | `motor.js` (cámara/zoom), que ya existe |
| Riser → impact | Gran revelación o cambio de bloque | Riser de 1–2 s en social [PRÁCTICA] | — | — | Pico del riser = frame del impact = frame del reveal | `motor_sonido.py`: colocar el riser en t_reveal − duración |

---

## 1. Transiciones

### 1.1 Principios

1. **El corte seco es la transición.** En reels y talking heads profesionales el 80–90 % de los cambios son cortes secos o jump cuts [CRITERIO, coherente con la guía de TikTok, que pide "DIY, not overly polished" ([TikTok Ads, creative best practices](https://ads.tiktok.com/help/article/creative-best-practices?lang=en))]. Una transición con efecto marca un **cambio de bloque** (tema, lugar o capítulo), no cada frase.
2. **Una familia por pieza.** Elegir 1–2 transiciones "firma" (por ejemplo whip pan para cambio de tema y zoom transition para entrar en un detalle) y repetirlas. Mezclar glitch, spin y film burn en 60 s es lo que delata a un amateur [CRITERIO].
3. **El movimiento sigue la lógica del contenido:** slide a la izquierda para "siguiente paso", zoom para "entrar en", iris desde el cursor para "esto se abre aquí" [CRITERIO].
4. **La velocidad máxima va en el corte.** En whip, zoom y spin el clip A acelera hacia el corte (ease-in) y el B desacelera desde él (ease-out). El ojo no ve el empalme porque en ese instante todo está borroso ([4kshooters, Sam Kolder](https://www.4kshooters.net/2017/02/18/creating-the-appealing-sam-kolders-smooth-zoom-in-and-zoom-out-transition-effects-in-premiere-pro-cc)).

### 1.2 Notas por transición

- **Whip pan.** Las fuentes dan entre 7 y 15 f: 5 + 5 f en After Effects ([PhotoFocus](https://photofocus.com/software/tutorials-software/easy-whip-swish-pan-in-after-effects/)), 5 f antes y 10 f después con Directional Blur de 250 a 90° en Premiere ([tutvid](https://tutvid.com/premiere-pro/whip-pan-blurring-transition-effect-premiere-pro/)) y unos 7 f en Shotcut ([foro Shotcut](https://forum.shotcut.org/t/motion-blur-pan-transition-whip-pan-tutorial-part-one-now-completed/20760)). El whoosh se sincroniza con el pico del blur ([MiraCamp](https://www.miracamp.com/learn/premiere-pro/whip-transition)). **Receta:** 10 f, `expo.inOut`, desplazamiento de un ancho de pantalla, blur direccional proporcional a la velocidad y whoosh que arranca en −6 f con el pico en 0.
- **Zoom transition (estilo Sam Kolder).** Dos keyframes: 100 % seis fotogramas antes del corte y 300 % seis después, Mirror en los bordes y obturador ≥300° para el motion blur ([4kshooters](https://www.4kshooters.net/2017/02/18/creating-the-appealing-sam-kolders-smooth-zoom-in-and-zoom-out-transition-effects-in-premiere-pro-cc)). El easing es Ease Out en el primero y Ease In en el segundo ([Boris FX](https://borisfx.com/blog/how-to-do-a-zoom-transition-in-premiere-pro-4-steps/)).
- **J/L cut.** Se arranca con un solape de medio segundo y se llega a 2 s para crear anticipación antes de un bloque grande ([Epidemic Sound](https://www.epidemicsound.com/blog/j-cuts-and-l-cuts/), [Adobe](https://www.adobe.com/creativecloud/video/discover/j-cut-and-l-cut), [Filmdaft](https://filmdaft.com/the-l-cut-and-j-cut-how-film-editors-use-audio-to-control-time/)). Primero se hace el corte seco con buen ritmo y después se separa el audio. En los videos de clase 16:9 sirve para que la voz de Dayanne "llegue" antes que la pantalla del siguiente paso.
- **Glitch.** Capa de ajuste de 5 f a cada lado del corte, 10 f en total ([Filmbro](https://filmbro.com/blogs/tutorials/how-to-create-a-rgb-glitch-transition-in-premiere-pro)). Otras guías bajan a 2–4 f. Solo encaja con temas de tecnología o de error, y nunca más de 2 por pieza [CRITERIO].
- **Light leak / film burn.** Se pone en `Screen` encima del corte y el destello más brillante se alinea con el cambio ([tutvid](https://tutvid.com/premiere-pro/create-light-leak-transition-premiere-pro/)). Remotion lo hace con 20 f: se revela en la primera mitad y se retrae en la segunda ([Remotion light leaks](https://www.remotion.dev/docs/light-leaks)). Con nuestra paleta clara (`#f6f3ec`) una fuga cálida en `screen` casi no se ve, así que conviene un **flash cálido a blanco hueso** más que naranja quemado [CRITERIO].
- **Luma wipe.** En MLT, `luma` acepta como `resource` un PGM o cualquier "producible video". Sin recurso hace un dissolve. `softness` va de 0.0 (borde duro) a 1.0 ("too soft"), y existen `reverse` e `invert` ([MLT TransitionLuma](https://www.mltframework.org/plugins/TransitionLuma/)). **No tenemos lumas instalados** (`/usr/share/mlt-7` no trae PGM). Generarlos con Python (gradientes lineales, radiales, de reloj o de "barras") es trivial y evita licencias. Los lumas de la KDE Store son a menudo CC0, como "55 wipe film strip" ([KDE Store](https://store.kde.org/p/1202291)).
- **xfade de ffmpeg.** Nuestra versión 8.1 trae 58 transiciones (`ffmpeg -h filter=xfade`): fade, wipe*, slide*, smooth*, circleopen/close, circlecrop, rectcrop, radial, dissolve, pixelize, diag*, *slice, hblur, fadegrays, squeezeh/v, zoomin, fadefast/slow, *wind, cover*, reveal* y `custom` con `expr`. **Todas son lineales**: xfade no tiene parámetro de easing. Eso se arregla con [xfade-easing](https://github.com/scriptituk/xfade-easing) (MIT), que inyecta curvas de Penner (cubic, expo, back, elastic…) en `transition=custom:expr=…` sobre el ffmpeg normal (con `-filter_complex_threads 1`, más lento) y además porta transiciones de gl-transitions a expresiones de CPU.

---

## 2. Zooms y cámara

### 2.1 Punch-in frente a push-in

| | Punch-in (corte a zoom) | Push-in suave |
|---|---|---|
| Qué es | Corte duro a una escala mayor sobre una palabra | Acercamiento continuo y lento |
| Escala | 1.10–1.25 [CRITERIO; las fuentes no publican cifras]. Por encima de 1.3 se nota la pérdida de resolución en 1080p | 1.00 → 1.06–1.10 |
| Cuándo | Palabra fuerte, cifra, remate, cambio de tono. Ocultar un jump cut: si el plano "salta", se alterna 1.0 / 1.15 en cortes consecutivos ([FireCut](https://firecut.ai/blog/what-are-jump-cuts-a-guide-to-mastering-modern-video-editing/), [1of10](https://1of10.com/blog/what-is-a-jump-cut/)) | La tesis, el insight. "La única cámara suave" ([Tella skills](https://www.tella.com/skills/add-zooms)) |
| Sincronía | **En el onset exacto de la palabra**: "a hard-cut zoom reads as intentional only when it lands exactly on the word's onset" ([Tella](https://www.tella.com/skills/add-zooms)) | Empieza con la frase y termina con ella |
| Sostener | Hasta el final de la frase o el siguiente corte (1–3 s); luego se sale con otro **corte**, no con un zoom out animado | 2–5 s y corte |
| Variante "ratchet" | Listas: cada ítem sube un escalón (1.0 → 1.08 → 1.16) y al final se corta de vuelta a 1.0 ([Tella](https://www.tella.com/skills/add-zooms)) | — |

**Regla anti-"cámara que flota"** (ya está en `mlt.py`, y la confirman las fuentes):
1. Ningún movimiento sin motivo: una palabra, un clic o un cambio de bloque.
2. Todo movimiento **entra y se detiene** (ease-out). La cámara está quieta más del 70 % del tiempo [CRITERIO].
3. Nada de zoom continuo de principio a fin ni de paneos laterales de "respiración".
4. Nunca zoom encima de un clip que ya trae movimiento propio (los videos de soporte ya tienen su cámara).
5. Si varios zooms se solapan, se combinan con un envolvente de máximo para que el release se suavice y no salte ([Tella](https://www.tella.com/skills/add-zooms)).

### 2.2 Zoom en grabaciones de pantalla (estilo Screen Studio)

- Screen Studio crea los zooms a partir de los clics. La duración y el nivel se ajustan por zoom, y existe "Instant Animation" para un zoom sin easing ([Screen Studio, adding & editing zooms](https://www.screen.studio/guide/adding-editing-zooms), [instant zoom](https://www.screen.studio/guide/instant-zoom)).
- Los usuarios piden que el zoom **empiece antes** del clic porque por defecto llega tarde ([hub.screen.studio](https://hub.screen.studio/p/change-the-zoom-in-default-start-to-1-sec-earlier)). **Receta:** el zoom arranca 6–10 f antes del clic, entra en 15–24 f con `power3.inOut`, se mantiene durante toda la acción (escritura, menú) y sale en 15–24 f cuando el cursor se va lejos. Escala 1.5–2.0 en pantallas de Mac a 1080p [CRITERIO]. `motor.js` ya hace cámara, cursor y clics: esto son parámetros.
- Los clones open source (Recordly, OpenScreen, Screenize) suavizan el cursor y le añaden motion blur ([Abduzeedo, Recordly](https://www.abduzeedo.com/recordly-free-open-source-screen-recorder-auto-zoom), [Hongkiat, OpenScreen](https://www.hongkiat.com/blog/openscreen-screen-studio-alternative/)). Cursor: escala 1.2–1.5× respecto al real y onda de clic de 10–15 f (radio de 0 a 40 px con fade-out) [CRITERIO].

### 2.3 Speed ramps

- Se fija un keyframe al inicio y otro al final del cambio. Cuanto más juntos estén, más brusca es la aceleración. Se suavizan con interpolación Bézier ([beverlyboy](https://beverlyboy.com/filmmaking/how-to-smooth-speed-ramps-in-premiere-pro/)). Bajar de 100 % exige interpolar fotogramas (Optical Flow) ([Uncle, Resolve](https://tryuncle.com/learn/davinci-resolve/how-to-speed-ramp-in-davinci-resolve)). En Motion, el ease por defecto dura 20 f ([Apple Motion](https://help.apple.com/motion/mac/5.2/en.lproj/motn1374383b.html)).
- **Para nosotros:** solo en grabaciones de pantalla largas, como "acelerar mientras carga" (100 % → 300–800 % → 100 %, rampas de 6–12 f) con un whoosh o "tick-tick" durante la parte rápida. **Nunca** sobre la presentadora, porque rompe el lip-sync.

### 2.4 Camera shake de impacto

- La wiggle de After Effects toma dos parámetros: frecuencia por segundo y amplitud, por ejemplo `wiggle(5,30)` ([Creative Bloq](https://creativebloq.com/how-fake-camera-shake-after-effects-9113116), [Motion Array](https://motionarray.com/tutorials/after-effects-tutorials/how-to/how-to-create-basic-camera-shake-in-after-effects)). Suele ir con un flash, un slow motion previo y un golpe de música ([Boris FX](https://borisfx.com/blog/shake-effect-after-effects-tutorial/)).
- **Receta de impacto** [CRITERIO]: 6–12 f, desplazamiento ±8–20 px (en 1080 de ancho), rotación ±0,5–1,5°, frecuencia de unos 15–20 Hz (cambia cada 2 f) y amplitud con decaimiento `A·e^(−f/4)`. Se acompaña de impact o bass hit a 0 f. Para que no se vean bordes, la capa se escala a 1.04. Máximo 1–2 por reel.

### 2.5 Motion blur: cuándo

- Sí: whip, zoom transition, spin, slides rápidos y texto que entra volando más de 60 px por fotograma.
- No: punch-in (es un corte), pop de subtítulos o zooms lentos.
- Un obturador de 180° equivale a desenfocar el 50 % del desplazamiento por fotograma ([Voukoder forum](https://www.voukoder.org/forum/thread/805-integrate-tmix-ffmpeg-to-voukoder-for-premiere/)).

### 2.6 Cómo hacer motion blur sin GPU

1. **Submuestreo temporal** (el método correcto): se renderiza el tramo rápido a 4× (120 fps) en `render.js` y luego `ffmpeg -vf "tmix=frames=2:weights='1 1',select='not(mod(n\,4))',setpts=N/30/TB"`. Así se promedian 2 de cada 4 subfotogramas (obturador de 180°). Con `tmix=frames=4` serían 360°. Solo se hace en los 8–12 f de la transición, porque multiplica el tiempo de render.
2. **Blur direccional** con ffmpeg `dblur=angle=0:radius=N` aplicado por tramos (`enable='between(t,a,b)'`), con el radio proporcional a la velocidad. Es más barato y se ve "plano", pero sirve para el whip.
3. **No** usar `minterpolate` para esto: es lento e introduce artefactos.

### 2.7 Zoom en ffmpeg: cuidado

`zoompan` tiembla porque redondea a píxeles enteros. El ticket #4298 sigue abierto desde 2015. Escalar al doble antes reduce el temblor sin eliminarlo, y además hay que fijar `s=`, porque por defecto saca hd720 ([trac #4298](https://trac.ffmpeg.org/ticket/4298), [ffmpeg-trac 2025](https://ffmpeg.org/pipermail/ffmpeg-trac/2025-March/072904.html)). **Conclusión:** los zooms se hacen en melt (`affine`/`qtblend`, con subpíxel) o en Chrome (transform CSS), no con `zoompan`.

---

## 3. Subtítulos y tipografía

### 3.1 Estilos de referencia

| Estilo | Fuente | Caja | Palabras por bloque | Énfasis | Animación | Fuente de la info |
|---|---|---|---|---|---|---|
| Hormozi (clásico) | "The Bold Font" (en realidad el preset de CapCut ≈ Montserrat Bold/Black), MAYÚSCULAS | Sin caja; sombra; borde | 1–3, y CapCut dice "4–6 palabras en 2 líneas" | Palabra clave en amarillo, a veces verde o rojo, y **más grande** (se parte el bloque cuando se dice) | Pop | [Submagic](https://www.submagic.co/blog/how-to-make-alex-hormozi-captions), [Kapwing](https://www.kapwing.com/explore/hormozi-style-captions-template), [VidPros](https://vidpros.com/learn-secrets-hormozi-style-video-captions/) |
| Hormozi (actual) | **Anton**, mayúsculas | Sombra ligera + **trazo amarillo** | 1–3 | Color por palabra | "Pop-in de abajo hacia arriba" | [Submagic](https://www.submagic.co/blog/how-to-make-alex-hormozi-captions) |
| MrBeast | **Komika Axis** (licencia dudosa: hay quien dice "personal use") | Contorno negro grueso + sombra | 1–2, palabra a palabra | Verde o rojo en términos clave | Pop | [designbeep](https://designbeep.com/2025/12/14/mrbeast-font/), [Submagic](https://www.submagic.co/blog/how-to-make-captions-like-mrbeast) |
| Ali Abdaal (Shorts) | Script o manuscrita en sentence case | Sin caja; al **lado** del orador, no encima | Frase a frase, no palabra a palabra | Amarillo en palabras clave | Revelado por frase; planos de 2–5 s | [Choppity](https://www.choppity.com/tools/recreate-video-editing-style/ali-abdaal/) |
| Iman Gadzhi | Montserrat (según una guía de vendor) | Texto grande | — | — | Cortes rápidos, zooms | [SendShort](https://sendshort.ai/guides/iman-gadzhi-style/) |

> Todas estas fuentes son blogs de herramientas, no guías oficiales de los creadores. Las fuentes tipográficas exactas se confirman mirando fotogramas reales.

### 3.2 Qué fuente usar nosotros

Todas estas tienen licencia **OFL** (libres para uso comercial): Montserrat 800/900, Anton, Bebas Neue, Poppins 700–900, Inter 700–900, **Plus Jakarta Sans 800** (ya está en `kit/recursos/fonts/jakarta-800.woff2`) y Archivo Black. Evitamos "The Bold Font" y Komika Axis por la licencia dudosa. **Ninguna está instalada en el sistema** (`fc-list`), así que para ASS/libass hay que pasar `fontsdir=` en el filtro `subtitles`. En Chrome se cargan como woff2, igual que hoy.

**Recomendación** [CRITERIO]:
- **Reels "energía"**: Montserrat 900 o Jakarta 800 en MAYÚSCULAS, 1–3 palabras por bloque.
- **Reels educativos y clases**: Inter 700–800 en sentence case, 3–6 palabras en 1–2 líneas. Es más legible y menos "gritón", y encaja con la paleta clara del challenge.

### 3.3 Tamaño, posición y zonas seguras (1080×1920)

Zonas seguras publicadas (todas para anuncios, porque las plataformas solo publican esas) ([Socialync](https://www.socialync.io/tools/safe-zones)):

| Plataforma | Arriba | Abajo | Izq. | Der. | Estado |
|---|---|---|---|---|---|
| TikTok | 240 | 660 | 120 | 120 (columna de botones de 180 px de ancho desde y=840) | Márgenes de la plantilla oficial de TikTok; la columna la midió Socialync |
| Instagram Reels | 269 (14 %) | 672 (35 %) | 65 (6 %) | 65 (6 %) | Meta |
| YouTube Shorts | 288 | 672 | 48 | 192 | Google ([Revid](https://www.revid.ai/youtube-shorts-safe-zone)) |
| Facebook Reels | igual que IG | | | | No confirmado por Meta |
| X / Threads | sin datos publicados | | | | Usar la intersección |

**Intersección de todas (la caja que vale para todo):** x 120–888, y 288–1248, es decir 768 × 960 px. Dos consecuencias:
- La caja segura **no está centrada en x**: la columna de botones de la derecha la empuja. Un subtítulo centrado en x = 540 debe medir **≤ 696 px de ancho** (2 × (888 − 540)).
- Todo lo importante va **por encima de y = 1248**.

Otras medidas publicadas son más laxas: 108/320/60/120 px para Reels ([First Pier](https://www.firstpier.com/resources/instagram-ad-safe-zones)) o 300 px abajo para Shorts ([Postplanify](https://postplanify.com/tools/youtube-shorts-safe-zone-checker)). Remotion tiene superposiciones calibradas con capturas de iOS ([Remotion social safe zones](https://www.remotion.dev/elements/overlays/social-safe-zones/)). Usamos la intersección estricta para lo crítico y las laxas solo para decoración.

**Para la pantalla dividida** (referencia arriba en y 0–960, persona abajo en y 960–1920) [CRITERIO]:
- **Subtítulos sobre la costura, en y ≈ 900–1050.** Ahí no tapan ni la referencia ni la cara, y caen dentro de todas las zonas seguras.
- **Cara de la presentadora**: ojos hacia y ≈ 1100–1200. Lo que quede por debajo de 1248 lo tapan el nombre de usuario y el texto del post.
- **Referencia de arriba**: lo importante entre y 288 y 900. La franja 0–288 la tapan la barra de estado y las pestañas.

**Tamaño** [CRITERIO, contrastado con los ejemplos]:
- En 1080 de ancho: **72–96 px** para mayúsculas pesadas de 1–3 palabras y 60–72 px para sentence case de 2 líneas. Captacity usa `font_size=130` en su ejemplo, que es demasiado para más de 2 palabras ([captacity](https://github.com/unconv/captacity)).
- Interlineado de 1.0–1.1 en mayúsculas.
- Máximo 2 líneas y unos 15 caracteres por línea (Submagic, en Premiere).
- Ritmo: TikTok recomienda **5–10 palabras por segundo** cuando hay texto ([TikTok Ads](https://ads.tiktok.com/help/article/creative-best-practices?lang=en)).

### 3.4 Palabra activa (karaoke) y énfasis

- **Bloques**: se parten por pausas (más de 150 ms) y por puntuación. 1–3 palabras en estilo Hormozi, 3–6 en educativo. Un bloque nunca cruza un corte de plano [CRITERIO].
- **Palabra activa**, tres opciones de menor a mayor ruido visual:
  1. Cambio de color (blanco o tinta → amarillo `#FFD60A`/`#FACC15`, o un acento de marca).
  2. Color + escala 108–115 %.
  3. "Pill" o caja redondeada detrás de la palabra (radio 12–16 px, padding 6–10 × 12–16 px) que salta de palabra en palabra en 2–3 f.
- **Palabras clave** (cifras, nombres, verbos de acción): un color de énfasis distinto (verde `#22C55E` para lo positivo, rojo `#EF4444` para lo negativo o los errores) y +2–4 pt ([lilys.ai/CapCut](https://lilys.ai/en/notes/create-youtube-shorts-20260115/capcut-hormozi-captions)). Máximo 1 por bloque.
- **Alternativas al "texto blanco con borde negro"** (lo que pide el dueño) [CRITERIO]:
  - **Tinta sobre pastilla clara**: texto `#1d1b16` sobre una caja `#f6f3ec` al 92 % con sombra `0 8px 24px rgba(0,0,0,.18)`. Es nuestro idioma visual y se lee sobre cualquier fondo.
  - **Blanco con sombra suave** (`0 4px 0 rgba(0,0,0,.35)` + `0 0 24px rgba(0,0,0,.25)`) en lugar de un trazo duro.
  - **Trazo de color** (estilo Hormozi actual, en amarillo) **solo** en la palabra activa.
- **Emojis**: 1 cada 3–5 bloques como mucho, solo cuando refuerzan, nunca decorativos. Tamaño de 1.2–1.5× la altura de las mayúsculas, sobre el bloque o a su lado. Pop con rotación de −10° a 0° en 6–8 f. Emoji de Apple o Noto, con Noto Color Emoji bajo licencia OFL.

### 3.5 Animación de entrada y salida

| Animación | Duración | Curva | Uso |
|---|---|---|---|
| Pop | 6 f: de 80 % a 112 % en 3 f y de vuelta a 100 % en 3 f | `back.out(1.7)` en GSAP | Estilo Hormozi o MrBeast, palabra a palabra |
| Slide-up + fade | 6–8 f, desde 20–40 px abajo | `power3.out` (Material: entrada desacelerada de unos 225 ms) | Educativo |
| Typewriter | 1–2 f por carácter | `steps` | Código o prompts en pantalla, no subtítulos de voz |
| Salida | Corte seco al siguiente bloque, o fade de 3–4 f | `power2.in` | — |

Las guías de vendors dan 100–150 ms de crecimiento para TikTok, 150–200 ms para Shorts y 120–180 ms para Reels, con una escala máxima de 110–120 % ([skillselion](https://skillselion.com/skills/josiahsiegel/claude-plugin-marketplace/viral-video-animated-captions), [zvid docs](https://docs.zvid.io/docs/structure/subtitle/)) [PRÁCTICA, fuentes débiles]. Material recomienda unos 225 ms para entrar, 195 ms para salir, y avisa de que más de 400 ms se siente lento ([Material motion](https://m1.material.io/motion/duration-easing.html)) [DOC, aunque es de UI].

### 3.6 Implementación con ASS/libass (por CPU, dentro de ffmpeg)

Etiquetas clave ([Aegisub ASS tags](https://aegisub.org/docs/latest/ass_tags/)):
- `\k`, `\kf` y `\ko` se miden en **centisegundos**. `\t`, `\fad` y `\move` en **milisegundos**.
- Los colores van en BGR: `#FFE600` se escribe `\c&H00E6FF&`.
- `\fscx`/`\fscy` se aplican después del hinting, así que son mejores que `\fs` para animar.
- `\blur` es preferible a `\be`.
- `\t(t1,t2,accel,tags)`: con `accel` = 1 la animación es lineal, con menos de 1 rápida y luego lenta (ease-out), con más de 1 ease-in.
- Fijar `PlayResX: 1080` y `PlayResY: 1920`, más `ScaledBorderAndShadow: yes`.

Ejemplo de pop con palabra activa, un evento por cada ventana de palabra:

```
Dialogue: 0,0:00:01.20,0:00:01.55,Cap,,0,0,0,,{\an5\pos(540,960)\fscx80\fscy80\t(0,100,0.5,\fscx112\fscy112)\t(100,200,0.5,\fscx100\fscy100)}ESTO ES {\c&H00E6FF&}CLAUDE{\c&HFFFFFF&}
```

Se quema con `ffmpeg -vf "subtitles=caps.ass:fontsdir=kit/recursos/fonts"`. Limitaciones de ASS: no hay cajas redondeadas reales (se simulan con `\p` dibujos vectoriales o `BorderStyle=3`, que da cajas rectas), no hay sombras suaves de verdad y el easing es limitado. **Para el look de "pastilla" y las sombras suaves, Chrome/GSAP es mejor** y ya lo tenemos. ASS sirve para sacar volumen rápido.

---

## 4. Efectos visuales y motion graphics

### 4.1 Anotaciones sobre capturas (lo que más rinde en reels tech y educativos)

| Elemento | Receta | Exceso |
|---|---|---|
| Flecha dibujada | Trazo SVG de 6–10 px, `stroke-dashoffset` en 10–15 f con `power2.out`, punta que aparece al final (pop de 4 f) | Más de 1 flecha a la vez, o flechas que tiemblan |
| Círculo o óvalo a mano | 12–18 f, trazo irregular (path con un poco de ruido), sin cerrar del todo (sobrepasa unos 20°) | Círculos perfectos de "PowerPoint" |
| Subrayado o marcador | 8–12 f de izquierda a derecha; marcador al 35–45 % de opacidad detrás del texto | Subrayar frases enteras |
| Callout / etiqueta | Pastilla con 1–4 palabras, pop de 6 f, conectada con una línea fina al punto | Párrafos en callouts |
| Spotlight | Oscurece el resto al 40–60 % (o blur de 8–12 px) en 8–12 f, sostenido ≥1,5 s o mientras se habla de eso | Spotlight + zoom + flecha a la vez |
| Zoom a la región | Se combina con el spotlight: primero el zoom (15–24 f) y luego la marca | Zoom y marca en el mismo frame |

Regla [CRITERIO]: **una sola cosa nueva a la vez**. Cada anotación aparece cuando la voz la nombra (0 a −3 f), se queda mientras se habla de ella y se va con un corte o un fade de 4–6 f. Si en un mismo frame hay más de 2 elementos animándose, sobra uno.

### 4.2 Elementos de retención

- **Barra de progreso**: 6–8 px pegada al borde superior o inferior. Ojo: en IG y TikTok queda bajo la UI. Útil en clases 16:9, dudosa en reels [CRITERIO].
- **Contadores o números** que suben: 15–30 f con `power2.out`, y un "tick" de sonido cada 2–3 f como máximo (si no, satura).
- **Stickers o íconos**: pop con overshoot y rotación ligera, máximo 1 cada 3–5 s.
- TikTok pide "transitions, stickers, and graphics… to retain engagement" ([TikTok Ads](https://ads.tiktok.com/help/article/creative-best-practices?lang=en)) [DOC].

### 4.3 Textura y lente: cuándo sí y cuándo es exceso

| Efecto | Sí | Exceso | Implementación CPU |
|---|---|---|---|
| Grano | 2–5 % de opacidad, uniforme y animado, para "pegar" capas generadas con video real | Grano visible en una pantalla de Mac (parece compresión) | ffmpeg `noise=alls=4:allf=t` · frei0r `rgbnoise` · melt `grain` |
| Viñeta | 10–15 % en talking heads | Viñeta oscura en la paleta clara del challenge (choca con la regla "nada oscuro") | ffmpeg `vignette=PI/5` · frei0r `vignette` |
| Aberración cromática | 1–3 px **solo** durante una transición o un impacto (2–6 f) | Fija toda la pieza | ffmpeg `rgbashift=rh=-3:bh=3` · frei0r `rgbsplit0r` |
| Lens distortion | Dentro de una zoom transition | Fija | ffmpeg `lenscorrection=k1=-0.1` · frei0r `lenscorrection` |
| Light leak | 1–2 por pieza, en cierres | En cada corte | Generado en Chrome o con un clip en `screen` |
| Glitch | Temas de error o seguridad | Como transición genérica | frei0r `glitch0r`, `rgbsplit0r`, `scanline0r` |

### 4.4 Fugas de luz sin descargar nada

Remotion las genera con un shader WebGL2 a partir de `seed`, `hueShift` (0 = amarillo-naranja) y `progress` 0→1 ([Remotion](https://www.remotion.dev/docs/light-leaks)). Nosotros podemos generarlas en Chrome con 2–3 gradientes radiales grandes y desenfocados en `mix-blend-mode: screen`, animando posición, opacidad y escala. Así salen únicas, sin licencia y por Vulkan o SwiftShader. Los packs gratuitos tienen licencias variadas: Fabrikarev permite uso comercial sin redistribuir ([Gumroad](https://fabrikarev.gumroad.com/l/free_light_leaks)), el pack de Cinecom es solo de uso personal ([Cinecom](https://cinecom.gumroad.com/l/LeakPack)) y Rosenman da texturas fijas 4K ([Rosenman](https://richardrosenman.com/shop/image-light-leaks-freepack/)).

---

## 5. Sonido

### 5.1 Capas y para qué sirve cada una [PRÁCTICA + CRITERIO]

| Capa | Evento visual | Largo típico | Nivel relativo |
|---|---|---|---|
| Whoosh | Whip, zoom transition, spin | 0,3–0,8 s | Picos 6–10 dB por debajo de los picos de voz |
| Swoosh | Slides, texto o pastilla que entra deslizando | 0,15–0,4 s | −10 a −14 dB respecto a la voz |
| Riser | Construir hacia una revelación | 1–2 s en social; 4–8 s en tráiler ([Morphic, riser](https://morphic.com/ai-glossary/riser)) | Sube de −30 a −12 |
| Impact / boom / bass drop | Revelación, número, punch-in fuerte | 0,5–1,5 s con cola | El más fuerte, pero sin pasar la voz |
| Pop | Subtítulo clave, emoji, sticker, callout | ≤ 200 ms (los sonidos de UI largos se sienten tarde) ([Cinevva](https://app.cinevva.com/game-assets/free-ui-sound-effects)) | −12 a −18 dB |
| Click | Clic del cursor | 30–80 ms | −14 a −20 dB |
| Typing | Typewriter o escritura en terminal | Por tecla (variaciones) | −18 a −24 dB |
| Ding / éxito | Check, tarea completada | 0,3–0,8 s | −12 dB |
| Downlifter | Justo después de un impact, para bajar la energía | 0,5–1,5 s | — |

**Raleo**: no todos los eventos llevan sonido. Un pop en cada palabra cansa a los 5 segundos. Como regla, sonorizar el 30–50 % de los eventos visuales y priorizar los cambios de bloque [CRITERIO]. `motor_sonido.py` ya tiene raleo, buses y variaciones.

### 5.2 Sincronía

- Tolerancia perceptiva **documentada**: el desfase se detecta cuando el audio va unos 45 ms **adelantado** o unos 125 ms **atrasado**, y se acepta hasta +90 / −185 ms ([ITU-R BT.1359](https://itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.1359-0-199802-S!!PDF-E.pdf), [TV Technology](https://www.tvtechnology.com/opinions/av-synchronization-how-bad-is-bad)). ATSC es más estricto: no más de 15 ms adelantado ni 45 ms atrasado. A 30 fps eso es ~1 f antes y ~3–4 f después (1 f con ATSC). Por eso un SFX "de golpe" (pop, click, impact) va **a 0 f o +1 f, nunca adelantado más de 1 f**.
- **Whoosh y riser** se colocan por su **pico**, no por su inicio: "begin the sound ahead of the edit so its peak coincides with the first frame of the incoming shot" ([Morphic](https://morphic.com/es/resources/sounds/transition-sound-effects)). Un whoosh que empieza después del corte se siente tarde. En la práctica: inicio a −4/−8 f y pico a 0. Los "air-pass" sin aterrizaje pueden ir a cualquier lado del corte.
- **Riser → impact**: el pico del riser es el frame del impact, que es el frame del reveal. La duración del riser se ajusta a la escena ([Morphic](https://morphic.com/ai-glossary/riser)).
- **Click**: en el frame en que el cursor "presiona" (la escala del cursor baja), no cuando suelta.

### 5.3 Música de fondo y ducking

- **Diferencia voz-música** [PRÁCTICA]: al menos 7 LU según una guía de radiodifusión alemana, y 16–23 LU para locución. La BBC sugiere bajar la música unos 4 dB como punto de partida ([Salford/worktribe](https://salford-repository.worktribe.com/OutputFile/1489990)). Hay quien mezcla la voz a −16 LUFS y la música a −24 ([foro Blackmagic](https://forum.blackmagicdesign.com/viewtopic.php?p=1148074)), y otra guía da de −18 a −25 dB para música bajo narración ([VidPros](https://vidpros.com/fix-background-music-too-loud-video/)).
- **Receta** [CRITERIO]: voz a unos −14 LUFS en el máster, música bajo la voz a **−28 a −32 LUFS** (14–18 LU por debajo) y música sin voz (intro o cierre) a −20 a −22.
- **Ducking**: −6 a −12 dB, attack de 30–80 ms y release de 250–700 ms ([CapCut](https://www.capcut.com/create/audio-ducking-for-clear-dialogue-in-video)). Otra guía da 10–30 ms y 200–500 ms y advierte de que un release demasiado corto "bombea" ([Voxbooster](https://voxbooster.com/de/blog/mix-voice-with-background-music/)).
- En ffmpeg, `sidechaincompress` tiene por defecto threshold 0.125 (lineal), ratio 2, attack 20 ms, release 250 ms, makeup 2 y detección RMS. La primera entrada es la que se comprime (música) y la segunda la que manda (voz) ([patch de ffmpeg](https://ffmpeg.org/pipermail/ffmpeg-devel/2015-July/175862.html)). Punto de partida: `[musica][voz]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=450:makeup=1`.
- **Mejor aún** [CRITERIO]: como tenemos los tiempos de la transcripción, se puede hacer el ducking **por automatización de volumen** desde WhisperX (curvas de 80 ms de bajada y 500 ms de subida en los huecos de más de 700 ms). Es determinista y no bombea.

### 5.4 Loudness final

| Destino | Integrado | True peak | Estado |
|---|---|---|---|
| Spotify (referencia de streaming) | −14 LUFS | ≤ −1 dBTP (≤ −2 si el máster pasa de −14) | [DOC Spotify](https://support.spotify.com/us/artists/article/loudness-normalization/) |
| Apple Podcasts | −16 LKFS ±1 | ≤ −1 dBFS TP | [DOC Apple](https://podcasters.apple.com/support/893-audio-requirements) |
| YouTube | Normaliza a unos −14 (medido, no publicado) | −1 | [PRÁCTICA] |
| TikTok, Reels, Shorts, X, Threads | Sin especificación oficial. La práctica dice −14; algunos suben a −12/−10 para "competir" en el feed ([Opus](https://opus.pro/blog/best-loudness-normalizers), [BOYA](https://www.boyamic.com/blogs/wireless-mic-gain-for-youtube-tiktok)) | −1 | [PRÁCTICA] |

**Recomendación**: un máster de **−14 LUFS / −1 dBTP** para todo, con `loudnorm` en dos pasadas (`I=-14:TP=-1:LRA=11`). El valor por defecto de `loudnorm` es I = −24, así que siempre hay que pasarlo.

### 5.5 Limpieza de voz (orden y valores)

El orden que da la guía de producción es high-pass → reducción de ruido → EQ → compresión → de-esser → limitador → normalización, y "a light touch produces better results" ([RØDE](https://rode.com/en/blog/all/audio-processing-and-fx-for-podcasting), [Samson](https://samsontech.com/blog/post-processing-for-podcasts/)).

| Etapa | Valor | Fuente / estado | ffmpeg |
|---|---|---|---|
| High-pass | 80 Hz (voz grave) a 100 Hz (aguda), 12 dB/oct | [DOC RØDE] | `highpass=f=90:poles=2` |
| Reducción de ruido | Suave: 6–12 dB de reducción, sin "agua" | [CRITERIO] | `afftdn=nr=10:nf=-45` o `arnndn=m=modelo.rnnn` (el modelo RNNoise se descarga aparte) |
| EQ | −2 a −4 dB en 200–400 Hz (barro); +2–3 dB en 3–5 kHz (presencia) | [CRITERIO] | `equalizer=f=300:t=q:w=1:g=-3,equalizer=f=4000:t=q:w=1:g=2` |
| Compresión | 3:1–4:1, attack 5–15 ms, release 60–150 ms, 3–6 dB de reducción. Un ejemplo publicado usa 4:1, −12 dB, 1 ms y 100 ms | [PRÁCTICA, cassie.ink] | `acompressor=threshold=-20dB:ratio=3.5:attack=8:release=100:makeup=3` |
| De-esser | Sibilancia en 4–7 kHz, a veces hasta 10 kHz | [DOC RØDE/Samson] | `deesser=i=0.4:f=0.55` (f es relativa a Nyquist) |
| Limitador | −1 dBTP | [DOC Spotify/Apple] | `alimiter=limit=0.89` + `loudnorm` |

---

## 6. Ritmo y estructura

### 6.1 Gancho

- **TikTok (oficial)**: "Introduce your content proposition in the first 3 seconds" y "Prioritize your hook in the first 6 seconds" ([TikTok Ads](https://ads.tiktok.com/help/article/creative-best-practices?lang=en)) [DOC].
- **Instagram (oficial)**: la métrica **Skip rate** es el porcentaje de vistas que abandonan antes de los 3 primeros segundos y sustituyó al "view rate" ([Metricool](https://metricool.com/instagram-reel-analytics/), [Social Samosa](https://www.socialsamosa.com/news-2/instagram-retention-chart-skip-rate-new-performance-metrics-reels-9730992)) [DOC]. Las cifras de "skip rate sano 30–40 %" no son oficiales.
- **MrBeast** (memo interno filtrado y confirmado por exproductores): el primer minuto es el más importante, lo prometido en el título y la miniatura se cumple de inmediato, hay que "mostrar en vez de contar", y se pone un **re-enganche a los 3 y a los 6 minutos** ([memo](https://www.alexanderjarvis.com/memo-how-to-succeed-in-mrbeast-production/), [Passionfruit](https://passionfru.it/mrbeast-leaked-document-81151/)). En un reel de 60 s eso se traduce en un re-enganche hacia los 20 y los 40 s [CRITERIO].
- **Receta de gancho** [CRITERIO]:
  - Fotograma 0 con contenido (nunca fade desde negro ni logo) y subtítulo visible desde el frame 0.
  - La primera frase es la promesa o la tensión.
  - En el primer segundo pasa algo visual (punch-in o aparece la captura de arriba), y en el segundo 2–3 un segundo cambio.
  - Si la miniatura o el título prometen X, X se ve en los 3 primeros segundos.

### 6.2 Duración de plano y "pattern interrupts"

- No encontré estudios serios de duración media de plano en reels (las búsquedas solo dan duración total del video). Lo publicado sobre estilos: Ali Abdaal usa planos de 2–5 s con ritmo calmado ([Choppity](https://www.choppity.com/tools/recreate-video-editing-style/ali-abdaal/)), y Gadzhi y Hormozi son mucho más rápidos.
- **Receta** [CRITERIO]: algo cambia en pantalla (corte, punch-in, captura nueva, anotación o B-roll) cada **1,5–3 s en los primeros 10 s** y cada **3–5 s después**. En clases 16:9 de soporte, cada 4–8 s, siguiendo los pasos del guion. Un "cambio" puede ser tan pequeño como una palabra clave que aparece.
- **Duración total**: los datos se contradicen. Hay quien dice que 0–10 s tiene la mejor tasa de finalización y 30–90 s el mejor alcance ([Fanpage Karma, 32 000 TikToks](https://www.fanpagekarma.com/insights/optimal-tiktok-video-length/)), y quien encuentra el punto dulce en 90–120 s ([Socialinsider](https://socialinsider.io/blog/how-long-are-tiktok-videos)). Para nosotros, 45–75 s.

### 6.3 Recorte de silencios y respiraciones

| Parámetro | Valor | Fuente |
|---|---|---|
| Margen por defecto de auto-editor | 0,2 s antes y después; umbral de audio 4 %; admite márgenes asimétricos (`--margin 0.3s,1.5sec`) | [DOC auto-editor](https://github.com/WyattBlue/auto-editor) |
| Descript, "shorten word gaps" | Ejemplo: huecos de más de 750 ms → 200 ms | [DOC Descript](https://help.descript.com/hc/en-us/articles/10164807277453-Shorten-word-gaps) |
| Herramientas VAD | Padding de 50 ms (por defecto en una) a 150 ms; silencio mínimo a cortar de 0,3–0,5 s; presets de 800 ms (conversacional), 500 ms (ágil) y 300 ms (jump cut, "puede sentirse sin aire") | [PRÁCTICA: AutoCut](https://www.autocut.com/en/blogs/autocut-silences-parameters/), [Tella](https://www.tella.com/edit-with-ai/remove-silence-from-video.md) |

**Receta para reels** [CRITERIO]:
- Cortar los huecos de más de 250 ms y dejar **120–180 ms** entre frases y 60–100 ms dentro de una frase.
- Padding de **50–80 ms antes del onset** (no comerse la "p", la "t" ni la "k") y **100–150 ms después del final** (las colas de "s" y vocales).
- **Respiraciones**: si quedan dentro del hueco, se eliminan. Si están pegadas a una palabra, se atenúan 10–15 dB en vez de cortarlas, porque suena más natural.
- En clases 16:9, ser más generoso: dejar 250–400 ms entre frases.
- **Muletillas ("eh", "em", "este", "o sea")**: Whisper tiende a **omitirlas**, así que WhisperX no las detecta de forma fiable. CrisperWhisper sí las transcribe y las marca, con una detección de pausas llenas "near perfect" según sus autores, pero su licencia es **CC-BY-NC-4.0** ([HF](https://huggingface.co/nyralabs/CrisperWhisper), [arXiv](https://arxiv.org/pdf/2408.16589)). Una alternativa [CRITERIO] es usar Whisper con un `initial_prompt` lleno de muletillas ("Eh… em… o sea, este…"), que lo empuja a transcribirlas, y además buscar huecos de más de 300 ms entre palabras alineadas con energía de voz alta (una vocal sostenida sin palabra = muletilla).

### 6.4 Cierre y CTA

- "Endings must always be abrupt to protect retention" y "Don't ever signal the end of the video" ([memo MrBeast](https://www.alexanderjarvis.com/memo-how-to-succeed-in-mrbeast-production/)).
- TikTok pide "a strong CTA" ([TikTok Ads](https://ads.tiktok.com/help/article/creative-best-practices?lang=en)).
- **Receta** [CRITERIO]:
  - CTA en los últimos 2–3 s, dentro de la caja segura (x 120–888, y 288–1248) y con una sola acción ("comenta X", "guárdalo").
  - Nada de "eso es todo, chao".
  - Si se puede, el último frame "rima" con el primero para que el loop se sienta continuo.
  - La música se corta con el video, sin fade largo.

---

## 7. Herramientas open source sin GPU

### 7.1 Tabla

| Herramienta | URL | Licencia | Qué resuelve | ¿CPU? | ¿Nos sirve? |
|---|---|---|---|---|---|
| **ffmpeg 8.1** (ya instalado) | [ffmpeg.org](https://ffmpeg.org/ffmpeg-filters.html) | LGPL/GPL | xfade (58 transiciones), libass (`subtitles`, `ass`), `loudnorm`, `sidechaincompress`, `afftdn`, `arnndn`, `deesser`, `dblur`, `tmix`, `rgbashift`, `vignette`, `noise`, `lenscorrection`, `drawtext` | Sí (evitar `*_vulkan`, `*_opencl`, `xfade_vulkan`) | **Sí, núcleo** para audio, subtítulos ASS, transiciones simples y codificación final |
| **xfade-easing** | [github](https://github.com/scriptituk/xfade-easing) | MIT | Easing de Penner y CSS para xfade, más transiciones de gl-transitions portadas a expresiones de CPU | Sí (variante de expresiones: `-filter_complex_threads 1`, ~1,5 min por transición en HD en un Mac mini de 2018) | **Sí** si hacemos transiciones en ffmpeg. Lo lento se precalcula una vez |
| **MLT / melt 7.22** (ya instalado) | [mltframework.org](https://www.mltframework.org/) | LGPL (frei0r GPL) | Línea de tiempo XML, transición `luma` con softness, `affine`/`qtblend` (zoom subpíxel), `qtext`/`typewriter`, timewarp, filtros avfilter dentro | Sí (sin `movit.*` ni `glsl.*`) | **Sí, ya es nuestro editor** (`mlt.py`) |
| **frei0r** (dentro de melt y ffmpeg) | [dyne.org/frei0r](https://dyne.org/frei0r) | GPL | `glitch0r`, `rgbsplit0r`, `scanline0r`, `vignette`, `rgbnoise`, `lenscorrection`, `glow`/`softglow`, `squareblur`, `pixeliz0r`, `cairogradient` | Sí | Sí, para glitch, grano y aberración puntuales |
| **Motor propio HTML+GSAP → Chrome** (`render.js`) | `kit/herramientas/render.js` | propio | Subtítulos con CSS completo (pastillas, sombras suaves, karaoke), callouts SVG, spotlight, fugas de luz, transiciones con easing real y **gl-transitions por WebGL** | Vulkan (ANGLE), con `--use-angle=swiftshader` por CPU ya previsto | **Sí, para todo lo de "motion designer"** |
| **WhisperX** | [github](https://github.com/m-bain/whisperX) | BSD-2 | Tiempos por palabra con alineación forzada wav2vec2; español tiene modelo de alineación por defecto; VAD | Sí: `--device cpu --compute_type int8` | **Sí, imprescindible**: onsets para punch-ins, karaoke, cortes y ducking. Limitación: no alinea palabras con caracteres fuera del diccionario ("2014.", "£13.60"), así que conviene normalizar los números |
| **CrisperWhisper** | [HF](https://huggingface.co/nyralabs/CrisperWhisper) / [github](https://github.com/nyrahealth/CrisperWhisper) | **CC-BY-NC-4.0** | Transcripción literal con muletillas y timestamps precisos | Sí, lento | Solo para prueba interna. Comercialmente, no |
| **auto-editor** | [github](https://github.com/WyattBlue/auto-editor) | Unlicense (dominio público) | Corta silencios por audio (`audio:threshold=0.04`) o movimiento, margen de 0,2 s y **exporta a Shotcut (MLT XML)**, Kdenlive, Premiere y Resolve | Sí | **Sí**: primera pasada de cortes que entra directo en melt. Con WhisperX se afina después |
| **unsilence** | [github](https://github.com/lagmoellertim/unsilence) | MIT | Acelera los silencios (6× por defecto) en vez de cortarlos | Sí | Poco: para reels preferimos cortar |
| **pycaps** | [github](https://github.com/francozanardi/pycaps) | MIT ("very alpha") | Subtítulos animados con CSS (`.word-being-narrated`), plantillas, Whisper por palabra, pops, slides, emojis y SFX | Renderiza con **Playwright/Chromium** (habría que forzar nuestros flags de Vulkan o SwiftShader) o con Pictex (subconjunto de CSS) | **Idea, no dependencia**: hace lo mismo que nuestro motor. Sirve para copiar su modelo de "tags" de palabras y sus plantillas |
| **captacity** | [github](https://github.com/unconv/captacity) | MIT | Subtítulos con resaltado de palabra activa (Whisper + MoviePy) | Sí (MoviePy, lento) | No: el estilo es justo el "texto con borde" que queremos evitar |
| **gl-transitions** | [github](https://github.com/gl-transitions/gl-transitions) | MIT (2 transiciones BSD) | 100+ transiciones GLSL (`getFromColor`/`getToColor`/`progress`) | GPU; en CPU solo por port (xfade-easing) o con WebGL en SwiftShader | **Sí, vía Chrome**: se cargan los shaders en un `<canvas>` WebGL dentro de `render.js`. `ffmpeg-gl-transition` y editly necesitan OpenGL nativo (headless-gl), así que no los usamos |
| **editly** | [github](https://github.com/mifi/editly) | MIT | Edición declarativa JSON5 con gl-transitions (0,5 s por defecto) | Necesita contexto GL (headless-gl) | No, por OpenGL |
| **Remotion** | [remotion.dev](https://www.remotion.dev/docs/license/faq) | Source-available: gratis para individuos y empresas de **≤3 personas**; Company License a partir de 4 | React → video, transiciones, light leaks WebGL2, safe zones | Chrome headless | No hace falta: duplicaría nuestro motor. Su código sirve de referencia (safe zones, light leak) |
| **Revideo** | [github](https://github.com/redotvideo/revideo) | MIT | Fork de Motion Canvas para render programático en navegador headless | Chrome | No hace falta |
| **Motion Canvas** | [motioncanvas.io](https://motioncanvas.io/) | MIT | Animación por código con canvas 2D | Navegador | No hace falta |

### 7.2 Recursos gratuitos y legales

- **SFX**:
  - [Kenney UI Audio](https://opengameart.org/content/51-ui-sound-effects-buttons-switches-and-clicks): **CC0**, con clicks, switches y rollovers.
  - [Sonniss GDC bundle](https://gamefromscratch.com/sonniss-27-5gb-sound-effect-giveaway-at-gdc-2024/): royalty-free, comercial, sin atribución, **prohibido para entrenar IA** y no se revende suelto.
  - [Pixabay](https://dkc.umw.edu/tools/free-media-resources/): uso comercial sin atribución y sin reventa suelta.
  - [Mixkit](https://mixkit.co/llm-info/): permisivo, pero hay ítems con licencia restringida, así que se revisa cada uno.
  - Freesound: filtrar **solo CC0**, porque las licencias varían por archivo.
  - Antes de meter nada nuevo al banco, comprobar `kit/sonido/CREDITOS.json` y `banco/ORIGEN.json`.
- **Lumas**: generarlos nosotros (PGM de 1080×1920 y de 1920×1080 con numpy). Los de la KDE Store son a menudo CC0, pero se revisa cada entrada.
- **Light leaks**: generarlos en Chrome (sección 4.4). Si se descarga algún pack, que la licencia diga "commercial use" explícitamente.
- **Fuentes**: Google Fonts con licencia OFL (Montserrat, Anton, Inter, Plus Jakarta Sans, Poppins, Bebas Neue, Archivo Black). Se copian como woff2/ttf a `kit/recursos/fonts`.

### 7.3 Arquitectura sugerida del motor

1. **Transcribir**: WhisperX en CPU int8, `--language es`, con tiempos por palabra.
2. **Cortes**: auto-editor como primera pasada (export Shotcut) y luego refinarlos con WhisperX: padding de 50–80 ms antes y 100–150 ms después, huecos a 120–180 ms, muletillas.
3. **Plan de edición** (la IA): bloques, punch-ins en onsets, anotaciones, transiciones de bloque y SFX. Todo como una lista de eventos con tiempo en fotogramas.
4. **Capas generadas** (subtítulos, callouts, fugas de luz, transiciones con shader): HTML+GSAP → `render.js` → MOV/PNG con alfa o MP4 por escena.
5. **Composición**: `mlt.py`/melt (pantalla dividida, zooms con subpíxel, lumas, frei0r puntual).
6. **Audio**: `motor_sonido.py` (SFX con su pico en el frame) + música con ducking automatizado desde WhisperX + cadena de voz en ffmpeg + `loudnorm` a −14/−1.
7. **Codificación final**: H.264 High 4.0 con BT.709 completo, que `mlt.py` y `render.js` ya verifican.

---

## 8. Qué es documentado y qué es criterio

**Documentado (fuente primaria o con números explícitos):**
- TikTok: proposición en 3 s, gancho en 6 s, 5–10 palabras por segundo de texto, 9:16 y ≥720p, recomendación de transiciones, stickers y CTA.
- Instagram: skip rate a 3 s.
- Zonas seguras de TikTok, IG y Shorts (para anuncios).
- Spotify −14 LUFS / −1 dBTP; Apple −16 ±1 / −1.
- auto-editor: margen 0,2 s y umbral 4 %.
- Etiquetas ASS y sus unidades (cs frente a ms, colores BGR).
- Las 58 transiciones de xfade sin easing; temblor de zoompan (ticket abierto).
- Licencias: WhisperX BSD-2, auto-editor Unlicense, pycaps, captacity, gl-transitions, xfade-easing, Revideo y editly MIT, CrisperWhisper CC-BY-NC, Remotion gratis hasta 3 personas.
- Tolerancia de sincronía audio-video: unos 45 ms adelantado y 125 ms atrasado (ITU-R BT.1359).
- Memo de MrBeast: el primer minuto, re-enganches a los 3 y 6 min, finales abruptos (es un documento interno filtrado, no una norma).

**Práctica repetida (tutoriales o vendors, sin norma):** duraciones de whip (7–15 f), zoom transition (6 + 6 f), glitch (5 + 5 f) y light leak (unos 20 f); whoosh con pico en el corte; J-cut de unos 0,5 s; parámetros de ducking (6–12 dB, attack 30–80 ms, release 250–700 ms); high-pass a 80–100 Hz y sibilancia en 4–7 kHz; las fuentes de Hormozi, MrBeast y Ali Abdaal; pop de 100–200 ms con escala de 110–120 %; loudness de −14 para redes.

**Criterio mío (validar con fotos y con la hoja de contacto):** escalas de punch-in de 1.10–1.25 y push-in de 1.06–1.10; "cámara quieta más del 70 % del tiempo"; receta de camera shake; pattern interrupt cada 1,5–3 s y luego 3–5 s; márgenes de corte de 50–80 / 100–150 ms y huecos de 120–180 ms; niveles de música de −28 a −32 LUFS; raleo de SFX al 30–50 %; posición de los subtítulos en la costura de la pantalla dividida; caja segura común de 768×960 (es una intersección calculada a partir de datos documentados); estilo "tinta sobre pastilla clara" como alternativa al borde negro; fugas de luz generadas en vez de descargadas.
