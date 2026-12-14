# Día 5 · Orquestación de agentes en paralelo

## 1 · Gancho  (00:00 – 00:50)
[CÁMARA]
“Aldaba dijo que sí. Valentina aprobó la propuesta, y ahora hay que entregar tres cosas antes de la temporada: la página web, el Instagram de diciembre y las respuestas de WhatsApp para recepción.
Si las haces una detrás de otra, se te va la semana.
Pero ¿y si en lugar de un asistente tuvieras **un equipo completo**, trabajando los tres a la vez?
Hoy armas ese equipo. Y lo más importante: aprendes a **dirigirlo**.”

## 2 · Bienvenida  (00:50 – 01:30)
[CÁMARA]
“Bienvenido al Día 5. Ya le enseñaste a tu IA a hacer las cosas a tu manera, y ayer aprendiste a darle el contexto que necesita.
Hoy subimos de nivel: **varios agentes trabajando en paralelo**, cada uno en lo suyo, y tú dirigiendo.
Esto es lo que más tiempo te va a ahorrar de todo el challenge. Vamos paso a paso.”

## 3 · Orquestación en 1 minuto  (01:30 – 03:00)
[PANTALLA] La cocina de Clawd en noche de banquete: el jefe reparte, tres cocineros trabajan a la vez y el jefe revisa antes de servir
“Volvamos a la cocina. Llega un banquete para cien personas.
El jefe de cocina no cocina todo él solo. Le pasa las entradas a un cocinero, el plato fuerte a otro y los postres a otro, y **los tres trabajan al mismo tiempo**.
Antes de que salga cualquier plato, el jefe lo prueba.
En tu IA es igual:
- **El orquestador** es el jefe de cocina: entiende el pedido, lo divide y lo reparte.
- **Los agentes** son los cocineros: cada uno con una sola tarea, trabajando a la vez.
- **El revisor** prueba todo antes de que salga.
Hay una regla clave: solo se reparte lo que **no depende entre sí**. El postre no necesita esperar a la entrada. Pero no puedes servir el plato antes de cocinarlo.”
(Nota: línea de tiempo en pantalla, “uno detrás de otro” contra “a la vez”.)

## 4 · El proyecto de hoy  (03:00 – 04:00)
[PANTALLA] VS Code con la carpeta de Aldaba: brief_hotel.md, propuesta_aprobada.md y la carpeta entrega vacía
“Esta es la carpeta del proyecto de Aldaba.
1. **El brief del hotel**, con sus habitaciones, sus precios por noche, sus servicios y sus políticas.
2. **La propuesta aprobada**, la de ayer, con lo que prometimos entregar.
3. Y una carpeta **entrega**, vacía, donde va a quedar el trabajo de cada agente.
El brief es la pieza más importante del día. Es lo que **todos los agentes leen antes de empezar**. Ya vas a ver por qué.”

## 5 · El pedido al orquestador  (04:00 – 06:00)
[PANTALLA] Claude Code: el pedido y el plan de reparto
“Le pido a Claude que sea el jefe de cocina:”
> “Aldaba aprobó la propuesta. Organiza la entrega con agentes en paralelo. Lee brief_hotel.md y propuesta_aprobada.md. Lanza tres agentes a la vez: uno que construya la landing con el botón de reservas y el de WhatsApp en entrega/web, otro que arme el calendario de Instagram de diciembre en entrega/instagram y otro que escriba la guía de respuestas de WhatsApp para recepción en entrega/whatsapp. Antes de lanzarlos, muéstrame el plan. Cuando terminen, pásale todo a un revisor que compare los tres entregables con el brief y me diga si algo no cuadra.”
“Fíjate en tres cosas:
- Cada agente tiene **una tarea y una carpeta**. Nadie pisa el trabajo del otro.
- Las tres tareas **no dependen entre sí**: por eso pueden ir a la vez.
- Y le pedí **ver el plan antes**. Tú eres quien dirige: primero apruebas y después arrancan.”
[PANTALLA] El plan de Claude y la aprobación
“Me muestra el plan: quién hace qué, qué lee cada uno y dónde deja su trabajo. Lo reviso, está bien, y le digo: dale.”
(Nota: el plan y la aprobación salen de la corrida real.)

## 6 · Momento wow: el equipo trabajando  (06:00 – 07:30)
[PANTALLA] Los tres agentes corriendo a la vez en Claude Code, cada uno con su avance
“Y aquí está la magia. Mira: **tres agentes trabajando al mismo tiempo**.
Uno arma la página, otro planea el mes de Instagram y otro escribe las respuestas de WhatsApp.
Cada uno trabaja aparte, con su propia memoria limpia, enfocado solo en lo suyo.
Mira el reloj: los tres juntos tardaron menos de tres minutos. Uno por uno habrían sido más de cinco: **la mitad del tiempo**.”
(Nota: zoom al tiempo de cada agente. Las cifras salen de la corrida real.)

