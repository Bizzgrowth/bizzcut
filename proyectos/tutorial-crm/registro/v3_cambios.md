# v3: cambios de Agencia Faro en el CRM (clon local, sin commit)

Fecha: 13 dic 2026. Nada se subió: todo está en el árbol de trabajo de `repo/`.

## git diff --stat

```
 backend/src/modulos/agenda/casos-agenda.ts         | 13 ++-
 backend/src/modulos/crm/casos-conversaciones.ts    |  8 +-
 backend/src/modulos/crm/casos-crm.ts               |  5 +-
 backend/src/nucleo/migrador.ts                     |  6 +-
 contratos/src/modelo.ts                            |  4 +
 contratos/src/validar.ts                           | 13 +++
 frontend-crm/public/assets/i18n/es.json            | 40 ++++-----
 frontend-crm/public/favicon.svg                    | 23 ++++--
 frontend-crm/public/manifest.webmanifest           | 10 +--
 frontend-crm/public/marca/isotipo.svg              | 23 ++++--
 .../layout/main-layout/main-layout.component.html  |  4 +-
 .../layout/main-layout/main-layout.component.scss  | 41 +++++-----
 .../layout/main-layout/main-layout.component.ts    | 12 +--
 .../bienvenida/bienvenida.component.html           |  2 +-
 .../cabecera-pagina/cabecera-pagina.component.ts   | 13 ++-
 .../cargando-marca.component.spec.ts               |  2 +-
 .../components/logotipo/logotipo.component.ts      | 28 ++++---
 .../src/app/paginas/entrar/entrar.component.html   | 12 +--
 .../src/app/paginas/entrar/entrar.component.scss   | 18 +++--
 .../app/paginas/panel/agenda/agenda.component.scss |  2 +-
 .../agenda/calendario/ano-agenda.component.scss    |  8 +-
 .../agenda/calendario/bloque-cita.component.ts     |  8 +-
 .../agenda/calendario/lista-agenda.component.scss  |  2 +-
 .../agenda/calendario/panel-cita.component.scss    |  2 +-
 .../panel/agenda/pestanas-agenda.component.ts      |  2 +-
 .../panel/ajustes/seguridad-mfa.component.ts       |  2 +-
 .../configuracion-documental.component.html        |  2 +-
 .../panel/documentos/documentos.component.html     |  2 +-
 frontend-crm/src/app/paginas/panel/ia/_ia.scss     |  2 +-
 .../app/paginas/panel/inicio/fabrica-graficas.ts   |  8 +-
 .../panel/inicio/grafica-embudo.component.ts       |  2 +-
 .../app/paginas/panel/inicio/inicio.component.html |  8 +-
 .../app/paginas/panel/inicio/inicio.component.ts   |  2 +-
 .../panel/inicio/tareas-de-hoy.component.html      |  2 +-
 .../paginas/panel/leads/editar-lead.component.ts   | 38 ++++++++-
 .../paginas/panel/leads/ficha-lead.component.html  |  5 ++
 .../paginas/panel/leads/ficha-lead.component.ts    |  5 +-
 .../app/paginas/panel/leads/leads.component.html   | 14 ++++
 .../src/app/paginas/panel/leads/leads.component.ts |  7 +-
 .../modelo-agente/modelo-agente.component.scss     |  2 +-
 .../whatsapp/conversaciones-persona.component.scss |  2 +-
 .../pipeline-asesoras.component.html               |  2 +-
 frontend-crm/src/environments/environment.prod.ts  |  2 +-
 frontend-crm/src/environments/environment.ts       |  2 +-
 frontend-crm/src/index.html                        | 13 ++-
 frontend-crm/src/styles/settings/_buttons.scss     |  2 +-
 frontend-crm/src/styles/settings/_colors.scss      | 94 ++++++++++++----------
 frontend-crm/src/styles/settings/_crm.scss         | 12 ++-
 frontend-crm/src/styles/settings/_material.scss    |  6 +-
 frontend-crm/src/styles/settings/_overrride.scss   | 18 ++---
 frontend-crm/src/styles/settings/_tipografia.scss  |  2 +-
 frontend-crm/src/styles/settings/_typography.scss  |  6 +-
 frontend-crm/src/styles/styles.scss                | 28 ++++++-
 53 files changed, 384 insertions(+), 207 deletions(-)
?? backend/sql/002_presupuesto_pauta.sql (nuevo)
?? frontend-crm/public/fuentes/ (nuevo: plus-jakarta-sans-{400,600,800}.woff2 + LICENCIA.md, SIL OFL 1.1)
```

## Hunks principales

### backend/src/modulos/agenda/casos-agenda.ts

Arreglo de un bug del repo: `desde`/`hasta` con solo fecha cubren el día entero en la zona del negocio (antes «Citas de hoy» salía vacío).

```diff
+    const soloDia = /^\d{4}-\d{2}-\d{2}$/;
+      typeof desde === 'string' && soloDia.test(desde)
+        ? inicioDiaEnZona(desde)
+      typeof hasta === 'string' && soloDia.test(hasta)
```

