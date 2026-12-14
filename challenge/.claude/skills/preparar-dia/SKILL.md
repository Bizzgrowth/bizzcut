---
name: preparar-dia
description: Orquesta la preparación completa de uno o varios días del AI Challenge, del guion de narración a los videos de soporte entregados, repartiendo el trabajo entre los agentes guionista, animador y revisor-visual. Úsala cuando pidan "preparar el día N", "hacer los días N a M" o avanzar varias clases a la vez.
---

# Preparar un día (o varios)

Coordina; no hagas todo tú. Para cada día:

## 1. Contexto
- Busca la clase en `.claude/skills/guion-clase/calendario.md` y revisa la anterior, para que el cierre de ayer y el arranque de hoy encajen.
- Revisa qué existe ya en `Dia_NN/` y en `proyectos/`. **Lo entregado no se toca.**

## 2. Guion (agente `guionista`, uno por día; varios días pueden ir en paralelo)
- Pídele el borrador siguiendo la skill `guion-clase`. Te lo devuelve como texto.
- **Muéstraselo a Jonathan en la consola y espera su aprobación.** No generes el .docx hasta que lo apruebe.
- Con el visto bueno: `guion.md` va en `proyectos/dia-NN-slug/` y el docx se genera con `kit/guiones/generar_docx.js` en `Dia_NN/`.

## 3. Mapa de escenas
- Cada bloque del guion es una escena `NN_nombre`, con una línea que diga qué se ve. El hook va dividido en beats por frase.
- Si un paso técnico necesita pantallas reales nuevas (una web, un instalador, Claude Code), anótalo y captúralo primero (`videos-soporte/capturas.md`).
- Muestra el mapa a Jonathan si el día trae algo nuevo, y crea el proyecto con `kit/herramientas/nuevo_dia.sh NN slug "Título"`.

## 4. Escenas (agente `animador`, **uno por escena**, en paralelo)
- Cada animador recibe: la ruta del proyecto, el nombre de la escena, el texto del bloque y su beat de narración, y la línea del mapa.
- Cada uno escribe **solo** sus `escenas/NN_nombre.py` y `.js`, y revisa con `./fotos.sh`. **No renderiza video**: varios Chrome a la vez renderizando saturan el equipo.
- Lanza 3 o 4 animadores a la vez como máximo.

## 5. Revisión (agente `revisor-visual`)
- Con mirada fresca, sin el razonamiento del animador. Le das la escena, el bloque del guion y la hoja de fotos, y aplica `videos-soporte/revision.md`.
- Lo que encuentre vuelve al animador de esa escena.

## 6. Render y entrega (tú, en secuencia)
- `./render.sh` (todas) o `./render.sh NN_nombre`. Es secuencial y con GPU por Vulkan.
- Verifica: `level=40`, etiquetas de color bt709 (primaries, trc y colorspace; nunca "unknown"), número exacto de fotogramas y 0 errores de GPU en journalctl.
- `./entregar.sh` → `Dia_NN/`. Avísale a Jonathan qué hay y qué partes son réplicas (pantallas que no se pudieron capturar).

## 7. Cierre: el día no está terminado sin su guion
En el Día 2 se entregaron los videos y faltó el .docx. Antes de dar un día por terminado, `Dia_NN/` tiene que tener **los dos entregables**:
- [ ] `Dia_NN_<Titulo>.docx`, generado con `node kit/guiones/generar_docx.js proyectos/dia-NN-slug/guion.md Dia_NN/Dia_NN_<Titulo>.docx`;
- [ ] las escenas `NN_*.mp4` y `Dia_NN_Promo.png`.

El docx sigue **exactamente** el formato del Día 1 que editó Jonathan:
- título y bloques `N · Nombre  (mm:ss – mm:ss)`;
- [CÁMARA]/[PANTALLA], diálogo, notas y la descripción al final.
- **Nada** de instructora, duración, convenciones ni subtítulos.
- No lo edites a mano: el generador ya lo hace así, y además deja cada bloque entero en su página y la descripción en página nueva.
