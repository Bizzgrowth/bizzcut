---
name: videos-soporte
description: Crea los videos de soporte de una clase del AI Challenge (ayuda visual en 16:9 que se usa en pantalla dividida o completa mientras Dayanne narra) con el kit de componentes reales de macOS/VS Code/Safari/Finder/Claude Code, el motor de animación (cursor, clics, zooms) y el renderizador seguro. Úsala para planear, construir, revisar, renderizar o entregar escenas de video de cualquier día.
---

# Videos de soporte

## Qué son, y qué no

- Son **ayuda visual** que se monta con la grabación de Dayanne: a veces en pantalla dividida y a veces a pantalla completa mientras ella habla.
- **Nunca** llevan su diálogo como texto ("no metas el diálogo así por la cara"). Llevan lo que se **ve**: pantallas reales, pasos, resultados y como mucho palabras clave ("Responde", "Ejecuta", "Construir").
- **Una escena = un bloque del guion = un MP4.** El hook siempre va aparte.
- Tienen que **enganchar**: dinámicos, interactivos y fáciles de seguir. No pueden parecer "hechos con IA".

## Formato fijo

- 1920x1080, 16:9 (**nunca vertical**) y 30 fps.
- **Audio:** se entrega **sin audio** (sin voz ni música). Los efectos de UI sincronizados al fotograma son opcionales: `AUDIO=1 ./render.sh` da una versión `_con_audio` y la pista `_sfx.wav` (ver `sonido.md`). Usa los helpers semánticos del motor (`dialogo`, `lineas`, `enter`, `permiso`, `archivo`…) y cada acción tendrá su sonido sola. La música la pone Dayanne en la edición.
- Duración por escena: lo que pida el bloque. Las conceptuales suelen ir de 7 a 23 s; las que muestran el proyecto real paso a paso pueden durar uno o varios minutos, siempre que se entiendan y se vean reales. Deja 2 a 4 s de calma al final para cortar.
- **Paleta:** fondo `#f6f3ec` liso, **sin puntitos**; tinta `#1e2229`; terracota `#d9653b`; salvia `#3f8f6b`; mostaza `#e2a535`.
  - Nada oscuro por defecto.
  - No uses los rosas, azules ni cian del Excel.
- **Tipografía:** Plus Jakarta Sans en los gráficos. En las apps van fuentes equivalentes a las reales: Inter como SF y DejaVu Mono como Menlo.

## Dos tipos de escena

1. **Apps de Mac a pantalla completa** (`pantalla()`, de 1536x864 lógicos escalada x1.25). Es como una grabación real de pantalla de macOS:
   - barra de menú real de cada app;
   - la app maximizada, nunca ventanitas flotando sobre un fondo;
   - cursor de macOS que se mueve y hace clic, con zooms de cámara a donde está la acción.
2. **Gráficas sobre fondo liso** (`escena(..., grafica=True)`): título, conceptos, analogías, reto, promo. Su personaje es **Clawd**, la mascota pixel de Claude Code sacada del arte real del CLI:
   - piensa con el spinner "✻ Thinking…";
   - trabaja (camina y ordena cosas);
   - celebra (salta);
   - hace de chef con gorro.

## Realismo (lo que más valoraron)

- **Cosas reales antes que inventadas:**
  - capturas reales de webs (`kit/herramientas/capturar_web.sh`);
  - pantallas reales de Claude Code (`capturar_claude.py` y `term_screen()`);
  - salida real de los instaladores;
  - íconos oficiales (codicons y el logo de VS Code).
  - Ver `capturas.md`.
- **El texto de la interfaz va en su idioma real:** VS Code y Claude Code en inglés; macOS, Finder y Safari en español, porque el Mac de Dayanne está en español.
- **Usuario `dayanne`**, Mac "MacBook-Pro", carpeta `~/Documents/ai-challenge`.
- **Los pasos técnicos se muestran completos y en orden lógico**, nada que haya que adivinar. Por ejemplo:
  - descargar en Safari → Mostrar en Finder → arrastrar a Aplicaciones → abrir Aplicaciones → doble clic → aviso de macOS → la app abierta;
  - clic derecho → Reveal in Finder → doble clic en `index.html` → Safari con `file:///…`.
- **Comandos con sus variantes** cuando aplique (macOS, Linux y Windows), pero el entorno que se muestra es **macOS**.

## Qué evitar (fue rechazado)

- Ventanas flotando con sombras sobre un fondo de degradado.
- Chips del tipo "✓ Sesión iniciada", teclas ⌘ dibujadas encima o selección de texto simulada con el mouse.
- Ilustraciones caricaturescas (el pastel dibujado), fondos de puntitos y modo oscuro por defecto.
- Escenas que no siguen el guion, o un hook que no acompaña la narración frase por frase.
- Repetir en pantalla lo que Dayanne está diciendo.

## Cómo se construye (kit)

Lee primero `kit/README.md` (catálogo de componentes) y `animacion.md` (gramática de movimiento con valores probados).

1. **Mapa del día:** cada bloque del guion → una escena (`NN_nombre`) con una línea que diga qué se ve. Muéstraselo a Jonathan antes de construir si el día es nuevo.
2. **Hook primero:** divide la narración del gancho en beats con tiempos (ver el hook del Día 1 en `animacion.md`) y anima un beat por frase.
3. `kit/herramientas/nuevo_dia.sh NN slug "Título"` → `proyectos/dia-NN-slug/`.
4. Por escena: `escenas/NN_nombre.py`, que arma con los componentes y termina en `escribir(nombre, DUR, escena(...))`, y `escenas/NN_nombre.js`, con `Motor.iniciar("escena", M => {...})`. **Mide antes de animar** (`M.medir`) y nunca adivines coordenadas.
5. **Revisa con fotos** (`./fotos.sh NN_nombre 0.5,2,4.5`) y mira `salida/fotos/<escena>/hoja.jpg` con la checklist de `revision.md`. Corrige y repite.
6. `./render.sh` (o `./render.sh NN_nombre`) → `salida/NN_nombre.mp4`. Para la portada: `PORTADA="NN_nombre seg" ./render.sh`.
7. `./entregar.sh` → `Dia_NN/`. **Nunca sobrescribas** lo entregado.

Referencia completa y real: `kit/ejemplos/dia-01/`. Ahí están el hook, la cocina con Clawd chef, la descarga de VS Code, la carpeta y la terminal, el instalador, el login de Claude Code y la demo de la página web.

## Seguridad del equipo (obligatorio)

- **Renderiza solo con `kit/herramientas/render.js`**, que usa Chrome del sistema con GPU por **Vulkan**.
- El render de HyperFrames con GPU (GL-EGL) **cuelga la RX 560** y obliga a reiniciar. Si hace falta HyperFrames: `--no-browser-gpu` o `PRODUCER_BROWSER_GPU_MODE=software`.
- **Salida:** H.264 nivel **4.0** (con 5.0 se cuelga al reproducir). Compruébalo con `ffprobe` → `level=40`.
- **No abras** los videos en un reproductor: revisa con `--fotos` o extrayendo fotogramas con ffmpeg.
- Para comprobar que no hubo errores de GPU: `journalctl -k -b 0 | grep -ciE 'gpu reset|ring gfx timeout|VM fault'` debe dar 0.
