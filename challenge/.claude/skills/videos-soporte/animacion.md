# Gramática de animación (valores probados en el Día 1)

Todo con `kit/motor/motor.js`. Los tiempos van en segundos desde el inicio de la escena.

## Cursor
- Entrada: `M.curIn(c, t, punto)` (0,2 s), lejos del objetivo, por ejemplo abajo a la derecha (1100, 640 lógicos).
- Movimiento: `M.curTo(c, t, p, 0.6–0.9)` con power2.inOut. Los trayectos cortos, como ir de un menú a su ítem, toman 0,4–0,5 s.
- Clic: llega, espera 0,1–0,2 s y `M.clic(c, t)`. Doble clic: `M.dobleClic` (0,2 s entre clics).
- La reacción visual va 0,05 s después del clic: botón presionado, menú abierto, fila seleccionada (`M.clase`).
- En páginas web, `M.mano(c, t)` al llegar al enlace o botón y `M.mano(c, t, false)` al salir.
- Al terminar la interacción, el cursor se va (`M.fout`) para dejar limpia la pantalla.

## Cámara (zoom tipo ScreenFlow)
- `M.cam(camId, t, escala, punto, 0.8–1.0)`:
  - 1,3 para contexto (una zona);
  - 1,5 para un botón o un diálogo;
  - 1,6–1,7 para menús, texto pequeño o un campo.
- **La cámara se adelanta** al cursor: arranca el zoom 0,2–0,3 s antes del movimiento.
- Terminal o código: `M.camL(cam, t, 1.3–1.6, borde_izq, y_centro)` mantiene el inicio de las líneas a la vista.
- Al cambiar de contexto (nuevo diálogo o nueva app): `M.camReset(cam, t, 0.6–0.8)` y después un zoom nuevo.

## Texto
- Prompts largos: `M.type(sel, t, 0.028–0.034)`. Comandos cortos (`claude`): 0,08–0,1 s por letra. Nombres en diálogos: 0,07.
- Comandos largos se **pegan** de una vez (`M.pegar`), como hace la gente real con ⌘V.
- Salida de terminal: líneas o bloques con `M.on(sel, t)` cada 0,3–1,2 s; los pasos lentos de verdad (instalar) llevan más pausa.
- Claude Code pensando: `spinner()` + `M.spin(sid, t0, t1)` durante 1–3 s.

## Apps, diálogos y navegador
- Cambiar de app: `M.cambiarApp(t, {menubar, app}, {menubar, app})`, con la barra de menú cambiada al instante y la app con fundido de 0,3 s.
- Diálogos: `M.pop(sel, t, 0.25–0.3)`; el oscurecido de fondo es `.dim` con `M.fin` en 0,2 s.
- Safari al navegar: `M.cargar(sf, t, 0.8)`. Para descargar: `M.descarga(sf, t)` y luego el popover.
- Scroll de una página: `tl.to("#site", { y: -250, duration: 1.4, ease: "power2.inOut" })`, con el cursor acompañando.
- Arrastrar (de Finder a Aplicaciones): `M.arrastrar(ghost, cur, desde, hasta, t, 1.0)` y después resaltar el destino con `M.clase(…"fs-i drop")`.

## Escenas gráficas
- Entradas: `M.up` (0,6 s, power3.out), con stagger de 0,15–0,9 s para listas o tarjetas.
- Clawd:
  - `M.aterriza` al entrar;
  - `M.blink` cada 3–5 s;
  - `M.walk` mientras se desplaza o trabaja;
  - `M.bob` en espera;
  - `M.salta` al lograr algo.
- Contador que acelera (de 1 a 20): `M.contador(prefijo, 20, t)`.

## Ritmo
- Cada escena empieza y termina limpia, para cortarla o alargarla detrás de Dayanne.
- Un beat de acción cada 0,5–1,5 s mientras pasa algo, y 2–4 s de calma al final.

## Hook del Día 1 (beats ↔ narración)
| Tiempo | Frase de Dayanne | Lo que se ve |
|---|---|---|
| 0–4 s | "¿Cuántas veces has abierto Claude… has pedido algo," | chat de Claude: escribir la pregunta y la respuesta llegando |
| 4–7,5 | "…copiado la respuesta y pegado en otro lado…" | clic en "Copiar" → "✓ Copiado"; aparece Mail y se pega |
| 7,5–11 | "…veinte veces al día?" | contador de 1 a 20 acelerando; bloques que vuelan del chat al correo |
| 11–14 | "…un buscador con esteroides." | el chat se vuelve barra de búsqueda; rayo que "bombea" |
| 14–19 | "…no solo responde: ejecuta." | buscador chico con la etiqueta "Responde"; Clawd cae, piensa y ordena archivos en carpetas; "Ejecuta" |
| 19–22 | "Y eso es lo que vamos a montar hoy." | Clawd al centro, íconos de VS Code, Terminal y Claude, y "Tu stack IA" |
