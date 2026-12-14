# AI Challenge · 30 días

El material de producción del challenge, del guion a los videos de apoyo y el montaje final.

| Carpeta | Qué hay |
|---|---|
| `kit/` | El kit de producción: piezas realistas de macOS, VS Code, Chrome, Safari, Terminal y Claude Code; motor de animación (cursor, clics, zooms, tecleo); renderizador por GPU (Vulkan); generador del guion .docx y herramientas de montaje en FilmCraft. Empieza por `kit/README.md`. |
| `.claude/` | Skills y agentes de Claude Code: `guion-clase`, `videos-soporte`, `preparar-dia`, `montaje-soporte`. |
| `proyectos/dia-NN-*/` | Las fuentes de cada día: escenas, capturas, datos y mapas de escenas. |
| `estudio/` | Editor de video web con IA. |

Las entregas (`Dia_NN/`), los videos y los renders no se suben al repo.

## Flujo de un día
1. **Guion:** skill `guion-clase` → `.docx`.
2. **Apoyos:** skill `videos-soporte` (o `preparar-dia` para el día completo).
3. **Montaje:** el usuario recorta las tomas en FilmCraft. La skill `montaje-soporte` hace la copia con los apoyos y la cámara en la esquina.
