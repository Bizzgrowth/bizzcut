# reel-studio + este kit

**[reel-studio](https://github.com/Bizzgrowth/reel-studio)** (repo privado de Bizzgrowth) es el editor con IA del equipo. Tiene casi todo lo que un reel necesita **además** de los subtítulos y gráficos de este kit. Se usa para el paso 1 del flujo, el corte. El resto lo hace este kit.

| Lo hace reel-studio | Lo hace este kit |
|---|---|
| Analizar las tomas: frases, silencios, tomas repetidas, dónde está la cara | Subtítulos de 3 niveles e insignias (`capa_subs.html`) |
| Cortar: `cut_silences`, `cut_phrase`, `keep_only`, `close_gaps` | Escenas de gráficos violeta (`escena_*.html`) |
| Cámara: punch-in, zoom, encuadre para 9:16 (`set_framing`, `set_keyframes`) | Armado final y revisión (`armar.py`, `revisar.py`) |
| Transiciones: flash, zoom, light-leak | |
| **Recorte de la persona** (matting) para ponerla sobre el violeta, como Dayanne en el 41 s del reel de Fede | |
| Música con su biblioteca, efectos de sonido y máster | |
| Medir y aplicar estilos (`measure_style`, `apply_style`) | |

## Instalar y conectar

`./instalar.sh` ya lo clona en `../reel-studio`, lo instala e importa el estilo. A mano sería así:

```bash
gh repo clone Bizzgrowth/reel-studio ../reel-studio
cd ../reel-studio && python3 setup_env.py          # entorno, modelos, música, editor (tarda la primera vez)
cd ../estilo-caso-cliente && ./reel-studio/importar_estilo.sh
```

Para usarlo, se deja el servidor corriendo y se conecta Claude Code por MCP:

```bash
cd ../reel-studio/server && pnpm start                                    # editor en http://127.0.0.1:5178
claude mcp add --transport http reel-studio http://127.0.0.1:5178/mcp    # una sola vez
```

reel-studio trae su propia guía para Claude:
- la skill `reel-edit`, en `../reel-studio/.claude/skills/`;
- `docs/AI.md`, con todas las herramientas.

Antes de editar con él, Claude llama a `get_guide`.

## El estilo `st_caso-cliente-violeta`

Es el reel de Fede, **medido**:
- ritmo: 7,4 cortes por minuto y 191 palabras por minuto;
- transiciones: 40 % flash, 40 % corte y 20 % zoom;
- punch-ins: unos 1,5 por minuto, al empezar una frase;
- paleta y sonido;
- 11 reglas escritas.

Con `apply_style` se aplica a un proyecto de reel-studio:
- `mode: "suggest"` muestra lo que haría sin tocar nada;
- `mode: "apply"` lo aplica en un solo paso que se puede deshacer.

**Importante:** al aplicarlo, **se dejan afuera los subtítulos** (`parts` sin captions) y se exporta sin subtítulos. Los subtítulos de este kit van encima en el armado. Si reel-studio también los pusiera, saldrían duplicados.

## El paso de uno al otro

1. En reel-studio:
   - abrir las tomas (`open_project`);
   - cortar, encuadrar, transiciones y recorte de persona;
   - `apply_style` sin captions;
   - música y máster si se quieren.
2. Exportar **sin subtítulos**, preset `reels-1080` (`list_export_presets` muestra los disponibles).
3. Copiar el export a `proyectos/<reel>/tomas/corte_reel_studio.mp4`.
4. En `montaje.json`, una sola toma con ese archivo (ver [01-flujo.md](01-flujo.md), paso 1A).
5. Si reel-studio ya masterizó el audio, no pasa nada: `armar.py` normaliza a −14 LUFS igual.
6. Si la música se puso en reel-studio, **no** se agrega `"musica"` en `montaje.json`.
7. Seguir con el paso 2 del flujo: transcribir el corte.
