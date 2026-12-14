# Día 4 · Prompt and AI engineering

## 1 · Gancho  (00:00 – 01:00)
[CÁMARA]
“Le pedí a la IA una propuesta comercial para un hotel. Una frase: ‘hazme una propuesta para un hotel’.”
[PANTALLA] La propuesta genérica: precios supuestos, servicios que Nodo no vende, ningún nombre de hotel
“Y me la hizo. Bonita, ordenada… e imposible de enviar.
Precios que tuvo que suponer. Servicios que la agencia ni siquiera vende. Y del hotel, nada: ni cómo se llama, ni qué problema tiene.
Después le pedí lo mismo, pero completo. Misma IA, mismo pedido.”
[PANTALLA] La propuesta de Casa Marea con la marca de Nodo Digital
“Y me entregó esto: el nombre del hotel, su problema real, nuestras tarifas y el IVA bien calculado. Lista para enviar.”
[CÁMARA]
“**No le faltaba inteligencia: le faltaba contexto.** Y hoy aprendes a dárselo.”

## 2 · Bienvenida  (01:00 – 01:40)
[CÁMARA]
“Bienvenido al Día 4. Ayer le enseñaste a tu IA a facturar con una skill y le pusiste un auditor que revisa cada factura.
Hoy vamos un paso antes: que **te entienda a la primera**.
Volvemos a Nodo Digital, la agencia de ayer. Les llegó un cliente nuevo y hay que mandarle una propuesta.
Al terminar esta clase te llevas una fórmula para pedirle cualquier cosa a tu IA y un archivo que hace que se acuerde de tu negocio cada vez que trabaja contigo.”

## 3 · Un buen prompt en 1 minuto  (01:40 – 03:10)
[PANTALLA] La cocina de Clawd: primero un papel que dice “algo rico”, después la comanda completa
“Volvamos a la cocina. Si le dices al chef ‘hazme algo rico’, hace lo mejor que puede: adivina. Y a lo mejor te sirve pescado, y tú no comes pescado.
Pero si le das la comanda completa, para quién es, si tiene alergias, en qué término y para qué hora, te sirve justo lo que querías.
El chef es el mismo. Lo que cambió fue la comanda.
Con la IA pasa igual. Un buen prompt tiene cinco piezas:
1. **Rol:** quién quieres que sea. Por ejemplo, el director comercial de tu empresa.
2. **Contexto:** lo que tú sabes y ella no. Tu negocio, tu cliente, su problema.
3. **Tarea:** qué tiene que hacer, en concreto.
4. **Formato:** cómo lo quieres. Un documento, una tabla, una página.
5. **Límites:** lo que no puede hacer. Inventar precios, por ejemplo.
Y si tienes **un ejemplo** de algo que ya te salió bien, dáselo. Vale más que mil instrucciones.
A esto se le llama prompt engineering. Suena técnico, pero es lo mismo que harías con alguien nuevo en tu equipo: explicarle bien.”
(Nota: cada pieza aparece en la comanda de Clawd a medida que la nombra.)

## 4 · El proyecto de hoy  (03:10 – 04:20)
[PANTALLA] VS Code con la carpeta de Nodo Digital: notas_reunion.md, tarifas.md, empresa.md y propuesta_ejemplo.md
“El prospecto es Casa Marea, un hotel boutique de catorce habitaciones en Getsemaní, en Cartagena.
El equipo de ventas tuvo una llamada con Valentina Ríos, la gerente. El problema es claro: su web es vieja y lenta en el celular, y casi todas sus reservas le llegan por Booking, que se queda con una buena comisión. Quiere vender directo, y lo quiere antes de la temporada de diciembre.
En la carpeta de Nodo hay cuatro archivos:
1. **Las notas de la reunión**, tal cual las tomó el comercial.
2. **Las tarifas**, las mismas de ayer.
3. **Los datos de la empresa.**
4. **Una propuesta anterior** que un cliente aprobó. Ese es nuestro ejemplo: el formato y el tono que nos gustan.
Todo está en la descripción. Si tienes tu propio negocio, cambia estas notas por las de tu último cliente.”

