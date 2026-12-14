---
name: guion-clase
description: Escribe el guion de narración de una clase del AI Challenge (lo que Dayanne dice a cámara) con la voz, el formato y la duración aprobados, y lo convierte al .docx de entrega. Úsala cuando haya que guionizar un día del challenge, revisar o ajustar un guion, o generar el .docx de un guion ya aprobado.
---

# Guion de narración de una clase

El guion es **lo que Dayanne narra**. Es un documento vivo: ella puede cambiar frases al grabar. Los videos de soporte son otra cosa (skill `videos-soporte`): nunca copian estas frases.

## Quién habla y cómo

- **Solo Dayanne**, a cámara y en todas las clases. **Nunca menciones a Jonathan**, ni en la bienvenida ni en el cierre.
- **Español real:** neutro, de tú, como lo diría un instructor de verdad. Nada de traducciones literales. Los términos que en el mundo real se dicen en inglés se quedan en inglés: IDE, prompt, stack, setup, MCP, API, webhook, skill, deploy, etc.
- **Tono:** claro, directo, profesional, con energía de marketing. Frases cortas que se puedan decir de un tirón.
- **Nunca culpes a quien ve** ("le pediste mal", "lo estás haciendo mal"). Dilo sutil y en positivo: a la IA le faltaba contexto, hay una forma de sacarle más.
- **Por encima, sin tecnicismos.** Se explica lo justo para entender; los detalles técnicos (comandos, URLs) van en la descripción del video, no se leen en cámara.

## Duración y estructura

- **La duración crece con la complejidad del día.** Los Días 1 y 2 duraron 6–8 min; desde el Día 3, 10–14 min si el tema lo pide. Lo que se rechazó fue un guion de 27 min con relleno: nada de secciones de profundización ni listas de errores.
- **Cada clase construye un proyecto real** en pantalla, que se va armando paso a paso. **El proyecto cambia cada día según el tema de su línea en `calendario.md`**: si la línea dice qué construir (clínica dental, gym, tracker de finanzas…), eso es; si el tema es general (Skills, Prompts, Orquestación…), elige un caso de negocio real, útil y profesional, distinto al de los días anteriores. Nunca un negocio fijo para todo el challenge (Jonathan rechazó una repostería en el Día 3; quedó un sistema de facturación).
- **Entre 6 y 10 bloques** con su tramo de tiempo, con este orden típico:
  1. **Gancho** (0:00–0:45): una pregunta o escena que duela, y un contraste ("no solo responde: **ejecuta**"). Es lo más importante.
  2. **Bienvenida y promesa**: el día dentro del challenge y qué se va a llevar quien lo vea.
  3. **Concepto en 1 minuto**: una analogía simple. La del Día 1 era una cocina: IDE = mesa de trabajo, terminal = fogones, App = teléfono, LLM = chef.
  4. **Pasos o demo**: lo que se hace en pantalla, contado en pocas frases.
  5. **Momento wow**: el resultado real en vivo.
  6. **Reto y cierre**: reto con hashtag `#DíaN`, el anuncio de mañana (ver `calendario.md`) y una frase final de marca.

## Formato (el aprobado: el .docx del Día 1 que editó Jonathan)

Solo esto. **Nada** de instructora, duración, convenciones, tablas ni colores.

```
# Día N · Título

## 1 · Gancho  (00:00 – 00:45)
[CÁMARA]
“Diálogo entre comillas, en párrafos cortos.
Otra frase del mismo bloque.”

## 3 · Tu stack en 1 minuto  (01:30 – 02:45)
[PANTALLA] qué se ve mientras habla
“Piensa en una cocina:
- **El IDE** es tu mesa de trabajo…
1. Paso uno…
> “Prompt que se escribe en pantalla, tal cual.”
(Nota: indicación para grabación o edición.)

# Texto para la descripción del video
Resumen de una línea.
1. **Paso:** detalle
```
comando que va en la descripción
```
**Reto del día:** …
```

- `[CÁMARA]` = Dayanne habla a cámara. `[PANTALLA] detalle` = se ve el video de soporte o la pantalla; el detalle va en cursiva.
- `> ` marca un prompt que se escribe en pantalla, y `(Nota: …)` una indicación para quien edita.
- **negrita** solo para lo que ella debe enfatizar.
- El ejemplo completo y real está en `kit/ejemplos/dia-01/guion.md`.

## Flujo

1. **Borrador en la consola**, como texto y sin crear archivos ni artifacts. Jonathan lo revisa primero.
2. Cuando Jonathan lo apruebe, guárdalo como `proyectos/dia-NN-slug/guion.md`.
3. Genera el docx:
   `node kit/guiones/generar_docx.js proyectos/dia-NN-slug/guion.md Dia_NN/Dia_NN_<Titulo_con_guiones>.docx`
4. **No sobrescribas** un .docx que ya está en `Dia_NN/` sin preguntar: puede que ya se lo hayan enviado a Dayanne o que lo hayan editado a mano.

## Antes de entregar

- [ ] ¿Se puede decir en voz alta sin trabarse? Lee cada bloque como si grabaras.
- [ ] ¿El gancho funciona solo, sin contexto?
- [ ] ¿Cero menciones a Jonathan? ¿Los términos en inglés que se dicen en inglés siguen en inglés?
- [ ] ¿La duración va con la complejidad del día? Calcula unas 140 palabras por minuto de narración.
- [ ] ¿Hay un proyecto real que se construye en pantalla?
- [ ] ¿Los comandos y URLs están solo en la descripción?
- [ ] ¿El cierre anuncia la clase correcta de mañana?
