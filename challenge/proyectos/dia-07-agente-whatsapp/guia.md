# Día 7 · Crea tu propio agente de WhatsApp: guía de trabajo

## 1 · Qué vamos a usar
El proyecto base es un agente de WhatsApp con IA y panel web, ya en español y publicado por BizzGrowth para que cualquiera lo clone:
- **Repositorio de la clase:** https://github.com/Bizzgrowth/agente-whatsapp
- **De dónde sale:** está basado en https://github.com/vaotees/whatsapp-ai-assistant (licencia MIT, de Estevão Marques). Venía en portugués, atado a Claude y a una base de datos en la nube. Lo rehicimos en español, con cualquier proveedor de IA y sin cuentas extra.
- **Licencia:** MIT. Se puede usar, modificar y vender, siempre que se deje el aviso de licencia.
Así se trabaja hoy en día: no se arranca de cero. Se toma un proyecto que ya funciona y se adapta.

## 2 · Qué hace el agente
1. Responde el WhatsApp del negocio solo con la información que le das: productos, precios, horario y reglas.
2. Durante la conversación consigue el nombre, el correo y lo que quiere cada cliente. Con los tres datos, el cliente pasa a **Calificado**.
3. Si el cliente pide una persona, el agente se pone en pausa y avisa. Se responde desde el panel y el mensaje le llega por WhatsApp.
4. Trae un panel con seis pantallas: Resumen, Conversaciones, Clientes, Agente (la información del negocio), Probar (un simulador) y Conexión.
5. Funciona con la **API key del proveedor que elijas**: OpenAI, Gemini, Anthropic, OpenRouter, Groq o un modelo local con Ollama.

