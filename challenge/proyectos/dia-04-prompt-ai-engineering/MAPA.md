# Día 4 · Prompt and AI engineering: mapa de escenas

Guion aprobado: `guion.md` (bloques 1–9). Nodo Digital S.A.S. (la agencia del Día 3) escribe una propuesta comercial para **Casa Marea Hotel Boutique**. **Nunca** se escriben en pantalla las frases de Dayanne. **Nunca se culpa a quien ve**: lo de la propuesta rápida se marca como "tuvo que suponer" (ámbar), jamás "error" ni rojo.

Estándar visual: el del Día 3 (`proyectos/dia-03-skills-agentes/`). Reutiliza sus escenas como referencia de componentes: transcript de Claude Code, VS Code con explorador, Safari con capturas, la cocina de Clawd (`03_skill_vs_agente.py`).

## El proyecto es REAL
Todo lo que aparece en Claude Code salió de corridas reales de Claude Code 2.1.314 (30 oct 2026), en una carpeta aislada, con `--setting-sources project,local`:
- `nodo-digital/`: la carpeta tal como quedó: `empresa.md` (18 líneas), `tarifas.md` (23), `notas_reunion.md` (32), `propuesta_ejemplo.md` (38), `CLAUDE.md` (51), `propuestas/propuesta_casa_marea.html` (255) y `propuestas/propuesta_academia_puente_norte.html` (262).
- `capturas/corridas/runN.txt` = resumen legible (herramientas + texto final de Claude); `runN_herramientas.md` = parámetros completos (incluye el contenido de los `Write`); `runN.jsonl` = crudo. `descartadas/` no se usa.
  - **run0_rapido**: "Hazme una propuesta para un hotel." en una carpeta vacía (bloque 1 y 6). Resultado: `capturas/propuesta_rapida_pantalla.md` ← usa ESTA versión (la original trae datos personales de la cuenta; nunca la muestres).
  - **run1**: el pedido completo (bloque 5) → Claude lee los 4 archivos y **pregunta antes de escribir**.
  - **run2**: la respuesta en una línea → `Write(propuestas/propuesta_casa_marea.html)` + resumen con la tabla de inversión.
  - **run3**: crear el CLAUDE.md (bloque 7) → `Write(CLAUDE.md)`.
  - **run4**: sesión NUEVA, pedido de una frase de Academia Puente Norte (bloque 7) → Claude, siguiendo el CLAUDE.md, dice que no hay notas de esa academia y pregunta lo que le bloquea.
  - **run6**: respuesta en una línea (retoma run4) → `propuestas/propuesta_academia_puente_norte.html` + resumen con inversión.
  - **run5**: sesión nueva, tip de meta-prompting (bloque 8): pide un correo de seguimiento para Valentina + "Antes de hacerlo, mejora este prompt…" → devuelve **Prompt mejorado** y **Lo que me falta saber**.
- `assets/propuesta-casa-marea.png` y `assets/propuesta-academia.png`: capturas reales de las páginas (3072 px de ancho = 1536 lógicos ×2, página completa) para `safari()` con scroll y zooms.

Usa los textos reales: puedes **acortar** (quitar viñetas, párrafos, rutas) pero no inventar resultados.

## Adaptación a Mac (Dayanne graba en Mac)
- Ruta `~/Documents/ai-challenge` (`/Users/dayanne/Documents/ai-challenge`), usuario `dayanne`, menú de macOS, VS Code tema claro. Barra de menú: **"vie 30 oct"**.
- Las rutas largas de `/tmp/...` de las corridas se muestran relativas (`propuestas/propuesta_casa_marea.html`).
- run1 leyó todo con un solo `Bash(ls -la && for f in *.md; do cat "$f"; done)`: muéstralo como `Bash(ls && cat *.md)` con `⎿ empresa.md  notas_reunion.md  propuesta_ejemplo.md  tarifas.md …`, o como cuatro `Read(...)` con sus líneas reales (18/32/38/23). Cualquiera de las dos es fiel.

