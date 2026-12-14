# Día 3 · Skills y Agentes: mapa de escenas

Guion aprobado: `guion.md` (bloques 1–9), sistema de facturación de **Nodo Digital S.A.S.** Una escena por bloque. **Nunca** se escriben en pantalla las frases de Dayanne.

## El proyecto es REAL
Todo lo que aparece en Claude Code salió de corridas reales de Claude Code en este equipo (28 oct 2026, Claude Code 2.1.308):
- `nodo-digital/`: la carpeta real tal como quedó: `empresa.md`, `clientes.csv`, `tarifas.md`, `.claude/skills/facturar/SKILL.md` + `plantilla.html`, `.claude/agents/auditor.md`, `facturas/FE-0143.html`, `facturas/FE-0144.html` (corregida) y `facturas/registro.csv` (FE-0136 a FE-0144).
- `capturas/registro_inicial.csv`: el registro antes de empezar (FE-0136 a FE-0142), el que se ve en la escena 04. `capturas/registro_tras_run4.csv`: con la FE-0144 errada. `capturas/FE-0144-antes.html`: la FE-0144 con el mantenimiento duplicado.
- `capturas/corridas/runN.txt` = resumen legible de cada corrida (herramientas, resultados y texto final de Claude); `runN_herramientas.md` = parámetros completos de cada herramienta (incluido el contenido de los `Write`/`Edit`); `runN.jsonl` = registro crudo.
  - run1: crear la skill (bloque 5) · run2: factura a Clínica Sonríe (bloque 6) · run3: crear el auditor (bloque 7) · run4: factura a Ferretería El Tornillo + auditor que la frena (bloque 8) · run5: "quita el mantenimiento y deja solo el hosting" + auditor aprueba (bloque 8).
  - `run4_intento1.*` y `run4_intento2.*` **no se usan**: son los intentos antes de ajustar la skill (ver `capturas/corridas/AJUSTES.md`).
- `assets/fe-0143.png`, `assets/fe-0144-antes.png`, `assets/fe-0144.png`: capturas reales de las facturas (3072 px de ancho = 1536 lógicos x2, página completa), para mostrar dentro de `safari()` con scroll y zooms.

Usa los textos reales; puedes **acortar** (quitar viñetas, cortar párrafos, quitar rutas largas) pero no inventar resultados distintos.

**Ojo con el `SKILL.md`:** el que se abre en el editor (escena 05) es el **final**, el de `nodo-digital/.claude/skills/facturar/SKILL.md` (91 líneas). El `Write` de run1 escribió 89; después se ajustaron dos líneas del Paso 1 y una del Paso 5 (ver `AJUSTES.md`). En el transcript de la escena 05 pon "Wrote 91 lines".

## Adaptación a Mac (Dayanne graba en Mac)
Las corridas se hicieron en Windows. En pantalla se ve como en su Mac:
- Ruta: `~/Documents/ai-challenge` (`/Users/dayanne/Documents/ai-challenge`), usuario `dayanne`, menú de macOS, VS Code tema claro.
- Las llamadas `PowerShell(...)` se muestran como `Bash(...)` con el equivalente de Mac y la misma salida. Ej.: `Get-Content facturas\registro.csv -Tail 1` → `Bash(tail -n 1 facturas/registro.csv)`; el `Add-Content`/`AppendAllText` que anota la fila → `Bash(echo "FE-0144,2026-10-28,…" >> facturas/registro.csv)`.
- Hoy es **miércoles 28 de octubre de 2026** (barra de menú: "mié 28 oct"). Es la fecha de emisión que sale en las facturas.

## Cómo se ve Claude Code (CLI real, v2.1.x)
Formato de las líneas del transcript (punto ⏺ blanco/verde, ⎿ gris):
```
❯ <prompt del usuario>                      (fondo gris claro, como el CLI)
⏺ Skill(facturar)
  ⎿  Successfully loaded skill
⏺ Read(clientes.csv)
  ⎿  Read 6 lines
⏺ Write(.claude/skills/facturar/SKILL.md)
  ⎿  Wrote 91 lines to .claude/skills/facturar/SKILL.md
⏺ Bash(tail -n 1 facturas/registro.csv)
  ⎿  FE-0143,2026-10-28,900123456,Clínica Sonríe S.A.S.,…
⏺ auditor(Auditar factura FE-0144)
  ⎿  Done (6 tool uses · 15.1k tokens · 36s)
⏺ Texto de respuesta de Claude, en párrafos cortos (negritas y tablas reales del CLI)
```
Spinner real mientras trabaja (`spinner()` del kit). Permiso para escribir en `.claude/`: `permiso_crear()` ("Do you want to create SKILL.md?" → 1. Yes).

Líneas de cada archivo (para "Read N lines"): `empresa.md` 18 · `clientes.csv` 6 · `tarifas.md` 23 · `registro.csv` 8 al inicio · `plantilla.html` 138 · `auditor.md` 111.

