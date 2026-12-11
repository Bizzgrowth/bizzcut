# Flujo completo: de las tomas en crudo al reel terminado

Los comandos se corren desde la raíz del repo. Los de Python, con el entorno activado (`source .venv/bin/activate`).

```
tomas en crudo ──► 1. corte ──► 2. transcripción ──► 3. guion visual
                                                      │
                       ┌──────────────────────────────┤
                       ▼                              ▼
              4. capa de subtítulos          5. escenas de gráficos
                       └──────────────┬───────────────┘
                                      ▼
                              6. armado ──► 7. revisión ──► final.mp4
```

> **Regla de oro:** solo se trabaja con **tomas en crudo**, sin subtítulos ni gráficos quemados. Un video ya editado trae sus propios textos: los nuestros quedarían encima, duplicados. Y no se tapan ni se borran textos quemados con desenfoques o rellenos, porque siempre se nota.

---

## 0. Crear el reel

```bash
./nuevo_reel.sh clinica-sonrisa
```

Copia las tomas a `proyectos/clinica-sonrisa/tomas/`: los videos del celular tal cual, sin exportar ni recomprimir.

## 1. Corte (las tomas en orden, sin lo que sobra)

Hay dos caminos. Los dos terminan en `salida/corte.mp4`.

**A. Con reel-studio (recomendado cuando hay mucho material).** Sirve para:
- quitar silencios y tomas repetidas;
- punch-ins y transiciones;
- recortar a la persona sobre el fondo violeta;
- música y máster.

Se exporta **sin subtítulos**, porque los subtítulos los pone este kit, y en `montaje.json` queda como una sola toma:

```json
"tomas": [{"archivo": "tomas/corte_reel_studio.mp4", "desde": 0, "hasta": 58.4}]
```

Ver [05-reel-studio.md](05-reel-studio.md).

**B. A mano, en `montaje.json`.** Para encontrar los tiempos, transcribe cada toma:

```bash
python kit/herramientas/transcribir.py proyectos/clinica-sonrisa/tomas/A001.mov proyectos/clinica-sonrisa/tomas/A001_texto
```

Con eso, en `transcripcion.txt` se ve en qué segundo dice cada frase. Después se escriben las tomas en orden:

```json
"tomas": [
  {"archivo": "tomas/A001.mov", "desde": 1.20, "hasta": 5.90},
  {"archivo": "tomas/A003.mov", "desde": 0.40, "hasta": 11.10, "entrada": "destello"},
  {"archivo": "tomas/A003.mov", "desde": 14.00, "hasta": 19.50, "zoom": 1.15}
]
```

- `zoom`: punch-in fijo durante esa toma, de 1.1 a 1.25.
- `"entrada": "destello"`: flash blanco en ese corte.

Al terminar, en cualquiera de los dos caminos:

```bash
python kit/herramientas/armar.py proyectos/clinica-sonrisa/montaje.json --solo-corte
```

Este paso deja `salida/corte.mp4` e imprime la **duración exacta** del reel. Esa duración se usa en el paso 4.

## 2. Transcripción con tiempos por palabra

```bash
python kit/herramientas/transcribir.py proyectos/clinica-sonrisa/salida/corte.mp4 proyectos/clinica-sonrisa
```

Deja tres archivos:
- `palabras.json`: cada palabra con su segundo;
- `transcripcion.txt`: frases con tiempos;
- `bloques_borrador.js`: los subtítulos ya agrupados.

Corrige lo que Whisper entienda mal, sobre todo nombres y términos ("ontólogo" → "odontólogo").

**Siempre se transcribe el corte, no las tomas.** Los tiempos de los subtítulos son los del reel final.

## 3. Guion visual: qué se ve en cada tramo

Antes de dibujar nada, se escribe una tabla con lo que se ve en cada tramo, mirando la transcripción. Ejemplo (el de Fede):