## 5 · El pedido completo  (04:20 – 06:30)
[PANTALLA] Claude Code dentro de VS Code: el prompt completo
“Ahora sí, el pedido completo, con las cinco piezas:”
> “Eres el director comercial de Nodo Digital. Lee notas_reunion.md: son las notas de nuestra llamada con Casa Marea Hotel Boutique, un hotel en Cartagena que quiere recibir reservas directas y depender menos de Booking. Escribe la propuesta comercial para Valentina Ríos, su gerente general. Sigue la estructura y el tono de propuesta_ejemplo.md, usa los datos de empresa.md y guárdala como una página profesional con nuestra marca en la carpeta propuestas. Usa solo los servicios y los precios de tarifas.md, en pesos colombianos y con el IVA aparte, y no prometas nada que no esté en las notas. Si te falta información, pregúntame antes de escribir.”
(Nota: resaltar cada pieza del prompt en pantalla mientras la nombra.)
“Fíjate en cada parte:
- **El rol:** el director comercial de Nodo.
- **El contexto:** las notas de la reunión y lo que el hotel quiere lograr.
- **La tarea:** escribir la propuesta para Valentina.
- **El formato:** como la propuesta de ejemplo, en una página con nuestra marca.
- **Los límites:** solo nuestros servicios y nuestros precios, y nada que no esté en las notas.
Y al final, una frase que vale oro: **‘si te falta información, pregúntame antes de escribir’**. Así, en lugar de suponer, te pregunta.”
[PANTALLA] Claude hace sus preguntas y Dayanne responde
“Y mira: antes de escribir una sola línea, me hace unas preguntas. Cosas que no estaban en las notas y que yo sí sé.
Se las respondo en una línea, y ahora sí, arma la propuesta.”
(Nota: las preguntas y la respuesta salen de la corrida real. Acelerar la escritura y cortar al resultado.)

## 6 · Momento wow: la propuesta  (06:30 – 08:20)
[PANTALLA] La propuesta de Casa Marea abierta en el navegador
“Esta es la propuesta. Con la marca de Nodo y lista para mandar.
- **Un diagnóstico** del hotel con sus propias palabras: la web lenta en el celular, la comisión que le paga a Booking, el Instagram quieto.
- **El alcance:** qué incluye y qué no.
- **Un cronograma por semanas**, para tener la web lista antes del 15 de diciembre.
- **La inversión** con nuestras tarifas reales, en pesos y con el IVA aparte: lo que se paga para arrancar y lo que se paga cada mes.
Y cierra con los siguientes pasos, pensando en que Valentina decide con su socio.”
(Nota: zoom al cronograma y a la tabla de inversión.)
[PANTALLA] Lado a lado: la propuesta rápida y la de Casa Marea, con “lo que tuvo que suponer” marcado en la primera
“Ahora ponla al lado de la primera. Marqué todo lo que **tuvo que suponer**.
Los precios, porque nunca le dimos nuestras tarifas. Servicios que Nodo no ofrece, porque no conocía nuestro catálogo. Y un hotel genérico, porque no sabía cuál era.
No se equivocó: rellenó los huecos como pudo. **Cuando se lo explicamos bien, nos dio justo lo que necesitábamos.**
Y en una propuesta eso importa: un precio supuesto es plata que pierdes, o un cliente que no vuelve a contestar.”

## 7 · AI engineering: que lo recuerde siempre  (08:20 – 10:30)
[PANTALLA] Claude Code creando el archivo CLAUDE.md
“Ahora, el problema: mañana llega otro cliente y te toca escribir todo el pedido otra vez.
Aquí pasamos de prompt engineering a **AI engineering**: ya no se trata de pedir bien una vez, sino de preparar a tu IA para que trabaje bien siempre.
La herramienta es un archivo: **CLAUDE.md**. Es la memoria del proyecto. Claude lo lee solo cada vez que abres la carpeta, antes de que le digas nada.
Y no lo escribes tú. Se lo pides:”
> “Crea el CLAUDE.md de este proyecto con lo que necesitas saber siempre para escribir propuestas de Nodo Digital: quiénes somos según empresa.md, qué vendemos según tarifas.md y cómo escribimos según propuesta_ejemplo.md. Agrega estas reglas: los precios salen solo de tarifas.md, en pesos colombianos y con el IVA aparte; nunca ofrezcas servicios que no vendemos; y si te falta información, pregunta antes de escribir.”
“Ábrelo. Es un documento corto, en español, con cuatro cosas:
1. **Quiénes somos.**
2. **Qué vendemos**, y a qué precio.
3. **Cómo escribimos:** el tono y la estructura de nuestras propuestas.
4. **Las reglas:** precios solo de las tarifas, en pesos, y si falta algo, preguntar.
Lo que antes tenías que repetir en cada pedido, ahora vive aquí.”
[PANTALLA] Sesión nueva: el pedido de una sola frase y la propuesta de la academia
“Ahora la prueba. Cierro todo, abro una sesión nueva y le escribo una sola frase:”
> “Escribe la propuesta para Academia Puente Norte, una academia de inglés en Medellín que quiere una landing para recibir inscripciones y que le manejemos las redes.”
“Una frase. Y mira lo que sale: la misma estructura, nuestras tarifas, pesos colombianos y el IVA aparte. Y si le falta algo, pregunta, porque así quedó en sus reglas.
**El contexto lo das una vez. Lo aprovechas siempre.**”
(Nota: mostrar que es una sesión nueva, sin la conversación anterior, para que quede claro que el contexto viene del CLAUDE.md.)

