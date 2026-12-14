# AI Challenge de 30 días

Repo privado `Bizzgrowth/ai-challenge`. Sube el kit, las skills y las fuentes de cada día; **no** las entregas (`Dia_NN/`), ni videos, ni corridas crudas (ver `.gitignore`). Dayanne narra y graba **todas** las clases; Jonathan prepara el contenido tras bambalinas y **nunca se menciona** en guiones ni videos.

## Dos entregables por día (no confundirlos)
1. **Guion de narración** (`Dia_NN/Dia_NN_<Titulo>.docx`): lo que Dayanne dice a cámara. Skill `guion-clase`.
2. **Videos de soporte** (`Dia_NN/NN_<escena>.mp4` + `Dia_NN_Promo.png`): ayuda visual en 16:9, una escena por bloque del guion, **sin su diálogo escrito**. Skill `videos-soporte`.

Para preparar un día completo, o varios en paralelo con los agentes `guionista`, `animador` y `revisor-visual`: skill `preparar-dia`.

Cuando el usuario ya recortó las tomas de un día: skill `montaje-soporte` (`kit/montaje/`). Crea la copia `dia_NN_soporte.fcproj` con apoyos sincronizados a lo que Dayanne dijo y la cámara en una esquina.

## Dónde está cada cosa
- `kit/`: componentes reales (macOS, VS Code, Safari, Finder, Claude Code, Clawd), motor de animación, renderizador seguro, herramientas de captura, generador de docx y plantilla de día. Empieza por `kit/README.md`.
- `kit/ejemplos/dia-01/`: fuente completa del Día 1, el estándar aprobado.
- `proyectos/dia-NN-slug/`: el trabajo de cada día (se crea con `kit/herramientas/nuevo_dia.sh`).
- `estudio/`: editor de video web con IA (`estudio/iniciar.sh` → http://127.0.0.1:4800). Se controla con `node estudio/cli.js`; ver `estudio/CLAUDE.md`.
- `Dia_NN/`: **entregas**. Lo que hay aquí pudo habérsele enviado a Dayanne: no se sobrescribe sin preguntar.

## Reglas
- **Borradores primero en la consola**, como texto. No crees documentos ni artifacts que no se hayan pedido; el formato de entrega es .docx local, nunca Claude Docs ni artifacts.
- **Español real**, con los términos técnicos que se dicen en inglés en inglés. Guiones de 6 a 8 minutos, por encima y sin tecnicismos.
- **Videos:**
  - paleta clara (`#f6f3ec` liso, sin puntitos) y nada oscuro por defecto;
  - pantallas de Mac reales a pantalla completa, con cursor, clics y zooms;
  - capturas reales antes que inventos.
- **Equipo (RX 560):**
  - renderiza solo con `kit/herramientas/render.js`, que usa GPU por Vulkan; HyperFrames con GPU cuelga la gráfica;
  - salida H.264 nivel 4.0 con etiquetas de color BT.709 completas; `render.js` lo verifica solo y falla si no cumple;
  - los cuelgues al reproducir vienen de Celluloid (OpenGL de Mesa) en la RX 560, no de los archivos: reproducir con mpv por Vulkan (`~/.config/mpv/mpv.conf`);
  - nunca abras videos en un reproductor para revisarlos.