## 3 · Lo que hay que tener antes de grabar
- Node.js 22.13 o más reciente: https://nodejs.org
- Git: https://git-scm.com
- VS Code con Claude Code, como en los días anteriores.
- Una API key de IA. Las más fáciles: **Gemini**, que tiene capa gratuita (https://aistudio.google.com/apikey), u **OpenAI** (https://platform.openai.com/api-keys).
- Una cuenta de Facebook para crear la app de Meta: https://developers.facebook.com
- El celular con WhatsApp a mano, para verificar el número y probar.
- cloudflared instalado para el túnel. En Mac: brew install cloudflared.
(Nota: crear la app de Meta y verificar el número toma unos minutos y pide códigos al celular. Conviene hacerlo antes de grabar y en cámara solo mostrar dónde está cada dato.)

## 4 · Paso a paso en la clase
**Paso 1 · Clonar el repo.**
```
git clone https://github.com/Bizzgrowth/agente-whatsapp.git
cd agente-whatsapp
npm install
```
**Paso 2 · Crear el archivo de claves.** Copiar .env.example como .env.local y llenar el proveedor, la API key y la clave del panel:
```
cp .env.example .env.local
```
```
IA_PROVEEDOR="gemini"
IA_API_KEY="la-api-key"
PANEL_CLAVE="una-clave-larga"
```
**Paso 3 · Arrancar.**
```
npm run dev
```
Se abre http://localhost:3000. Se entra con el usuario admin y la clave del panel.
**Paso 4 · Probar sin WhatsApp.** En **Probar**, escribir como si fueras un cliente. A la derecha se ve en vivo lo que el agente va entendiendo: nombre, correo, interés y estado.
**Paso 5 · Conectar WhatsApp.** Ver el bloque 6 de esta guía.
**Paso 6 · Escribirle al número desde el celular.** El agente responde y la conversación aparece en **Conversaciones**.

## 5 · Cómo hacerlo tuyo (la parte de editar)
**Lo rápido, sin código:** en **Agente** se cambia la información del negocio. Desde el siguiente mensaje el agente responde con eso.
**Lo de fondo, con Claude Code:** el repo trae un archivo CLAUDE.md que le explica a Claude cómo está hecho el proyecto, así que se le puede pedir cambios en español. Prompts que funcionan bien en cámara:
> “Cambia el negocio de ejemplo por el mío: [nombre], vendo [productos y precios], atiendo [horario] en [ciudad]. Que hable de tú, cercano y con frases cortas.”
> “Cambia el color principal del panel por el de mi marca, #7c3aed, y en la barra lateral pon el nombre de mi negocio.”
> “Además de nombre y correo, que el agente pida la ciudad y el presupuesto, y muéstralos en la tabla de Clientes.”
> “Agrega una regla: si alguien pregunta por envíos fuera de la ciudad, que pida la dirección y avise a una persona.”
(Nota: después de cada cambio, mostrar el resultado en Probar. Así se ve en vivo que el agente cambió.)

## 6 · Conectar WhatsApp de verdad
La guía completa está en el repo, en docs/conectar-whatsapp.md. Estos son los pasos:
1. Crear la app en https://developers.facebook.com/apps → **Create App** → caso de uso **Connect with customers through WhatsApp**.
2. En **WhatsApp → API Setup**: **Generate access token** da WHATSAPP_ACCESS_TOKEN (dura 24 horas); el **Phone number ID** es WHATSAPP_PHONE_NUMBER_ID; y en **To** se agrega y verifica el número propio.
3. En **App settings → Basic → App secret** está WHATSAPP_APP_SECRET.
4. Inventar una palabra para WHATSAPP_VERIFY_TOKEN.
5. Poner las cuatro variables en .env.local y reiniciar el servidor.
6. Abrir el túnel en otra terminal con cloudflared tunnel --url http://localhost:3000 y entrar al panel con la dirección https que entrega.
7. En el panel, **Conexión** muestra la Callback URL y el Verify token. En Meta, en **WhatsApp → Configuration → Webhook**, pegar los dos valores, dar **Verify and save** y suscribirse a **messages**.
8. Escribirle al número de prueba desde el celular.
(Nota: la dirección del túnel cambia cada vez que se abre. Si se cierra entre tomas, hay que actualizarla en Meta.)

## 7 · Cuánto cuesta y qué hay que saber
- **La IA** se paga por uso al proveedor elegido. Una conversación cuesta centavos, y Gemini tiene capa gratuita para probar.
- **WhatsApp:** el número de prueba de Meta es gratis. Este agente responde dentro de las 24 horas a quien le escribió; escribirle primero a alguien exige plantillas aprobadas, que se cobran. Precios actuales: https://developers.facebook.com/docs/whatsapp/pricing
- **Políticas de Meta:** desde el 15 de enero de 2026 no se permiten asistentes de IA de uso general (tipo ChatGPT) en WhatsApp Business. Sí se permiten agentes al servicio de un negocio (atención, ventas, reservas), que es justo lo que es este proyecto.
- **Para producción** hace falta un servidor siempre encendido, un token permanente de Meta (System user) y un número propio. Eso se ve en el Día 19.

## 8 · Evidencias y enlaces
- Repositorio de la clase: https://github.com/Bizzgrowth/agente-whatsapp
- Proyecto original (MIT): https://github.com/vaotees/whatsapp-ai-assistant
- Guía oficial de Meta, WhatsApp Cloud API: https://developers.facebook.com/documentation/business-messaging/whatsapp/get-started
- Panel de apps de Meta: https://developers.facebook.com/apps
- Token permanente (System users): https://business.facebook.com/latest/settings
- API key de Gemini: https://aistudio.google.com/apikey
- API key de OpenAI: https://platform.openai.com/api-keys
- API key de Anthropic: https://console.anthropic.com/settings/keys
- API key de OpenRouter: https://openrouter.ai/keys
- API key de Groq: https://console.groq.com/keys
- Ollama (modelos en el computador, sin API key): https://ollama.com/download
- Túnel cloudflared: https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/do-more-with-tunnels/trycloudflare/
**Probado antes de entregar:** el proyecto compila; el webhook verifica la firma de Meta e ignora los mensajes repetidos; el agente responde y califica clientes; y la pausa para atención humana funciona. Las pruebas se hicieron con un modelo local y con avisos de WhatsApp simulados con firma real. La conexión con un número real de WhatsApp necesita la cuenta de Meta de quien graba.
