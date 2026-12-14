# Rediseño visual de Bizzgrowth Estética (pedido de Dayanne)

## Qué se pide
Que **toda la plataforma** (el panel del CRM en `repo/frontend-crm`) se vea como la referencia de Dayanne. No solo la página de Inicio: login, menú, Agenda, Clientas, Tratamientos, Paquetes, Pagos y señas, Seguimiento, Campañas, Inteligencia artificial, diálogos, tablas, formularios y toasts.

- **Lo que cambia:** el aspecto.
- **Lo que no cambia:** las funciones, los datos, las rutas y los textos de negocio.

**Referencia:** `referencia_dayanne.jpeg` (dashboard 1440×900 exportado al doble) y la especificación escrita de abajo.

**No tomarlo literal: analizarlo.** La referencia define un lenguaje visual (tokens, componentes, densidad, jerarquía) que hay que llevar a todo el panel de forma coherente.

## Conflicto de color: manda la imagen
La especificación escrita dice acento **coral** (#FF8A5B / #F26D8A), pero la imagen que Dayanne mandó como "así quiero que luzca" usa **azul**.

Se toma la imagen como fuente de verdad del color. La escala de la imagen:
- Botones, logo, línea principal, barras y estado activo: azul ~#3B82F6. Se ve en degradado de #2F6FE4 a #6AA8FF (logo, botón "Hecha", "Crear campaña", "Tomar conversación").
- Activo del menú: fondo azul muy claro #EEF4FF.
- Cajas "Sugerido por IA": fondo #EEF4FF con texto azul.

El resto de la paleta sí coincide con el texto:
- Teal #3FB9C9, ámbar #F0A93E, verde #4FBF87, morado #9A6CF0 para anillos y estados.
- Texto #2E3140, secundario #8B8E9B.

Deja el acento en **una sola variable/token**, para poder cambiar a coral en un minuto si Dayanne lo pide.

## Especificación escrita por Dayanne (resumen fiel)
- **General:** dashboard claro y aireado.
  - Fondo blanco frío/cálido muy suave, con manchas de degradado muy suaves. En la imagen se ven azuladas y lavanda; el texto dice rosa, durazno y lavanda; sigue la imagen.
  - Tarjetas de vidrio: blanco semitransparente, backdrop-filter blur 18–20px, radio 18–22px, borde blanco fino y sombra 0 8px 30px muy suave.
- **Tipografía:** Inter en todo.
  - Saludo: 26–28 px, negrita.
  - Títulos de tarjeta: 15 px, semibold.
  - Números de KPI: 28–30 px, negrita.
  - Secundario: 12–13 px, gris #8B8E9B.
- **Íconos:** de línea (Lucide), trazo 1.75.
- **Barra lateral:** flotante, como tarjeta de vidrio vertical, solo íconos (~64 px).
  - Logo cuadrado con la "A" arriba y avatar abajo.
  - Grupos separados por divisores. Activo con fondo de acento muy claro.
  - Al ser solo íconos, **tooltips** con el nombre del módulo.
- **Encabezado:**
  - Saludo y, debajo, una línea con la fecha, el negocio y "con Bizzgrowth CRM".
  - A la derecha: buscador en píldora, píldora "Agente IA activo" (punto verde y chips de canal), idioma, campana y avatar.
- **Inicio:**
  - 5 KPIs con anillo de progreso de color y un ícono al centro.
  - Fila media: gráfica de líneas suaves (IA en acento, con relleno degradado; equipo en gris), medidor semicircular de tasa de confirmación con caja "Sugerido por IA", y "Agente IA · en vivo" con conversaciones y el botón "Tomar conversación".
  - Fila inferior: barras por canal, tratamientos más pedidos con barras de progreso, citas de hoy con estado y línea de tiempo de actividad del agente.
- **Componentes:**
  - Primario: relleno de acento con sombra del mismo color.
  - Secundario: blanco con borde fino. Radios de 9 a 12.
  - Etiquetas de estado: píldoras pastel con el texto del mismo color, más oscuro.
  - Avatares: iniciales sobre pastel, sin fotos.

## Cómo hacerlo bien (no literal)
- **Inicio:** se rehace con la estructura de la referencia, pero con **datos reales del CRM** (los endpoints que ya existen: citas de hoy, por confirmar, señas pendientes, conversaciones, leads, tratamientos, tareas).
  - Si la referencia muestra algo que el CRM no puede calcular, usa el equivalente real más cercano o quita la tarjeta. **Nunca números inventados.**
  - Sin el pie "Datos de ejemplo · maqueta de diseño".
- **El resto de páginas** recibe el mismo lenguaje: fondo, vidrio, tipografía, botones, píldoras, tablas aireadas, anillos donde haya KPIs e íconos Lucide.
- **Lo que no tiene tarjeta en la referencia** (tablas, formularios, diálogos, calendario, kanban, Chatwoot embebido, toasts) se diseña con ese mismo sistema para que se vea de la misma familia.
- **Nada de AI Challenge:** sin paleta crema, sin láminas.
- **Legibilidad primero:** contraste AA y textos de 12 px como mínimo.
- **Responsivo:** que no se rompa a 1280 px de ancho ni en pantallas grandes.