### backend/sql/002_presupuesto_pauta.sql (nuevo)

Campo nuevo real: presupuesto mensual de pauta de cada prospecto.

```sql
ALTER TABLE public.leads
  ADD COLUMN IF NOT EXISTS presupuesto_pauta_mensual bigint,
  ADD CONSTRAINT leads_presupuesto_pauta_valido
    CHECK (presupuesto_pauta_mensual IS NULL OR (presupuesto_pauta_mensual >= 0 AND presupuesto_pauta_mensual <= 100000000000));
```

### backend/src/nucleo/migrador.ts

Registra la migración 002.

```diff
+      ['002', '002_presupuesto_pauta.sql'],
```

### contratos/src/modelo.ts

Tipos: `LeadVista` y `EditarLeadEntrada`.

```diff
+  presupuestoPautaMensual?: number | null;
+  presupuestoPautaMensual?: number | null;
```

### contratos/src/validar.ts

Validación del PATCH (entero en pesos; vacío lo borra).

```diff
+export const PRESUPUESTO_PAUTA_MAXIMO = 100_000_000_000;
+    if (origen.presupuestoPautaMensual !== undefined) {
+      const crudo = origen.presupuestoPautaMensual;
+      if (crudo === null || crudo === '') valor.presupuestoPautaMensual = null;
```

### backend/src/modulos/crm/casos-crm.ts

Lee y guarda la columna.