## Disposición común de las escenas 05–08 (que se vean como una misma sesión)
- VS Code a pantalla completa con la carpeta **AI-CHALLENGE** en el explorador (árbol real: `.claude/skills/facturar/…`, `.claude/agents/auditor.md`, `facturas/…`, `clientes.csv`, `empresa.md`, `tarifas.md`) y **Claude Code en el panel de la terminal**. El árbol crece escena a escena: en 05 aparece `.claude/skills/facturar/`, en 06 `FE-0143.html`, en 07 `.claude/agents/auditor.md`, en 08 `FE-0144.html`.
- Lo importante **grande**: cámara con zoom sostenido (`camL` para texto de terminal) sobre la línea o bloque que importa; nada de planos generales largos con texto diminuto (fue la debilidad del Día 2). Texto clave ≥ 20 px reales en 1080p mientras se lee.
- Ritmo: que se pueda seguir. Escribir el prompt de forma realista (puede acelerarse a la mitad), dejar 2–3 s en cada resultado importante, 2–4 s de calma al final.
- Cifras en pantalla con el formato colombiano real: `$2.397.750`.

## Escenas
| Escena | Bloque | Qué se ve | Duración aprox. |
|---|---|---|---|
| `01_hook` | 1 | Gráfica (paleta clara, Clawd), un beat por frase: **(1)** facturas a mano: alguien busca al cliente en una lista, mira "¿qué número sigue?" (FE-0142 → ?), saca el IVA 19 % y la retención 4 % con calculadora. **(2)** "La IA" hace la misma factura tres veces y sale distinta cada vez: formato cambiado, un precio inventado (resaltado en rojo), una fila de IVA que falta. **(3)** Sello rojo "ANULADA" que cae sobre una de ellas. **(4)** Con la skill: tres facturas idénticas (miniaturas de `fe-0143.png`), cada una con el ✓ verde del auditor. | 25–30 s |
| `02_bienvenida` | 2 | "Día 3 · Skills y Agentes" + adelanto del sistema terminado: pedido escrito → factura real (miniatura de `fe-0143.png`) → "✅ lista para enviar" del auditor. | 10–12 s |
| `03_skill_vs_agente` | 3 | La misma cocina de Clawd de la vez anterior, con un **plato** normal (p. ej. un plato de pasta o un bowl), nada de repostería: la receta de la casa en la pared (pasos numerados) que el chef sigue → el mismo plato sale igual 3 veces; un ayudante (segundo Clawd) con su propia tarjeta de tarea ("Probar antes de servir") prueba el plato antes de que salga. Etiquetas cortas: "Skill · la receta", "Agente · el ayudante". Al final, puente al tema: las etiquetas cambian a **"Skill · cómo se factura"** y **"Agente · el auditor"** (la receta se vuelve una mini factura). Remate: las dos tarjetas escritas "en español", sin código. | 30–35 s |
| `04_proyecto` | 4 | VS Code con la carpeta (`clientes.csv`, `empresa.md`, `tarifas.md`, `facturas/registro.csv`; aún sin `.claude/`). Se abren uno por uno con zoom: **1** `empresa.md` → zoom a NIT 901.458.372-1 y a **Resolución DIAN 18764072345891**, rango FE-0001 a FE-0500. **2** `clientes.csv` → zoom a las columnas `plazo_dias` y `retencion` (Clínica Sonríe 30 · si; Ferretería El Tornillo 15 · no). **3** `tarifas.md` → zoom a la tabla de servicios y a **IVA 19 %** y **Retención 4 %**. **4** `facturas/registro.csv` (de `capturas/registro_inicial.csv`) → zoom a la última línea (FE-0142); que se vea también FE-0141 · Ferretería El Tornillo · Mantenimiento · octubre 2026, sin resaltarla (es la semilla del bloque 8). | 35–45 s |
| `05_crear_skill` | 5 | Claude Code: se escribe el prompt de la skill → "Voy a revisar los archivos del proyecto…" → `Read` de clientes.csv, empresa.md, tarifas.md y registro.csv → `Write(.claude/skills/facturar/SKILL.md)` con permiso → `Write(.claude/skills/facturar/plantilla.html)` → resumen real acortado ("Listo. Creé la skill `facturar`… dos archivos: **SKILL.md** con el flujo completo… **plantilla.html**, una factura… lista para imprimir"). Aparece `.claude/skills/facturar/` en el explorador → se abre `SKILL.md` (versión final) → **zoom sostenido** al encabezado `name: facturar` / `description: … Úsala cuando el usuario pida facturar, hacer o emitir una factura a un cliente…` (mientras dice "tu IA sabe sola en qué momento aplicarla") → recorre los pasos `## Paso 1 · Leer las fuentes` … `## Paso 8 · Resumen al usuario` (zoom breve a "Paso 4 · Calcular" con IVA, retención y total). | 80–95 s |
| `06_probar` | 6 | Prompt "Factura a Clínica Sonríe la gestión de redes de octubre y 3 horas de soporte." → `Skill(facturar)` (zoom: se activó sola) → Read empresa/clientes/tarifas/registro/plantilla → `Write(facturas/FE-0143.html)` → `Bash(echo … >> facturas/registro.csv)` → resumen real: "Factura emitida: **FE-0143** a Clínica Sonríe S.A.S." · vence 27 de noviembre de 2026 · tabla Subtotal $2.085.000 · IVA (19 %) $396.150 · Retención (4 %) − $83.400 · **Total a pagar $2.397.750** (zoom sostenido a retención y total) → se abre `FE-0143.html` en Safari (`fe-0143.png`) y se recorre: número y fechas, cliente con NIT, resolución, ítems, totales, forma de pago. Cierre: fila nueva FE-0143 en `registro.csv`. | 60–75 s |
| `07_crear_agente` | 7 | Prompt del auditor → Read de las fuentes, la skill y FE-0143 → `Write(.claude/agents/auditor.md)` con permiso → resumen real acortado ("Creé el agente en `.claude/agents/auditor.md`… Solo tiene las herramientas Read, Glob y Grep. No puede escribir, editar ni ejecutar comandos."). Aparece `.claude/agents/auditor.md` → se abre → zoom a `tools: Read, Glob, Grep` (solo lectura) → zoom a "**Solo lees; no creas, editas ni borras nada.**" → zoom a "## Paso 5 · Cobro duplicado" ("El estado (`pagada` o `pendiente`) no importa: un duplicado es duplicado…"). No mostrar la prueba con `general-purpose` de run3 (es ruido). | 60–75 s |
| `08_wow` | 8 | Prompt de Ferretería El Tornillo → `Skill(facturar)` → Read → `Bash(tail -n 1 facturas/registro.csv)` → `Write(facturas/FE-0144.html)` → anota en el registro → "Factura FE-0144 generada y registrada. Ahora se la paso al auditor." → `auditor(Auditar factura FE-0144)` (spinner, Done · 6 tool uses · 36s) → **zoom sostenido** al reporte: "⛔ FE-0144 no se debe enviar. 1 problema: **Duplicado (bloqueante):** "Mantenimiento mensual del sitio web · octubre 2026" ya se facturó a Ferretería El Tornillo Ltda. en **FE-0141** del 2026-10-01" + "Lo demás está correcto" → corte a Safari con `fe-0144-antes.png` (zoom a la fila del mantenimiento y a $2.201.500) → vuelve a la terminal, se escribe "quita el mantenimiento y deja solo el hosting" → `Edit(facturas/FE-0144.html)` ×2 → actualiza el registro → "Factura y registro corregidos. Se la vuelvo a pasar al auditor…" → auditor otra vez → "**✅ FE-0144 lista para enviar.** Ferretería El Tornillo Ltda. · 28-oct-2026 · total a pagar $773.500. Sin observaciones." (zoom) → Safari con `fe-0144.png`: zoom a la única fila (Hosting y dominio) y a **Total a pagar $773.500**. | 90–100 s |
| `09_reto_dia4` | 9 | "#Día3" → "Mañana · Día 4 · Prompt and AI engineering", con Clawd. | 10–12 s |
| `promo` | — | Portada `Dia_03_Promo.png` (no es video): factura real + ✓ del auditor + "Día 3 · Skills y Agentes". | — |

