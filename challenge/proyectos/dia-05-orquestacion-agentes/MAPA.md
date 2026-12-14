# Día 5 · Orquestación de agentes en paralelo: mapa de escenas

Guion aprobado: `guion.md` (bloques 1–9). Nodo Digital entrega el proyecto de **Aldaba Hotel Boutique** (Getsemaní, Cartagena) con un orquestador, **tres agentes en paralelo** (web, Instagram, WhatsApp) y un **revisor**. **Nunca** se escriben en pantalla las frases de Dayanne. **Nunca se culpa a nadie**: lo que no cuadra se presenta como "cada agente resolvió el hueco a su manera", en ámbar, jamás rojo ni "error".

Estándar de calidad: el del Día 4 corregido (`proyectos/dia-04-prompt-ai-engineering/escenas/`, sobre todo `05_pedido_completo`, `06_wow`, `08_sesion_nueva`, `09_tip_mejorar`). Reutiliza sus componentes y su mecánica: layout editor arriba + terminal abajo mientras se escribe, clic real en "Maximize Panel Size", recuadro de foco, `marco` para encuadres sin cortes, Reveal in Finder → Safari.

## Calidad de cámara (obligatorio)
- **Nada se salta pasos.** Todo archivo que se crea se ve aparecer y se ve **abrir** como lo haría Dayanne (VS Code → clic derecho → Reveal in Finder → doble clic → Safari, o la pestaña de vista previa del .md).
- **Ningún fotograma en blanco** ni transiciones lavadas.
- **Ninguna línea cortada por los bordes** en planos sostenidos; encabezados con aire arriba.
- **Nada de medio cuadro vacío** en planos sostenidos: si el contenido es corto, editor arriba + terminal abajo, o la cámara se acerca y centra.
- **Foco:** recuadro suave (borde 2 px del acento + fondo al 8 %); lo demás al 55 % como mínimo. Nunca atenuar al 28 %.
- **Documentos que se vean bien:** solo capturas reales bien tipografiadas (ver Material). Comparaciones con recortes grandes (≥ 28 px reales), nunca miniaturas de página entera.
- Antes de dar una escena por buena: `fotos.sh` de la escena entera, mirada de editor profesional.

## El proyecto es REAL
Corridas reales de Claude Code 2.1.314 (30 oct 2026, carpeta aislada, `--setting-sources project,local`):
- `aldaba/`: la carpeta final: `brief_hotel.md` (29 líneas tras la corrección; 23 antes: la versión inicial es la del bloque de la descripción del guion), `propuesta_aprobada.md` (43), `entrega/web/index.html` (186) + `styles.css` (215), `entrega/instagram/calendario_diciembre.md` (385), `entrega/whatsapp/guia_respuestas_recepcion.md` (349).
- `capturas/entrega_run2/`: los entregables **antes** de la corrección (los que se ven en el bloque 7).
- `capturas/corridas/`:
  - **run1**: el pedido al orquestador → lee los dos archivos → **plan** (tabla de 3 agentes + revisor) + "Lo que les voy a indicar de entrada" (5 reglas para que los agentes no resuelvan los huecos cada uno a su manera) + "¿Lo lanzo así?".
  - **run2**: "Dale." → lanza **3 `Agent` a la vez** (en segundo plano): "Construir landing Aldaba", "Calendario Instagram diciembre", "Guía WhatsApp recepción" → cuando terminan, `Agent` "Revisar entregables contra brief" → resumen con **Lo que no cuadra** (1 calendario antes del lanzamiento; **2 Instagram y la guía no dicen lo mismo sobre cómo se reserva**; 3 estadías entre temporadas; 4 dato inventado "terraza propia") + correcciones menores + decisiones.
  - **run3**: la corrección en una línea (prompt real abajo) → actualiza el brief y corrige → `Agent` "Segunda revisión contra brief" → "En la segunda revisión no salió nada grave… Los datos, precios, políticas y la forma de reservar coinciden con el brief y dicen lo mismo en la web, Instagram y WhatsApp."
  - `agentes_run2/`: la conversación de cada agente (`web.jsonl`, `instagram.jsonl`, `whatsapp.jsonl`, `revisor.jsonl`, `revisor_2.jsonl`) y **`TIEMPOS.md`** (tiempos reales).
- Prompts reales del usuario: run1 = el del guion (bloque 5); run2 = `Dale.`; run3 = `Mientras no haya motor, las reservas se cierran por WhatsApp: anticipo del 50 % por transferencia y recepción confirma por escrito. La suite tiene terraza, sin decir que es privada. Agrega esto al brief y corrige lo que no cuadre. Después pásaselo otra vez al revisor.`