```diff
+  presupuesto_pauta_mensual: string | number | null;
+       l.asignado_a, u.nombre_completo AS asesora_nombre, l.servicio_interes_id, l.presupuesto_pauta_mensual`;
+    if (cambios.presupuestoPautaMensual !== undefined) columnas.push(['presupuesto_pauta_mensual', cambios.presupuestoPautaMensual]);
```

### backend/src/modulos/crm/casos-conversaciones.ts

La lista de Prospectos la devuelve.

```diff
+  presupuesto_pauta_mensual: string | number | null;
+      presupuesto_pauta_mensual: string | number | null;
+              l.asignado_a, u.nombre_completo AS asesora_nombre, l.servicio_interes_id, l.presupuesto_pauta_mensual
```

### frontend-crm/src/app/paginas/panel/leads/editar-lead.component.ts

Formulario «Editar prospecto»: grupo «La marca» con el campo.

```diff
+      <h2 class="cabecera__titulo" mat-dialog-title>Editar prospecto</h2>
+            <label class="campo__etiqueta" for="editar-presupuesto-pauta">Presupuesto mensual de pauta (opcional)</label>
+    presupuestoPautaMensual: [
+    if (presupuesto !== (lead.presupuestoPautaMensual ?? null)) salida.presupuestoPautaMensual = presupuesto;
```

### frontend-crm/src/app/paginas/panel/leads/ficha-lead.component.html

Ficha del prospecto: muestra el valor.

```diff
+      <dt class="dato__rotulo">Presupuesto mensual de pauta</dt>
+      <dd class="dato__valor crm-tabular">{{ lead.presupuestoPautaMensual != null ? pesos(lead.presupuestoPautaMensual) + ' al mes' : 'Sin definir' }}</dd>
```

### frontend-crm/src/app/paginas/panel/leads/leads.component.html

Tarjeta de la lista: «Pauta mensual».

```diff
+                    <dt class="dato__rotulo">Pauta mensual</dt>
+                    <dd class="dato__valor crm-cifra" [attr.title]="'Presupuesto mensual de pauta: ' + pauta(lead.presupuestoPautaMensual)">
```

### frontend-crm/src/styles/settings/_colors.scss

Paleta teal/coral.

```diff
+$faro-coral: #ee6a49;
+$faro-coral-fuerte: #c2492b;
+$faro-coral-suave: #fde6de;
+$faro-coral-claro: #ffb39c;
```

### frontend-crm/src/styles/settings/_crm.scss

Tokens CSS de coral y fondo arena.

```diff
-  --crm-fondo: #{$core-neutral-variant-neutral-variant99};
+  --crm-fondo: #{$faro-arena};
+  --crm-coral: #{$faro-coral};
```

### frontend-crm/src/app/core/layout/main-layout/main-layout.component.scss

Barra lateral teal oscuro con el enlace activo en coral.

```diff
-  --barra-arriba: #ffffff;
-  --barra-abajo: #f2f5fb;
+  --barra-arriba: #0f4f48;
+  --barra-abajo: #08302c;
```

### frontend-crm/src/app/core/layout/main-layout/main-layout.component.ts

Menú de agencia: Embudo comercial, Propuestas primero, sin Inventario, Contratos y briefs.

```diff
+        { ruta: '/panel/pipeline-asesoras', clave: '', texto: 'Embudo comercial', icono: 'pipeline', permiso: PERMISO_PIPELINE.leer },
-        { ruta: '/panel/inventario', clave: '', texto: 'Inventario', icono: 'caja', permiso: 'inventario:gestionar' },
+        // Agencia Faro no maneja inventario: la entrada «Inventario» sale del menú (la ruta sigue existiendo).
+        // Contratos, briefs y sus vencimientos; su configuración es una pestaña dentro (con su permiso).
```

### frontend-crm/public/assets/i18n/es.json

Nombres del menú, grupos y textos.

```diff
+    "NOMBRE": "Agencia Faro",
+    "CLIENTES": "Marcas cliente",
+    "LEADS": "Prospectos",
+    "AGENDA": "Reuniones",
```

### frontend-crm/src/app/core/shared/components/logotipo/logotipo.component.ts

Logotipo: faro + «Faro / Agencia».

```diff
+ * Logotipo de Agencia Faro: isotipo (un faro con su luz coral sobre la baldosa verde petróleo) y, opcional,
+        aria-label="Agencia Faro"
+        <!-- El faro de Agencia Faro: torre blanca con franjas y luz coral. -->
```

### frontend-crm/public/marca/isotipo.svg

Isotipo nuevo (faro sobre teal; también favicon.svg).

```diff
-  <rect width="48" height="48" rx="12" fill="#2c4b86" />
-  <rect x="11" y="26" width="7" height="11" rx="2.5" fill="#ffffff" fill-opacity="0.7" />
-  <rect x="20.5" y="19" width="7" height="18" rx="2.5" fill="#ffffff" fill-opacity="0.85" />
```

### frontend-crm/public/manifest.webmanifest

Manifest.

```diff
-  "name": "Bizzgrowth CRM",
-  "short_name": "Bizzgrowth CRM",
+  "name": "Agencia Faro",
```

### frontend-crm/src/styles/styles.scss

Fuente propia Plus Jakarta Sans (local, OFL).

```diff
+@font-face {
+  font-family: 'Plus Jakarta Sans';
+  src: url('/fuentes/plus-jakarta-sans-400.woff2') format('woff2');
+@font-face {
```

### frontend-crm/src/index.html

Título, tema y precarga de la fuente local (sin Google Fonts).

```diff
-    <title>Bizzgrowth CRM</title>
+    <title>Agencia Faro</title>
-    <meta name="theme-color" content="#2c4b86" />
```

### frontend-crm/src/app/paginas/entrar/entrar.component.html

Panel izquierdo del login reescrito.

```diff
+        Tus prospectos, campañas y reuniones de la agencia en un solo lugar.
+        <li><app-icono nombre="pipeline" [tamanoIcono]="18" /> Embudo comercial de cada marca, del brief al cierre</li>
+        <li><app-icono nombre="bot" [tamanoIcono]="18" /> Luz responde a los prospectos por WhatsApp, a toda hora</li>
```

### frontend-crm/src/app/core/shared/components/cabecera-pagina/cabecera-pagina.component.ts

Títulos de página con subrayado coral.

```diff
+      /* Agencia Faro: el destello coral bajo el título de cada pantalla. */
+      .cabecera-pagina__titulo::after {
+        background: var(--crm-coral, #ee6a49);
```

### frontend-crm/src/app/paginas/panel/inicio/inicio.component.html

Inicio: «Hoy en la agencia», «Reuniones de hoy».

```diff
+<app-cabecera-pagina titulo="Hoy en la agencia" [descripcion]="descripcion()" />
+          titulo="Reuniones de hoy"
+          descripcion="Reuniones con prospectos y marcas cliente, por hora."
```

## Datos cambiados por la API (no están en git)

- Cuenta renombrada a «Agencia Faro» (Medellín, dirección de ejemplo).
- Pipeline nuevo «Embudo comercial de la agencia»: Nuevo prospecto › Brief recibido › Propuesta enviada › Reunión de estrategia › Negociación › Cliente activo. Los 17 prospectos se movieron a él; «Embudo de ventas» quedó inactivo.
- Servicios: se borraron los 8 de ejemplo; quedan Estrategia de marca, Gestión de redes sociales, Pauta en Meta Ads, Producción de contenido, Lanzamiento de producto y Auditoría digital, todos «Sin precio». «Consulta inicial» pasó a «Reunión de diagnóstico» con el precio que ya traía la semilla del repo ($300.000), porque el CRM la usa como cita inicial de la IA.
- Profesionales: «Javier Ortiz · Pauta digital» y «Marcela Restrepo · Estrategia»; con horario el domingo para la demo de hoy.
- Hoy (13 dic): 4 reuniones y 4 tareas; otras 3 reuniones en la semana.
- Presupuesto mensual de pauta en 10 prospectos (de $900.000 a $6.000.000).
- Luz (módulo IA, versión 3 publicada): identidad de agencia, tono cálido, motivos de traspaso a una persona, datos del negocio y 5 temas de conocimiento (quiénes somos, servicios, horario del equipo, cuándo pasar a una persona, presupuesto de pauta).
- Chatwoot: cuenta «Agencia Faro», bot «Luz · Agencia Faro», conversación #6 con Mariana Ríos (la #3 vieja quedó resuelta).
