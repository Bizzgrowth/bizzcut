# BizzSound · banco de sonidos

700 sonidos para editar video (reels, promos, tutoriales) y para música, listos para arrastrar a la línea de tiempo.

## Formato
- WAV, 48 kHz / 24 bit, estéreo.
- Recortados: sin silencio al inicio ni al final, con fundido corto para que no hagan clic.
- Normalizados a un pico de −1 dBFS.
- Nombres: `BizzSound_<Tipo>_<Carácter>[_Corto|_Largo]_<NN>.wav`.

## Qué trae (`BizzSound/`)
| Carpeta | Sonidos | Para qué |
|---|---|---|
| `01_Transiciones` | 74 | cargas, descargas, apagados y movimientos para cambiar de escena |
| `02_Whooshes` | 69 | pasadas de aire, de suaves a rápidas |
| `03_Reverse` | 14 | reverse suave sin agudos, que crece hacia el corte |
| `04_Risers` | 20 | subidas y barridos de aire, hacia arriba y hacia abajo |
| `05_Clicks_UI` | 28 | clics, aciertos y errores de interfaz |
| `06_Notificaciones` | 20 | confirmaciones y avisos |
| `07_Pops_Texto` | 28 | pops y destellos para textos y stickers |
| `08_Impactos` | 92 | golpes, estallidos y explosiones |
| `09_Glitch` | 48 | zaps, pings y efectos digitales |
| `10_Texturas` | 71 | partículas y texturas largas |
| `11_Ambientes` | 24 | fondos sostenidos |
| `12_Percusion_Musical` | 110 | kicks, claps, hi-hats, snaps, rims, toms, bajos |
| `13_Foley_Organicos` | 102 | foley cotidiano y materiales orgánicos |

Total: 700 archivos, 1,4 GB.

## Catálogo
`catalogo.json` lista cada sonido: id, nombre, categoría, tipo, carpeta, archivo, duración, carácter, tono (si lo tiene), forma de onda resumida y archivo de origen. Se regenera con `catalogo.py` (mide las librerías) y `exportar_banco.py` (exporta los WAV).

## Antes de vender: licencias
Estos archivos salen de librerías comerciales (Boom Library y Cymatics). Sus licencias **prohíben revender o redistribuir sus sonidos, también procesados o dentro de otro banco**. Tal como está, este banco sirve para uso propio en los videos de BizzGrowth, no para venderse. Para venderlo hay que reemplazar cada sonido por uno propio o con licencia de reventa, o conseguir una licencia de redistribución por escrito. El campo `origen` de `catalogo.json` dice de dónde viene cada archivo.