## Cómo se ve Claude Code (igual que el Día 3)
```
❯ <prompt>                          (fondo gris claro)
⏺ Bash(ls && cat *.md)
  ⎿  …
⏺ Write(propuestas/propuesta_casa_marea.html)
  ⎿  Wrote 255 lines to propuestas/propuesta_casa_marea.html
⏺ Texto de Claude en párrafos cortos (negritas, listas y tablas reales del CLI)
```
Spinner real mientras trabaja. VS Code a pantalla completa con la carpeta **AI-CHALLENGE** y Claude Code en el panel de la terminal; el árbol crece: en 05 aparece `propuestas/propuesta_casa_marea.html`, en 07 `CLAUDE.md`, en 08 `propuesta_academia_puente_norte.html`.
- Lo importante **grande**: zoom sostenido (`camL`) a la línea que importa; texto clave ≥ 20 px reales en 1080p mientras se lee. Nada de planos generales largos con texto diminuto.
- Ritmo: prompt escrito de forma realista (puede acelerarse a la mitad), 2–3 s en cada resultado importante, 2–4 s de calma al final.
- Cifras con formato colombiano real: `$2.975.000`.

## Calidad de cámara (corrección tras la primera entrega: obligatorio)
- **Nada se salta pasos.** Todo archivo que se crea se ve aparecer y se ve **abrir** como lo haría Dayanne: VS Code → clic derecho en el archivo → *Reveal in Finder* → Finder en `propuestas/` → doble clic → Safari carga (como el Día 3, `06_probar`, y como `08_sesion_nueva`).
- **Ningún fotograma en blanco** (Safari cargando vacío, transiciones lavadas). La página aparece ya pintada o con su barra de carga sobre la página.
- **Ninguna línea cortada por los bordes** mientras se sostiene un plano: el encuadre se ancla al bloque (encabezado de sección con margen arriba, línea entera a lo ancho). En scroll de páginas, el encabezado de la sección queda entero con ~40 px de aire arriba.
- **Nada de medio cuadro vacío** en planos sostenidos: si el contenido es corto, la cámara se acerca y lo centra.
- **Foco sin lavar:** prohibido atenuar todo al 28 %. Para señalar un bloque: recuadro suave (borde 2 px del color de acento + fondo al 8 %) y, si hace falta, lo demás al 55 % como mínimo.
- **Documentos que se vean bien:** la propuesta rápida se muestra con la captura real `assets/propuesta-rapida.png` (vista previa de markdown limpia, 3072 px = 1536 lógicos ×2, 4138 lógicos de alto, columna centrada de 900 px) dentro de la pestaña *Preview propuesta_hotel.md* de VS Code. Nada de vistas previas armadas a mano con letra pequeña.
- **Comparaciones editoriales, no miniaturas:** nada de dos tarjetas con la página entera y letra de 8 px. Se comparan **pares de recortes grandes** (≥ 28 px reales) de las dos capturas reales, fila por fila.

