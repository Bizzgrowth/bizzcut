# Análisis de edición: "Pieza 2" (bruto) frente al video editado de WhatsApp

Carpeta de trabajo: `/home/dikay/Documentos/bizzcut/challenge/referencias/edicion-pieza-2/`.
Todo se hizo con ffmpeg/ffprobe y Python por CPU (sin aceleración por hardware). Los fotogramas HDR del bruto se convirtieron con zscale + tonemap (hable).

Convenciones:
- **[medido]**: sale de un cálculo reproducible (los scripts están en `scripts/`).
- **[estimado]**: es un juicio visual o una inferencia.
- Tiempos en segundos del archivo. Fotogramas del editado a 29,97 fps; el fotograma 0 está en 0,000 s.

---

## 0. Hallazgo principal: el editado NO sale de este bruto

**[medido]** El video editado no es una edición de `Pieza 2 .mov`. Son dos piezas distintas, aunque de la misma producción:

| | EDITADO (WhatsApp, 47,85 s) | BRUTO (Pieza 2, 38,78 s) |
|---|---|---|
| Guion | Anuncio de **BidFlow**: "Most contractors think more estimating capacity means hiring another estimator…" | Consejo de obra: "The mistake that costs a construction project the most money isn't one big thing…" |
| Persona | Pelo negro liso, camiseta blanca, casco; oficina de ladrillo | Pelo castaño con mechas, chaleco amarillo, camiseta de rayas; obra |
| Palabras | 139, a 189 palabras/min | 86, a 139 palabras/min |

Evidencia:
1. **Transcripción.** No hay ni una frase en común.
2. **Audio.** Correlé el log-mel de cada ventana de 1 s del editado contra todo el bruto. Mediana 0,35 y máximo 0,56. El control positivo (el propio bruto filtrado, saturado y con ruido) da una mediana de 0,90. Un tramo compartido daría alrededor de 0,9, así que no hay audio compartido.
3. **Imagen.** La similitud máxima de miniaturas es 0,75 y es un falso positivo: la banda blanca de la demo se parece por estructura a la pantalla CAD. A simple vista no hay ningún fotograma del bruto en el editado.
4. **Personas.** Son dos presentadoras distintas (ver `contact/compare_persona.jpg`).
5. **Relación entre las dos.** Sí comparten rodaje. El B-roll del editado entre 34,2 y 37,0 s (mujer con chaleco hojeando planos, techo de vigas con bombillas, pared morada, montantes metálicos) está grabado en la misma obra que el bruto. **[estimado]** Es la misma campaña o cliente, y el editado es otra pieza de la sesión (¿"Pieza 1"?).

**Por qué el editado "dura más que el bruto":** no añade material al bruto; es otro video. Su metraje propio es este: A-roll de otra presentadora, B-roll, motion design de interfaz, una demo en horizontal, tarjetas animadas, música y efectos.

**Consecuencia para el encargo:**
- La parte 3 (alineación bruto→editado como verdad de referencia) no se puede hacer.
- Lo que sí se hizo:
  - el editado se analizó completo como **referencia de estilo**;
  - el bruto se analizó completo;
  - las reglas de ritmo se midieron **dentro del editado** (márgenes alrededor de los cortes, huecos entre palabras, frecuencia de zooms y textos);
  - esas reglas se aplicaron al bruto como **propuesta** marcada como tal (`alineacion.json → propuesta_por_reglas`).
- Si existe el bruto real del anuncio de BidFlow, conviene repetir la parte 3 con él. Los scripts están listos.

---

## 1. EDITADO: análisis completo

Ficha técnica:
- Video: H.264, 576×1024, 29,97 fps, 1434 fotogramas, BT.709 SDR.
- Audio: AAC estéreo, 44,1 kHz, con corte de agudos a ≈12 kHz (recompresión).
- Hojas de contacto: `contact/ed_1fps.jpg`, `contact/ed_step3_0..4.jpg` (un fotograma de cada 3, con número y ms) y tiras fotograma a fotograma en `contact/ed_strip_*.jpg`.

### 1.1 Lista de planos [medido: diferencia entre fotogramas + revisión visual]

| # | Fotogramas | Tiempo (s) | Dur. | Tipo | Contenido | Entra con |
|---|---|---|---|---|---|---|
| 1 | 0–61 | 0,000–2,069 | 2,07 | A-roll | Presentadora inclinándose sobre una mesa con planos; empuje rápido hacia ella | inicio |
| 2 | 62–109 | 2,069–3,670 | 1,60 | B-roll | Cenital: manos, portátil, planos y marcador | corte seco |
| 3 | 112–160 | 3,737–5,372 | 1,64 | B-roll | Mujer de espaldas ante un portátil ("hiring another estimator") | flash 2 f |
| 4 | 163–191 | 5,439–6,406 | 0,97 | A-roll | Presentadora de pie: "and it doesn't" | flash 2 f |
| 5 | 196–261 | 6,540–8,742 | 2,20 | A-roll | Sentada tras los planos: "Here's what's actually slowing your team down" | flash **4 f** |
| 6 | 264–458 | 8,809–15,315 | 6,51 | UI | Motion design de interfaz: bandeja, adjuntos, descarga, carpetas, app; cursor animado | flash 2 f |
| 7 | 461–542 | 15,382–18,118 | 2,74 | B-roll | Mujer de espaldas ante el portátil (otro tramo) | flash 2 f |
| 8 | 545–608 | 18,185–20,320 | 2,14 | B-roll | Presentadora usando el ratón; tarjeta-logo BidFlow en 19,69 | flash 2 f |
| 9 | 611–752 | 20,387–25,125 | 4,74 | Demo | Vídeo horizontal de la app en una banda central sobre fondo oscuro desenfocado | flash 2 f |
| 10 | 755–963 | 25,192–32,165 | 6,97 | Gráfico | Tarjetas blancas (Your Inbox → BidFlow → Estimator) sobre fondo oscuro; cambios internos en 27,26 y 29,96 | flash 2 f |
| 11 | 966–1024 | 32,232–34,201 | 1,97 | A-roll | Sentada: "Your estimator stays in control" | flash 2 f |
| 12 | 1025–1072 | 34,201–35,802 | 1,60 | B-roll | Mujer con chaleco hojeando planos (misma obra que el bruto) | corte seco |
| 13 | 1073–1108 | 35,802–37,004 | 1,20 | B-roll | La misma escena, más abierta | corte seco |
| 14 | 1111–1160 | 37,070–38,739 | 1,67 | A-roll | Primer plano con bolígrafo: "Apply below to book a demo" + flecha | flash 2 f |
| 15 | 1161–1375 | 38,739–45,913 | 7,17 | A-roll | Plano medio, CTA final: "Every system… Secure your spot here below" | **jump cut** |
| — | 1376–1433 | 45,913–47,848 | 1,94 | Negro | Corte a negro; el audio sigue hasta 47,65 | corte seco |

