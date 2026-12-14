# Día 3 · Prompts completos (para la descripción del video)

Los prompts de la clase, en orden. Los cuatro primeros son la base con la que arranco cualquier proyecto.

## Prompt 1 · Análisis inicial del proyecto (mis reglas de oro)
~~~~
Antes de implementar código:
1. Analiza los documentos disponibles del proyecto.
2. Lee la transcripción de la reunión con el cliente o la idea del negocio.
3. Identifica el proceso actual, los actores involucrados, las entradas, las salidas, las herramientas y las reglas de negocio.
4. No inventes requisitos que no estén respaldados por la información disponible.
5. Identifica las dudas que realmente bloqueen decisiones importantes: si te falta algo, pregúntame.
6. Prepara el contexto inicial del proyecto y actualiza la documentación a medida que comprendas mejor el proceso.
~~~~

## Prompt 2 · Research
~~~~
Hazme un favor: con base en las preguntas que tú tienes, haz un research de proyectos que ya existen de facturación y de las leyes de Colombia sobre la facturación. Necesito que te empapes de todo ese contexto y que tomes las mejores decisiones para desarrollar este proyecto.
~~~~

## Prompt 3 · Documentación: bitácora, tablero y reglas
~~~~
Crea y mantén tres archivos de documentación:
- BITÁCORA.md: responde qué se hizo. Mantén actualizado el contexto real del proyecto y registra los cambios importantes, las decisiones técnicas, los errores y las correcciones.
- TABLERO.md: todas las fases y sus tareas, ordenadas según sus dependencias, con el estado de cada tarea y sus criterios de aceptación.
- REGLAS.md: centraliza las reglas permanentes del proyecto. No conviertas cada instrucción puntual que te dé en una regla permanente.
Mantén sincronizados la bitácora y el tablero: cada vez que completes o modifiques una tarea, actualiza ambos según corresponda.
Antes de retomar trabajo, consulta estos archivos y los últimos cambios realizados.
No avances ni marques tareas como terminadas sin evidencia.
~~~~

## Prompt 4 · Fases 3 y 4: organizar, orquestar y desarrollar
~~~~
Organiza el proyecto por módulos y carpetas. Haz el análisis y la documentación, planifica y orquesta el proyecto: usa subagentes que trabajen en paralelo en las diferentes tareas, según corresponda. Desarrolla de extremo a extremo (end-to-end).
~~~~

## Crear la skill `facturar`
~~~~
Crea una skill llamada facturar. Cuando te pida generar una factura para un cliente, consulta sus datos en clientes.csv. Utiliza los precios, las reglas de tarifas y los datos de mi empresa. Verifica cuál es el siguiente número de factura, calcula los impuestos correspondientes y genera una factura profesional con todos los datos. Guárdala en facturas y actualiza el registro histórico.
~~~~

## Probar la skill
~~~~
Factura a Clínica Sonríe la gestión de redes sociales de octubre y tres horas de soporte técnico.
~~~~

## Crear el agente `auditor`
~~~~
Crea un agente llamado auditor. Su única función será revisar las facturas antes de que sean enviadas. Debe verificar que la numeración sea consecutiva, que esté dentro del rango autorizado, que los datos del cliente coincidan con clientes.csv, que los precios y los impuestos sean correctos según tarifas.md y que no existan cobros duplicados. Solo puede leer la información: no tiene permiso de modificar ni eliminar nada. Si encuentra algún error, debe generar un reporte explicando qué está mal y cómo corregirlo.
~~~~

## Skill + agente juntos
~~~~
Factura a Clínica Sonríe el mantenimiento web de octubre y la renovación del hosting. Después envía la factura al agente auditor para que la revise.
~~~~
~~~~
Elimina el mantenimiento de octubre y conserva únicamente la renovación del hosting. Genera nuevamente la factura y pásala al auditor.
~~~~