## 7 · Lo que entregó el equipo  (07:30 – 09:00)
[PANTALLA] La landing abierta en Safari, el calendario de Instagram y la guía de WhatsApp
“Veamos el trabajo.
1. **La landing de Aldaba**: rápida en el celular, con las habitaciones, sus precios y los botones de reservar y de WhatsApp.
2. **El calendario de Instagram de diciembre**: qué se publica cada día, con el texto listo.
3. **La guía de WhatsApp para recepción**: las preguntas que más hacen los huéspedes, con su respuesta.
Tres entregables, hechos a la vez, en una sola mañana.”
(Nota: abrir la landing paso a paso: Reveal in Finder, doble clic, Safari.)

## 8 · El revisor y cómo trabajar con un equipo de agentes  (09:00 – 11:30)
[PANTALLA] El reporte del revisor
“Ahora entra el revisor, y encuentra algo que no cuadra.
Hay un dato que no estaba en el brief, y cada agente lo resolvió **a su manera**. Ninguno hizo nada mal: trabajaron con lo que tenían. Pero en paralelo **no hablan entre ellos**, así que cada uno supuso por su lado.
Es lo mismo que vimos ayer: cuando falta contexto, la IA llena el hueco como puede.
La solución es una línea: agregamos ese dato al brief y le pedimos al orquestador que corrija. El revisor vuelve a mirar y ahora sí: todo cuadra.”
(Nota: la inconsistencia, la corrección y la segunda revisión salen de la corrida real.)
[CÁMARA]
“Y esto es lo que de verdad tienes que aprender hoy. Trabajar con un equipo de agentes es como dirigir un equipo de personas:
1. **Un brief compartido.** Todo lo que todos deben saber, en un solo lugar, antes de empezar.
2. **Tareas que no dependan entre sí**, cada una con su entregable y su carpeta.
3. **Tú apruebas el plan y tú revisas al final.** Los agentes ejecutan, pero las decisiones son tuyas.
Ya no eres quien hace todo. **Eres quien dirige.**”

## 9 · Reto y cierre  (11:30 – 12:30)
[CÁMARA]
“Tu reto de hoy: piensa en un proyecto con varias partes que hoy haces una por una. Escribe su brief, divídelo en tareas que no dependan entre sí y lánzalas en paralelo. Comparte cuántas tareas lanzaste a la vez con **#Día5**.
Mañana, en el **Día 6**, conectas tu **segundo cerebro**: Notion, Obsidian y Graphify, para que tu IA trabaje con todo lo que sabes.
Hoy armaste tu primer equipo. **Tú diriges, ellos ejecutan.** Nos vemos mañana.”

# Texto para la descripción del video
Día 5 del AI Challenge: orquesta varios agentes en paralelo con Claude Code y entrega un proyecto completo en una mañana.
1. **Brief del hotel (brief_hotel.md):**
```
# Aldaba Hotel Boutique · Brief para la entrega

## El hotel
- Hotel boutique de 14 habitaciones en la Calle de la Media Luna # 10-45, Getsemaní, Cartagena.
- Contacto: Valentina Ríos, gerente general.
- WhatsApp de recepción: +57 300 555 0142 · Instagram: @aldaba.ctg

## Habitaciones y tarifas por noche (temporada alta: 15 dic – 15 ene)
| Habitación | Cantidad | Para | Precio por noche |
|---|---|---|---|
| Estándar | 6 | 2 personas | $480.000 |
| Superior con balcón | 6 | 2 personas | $620.000 |
| Suite con terraza | 2 | 2 adultos + 1 niño | $890.000 |
- Incluye desayuno típico y wifi. Piscina en la terraza.

## Políticas
- Cancelación gratis hasta 7 días antes de la llegada.
- Se reciben niños mayores de 12 años.
- No se admiten mascotas.

## Tono de la marca
- Cálido, cercano y caribeño, sin exagerar. De tú.
- Colores: azul petróleo y arena.
```
2. **Propuesta aprobada:** la del Día 4, guardada como propuesta_aprobada.md.
3. **El pedido al orquestador:**
```
Aldaba aprobó la propuesta. Organiza la entrega con agentes en paralelo. Lee brief_hotel.md y propuesta_aprobada.md. Lanza tres agentes a la vez: uno que construya la landing con el botón de reservas y el de WhatsApp en entrega/web, otro que arme el calendario de Instagram de diciembre en entrega/instagram y otro que escriba la guía de respuestas de WhatsApp para recepción en entrega/whatsapp. Antes de lanzarlos, muéstrame el plan. Cuando terminen, pásale todo a un revisor que compare los tres entregables con el brief y me diga si algo no cuadra.
```
4. **Las 3 reglas para trabajar con un equipo de agentes:**
   1. Un brief compartido.
   2. Tareas que no dependan entre sí, cada una con su entregable.
   3. Tú apruebas el plan y revisas al final.
**Importante:** Aldaba y sus datos son de ejemplo.
**Reto del día:** divide un proyecto en tareas independientes, lánzalas en paralelo y comparte cuántas lanzaste a la vez con #Día5.
