# Bizzcut

**El kit de edición de reels de Bizzgrowth.** Va de las tomas en crudo al reel terminado:
- subtítulos animados;
- escenas de gráficos;
- armado;
- revisión fotograma por fotograma.

Cada look es un **estilo** reutilizable.

Se parte siempre de las **tomas en crudo**. Lo puede manejar una persona, pero está pensado para que **Claude Code** haga casi todo: lee `CLAUDE.md` y sigue la guía.

## Estilos

| Estilo | Para qué | Cómo se ve |
|---|---|---|
| **caso-cliente** (violeta) | Casos de clientes: qué se le hizo, cómo funciona, el resultado | Subtítulos de 3 niveles con la palabra clave en serif violeta; insignias de vidrio; escenas violeta que muestran el caso real (la bandeja que se llena, el agente respondiendo, la llamada, la cita agendada) |

Los estilos nuevos van al lado, en `kit/estilos/<nombre>/`. Ver [Agregar un estilo](#agregar-un-estilo).

### caso-cliente

![Subtítulos: original editado a mano frente a la capa del kit](docs/img/subtitulos.jpg)
*Los subtítulos del kit replican los del reel de referencia, medidos sobre sus fotogramas: tipografías, degradado, tamaños y tiempos. En esta imagen el fondo está desenfocado solo para que se vea únicamente la capa del kit; en el reel va sobre la toma en crudo, nítida.*

![Gráficos: antes y ahora](docs/img/antes_despues.jpg)
*Las escenas de gráficos, rehechas: en vez de íconos genéricos, el caso concreto. Laura escribe por Instagram, el agente le responde y agenda; el agente llama a Camila, que dejó sus datos en el anuncio; y el recorrido completo del paciente.*

![Escenas del ejemplo](docs/img/escenas.jpg)

---

## Qué hay aquí

| Carpeta | Qué es |
|---|---|
| `kit/estilos/<estilo>/` | Los estilos. `caso-cliente/` trae `caso.css` (colores, tipografías, vidrio) y `caso.js` (`CC.subtitulos`, `CC.insignia`, íconos) |
| `kit/herramientas/` | `inventario.py` ordena muchas tomas: qué dice cada una y qué frases se repitieron. `armar.py` corta por frases pegado a la voz y arma el reel. `transcribir.py` da tiempos por palabra y un borrador de subtítulos, y verifica el corte. `render.js` convierte HTML a video. `revisar.py` hace hojas de fotogramas |
| `material/` | Donde se suelta el material en crudo (no va al repo) |
| `kit/fuentes/` | Inter y Tinos (licencias libres, ver `kit/fuentes/LICENCIAS.md`) |
| `proyectos/fede/` | **Ejemplo completo del estilo caso-cliente:** el reel de la Clínica Fede (subtítulos y las 3 escenas de gráficos) |
| `proyectos/_plantilla/` | Lo que se copia al crear un reel nuevo (`./nuevo_reel.sh`) |
| `reel-studio/` | Los estilos medidos para **reel-studio** (`st_caso-cliente-violeta`) y su importador |
| `referencia/` | Mediciones del reel de referencia de caso-cliente: tokens de diseño, análisis, transcripción y fotogramas |
| `docs/` | La guía, paso a paso |

## Empezar

```bash
gh repo clone Bizzgrowth/bizzcut
cd bizzcut
./instalar.sh          # ffmpeg, Node, Python, Chrome, dependencias y reel-studio (detalle en INSTALAR.md)
./nuevo_reel.sh mi-reel
```

Después, abre Claude Code en esta carpeta y dile, por ejemplo:

> "Editemos el reel `mi-reel` con el estilo caso-cliente. Las tomas están en `proyectos/mi-reel/tomas/`."

Claude sigue `docs/01-flujo.md`: inventariar el material, cortar, transcribir, subtitular, crear las escenas, armar y revisar.

## La guía

1. [Instalar](INSTALAR.md)
2. [Flujo completo de un reel](docs/01-flujo.md): de las tomas en crudo al `final.mp4`
3. [Subtítulos e insignias](docs/02-subtitulos.md)
4. [Escenas de gráficos](docs/03-escenas.md)
5. [Revisión y reglas contra el desborde](docs/04-revision.md)
6. [reel-studio: cortes, cámara, transiciones, recorte de persona, música y máster](docs/05-reel-studio.md)
7. [Estilo caso-cliente: medidas, paleta y qué se mejoró del original](docs/estilos/caso-cliente.md)

## Agregar un estilo

Un estilo nuevo, por ejemplo para tutoriales, entrevistas o lanzamientos, se arma igual que caso-cliente:

1. **Referencia.** Un reel ya editado que guste. Se mide con reel-studio (`measure_style`) y con fotogramas a resolución completa: tipografías, colores, tamaños, ritmo.
2. **`kit/estilos/<nombre>/`.** Un `.css` con los tokens y un `.js` con sus componentes (subtítulos, insignias, lo que tenga de propio), calibrados lado a lado contra la referencia.
3. **`docs/estilos/<nombre>.md`.** La ficha: medidas, paleta, reglas y qué se mejora del original.
4. **Ejemplo** en `proyectos/<ejemplo>/`, y el estilo de reel-studio exportado en `reel-studio/`.

El flujo (`docs/01-flujo.md`) y las herramientas (`armar.py`, `render.js`, `transcribir.py`, `revisar.py`) son los mismos para todos los estilos.

## Herramientas relacionadas (de Bizzgrowth)

- **[reel-studio](https://github.com/Bizzgrowth/reel-studio):** editor con IA. Aquí se usa para cortar las tomas, punch-ins, transiciones, recorte de persona, música y máster. `instalar.sh` lo descarga junto a este repo.
- **[juez-reels](https://github.com/Bizzgrowth/juez-reels):** critica un reel ya terminado (gancho, ritmo, llamada a la acción) antes de publicarlo.
