# Día 3 · Skills y Agentes

## 1 · Gancho  (00:00 – 00:50)
[CÁMARA]
“¿Cuánto tiempo se te va cada mes haciendo facturas? Buscas los datos del cliente, miras qué número sigue, sacas el IVA, la retención…
Y si se lo pides a tu IA, hoy te queda perfecta y mañana te cambia el formato, se inventa un precio o se salta un impuesto.
Y una factura mal hecha no se borra: se anula. Y quedas mal con tu cliente.
Hoy eso se acaba. Hoy le enseñas a tu IA a facturar **a tu manera, siempre igual**, y le pones a alguien que revise cada factura antes de que salga.”

## 2 · Bienvenida  (00:50 – 01:30)
[CÁMARA]
“Bienvenido al Día 3. Ya tienes tu stack, y ayer conectaste tu IA con tu correo y tu calendario.
Hoy construimos algo que usa cualquier empresa: un sistema de facturación. Le dices a quién le facturas y qué, y arma la factura con tus datos y tus tarifas. Antes de que salga, un auditor la revisa.
Y lo adaptas a tu negocio en minutos.”

## 3 · Skills y Agentes en 1 minuto  (01:30 – 03:00)
[PANTALLA] La cocina de Clawd: la receta de la casa en la pared y un ayudante que prueba antes de servir
“Volvamos a nuestra cocina:
- **Una skill** es la receta de la casa. Está escrita, el chef la sigue paso a paso y el plato sale igual hoy, mañana y dentro de un mes.
- **Un agente** es un ayudante de cocina con una sola tarea. Por ejemplo, probar todo antes de que salga a la mesa. Tiene sus propias instrucciones y no se distrae con lo demás.
En tu facturación es igual. La skill es **cómo se hace una factura en tu empresa**. El agente es **el auditor** que la revisa antes de enviarla.
Y ninguno de los dos es código: los dos se escriben en español, como se lo explicarías a una persona nueva en tu equipo.”

## 4 · El proyecto de hoy  (03:00 – 04:15)
[PANTALLA] VS Code con la carpeta de Nodo Digital: empresa.md, clientes.csv, tarifas.md y el registro de facturas
“Para el ejemplo usamos una agencia digital: Nodo Digital. Cada mes les factura a sus clientes el mantenimiento de su web, el manejo de sus redes y las horas de soporte.
En su carpeta hay cuatro archivos, los mismos que tiene cualquier empresa:
1. **Los datos de la empresa**, con su NIT y su resolución de facturación.
2. **Sus clientes**, con sus datos, su plazo de pago y si le hacen retención.
3. **Sus tarifas**, con las reglas: IVA del 19% y retención del 4% para los clientes que la aplican.
4. **El registro** de las facturas que ya emitió.
Si tienes empresa, usa tus datos. Si no, copia estos archivos de la descripción y sigue conmigo.”

## 5 · Crea tu primera skill  (04:15 – 06:30)
[PANTALLA] Claude Code dentro de VS Code: el prompt y el archivo de la skill creándose
“No tienes que escribirla a mano. Se la pides a Claude:”
> “Crea una skill llamada facturar. Cuando te pida facturarle a un cliente, toma sus datos de clientes.csv, los precios y las reglas de tarifas.md y los datos de mi empresa de empresa.md. Usa el número de factura que sigue, calcula el IVA, la retención y el total a pagar, y guarda la factura como una página profesional en la carpeta facturas. Al final, anótala en el registro.”
“Mira lo que hizo: creó una carpeta nueva y, adentro, un archivo con las instrucciones.
Ábrelo. Es una receta en español con dos partes:
1. **El nombre y cuándo usarla.** Esta parte es clave: con ella tu IA sabe sola en qué momento aplicarla.
2. **Los pasos**, en orden, como se los explicarías a alguien que acaba de entrar a tu empresa.
Si algo no te gusta, lo cambias ahí mismo, como cualquier documento.”
(Nota: zoom a la descripción de la skill mientras dice “tu IA sabe sola en qué momento aplicarla”.)

## 6 · Pruébala  (06:30 – 08:00)
[PANTALLA] El pedido, la skill en uso y la factura abierta en el navegador
“Ahora le pides una factura, sin explicarle nada más:”
> “Factura a Clínica Sonríe la gestión de redes de octubre y 3 horas de soporte.”
“Fíjate: no le di el NIT, ni el número de factura, ni los porcentajes. Entendió que era una factura, usó la skill y siguió los pasos.
Tomó los datos del cliente, puso el número que sigue y calculó el IVA. Como este cliente aplica retención, también la descontó. Te dice el neto que vas a recibir y la fecha de vencimiento, y la dejó anotada en el registro.
Y si mañana le pides otra, sale **con el mismo formato y las mismas reglas**.
Si en tu país la factura es electrónica, como en Colombia con la DIAN, te queda lista y revisada para pasarla a tu sistema de facturación.”

