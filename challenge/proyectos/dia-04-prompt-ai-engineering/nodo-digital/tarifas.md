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
