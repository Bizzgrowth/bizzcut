# BizzPop

Banco de efectos de sonido para reels, tutoriales, vlogs y promos. **623 sonidos** en 9 carpetas, ordenadas por caso de uso.

## Formato

- WAV, 48 kHz, 24 bit (mono o estéreo según el sonido).
- Recortados al inicio y al final, con fundidos cortos para que no hagan clic.
- Normalizados con el pico a −1 dBFS: baja el volumen en tu editor, no lo subas.
- Duración total: 7.7 min · peso: 132 MB.

## Contenido

| Carpeta | Sonidos | Para qué |
|---|---:|---|
| `01_Transiciones` | 68 | reverse cálidos, sin agudos, que crecen hasta el corte (ponlos terminando justo en el corte) |
| `02_Whooshes_swishes` | 82 | movimiento: zooms, textos que entran, paneos |
| `03_Reverse_risers` | 27 | subidas cortas y reverses para anticipar un cambio |
| `04_Clics_UI` | 77 | botones, cortes secos, obturador de cámara, encajes |
| `05_Pops_de_texto` | 35 | pops limpios para textos, subtítulos y elementos que aparecen |
| `06_Impactos_suaves` | 26 | golpes bajos y redondos para aterrizar un corte o un título |
| `07_Notificaciones` | 48 | confirmaciones y alertas de interfaz, cortas y limpias |
| `08_Percusion` | 187 | kicks, claps, snaps, hats y platillos para armar ritmo o acentuar con música |
| `09_Foley` | 73 | tecleo, llaves, puertas, líquidos, páginas y objetos cotidianos |
| **Total** | **623** | |

## Nombres

`BizzPop_<Tipo>_<Carácter>_<NN>.wav`. El carácter sale del análisis del sonido: Grave, Calido, Redondo, Brillante o Cristal.
El detalle de cada archivo (duración, tono, carácter) está en `../catalogo.json`.

## Qué no trae (a propósito)

Nada que suene a videojuego o a caricatura: sin monedas, logros, premios, boings, poofs, burbujas, dings de juego ni jingles.
Tampoco efectos sci-fi ni bélicos. La versión anterior tenía 999 sonidos; se quitaron 376 por esa razón (ver `FUERA` en `catalogo.py`).

## Antes de vender

Esta versión está armada con sonidos de librerías comerciales con licencia de uso, no de reventa. Sirve para editar videos propios y de clientes,
pero **no se puede vender ni redistribuir tal cual**, ni siquiera procesada. Para venderla hay que reemplazar cada archivo por uno propio o con licencia de redistribución.
`../catalogo.json` guarda el `origen` de cada sonido para hacer ese reemplazo uno por uno.
