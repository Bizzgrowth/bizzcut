# Estilo caso cliente · kit de edición de reels

Edita reels verticales de **caso de cliente** con el estilo violeta de Bizzgrowth:

- subtítulos de tres niveles, con la palabra clave en serif violeta;
- insignias de vidrio;
- escenas de gráficos que muestran el caso real: la bandeja que se llena, el agente respondiendo, la llamada, la cita agendada.

Se parte siempre de las **tomas en crudo**. Lo puede manejar una persona, pero está pensado para que **Claude Code** haga casi todo: lee `CLAUDE.md` y sigue la guía.

![Subtítulos: original editado a mano frente a la capa del kit](docs/img/subtitulos.jpg)
*Los subtítulos del kit replican los del reel de referencia, medidos sobre sus fotogramas: tipografías, degradado, tamaños y tiempos. En esta imagen el fondo está desenfocado solo para que se vea únicamente la capa del kit; en el reel va sobre la toma en crudo, nítida.*

![Gráficos: antes y ahora](docs/img/antes_despues.jpg)
*Las escenas de gráficos, rehechas: en vez de íconos genéricos, el caso concreto. Laura escribe por Instagram, el agente le responde y agenda; el agente llama a Camila, que dejó sus datos en el anuncio; y el recorrido completo del paciente.*

![Escenas del ejemplo](docs/img/escenas.jpg)

---

## Qué hay aquí

| Carpeta | Qué es |
|---|---|
| `kit/estilos/caso-cliente/` | El estilo: `caso.css` (colores, tipografías, vidrio) y `caso.js` (`CC.subtitulos`, `CC.insignia`, íconos) |
| `kit/herramientas/` | `render.js` convierte HTML a video. `armar.py` arma el reel desde las tomas. `transcribir.py` da tiempos por palabra y un borrador de subtítulos. `revisar.py` hace hojas de fotogramas para revisar |
| `kit/fuentes/` | Inter y Tinos (licencias libres, ver `kit/fuentes/LICENCIAS.md`) |
| `proyectos/fede/` | **Ejemplo completo:** el reel de la Clínica Fede (subtítulos y las 3 escenas de gráficos) |
| `proyectos/_plantilla/` | Lo que se copia al crear un reel nuevo (`./nuevo_reel.sh`) |
| `reel-studio/` | El estilo medido para **reel-studio** (`st_caso-cliente-violeta`) y su importador |
| `referencia/` | Mediciones del reel original: tokens de diseño, análisis, transcripción y fotogramas |
| `docs/` | La guía, paso a paso |

## Empezar

```bash
git clone https://github.com/Bizzgrowth/estilo-caso-cliente.git
cd estilo-caso-cliente
./instalar.sh          # ffmpeg, Node, Python, Chrome, dependencias y reel-studio (detalle en INSTALAR.md)
./nuevo_reel.sh mi-reel
```

Después, abre Claude Code en esta carpeta y dile, por ejemplo:

> "Editemos el reel `mi-reel` en estilo caso cliente. Las tomas están en `proyectos/mi-reel/tomas/`."

Claude sigue `docs/01-flujo.md`: cortar, transcribir, subtitular, crear las escenas, armar y revisar.

## La guía

1. [Instalar](INSTALAR.md)
2. [Flujo completo de un reel](docs/01-flujo.md): de las tomas en crudo al `final.mp4`
3. [Subtítulos e insignias](docs/02-subtitulos.md)
4. [Escenas de gráficos](docs/03-escenas.md)
5. [Revisión y reglas contra el desborde](docs/04-revision.md)
6. [reel-studio: cortes, cámara, transiciones, recorte de persona, música y máster](docs/05-reel-studio.md)
7. [El estilo: medidas, paleta y qué se mejoró del original](docs/estilo.md)

## Herramientas relacionadas (de Bizzgrowth)

- **[reel-studio](https://github.com/Bizzgrowth/reel-studio):** editor con IA. Aquí se usa para cortar las tomas, punch-ins, transiciones, recorte de persona, música y máster. `instalar.sh` lo descarga junto a este repo.
- **[juez-reels](https://github.com/Bizzgrowth/juez-reels):** critica un reel ya terminado (gancho, ritmo, llamada a la acción) antes de publicarlo.
