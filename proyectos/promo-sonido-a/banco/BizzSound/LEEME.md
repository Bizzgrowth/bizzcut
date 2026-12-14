# BizzSound · banco de sonidos

700 sonidos para editar video (reels, tutoriales, promos) y para hacer música. Están listos para arrastrar a la línea de tiempo.

## Formato
- WAV de 48 kHz / 24 bit, en estéreo.
- Recortados: no tienen silencio al inicio ni al final, y llevan un fundido corto para que no hagan clic.
- Normalizados a un pico de −1 dBFS. Bájalos de volumen en tu editor según la mezcla.
- Nombres: `BizzSound_<Tipo>_<Carácter>[_Corto|_Largo]_<NN>.wav`. Por ejemplo, `BizzSound_Whoosh_Suave_09.wav` o `BizzSound_Kick_Grave_Corto_06.wav`.
  - **Carácter:** grave, suave, presente, brillante o de cristal; dice cómo suena.
  - **Corto / Largo:** está en el nombre cuando hay versiones de distinta duración.

## Qué trae
| Carpeta | Sonidos | Qué hay | Úsalo para |
|---|---:|---|---|
| `01_Transiciones` | 74 | cargas, descargas, apagados y movimientos | cambiar de escena o de tema |
| `02_Whooshes` | 69 | pasadas de aire, de suaves a rápidas | cortes, zooms y textos que entran volando |
| `03_Reverse` | 14 | reverse suave que crece hacia el corte | justo antes de un corte o de una revelación |
| `04_Risers` | 20 | subidas y barridos de aire, hacia arriba y hacia abajo | crear tensión antes de un golpe o del CTA |
| `05_Clicks_UI` | 28 | clics, aciertos y errores de interfaz | tutoriales de pantalla: cada clic, cada paso |
| `06_Notificaciones` | 20 | confirmaciones y avisos | mensajes, alertas, "listo" |
| `07_Pops_Texto` | 28 | pops y destellos | textos, stickers y subtítulos que aparecen |
| `08_Impactos` | 92 | golpes, estallidos y explosiones | logos, cifras grandes, cambios fuertes |
| `09_Glitch` | 48 | zaps, pings y efectos digitales | tecnología, IA, errores a propósito |
| `10_Texturas` | 71 | partículas y texturas largas | fondo de una escena, debajo de la voz |
| `11_Ambientes` | 24 | fondos sostenidos | dar espacio a una toma o a una pantalla |
| `12_Percusion_Musical` | 110 | kicks, claps, hi-hats, open hats, snaps, rims, snares, toms, percusión y bajos | armar el ritmo de un video con música |
| `13_Foley_Organicos` | 102 | foley cotidiano y materiales orgánicos | acciones reales: pasos, objetos, manos |

**Total: 700 archivos, unos 1,4 GB.**

Las mismas carpetas se agrupan en 9 categorías: Percusión 110, Transiciones 108 (Transiciones + Reverse + Risers), Orgánicos 102, Impactos 92, Interfaz 76 (Clicks UI + Notificaciones + Pops Texto), Texturas 71, Whooshes 69, Glitch 48 y Ambientes 24.

## Cómo usarlo
1. **Reels:** un whoosh en cada corte y un impacto cuando entra el dato importante. Un reverse justo antes del corte lo hace sentir más limpio.
2. **Tutoriales:** un clic suave en cada paso de pantalla y una notificación cuando algo sale bien.
3. **Promos:** un riser que sube hasta el logo, un impacto cuando aparece y una textura de fondo.
4. **Videos con música:** kicks, claps, hi-hats y bajos de `12_Percusion_Musical` para marcar el ritmo, con los cortes encima del pulso.

Consejo: pon el pico del sonido en el fotograma exacto del corte, no el inicio del archivo. Los whooshes y los reverse llegan a su punto fuerte al final.

## Con Claude
Si editas con Claude, puedes pedirle que escuche un sonido (pico, ataque, duración y tono), que lo edite (reverse, pitch, EQ, reverb o capas) o que acomode los sonidos en los cortes de tu video, al fotograma.