## 7 · Crea tu agente auditor  (08:00 – 09:45)
[PANTALLA] Claude Code creando el agente auditor y su archivo de instrucciones
“Ahora sumamos un ayudante. Se lo pides igual que la skill:”
> “Crea un agente llamado auditor. Antes de enviar una factura, revisa que el número sea el que sigue y esté dentro de mi resolución, que los datos del cliente coincidan con clientes.csv, que los precios y los impuestos estén bien según tarifas.md y que no le esté cobrando dos veces lo mismo a un cliente. Solo puede leer, no cambia nada. Si encuentra un problema, me lo dice claro y corto.”
“Esto es lo que hace especial a un agente:
- **Trabaja aparte.** No carga con todo lo que ya hablaste, así que revisa con ojos frescos.
- **Tiene una sola tarea.** Auditar, y nada más.
- **Tiene permisos limitados.** Este solo puede leer: revisa, pero no toca.”

## 8 · Momento wow: todo junto  (09:45 – 11:45)
[PANTALLA] Factura nueva, reporte del auditor y factura corregida
“Ahora la prueba de verdad:”
> “Factura a Ferretería El Tornillo el mantenimiento web de octubre y la renovación del hosting. Después pásasela al auditor.”
(Nota: dejar correr y cortar en edición a la factura y al reporte del auditor.)
“La skill armó la factura y el auditor la frenó. Los datos, los precios y los impuestos estaban bien, pero el mantenimiento de octubre ya se lo habías facturado a principio de mes. **Le ibas a cobrar dos veces lo mismo.**
Ese es justo el error que termina en una llamada incómoda del cliente y en una nota crédito.
Le respondes con una frase, “quita el mantenimiento y deja solo el hosting”, y listo: factura corregida, auditada y lista para enviar.
Una receta que se sigue siempre igual y un auditor que revisa. **Eso ya no es un chat: es un equipo.**”

## 9 · Reto y cierre  (11:45 – 12:45)
[CÁMARA]
“Tu reto de hoy: elige un documento que haces cada semana o cada mes, como facturas, cotizaciones o informes. Conviértelo en una skill y crea un agente que lo revise. Comparte cuál elegiste con **#Día3**.
Mañana, en el **Día 4**, vemos **Prompt and AI engineering**: cómo pedirle las cosas a la IA para que te dé lo que quieres a la primera.
Hoy le enseñaste a tu IA a hacerlo a tu manera. **Se lo explicas una vez, y lo hace siempre igual.** Nos vemos mañana.”