Ritmo [medido]:
- 15 planos de 3,0 s de media y 2,07 s de mediana.
- 15 cortes en 45,9 s, es decir, 19,6 cortes por minuto.
- Si se cuentan los cambios internos de los gráficos (6 en la UI y 2 en las tarjetas), la imagen cambia cada ≈1,9 s.
- Reparto del tiempo: A-roll 35 %, B-roll 24 %, gráficos/UI/demo 40 %.

### 1.2 Transiciones [medido fotograma a fotograma]

- **Flash blanco: 10 veces.** Fotogramas en 3,670 / 5,372 / 6,406 / 8,742 / 15,315 / 18,118 / 20,320 / 25,125 / 32,165 / 37,004.
  - Son 2 fotogramas de blanco puro (#FFFFFF, luma 254) que sustituyen la imagen. En 6,406 son 4 fotogramas.
  - No hay fundido: corte seco a blanco y corte seco al plano siguiente.
  - El plano que entra **siempre arranca con zoom de asentamiento** (ver 1.3).
  - Es la transición estándar entre bloques de idea.
- **Corte seco: 4 veces.**
  - 2,069: del A-roll al primer B-roll.
  - 34,201 y 35,802: B-roll con B-roll en continuidad.
  - 38,739: **jump cut** entre dos tomas de la presentadora, de primer plano a plano medio.
- **Corte a negro** en 45,913, sin fundido. El negro dura 1,94 s.
- **Transiciones dentro de los gráficos.** Son parte del motion design, no del montaje:
  - en las tarjetas, 27,26 y 29,96 (≈3 f de desenfoque y escala);
  - en la UI, paneles que deslizan con desenfoque de movimiento en 9,74 / 10,21 / 10,44 / 12,28 / 13,25 / 14,11.
- **No hay** barridos, whips, glitch ni fundidos cruzados.

### 1.3 Reencuadres y zooms [medido: ORB + RANSAC en cada plano, `ed_zoomtrack.json`]

Patrones:

1. **Zoom de asentamiento tras cada flash.**
   - El plano entrante empieza escalado entre el 104 y el 108 % y baja al 100 % con una curva ease-out.
   - Tarda entre 9 y 20 fotogramas (0,3–0,6 s).
   - Aparece en los planos 3, 4, 7, 8, 9, 10 y 11.
   - En el plano 14 ("Apply below") es más fuerte: de 122 a 100 %, con el 70 % del recorrido en los primeros 9 fotogramas.
2. **Zoom out de énfasis.**
   - En "slowing" (7,54–7,94 s) el encuadre pasa de 133 a 100 % en ≈12 f, con curva ease-in-out.
   - Mini pulsos de zoom out (del −3 al −8 % en 2–9 f) justo cuando entra una palabra clave: "Estimating" (2,64), "workflow" (40,74) y "your spot" (43,94).
3. **Ken Burns lento.**
   - En el CTA (plano 15) el encuadre se acerca de forma casi lineal: +8 % en 1,7 s, se reinicia con cada pulso y vuelve a acercarse (+5 % y +2 %).
   - En el plano 12 se abre un 9 % en 1,3 s.
4. **Apertura (gancho).**
   - Empuje de 1,00 a 1,46 en 0,6 s con desenfoque de movimiento, y otro de 1,36 a 1,62 hacia "Most contractors".
   - **[estimado]** Puede ser movimiento real de cámara (ella se inclina hacia el objetivo) más un zoom digital; no se distingue con certeza.

Ritmo de los zooms: hay algún movimiento de escala activo casi siempre. Arranques bruscos cada 2–4 s (en cada flash), más 4 énfasis puntuales.

### 1.4 Textos y subtítulos

**Sistema** (detalle en `editado_planos.json → estilo_texto` y `textos_palabra_clave`):
- **Cobertura total.** Todo lo que se dice aparece en pantalla, palabra por palabra, en grupos de 1 a 4 palabras que se reemplazan enteros.
- **Dos niveles:**
  1. **Palabra clave.**
     - Amarilla con degradado vertical: de **#FED174** arriba a **#EFB31B / #F8AF11** abajo [medido].
     - Sans geométrica extra-negrita con tracking ligeramente negativo.
     - Sombra paralela negra suave (≈50–60 %, desplazamiento de 2–3 px y desenfoque de 6–8 px), sin contorno.
     - Altura de x ≈ 36 px de 1024 (3,5 % del alto); el ancho llega al 75–80 % del cuadro [medido].
  2. **Palabras de apoyo.**
     - Blancas (#FFFFFF), de peso Medium o SemiBold y del 45–50 % del tamaño de la clave.
     - Van apiladas encima o debajo de la clave, a la izquierda o a la derecha ("Most / **contractors**", "**Estimating** · more / capacity means", "Secure / **your spot** / here below").
- **Fuente [estimado].** Familia tipo Gilroy ExtraBold/Heavy o Futura PT Heavy: "a" de un piso, "o" circular. Alternativa libre: Montserrat ExtraBold. No es verificable.
- **Posición [medido]:**
  - En los planos de la presentadora, el bloque va centrado entre el 55 y el 70 % del alto, debajo de la cara (≈705/1024 en "contractors", ≈650 en "your spot").
  - En la UI y las tarjetas va un subtítulo pequeño al 88–90 % del alto: negro sobre la UI clara y blanco sobre el fondo oscuro.
  - Siempre deja libre ≈10 % abajo (zona segura de redes).
- **Placas:**
  - sobre el B-roll cargado (2,07–3,67), una píldora negra redondeada al ~60 % con el fondo desenfocado;
  - sobre la demo oscura (20,4–25,1), una placa negra con resplandor naranja debajo.
- **Animación:**
  - Entrada tipo pop con desenfoque: la palabra aparece en 1–2 f con un blur que se resuelve y una ligera escala (se ve en "Every system" 38,74, "only take" 41,44 y "Estimating" 2,57).
  - Salida por corte, al entrar el grupo siguiente o en el corte de plano. Excepción: "down" cae unos píxeles y se desvanece en 8,7.
- **Sincronía [medido]** con 23 palabras clave detectadas por sus píxeles amarillos:
  - Desfase entre la aparición del texto y el inicio de la palabra en el audio: **mediana −77 ms** (p25 −148, p75 +53), es decir, entre 0 y 3 fotogramas **antes** de oírla.
  - Hay un sesgo: la alineación CTC tiende a dar inicios tardíos, así que el desfase real está más cerca de 0 a −2 f.
  - Duración en pantalla de cada palabra clave: mediana **0,70 s** (de 0,43 a 2,2 s).
  - **Hay una palabra clave cada ≈2,0 s** fuera de los tramos de UI y tarjetas, donde solo se ponen subtítulos pequeños.
- Palabras clave elegidas [medido]:
  - contractors, Estimating, Estimator, doesn't, slowing, down, Instead, slow hire, process, we install, AI estimated, your inbox, your team, works, estimator, control, coming, Apply below, Every system, workflow, only take, 5 clients, your spot.
  - Criterio [estimado]: el sustantivo o verbo con más carga de cada grupo, con preferencia por la negación ("doesn't"), el problema ("slowing", "slow hire"), el producto ("we install", "AI estimated") y el CTA ("Apply below", "your spot").

### 1.5 Gráficos, B-roll y referencias

- **Tarjeta-logo BidFlow** (19,69–20,32): tarjeta blanca redondeada con el icono de un edificio azul y la marca. Entra con un pop al decir "BidFlow".
- **Flechas amarillas animadas** hacia abajo, con rebote vertical, bajo los CTA: 37,07–38,74 y 43,74–45,91.
- **Motion design de UI** (8,81–15,32): pantallas de producto recreadas (no son capturas de un sistema real), con fondo gris azulado claro y cursor animado. Siguen la narración: bandeja ("someone has to dig through the bid email") → adjuntos → "Downloading attachments…" ("download the plans") → carpetas Architectural/Structural/Mechanical/Electrical ("sort the sections") → app BidFlow con estados ("flag what's missing").
- **Demo en horizontal** (20,39–25,13): vídeo de la app (plano de planta con contador de partidas de 0 a 101) dentro de una banda central; detrás, el mismo vídeo ampliado, desenfocado y oscurecido. Es la técnica clásica para meter material 16:9 en un 9:16.
- **Tarjetas animadas** (25,19–32,17): "Your Inbox · Bid emails & attachments" → "BidFlow · Plans organized / Document's checked / Missing items flagged / Ready for estimating" (los checks se van marcando) → "Estimator · Focus on what matters", sobre un fondo de manos en blanco y negro desenfocado.
- **B-roll de apoyo literal.** Cada plano ilustra la frase que suena: "hiring another estimator" → una estimadora trabajando; "we install and customize" → manos con el ratón; "get through more of the bids" → planos hojeados.
- **No hay** pantalla dividida, picture-in-picture, emojis ni stickers aparte del logo y las flechas.
- **Referencias externas [estimado]:** la UI, la demo y las tarjetas son material de marca del producto (creado en After Effects o Figma, o grabación de la app). No hay recortes de otras webs ni de otros vídeos.

### 1.6 Color [medido en fotogramas; comparación con el bruto como referencia de look]

| | Luma media | p1 / p99 | Saturación media | R−B (cálido +) |
|---|---|---|---|---|
| Editado, presentadora (planos 5 y 15) | 135–142 | 24–27 / 216–237 | 55–66 | +9/+10 |
| Editado, B-roll | 84–106 | 6–9 / 176–248 | 57–73 | +7/+15 |
| Bruto (HLG → SDR con hable) | 129–140 | 4–11 / 238–242 | 85–100 | +30/+48 |

- El editado tiene un look SDR contenido:
  - saturación moderada;
  - balance neutro o algo frío;
  - negros apenas levantados;
  - altas sin quemar.
- El bruto pasado a SDR queda mucho más cálido y saturado. Si se convierte sin tonemap (solo a yuv420p) queda lavado.
- Ver `contact/color_bruto_vs_editado.jpg`, con cuatro paneles: sin tonemap, hable, mobius y editado.
- Para el motor: tonemap (hable o mobius) → −30 % de saturación → enfriar el balance (≈ −35 en R−B, en escala 0–255) → curva suave con el negro en ≈20.

### 1.7 Audio

**Transcripción por palabra:** `editado_palabras.json`. El texto se corrigió a mano (detalle en el JSON) y los tiempos salen de una alineación forzada CTC con wav2vec2, con precisión de ±40 ms.

**Loudness [medido con ebur128 y pyloudnorm]:**

| | Integrado | True peak | LRA |
|---|---|---|---|
| Editado | **−15,0 LUFS** | **+0,9 dBTP** (picos por encima de 0, probablemente del limitador más la recompresión de WhatsApp) | 4,0 LU |
| Bruto | −27,4 LUFS | −8,0 dBTP | 8,8 LU |

**Separación de fuentes** (Demucs htdemucs por CPU):
- Voz: −15,5 LUFS.
- Resto (música y efectos, con algo de voz filtrada): −25,1 LUFS.

**Música [medido, confianza media-alta]:**
- Cama rítmica de **109 BPM** (periodo de 0,5504 s): kick o 808 grave con caída de tono y un patrón de hi-hat y caja.
- 50 inicios de golpe caen en la rejilla, con pulso claro entre ≈4,9 y ≈34 s. Al principio y en el CTA final es menos percusiva (más tonal).
- Nivel: unos 10 LU por debajo de la voz (12–15 LU si se descuenta la voz filtrada en el stem).
- **Sin ducking apreciable:** el nivel del stem "other" es el mismo con voz (mediana −49 dB) que en los huecos (−48 dB).
- Final: una cola grave sostenida de ≈42–50 Hz a −31 dBFS durante el negro, cortada en seco en 47,65.
- Sincronía con los cortes: **parcial**.
  - 18,118 y 20,320 caen a menos de 10 ms de un pulso, y 8,742 a −28 ms.
  - 29,963 y 32,165 caen exactamente en el contratiempo.
  - Los demás no están en la rejilla: **los cortes los manda la voz**.

**Efectos de sonido** (confianza media; espectrogramas en `contact/ed_spec_eventos.png`, `ed_spec_sin_voz.png` y `ed_spec_transiciones.png`):

| t (s) | Sonido | Evento visual | Desfase |
|---|---|---|---|
| 0,0–0,7 | Ruido o whoosh de apertura (o papel de los planos) | Empuje de apertura | 0 |
| 5,37 · 6,41 · 8,74 · 18,12 · 32,17 · 37,00 | Transitorio corto de banda ancha (hit o clic) | Flash blanco | 0 a −20 ms (el pico cae justo en el corte en 7 de 10 flashes) |
| 8,0→8,74 | Riser tonal ascendente (~800→1000 Hz) | Termina en el flash de 8,742 | acaba en el corte |
| 10,15 | Blip de ~500 Hz | Clic del cursor en la UI | ≈ −60 ms |
| 12,25 | Pop de 500–650 Hz (~300 ms) | Entra el panel "Downloading attachments" | ≈ −30 ms |
| 14,05 | Ding doble de 2,1 y 2,4 kHz | Entra la app BidFlow | ≈ −60 ms |
| 14,4→15,2 | Barrido descendente de 800→100 Hz | Lleva al flash de 15,315 | acaba ~100 ms antes |
| 19,75 | Pop de ~500 Hz | Tarjeta-logo BidFlow | ≈ +60 ms |
| 25,15 | Pop de 500–650 Hz | Tarjeta "Your Inbox" | ≈ −40 ms |
| 27,3 | Chime armónico de 1,2–2,4 kHz | Cambio a la tarjeta BidFlow | ≈ +40 ms |
| 29,6 · 31,3 | Ticks agudos (~2 kHz) | Checks de las tarjetas | — |

Regla [estimado]: un pop tonal corto por cada gráfico que entra y un golpe bajo en los flashes. **No hay** sonido de pop en cada palabra clave del subtítulo.

**Limpieza [medido]:**
- Huecos entre palabras: mediana **80 ms**, p90 220 ms, máximo **520 ms**. Solo 7 huecos superan 300 ms, y todos están en fin de frase.
- Respiraciones casi eliminadas: en los huecos la voz baja a −45/−68 dBFS.
- **No hay** filtro paso-alto: queda ruido grave de 40–60 Hz de los clips.
- Velocidad de habla de **189 palabras/min**. **[No determinable]** Si se aceleró la voz (por ejemplo a 1,1×) no se puede saber sin su bruto; el tono suena natural.

### 1.8 Gancho

- 0–2,07 s: la presentadora se lanza hacia cámara con empuje y desenfoque de movimiento, y suelta una creencia del público que luego niega ("Most contractors think… hiring another estimator — and it doesn't").
- Primer texto a 1,20 s, primera palabra clave a 1,37 s, primer B-roll a 2,07 s y primer flash a 3,67 s.
- La primera palabra se dice a **1,16 s**: el editor deja >1 s de acción visual antes de hablar, en lugar de recortar al ras.

---

## 2. BRUTO: análisis completo

Ficha técnica:
- Video: HEVC Main10, 1080×1920, HLG/BT.2020, 30 fps.
- Audio: −27,4 LUFS.
- Hojas: `contact/br_1fps.jpg`, `contact/br_step3_0..3.jpg` y tiras en las uniones (`contact/br_corte*_*.jpg`, `br_final_*.jpg`).
- Transcripción: `bruto_palabras.json`. Energía cada 50 ms (completa y banda de voz): `bruto_energia_50ms.json`.

**Estructura [medido].** No es material en crudo total: son **6 clips ya unidos** por cortes secos, uno por frase. No hay arranques en falso, repeticiones ni muletillas audibles. Las correcciones de la transcripción ("rushed", "loses", "in writing") son errores de Whisper, no de la presentadora.

| Clip | Bruto (s) | Plano | Habla (CTC) | Cabeza muerta | Cola muerta |
|---|---|---|---|---|---|
| A | 0,000–7,233 | Sentada con planos | 0,60–6,56 | 0,55 s (ya está en posición) | 0,67 s (manos juntas, quieta) |
| B | 7,233–12,500 | De pie junto al aislante | 8,04–11,88 | 0,81 s (gira desde el aislante y señala: preparación) | 0,62 s |
| C | 12,500–17,800 | Pantalla CAD (VO) | 12,90–17,27 | 0,40 s | 0,53 s |
| D | 17,800–22,633 | Plano general entre cajas | 18,57–22,03 | 0,77 s (de pie con una caja, esperando) | 0,60 s |
| E | 22,633–28,833 | Sentada con portátil | 23,39–28,31 | 0,76 s (se acomoda) | 0,52 s (**mira fuera de cámara** a la derecha) |
| F | 28,833–38,767 | Sentada, pared morada | 29,13–37,59 | 0,30 s (sonríe antes de "My tip?") | 1,18 s (se cruza de brazos y sonríe: pose final) |

**Pausas [medido].**
- Umbral: banda de voz por debajo de −45 dBFS durante ≥200 ms. El suelo de ruido está en ≈ −48 dBFS y la voz hablada en una mediana de −32 dBFS.
- Pausas entre clips (sumando cola y cabeza): 1,48 / 1,02 / 1,30 / 1,36 / 0,82 s.
- Pausas internas >300 ms:

| Entre | Duración |
|---|---|
| "thing." → "It's" | 620 ms |
| "starts" → "mean" | 561 ms |
| "purchase," → "you" | 360 ms |
| "bids." → "A" | 420 ms |
| "job" → "or" | 320 ms |
| "tip?" → "Decide" | 560 ms |
| "early," → "order" | 420 ms |
| "time" → "and" | 520 ms |
| "get" → "every" | 320 ms |

**Estadística de habla [medido]:**
- 139 palabras/min.
- Huecos entre palabras: mediana 100 ms, p90 480 ms, máximo 1480 ms; 15 huecos superan 300 ms.

**Dudas [medido y visual]:**
- La única pausa con sentido expresivo es "My tip?" (560 ms), una pausa dramática que conviene acortar sin quitarla.
- La mirada fuera de cámara está al final del clip E.
- Ninguna muletilla ("um", "eh") detectada por Whisper ni en la energía.

---

## 3. Alineación bruto → editado

**Verdad de referencia: no existe** (ver sección 0). `alineacion.json → verdad_de_referencia` guarda la conclusión y la evidencia numérica.

**Propuesta por reglas** (`alineacion.json → propuesta_por_reglas`, **no es verdad de referencia**). Aplica al bruto los márgenes medidos en el editado:
- 100 ms antes de la primera sílaba y 150 ms después de la última palabra;
- pausas internas >350 ms recortadas a 250 ms;
- pausa tras pregunta retórica recortada a 350 ms.

Resultado: **30,9 s conservados de 38,77 (79,7 %)**, en 32 decisiones.

| Descartado (s del bruto) | Motivo |
|---|---|
| 0,00–0,50 | Cabeza del clip A: silencio inicial |
| 4,57–4,94 | Pausa de 620 ms → 250 ms |
| 6,71–7,23 | Cola A: quieta con las manos juntas |
| 7,23–7,94 | Cabeza B: preparación (gira y señala el aislante) |
| 12,04–12,50 · 12,50–12,81 | Cola B y cabeza C |
| 15,78–16,09 | Pausa de 561 ms → 250 ms |
| 17,42–17,80 · 17,80–18,47 | Cola C y cabeza D (esperando con la caja) |
| 20,04–20,15 | Pausa de 359 ms → 250 ms |
| 22,18–22,63 · 22,63–23,29 | Cola D y cabeza E (se acomoda) |
| 24,18–24,35 | Pausa de 419 ms → 250 ms |
| 28,46–28,83 | Cola E: **mirada fuera de cámara** |
| 28,83–29,03 | Cabeza F (sonrisa previa) |
| 29,78–29,99 | Pausa tras "My tip?": 560 → 350 ms (se conserva algo de pausa dramática) |
| 31,12–31,29 · 33,48–33,75 | Pausas de 420 y 519 ms → 250 ms |
| 37,75–38,77 | Cola F: pose final de brazos cruzados |

Con el estilo del editado, ese montaje de 30,9 s llevaría además B-roll o gráficos en ~40 % del tiempo, un flash cada 2–4 s y una palabra clave cada ~2 s. **[estimado]** Si se quisiera el gancho físico del editado, la cabeza del clip B (gira y señala el aislante) sería la candidata a abrir el video en lugar de descartarse.

---

## 4. Reglas medibles (medidas dentro del editado)

| Regla | Valor | Base |
|---|---|---|
| Margen tras la última palabra antes de un corte | **mediana 155 ms** (rango 9–345) | 15 cortes, voz alineada con CTC |
| Margen antes de la primera palabra después del corte | **mediana 85 ms** (rango −11 a 288) | ídem |
| Silencio total en una unión de frases | 260–520 ms | huecos en los cortes |
| Hueco máximo entre palabras conservado | **520 ms**; dentro de una frase ≤260 ms | 139 palabras |
| Hueco típico entre palabras | 80 ms de mediana | ídem |
| Umbral de silencio (inferido) | voz < −40/−45 dBFS (≈ suelo + 5 dB, o pico de voz − 30 dB) | stem de voz en los huecos |
| Duración mínima de pausa que se corta (inferida) | **>300–350 ms** se recorta; las de ≤250 ms se dejan | no queda ninguna >520 ms y casi ninguna >300 dentro de frase |
| Respiraciones | eliminadas entre frases; no hay pausas "de respirar" | huecos a −45/−68 dBFS |
| Inicio del video | se deja >1 s de acción antes de la primera palabra si hay movimiento con fuerza | gancho de 1,16 s |
| Cortes por minuto | 19,6 (con los cambios internos de gráfico, una imagen nueva cada ~1,9 s) | lista de planos |
| Duración de plano | mediana 2,1 s; A-roll 1–2,2 s salvo el CTA (7,2 s); gráficos 4,7–7 s | ídem |
| Transición | flash blanco de 2 f entre ideas (10 de 15); corte seco dentro de una misma idea | ídem |
| Zoom | asentamiento del 104–108 % (hasta 122 %) → 100 % en 9–20 f, ease-out, tras cada flash; énfasis puntual cada ~10 s; Ken Burns lento de +5 a 8 %/1,7 s en planos largos | ORB |
| Texto | 100 % de lo dicho; palabra clave amarilla cada ~2 s; aparece de 0 a 3 f antes de la palabra; dura 0,7 s de mediana | píxeles amarillos |
| Proporción de B-roll y gráficos | ~64 % del tiempo sin la cara de la presentadora; el A-roll vuelve en las frases-bisagra ("and it doesn't", "Here's what's…", "Your estimator stays in control", CTA) | lista de planos |
| Música | ≈109 BPM, 10–15 LU bajo la voz, sin ducking | Demucs |
| SFX | pop tonal en cada gráfico que entra (±60 ms); golpe corto en los flashes | espectrogramas |
| Loudness final | −15 LUFS, LRA 4 LU, true peak ≈0 dBTP | ebur128 |

**Cómo elige entre tomas repetidas: no determinable.** No hay tomas repetidas visibles en ninguno de los dos archivos. Lo único observable es que el editado usa varias tomas de la misma presentadora con encuadres distintos (planos 1, 4, 5, 11, 14 y 15) y las alterna entre frases, nunca dentro de una frase. En 38,74 hay un jump cut de toma con cambio de escala.

**Qué no se corta nunca (observado):**
- la acción física del gancho;
- la frase entera de cada idea, sin cortes dentro de una palabra (el único corte "dentro de palabra", en 29,96, es un cambio de tarjeta sobre la VO, no un corte de audio);
- la pausa de fin de frase antes de un cambio de bloque (300–520 ms).

---

## 5. Especificación del motor de edición automática

### 5.1 Tubería

1. **Ingesta (CPU).**
   - Leer con ffprobe.
   - Si hay HLG o PQ: proxy SDR con zscale + tonemap (hable/mobius) para el análisis y el render.
   - Audio mono de 16 kHz para el análisis y estéreo de 48 kHz para la mezcla.
2. **Análisis del habla:**
   - ASR con tiempos por palabra (faster-whisper int8 en CPU) **y** alineación forzada CTC (wav2vec2) para afinar los límites a ±40 ms;
   - RMS cada 50 ms (completo y banda de voz de 150–3500 Hz);
   - VAD por umbral adaptativo: `umbral = max(suelo_p10 + 6 dB, pico_voz_p90 − 30 dB)`.
3. **Análisis visual:**
   - cortes del bruto por diferencia de fotogramas (umbral MAD > 4× mediana o histograma > 0,35);
   - por clip, movimiento (flujo o ORB), cara (posición, si mira a cámara) y desenfoque.
4. **Detección de partes muertas.** Cada tramo recibe una etiqueta con su confianza:
   - `silencio_cabeza` / `silencio_cola`: antes de la primera palabra o después de la última del clip; más confianza si no hay movimiento o hay gesto de preparación.
   - `pausa_larga`: hueco > 350 ms dentro del clip.
   - `arranque_falso`: n-grama inicial repetido en los siguientes 10 s, con la primera versión cortada (similitud de texto > 0,7 y la segunda más completa).
   - `toma_repetida`: frases con similitud ≥ 0,8; se queda la de mayor puntuación = 0,4·confianza ASR + 0,2·(sin muletillas) + 0,2·energía estable + 0,2·mirada a cámara; en empate, la última.
   - `muletilla`: um/eh/este/o sea/like/you know, aislada y con baja probabilidad semántica.
   - `respiracion`: hueco con energía entre umbral−10 y umbral, espectro de ruido y sin voz.
   - `mirada_fuera`: cara girada >25° al final del clip.
5. **Propuesta de cortes:**
   - conservar `[palabra.start − 100 ms, palabra.end + 150 ms]`;
   - fusionar huecos ≤ 250 ms y recortar los > 350 ms a 250 ms;
   - tras una pregunta retórica o antes de la frase clave, dejar 350 ms;
   - nunca cortar dentro de una palabra; ajustar el punto de corte al cruce por cero o a un mínimo de energía en ±20 ms, con un fundido de audio de 5–10 ms.
6. **Capa de estilo** (parámetros del "preset pieza-2"):
   - **Transiciones.**
     - Flash blanco de 2 f en cada cambio de idea: frase acabada en punto y siguiente de otro tema, o cambio A-roll ↔ gráfico.
     - Corte seco dentro de una misma idea.
     - Si hay música, mover el corte al pulso más cercano cuando quede a menos de 60 ms y no corte una palabra.
   - **Zooms.**
     - Asentamiento 1,06 → 1,00 (ease-out cúbico, 12 f) tras cada flash.
     - Énfasis en una palabra clave cada ~10 s: zoom out de 1,25 a 1,00 en 12 f, o pulso de −4 % en 6 f.
     - Ken Burns de +5 % en los planos de más de 3 s.
     - Mantener la cara dentro del tercio superior.
   - **Subtítulos.**
     - Grupos de 1–4 palabras, entrada 2 f antes de la palabra y pop con desenfoque de 2 f.
     - Palabra clave elegida por puntuación: sustantivo o verbo con más carga, negaciones, cifras, nombre del producto, verbos del CTA.
     - Como mucho una clave por grupo y una cada ≥1,5 s.
     - Plantilla de color, sombra y posición de 1.4. En fondos cargados, la píldora oscura.
   - **B-roll y gráficos.**
     - Por frase, buscar en una biblioteca etiquetada (o pedir material) el plano que ilustre el sustantivo principal.
     - Objetivo: ~40–60 % del tiempo fuera de la cara, con la cara de vuelta en las frases-bisagra y en el CTA.
     - Material 16:9 en una banda central sobre una copia desenfocada.
   - **SFX.**
     - Golpe corto en el flash (0 ms).
     - Pop tonal al entrar un gráfico o logo (−40 a +60 ms).
     - Riser o barrido que termine en el corte antes de un bloque importante (como mucho 2 por pieza).
   - **Música.**
     - Cama de 100–115 BPM a −27/−30 LUFS bajo una voz a −15/−16 LUFS, sin ducking o con ducking suave de −3 dB.
     - Cola de 1–2 s sobre negro.
   - **Color.** Tonemap → −30 % de saturación → balance algo frío → curva suave.
   - **Master.** Voz a −16 LUFS, limitador a −1 dBTP (el editado llega a +0,9 dBTP; mejor no copiarlo), LRA ≤ 5.
7. **Revisión humana.**
   - El motor no renderiza el final: genera el JSON de decisiones y un **proxy de revisión** (SDR, baja resolución, por CPU) con cada decisión marcada (color por tipo, texto del motivo y confianza).
   - Las decisiones con confianza < 0,7 se muestran primero.
   - La persona aprueba, rechaza o ajusta cada una; los cambios se guardan en el mismo JSON (`estado`, `ajuste_humano`).
   - Solo con todo aprobado se hace el render final.
   - En este equipo: render solo con el renderizador seguro del kit, H.264 nivel 4.0 con BT.709 completo.
8. **Aprendizaje.** Guardar las diferencias entre la propuesta y lo aprobado (márgenes, umbrales, elección de palabra clave) para reajustar el preset.

### 5.2 Formato de datos: JSON de decisiones de edición

```json
{
  "version": "1.0",
  "preset": "pieza-2-bidflow",
  "fuente": {"archivo": "Pieza 2 .mov", "fps": 30, "duracion_s": 38.767, "hdr": "HLG", "tonemap": "hable"},
  "salida": {"resolucion": "1080x1920", "fps": 30, "lufs": -16, "true_peak_dbtp": -1},
  "parametros": {"margen_pre_ms": 100, "margen_post_ms": 150, "pausa_max_ms": 350, "pausa_recorte_ms": 250,
                 "umbral_voz_dbfs": -45, "flash_frames": 2, "zoom_asentamiento": [1.06, 1.0, 12]},
  "decisiones": [
    {"id": "d001", "tipo": "corte", "accion": "descartar",
     "fuente_in": 7.233, "fuente_out": 7.943,
     "motivo": "silencio_cabeza", "detalle": "gira desde el aislante hacia cámara y señala antes de 'Delays'",
     "confianza": 0.9,
     "evidencia": {"rms_max_dbfs": -47.5, "primera_palabra": {"w": "Delays", "start": 8.043}, "movimiento": "alto"},
     "estado": "propuesto", "ajuste_humano": null},
    {"id": "d002", "tipo": "corte", "accion": "conservar",
     "fuente_in": 7.943, "fuente_out": 12.035, "timeline_in": 6.213, "timeline_out": 10.305,
     "motivo": "habla", "texto": "Delays push everything back and every extra day costs money.",
     "confianza": 0.9, "estado": "propuesto"},
    {"id": "d003", "tipo": "transicion", "subtipo": "flash_blanco", "timeline_t": 10.305, "duracion_frames": 2,
     "motivo": "cambio_de_idea", "confianza": 0.7, "estado": "propuesto"},
    {"id": "d004", "tipo": "zoom", "subtipo": "asentamiento", "timeline_in": 10.372, "timeline_out": 10.772,
     "escala": [1.06, 1.0], "curva": "ease_out_cubic", "ancla": "cara",
     "motivo": "entrada_tras_flash", "confianza": 0.8, "estado": "propuesto"},
    {"id": "d005", "tipo": "texto", "subtipo": "palabra_clave", "contenido": "money",
     "apoyo_arriba": "every extra day costs", "timeline_in": 9.88, "timeline_out": 10.305,
     "palabra_audio_start": 9.913, "estilo": "clave_amarilla", "posicion_y": 0.68, "entrada": "pop_blur_2f",
     "motivo": "sustantivo_con_carga", "confianza": 0.65, "estado": "propuesto"},
    {"id": "d006", "tipo": "sfx", "subtipo": "hit_corto", "timeline_t": 10.305, "ganancia_db": -18,
     "asociado_a": "d003", "confianza": 0.6, "estado": "propuesto"},
    {"id": "d007", "tipo": "broll", "timeline_in": 12.0, "timeline_out": 14.9,
     "consulta": "planos con nubes de revisión en pantalla / cambios de diseño", "candidatos": ["bruto:12.5-17.8"],
     "encaje": "pantalla_completa", "motivo": "ilustrar 'Design changes'", "confianza": 0.5, "estado": "propuesto"},
    {"id": "d008", "tipo": "musica", "pista": "cama_109bpm.wav", "timeline_in": 0.0, "timeline_out": 32.4,
     "lufs": -28, "ducking_db": 0, "cola_s": 1.5, "confianza": 0.6, "estado": "propuesto"},
    {"id": "d009", "tipo": "color", "ambito": "global", "operaciones": ["tonemap_hable", "sat_-30", "wb_frio_-35", "curva_suave"],
     "confianza": 0.7, "estado": "propuesto"}
  ]
}
```

Reglas del formato:
- Los tiempos `fuente_*` van en segundos del bruto y los `timeline_*` en segundos del montaje. Se añaden `*_frame` si hace falta exactitud.
- `motivo` es un vocabulario cerrado: `habla`, `silencio_cabeza`, `silencio_cola`, `pausa_larga`, `pausa_dramatica`, `arranque_falso`, `toma_repetida`, `muletilla`, `respiracion`, `mirada_fuera`, `cambio_de_idea`, `entrada_tras_flash`, `enfasis`, `sustantivo_con_carga`, `cta`, `ilustrar`…
- `confianza` va de 0 a 1. `estado` puede ser `propuesto`, `aprobado`, `rechazado` o `ajustado`.
- Cada decisión de estilo se ancla a una palabra (`palabra_audio_start`) para que siga en su sitio si cambian los cortes.

---

## 6. Lo que es estimación o no se pudo determinar

- **La alineación bruto→editado y el "por qué" de cada descarte real: imposible.** El editado no procede del bruto. Lo que se entrega es una propuesta derivada de las reglas.
- **Cómo elige el editor entre tomas repetidas:** no hay tomas repetidas en ninguno de los dos archivos.
- **Fuente tipográfica exacta:** estimada (familia tipo Gilroy o Futura, extra-negrita).
- **Música:** el BPM (109) y la presencia son medidos; el título, el género exacto y si hay ducking fino de 1–2 dB no lo son. El nivel real tiene ±3 dB de error por la voz filtrada en el stem.
- **SFX:** identificados por espectrograma sobre una mezcla ya comprimida. Algunos podrían ser sonido de la UI o de la propia música (confianza 0,35–0,6).
- **Empuje de apertura:** no se sabe si es zoom digital o movimiento de cámara.
- **Si la voz se aceleró en el editado:** no determinable.
- **Tiempos de palabra:** ±40 ms (CTC). Los desfases texto–voz llevan ese error y el sesgo de inicio tardío.
- **Color:** el editado no comparte material con el bruto; la comparación es de look, no un antes y después.

---

## 7. Archivos

- Informe: `analisis.md`.
- JSON:
  - `editado_planos.json`: planos, transiciones, zooms, estilo y eventos de texto, gráficos, SFX, música, audio y color;
  - `alineacion.json`: conclusión, evidencia y propuesta por reglas sobre el bruto;
  - `bruto_palabras.json` y `editado_palabras.json`: palabras con tiempos CTC más Whisper crudo;
  - `bruto_energia_50ms.json`.
- Datos intermedios:
  - `ed_framediff.json`, `br_framediff.json`, `ed_zoomtrack.json`, `ed_textpix.json`;
  - `ed_bands.json`, `br_bands.json`, `ed_stems_rms50ms.json`, `ed_beatgrid.json`, `match_check.json`;
  - `*_whisper_raw.json`, `*_align.json`, `*_texto_corregido.txt`.
- Audio: `audio/` (WAV extraídos, stems de Demucs en `audio/sep/` y mezcla sin voz).
- Hojas de contacto y gráficos: `contact/`.
- Scripts: `scripts/`:
  - transcripción: `transcribe.py`, `align.py`;
  - análisis de imagen: `framediff.py`, `zoomtrack.py`, `strip.sh`;
  - análisis de audio: `bands.py`, `specplot.py`;
  - comprobación de coincidencias: `match_check.py`;
  - generación de entregables: `build_json.py`, `build_alineacion.py`.

---

## 8. Colocación del texto respecto a la persona (vectorización de la referencia)

Método:
- Caras: YuNet (opencv_zoo, MIT).
- Persona: máscara de MediaPipe selfie segmenter (Apache-2.0).
- Se calcularon por CPU en los 1434 fotogramas del editado (`ed_vector.json`) y en el bruto, uno de cada dos fotogramas (`br_vector.json`).
- Se cruzaron con la caja de cada palabra clave amarilla, medida en su fotograma central (`ref_texto_medidas.json`, 23 grupos).

Reglas medidas:
- **Nunca sobre la cara:** el solape es 0 en 17 de 17 grupos con cara visible.
- **Plano medio** (cara ≥ ~11 % del alto): el bloque va **sobre el pecho**.
  - El borde superior de la clave queda **0,073·H bajo la barbilla** (mediana; rango 0,056–0,124, es decir, 108–238 px a 1920).
  - El **89 %** de la caja de la clave cae sobre la máscara de la persona.
- **Altura:** centro de la clave en una mediana de **0,625·H** (p10 0,58, p90 0,67). Nunca por debajo de ~0,80·H.
- **Horizontal:**
  - Sigue a la cara, desplazado hacia el lado libre o el centro (|dx| hasta 0,22·W).
  - Solo 9 de 23 grupos van centrados en x = 0,5.
  - En un plano largo alterna de lado entre grupos (0,66 → 0,51 → 0,67 → 0,58 → 0,36).
- **Tamaño:** ancho de la clave con mediana de 0,48·W (0,27–0,73) y caja de ≈0,049·H de alto. Márgenes laterales ≥ 0,07·W.
- **Apilado:**
  - Lo dicho antes de la clave va **encima** (15 de 17 casos), pegado a un borde de la clave (11 de 15), no centrado.
  - Lo dicho después va **debajo**.
  - El texto pequeño mide ≈ 50 % de la clave.
- **Plano abierto o B-roll:** el texto se acerca a la persona a la altura del pecho, pero la referencia lo saca al hueco cuando lo hay. La píldora oscura solo aparece sobre fondos claros o cargados.

Aplicación: `kit/editor/colocacion.py` convierte estas reglas en una función de coste por candidato. Las penalizaciones son:
- tocar la cara (prohibido);
- quedar por encima de la barbilla;
- solapar a la persona (barato en plano medio, caro en plano abierto);
- alejarse de barbilla + 0,073·H;
- alejarse del lado libre más el zigzag;
- salirse de la banda de 0,55–0,72·H;
- caer sobre amarillo (chalecos).

En plano abierto prueba tamaños del 100 al 70 % para caber en el hueco. Se evalúa con el zoom real de cada plano.

Edición resultante: `ediciones/pieza2_agente.mp4`, con fuente en `kit/editor/proyectos/pieza-2/editar_agente.py` y decisiones en `decisiones_agente.json`.

Nota: tras la edición se borraron, por encargo, los fotogramas, las hojas de contacto, el audio, los scripts de análisis y el entorno de Python de esta carpeta. La lógica de visión y colocación vive en `kit/editor/colocacion.py`.
