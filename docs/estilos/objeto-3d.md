# Estilo objeto-3d (imágenes 9:16 para redes)

Imágenes de producto para Instagram y TikTok (1080×1920). El producto aparece como un **objeto físico en 3D**, inclinado, con capas y sombras, y alrededor lleva un titular grande, tarjetas y stickers. El equipo lo aprobó el 2026-12-14 con las 3 piezas de BizzCut. Se ve como si lo hubiera hecho un modelo de imagen, pero es HTML y CSS, así que se edita y se vuelve a sacar en segundos. Viene de la misma familia que las promos de BizzSound y Open Bot Avatar.

Las piezas aprobadas están en `proyectos/editor-imagenes-ig/salida/` (`bizzcut_ig_1_reel_en_minutos_amarillo`, `_2_tomas_a_reel_violeta`, `_3_tu_lo_pides_coral`) y el objeto solo en PNG transparente en `bizzcut_consola_pieza_amarilla.png`.

## Reglas (lo que se aprendió en 5 rondas)
- **Nunca personas.** Ni Dayanne ni nadie: ni fotos, ni fotogramas de tomas, ni celulares con alguien adentro. Tampoco promos ya editadas como relleno.
- **El protagonista es el producto, como objeto.** BizzCut es una consola de edición: pantalla con línea de tiempo (pistas VIDEO, TEXTO, FX y AUDIO, clips en degradé, palabras con una resaltada, silencios recortados en rojo rayado y el cabezal), LEDs, 4 perillas (CORTAR, SUBTÍTULOS, EFECTOS, RITMO) y 8 pads (CORTE, ZOOM, SUBS, FX, B-ROLL, SFX, MÚSICA, EXPORTAR), con 1 o 2 pads encendidos con brillo.
- **Una idea por pieza, y que sea un beneficio concreto:** «Tu reel listo en minutos.», «De 14 tomas a 1 reel.», «Tú lo pides. BizzCut edita.». Va en Jakarta 800 de 136 a 150 px con tracking negativo, y la segunda línea en un bloque de color girado unos −2° o en el color de acento.
- **Colores saturados, un fondo por pieza:** amarillo `#FFD60A` con consola negra y naranja `#FF7A1A`; violeta `#5B2BFF→#2A0E8F` con consola blanca y violeta `#6E3BFF`; coral `#FF7A3D→#F2295F` con consola crema y rosa `#F2295F`. El acento de la consola sale del fondo.
- **Claude va en chico.** La píldora «✦ Funciona con Claude» arriba a la derecha, el cursor «Claude» sobre un control y tarjetas «TÚ A CLAUDE · <orden>», que son lo que la persona le pide.
- **Capas alrededor del objeto:** de 1 a 3 tarjetas blancas giradas entre −4° y 6° con sombra larga (`0 24px 50px`), como «−38 s de silencios y errores», «112 efectos listos», «0:27 reel_final.mp4 · listo» o «9:16 Listo para Reels y TikTok». No más de 4 elementos sueltos.
- **Abajo fijo:** el botón «Pruébalo hoy →» y «Reels · Clases / Tutoriales · Promos».
- **El objeto puede salirse un poco del borde,** pero no se cortan textos ni controles importantes.

## Archivos (`kit/estilos/objeto-3d/`)
- `disp.js`:
  - `bizzcut(el, T)` arma la consola. `T` lleva x, y, escala, rx, rz, cuerpo, canto, pad, acento, pant, tinta, gris, lit, perilla, leds, sombra, estado, clips, grads, palabras y palabraOn.
  - `cursorClaude(el, x, y, color)`.
  - `orden(el, x, y, texto, color, rot)`.
  - `h(tag, css, padre, html)`.
- `base.css` (lienzo de 1080×1920, fuentes, grano) y `comun.js` (`logo()`, `onda()`, íconos `CHISPA` y `TIJERA`).
- `ejemplos/f1.html`, `f2.html` y `f3.html`: las 3 piezas aprobadas. `ejemplos/solo1.html`: el objeto solo, sobre fondo transparente.
- `render.sh`:
  - `./render.sh ejemplos/f1.html salida/` saca un PNG de 2160×3840 y un JPG de 1080×1920;
  - `./render.sh --solo ejemplos/solo1.html salida/ [sombra]` saca un PNG transparente recortado, con o sin sombra al piso.

## Para otro producto
Copia una pieza de `ejemplos/`, cambia el titular, los textos de las tarjetas y la paleta. Si el producto no es un editor, arma su objeto en otra función, al lado de `bizzcut()`, con la misma receta: cuerpo con canto en capas (`translateZ`), tapa, pantalla con su contenido real, controles con `translateZ` y la vista `rotateX(46deg) rotateZ(-22deg)`. Revisa la vista previa y un recorte a resolución completa antes de entregar.