### Tiempos reales (para el bloque 6)
Web 1 min 36 s (6 herramientas) · WhatsApp 1 min 20 s (4) · Instagram 2 min 35 s (4) · **los tres juntos 2 min 44 s; uno por uno 5 min 31 s** · revisor 2 min 00 s (7). Arrancan entre 17:52:07 y 17:52:25.

### La inconsistencia real (para el bloque 8)
- Instagram, `capturas/entrega_run2/instagram/calendario_diciembre.md` línea 126: `> Reserva directo con nosotros: escríbenos al WhatsApp +57 300 555 0142.` (y CTA "reserva directo por WhatsApp", líneas 95, 128, 140).
- Guía, `capturas/entrega_run2/whatsapp/guia_respuestas_recepcion.md` línea 205: `…toma los datos de la reserva… y confirma con gerencia cómo se cierra la reserva.`
- El dato que faltaba en el brief: **cómo se cierra una reserva** mientras no hay motor. Cada agente lo resolvió a su manera.

## Material visual (capturas reales, 3072 px de ancho = 1536 lógicos ×2)
- `assets/landing-aldaba-v1.png` (antes de corregir, 3067 lógicos de alto) y `assets/landing-aldaba.png` (final, 3229).
- `assets/calendario-instagram-v1.png` / `calendario-instagram.png`, `assets/guia-whatsapp-v1.png` / `guia-whatsapp.png`: vista previa de markdown limpia, columna centrada de 900 lógicos. Mide en la imagen antes de poner zooms.

## Adaptación a Mac
Ruta `~/Documents/ai-challenge`, usuario `dayanne`, VS Code tema claro, barra de menú **"vie 30 oct"**. Horas: 04 = 11:40 · 05 = 11:48 · 06 = 11:52 · 07 = 11:56 · 08 = 12:01. Rutas de `/tmp/...` se muestran relativas. Las lecturas por `Bash(cat …)` pueden mostrarse como `Read(archivo)` con sus líneas reales.

## Cómo se ven los agentes en Claude Code
Transcript igual que el Día 4 (⏺ blanco/verde, ⎿ gris, spinner real). Los tres `Agent` se lanzan en el mismo mensaje y quedan en segundo plano: muéstralos como tres filas `⏺ Agent(Construir landing Aldaba)`, `⏺ Agent(Calendario Instagram diciembre)`, `⏺ Agent(Guía WhatsApp recepción)` con su estado (corriendo → `Done (6 tool uses · 1m 36s)` etc., con los números reales de arriba). Mientras corren, el explorador se va llenando en el orden real: `entrega/web/index.html`, `styles.css`, `entrega/whatsapp/guia_respuestas_recepcion.md`, `entrega/instagram/calendario_diciembre.md`. No inventes una interfaz que Claude Code no tiene: si dudas, usa filas de transcript sobrias.

