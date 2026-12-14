# Licencias: lista blanca y lista negra de assets

Investigación de octubre de 2026 para el editor con IA. **No es asesoría legal**: es un mapa para decidir rápido y saber qué hay que revisar con un abogado antes de vender el editor como producto. Las licencias cambian: cada fila lleva el enlace a su texto y la fecha en que lo leí.

## 0. Lo primero: dos usos distintos

Casi todas las licencias "gratis para uso comercial" distinguen entre **usar** un asset dentro de una obra nueva y **redistribuirlo** como asset. Para nosotros eso se traduce en dos preguntas por cada recurso:

| Uso | Qué es | Ejemplo |
|---|---|---|
| **A. En la salida** | El asset termina "horneado" dentro de un video nuestro (el MP4 de un reel o de una clase) | Un whoosh de Sonniss dentro del reel del Día 5 |
| **B. Dentro del editor** | El asset vive en la biblioteca del editor, la IA lo elige y, si algún día el editor lo usan terceros, se les entrega o se usa en *sus* videos | El mismo whoosh guardado en `kit/sonido/banco/` y servido a cualquier usuario del editor |

Muchas licencias permiten A y prohíben B (Pixabay, Sonniss, LottieFiles, Envato, CapCut). **Solo lo que esté en CC0, MIT/ISC/Apache, OFL o sea creación propia sirve sin dudas para B.** Por eso la recomendación de fondo es: la biblioteca del editor se llena con **assets generados por nosotros** (SVG, CSS, Lottie propios, SFX sintetizados, lumas y LUTs calculados) y con CC0 verificado; lo demás se usa caso a caso y fuera de la biblioteca.

## 1. Qué está protegido y qué no

