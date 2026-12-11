---
name: reel-caso-cliente
description: (Bizzcut) Edita un reel vertical de caso de cliente con el estilo caso-cliente (violeta) a partir de tomas en crudo (corte, transcripción, subtítulos de 3 niveles con insignias, escenas de gráficos con el caso concreto, armado y revisión con fotos). Úsala cuando pidan editar, subtitular, armar o mejorar un reel "estilo caso cliente", "como el de Fede" o "estilo violeta".
---

# Editar un reel de caso de cliente

Sigue `docs/01-flujo.md` en orden. Lo esencial:

1. **Prepara.**
   - `./nuevo_reel.sh <nombre>` si no existe la carpeta.
   - Confirma que `proyectos/<r>/tomas/` tiene **tomas en crudo**, sin subtítulos quemados. Si solo hay un video editado, detente y pide las tomas.
2. **Corta.**
   - Con muchas tomas, primero `inventario.py` sobre la carpeta del material. Arma el mapa del material (qué frase va, qué versión de las repetidas) y muéstraselo a Dayanne. Después corta por frases (`"frases": [...]`).
   - Con poco material, usa `montaje.json` → `armar.py --solo-corte`.
   - Con mucho, usa reel-studio (`docs/05-reel-studio.md`) y exporta sin subtítulos.
   - Anota la duración exacta que imprime.
3. **Transcribe el corte** con `transcribir.py`. Si dice `⚠`, revisa esas uniones antes de seguir. Corrige nombres y términos en `palabras.json` y en el borrador.
4. **Guion visual.** Una tabla de tramos con qué se dice y qué se ve: cámara, B-roll o escena.
   - Va escena cuando se explica **cómo funciona** algo; se muestra el caso concreto.
   - Pregunta a Dayanne los datos reales que falten: nombres, mensajes, horas, cifras.
   - Muéstrale la tabla antes de construir.
5. **Subtítulos** en `capa_subs.html`.
   - Bloques de 1 a 4 palabras, con la clave = sustantivo o verbo con más peso.
   - El invitado, con `invitado: true`.
   - Insignias cuando se nombra un objeto o lugar.
   - Saca los bloques de los tramos con escena.
   - Pon `data-duration` igual al corte.
   - Revisa con `--fotos` y renderiza con `--alfa`.
6. **Escenas.** Parte de `proyectos/fede/escena_*.html` o de `_plantilla/escena_plantilla.html`. Cumple las reglas de `docs/03-escenas.md`:
   - sin `tl.call` ni `onUpdate`;
   - sin desbordes;
   - nunca más de 2,5 s sin cambio;
   - una franja de subtítulos.

   Revisa con `--fotos` en cada cambio y en el último fotograma, y después renderiza.
7. **Arma.** Completa `encima`, `destellos` y `capa` en `montaje.json`, y corre `armar.py --rapido`.
8. **Revisa.**
   - `revisar.py` (hoja), `--uniones` en cada corte y escena, y `--en … --grande` donde haya texto chico.
   - Corrige y repite.
   - Al final, `armar.py` sin `--rapido`.
9. **Entrega.** Da la ruta completa de `salida/final.mp4` y di qué revisaste y qué quedó pendiente.