# Texto para la descripción del video
Día 3 del AI Challenge: crea tu primera skill y tu primer agente en Claude Code con un sistema de facturación real.
1. **Datos de la empresa (empresa.md):**
```
# Nodo Digital S.A.S. · Datos de facturación

- **Razón social:** Nodo Digital S.A.S.
- **NIT:** 901.458.372-1
- **Dirección:** Calle 72 # 10-34, oficina 502, Bogotá D.C.
- **Teléfono:** +57 601 745 2210
- **Correo:** facturacion@nododigital.co
- **Régimen:** responsable de IVA

## Resolución de facturación
- **Resolución DIAN:** 18764072345891 del 15 de enero de 2026
- **Prefijo:** FE
- **Rango autorizado:** FE-0001 a FE-0500
- **Vigencia:** hasta el 15 de enero de 2028

## Pago
- Transferencia a Bancolombia, cuenta de ahorros 245-873190-12, a nombre de Nodo Digital S.A.S.
- Enviar el soporte de pago a facturacion@nododigital.co
```
2. **Clientes (clientes.csv):**
```
nit,dv,razon_social,contacto,correo,direccion,ciudad,plazo_dias,retencion
900123456,8,Clínica Sonríe S.A.S.,Laura Méndez,pagos@clinicasonrie.co,Carrera 15 # 93-60,Bogotá,30,si
830054291,1,Ferretería El Tornillo Ltda.,Jorge Ramírez,contabilidad@eltornillo.com.co,Avenida Boyacá # 68-21,Bogotá,15,no
901287645,0,Café Origen S.A.S.,Mariana Torres,admin@cafeorigen.co,Calle 85 # 12-09,Bogotá,30,si
800197268,4,Óptica Visión Clara S.A.S.,Ricardo Gómez,tesoreria@visionclara.co,Calle 140 # 11-45,Bogotá,30,si
900765310,6,Transportes Rápido Andino S.A.S.,Andrea Castillo,andrea@rapidoandino.co,Calle 13 # 68-90,Bogotá,0,no
```
3. **Tarifas y reglas (tarifas.md):**
```
# Nodo Digital · Tarifas y reglas de facturación

> Tarifas de ejemplo. Confirma las de tu empresa con tu contador.

## Servicios
| Código | Servicio | Precio antes de IVA |
|---|---|---|
| MW | Mantenimiento mensual del sitio web | $1.200.000 por mes |
| RS | Gestión de redes sociales | $1.800.000 por mes |
| SP | Soporte técnico | $95.000 por hora |
| HD | Hosting y dominio | $650.000 por año |
| LP | Diseño de landing page | $2.500.000 por proyecto |

## Impuestos
- **IVA:** 19% sobre el subtotal. Todos los servicios están gravados.
- **Retención en la fuente:** 4% del subtotal, solo si el cliente aplica retención (columna `retencion` de clientes.csv). Se descuenta del total a pagar; no cambia el IVA.
- Valores en pesos colombianos, sin decimales.

## Reglas
- Los servicios mensuales se facturan indicando el mes, por ejemplo: "Mantenimiento mensual del sitio web · octubre 2026".
- Total a pagar = subtotal + IVA − retención.
- Vencimiento = fecha de la factura + plazo de pago del cliente (en días).
- Numeración consecutiva: la que sigue al último número del registro, sin saltos ni repetidos.
```
4. **Registro de facturas (facturas/registro.csv):**
```
numero,fecha,nit_cliente,cliente,concepto,subtotal,iva,retencion,total_a_pagar,vencimiento,estado
FE-0136,2026-09-01,830054291,Ferretería El Tornillo Ltda.,Mantenimiento mensual del sitio web · septiembre 2026,1200000,228000,0,1428000,2026-09-16,pagada
FE-0137,2026-09-30,900123456,Clínica Sonríe S.A.S.,Gestión de redes sociales · septiembre 2026,1800000,342000,72000,2070000,2026-10-30,pendiente
FE-0138,2026-09-30,901287645,Café Origen S.A.S.,Diseño de landing page,2500000,475000,100000,2875000,2026-10-30,pendiente
FE-0139,2026-10-01,900765310,Transportes Rápido Andino S.A.S.,Soporte técnico · 6 horas,570000,108300,0,678300,2026-10-01,pagada
FE-0140,2026-10-01,901287645,Café Origen S.A.S.,Hosting y dominio · oct 2026 a sep 2027,650000,123500,26000,747500,2026-10-31,pagada
FE-0141,2026-10-01,830054291,Ferretería El Tornillo Ltda.,Mantenimiento mensual del sitio web · octubre 2026,1200000,228000,0,1428000,2026-10-16,pagada
FE-0142,2026-10-20,800197268,Óptica Visión Clara S.A.S.,Diseño de landing page,2500000,475000,100000,2875000,2026-11-19,pendiente
```
5. **Prompt para crear la skill:**
```
Crea una skill llamada facturar. Cuando te pida facturarle a un cliente, toma sus datos de clientes.csv, los precios y las reglas de tarifas.md y los datos de mi empresa de empresa.md. Usa el número de factura que sigue, calcula el IVA, la retención y el total a pagar, y guarda la factura como una página profesional en la carpeta facturas. Al final, anótala en el registro.
```
6. **Dónde queda la skill:** .claude/skills/facturar/SKILL.md
7. **Prompt para crear el agente** (también puedes escribir /agents en Claude Code):
```
Crea un agente llamado auditor. Antes de enviar una factura, revisa que el número sea el que sigue y esté dentro de mi resolución, que los datos del cliente coincidan con clientes.csv, que los precios y los impuestos estén bien según tarifas.md y que no le esté cobrando dos veces lo mismo a un cliente. Solo puede leer, no cambia nada. Si encuentra un problema, me lo dice claro y corto.
```
8. **Dónde queda el agente:** .claude/agents/auditor.md
**Importante:** los datos de Nodo Digital y las tarifas de IVA y retención son de ejemplo. Valida las de tu empresa con tu contador. Si facturas electrónicamente, emite la factura en tu sistema de facturación electrónica.
**Reto del día:** convierte un documento que haces cada semana o cada mes en una skill, crea un agente que lo revise y comparte cuál elegiste con #Día3.
