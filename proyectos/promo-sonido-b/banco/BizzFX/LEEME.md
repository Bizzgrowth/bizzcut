# BizzFX · banco de sonidos

**475 sonidos** curados para reels, promos y videos de creadores: transiciones, whooshes, clicks, pops para texto, impactos, risers, glitch, foley, ambientes, golpes de ritmo y tonos. Es el banco que Claude oye, edita y acomoda en la línea de tiempo.

## Qué trae
| Carpeta | Sonidos | Para qué |
|---|---:|---|
| `01_Transiciones` | 45 | Cambios de escena, barridos, poofs |
| `02_Whooshes` | 88 | Movimientos de cámara, textos que entran, paneos rápidos |
| `03_Clicks_UI` | 48 | Clics, confirmaciones, errores, interfaz |
| `04_Pops_Texto` | 8 | Textos, burbujas y tarjetas que aparecen |
| `05_Impactos` | 59 | Golpes de corte, logos, remates |
| `06_Risers` | 49 | Subidas antes de un corte o un drop |
| `07_Glitch` | 45 | Chispazos, interferencias, partículas |
| `08_Organicos_Foley` | 49 | Objetos reales: metal, llaves, tecleo, agua |
| `09_Ambientes` | 24 | Fondos y texturas largas |
| `10_Ritmo_OneShots` | 40 | Bombos, chasquidos, platillos, palmas |
| `11_Tonos` | 20 | Pings y tonos con nota |

## Formato
- WAV, 48 kHz / 24 bit, estéreo.
- Recortados: sin silencio al inicio ni al final, con fundidos de 2 ms (entrada) y 15 ms (salida).
- Normalizados a un pico de −1 dBFS, todos al mismo pico: bájalos en la mezcla a tu gusto.
- Máximo 20 s: los ambientes guardan el principio; los risers, el final, donde está su pico.
- Nombres: `BizzFX_<Tipo>_<Rasgo>_<NN>.wav`, por ejemplo `BizzFX_Whoosh_Aire_03.wav`.

## Catálogo
`catalogo.json` trae cada sonido con su id (`BZ-WHO-012`), nombre, categoría, carpeta, archivo, duración, carácter (grave, medio o brillante), tono cuando lo tiene (por ejemplo `72 Hz · Re2`) y una forma de onda de 64 puntos para buscarlos a ojo.
