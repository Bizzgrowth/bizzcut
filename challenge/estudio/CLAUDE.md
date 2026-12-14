# Estudio: editor de video con IA

Editor web local (`node servidor.js` → http://127.0.0.1:4800). La persona edita en el navegador y tú editas el mismo proyecto
desde la terminal. Cada cambio aparece **en vivo** en su pantalla, con deshacer y una línea en el panel de actividad.

## Regla de oro
**Todo cambio pasa por `node cli.js <proyecto> …`.** Nunca edites `proyectos/*/proyecto.json` a mano ni con scripts: el
servidor es el único que lo escribe.

## Cómo trabajar
1. Mira antes de tocar:
   - `node cli.js <p> ver`: tramos, subtítulos, sonidos y propuestas;
   - `node cli.js <p> palabras`: la transcripción con índices y tiempos (corrige con `palabra <i> "texto"`).
   - Para ver la imagen: `node cli.js <p> foto <t>` devuelve un .jpg con el zoom y los subtítulos, que abres con Read.
2. Cuenta lo que vas a hacer con `node cli.js <p> nota "voy a…"`: la persona lo lee en vivo.
3. Haz los cambios con `--nota "por qué"`, y agrupa los relacionados en un `op lote` para que sean un solo deshacer.
4. Responde corto, en español, con lo que cambiaste.
5. **No exportes** si no te lo piden: el render tarda unos 2 minutos.

## Tiempos: no los confundas
- **Fuente:** segundos del video original, que usan `cortar`, `restaurar`, los tramos (`in`/`out`) y las palabras.
- **Editado:** segundos de la edición final, que usan `dividir`, los `sonidos.t` y el cabezal de la interfaz.
- **Zoom:** los tiempos de `escala` son relativos al inicio de su tramo.

## Modelo del proyecto
- `tramos`: pedazos de un medio, en orden.
  - Campos: `{id, medio, in, out, escala: [[t, s, curva]…], foco: [x, y], transicion: null|"flash"}`.
  - Curvas: `""` (punto inicial), `"corte"` (salta), `"out"` (frena al llegar), `"inout"`, `"lineal"`.
  - Si la persona tocó el zoom o el foco a mano, el tramo trae `camara_manual` / `foco_manual`: respétalo salvo que te pida cambiarlo.
- `subtitulos.grupos`:
  - campos: `{id, medio, p0, p1, antes, clave, despues, x, y_clave, alin, tam_clave, pildora, halo}`;
  - `p0`–`p1` son índices de palabra, y el tiempo sale solo de ellos;
  - `x` es el centro y `y_clave` el borde superior de la clave, en px de 1080x1920.
- `sonidos`: `{id, nombre, t, db}`. El nombre sale de `kit/sonido/banco` (pop_2, clic_4, whoosh_3, whip_1, zap_1…).
- `descartes`: propuestas de corte. Estados: `propuesto` (la persona decide), `aprobado` o `rechazado`. Nunca apruebes por tu cuenta lo que la persona no pidió aprobar.
- `musica`: `{archivo, db, desde}`.

## Comandos
```
node cli.js <p> cortar <a> <b> | restaurar <a> <b>        (fuente)
node cli.js <p> dividir <t>                               (editado)
node cli.js <p> zoom <tramo> '[[0,1.06,""],[0.4,1,"out"]]'
node cli.js <p> foco <tramo> 0.52 0.40
node cli.js <p> flash <tramo> on|off
node cli.js <p> sonido pop_2 3.20 -8
node cli.js <p> texto g4 '{"clave":"money","antes":"the most","y_clave":1180}'
node cli.js <p> op agregar '{"tipo":"grupos","obj":{"medio":"bruto","p0":10,"p1":12,"antes":"","clave":"…","despues":"","x":540,"y_clave":1180}}'
node cli.js <p> op lote '{"ops":[{"op":"cambiar","args":{"tipo":"tramos","id":"t3","campos":{"transicion":"flash"}}}, …]}'
node cli.js <p> trabajo camara | colocar | agrupar '{"medio":"bruto"}' | analizar | musica '{"bpm":109}' | exportar
node cli.js <p> deshacer
```

## Estilo profesional (medido en el reel de referencia, `referencias/edicion-pieza-2/analisis.md`)
- **Ritmo:**
  - deja 85 ms antes de la primera palabra y 155 ms después de la última;
  - recorta las pausas de más de 350 ms hasta dejarlas en ~250 ms;
  - quita los arranques en falso y quédate con la última toma.
- **Cámara:**
  - quieta: entra y se queda; nunca flota;
  - al empezar, empuje 1 → 1,2;
  - idea nueva: flash blanco de 2 f y asentamiento 1,06 → 1;
  - jump cut: alterna el encuadre entre 1,0 y 1,15;
  - énfasis: punch-in a 1,3 que asienta en 1,22, o zoom out rápido;
  - planos abiertos: trabaja más cerca.
- **Subtítulos:**
  - grupos de 1–4 palabras con UNA clave amarilla (la palabra con más carga), y el resto blanco a la mitad de tamaño;
  - en planos medios van sobre el pecho, con la clave 0,073·alto por debajo de la barbilla;
  - nunca sobre la cara ni por debajo de 0,80·alto (ahí está la interfaz de las redes);
  - zigzag horizontal entre grupos.
  - `trabajo colocar` los ubica midiendo a la persona con visión.
- **Audio:**
  - golpe corto (clic_4, −9 dB) en cada flash y aire (whoosh) en los empujes;
  - la música va ~12 dB bajo la voz;
  - máster a −15 LUFS.
- **Licencias:** solo material propio, CC0, MIT u OFL. Nada de assets de CapCut ni de packs dudosos.
