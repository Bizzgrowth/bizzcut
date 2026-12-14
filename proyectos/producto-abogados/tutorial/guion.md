# Tutorial · Bizzgrowth Abogados adaptado a Restrepo Contadores — guion narrado

Voz: Dayanne (`voz/voz.mp3`, texto en `voz/texto.md`). Video: `../salida/abogados_tutorial.mp4` (16:9, 30 fps).
La adaptación es real: copia local del repo en `tutorial/marca/` (rama local `restrepo-contadores`, nunca subida), construida y capturada; la prueba usa el simulador de WhatsApp del proyecto.

Tiempos del video final; el texto es lo que dice la voz en cada escena.

## 0:00.0 – 0:15.3 · GitHub: el README y la dirección

**Voz:** Lo que vas a ver sirve para cualquier estudio que vive respondiendo la misma pregunta: «¿cómo va mi caso?». Vamos a instalar Bizzgrowth Abogados y a adaptarlo a otro tipo de estudio, todo con Claude Code. Entramos a nuestro GitHub y copiamos la dirección del repositorio.

*En pantalla:* Safari a pantalla completa: se carga github.com/Bizzgrowth/bizzgrowth-abogados directamente en el README; se marca «¿cómo va mi caso?», baja a «Instalación rápida» y «Adáptalo a tu estudio», vuelve al bloque de instalación, selecciona la línea «git clone …» y Cmd+C.

## 0:15.3 – 0:18.2 · Clonar

**Voz:** Lo clonamos y abrimos la carpeta en VS Code.

*En pantalla:* Terminal sobre Safari: Cmd+V de la línea copiada, git clone con la salida real → cd + code . → VS Code con el repo.

## 0:18.2 – 0:38.7 · Instalar con Claude Code

**Voz:** A Claude Code le pedimos: «Instala este proyecto con Docker, con el estudio de ejemplo, su asistente y el simulador de WhatsApp. Luego dime cómo entro». Claude lee el proyecto, instala lo que hace falta y deja corriendo el CRM, la asistente y la bandeja del equipo. Si algo falla en el camino, lo resuelve. Al final nos entrega la dirección y las contraseñas.

*En pantalla:* VS Code: se abre la terminal, claude, el pedido de la voz; lee el README y el guion de la demo, el instalador falla por la red de Docker, --subred, carga el estudio de ejemplo y entrega direcciones (las contraseñas quedan en .env, no se muestran).

## 0:38.7 – 0:47.7 · El panel original

**Voz:** En el panel aparece Vega y Andrade, el estudio de ejemplo: los expedientes por etapa procesal, la agenda con las consultas y audiencias, y los honorarios por cobrar.

*En pantalla:* Safari: la entrada del panel (autorrelleno) → Inicio de Vega & Andrade → Expedientes por etapa → Consultas y audiencias → Honorarios por cobrar (capturas reales).

## 0:47.7 – 0:57.6 · ¿Y si no es de abogados?

**Voz:** Ahora, la pregunta de verdad: ¿y si mi estudio no es de abogados? Este mismo sistema le sirve, por ejemplo, a un estudio contable. Supongamos que se llama Restrepo Contadores.

*En pantalla:* La marca del estudio de ejemplo → Finder con la carpeta de Restrepo Contadores (logo, colores, servicios, equipo) → Vista rápida del logo.

## 0:57.6 – 1:18.2 · Marca, nombres y etapas

**Voz:** Le pedimos a Claude: «Cambia la marca a Restrepo Contadores, con este logo y estos colores. Lo que dice expedientes, llámalo procesos, y lo que dice audiencias, vencimientos». Después las etapas, que en contabilidad son otras: documentos recibidos, en revisión, declaración presentada, pago confirmado. Claude las crea tal cual se las dices.

*En pantalla:* Claude Code: el pedido (marca, logo, colores; expedientes → procesos, audiencias → vencimientos), archivos reales que cambia, reconstruye el panel; segundo pedido con las etapas; el tablero real de Procesos con las cuatro etapas y la marca nueva.

## 1:18.2 – 1:24.0 · Servicios, asesoría y horarios

**Voz:** También le contamos los servicios y lo que cobramos por la primera asesoría, y quién atiende y en qué horarios.

*En pantalla:* Panel adaptado: Servicios activos con la Primera asesoría a $120.000 → Asesorías (las citas de hoy de cada contador) → Horario de los contadores.

## 1:24.0 – 1:35.2 · La asistente

**Voz:** Con la asistente hay que ser claros. Le pedimos a Claude que le enseñe qué documentos pedir según el trámite… y que nunca opine sobre un caso: si le preguntan algo de fondo, pasa la conversación a un contador.

*En pantalla:* Claude Code: el pedido (documentos según el trámite, nunca opinar, pasar a un contador) → ia-restrepo.mjs → IA › Comportamiento: «Nunca hacer» y cuándo pasar a una persona.

## 1:35.2 – 1:45.3 · La prueba

**Voz:** La probamos como lo haría un cliente: «Hola, ¿cómo va mi declaración de renta?». Si el número está registrado, responde con la etapa del proceso y la próxima fecha, sin dar detalles sensibles.

*En pantalla:* Simulador de WhatsApp del proyecto: Carla, clienta registrada, pregunta por su declaración de renta; Clara responde con la etapa «En revisión» y la próxima fecha (jueves 17 de diciembre, 10:00 a. m.).

## 1:45.3 – 1:57.5 · WhatsApp y modelo de IA

**Voz:** Ya conforme, le pedimos a Claude que conecte el WhatsApp del estudio, por código QR o con la API oficial de Meta, y que active el modelo de IA con nuestra clave. Siempre sobre una base limpia, sin el estudio de ejemplo.

*En pantalla:* Claude Code: el pedido → WhatsApp y conexiones (QR o API oficial de Meta) → IA › Proveedores y claves (DeepSeek, sin ninguna clave a la vista) → Claude recuerda empezar sobre una base limpia.

## 1:57.5 – 2:06.5 · El resultado

**Voz:** Y ahora tu estudio filtra consultas, cobra la primera asesoría y responde cómo va cada proceso, con tu nombre y tu marca.

*En pantalla:* Restrepo Contadores: inicio, honorarios y pagos, procesos y la entrada con la marca.

Duración total: 2:06.5.