| Tramo | Qué se dice | Qué se ve |
|---|---|---|
| 0–4,8 | gancho | cámara + subtítulos + insignias (🦷, Colombia) |
| 4,8–24 | el problema | cámara y B-roll + subtítulos |
| 24–37,1 | "todo en un solo lugar… agente omnicanal" | **escena:** bandeja + agente |
| 43,4–54 | "un agente de voz lo llamará" | **escena:** llamada con transcripción en vivo |
| 67,2–76 | "deja de perder pacientes… de principio a fin" | **escena:** sin vs. con agente + recorrido |

- **Escena de gráficos:** cuando se explica **cómo funciona** algo, se **muestra el caso concreto**, con nombres, mensajes y horas reales del cliente. Nunca íconos genéricos ni datos inventados: si faltan, se le preguntan a Dayanne.
- **Cámara:** cuando habla una persona y su cara importa.
- **B-roll:** cuando se nombra algo que se puede filmar (el celular, el dashboard).

## 4. Capa de subtítulos

`proyectos/<reel>/capa_subs.html`:
1. pon `data-duration` con la duración del paso 1;
2. pega los BLOQUES de `bloques_borrador.js` y corrígelos (ver [02-subtitulos.md](02-subtitulos.md));
3. **saca los bloques de los tramos con escena de gráficos**: las escenas traen sus propios subtítulos, en la franja de arriba.

Revisa con fotos antes de renderizar todo, porque el render completo tarda:

```bash
node kit/herramientas/render.js proyectos/clinica-sonrisa capa_subs.html - --fotos 1,3.2,8 --carpeta proyectos/clinica-sonrisa/salida/fotos
```

Cuando esté bien, el render completo con alfa (unos 7 minutos por minuto de reel):

```bash
node kit/herramientas/render.js proyectos/clinica-sonrisa capa_subs.html proyectos/clinica-sonrisa/salida/capa_subs.mov --alfa
```

## 5. Escenas de gráficos

Cada escena es un HTML en `proyectos/<reel>/escena_<nombre>.html`. Se parte de:
- `escena_plantilla.html`;
- o de una escena de `proyectos/fede/`, si el caso se parece: bandeja, llamada o recorrido.

Ver [03-escenas.md](03-escenas.md).

```bash
node kit/herramientas/render.js proyectos/clinica-sonrisa escena_bandeja.html - --fotos 1,4,7,10 --carpeta proyectos/clinica-sonrisa/salida/fotos
node kit/herramientas/render.js proyectos/clinica-sonrisa escena_bandeja.html proyectos/clinica-sonrisa/salida/escena_bandeja.mp4
```

## 6. Armado

En `montaje.json` se agrega lo que va **encima** de la imagen. La voz sigue debajo.

```json
"encima": [
  {"video": "tomas/broll_celular.mov", "inicio": 16.0, "desde": 2.0, "dur": 8.0},
  {"video": "salida/escena_bandeja.mp4", "inicio": 24.0}
],
"destellos": [54.0],
"capa": "salida/capa_subs.mov",
"musica": {"archivo": "tomas/musica.mp3", "db": -24}
```

- `inicio`: segundo **del reel** donde empieza.
- `desde` y `dur`: qué parte del clip se usa.
- La música es opcional: se baja sola cuando hay voz.

```bash
python kit/herramientas/armar.py proyectos/clinica-sonrisa/montaje.json --rapido   # para revisar
python kit/herramientas/armar.py proyectos/clinica-sonrisa/montaje.json            # final
```

El resultado queda en `salida/final.mp4`:
- H.264 1080×1920 a 30 fps;
- audio a −14 LUFS, sin pasar de −1,5 dBTP.

## 7. Revisión

Ver [04-revision.md](04-revision.md). En corto:

```bash
python kit/herramientas/revisar.py proyectos/clinica-sonrisa/salida/final.mp4                 # hoja cada 2 s
python kit/herramientas/revisar.py proyectos/clinica-sonrisa/salida/final.mp4 --uniones 24,37.1  # cada corte, cuadro por cuadro
```

Se corrige y se vuelve a armar. Para terminar, conviene pasar el reel por [juez-reels](https://github.com/Bizzgrowth/juez-reels) antes de publicarlo.