| Protegido (no se copia) | No protegido (se puede recrear) |
|---|---|
| **Assets concretos**: clips, imágenes, dibujos de stickers, JSON de una animación Lottie, grabaciones de sonido, música, archivos `.ffx`/`.aep`/`.mogrt`/`.drfx`, plantillas de proyecto, archivos `.cube` de terceros (por contrato, aunque su protección por derecho de autor es discutible) | **Ideas, técnicas y métodos**: "zoom con ease-out al clic", "resaltar la palabra que se dice", "whip pan con blur direccional", "texto que rebota", "contador que sube". La ley protege la *forma de expresión*, no la idea ni el procedimiento ([17 U.S.C. §102(b)](https://www.law.cornell.edu/uscode/text/17/102); en la Comunidad Andina, incluida Colombia, [Decisión 351, art. 7](https://www.tribunalandino.org.ec/decisiones/normativa/DEC351.pdf): "queda protegida exclusivamente la forma mediante la cual las ideas del autor son descritas… No son objeto de protección las ideas") |
| **El software de una fuente** (el archivo `.ttf`/`.otf`) | **El diseño de la letra en sí** en EE. UU.: "typeface as typeface" no es registrable ([37 CFR 202.1(e)](https://www.ecfr.gov/current/title-37/chapter-II/subchapter-A/part-202/section-202.1)). Ojo: en otros países el diseño tipográfico sí puede protegerse, así que **no** redibujamos fuentes comerciales; usamos OFL |
| **Código** (expresiones de AE publicadas en blogs, presets, shaders) | **Las matemáticas detrás**: un oscilador amortiguado `A·sin(2πft)·e^(−dt)` es una fórmula, no una obra. Reescribimos desde la fórmula, no pegamos el código ajeno si no tiene licencia |
| **Marcas**: CapCut, TikTok, After Effects, Premiere, DaVinci Resolve, Final Cut, "Motion Bro", "Film Impact", logos de YouTube o TikTok | **Nombres genéricos de técnicas**: whip pan, punch-in, J-cut, luma wipe, glitch, kinetic typography, speed ramp, light leak |
| **Nombre e imagen de personas** (derecho de publicidad): "estilo Hormozi", "estilo MrBeast", "transición Sam Kolder" | **El estilo genérico**: "mayúsculas pesadas, 1–3 palabras, palabra clave en amarillo, pop" |
| **Términos de uso** (contrato): aunque algo no tuviera derecho de autor, si aceptaste los términos de CapCut o Envato, te obligan | — |

**Regla práctica del catálogo** [CRITERIO]: ningún id, nombre visible, descripción ni prompt del editor lleva marcas ni nombres de personas. Internamente se puede documentar "equivale a la familia X de los editores móviles" (uso nominativo), pero la IA y el usuario solo ven nombres propios genéricos.

## 2. CapCut: qué dicen sus términos (lo más delicado)

Fuentes primarias leídas el 25-10-2026:
- [CapCut Materials License Agreement](https://www.capcut.com/clause/material-license-agreement?lang=en) ("Last Updated: January 22, 2026").
- [CapCut Terms of Service](https://www.capcut.com/clause/terms-of-service?lang=en) ("Last updated: April 15, 2026").
- [CapCut, "Legal protections for your creative works"](https://www.capcut.com/trust/legal).

Lo que dicen:
1. **"Materials"** incluye "video clips, pictures, stickers, text templates, text with special effects, fonts, sound effects" y la música licenciada.
2. Hay dos clases: **Non-commercial Use Materials** (solo uso personal) y **Dual Use Materials** (con la marca "Commercial Use", permiten un uso comercial limitado). Si un video mezcla ambos, **todo el video queda en uso no comercial**.
3. Incluso los Dual Use: "you may edit the Platform Material **only on the Platform**". Y la sección 4 prohíbe, entre otras cosas:
   - editar o modificar los materiales **fuera de CapCut**;
   - **extraer** materiales de tu contenido;
   - distribuirlos o venderlos **por separado**;
   - usarlos de forma que **compita con la plataforma**, incluido ofrecerlos para descarga en otro sitio;
   - hacer ingeniería inversa, descompilar o desensamblar;
   - acceder a ellos con bots o crawlers;
   - usarlos para cualquier fin no expresamente permitido.
4. Los **Commercial Sounds** solo se pueden mostrar dentro de CapCut, TikTok y TikTok for Business.
5. Para usuarios de EE. UU. rige otro texto, el "CapCut US Materials License Agreement".
6. Los ToS (sección 6) prohíben copiar, hacer ingeniería inversa o "determine… any source code, algorithms, methods or techniques embodied by the Services", y usar scripts automáticos para interactuar con el servicio.
7. Si se termina la cuenta o el acuerdo, la licencia de los materiales termina y hay que retirarlos del contenido.

**Conclusiones para nosotros:**
- **NO** se puede exportar un sticker, un efecto, una plantilla, una fuente o un sonido de CapCut (con alfa o sin ella) para usarlo en nuestro editor o en un video hecho fuera de CapCut. Hay usuarios que exportan las flechas animadas de CapCut con fondo transparente para usarlas en After Effects ([foro de Adobe](https://community.adobe.com/feature-requests-530/feature-request-for-ae-add-capcut-stickers-like-animated-hand-drawn-arrowheads-and-circles-1214441)): eso es justo lo que prohíbe la sección 4.
- **NO** se puede scrapear la biblioteca de CapCut, ni descargar sus plantillas para estudiarlas, ni descompilar sus paquetes de efectos para sacar parámetros. Esta investigación se hizo solo con páginas públicas, tutoriales y descripciones.
- **SÍ** se puede observar lo que hace un efecto (un zoom con rebote, un texto que entra letra por letra) y reimplementarlo desde cero con nuestras propias curvas, formas y sonidos, con nombres propios. Eso es recrear una técnica, no copiar un asset.
- Matiz: la cláusula de los ToS sobre "methods or techniques embodied by the Services" se refiere a sacarlos del servicio (ingeniería inversa). No nos impide implementar técnicas públicas y genéricas (zoom, fundido, karaoke) que existen en cualquier editor desde hace décadas. **No** usamos la app de CapCut como "referencia de fotogramas" para clonar un efecto concreto y patentado; usamos tutoriales generales y nuestro criterio.

## 3. Lista blanca (seguro para uso comercial)

Columna **B**: ¿puede vivir dentro de la biblioteca del editor? (✔ sí · ◐ con condiciones · ✘ no)

### 3.1 Tipografía

| Recurso | Licencia | Comercial | B | Condiciones | Enlace |
|---|---|---|---|---|---|
| Google Fonts bajo OFL: Inter, Plus Jakarta Sans, Montserrat, Anton, Bebas Neue, Poppins, Archivo Black, JetBrains Mono, DM Sans, Space Grotesk, Caveat (manuscrita), Kalam | SIL OFL 1.1 | Sí, incluido en videos | ✔ | No vender la fuente sola. Incluir el aviso de copyright y la licencia junto a los archivos. Si se modifica, no usar el "Reserved Font Name". Los documentos (y videos) creados con ella no quedan sujetos a la OFL | [OFL 1.1](https://openfontlicense.org/open-font-license-official-text/) · [repo google/fonts](https://github.com/google/fonts) |
| Google Fonts bajo Apache 2.0 | Apache 2.0 | Sí | ✔ | Conservar el aviso | [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0) |
| Ubuntu (carpeta `ufl`) | Ubuntu Font License 1.0 | Sí | ◐ | Parecida a la OFL; revisarla si se modifica | [UFL](https://ubuntu.com/legal/font-licence) |

Cada familia de Google Fonts trae su propio archivo de licencia: la carpeta de primer nivel del repo (`ofl/`, `apache/`, `ufl/`) indica cuál ([google/fonts](https://github.com/google/fonts)).

### 3.2 Iconos

| Recurso | Licencia | B | Condiciones | Enlace |
|---|---|---|---|---|
| Lucide | ISC (los iconos derivados de Feather, MIT) | ✔ | Conservar los avisos de copyright con las copias | [lucide.dev/license](https://lucide.dev/license) |
| Tabler Icons | MIT | ✔ | Aviso MIT | [github](https://github.com/tabler/tabler-icons) |
| Phosphor | MIT | ✔ | Aviso MIT | [github](https://github.com/phosphor-icons/core) |
| Feather, Iconoir, Bootstrap Icons | MIT | ✔ | Aviso MIT | [feather](https://github.com/feathericons/feather) · [iconoir](https://github.com/iconoir-icons/iconoir) · [bootstrap icons](https://github.com/twbs/icons) |
| Material Symbols / Material Design Icons | Apache 2.0 | ✔ | Aviso Apache | [github](https://github.com/google/material-design-icons) |
| Codicons de VS Code (ya en `kit/recursos/fonts/codicon.ttf`) | CC-BY 4.0 (iconos) + MIT (código) | ◐ | **Exige atribución** a Microsoft | [github](https://github.com/microsoft/vscode-codicons) |

### 3.3 Emojis

| Recurso | Licencia | B | Condiciones | Enlace |
|---|---|---|---|---|
| **Noto Emoji** (recomendado) | Fuentes: OFL 1.1 · imágenes y herramientas: Apache 2.0 · banderas: dominio público | ✔ | Conservar avisos | [github](https://github.com/googlefonts/noto-emoji) |
| **Fluent Emoji** (Microsoft, 3D/flat) | MIT | ✔ | Aviso MIT. Confirmar en su `LICENSE` que cubre los assets | [github](https://github.com/microsoft/fluentui-emoji) |
| Twemoji (fork mantenido) | Gráficos CC-BY 4.0 · código MIT | ◐ | Atribución: el proyecto acepta "a mention in a project README or an 'About' section or footer" | [github](https://github.com/jdecked/twemoji) |
| OpenMoji | Gráficos CC BY-SA 4.0 · código LGPL-3.0 | ◐ | Atribución obligatoria ("All emojis designed by OpenMoji…"). Si **modificamos** un emoji, la versión modificada debe compartirse bajo BY-SA | [github](https://github.com/hfg-gmuend/openmoji) · [FAQ](https://www.openmoji.org/faq/) |

### 3.4 Sonido

| Recurso | Licencia | A | B | Condiciones | Enlace |
|---|---|---|---|---|---|
| **SFX sintetizados por nosotros** (`motor_sonido.py`, variaciones) | Propia | ✔ | ✔ | — | — |
| **Kenney** (UI Audio, Interface Sounds, Impact Sounds…) | CC0 | ✔ | ✔ | Ninguna; el crédito es opcional | [kenney.nl/support](https://kenney.nl/support) |
| **Freesound, solo los marcados CC0** | CC0 | ✔ | ✔ | La licencia va **por sonido**: comprobarla en cada página. No atribuirse la autoría. El uploader puede fijar preferencias de IA generativa aparte de la licencia | [FAQ Freesound](https://freesound.org/help/faq/) |
| Freesound CC-BY | CC-BY | ✔ | ◐ | Crédito (nombre, usuario, URL, licencia). Para B, guardar el crédito en `CREDITOS.json` y mostrarlo | [FAQ Freesound](https://freesound.org/help/faq/) |
| **OpenGameArt, solo CC0** | CC0 | ✔ | ✔ | Cada asset tiene su licencia; si lista varias, se cumple una | [FAQ OGA](https://opengameart.org/content/faq) |
| OpenGameArt CC-BY / OGA-BY | CC-BY | ✔ | ◐ | Crédito | [FAQ OGA](https://opengameart.org/content/faq) |
| **Sonniss GDC Game Audio Bundle** | Licencia propia royalty-free | ✔ | ✘ | Uso comercial sin atribución. **Prohibido**: venderlos "as they come"; distribuirlos "as sound effects… on their own or as part of a sound effects library, sample pack, asset pack"; y "training artificial intelligence technologies" | [licencia Sonniss](https://sonniss.com/gdc-bundle-license/) |
| **Pixabay** (SFX y música) | Pixabay Content License | ✔ | ✘ | Gratis, sin atribución y modificable. **Prohibido**: distribuirlo "on a Standalone basis" (sin esfuerzo creativo, incluso solo recortado o filtrado) y la "bulk, large-scale or systematic copying". La **música** puede recibir reclamaciones de Content ID porque hay autores que la registran después; se disputan con el certificado de licencia | [términos](https://pixabay.com/service/terms/) (20-10-2026) · [resumen](https://pixabay.com/service/license-summary/) |

### 3.5 Animaciones, transiciones, lumas y LUTs

| Recurso | Licencia | A | B | Condiciones | Enlace |
|---|---|---|---|---|---|
| **Animaciones propias** (SVG + GSAP, Lottie hechos por nosotros) | Propia | ✔ | ✔ | — | — |
| lottie-web (el reproductor) | MIT | ✔ | ✔ | Aviso MIT | [github](https://github.com/airbnb/lottie-web) |
| Animaciones gratuitas de LottieFiles | Lottie Simple License | ✔ | ✘ | Comercial, modificable, sin atribución. Pero "does not include the right to collect or compile Files from LottieFiles" para montar un servicio parecido, y la ayuda de LottieFiles prohíbe redistribuirlas como archivos sueltos. Además la documentación de su plugin dice que algunas "free" tienen licencia del creador: **verificar cada una** | [Lottie Simple License](https://lottiefiles.com/page/license) · [premium](https://docs.lottiefiles.com/en/integrations/after-effects/02_explore/premium-animations) |
| **gl-transitions** | MIT, salvo 2 BSD; cada shader declara su licencia en una línea `License` | ✔ | ✔ | Leer la cabecera de cada shader antes de portarlo | [github](https://github.com/gl-transitions/gl-transitions) |
| **xfade-easing** (easing y ports de gl-transitions para ffmpeg) | MIT | ✔ | ✔ | Aviso MIT | [github](https://github.com/scriptituk/xfade-easing) |
| **Lumas propios** (PGM generados con numpy) | Propia | ✔ | ✔ | — | — |
| Lumas de la KDE Store | Varía; muchos CC0 | ✔ | ◐ | Revisar cada entrada | [ejemplo](https://store.kde.org/p/1202291) |
| **LUTs propias** (`.cube` calculados en Python a partir de nuestras curvas) | Propia | ✔ | ✔ | — | — |
| LUTs de terceros | Cada pack tiene su licencia. Ej.: las 800+ de Q-DDL son CC-BY 4.0; otros packs "free" son solo personales o prohíben reempaquetarlas | ✔ | ◐ | Atribución o restricciones según el pack | [CG Channel, 800 LUTs CC-BY](https://www.cgchannel.com/?p=111770) |

### 3.6 Software y modelos que usa el editor

| Componente | Licencia | Nota | Enlace |
|---|---|---|---|
| ffmpeg | LGPL o GPL según el build | Nuestro build incluye `vidstab` y `rubberband` (GPL), así que es GPL. Solo importa si **distribuimos** binarios; en uso interno o en servidor no obliga | [ffmpeg legal](https://ffmpeg.org/legal.html) |
| MLT / melt | LGPL-2.1 (frei0r, GPL-2.0) | Igual que ffmpeg | [mltframework](https://github.com/mltframework/mlt) |
| **GSAP** | "Standard no-charge license" (Webflow, 2025) | Gratis con todos los plugins (SplitText, DrawSVG, MorphSVG…). **Prohibido** sin permiso escrito: usarlo en "tools that allow users to build visual animations without code" que compitan con Webflow, y los "Competitive Products": "any software, tool, or service that enables users to create, edit, or manage animations through a visual interface or builder similar to Webflow". Webflow dice que el código generado por IA no es un uso prohibido. **Para uso interno no hay problema; si el editor se vende con una interfaz visual para editar animaciones, es zona gris**: pedir aclaración por escrito a Webflow o tener plan B | [texto de la licencia](https://scancode-licensedb.aboutcode.org/gsap-standard-no-charge-2025.html) · [Webflow](https://webflow.com/blog/gsap-becomes-free) |
| Plan B de GSAP: anime.js · Motion | MIT · MIT | Cubren tweens, timelines y stagger | [anime](https://github.com/juliangarnier/anime) · [motion](https://github.com/motiondivision/motion) |
| WhisperX | BSD-2 | Tiempos por palabra | [github](https://github.com/m-bain/whisperX) |
| OpenCV (tracking, detección de caras YuNet) | Apache 2.0 | Seguimiento y reencuadre | [github](https://github.com/opencv/opencv) |
| MediaPipe (segmentación de persona, cara, pose) | Apache 2.0 | Quitar fondo, contorno de persona y reencuadre | [github](https://github.com/google-ai-edge/mediapipe) |
| rembg · BiRefNet | MIT · MIT | Quitar fondo por CPU. Revisar la licencia del **modelo** que descargue rembg (u2net es Apache 2.0) | [rembg](https://github.com/danielgatis/rembg) · [BiRefNet](https://github.com/ZhengPeng7/BiRefNet) |
| Demucs | MIT | Separar voz y música | [github](https://github.com/facebookresearch/demucs) |
| RNNoise | BSD-3 | Los modelos `.rnnn` de terceros para `arnndn` (repo GregorR/rnnoise-models) **no declaran licencia**: zona gris. Alternativa: `afftdn` (nativo de ffmpeg) o DeepFilterNet | [rnnoise](https://github.com/xiph/rnnoise) |
| DeepFilterNet | MIT / Apache 2.0 (doble, según su repo; GitHub no lo detecta) | Reducción de ruido de calidad, por CPU | [github](https://github.com/Rikorose/DeepFilterNet) |

## 4. Lista negra (no usar, o no meter en la biblioteca)

| Recurso | Por qué | Fuente |
|---|---|---|
| **Cualquier asset de CapCut** (stickers, plantillas, efectos, filtros, text templates, fuentes, sonidos, música), exportado o capturado para usarlo fuera de CapCut | El MLA prohíbe editarlos fuera de la plataforma, extraerlos, redistribuirlos y usarlos en competencia con CapCut | [MLA](https://www.capcut.com/clause/material-license-agreement?lang=en) |
| Scrapear o descompilar la biblioteca de CapCut (o la de cualquier editor) para sacar parámetros o assets | ToS de CapCut, sección 6: prohíbe la ingeniería inversa, intentar determinar "methods or techniques" y los scripts automáticos | [ToS](https://www.capcut.com/clause/terms-of-service?lang=en) |
| Commercial Sounds de CapCut o TikTok fuera de CapCut/TikTok | Licencia limitada a esas plataformas | [MLA](https://www.capcut.com/clause/material-license-agreement?lang=en) |
| **Envato Elements, Motion Array, Artlist, Epidemic** y similares (de suscripción) **dentro de la biblioteca** del editor | Licencias por proyecto ligadas al suscriptor y sin redistribución "as-is". Se pueden usar en un video concreto con licencia registrada, nunca como catálogo de la IA | [Envato, License Terms](https://help.elements.envato.com/hc/en-us/articles/360000628966-License-Terms) |
| Presets, `.ffx`, `.mogrt`, `.drfx` y plantillas de Animation Composer, Motion Bro, Film Impact, Mister Horse o de los Animation Presets de AE, **portados** al editor | Son software y assets con copyright. La técnica se puede recrear; el archivo y sus valores exactos no se copian | — |
| Expresiones de AE copiadas literalmente de blogs sin licencia | Es código con autor (por ejemplo, el inertial bounce de Dan Ebberts). Reescribir desde la fórmula | [Tuts+](https://photography.tutsplus.com/tutorials/how-to-animate-inertial-bounce-expressions-in-after-effects--cms-41469) |
| Fuentes "free for personal use" (DaFont y similares), **The Bold Font**, **Komika Axis** | Licencia personal o dudosa | ver `../edicion-profesional/investigacion.md` §3.1 |
| **SF Pro, New York, Menlo y demás fuentes de Apple** fuera de maquetas de interfaz de Apple | La licencia las restringe a "mock-ups of user interfaces" de software de Apple y prohíbe incrustarlas en otros productos. **Atención:** `kit/recursos/fonts/menlo*.ttf` debe usarse solo dentro de las pantallas de Mac recreadas, nunca en subtítulos ni títulos, y no debe ir en la biblioteca de un editor distribuido. Para código, JetBrains Mono (OFL), que ya está en el kit | [foros de Apple](https://developer.apple.com/forums/thread/127350) |
| **Apple Color Emoji** (y los emojis de Samsung) | Fuentes propietarias del sistema. Usar Noto o Fluent | [CRITERIO] |
| Logos de plataformas en stickers (botón de suscripción de YouTube, logo de TikTok, el "like" de Instagram) | Marcas registradas. Hacer una "insignia de seguir" genérica | [CRITERIO] |
| Pixabay, Sonniss y Mixkit **dentro de la biblioteca** del editor | Prohíben la distribución standalone o como librería (Mixkit: no pude leer el texto completo de su licencia de SFX, así que queda sin verificar) | [Pixabay](https://pixabay.com/service/terms/) · [Sonniss](https://sonniss.com/gdc-bundle-license/) · [Mixkit](https://mixkit.co/license/) |
| Sonniss para **entrenar o ajustar** modelos de IA (por ejemplo, un modelo que elija sonidos) | Prohibición expresa | [Sonniss](https://sonniss.com/gdc-bundle-license/) |
| Freesound CC-BY-NC y Sampling+ | No comerciales | [FAQ Freesound](https://freesound.org/help/faq/) |
| Packs gratuitos "solo uso personal" (por ejemplo, las light leaks o LUTs gratis de Cinecom) | No comerciales | [Cinecom](https://cinecom.gumroad.com/l/LeakPack) |
| Música de las bibliotecas de TikTok o Instagram y canciones comerciales | Licencia limitada a la plataforma | — |
| YouTube Audio Library fuera de YouTube | Zona gris: la licencia va por pista y no todas aclaran el uso fuera de YouTube | [SocialPilot](https://www.socialpilot.co/youtube-marketing/youtube-audio-library) |
| Modelos de IA no comerciales: **CrisperWhisper** (CC-BY-NC-4.0), **BRIA RMBG 1.4/2.0** (licencia BRIA, no comercial sin acuerdo) | No comerciales | [CrisperWhisper](https://huggingface.co/nyralabs/CrisperWhisper) · [RMBG-1.4](https://huggingface.co/briaai/RMBG-1.4) |
| Ultralytics YOLO | AGPL-3.0: si el editor se ofrece como servicio, obliga a publicar el código. Usar OpenCV/MediaPipe | [github](https://github.com/ultralytics/ultralytics) |
| Remotion en una empresa de 4 personas o más | Requiere Company License | [Remotion FAQ](https://www.remotion.dev/docs/license/faq) |
| Nombres de marcas o personas en efectos y prompts ("estilo Hormozi", "transición Sam Kolder", "efecto CapCut") | Marca y derecho de imagen | [CRITERIO] |

## 5. Procedimiento para meter un asset nuevo

1. ¿Es CC0, MIT/ISC/Apache, OFL o propio? Si no, va solo como uso **A** en un video concreto, fuera del banco.
2. Guardar en `CREDITOS.json` (o el `ORIGEN.json` del banco): URL exacta, autor, licencia, fecha de descarga y captura del texto de la licencia si es una web que cambia (Pixabay, LottieFiles).
3. Si la licencia pide atribución (CC-BY, Twemoji, OpenMoji, Codicons), añadirla al crédito del video o a la descripción.
4. Nunca meter assets de plataformas cerradas (CapCut, Canva, Envato) en el banco, aunque sean "gratis".
5. Antes de vender el editor como producto: revisión legal de GSAP (cláusula de Webflow), de las licencias GPL del build de ffmpeg/melt si se distribuyen binarios, y de la lista de créditos.
