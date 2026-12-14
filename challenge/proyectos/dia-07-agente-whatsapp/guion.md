# Día 7 · Crea tu propio agente de WhatsApp

## 1 · Gancho  (00:00 – 00:45)
[CÁMARA]
“Son las once de la noche y te escribe alguien: «¿Cuánto cuesta? ¿Tienen para mañana?».
Lo ves al otro día, le respondes… y ya le compró a otro.
Eso no fue un mensaje sin responder. Fue una **venta perdida**.
Hoy armas un agente que contesta tu WhatsApp a cualquier hora, con tus precios y tu forma de hablar. Y cuando un cliente de verdad necesita a una persona, te avisa a ti.
No es un menú de «marque uno». **Entiende, responde y vende.**”

## 2 · Bienvenida  (00:45 – 01:15)
[CÁMARA]
“Bienvenidos al Día 7. Desde hoy empiezan los proyectos de verdad, de los que te hacen invertir y ganar dinero.
Y lo vas a tener funcionando en esta misma clase, sin escribir el código desde cero.
Al final, le vas a escribir desde tu celular y te va a responder tu propio agente.”

## 3 · Así se construye hoy  (01:15 – 02:30)
[PANTALLA] El repositorio de BizzGrowth en GitHub; luego las tres piezas del agente
“Primero, cómo se trabaja hoy de verdad.
Nadie construye una casa desde los cimientos si puede comprar una bien hecha y remodelarla a su gusto. Con el software pasa igual: tomas un proyecto que ya funciona y lo adaptas a tu negocio.
Para eso te dejamos uno listo en GitHub, el agente de WhatsApp de BizzGrowth, gratis y en español.
Tiene tres piezas:
- **WhatsApp**, la conexión oficial de Meta: por ahí llegan y salen los mensajes.
- **El cerebro**, una IA que conectas con tu **API key**. Tú eliges el proveedor: OpenAI, Gemini o el que prefieras, y pagas solo lo que usas.
- **Tu panel**, donde ves cada conversación, cada cliente y le enseñas al agente sobre tu negocio.”

## 4 · Clonar y arrancar  (02:30 – 03:45)
[PANTALLA] VS Code: la terminal clonando el repo, el archivo .env.local y el panel abriéndose
“Clonar es traer ese proyecto a tu computador. Una línea en la terminal y ya es tuyo.
Después, un archivo con tus llaves: qué proveedor de IA usas, tu API key y la clave para entrar al panel.
Lo arranco… y aquí está: mi panel.
Antes de tocar WhatsApp, lo pruebo aquí mismo, en el simulador. Le escribo como si fuera un cliente y responde. Y mira la derecha: va anotando solo el nombre, el correo y lo que quiere el cliente.”
(Nota: los comandos y el archivo .env.local van en la descripción. La API key no se muestra en cámara.)

## 5 · Hacerlo tuyo  (03:45 – 05:00)
[PANTALLA] El panel en Agente; luego Claude Code haciendo un cambio y el resultado en Probar
“Ahora lo vuelvo mío. El agente viene con una pastelería de ejemplo, y yo lo cambio por mi negocio.
Lo más rápido es aquí, en **Agente**: qué vendo, mis precios, mi horario y cómo hablo. Guardo, y el agente ya responde con eso.
Y para los cambios de fondo le pido ayuda a Claude Code:”
> “Cambia el color principal del panel por el de mi marca y, además de nombre y correo, que el agente pregunte la ciudad del cliente y la muestre en la tabla de Clientes.”
“Lo vuelvo a probar en el simulador y ya pregunta la ciudad.
Eso es editar un proyecto: no empiezas de cero, le das **tu forma**.”
(Nota: Dayanne elige con qué negocio lo adapta en vivo, el suyo o uno de ejemplo. El color y el dato extra se pueden cambiar por otros.)

## 6 · Momento wow: tu agente en WhatsApp  (05:00 – 06:30)
[PANTALLA] Meta for Developers, el panel en Conexión y el celular recibiendo la respuesta
“Y ahora lo importante: conectarlo a WhatsApp de verdad.
En Meta creas una app de WhatsApp y copias tres datos al archivo de llaves. El panel te muestra la dirección exacta que tienes que pegar en Meta, y con eso quedan conectados.
Tomo mi celular, le escribo al número… y en segundos me responde mi agente. Con mis precios, como hablo yo.
Ahora le escribo: «quiero hablar con una persona». El agente se despide, se pone en pausa y en el panel me avisa que este cliente me necesita.
Le respondo desde el panel… y le llega al celular.
**Tu agente atiende, y tú entras cuando vale la pena.**”
(Nota: crear la app de Meta y verificar el número se hace antes de grabar; en cámara solo se muestra dónde está cada dato. Pasos completos en la guía del Día 7.)

## 7 · Reto y cierre  (06:30 – 07:15)
[CÁMARA]
“Tu reto de hoy: clona el agente, cámbialo por la información de tu negocio y pruébalo en el simulador. Si te animas, conéctalo a WhatsApp.
Comparte la captura de la primera conversación con tu agente usando **#Día7**.
Mañana, en el **Día 8**, le damos voz: creas tu **agente de voz**, uno que contesta llamadas.
Tu negocio ya no duerme. **Tu agente responde por ti.**”

# Texto para la descripción del video
Día 7 del AI Challenge: clona el agente de WhatsApp de BizzGrowth, adáptalo a tu negocio y conéctalo a la API oficial de WhatsApp.
1. **El proyecto (gratis y en español):** https://github.com/Bizzgrowth/agente-whatsapp
2. **Clonar y arrancar:**
```
git clone https://github.com/Bizzgrowth/agente-whatsapp.git
cd agente-whatsapp
npm install
cp .env.example .env.local
npm run dev
```
3. **Tu archivo .env.local (lo mínimo para empezar):**
```
IA_PROVEEDOR="gemini"
IA_API_KEY="tu-api-key"
PANEL_CLAVE="una-clave-larga"
```
4. **Dónde sacar la API key:** Gemini (tiene capa gratuita) en aistudio.google.com/apikey, u OpenAI en platform.openai.com/api-keys.
5. **Conectar WhatsApp:** crea la app en developers.facebook.com/apps con el caso de uso "Connect with customers through WhatsApp". La guía paso a paso está en el repo, en docs/conectar-whatsapp.md.
6. **El prompt de la clase:**
```
Cambia el color principal del panel por el de mi marca y, además de nombre y correo, que el agente pregunte la ciudad del cliente y la muestre en la tabla de Clientes.
```
**Importante:** Meta no permite asistentes de IA de uso general en WhatsApp Business; este agente es para atender clientes de tu negocio.
**Reto del día:** clona el agente, adáptalo a tu negocio y comparte la primera conversación con #Día7.
