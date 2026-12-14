---
name: facturar
description: Genera una factura de Taller Norte para un cliente. Úsala cuando el usuario pida facturar, hacer o emitir una factura a un cliente (por ejemplo "factúrale a Café Alto Bonito el mantenimiento de octubre"). Lee clientes.csv, tarifas.md y empresa.md, asigna el consecutivo que sigue, calcula IVA, retención y total, guarda la factura como HTML en facturas/ y la anota en facturas/registro.csv.
argument-hint: <cliente> <servicio(s) y periodo>
---

# Facturar

Emite una factura de la empresa (datos en `empresa.md`) a un cliente de `clientes.csv`,
con los precios y reglas de `tarifas.md`. Todas las rutas son relativas a la raíz del proyecto.

## Paso 1 · Leer las fuentes (siempre, no uses valores memorizados)

Lee en la misma pasada:

- `empresa.md` → razón social, NIT, dirección, teléfono, correo, régimen, resolución DIAN, prefijo, rango autorizado, vigencia y datos de pago.
- `clientes.csv` → columnas `nit, dv, razon_social, contacto, correo, direccion, ciudad, plazo_dias, retencion`.
- `tarifas.md` → tabla de servicios (código, nombre, precio y unidad), porcentaje de IVA, porcentaje de retención y reglas.

El registro de facturas no se lee entero: para numerar basta con su última línea (Paso 5).
Esta skill factura lo que el usuario pide; no revisa el historial del cliente ni busca cobros repetidos. Esa revisión la hace el auditor antes de enviar.

## Paso 2 · Identificar al cliente

- Busca al cliente por razón social (coincidencia parcial, sin distinguir mayúsculas ni tildes) o por NIT.
- Si no hay coincidencia o hay más de una, detente y pregunta cuál es; no inventes clientes ni datos.
- Toma de la fila: NIT con dígito de verificación (`nit-dv`), razón social, contacto, correo, dirección, ciudad, `plazo_dias` y `retencion`.

## Paso 3 · Armar los ítems

Cada servicio que pide el usuario debe existir en la tabla de `tarifas.md`. Si no existe o no está claro cuál es, pregunta.

- **Descripción**: el nombre del servicio tal como está en la tabla. Para los servicios mensuales agrega el mes y el año: `Mantenimiento mensual del sitio web · octubre 2026`. Si el usuario no indica el mes, usa el mes actual y dilo en el resumen final.
- **Cantidad y unidad**: según la tarifa (meses, horas, años, proyecto). Si es por hora y el usuario no dice cuántas, pregunta.
- **Valor unitario**: el precio antes de IVA de la tabla. Si el usuario pide un precio distinto al de la tabla, úsalo pero menciónalo en el resumen.
- **Valor**: cantidad × valor unitario.
- Sigue el estilo de concepto del registro: `Soporte técnico · 6 horas`, `Hosting y dominio · oct 2026 a sep 2027`, `Diseño de landing page`.

## Paso 4 · Calcular (pesos colombianos, enteros, sin decimales)

```
subtotal       = suma de los valores de los ítems
iva            = redondear(subtotal × IVA%)            # IVA% viene de tarifas.md (hoy 19 %)
retencion      = redondear(subtotal × retención%)      # solo si retencion == "si"; si no, 0
total_a_pagar  = subtotal + iva - retencion
fecha          = la que diga el usuario; si no, la fecha de hoy (AAAA-MM-DD)
vencimiento    = fecha + plazo_dias                     # plazo 0 → vence el mismo día
```

Verifica la suma a mano antes de escribir nada. La retención no altera el IVA.

## Paso 5 · Número de factura

- Lee solo la última línea de `facturas/registro.csv` (no el archivo entero ni otras líneas), toma su número (columna `numero`, formato `PREFIJO-AAAA-NNNN`) y súmale 1. Conserva el prefijo y el relleno de cuatro dígitos: después de `FOL-2026-0016` sigue `FOL-2026-0017`.
- No dejes huecos ni repitas números. Si el usuario pide un número distinto, explícale que el consecutivo es obligatorio y usa el que sigue.
- Comprueba que el número esté dentro del rango autorizado y que la resolución siga vigente en la fecha de la factura; si no, detente y avisa.
- Si ya existe `facturas/<numero>.html`, no lo sobrescribas: revisa el registro y avisa de la inconsistencia.

## Paso 6 · Generar la página de la factura

- Lee la plantilla `plantilla.html` que está junto a este archivo y reemplaza cada marcador `{{...}}`. El bloque entre `{{#items}}` y `{{/items}}` se repite por ítem.
- Guarda el resultado como `facturas/<numero>.html` (por ejemplo `facturas/FOL-2026-0017.html`), en UTF-8.
- Formato de dinero en la página: `$1.428.000` (punto como separador de miles, sin decimales).
- Fechas en la página en formato largo en español: `28 de octubre de 2026`.
- Si el cliente no aplica retención, deja igual la fila de retención con `$0`, así la factura muestra cómo se llegó al total.
- Una sola página HTML autocontenida: sin recursos externos, sin JavaScript.

## Paso 7 · Anotar en el registro

Agrega una fila al final de `facturas/registro.csv`, en el mismo orden de columnas y con el mismo estilo:

```
numero,fecha,nit_cliente,cliente,concepto,subtotal,iva,retencion,total_a_pagar,vencimiento,estado
FOL-2026-0017,2026-10-30,901000001,Café Alto Bonito S.A.S.,Mantenimiento mensual del sitio web · octubre 2026,1200000,228000,48000,1380000,2026-11-29,pendiente
```

- `nit_cliente` sin dígito de verificación; fechas `AAAA-MM-DD`; montos enteros sin separadores ni símbolo.
- `concepto`: la descripción del ítem; si hay varios, únelos con ` + `. Si el concepto contuviera una coma, enciérralo entre comillas dobles.
- `estado`: `pendiente`, salvo que el usuario diga que ya está pagada.
- El archivo es UTF-8 sin BOM con saltos de línea LF y termina en salto de línea. Añade la fila con `Add-Content -Encoding utf8 -NoNewline` escribiendo la fila seguida de "`n", o con Edit, pero nunca reescribas el archivo entero ni cambies las filas anteriores.

## Paso 8 · Resumen al usuario

Responde con: número, cliente, fecha y vencimiento, los ítems, y una tabla corta con subtotal, IVA, retención y total a pagar. Indica la ruta del archivo guardado y cualquier supuesto que hayas tomado (mes asumido, precio distinto, etc.).

## No hagas

- No emitas facturas sin confirmar cliente y servicios cuando haya ambigüedad.
- No modifiques `clientes.csv`, `tarifas.md` ni `empresa.md`.
- No cambies ni borres filas existentes del registro.
- No apliques retención a clientes con `retencion = no`, aunque el servicio lo tenga en otras facturas.
