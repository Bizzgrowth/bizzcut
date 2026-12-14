-- Ajustes aplicados a la base de Serena Spa (proyecto serena2) después de datos-serena.mjs, para las capturas finales
-- (herramientas/sesion_final.sh y sesion_kpi_serena.sh). Se corren una vez, con psql dentro del contenedor postgres.
-- 1. La dueña entra con su correo de marca y la saluda su nombre (Dirección del spa).
UPDATE usuarios SET email = 'direccion@serenaspa.co', nombre_completo = 'Lucía Restrepo', nombre_corto = 'Lucía' WHERE email = 'owner@crm.local';
-- 2. Actividad propia de Serena (la siembra comparte la forma con Aura): cinco citas pasadas de la quincena las agendó la IA,
UPDATE citas SET canal_creacion = 'agente_ia' WHERE id IN (
  SELECT id FROM citas WHERE canal_creacion IS DISTINCT FROM 'agente_ia' AND estado NOT IN ('cancelada','liberada')
    AND inicio >= now() - interval '13 days' AND inicio < date_trunc('day', now()) ORDER BY inicio LIMIT 5);
--    tres leads recientes ya son clientas y eran de antes,
UPDATE leads SET estado = 'convertido', creado_en = creado_en - interval '16 days' WHERE id IN (
  SELECT id FROM leads WHERE creado_en >= now() - interval '14 days' AND estado = 'nuevo' ORDER BY creado_en DESC LIMIT 3);
--    y hoy hay una cita más por confirmar, agendada por la IA (Valeria, 4:00 p. m., una clienta sin otra cita hoy).
INSERT INTO citas (id, cuenta_id, cliente_id, profesional_id, tipo, motivo, inicio, fin, estado, es_demo, canal_creacion, creada_por)
SELECT gen_random_uuid(), c.cuenta_id,
       (SELECT cl.id FROM clientes cl WHERE cl.cuenta_id = c.cuenta_id AND cl.id NOT IN (SELECT cliente_id FROM citas
          WHERE (inicio AT TIME ZONE 'America/Bogota')::date = (now() AT TIME ZONE 'America/Bogota')::date) ORDER BY cl.creado_en DESC OFFSET 2 LIMIT 1),
       c.profesional_id, c.tipo, c.motivo,
       (date_trunc('day', now() AT TIME ZONE 'America/Bogota') + interval '16 hours') AT TIME ZONE 'America/Bogota',
       (date_trunc('day', now() AT TIME ZONE 'America/Bogota') + interval '17 hours') AT TIME ZONE 'America/Bogota',
       'propuesta', c.es_demo, 'agente_ia', NULL
FROM citas c JOIN profesionales p ON p.id = c.profesional_id
WHERE p.nombre_visible ILIKE 'Valeria%' AND c.inicio::date = (now() AT TIME ZONE 'America/Bogota')::date LIMIT 1;
-- 3. El profesional desactivado de la plantilla pasa a ser una exempleada del spa.
UPDATE profesionales SET nombre_visible = 'Natalia Vélez · Esteticista' WHERE nombre_visible ILIKE '%ejemplo%';
