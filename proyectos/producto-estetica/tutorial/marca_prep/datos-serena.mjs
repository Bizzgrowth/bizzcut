#!/usr/bin/env node
// Datos de «Serena Spa» (negocio ficticio): la carta de servicios, el equipo y su horario, y una semana de ejemplo.
//
// Configura el negocio por la API pública (login y token Bearer): nombre, servicios con precio y duración, precios
// que la IA puede decir, profesionales con su horario, agenda de la IA con seña, pipeline, clientas, leads, una semana
// de citas, pagos de seña, paquetes de sesiones, protocolos de próxima sesión, promoción y campaña de reactivación.
// No manda mensajes de WhatsApp ni envía campañas. Todo es inventado: teléfonos +57390000xxxx, correos @ejemplo.test.
//
// Uso (desde la carpeta del .env):  node scripts/datos-serena.mjs [URL de la API]
// Es seguro repetirlo: si ya existe el servicio SERMRE no vuelve a crear los datos de ejemplo.

import { readFileSync } from 'node:fs';
import { deflateSync } from 'node:zlib';

function leerEnv() {
  const salida = {};
  try {
    for (const linea of readFileSync('.env', 'utf8').split(/\r?\n/)) {
      const m = /^\s*([A-Z0-9_]+)\s*=\s*(.*?)\s*$/.exec(linea);
      if (m) salida[m[1]] = m[2].replace(/^(['"])(.*)\1$/, '$2');
    }
  } catch { /* sin .env */ }
  return salida;
}
const env = leerEnv();
const URL_BASE = (process.argv[2] ?? process.env.CRM_URL ?? `http://localhost:${env.API_PUERTO ?? 4000}`).replace(/\/+$/, '');
const EMAIL = process.env.CRM_EMAIL ?? env.SEED_OWNER_EMAIL;
const CONTRASENA = process.env.CRM_CONTRASENA ?? env.SEED_OWNER_PASSWORD;

let token = '';
let cuentaId = '';
let fallos = 0;
const lista = (r) => (Array.isArray(r) ? r : (r?.items ?? r?.datos ?? r?.filas ?? []));

async function api(metodo, ruta, cuerpo) {
  const r = await fetch(`${URL_BASE}/api${ruta}`, {
    method: metodo,
    headers: { 'content-type': 'application/json', ...(token ? { authorization: `Bearer ${token}` } : {}), ...(cuentaId ? { 'x-cuenta-id': cuentaId } : {}) },
    body: cuerpo === undefined ? undefined : JSON.stringify(cuerpo),
  });
  const texto = await r.text();
  let datos = null;
  try { datos = texto ? JSON.parse(texto) : null; } catch { datos = texto; }
  if (!r.ok) throw new Error(`${metodo} ${ruta} -> ${r.status} ${typeof datos === 'string' ? datos : JSON.stringify(datos)}`.slice(0, 600));
  return datos;
}
async function intentar(que, fn) {
  try { return await fn(); } catch (e) { fallos += 1; console.warn(`  ! ${que}: ${e.message}`); return null; }
}

// ---------- fechas (Bogotá, UTC-5) ----------
const pad = (n) => String(n).padStart(2, '0');
const ahoraBog = () => new Date(Date.now() - 5 * 3600_000);
/** Lunes de la semana que viene (o de esta si hoy es lunes a sábado temprano) + desplazamiento en días. */
function lunesBase() {
  const a = ahoraBog();
  const dow = a.getUTCDay(); // 0 domingo
  const d = new Date(Date.UTC(a.getUTCFullYear(), a.getUTCMonth(), a.getUTCDate()));
  d.setUTCDate(d.getUTCDate() + (dow === 0 ? 1 : 1 - dow + 7 * 0));
  return d;
}
function fechaHora(diasDesdeLunes, hhmm) {
  const d = lunesBase();
  d.setUTCDate(d.getUTCDate() + diasDesdeLunes);
  return `${d.getUTCFullYear()}-${pad(d.getUTCMonth() + 1)}-${pad(d.getUTCDate())}T${hhmm}:00-05:00`;
}
const mas = (iso, min) => new Date(new Date(iso).getTime() + min * 60_000).toISOString();
const fechaCorta = (dias) => { const d = new Date(ahoraBog().getTime() + dias * 86400_000); return `${d.getUTCFullYear()}-${pad(d.getUTCMonth() + 1)}-${pad(d.getUTCDate())}`; };

// ---------- catálogo ----------
// [código, nombre, categoría, descripción, precio sesión, sesiones paquete, precio paquete, duración, requiere valoración, profesional, sinónimos, sesiones recomendadas]
const SERVICIOS = [
  ['SERMRE', 'Masaje relajante', 'Masajes', 'Masaje de cuerpo completo con aceites tibios y presión suave para soltar el estrés. 60 minutos.', 150000, 4, 540000, 60, false, 0, ['masaje relajante', 'masaje', 'relajante', 'masaje de relajacion'], 'Una vez al mes, o cada 15 días en temporadas de estrés'],
  ['SERMDE', 'Masaje descontracturante', 'Masajes', 'Masaje de presión firme en espalda, cuello y hombros para aliviar contracturas. 60 minutos.', 170000, 4, 610000, 60, false, 0, ['descontracturante', 'contractura', 'masaje terapeutico', 'espalda'], 'Cada 2 a 3 semanas mientras haya tensión'],
  ['SERMPI', 'Masaje con piedras calientes', 'Masajes', 'Masaje relajante con piedras volcánicas tibias que relajan la musculatura en profundidad. 75 minutos.', 190000, null, null, 75, false, 0, ['piedras calientes', 'piedras', 'hot stones'], 'Sesión única o mensual'],
  ['SERDRL', 'Drenaje linfático manual', 'Masajes', 'Técnica suave y rítmica que ayuda a reducir la retención de líquidos. 60 minutos.', 140000, 6, 760000, 60, false, 0, ['drenaje', 'drenaje linfatico', 'retencion de liquidos'], 'Paquete de 6 a 10 sesiones, 2 por semana'],
  ['SERFLI', 'Limpieza facial profunda', 'Faciales', 'Limpieza con vapor, extracción, exfoliación y mascarilla según tu tipo de piel. 75 minutos.', 160000, 4, 560000, 75, false, 1, ['limpieza facial', 'limpieza', 'puntos negros', 'facial'], 'Una vez al mes'],
  ['SERFHI', 'Facial hidratante', 'Faciales', 'Hidratación profunda con sérum de ácido hialurónico y masaje facial. 60 minutos.', 135000, 5, 600000, 60, false, 1, ['facial hidratante', 'hidratacion', 'acido hialuronico', 'piel seca'], 'Cada 3 a 4 semanas'],
  ['SERFAN', 'Facial antiedad', 'Faciales', 'Radiofrecuencia facial para estimular colágeno y mejorar la firmeza. 60 minutos.', 210000, 4, 760000, 60, false, 1, ['antiedad', 'radiofrecuencia', 'arrugas', 'firmeza'], '4 sesiones, una cada 15 días'],
  ['SERMAN', 'Manicure tradicional', 'Manos y pies', 'Limado, cutícula, hidratación y esmaltado tradicional. 45 minutos.', 35000, null, null, 45, false, 2, ['manicure', 'unas', 'manos'], 'Cada 1 a 2 semanas'],
  ['SERMSE', 'Manicure semipermanente', 'Manos y pies', 'Manicure con esmalte semipermanente de larga duración. 60 minutos.', 55000, null, null, 60, false, 2, ['semipermanente', 'gel', 'manicure en gel'], 'Cada 2 a 3 semanas'],
  ['SERPED', 'Pedicure spa', 'Manos y pies', 'Baño de pies con sales, exfoliación, cutícula, masaje y esmaltado. 60 minutos.', 60000, null, null, 60, false, 2, ['pedicure', 'pies', 'pedicura'], 'Cada 3 a 4 semanas'],
  ['SERCEX', 'Exfoliación corporal con sales', 'Corporales', 'Exfoliación de cuerpo completo con sales marinas y aceite de almendras. 45 minutos.', 110000, null, null, 45, false, 0, ['exfoliacion', 'exfoliacion corporal', 'sales'], 'Una vez al mes'],
  ['SERCCH', 'Envoltura de chocolate', 'Corporales', 'Envoltura corporal hidratante de cacao con masaje de cuero cabelludo. 60 minutos.', 140000, null, null, 60, false, 0, ['chocolate', 'envoltura', 'chocolaterapia'], 'Sesión única'],
  ['SERRIT', 'Ritual Serena: masaje + facial', 'Rituales', 'Masaje relajante de 60 minutos y facial hidratante, con té de la casa. 2 horas.', 290000, null, null, 120, false, 0, ['ritual', 'ritual serena', 'masaje y facial', 'combo'], 'Ideal para regalar'],
  ['SERPAR', 'Día de spa en pareja', 'Rituales', 'Masaje relajante para dos en cabina doble, exfoliación de pies y copa de vino. 2 horas.', 520000, null, null, 120, false, 0, ['pareja', 'spa en pareja', 'para dos', 'aniversario'], 'Ideal para aniversarios y regalos'],
];

const CUIDADOS = {
  Masajes: 'Llega 10 minutos antes, evita comidas pesadas 2 horas antes y toma bastante agua después del masaje.',
  Faciales: 'Ven sin maquillaje. Evita exfoliantes y sol directo 3 días antes y después; usa protector solar.',
  'Manos y pies': 'Ven con las uñas sin esmalte o avísanos para retirarlo. El semipermanente dura de 2 a 3 semanas.',
  Corporales: 'No te depiles ni tomes sol 24 horas antes; después hidrata la piel y evita el sol 2 días.',
  Rituales: 'Llega 15 minutos antes para tu té de bienvenida y evita comidas pesadas 2 horas antes.',
};

const PROFESIONALES = [
  // [nombre, color, horario: [diaSemana, desde, hasta][]]
  ['Valeria Montoya · Masoterapeuta', '#475569', [[1, '09:00', '19:00'], [2, '09:00', '19:00'], [3, '09:00', '19:00'], [4, '09:00', '19:00'], [5, '09:00', '19:00'], [6, '08:00', '14:00']]],
  ['Daniela Cárdenas · Cosmetóloga', '#9A5B13', [[1, '10:00', '19:00'], [2, '10:00', '19:00'], [3, '10:00', '19:00'], [4, '10:00', '19:00'], [5, '10:00', '19:00'], [6, '08:00', '14:00']]],
  ['Juliana Pérez · Manicurista', '#6B7F99', [[1, '09:00', '18:00'], [2, '09:00', '18:00'], [3, '09:00', '18:00'], [4, '09:00', '18:00'], [5, '09:00', '18:00'], [6, '08:00', '14:00']]],
];

// [nombres, primerApellido, segundoApellido, documento, teléfono, canal, nota]
const CLIENTAS = [
  ['Laura', 'Mejía', 'Arango', '1030405001', '3900002201', 'instagram', 'Paquete de 4 masajes relajantes; prefiere sábados en la mañana.'],
  ['Andrés', 'Castaño', 'Ruiz', '1030405002', '3900002202', 'whatsapp', 'Masaje descontracturante cada 15 días. Trabaja sentado todo el día.'],
  ['Paula', 'Restrepo', 'Vélez', '1030405003', '3900002203', 'whatsapp', 'Paquete de faciales hidratantes; piel seca.'],
  ['Natalia', 'Suárez', 'Botero', '1030405004', '3900002204', 'referido', 'Llegó recomendada por Paula Restrepo.'],
  ['Carolina', 'Gaviria', 'Mora', '1030405005', '3900002205', 'instagram', 'Manicure semipermanente cada tres semanas.'],
  ['Mónica', 'Salazar', 'Duque', '1030405006', '3900002206', 'whatsapp', 'Drenaje linfático, paquete de 6.'],
  ['Felipe', 'Ocampo', 'Rendón', '1030405007', '3900002207', 'instagram', 'Regaló un día de spa en pareja por su aniversario.'],
  ['Juliana', 'Ramírez', 'Correa', '1030405008', '3900002208', 'facebook', 'Limpieza facial mensual.'],
  ['Sara', 'Londoño', 'Zapata', '1030405009', '3900002209', 'instagram', 'Le encanta el masaje con piedras calientes.'],
  ['Alejandra', 'Pineda', 'Toro', '1030405010', '3900002210', 'whatsapp', 'Pedicure spa y manicure tradicional.'],
  ['Diana', 'Cifuentes', 'Lara', '1030405011', '3900002211', 'referido', 'Facial antiedad, va en la segunda sesión.'],
  ['Marcela', 'Giraldo', 'Hoyos', '1030405012', '3900002212', 'whatsapp', 'Última visita en septiembre (ritual Serena). Candidata a volver.'],
  ['Catalina', 'Uribe', 'Franco', '1030405013', '3900002213', 'instagram', 'Paquete de masajes cortado en la sesión 2 (octubre).'],
  ['Daniel', 'Herrera', 'Montes', '1030405014', '3900002214', 'whatsapp', 'Masaje relajante ocasional.'],
  ['Valentina', 'Cardona', 'Ríos', '1030405015', '3900002215', 'instagram', 'Exfoliación corporal antes de vacaciones.'],
];

// Pipeline (orden de etapas)
const ETAPAS = [
  { nombre: 'Consulta', color: '#8C7B9E' },
  { nombre: 'Seña pendiente', color: '#B5835A' },
  { nombre: 'Reserva confirmada', color: '#4F6F5E' },
  { nombre: 'Atendida', color: '#5B7C99' },
  { nombre: 'Paquete en curso', color: '#8FA89A' },
  { nombre: 'No reservó', color: '#8A8F98', resultado: 'perdido' },
];
// [nombre, teléfono, canal, nota, utmOrigen, campaña, etapa]
const LEADS = [
  ['Isabel Quintero Paz', '3900002301', 'instagram', 'Preguntó por el día de spa en pareja a las 22:40.', 'instagram', 'navidad-serena', 0],
  ['Tatiana Rojas Lozano', '3900002302', 'whatsapp', 'Quiere un masaje relajante antes de Navidad.', 'organico', null, 0],
  ['Melissa Arias Peña', '3900002303', 'instagram', 'Preguntó precio del ritual Serena para regalar.', 'instagram', 'navidad-serena', 0],
  ['Camilo Duarte Vega', '3900002304', 'whatsapp', 'Consulta por masaje descontracturante para la espalda.', 'facebook', null, 0],
  ['Lina Marín Ospina', '3900002305', 'whatsapp', 'Apartó sábado para piedras calientes; seña pendiente.', 'instagram', 'navidad-serena', 1],
  ['Verónica Soto Prieto', '3900002306', 'instagram', 'Facial antiedad; seña pendiente.', 'instagram', null, 1],
  ['Ana María Bustos Gil', '3900002307', 'facebook', 'Envió comprobante de la seña; recepción lo valida.', 'facebook', null, 1],
  ['Gabriela Torres Niño', '3900002308', 'whatsapp', 'Seña pagada; limpieza facial el martes.', 'organico', null, 2],
  ['Luisa Fernanda Rey', '3900002309', 'referido', 'Seña pagada; drenaje el jueves.', 'referido', null, 2],
  ['Juana Valencia Mesa', '3900002310', 'whatsapp', 'Atendida: masaje relajante.', 'organico', null, 3],
  ['Sofía Acosta Becerra', '3900002311', 'instagram', 'Atendida; se le ofreció el paquete de 4 masajes.', 'instagram', null, 3],
  ['Mariana Cuervo Sierra', '3900002312', 'whatsapp', 'Compró paquete de faciales hidratantes; va en el 2.', 'organico', null, 4],
  ['Daniela Rueda Patiño', '3900002313', 'instagram', 'Paquete de drenaje, sesión 3 de 6.', 'instagram', 'navidad-serena', 4],
  ['Renata Bernal Ochoa', '3900002314', 'facebook', 'No respondió después de recibir el precio.', 'facebook', null, 5],
];

// Semana: [díasDesdeLunes, hora, clienta, profesional, código servicio, estado]  (negativo = semana pasada)
const CITAS = [
  // semana pasada (atendidas)
  [-7, '09:00', 0, 0, 'SERMRE', 'asistio'], [-7, '11:00', 2, 1, 'SERFHI', 'asistio'], [-6, '10:00', 4, 2, 'SERMSE', 'asistio'],
  [-6, '15:00', 1, 0, 'SERMDE', 'asistio'], [-5, '10:30', 10, 1, 'SERFAN', 'asistio'], [-5, '16:00', 5, 0, 'SERDRL', 'asistio'],
  [-4, '11:00', 8, 0, 'SERMPI', 'no_asistio'], [-3, '10:00', 9, 2, 'SERPED', 'asistio'], [-3, '14:30', 7, 1, 'SERFLI', 'asistio'],
  [-2, '09:00', 14, 0, 'SERCEX', 'asistio'],
  // esta semana
  [0, '09:00', 0, 0, 'SERMRE', 'confirmada_local'], [0, '10:30', 4, 2, 'SERMSE', 'confirmada_local'], [0, '11:00', 1, 0, 'SERMDE', 'confirmada_local'],
  [0, '15:00', 9, 2, 'SERPED', 'confirmada_local'], [0, '17:00', 13, 0, 'SERMRE', 'propuesta'],
  [1, '10:00', 7, 1, 'SERFLI', 'confirmada_local'], [1, '11:00', 5, 0, 'SERDRL', 'confirmada_local'], [1, '14:00', 10, 1, 'SERFAN', 'confirmada_local'],
  [1, '16:00', 3, 2, 'SERMAN', 'propuesta'],
  [2, '10:30', 2, 1, 'SERFHI', 'confirmada_local'], [2, '11:00', 8, 0, 'SERMPI', 'confirmada_local'], [2, '15:00', 11, 0, 'SERRIT', 'propuesta'],
  [3, '10:00', 5, 0, 'SERDRL', 'confirmada_local'], [3, '12:00', 14, 0, 'SERCEX', 'confirmada_local'], [3, '15:30', 12, 0, 'SERMRE', 'propuesta'],
  [4, '09:00', 6, 0, 'SERPAR', 'confirmada_local'], [4, '11:00', 3, 1, 'SERFLI', 'confirmada_local'], [4, '14:30', 4, 2, 'SERMSE', 'propuesta'],
  [4, '16:00', 7, 2, 'SERPED', 'confirmada_local'],
  [5, '08:00', 1, 0, 'SERMDE', 'confirmada_local'], [5, '10:00', 8, 0, 'SERMPI', 'confirmada_local'], [5, '13:00', 2, 1, 'SERFHI', 'confirmada_local'],
  [4, '17:00', 9, 2, 'SERPED', 'propuesta'], [5, '12:30', 0, 0, 'SERMRE', 'confirmada_local'],
];

// ---------- actividad de las dos últimas semanas (para que el Inicio tenga vida) ----------
// Citas de los 13 días anteriores (las de hoy ya están en la semana de ejemplo), 3 a 5 por día hábil; cerca de 2 de cada 3 las agendó el agente de IA
// (en la clínica real las crea su cuenta de servicio; aquí se marcan en la base, ver `marcarCitasDeLaIa`). Además,
// señas por validar y por pagar, seguimientos que tocan hoy y unos leads más por canal. Es seguro repetirlo: cada
// parte mira si ya está.
function fechaDia(diasDesdeHoy, hhmm) {
  const d = new Date(Date.UTC(ahoraBog().getUTCFullYear(), ahoraBog().getUTCMonth(), ahoraBog().getUTCDate()));
  d.setUTCDate(d.getUTCDate() + diasDesdeHoy);
  return { iso: `${d.getUTCFullYear()}-${pad(d.getUTCMonth() + 1)}-${pad(d.getUTCDate())}T${hhmm}:00-05:00`, dow: d.getUTCDay() };
}
// Huecos que no pisan las citas de la semana del ejemplo: [profesional, hora, días de la semana en que trabaja].
const HUECOS = [[0, '13:00', [1, 2, 3, 4, 5, 6]], [1, '16:30', [1, 2, 3, 4, 5]], [2, '12:00', [1, 3, 5]], [0, '17:30', [1, 2, 3, 4, 5]], [1, '12:00', [2, 4]], [2, '16:30', [1, 3, 5]]];
// Qué hace cada profesional (Valeria: masajes y corporales; Daniela: faciales; Juliana: manos y pies).
const POR_PROF = [['SERMRE', 'SERMDE', 'SERDRL', 'SERMPI', 'SERMRE', 'SERCEX', 'SERCCH'], ['SERFLI', 'SERFHI', 'SERFAN', 'SERFHI'], ['SERMAN', 'SERMSE', 'SERPED', 'SERMSE']];
const LEADS_RECIENTES = [
  ['Carolina Bernal Ríos', '3900002321', 'facebook', 'Vio el anuncio de diciembre; pregunta por el día de spa en pareja.', 'facebook', 'navidad-serena'],
  ['Adriana Peña Lozano', '3900002322', 'referido', 'Recomendada por Paula Restrepo; quiere un facial hidratante.', 'referido', null],
  ['Lorena Vargas Toro', '3900002323', 'facebook', 'Pregunta si hay bonos de regalo.', 'facebook', null],
  ['Viviana Rincón Mesa', '3900002324', 'referido', 'Amiga de una clienta; masaje descontracturante.', 'referido', null],
  ['Ximena Duque Salas', '3900002325', 'instagram', 'Preguntó por el ritual Serena para su mamá.', 'instagram', 'navidad-serena'],
  ['Paola Cortés Niño', '3900002326', 'whatsapp', 'Quiere un masaje relajante este sábado.', 'organico', null],
];

/** SQL en la base del CRM de esta instalación (docker compose, desde la carpeta del .env). */
async function sqlCrm(consulta) {
  const { execFileSync } = await import('node:child_process');
  return execFileSync('docker', ['compose', 'exec', '-T', 'postgres', 'sh', '-c', 'psql -U "$POSTGRES_USER" -d crm -v ON_ERROR_STOP=1 -tA'], { input: consulta, encoding: 'utf8' });
}

/**
 * Cerca de 2 de cada 3 citas de cada día las agendó la IA (entre 55 y 75 %, según el día). Solo las de este negocio
 * que aún no tienen canal de la IA.
 */
async function marcarCitasDeLaIa() {
  const salida = await sqlCrm(`
    WITH por_dia AS (
      SELECT id, row_number() OVER (PARTITION BY (inicio AT TIME ZONE 'America/Bogota')::date ORDER BY inicio, id) AS n,
             count(*) OVER (PARTITION BY (inicio AT TIME ZONE 'America/Bogota')::date) AS total,
             extract(doy FROM (inicio AT TIME ZONE 'America/Bogota'))::int AS dia
        FROM citas WHERE cuenta_id = '${cuentaId}' AND estado NOT IN ('cancelada', 'liberada')
    )
    UPDATE citas c SET canal_creacion = 'agente_ia'
      FROM por_dia p
     WHERE c.id = p.id AND c.canal_creacion IS DISTINCT FROM 'agente_ia'
       AND p.n <= greatest(1, round(p.total * (0.55 + (p.dia % 5) * 0.05)))
    RETURNING c.id;`);
  return salida.split('\n').filter(Boolean).length;
}

async function actividadReciente() {
  console.log('Actividad de las dos últimas semanas…');
  const profesionales = lista((await intentar('profesionales', () => api('GET', '/agenda/profesionales'))) ?? []);
  const profsSerena = PROFESIONALES.map(([nombre]) => profesionales.find((x) => x.nombre === nombre));
  const todas = lista((await intentar('clientas', () => api('GET', '/clientes?limite=50'))) ?? []);
  const clientasSerena = CLIENTAS.map(([nombres, primerApellido, , documento]) => todas.find((c) => c.documento === documento || (c.nombres === nombres && c.primerApellido === primerApellido)));
  const duracion = Object.fromEntries(SERVICIOS.map((x) => [x[0], x[7]]));
  const nombre = Object.fromEntries(SERVICIOS.map((x) => [x[0], x[1]]));

  // Citas: si ya hay citas hace 8 a 13 días, esta parte ya corrió.
  const previas = lista((await intentar('citas previas', () => api('GET', `/agenda/citas?desde=${fechaCorta(-13)}&hasta=${fechaCorta(-7)}`))) ?? []);
  if (previas.length < 8) {
    let k = 0;
    for (let d = -13; d <= -1; d += 1) {
      const { dow } = fechaDia(d, '00:00');
      if (dow === 0) continue;
      const cuantas = 3 + ((d + 13) % 3);
      const huecos = HUECOS.filter(([, , dias]) => dias.includes(dow)).slice(0, cuantas);
      for (const [ip, hora] of huecos) {
        const c = clientasSerena[(k * 4 + 3) % clientasSerena.length]; const p = profsSerena[ip]; const codigo = POR_PROF[ip][k % POR_PROF[ip].length];
        k += 1;
        if (!c || !p) continue;
        const inicio = fechaDia(d, hora).iso;
        const cita = await intentar(`cita reciente ${inicio}`, () => api('POST', '/agenda/citas', { clienteId: c.id, profesionalId: p.id, tipo: 'servicio', motivo: nombre[codigo], inicio: mas(inicio, 0), fin: mas(inicio, duracion[codigo]) }));
        if (!cita) continue;
        await intentar('confirmar', () => api('POST', `/agenda/citas/${cita.id}/transicion`, { estado: 'confirmada_local' }));
        await intentar('cerrar', () => api('POST', `/agenda/citas/${cita.id}/transicion`, { estado: k % 9 === 0 ? 'no_asistio' : 'asistio' }));
      }
    }
    console.log(`  ${k} citas recientes`);
  }
  try { console.log(`  ${await marcarCitasDeLaIa()} citas marcadas como agendadas por la IA`); }
  catch (e) { fallos += 1; console.warn(`  ! marcar citas de la IA (hace falta docker compose con la base): ${String(e.message).slice(0, 200)}`); }

  // Señas: las citas apartadas de esta semana (aún sin seña) piden la suya; 3 ya mandaron el comprobante (por validar)
  // y las demás esperan el pago.
  const resumen = await intentar('resumen de pagos', () => api('GET', '/pagos/resumen'));
  if (resumen && resumen.porValidar.cantidad + resumen.esperandoPago.cantidad < 4) {
    const proximas = lista((await intentar('citas próximas', () => api('GET', `/agenda/citas?desde=${fechaCorta(0)}&hasta=${fechaCorta(7)}`))) ?? [])
      .filter((x) => x.estado === 'propuesta').slice(0, 5);
    for (const [i, cita] of proximas.entries()) {
      const pago = await intentar('seña reciente', () => api('POST', '/pagos', { clienteId: cita.clienteId, concepto: `Seña · ${cita.motivo}`, montoCop: 40000, citaId: cita.id }));
      if (pago && i < 3) await intentar('comprobante', () => api('POST', `/pagos/${pago.id}/comprobante`, { nombreArchivo: `comprobante-nequi-${i + 1}.png`, tipoMime: 'image/png', contenidoBase64: png(360, 640) }));
    }
  }

  // Seguimientos que tocan hoy: el próximo masaje o facial del paquete y clientes que ya deberían volver.
  const agenda = lista((await intentar('seguimientos', () => api('GET', '/protocolos/agenda'))) ?? []);
  if (agenda.length < 6) {
    const protocolos = lista((await intentar('protocolos', () => api('GET', '/protocolos'))) ?? []);
    const de = (n) => protocolos.find((x) => x.nombre === n);
    for (const [prot, ic, hace] of [['Próximo masaje del paquete', 6, 29], ['Próximo masaje del paquete', 9, 30], ['Próximo facial del paquete', 3, 26], ['Próximo facial del paquete', 13, 27], ['Volver al spa', 7, 61], ['Volver al spa', 14, 62]]) {
      const pr = de(prot); const c = clientasSerena[ic];
      if (!pr || !c) continue;
      await intentar('seguimiento reciente', () => api('POST', '/protocolos/instanciar', { protocoloId: pr.id, clienteId: c.id, profesionalId: profsSerena[0]?.id, ejecutadoEn: fechaCorta(-hace) }));
    }
  }

  // Unos leads más, para que todos los canales tengan movimiento.
  const yaLeads = lista((await intentar('leads', () => api('GET', '/leads?limite=50'))) ?? []);
  for (const [nombreLead, telefono, canal, notas, utmOrigen, utmCampana] of LEADS_RECIENTES) {
    if (yaLeads.some((l) => l.nombre === nombreLead)) continue;
    await intentar(`lead ${nombreLead}`, () => api('POST', '/leads', { nombre: nombreLead, telefono, canal, notas, utmOrigen, ...(utmCampana ? { utmCampana } : {}) }));
  }
}

// ---------- ejecución ----------
console.log(`Conectando con ${URL_BASE} como ${EMAIL}…`);
const sesion = await api('POST', '/sesion', { email: EMAIL, contrasena: CONTRASENA });
token = sesion?.accessToken;
if (!token) { console.error('Sin accessToken:', JSON.stringify(sesion).slice(0, 200)); process.exit(1); }
cuentaId = sesion.usuario?.cuentaId ?? '';
if (!cuentaId) {
  const cuentas = lista(await api('GET', '/cuentas')).filter((c) => c.estado === 'activa');
  cuentaId = cuentas[0].id;
}
console.log(`Negocio ${cuentaId}`);

await intentar('nombre del negocio', () => api('PATCH', `/cuentas/${cuentaId}`, { nombre: 'Serena Spa', ciudad: 'Bogotá', departamento: 'Cundinamarca', emailContacto: 'hola@serenaspa.test' }));

const existentes = lista(await api('GET', '/servicios/catalogo'));
const yaCargado = existentes.some((s) => s.codigo === 'SERMRE');
if (yaCargado && !process.env.FORZAR) {
  console.log('Ya están los datos de Serena Spa (SERMRE): solo se completa la actividad reciente.');
  await actividadReciente();
  console.log(fallos === 0 ? '\nListo.' : `\nTerminó con ${fallos} aviso(s).`);
  process.exit(0);
}

// Servicios, precios y ficha para la IA
console.log('Servicios…');
const serv = {};
for (const [codigo, nombre, categoria, descripcionPublica, precio, nPaq, precioPaq, duracion, reqVal, , sinonimos, sesiones] of SERVICIOS) {
  const s = existentes.find((x) => x.codigo === codigo) ?? (await intentar(`servicio ${nombre}`, () => api('POST', '/servicios', { codigo, nombre, categoria, descripcionPublica, precioReferenciaCop: precio, requiereAsesoria: reqVal, activo: true })));
  if (!s) continue;
  serv[codigo] = s;
  if (!reqVal) {
    await intentar(`precio ${codigo}`, () => api('POST', '/precios-servicio', { servicioId: s.id, tipo: 'por_cantidad', cantidadDesde: 1, unidad: 'sesión', valorCop: precio, formaValor: 'total', vigenteDesde: '2026-12-01' }));
    if (nPaq) await intentar(`paquete ${codigo}`, () => api('POST', '/precios-servicio', { servicioId: s.id, tipo: 'por_cantidad', cantidadDesde: nPaq, unidad: 'sesión', valorCop: precioPaq, formaValor: 'total', vigenteDesde: '2026-12-01', nota: `Paquete de ${nPaq} sesiones` }));
  }
  await intentar(`ficha ${codigo}`, () => api('PUT', `/catalogo-agente/servicios/${s.id}/ficha`, {
    sinonimos, paraQuien: 'Mayores de 16 años; menores, con su acudiente.', sesiones, duracionServicio: `${duracion} minutos`,
    recuperacionCuidados: CUIDADOS[categoria] ?? null,
    resultados: null, duracionEfecto: null, contraindicaciones: null, ademas: nPaq ? `Paquete de ${nPaq} sesiones: $${precioPaq.toLocaleString('es-CO')}.` : null,
    precioDecible: !reqVal, codigosCatalogo: [], porConfirmar: [], pendientesNegocio: [], fuentes: {},
  }));
  await intentar(`regla agenda ${codigo}`, () => api('PUT', `/agenda-ia/servicios/${s.id}/regla`, { dias: null, desde: null, hasta: null, duracionMin: duracion, segunProfesionales: true }));
}
// Los servicios de ejemplo de la instalación se apagan.
for (const s of existentes.filter((x) => !String(x.codigo ?? '').startsWith('SER') && x.activo !== false)) {
  await intentar(`apagar ${s.nombre}`, () => api('PATCH', `/servicios/${s.id}`, { nombre: s.nombre, categoria: s.categoria, descripcionPublica: s.descripcionPublica ?? s.descripcion_publica ?? 'Servicio de ejemplo de la instalación.', precioReferenciaCop: s.precioReferenciaCop ?? 0, requiereAsesoria: !!s.requiereAsesoria, activo: false }));
}

// Profesionales
console.log('Profesionales…');
const profs = [];
const actuales = lista((await intentar('profesionales', () => api('GET', '/agenda/profesionales'))) ?? []);
for (const [nombre, color, horario] of PROFESIONALES) {
  const p = actuales.find((x) => x.nombre === nombre) ?? (await intentar(`profesional ${nombre}`, () => api('POST', '/agenda/profesionales', { nombre, color })));
  if (!p) continue;
  profs.push(p);
  await intentar(`jornada ${nombre}`, () => api('PUT', `/profesionales/${p.id}/jornada`, { dias: horario.map(([diaSemana, horaInicio, horaFin]) => ({ diaSemana, horaInicio, horaFin })) }));
}
for (const p of actuales.filter((x) => !PROFESIONALES.some(([n]) => n === x.nombre) && x.activo !== false)) {
  await intentar(`apagar profesional ${p.nombre}`, () => api('PATCH', `/agenda/profesionales/${p.id}`, { activo: false }));
}

// Quién hace cada servicio (Servicios › quién lo atiende): la agenda de la IA solo ofrece horas de esa profesional.
for (const fila of SERVICIOS) {
  const s = serv[fila[0]], p = profs[fila[9]];
  if (s && p) await intentar(`quién atiende ${fila[0]}`, () => api('POST', '/routing/matriz', { servicioId: s.id, profesionales: [p.id] }));
}

// Agenda de la IA: horario de la clínica, seña obligatoria y que la IA confirme cuando la seña está pagada.
console.log('Agenda de la IA…');
for (const [dia, activo, inicio, fin] of [[0, false, '09:00', '14:00'], [1, true, '09:00', '19:00'], [2, true, '09:00', '19:00'], [3, true, '09:00', '19:00'], [4, true, '09:00', '19:00'], [5, true, '09:00', '19:00'], [6, true, '08:00', '14:00']]) {
  await intentar(`horario ${dia}`, () => api('PUT', `/agenda-ia/horario/${dia}`, { activo, inicio, fin }));
}
await intentar('ajustes agenda IA', () => api('PATCH', '/agenda-ia/ajustes', { activo: true, iaConfirma: true, franjaMin: 30, horizonteDias: 21, capacidadFranja: 1, abonoActivo: true, abonoDias: 1, abonoTipo: 'monto', abonoValor: 40000 }));

// Pipeline
console.log('Pipeline…');
let pipelines = lista((await intentar('pipelines', () => api('GET', '/pipeline-asesoras/pipelines'))) ?? []);
let pipe = pipelines.find((p) => p.nombre === 'Recorrido del cliente');
if (!pipe) pipe = await intentar('pipeline', () => api('POST', '/pipeline-asesoras/pipelines', { nombre: 'Recorrido del cliente', descripcion: 'De la primera consulta por chat a la reserva y el paquete.', equipo: 'contact_center', tipoPersona: 'lead', etapas: ETAPAS }));
const etapas = pipe?.etapas ?? [];

// Clientas
console.log('Clientes…');
const clientas = [];
const yaClientas = lista((await intentar('listar clientas', () => api('GET', '/clientes?limite=50'))) ?? []);
for (const [i, [nombres, primerApellido, segundoApellido, documento, telefono, canalOrigen, nota]] of CLIENTAS.entries()) {
  clientas[i] = yaClientas.find((c) => c.documento === documento || (c.nombres === nombres && c.primerApellido === primerApellido)) ?? await intentar(`clienta ${nombres}`, () => api('POST', '/clientes', {
    nombres, primerApellido, segundoApellido, tipoDocumento: 'CC', documento, telefono,
    email: `${nombres.split(' ')[0].toLowerCase()}.${primerApellido.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '')}@ejemplo.test`,
    canalOrigen, notasComerciales: nota,
  }));
}

// Leads
console.log('Leads…');
const yaLeads = lista((await intentar('listar leads', () => api('GET', '/leads?limite=50'))) ?? []);
for (const [nombre, telefono, canal, notas, utmOrigen, utmCampana, pos] of LEADS) {
  const lead = yaLeads.find((l) => l.nombre === nombre) ?? await intentar(`lead ${nombre}`, () => api('POST', '/leads', { nombre, telefono, canal, notas, utmOrigen, ...(utmCampana ? { utmCampana } : {}) }));
  if (lead && pipe && etapas[pos]) await intentar(`mover ${nombre}`, () => api('POST', `/pipeline-asesoras/pipelines/${pipe.id}/mover`, { persona: { tipo: 'lead', id: lead.id }, etapaId: etapas[pos].id }));
}

// Citas
console.log('Primeras visitas…');
for (const [i, c] of clientas.entries()) {
  if (!c || !profs[0]) continue;
  const inicio = fechaHora(-21 - (i % 5) * 7 - 7 * Math.floor(i / 5), ['09:00', '10:00', '11:00', '15:00', '16:00'][i % 5]);
  const v = await intentar('valoración previa', () => api('POST', '/agenda/citas', { clienteId: c.id, profesionalId: profs[i % 3 === 1 ? 1 : 0].id, tipo: 'asesoria', motivo: 'Primera visita', inicio: mas(inicio, 0), fin: mas(inicio, 30) }));
  if (v) { await intentar('confirmar', () => api('POST', `/agenda/citas/${v.id}/transicion`, { estado: 'confirmada_local' })); await intentar('asistió', () => api('POST', `/agenda/citas/${v.id}/transicion`, { estado: 'asistio' })); }
}
console.log('Citas…');
const duracionDe = Object.fromEntries(SERVICIOS.map((s) => [s[0], s[7]]));
const nombreDe = Object.fromEntries(SERVICIOS.map((s) => [s[0], s[1]]));
const citas = [];
for (const [dia, hora, ic, ip, codigo, estado] of CITAS) {
  const c = clientas[ic]; const p = profs[ip];
  if (!c || !p) continue;
  const inicio = fechaHora(dia, hora);
  const tipo = 'servicio';
  const cita = await intentar(`cita ${codigo} ${inicio}`, () => api('POST', '/agenda/citas', { clienteId: c.id, profesionalId: p.id, tipo, motivo: nombreDe[codigo], inicio: mas(inicio, 0), fin: mas(inicio, duracionDe[codigo]) }));
  if (!cita) continue;
  citas.push({ cita, ic, codigo, estado, dia });
  if (estado !== 'propuesta') await intentar('confirmar', () => api('POST', `/agenda/citas/${cita.id}/transicion`, { estado: 'confirmada_local' }));
  if (estado === 'asistio' || estado === 'no_asistio') await intentar(estado, () => api('POST', `/agenda/citas/${cita.id}/transicion`, { estado }));
}
console.log(`  ${citas.length} citas`);

// Señas: las citas confirmadas de esta semana tienen su seña; la primera queda por validar.
console.log('Señas…');

function png(w, h) { const crc = (b) => { let c, t = []; for (let n = 0; n < 256; n++) { c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; } let x = 0xffffffff; for (const v of b) x = t[(x ^ v) & 0xff] ^ (x >>> 8); return (x ^ 0xffffffff) >>> 0; }; const ch = (tipo, datos) => { const l = Buffer.alloc(4); l.writeUInt32BE(datos.length); const td = Buffer.concat([Buffer.from(tipo), datos]); const c = Buffer.alloc(4); c.writeUInt32BE(crc(td)); return Buffer.concat([l, td, c]); }; const ih = Buffer.alloc(13); ih.writeUInt32BE(w, 0); ih.writeUInt32BE(h, 4); ih[8] = 8; ih[9] = 2; const filas = []; for (let y = 0; y < h; y++) { const f = Buffer.alloc(1 + w * 3); for (let x = 0; x < w; x++) { const v = (x * 7 + y * 3) % 256; f[1 + x * 3] = 240; f[2 + x * 3] = 240 - (y % 40 === 0 ? 120 : 0); f[3 + x * 3] = v > 250 ? 0 : 245; } filas.push(f); } return Buffer.concat([Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]), ch('IHDR', ih), ch('IDAT', deflateSync(Buffer.concat(filas))), ch('IEND', Buffer.alloc(0))]).toString('base64'); }
const PNG = png(360, 640);
let senas = 0;
for (const [k, { cita, ic, codigo, estado, dia }] of citas.entries()) {
  if (dia < 0 || estado !== 'confirmada_local') continue;
  const pago = await intentar('seña', () => api('POST', '/pagos', { clienteId: clientas[ic].id, concepto: `Seña · ${nombreDe[codigo]}`, montoCop: 40000, citaId: cita.id }));
  if (!pago) continue;
  await intentar('comprobante', () => api('POST', `/pagos/${pago.id}/comprobante`, { nombreArchivo: `comprobante-transferencia-${k + 1}.png`, tipoMime: 'image/png', contenidoBase64: PNG }));
  if (senas > 0) await intentar('validar seña', () => api('POST', `/pagos/${pago.id}/validar`, {}));
  senas += 1;
}
console.log(`  ${senas} señas`);

// Paquetes de sesiones (órdenes con cantidad) y sesiones ya hechas
console.log('Paquetes…');
for (const [ic, codigo, cantidad, hechas] of [[0, 'SERMRE', 4, 2], [2, 'SERFHI', 5, 2], [5, 'SERDRL', 6, 3], [10, 'SERFAN', 4, 1], [12, 'SERMRE', 4, 2]]) {
  const c = clientas[ic]; const s = serv[codigo];
  if (!c || !s) continue;
  const orden = await intentar(`paquete ${codigo}`, () => api('POST', '/ordenes', { clienteId: c.id, notas: `Paquete de ${cantidad} sesiones`, items: [{ servicioId: s.id, cantidad }] }));
  if (orden) await intentar('emitir paquete', () => api('POST', `/ordenes/${orden.id}/emitir`, {}));
  const item = orden?.items?.[0];
  if (!item) continue;
  for (let n = 0; n < hechas; n += 1) await intentar('sesión hecha', () => api('POST', `/ordenes/${orden.id}/items/${item.id}/ejecutar`, {}));
}

// Protocolos: próxima sesión del paquete y reactivación
if (!process.env.FORZAR) {
console.log('Protocolos…');
for (const [codigo, nombre, hitos] of [
  ['SERMRE', 'Próximo masaje del paquete', [{ nombre: 'Agendar el próximo masaje del paquete', tipo: 'control', diasDesdeServicio: 28, ventanaDias: 10, pideFoto: false, guiaMensaje: 'Recuérdale con calidez que ya le toca su siguiente masaje del paquete y ofrécele dos horarios.', escalarA: 'recepcion' }]],
  ['SERFHI', 'Próximo facial del paquete', [{ nombre: 'Agendar el próximo facial', tipo: 'control', diasDesdeServicio: 25, ventanaDias: 10, pideFoto: false, guiaMensaje: 'Recuérdale que ya toca su siguiente facial hidratante y ofrécele horarios.', escalarA: 'recepcion' }]],
  ['SERRIT', 'Volver al spa', [{ nombre: 'Volver a los 60 días', tipo: 'reactivacion', diasDesdeServicio: 60, ventanaDias: 15, pideFoto: false, guiaMensaje: 'Invítala a regalarse otro momento de descanso en Serena.', escalarA: 'recepcion' }]],
]) {
  const s = serv[codigo];
  if (!s) continue;
  const prot = await intentar(`protocolo ${nombre}`, () => api('POST', '/protocolos', { nombre, descripcion: 'Para que nadie deje su paquete a medias.', servicioId: s.id, confirmadoPorNegocio: true, hitos }));
  if (!prot) continue;
  for (const ic of codigo === 'SERMRE' ? [0, 12] : codigo === 'SERFHI' ? [2] : [11]) {
    await intentar('instanciar protocolo', () => api('POST', '/protocolos/instanciar', { protocoloId: prot.id, clienteId: clientas[ic].id, profesionalId: profs[ic === 2 ? 1 : 0]?.id, ejecutadoEn: codigo === 'SERRIT' ? fechaCorta(-75) : fechaCorta(-24) }));
  }
}

// Promoción y campañas (borrador; no se envían)
console.log('Promoción y campañas…');
if (serv['SERMRE'] && serv['SERFHI']) {
  await intentar('promoción', () => api('POST', '/promociones', { alcance: 'servicios', servicioId: null, servicioIds: [serv['SERRIT'].id, serv['SERPAR'].id], categorias: [], publico: 'todos', mencion: 'puede_ofrecer', inicio: fechaCorta(-10), fin: '2026-12-31', descripcion: 'Diciembre: bono de regalo del Ritual Serena o del Día de spa en pareja con 10 % de descuento.', habilitada: true }));
}
await intentar('campaña', () => api('POST', '/campanas', { nombre: 'Te extrañamos en Serena', segmento: 'reactivacion_vida_util', mensaje: 'Hola, te escribimos de Serena Spa. Hace un tiempo no te vemos y queremos regalarte un momento para ti. ¿Te reservamos un horario esta semana?' }));
await intentar('campaña 2', () => api('POST', '/campanas', { nombre: 'Paquetes a medias: tu próxima sesión', segmento: 'parcial_con_saldo', mensaje: 'Hola, en Serena Spa todavía tienes sesiones de tu paquete. ¿Te apartamos la próxima?' }));

}
await actividadReciente();
console.log(fallos === 0 ? '\nListo.' : `\nTerminó con ${fallos} aviso(s).`);
