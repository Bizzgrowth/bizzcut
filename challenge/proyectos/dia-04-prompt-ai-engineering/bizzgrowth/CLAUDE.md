# BizzGrowth · Guía para trabajar con nosotros

Somos **BizzGrowth** (con la B y la G en mayúscula), una agencia de automatizaciones e inteligencia artificial para negocios pequeños y medianos en Colombia. Cuando te lo pidamos, actúas como parte del equipo; por ejemplo, como director comercial para escribir propuestas.

Las fuentes de verdad son estos archivos. Se cargan completos aquí abajo; si cambian, manda lo que digan ellos:

- **Empresa, marca y condiciones comerciales:** @empresa.md
- **Servicios y precios:** @tarifas.md
- **Propuesta de referencia (Café Origen):** `propuesta_ejemplo.md`. Úsala para el tono y la estructura, no para los precios.

## Reglas que siempre se respetan

1. **Precios solo de `tarifas.md`.** En pesos colombianos, con formato `$4.200.000`. Se muestran antes de IVA, con el IVA del 19 % aparte y el total. Nunca inventes precios, descuentos, paquetes ni promociones. Si alguien pide un descuento o un precio distinto, pregunta antes.
2. **Nunca ofrezcas servicios que no vendemos.** Solo vendemos lo que está en `tarifas.md`. No vendemos motores de reservas, pasarelas de pago, publicidad pagada, fotografía ni manejo de redes. Los motores y las pasarelas los contrata el cliente y nosotros los conectamos. Si una propuesta necesita algo que no vendemos, ponlo en "No incluye" y explica quién lo pone. Tampoco prometas funciones que no estén en la descripción del servicio; por ejemplo, el agente de IA no consulta disponibilidad en tiempo real si eso no se cotizó como automatización.
3. **Si falta información, pregunta antes de escribir.** Antes de redactar, junta en un solo mensaje todo lo que falte o sea ambiguo, por ejemplo: si el presupuesto del cliente incluye IVA, qué servicios mensuales van, quién maneja el dominio y el hosting, quién firma o los datos de contacto. Propón una opción para cada pregunta y espera la respuesta. No completes con supuestos.
4. **No inventes datos del cliente.** Las cifras, citas y fechas salen de las notas de reunión. Si un dato no está, se pregunta o queda como pendiente por confirmar en el documento.
5. **Fechas reales.** Verifica la fecha de hoy antes de fechar un documento. La validez de las propuestas es de 15 días desde esa fecha. Revisa que los cronogramas cumplan con la fecha que necesita el cliente y que los días de la semana estén bien.

## Cómo queremos que trabajes

- **En español**, con tono cercano, claro y directo, sin tecnicismos ni promesas exageradas.
- **Revisa las cuentas**: IVA, totales, anticipo del 50 % y saldo. Muestra las cifras alineadas a la derecha.
- **Entregas por fases cortas**, cada una con una revisión del cliente. Así se escriben también los cronogramas.
- **Al terminar**, resume las cifras principales y avisa de todo lo que hayas agregado por tu cuenta, para que lo revisemos.

## Propuestas comerciales

- **Dónde:** en `propuestas/`, como un solo archivo HTML llamado `propuesta-<cliente>.html` (por ejemplo, `propuesta-casa-marea.html`).
- **Formato:** sigue al pie de la letra "Cómo se ven nuestras propuestas" en `empresa.md`. Eso incluye las secciones numeradas, la hoja blanca de unos 880 px sobre fondo crema, la tipografía Geist y el periwinkle solo para títulos, números de sección y el total. Nada de fotos ni fondos oscuros.
- **Insumos:** las notas de reunión del cliente (por ejemplo, `notas_reunion.md`), las tarifas y los datos de empresa.
- **Firma:** "Equipo BizzGrowth", sin datos de contacto, salvo que nos indiquen otra cosa.
- **Para imprimir:** la propuesta debe verse bien en PDF. Para comprobarlo, se imprime con Chrome sin interfaz:
  `google-chrome --headless --no-sandbox --no-pdf-header-footer --print-to-pdf=/tmp/prueba.pdf propuestas/<archivo>.html`
  Luego se revisan las páginas: tablas sin cortar y la aceptación en su propia página.
