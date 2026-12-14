# Tutorial · Bizzgrowth Constructora — guion narrado

Voz: Dayanne (ElevenLabs; texto de `tutorial/voz/texto.md`, audio `tutorial/voz/voz.mp3`, intacto y continuo). Video: `salida/constructora_tutorial.mp4` (16:9, 1920×1080, 30 fps). Marca adaptada de ejemplo: Pinturas Medina (Bogotá, COP).

Tiempos del video final (la voz empieza en 0:00.5); el texto es lo que dice la voz en cada escena.

## 0:00.0 – 0:13.7 · Paso 1 · GitHub: el README y copiar la dirección

**Voz:** Esta es la parte que más nos preguntan: ¿cómo instalo Bizzgrowth Constructora y lo pongo a funcionar con los precios de mi empresa? Vamos a hacerlo de principio a fin, con Claude Code. El código está en nuestro GitHub. Copiamos la dirección del repositorio,

*En pantalla:* Safari a pantalla completa: se escribe github.com/Bizzgrowth/bizzgrowth-constructora y abre directamente en el README real; resalte del título y de la fila «Los presupuestos se hacen de noche en Excel»; baja a «Instalación rápida», acerca el bloque y se selecciona la dirección del git clone (⌘C).

## 0:13.7 – 0:16.7 · Paso 2 · Clonar y abrir en VS Code

**Voz:** lo clonamos y abrimos la carpeta en VS Code.

*En pantalla:* Terminal sobre Safari (GitHub detrás, en el README): git clone con su salida real (2594 objetos) → cd bizzgrowth-constructora && code . → VS Code con el repo.

## 0:16.7 – 0:35.0 · Paso 3 · Instalar con Claude Code

**Voz:** Abrimos Claude Code y le pedimos: «Instala este proyecto con Docker, con la empresa de ejemplo, el simulador de WhatsApp y el transcriptor de notas de voz». Ese último detalle es importante, porque es el que convierte el audio del maestro en un presupuesto. Claude revisa todo lo que hace falta, lo levanta y, si algo no arranca, lo arregla. Ya en el

*En pantalla:* VS Code con el README y la terminal integrada: claude → el pedido → lee el README (resalte del párrafo del transcriptor whisper) → revisa Docker → instalador → el transcriptor no arranca (descarga cortada) → lo reinicia → resumen con las direcciones y dónde están las contraseñas (SEED_OWNER_EMAIL / SEED_OWNER_PASSWORD en .env, sin mostrarlas).

## 0:35.0 – 0:44.7 · El panel de ejemplo: Constructora Horizonte

**Voz:** panel vemos a Constructora Horizonte, la empresa de ejemplo: el pipeline con cada cliente en su etapa, las visitas técnicas de la semana, los presupuestos y el avance de cada obra.

*En pantalla:* Safari: inicio de sesión con autorrelleno → Inicio → Pipeline → Visitas técnicas → Presupuesto por audio → Obras, con clics en el menú lateral.

## 0:44.7 – 0:52.9 · El corazón: partidas y precios

**Voz:** Pero el corazón del sistema es la lista de partidas y precios. De ahí sale cada presupuesto. Así que lo primero para adaptarlo es cargar la tuya.

*En pantalla:* Partidas y precios del ejemplo (resalte de la lista con su precio) → Presupuesto por audio, con los precios unitarios que salen de esa lista → de vuelta a Partidas y precios, el cursor en «Importar precios».

## 0:52.9 – 1:07.2 · Paso 4 · Tus partidas y precios (Pinturas Medina)

**Voz:** Supongamos que tienes una empresa de pintura: Pinturas Medina. Le pasas a Claude tu lista de precios, como la tengas, y le pides: «Reemplaza las partidas de ejemplo por estas: preparación de superficie, estuco, pintura de muros y techos, por metro cuadrado».

*En pantalla:* VS Code con la lista de precios del pintor (precios-pinturas-medina.txt, en pesos); se le pasa a Claude con @ y se escribe el pedido al ritmo de la voz.

## 1:07.2 – 1:15.5 · Paso 5 · Tu marca

**Voz:** Después, la marca: «Cambia el nombre a Pinturas Medina, usa este logo y estos colores, y pon el logo también en el PDF del presupuesto».

*En pantalla:* Claude carga las 22 partidas (precios.json, partidas.mjs --reemplazar, salida real); se abre el logo marca-medina/isotipo.svg y se escribe el pedido de la marca.

## 1:15.5 – 1:26.8 · Paso 6 · Etapas y seguimiento

**Voz:** Y las etapas de venta: para pintura quizá sean contacto, visita, presupuesto enviado, aprobado y en ejecución. Se las dices a Claude y las crea, con los recordatorios de seguimiento que quieras.

*En pantalla:* Claude aplica la marca (config.js, colores, empresa.json, logo del PDF); el pedido de las etapas se escribe etapa por etapa al decirlas; Claude las crea con scripts/medina/configurar.mjs → Safari: el pipeline «Pintura» y, en «Presupuesto enviado», sus recordatorios (aviso a la hora, seguimiento a los 2 y a los 5 días).

## 1:26.8 – 1:43.3 · Paso 7 · La prueba: nota de voz del maestro

**Voz:** Ahora lo probamos como lo haría tu maestro: desde el simulador mandamos una nota de voz, «Sala de cuatro por cinco, muros y techo, hay que resanar una pared…». El sistema la transcribe, arma el presupuesto con tus precios y pregunta lo que falta. Escribes «Aprobar» y sale el PDF con tu logo. Para el agente que

*En pantalla:* Simulador de WhatsApp en Safari (localhost:4301): chat de Wilson Rincón, maestro → clip → nota de voz de la sala (0:13) → la respuesta real del CRM: lo que entendió, las partidas con los precios nuevos y las dos preguntas → su respuesta y el borrador ajustado → se escribe «Aprobar» → «Listo, presupuesto P-0136… También se lo envié a Marcela Rojas por WhatsApp» con su PDF → el PDF real con el logo de Pinturas Medina.

## 1:43.3 – 1:49.7 · Paso 8 · El agente de WhatsApp

**Voz:** atiende a los clientes, le pedimos a Claude que le escriba qué datos pedir, en qué zonas trabajas y cómo agendar la visita.

*En pantalla:* VS Code: el pedido → Claude actualiza las instrucciones de Lina, la asistente, y las publica → Safari: Inteligencia artificial › Comportamiento, con los datos que pide, las zonas y cómo agenda resaltados al decirlos.

## 1:49.7 – 1:57.2 · Paso 9 · WhatsApp real y clave de IA

**Voz:** Cuando estés conforme, le pides que conecte tu WhatsApp real y la clave del modelo de IA. Mejor sobre una base limpia, sin los datos de ejemplo.

*En pantalla:* VS Code: el pedido → Evolution crea la instancia y el QR real de vinculación se abre grande en el editor → Safari: Inteligencia artificial › Modelo y claves, con DeepSeek como servicio principal → Claude recomienda una base limpia y deja la clave en .env enmascarada (sk-••••).

## 1:57.2 – 2:03.9 · Cierre: antes y después

**Voz:** Así pasas de cotizar de noche en Excel a cotizar desde la obra, con tus precios y tu marca.

*En pantalla:* La misma pantalla de Presupuesto por audio pasa del ejemplo (Constructora Horizonte, en dólares) a Pinturas Medina (pesos, partidas de pintura) y termina en el PDF con el logo.