## 8 · Tip final: que la IA te ayude a pedir  (10:30 – 11:15)
[PANTALLA] Un pedido cualquiera con la frase de mejora al final, y la respuesta de Claude
“Un último truco, de los que más uso: que la IA te ayude a pedirle.
Antes de mandar un pedido importante, agrégale esto al final:”
> “Antes de hacerlo, mejora este prompt y dime qué te falta saber para hacerlo bien.”
“Te devuelve tu pedido mejorado y te dice qué le falta. Tú completas, y ahora sí, lo hace.
Y si un día no te acuerdas de las cinco piezas, no pasa nada: **ella te ayuda a completarlas.**”

## 9 · Reto y cierre  (11:15 – 12:15)
[CÁMARA]
“Tu reto de hoy: toma algo que le pides seguido a tu IA y conviértelo en un pedido completo, con las cinco piezas. Después guarda el contexto de tu negocio en tu CLAUDE.md. Comparte el antes y el después con **#Día4**.
Mañana, en el **Día 5**, vemos **orquestación de agentes en paralelo**: varios agentes trabajando a la vez, cada uno en lo suyo, como un equipo de verdad.
Hoy viste que la IA ya es inteligente. **Lo que la hace trabajar para ti es tu contexto.** Nos vemos mañana.”

# Texto para la descripción del video
Día 4 del AI Challenge: aprende a pedirle las cosas a tu IA con las cinco piezas de un buen prompt y dale memoria a tu proyecto con CLAUDE.md, con una propuesta comercial real.
1. **Datos de la empresa y tarifas:** usa empresa.md y tarifas.md del Día 3 (están en la descripción de ese video). Ponlos en la misma carpeta que los archivos de hoy.
2. **Notas de la reunión (notas_reunion.md):**
```
# Notas · Llamada con Casa Marea Hotel Boutique

- **Fecha:** 29 de octubre de 2026, 10:00 a. m. (videollamada, 40 min)
- **Asistentes:** Valentina Ríos, gerente general de Casa Marea · Andrés Peña, comercial de Nodo Digital
- **Cómo llegó:** referida por Mariana Torres, de Café Origen

## El hotel
- Hotel boutique de 14 habitaciones en la Calle de la Media Luna, Getsemaní, Cartagena.
- Huéspedes: sobre todo parejas, nacionales y extranjeros.

## Situación actual
- Web hecha hace unos 6 años. Lenta en celular y se ve mal en pantallas pequeñas.
- No tiene reservas directas: el botón "Reservar" manda a Booking.
- Cerca del 70 % de las reservas llegan por Booking y pagan alrededor del 18 % de comisión. Valentina: "es la plata que más me duele".
- Instagram con 3.200 seguidores. No publican hace dos meses (la persona que lo manejaba se fue).
- Muchos huéspedes preguntan precios por WhatsApp; lo atiende recepción.

## Lo que quieren
- Web nueva, rápida en celular, con botón de reservas directas y botón de WhatsApp.
- Lista antes del 15 de diciembre, cuando arranca la temporada alta.
- Que alguien les maneje Instagram.
- Mantenimiento mensual de la web después del lanzamiento.

## Presupuesto y decisión
- Mencionó "unos 8 millones para arrancar", más una mensualidad razonable.
- Decide con su socio. Quieren revisar la propuesta juntos esta semana.

## Pendiente por confirmar
- Quién les maneja hoy el dominio y el hosting.

## Próximo paso
- Enviar la propuesta a Valentina antes del viernes 30 de octubre.
```
3. **Propuesta de ejemplo (propuesta_ejemplo.md), resumida:**
```
# Propuesta comercial · Café Origen S.A.S.

**Para:** Mariana Torres · **De:** Nodo Digital S.A.S. · **Fecha:** 1 de septiembre de 2026

## 1. Resumen
Una landing page para lanzar la suscripción mensual de café de Café Origen y recibir pedidos por WhatsApp.

## 2. Diagnóstico
- Casi todas las ventas son en la tienda de la Calle 85.
- Los clientes preguntan por la suscripción en Instagram, pero no hay dónde inscribirse.

## 3. Alcance
- **Incluye:** diseño de la landing (hasta 5 secciones), adaptada a celular, botón de WhatsApp y formulario de suscripción.
- **No incluye:** fotografía profesional, textos en otros idiomas ni publicidad pagada.

## 4. Cronograma
- **Semana 1:** reunión de arranque y estructura de la página.
- **Semana 2:** diseño y primera revisión.
- **Semana 3:** ajustes, pruebas y publicación.

## 5. Inversión
| Concepto | Valor |
|---|---|
| Diseño de landing page | $2.500.000 |
| IVA (19 %) | $475.000 |
| **Total** | **$2.975.000** |
Forma de pago: 50 % al aprobar y 50 % al publicar.

## 6. Condiciones
- Precios en pesos colombianos. Validez de la propuesta: 15 días.
- Incluye dos rondas de ajustes.

## 7. Siguientes pasos
1. Aprobación por correo.
2. Reunión de arranque.
3. Primera revisión del diseño en la semana 2.

Tono: cercano, claro y sin tecnicismos.
```
4. **El pedido rápido del inicio**, para que compares:
```
Hazme una propuesta para un hotel.
```
5. **Las 5 piezas de un buen prompt:** rol, contexto, tarea, formato y límites. Y si lo tienes, un ejemplo.
6. **El pedido completo:**
```
Eres el director comercial de Nodo Digital. Lee notas_reunion.md: son las notas de nuestra llamada con Casa Marea Hotel Boutique, un hotel en Cartagena que quiere recibir reservas directas y depender menos de Booking. Escribe la propuesta comercial para Valentina Ríos, su gerente general. Sigue la estructura y el tono de propuesta_ejemplo.md, usa los datos de empresa.md y guárdala como una página profesional con nuestra marca en la carpeta propuestas. Usa solo los servicios y los precios de tarifas.md, en pesos colombianos y con el IVA aparte, y no prometas nada que no esté en las notas. Si te falta información, pregúntame antes de escribir.
```
7. **Prompt para crear el CLAUDE.md:**
```
Crea el CLAUDE.md de este proyecto con lo que necesitas saber siempre para escribir propuestas de Nodo Digital: quiénes somos según empresa.md, qué vendemos según tarifas.md y cómo escribimos según propuesta_ejemplo.md. Agrega estas reglas: los precios salen solo de tarifas.md, en pesos colombianos y con el IVA aparte; nunca ofrezcas servicios que no vendemos; y si te falta información, pregunta antes de escribir.
```
8. **Dónde queda:** CLAUDE.md, en la carpeta principal del proyecto. Claude lo lee solo cada vez que abres esa carpeta.
9. **El pedido de una frase** (en una sesión nueva):
```
Escribe la propuesta para Academia Puente Norte, una academia de inglés en Medellín que quiere una landing para recibir inscripciones y que le manejemos las redes.
```
10. **Tip: que la IA te ayude a pedir.** Agrégalo al final de cualquier pedido importante:
```
Antes de hacerlo, mejora este prompt y dime qué te falta saber para hacerlo bien.
```
**Importante:** Nodo Digital, Casa Marea y sus datos son de ejemplo. Antes de enviar una propuesta, revisa las cifras y las condiciones.
**Reto del día:** convierte algo que le pides seguido a tu IA en un pedido completo con las cinco piezas, guarda el contexto de tu negocio en tu CLAUDE.md y comparte el antes y el después con #Día4.
