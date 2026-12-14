# Bizzgrowth Estética · tutorial (16:9, 1920×1080, 30 fps)

Voz continua de Dayanne (voz/voz.mp3, 2:01,6) con 0,5 s de entrada y 1 s de cola. Cada cambio en pantalla cae en su palabra.
Marca de ejemplo: **Serena Spa** (ficticia), aplicada de verdad en una copia local (tutorial/marca, rama local tutorial-serena; sin commits ni push).

## 0:00.0 – 0:14.6 · GitHub

**Voz:** ¿Tienes un spa o un centro de estética y quieres que tus clientas puedan agendar y pagar la seña por WhatsApp, a cualquier hora? Vamos a montarlo con Bizzgrowth Estética y Claude Code. Primero, el proyecto. Lo encontramos en nuestro GitHub, copiamos la dirección

**En pantalla:** Safari a pantalla completa en el README de Bizzgrowth/bizzgrowth-estetica: lema resaltado, baja a «Qué dolores resuelve» (consultas a cualquier hora) y a «Instalación rápida»; se selecciona la dirección del git clone y se copia (⌘C).

## 0:14.6 – 0:18.7 · Clonar y abrir

**Voz:** y lo clonamos en el computador. Abrimos la carpeta en VS Code.

**En pantalla:** Terminal sobre Safari: git clone con su salida real, cd y code . → VS Code con el README abierto.

## 0:18.7 – 0:37.0 · Claude Code instala

**Voz:** Ahora le damos el trabajo a Claude Code: «Instala este proyecto con Docker, con la clínica de ejemplo y su asistente, y dime cómo entro al panel». Claude se encarga de todo: revisa qué necesita, levanta el CRM, la asistente y la bandeja del equipo, y resuelve lo que se atraviese. Al final nos da la dirección y las contraseñas.

**En pantalla:** Terminal integrada de VS Code: arranca Claude Code y se escribe el pedido de la voz. Lee el README, revisa Docker y Node, el instalador falla («all predefined address pools have been fully subnetted»), Claude lo resuelve con --subred, carga la clínica de ejemplo y su asistente, y termina con Panel localhost:3000 (usuario owner@crm.local), Bandeja localhost:3010 y dónde están las contraseñas (.env: SEED_OWNER_PASSWORD y CHATWOOT_ADMIN_PASSWORD), sin mostrarlas.

## 0:37.0 – 0:46.9 · Aura, la clínica de ejemplo

**Voz:** Entramos. Esta es Aura, la clínica de ejemplo. La dueña empieza el día viendo sus citas, quién tiene una seña por validar y qué clientas tienen una sesión pendiente de su paquete.

**En pantalla:** ⌘clic en localhost:3000 → Safari: entrada de Aura con el correo puesto, Entrar, y el Inicio del diseño nuevo (barra lateral completa). Resaltes en «Aura», «Citas de hoy» (citas), «Señas pendientes» (seña) y «Seguimientos para hoy» (sesión del paquete).

## 0:46.9 – 1:06.5 · Tu marca con Claude Code

**Voz:** Pero tú no tienes una clínica que se llame Aura… tienes tu propio negocio. Así que vamos a convertirla. Supongamos que tu spa se llama Serena Spa. Le pedimos a Claude: «Cambia la marca a Serena Spa, con este logo y estos tonos. Donde dice tratamientos, pon servicios, y quita los módulos que no voy a usar». Listo. El panel ya habla como tu spa.

**En pantalla:** Del Inicio de Aura a VS Code: carpeta marca-serena/ con el logo (luego la paleta en «estos tonos»). Se escribe el pedido con los dos adjuntos; Claude cambia los archivos reales del clon (negocio.json, _colors.scss, _tema-estetica.scss, logo y favicon, entrar.component.html), reconstruye el panel y resume. En «ya» vuelve a Safari: el Inicio de Serena Spa («Hola, Lucía», logo de hoja, verde eucalipto, Cormorant).

## 1:06.5 – 1:20.4 · Carta, equipo y horarios

**Voz:** Ahora tu carta de servicios: masajes, faciales, manicure… cada uno con su precio, su duración y sus paquetes. Se la pasas a Claude como la tengas, en una foto o en un Excel, y la carga. También le dices quién atiende y en qué horarios.

**En pantalla:** Foto de la carta de Serena Spa en VS Code con acercamientos en masajes, faciales, manicure, precio, duración y paquetes. El pedido con la carta adjunta; Claude escribe y corre scripts/datos-serena.mjs (14 servicios, 6 paquetes, 3 profesionales). En «la carga», Servicios con «Activos 14»; en «quién atiende», Agenda › Horario de los profesionales (Daniela, Juliana, Valeria; lunes a sábado).

## 1:20.4 – 1:34.5 · La asistente

**Voz:** Después viene la asistente. Le pedimos a Claude que le enseñe nuestra forma de hablar, cuánto cobramos de seña para apartar, los cuidados antes y después de cada servicio… y una regla clara: si alguien pregunta algo médico, la conversación pasa a una persona.

**En pantalla:** Pedido a Claude (tono, seña de $40.000, cuidados y regla médica) → scripts/ia-serena.mjs. En el panel, cada cosa en su palabra: IA › Comportamiento (tono Cálido, Alma), Mensajes fijos › Agenda › «Pedir el abono» (seña), Conocimiento › «Antes y después de un facial / masaje» (cuidados), y «Qué nunca hacer» + «Cuándo pasa a una asesora» (médico → persona).

## 1:34.5 – 1:42.3 · Prueba en IA › Probar

**Voz:** Y la ponemos a prueba: «Quiero un masaje relajante el sábado en la mañana». Responde con el precio, los horarios libres reales y te pide la seña.

**En pantalla:** Se escribe «Quiero un masaje relajante el sábado en la mañana» en la caja del cliente y se envía. Respuesta en la interfaz real, armada con datos reales (sin clave del modelo en el equipo): $150.000 y 60 min del catálogo, paquete de 4 a $540.000, horas libres reales de la agenda de la IA para el sábado 19 (9:00 y 11:30 a. m.) y el mensaje fijo de la seña ($40.000). Resaltes en precio, horarios y seña.

## 1:42.3 – 1:54.2 · WhatsApp y la clave

**Voz:** Para salir en vivo, le pides a Claude que conecte tu WhatsApp, por código QR o con la API oficial de Meta, y que active el modelo de IA con tu clave. Hazlo sobre una base nueva, sin los datos de la clínica de ejemplo.

**En pantalla:** VS Code: pedido a Claude; instala sobre una base nueva (proyecto serena), conecta el número «Serena Spa» con Evolution y Chatwoot y guarda el QR real, que se abre en VS Code en «código QR». En «Meta», CRM › Conexiones (WhatsApp API oficial y la línea por QR). En «clave», IA › Proveedores y claves (DeepSeek). En «Hazlo», el resumen: QR desde WhatsApp › Dispositivos vinculados y DEEPSEEK_API_KEY en .env (nunca se muestra).

## 1:54.2 – 2:03.1 · Antes → después

**Voz:** Y así, tu spa tiene su propio sistema: agenda, seña y recordatorios, con tu marca, funcionando incluso mientras duermes.

**En pantalla:** Cortina de Aura al Inicio de Serena Spa (rótulos Antes / Después); agenda, pagos y señas, próximas sesiones (recordatorios) y la entrada con la marca (direccion@serenaspa.co); de noche (11:48 p. m.) el Inicio sigue mostrando las citas que agenda la IA.
