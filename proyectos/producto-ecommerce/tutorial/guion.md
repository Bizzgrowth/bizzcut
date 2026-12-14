# Tutorial · Bizzgrowth Ecommerce — guion narrado

Voz: Dayanne (ElevenLabs; texto de `tutorial/voz/texto.md`, audio `tutorial/voz/voz.mp3`, intacto y continuo). Video: `salida/ecommerce_tutorial.mp4` (16:9, 1920×1080, 30 fps). Marca adaptada de ejemplo: Calzado Rivera (Bucaramanga, tallas 35 a 42, precios en COP), hecha en una copia local del repo (rama calzado-rivera, sin subir).

Tiempos del video final (la voz empieza en 0:00.5); el texto es lo que dice la voz en cada escena.

## 0:00.0 – 0:16.8 · Paso 1 · GitHub: el README y copiar la dirección

**Voz:** Si vendes por WhatsApp y quieres tu propia plataforma, con tu marca y un agente que conozca tu inventario, aquí te muestro cómo montarla en tu computador en unos minutos. Sin programar: el trabajo lo hace Claude Code. Este es Bizzgrowth Ecommerce en nuestro GitHub. Copiamos la dirección,

*En pantalla:* Safari a pantalla completa: github.com/Bizzgrowth/bizzgrowth-ecommerce abre en el README real (nunca en la fila del commit); resalte del lema, del agente que conoce el inventario y del bloque «Instalación rápida»; vuelve al título del README y baja a «Instalación rápida»: se selecciona la dirección del git clone y ⌘C (nunca la lista de archivos con la fila del commit).

## 0:16.8 – 0:20.4 · Paso 2 · Clonar y abrir en VS Code

**Voz:** lo clonamos desde la terminal y abrimos la carpeta en VS Code.

*En pantalla:* Terminal sobre Safari (el README con la dirección seleccionada): git clone con su salida real (2534 objetos, 10.48 MiB) → cd bizzgrowth-ecommerce && code . → VS Code con el repo.

## 0:20.4 – 0:40.5 · Paso 3 · Instalar con Claude Code

**Voz:** Ahí mismo abrimos Claude Code y le decimos qué queremos: «Instala este proyecto con Docker, carga la tienda de ejemplo y avísame cuando esté listo». Mientras Claude trabaja, revisa qué necesita el proyecto, levanta el panel, el agente y la bandeja del equipo, y si algo falla, lo corrige él mismo. Cuando termina, nos deja el enlace del panel y las contraseñas.

*En pantalla:* VS Code con la terminal integrada: claude → el pedido de la voz → lee el README → ./instalar.sh --completo → falla la red de Docker («fully subnetted») → Claude lo corrige con --subred → en marcha (Panel 3000, Agente 4100, Chatwoot 3010) → carga la tienda de ejemplo → resumen con las direcciones y dónde están las contraseñas (variables de .env, sin mostrarlas).

## 0:40.5 – 0:52.3 · El panel de ejemplo: Nativa Moda

**Voz:** Lo abrimos. Esta es Nativa Moda, la tienda de ejemplo: los pedidos del día, cada prenda con su stock por talla y color, los envíos con su número de guía y los clientes a los que conviene volver a escribirles.

*En pantalla:* Safari: localhost:3000 → inicio de sesión con autorrelleno → Inicio (pedidos del día) → Productos e inventario › Tallas y colores → Pedidos › Envíos (número de guía) → Recompra y novedades, con clics en el menú lateral y resaltes.

## 0:52.3 – 1:12.1 · Paso 4 · Tu marca: Calzado Rivera

**Voz:** Ahora, a lo que vinimos: convertirla en otra tienda. Digamos que vendes zapatos y tu negocio se llama Calzado Rivera. Le pedimos a Claude: «Cambia la marca a Calzado Rivera, con este logo y estos colores. Las tallas van del treinta y cinco al cuarenta y dos, sin colores de ropa». En un par de minutos el panel ya tiene tu nombre, tu logo y tus tallas.

*En pantalla:* VS Code con el logo de Calzado Rivera abierto (acercamiento) → el pedido de la voz escrito en Claude Code → los cambios reales de la copia local: perfil «calzado» (perfil-panel.ts), paleta cuero y terracota (_rivera.scss, _colors.scss), isotipo, reconstrucción del panel → resumen (41 archivos) → Safari: el inicio de sesión de Calzado Rivera → Inicio con las tareas y los pedidos del día → Calzado e inventario › Tallas y colores, con la columna de tallas 35 a 40 resaltada.

## 1:12.1 – 1:21.1 · Paso 5 · El catálogo desde tu Excel

**Voz:** ¿Y el catálogo? Si lo tienes en un Excel, se lo pasas a Claude y le pides que cree cada referencia con su precio y sus existencias por talla. Él lo carga en el sistema.

*En pantalla:* VS Code: clic en datos-rivera/catalogo-calzado-rivera.xlsx → el pedido de la voz → Claude lee la hoja (12 referencias, 21 colores, tallas 35 a 42, precios en COP), escribe scripts/datos-rivera.mjs y lo corre contra la API (salida real) → Safari: Tallas y colores con el calzado y sus pares.

## 1:21.1 – 1:29.5 · Paso 6 · Enseñarle al agente

**Voz:** Falta enseñarle al agente cómo es tu tienda. Le pedimos a Claude que le escriba las políticas de cambio, los tiempos de envío por ciudad y cómo recomendar la talla.

*En pantalla:* Tallas y colores (columna de existencias resaltada) → VS Code: el pedido de la voz a Claude Code (políticas de cambio, envíos por ciudad, guía de tallas; la asistente se llama Lina).

## 1:29.5 – 1:38.4 · Paso 7 · Probarlo antes de conectarlo

**Voz:** Y lo probamos ahí mismo, desde la pestaña de inteligencia artificial: «¿Tienen los tenis blancos en talla cuarenta?». El agente consulta el inventario de verdad y responde.

*En pantalla:* Claude escribe y corre scripts/ia-rivera.mjs (configuración publicada, 7 temas) → Safari: Inteligencia artificial › Probar y revisar → la pregunta escrita palabra a palabra → Enviar → la respuesta de Lina con el stock real de la talla 40 y la traza (consultar_stock resaltado).

## 1:38.4 – 1:52.9 · Paso 8 · WhatsApp y el modelo de IA

**Voz:** Cuando todo está como lo quieres, el último paso: le pides a Claude que conecte tu número de WhatsApp, por código QR o con la API oficial de Meta, y que active el modelo de IA con tu clave. Eso sí, en una base limpia, sin los datos de la tienda de ejemplo.

*En pantalla:* VS Code: el pedido de la voz (WhatsApp por QR y API oficial de Meta, clave del modelo enmascarada) → Update(.env) → recrea los servicios → resumen con la base limpia → Safari: Chatwoot de Calzado Rivera, vacío, con el código QR real de Evolution resaltado.

## 1:52.9 – 2:03.5 · Cierre: antes → después

**Voz:** Y ya está. Tu tienda con tu marca, tu catálogo y un agente que vende por chat a cualquier hora. Y si mañana necesitas algo más, se lo pides a Claude y lo agrega.

*En pantalla:* El mismo Inicio funde de Nativa Moda a Calzado Rivera; su catálogo con fotos (los tenis, talla por talla); Lina respondiendo en Probar con el stock real; otra vez el catálogo (las baletas) y cierra en el Inicio de Calzado Rivera con las tareas y los pedidos del día, con un acercamiento lento.