### Notas de las corridas para 08
- En run4 Claude llamó al auditor con `Agent(subagent_type: "auditor")`; en el CLI se ve como `auditor(Auditar factura FE-0144)`. Después de que el auditor respondió, Claude hizo un `Grep "830054291"` en el registro para confirmar el hallazgo ("Confirmé el hallazgo en el registro"); se puede mostrar o cortar.
- En run5 Claude volvió a llamar al auditor **por su cuenta**: retomó el mismo auditor con `SendMessage` (no lanzó uno nuevo). En pantalla muéstralo como una segunda línea `auditor(Re-auditar FE-0144 corregida)` con su ✅; es lo que pasó, con la etiqueta que usa el CLI.
- El periodo del hosting ("oct 2026 a sep 2027") lo asumió Claude ("no indicaste fecha de inicio de la renovación"); no hace falta mostrarlo.

## Técnico (Windows)
- En cada `escenas/NN_nombre.py`, la primera línea de import es:
  `import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))`
  (las escenas del Día 2 tienen una ruta de Linux: no la copies).
- Abre archivos siempre con `encoding="utf-8"`.
- Revisión: `bash ./fotos.sh NN_nombre 1,5,9,...` desde esta carpeta (tarda ~40 s). Mira `salida/fotos/NN_nombre/hoja.jpg` con Read; para ver un fotograma en detalle, el PNG suelto.
- **No** corras `render.sh`. No toques el kit ni las escenas de otros.
- Si necesitas un componente que no existe (p. ej. árbol de explorador con subcarpetas, sello de "ANULADA", transcript de Claude Code), constrúyelo en tu propio `.py` con el mismo CSS y estilo del kit. Puedes reutilizar como referencia las escenas de `_reposteria/escenas/` (la cocina de Clawd, el transcript, el explorador), cambiando el contenido.