## Escenas
| Escena | Bloque | Qué se ve | Duración aprox. |
|---|---|---|---|
| `01_hook` | 1 | **(1)** Claude Code en VS Code: se escribe "Hazme una propuesta para un hotel." → spinner → `Write(propuesta_hotel.md)` → se abre `propuesta_rapida_pantalla.md` (vista previa de markdown) y se recorre: "Conserje IA", "hotel de 40–120 habitaciones", tabla "Implementación única $28.000.000". **(2)** Esos tres puntos se marcan en **ámbar** con la etiqueta "tuvo que suponer" (nunca rojo). **(3)** Corte: el pedido completo pasa rápido (sin leerlo) → Safari con `propuesta-casa-marea.png`: encabezado "Propuesta comercial · Casa Marea Hotel Boutique" → zoom a la tabla de inversión ($2.975.000). **(4)** Las dos lado a lado, quietas (el remate lo dice Dayanne a cámara). | 30–40 s |
| `02_bienvenida` | 2 | "Día 4 · Prompt and AI engineering" + adelanto en 3 tarjetas: notas de la reunión → propuesta (miniatura de `propuesta-casa-marea.png`) → `CLAUDE.md`. | 10–12 s |
| `03_cinco_piezas` | 3 | La cocina de Clawd (la del Día 3, mismo estilo): **(1)** papel que dice "algo rico" → el chef duda (signos de pregunta) y sale un plato cualquiera (un pescado, con una mueca del comensal; nada de culpas). **(2)** Llega la comanda completa: Para: mesa 4 · Alergias: mariscos · Término: medio · Hora: 8:00 p. m. → sale el plato correcto. **(3)** La comanda se transforma en una tarjeta de 5 piezas que se encienden una a una: **Rol · Contexto · Tarea · Formato · Límites**, y una sexta, "+ Ejemplo", con otro tono. Remate: "prompt engineering" pequeño como etiqueta. | 40–50 s |
| `04_proyecto` | 4 | VS Code con la carpeta (`empresa.md`, `notas_reunion.md`, `propuesta_ejemplo.md`, `tarifas.md`; aún sin `propuestas/` ni `CLAUDE.md`). **1** `notas_reunion.md` → zooms: "14 habitaciones… Getsemaní", "Cerca del 70 %… Booking… 18 % de comisión" + la frase de Valentina, "Lista antes del 15 de diciembre", "unos 8 millones para arrancar", y "Pendiente por confirmar: quién les maneja hoy el dominio y el hosting" (sin resaltarlo mucho: es la semilla de las preguntas). **2** `tarifas.md` → zoom a la tabla de servicios. **3** `empresa.md`, un vistazo. **4** `propuesta_ejemplo.md` → zoom a los encabezados `## 1. Resumen … ## 7. Siguientes pasos`. | 35–45 s |
| `05_pedido_completo` | 5 | Se escribe el pedido completo (texto exacto del guion) en Claude Code. Al terminar, el prompt se queda en pantalla y cada pieza se **subraya con su color y una etiqueta pequeña**, en orden: Rol ("Eres el director comercial de Nodo Digital") · Contexto ("Lee notas_reunion.md… depender menos de Booking") · Tarea ("Escribe la propuesta comercial para Valentina Ríos…") · Formato ("Sigue la estructura y el tono de propuesta_ejemplo.md… página profesional con nuestra marca en la carpeta propuestas") · Límites ("Usa solo los servicios y los precios de tarifas.md… no prometas nada que no esté en las notas"); "Si te falta información, pregúntame antes de escribir" en dorado. → spinner → lee los archivos → **las preguntas de run1** acortadas: intro "Leí los cuatro archivos. Antes de escribir necesito que me resuelvas algunas cosas…" + **Lo que me bloquea**: 1 La web y las reservas directas (no hay motor de reservas en tarifas: opciones a/b/c), 2 Hosting y dominio ($650.000/año: ¿incluyo, opcional o fuera?), 3 Marca (sin logo ni colores) + "Con las respuestas a 1, 2 y 3 ya puedo escribir." Zoom sostenido a la 1 y a la 2. → se escribe la respuesta de run2 ("1: la b, el motor de reservas lo contrata el hotel aparte. 2: inclúyelo como opcional. 3: diseño sobrio con nuestro nombre en texto, azul petróleo y arena. Lo demás, como propones.") → spinner → `Write(propuestas/propuesta_casa_marea.html)` "Wrote 255 lines" → resumen real acortado con la tabla **Inversión**: pago único $2.500.000 · $475.000 · $2.975.000; mensual $3.000.000 · $570.000 · $3.570.000; opcional hosting $650.000 · $123.500 · $773.500 (zoom). Aparece `propuestas/` en el explorador. | 80–95 s |
| `06_wow` | 6 | **(1)** Safari con `propuesta-casa-marea.png`, scroll con zooms: encabezado (Para: Valentina Ríos · 30 de octubre de 2026) → **Diagnóstico** con la cita "Es la plata que más me duele." → **Alcance**: "Botón Reservar enlazado al motor de reservas que el hotel contrate" y "No incluye: el motor de reservas…" → **Cronograma** semanas 1–3 + recuadro "antes del 15 de diciembre" → **Inversión** (zoom a Total $2.975.000 y Total mensual $3.570.000) → **Siguientes pasos** ("Revisión de la propuesta con su socio"). **(2)** Lado a lado: izquierda la propuesta rápida con etiquetas ámbar "tuvo que suponer" en: "Conserje IA" (servicio que Nodo no vende), "hotel de 40–120 habitaciones" (Casa Marea tiene 14), "$28.000.000" (precio sin tarifas), "+15–25 % reservas directas" (meta inventada); derecha la de Casa Marea con marcas verdes suaves en: 14 habitaciones · 70 % Booking · Diseño de landing page $2.500.000 (de tarifas.md) · 15 de diciembre. | 70–85 s |
| `07_claude_md` | 7 (1ª mitad) | En la misma sesión se escribe el prompt del CLAUDE.md (texto exacto del guion) → spinner → `Write(CLAUDE.md)` "Wrote 51 lines to CLAUDE.md" → resumen real acortado ("Creé `CLAUDE.md` en la raíz del proyecto. Se carga solo en cada sesión…"). Aparece `CLAUDE.md` en el explorador → se abre → zooms: `## Reglas` (las 4, sostenido), `## Quiénes somos`, `## Qué vendemos` (la tabla de códigos; "Los precios no se copian aquí: consúltalos siempre en tarifas.md"), `## Cómo escribimos` (estructura 1–7). | 50–60 s |
| `08_sesion_nueva` | 7 (2ª mitad) | Que se note la **sesión nueva**: se cierra la terminal (o `/exit`) y se abre otra con `claude` y su banner limpio. Se escribe la frase de Academia Puente Norte (texto exacto del guion) → spinner → lee archivos → respuesta real de run4 acortada: "Antes de escribir necesito resolver algunas cosas: no encontré notas de reunión de Academia Puente Norte… Las reglas no me dejan prometer nada que no esté en las notas…" (zoom: aquí se ve que el CLAUDE.md está mandando) + "Me bloquean": contacto, situación actual, qué esperan de la landing, plazos. → se escribe la respuesta de run6 (texto real) → `Write(propuestas/propuesta_academia_puente_norte.html)` → resumen con la tabla de inversión (LP $2.500.000, RS $1.800.000 mensual, opcionales) → Safari con `propuesta-academia.png`: encabezado (Para: Camila Restrepo) → zoom a la inversión. Mismo diseño que la de Casa Marea. | 60–75 s |
| `09_tip_mejorar` | 8 | Sesión nueva. Se escribe el pedido de run5 ("Escribe un correo de seguimiento para Valentina por si no nos responde la propuesta esta semana.") y luego, resaltada, la frase "Antes de hacerlo, mejora este prompt y dime qué te falta saber para hacerlo bien." → spinner → respuesta real acortada: `## Prompt mejorado` (el bloque citado, zoom a Objetivo y Reglas) → `## Lo que me falta saber`: "Me bloquea": 1 cuándo y cómo se envió la propuesta, 2 quién firma (zoom) → la tabla de supuestos, un vistazo. | 35–45 s |
| `10_reto_dia5` | 9 | "#Día4" → "Mañana · Día 5 · Orquestación de agentes en paralelo", con Clawd (varios Clawd trabajando a la vez, como adelanto). | 10–12 s |
| `promo` | — | Portada `Dia_04_Promo.png` (no es video): la propuesta real de Casa Marea + la tarjeta de 5 piezas + "Día 4 · Prompt and AI engineering". | — |

## Técnico (Linux)
- Primera línea de import de cada `escenas/NN_nombre.py` (igual que el Día 3):
  `import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))`
- Abre archivos con `encoding="utf-8"`.
- Revisión: `bash ./fotos.sh NN_nombre 1,5,9,...` desde esta carpeta. Mira `salida/fotos/NN_nombre/hoja.jpg` con Read.
- **No** corras `render.sh`. No toques el kit ni las escenas de otros.
- Si necesitas un componente que no existe (vista previa de markdown, marcas ámbar "tuvo que suponer", subrayados por pieza del prompt), constrúyelo en tu `.py` con el CSS y el estilo del kit. Referencia: las escenas del Día 3 en `proyectos/dia-03-skills-agentes/escenas/`.