## Escenas
| Escena | Bloque | Qué se ve | Duración aprox. |
|---|---|---|---|
| `01_hook` | 1 | Gráfica, paleta clara, un beat por frase: **(1)** "Aldaba · aprobada" (sello verde suave sobre la propuesta) y las tres tarjetas por entregar: Web · Instagram · WhatsApp, con "15 dic". **(2)** "Una detrás de otra": una línea de tiempo larga, tarjeta tras tarjeta, que se pasa de la semana. **(3)** "Un equipo": tres Clawd trabajando a la vez, tres barras que avanzan juntas. **(4)** "Dirigirlo": un Clawd director con su tablero (plan → equipo → revisión). | 40–50 s |
| `02_bienvenida` | 2 | "Día 5 · Orquestación de agentes en paralelo" + adelanto: plan → 3 agentes a la vez → revisor ✓. | 10–12 s |
| `03_orquestacion` | 3 | La cocina de Clawd (estilo Días 3–4) en banquete: el jefe recibe la comanda grande, reparte entradas / plato fuerte / postres a tres cocineros que trabajan a la vez, y prueba cada plato antes de servir. Etiquetas: "Orquestador · el jefe", "Agentes · los cocineros", "Revisor · prueba antes de servir". Línea de tiempo "uno detrás de otro" vs "a la vez". Regla: "Solo se reparte lo que no depende entre sí" (postre ≠ espera a la entrada; servir ≠ antes de cocinar). | 80–90 s |
| `04_proyecto` | 4 | VS Code con la carpeta (explorador: `brief_hotel.md`, `propuesta_aprobada.md`, `entrega/` vacía). Word wrap a 80. **1** `brief_hotel.md` → zooms: habitaciones y tarifas (tabla), políticas, tono de la marca. **2** `propuesta_aprobada.md` → zoom al Alcance (incluida "Guía de respuestas de WhatsApp… agregada al aprobar"). **3** `entrega/` vacía. Cierre con el brief destacado (recuadro suave): es lo que todos los agentes leen. Usa la versión inicial del brief: `capturas/brief_inicial.md` (23 líneas). | 40–50 s |
| `05_pedido_plan` | 5 | Editor (brief) arriba + terminal abajo. Se escribe el pedido completo (texto exacto del guion) y se marcan con recuadros/subrayados sus partes clave: "tres agentes a la vez", cada tarea con **su carpeta** (entrega/web, entrega/instagram, entrega/whatsapp), "Antes de lanzarlos, muéstrame el plan" (dorado) y "pásale todo a un revisor". Enter → clic en maximizar → lee los archivos → **el plan de run1** acortado: tabla de los 3 agentes (zoom sostenido), "Fase 2: revisor", "Lo que les voy a indicar de entrada" (zoom a la idea "para que los tres agentes no los resuelvan cada uno a su manera"), "¿Lo lanzo así?" → se escribe `Dale.` | 90–110 s |
| `06_equipo` | 6 | Tras "Dale.": los tres `⏺ Agent(...)` aparecen casi juntos y corren en paralelo; el explorador se llena en el orden real; reloj/marcador sobrio con el tiempo de cada agente al terminar (1m 20s, 1m 36s, 2m 35s, con sus tool uses). Cierre: tarjeta limpia con "3 agentes · 2 min 44 s a la vez" frente a "5 min 31 s uno por uno" (números grandes, recortes del transcript real al lado). | 60–75 s |
| `07_entregables` | 7 | **1** Landing: explorador → clic derecho en `entrega/web/index.html` → Reveal in Finder → doble clic → Safari con `landing-aldaba-v1.png` ya pintada: portada, habitaciones y tarifas (zoom a los tres precios), qué incluye, políticas, contacto y botón flotante de WhatsApp. **2** Vuelta a VS Code: `calendario_diciembre.md` en la pestaña Preview con `calendario-instagram-v1.png`: "Resumen del mes" (tabla, zoom) y una publicación con su texto. **3** `guia_respuestas_recepcion.md` en Preview con `guia-whatsapp-v1.png`: "Reglas de oro" y una plantilla (zoom). | 75–90 s |
| `08_revisor` | 8 (1ª parte) | Terminal: `⏺ Agent(Revisar entregables contra brief)` corriendo → Done (7 tool uses · 2m 00s) → resumen real: "Lo que no cuadra", foco en **2 · Instagram y la guía no dicen lo mismo sobre cómo se reserva** → comparación editorial con dos recortes grandes reales (Instagram línea 126 vs guía línea 205), etiqueta ámbar "cada uno lo resolvió a su manera". Luego se escribe la corrección de run3 → edita el brief y los archivos (`Edit`…) → `⏺ Agent(Segunda revisión contra brief)` → "En la segunda revisión no salió nada grave… coinciden… y dicen lo mismo en la web, Instagram y WhatsApp" (zoom sostenido). Remate: en el explorador, `brief_hotel.md` con la línea nueva de cómo se reserva resaltada. | 75–90 s |
| `09_tres_reglas` | 8 (2ª parte, a cámara) | Gráfica de apoyo para pantalla dividida, solo palabras clave: tres tarjetas que entran una a una: **1 Brief compartido** · **2 Tareas independientes, cada una con su carpeta** · **3 Tú apruebas y revisas**; remate "Tú diriges". Con Clawd director. | 35–45 s |
| `10_reto_dia6` | 9 | "#Día5" → "Mañana · Día 6 · Conecta tu segundo cerebro (Notion, Obsidian, Graphify)", con Clawd. | 10–12 s |
| `promo` | — | Portada `Dia_05_Promo.png`: tres agentes en paralelo + la landing real de Aldaba + "Día 5 · Orquestación de agentes en paralelo". | — |

## Técnico (Linux)
- Primera línea de cada `escenas/NN_nombre.py`: `import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))`
- Archivos con `encoding="utf-8"`. Revisión: `bash ./fotos.sh NN_nombre 1,5,9,...` y mira `salida/fotos/NN_nombre/hoja.jpg`.
- **No** corras `render.sh`. No toques el kit ni las escenas de otros días (puedes copiar código de ellas).
