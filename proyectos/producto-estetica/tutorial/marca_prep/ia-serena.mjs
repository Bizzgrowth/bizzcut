#!/usr/bin/env node
// Configura a Alma, la asistente de «Serena Spa» (negocio ficticio): datos del negocio, tono, seña para apartar,
// cuidados antes y después de cada servicio y la regla médica (lo de salud pasa a una persona). Publica al final.
// Uso (desde la carpeta del .env): node scripts/ia-serena.mjs
import { readFileSync } from 'node:fs';

const env = {};
for (const l of readFileSync('.env', 'utf8').split(/\r?\n/)) { const m = /^([A-Z0-9_]+)=(.*)$/.exec(l); if (m) env[m[1]] = m[2]; }
const URL_BASE = `http://localhost:${env.API_PUERTO ?? 4000}`;
let token = ''; let cuentaId = ''; let fallos = 0;
async function api(metodo, ruta, cuerpo) {
  const r = await fetch(`${URL_BASE}/api${ruta}`, { method: metodo, headers: { 'content-type': 'application/json', ...(token ? { authorization: `Bearer ${token}` } : {}), ...(cuentaId ? { 'x-cuenta-id': cuentaId } : {}) }, body: cuerpo === undefined ? undefined : JSON.stringify(cuerpo) });
  const t = await r.text(); let d = null; try { d = t ? JSON.parse(t) : null; } catch { d = t; }
  if (!r.ok) throw new Error(`${metodo} ${ruta} -> ${r.status} ${typeof d === 'string' ? d : JSON.stringify(d)}`.slice(0, 700));
  return d;
}
async function intentar(que, fn) { try { return await fn(); } catch (e) { fallos += 1; console.warn(`  ! ${que}: ${e.message}`); return null; } }

const s = await api('POST', '/sesion', { email: env.SEED_OWNER_EMAIL, contrasena: env.SEED_OWNER_PASSWORD });
token = s.accessToken; cuentaId = s.usuario?.cuentaId ?? '';
if (!cuentaId) { const cs = await api('GET', '/cuentas'); cuentaId = (Array.isArray(cs) ? cs : cs.items).find((c) => c.estado === 'activa').id; }

const revision = async () => { const r = await api('GET', '/ia'); return r?.revision ?? r?.borrador?.revision ?? r?.version ?? 0; };
async function seccion(clave, cambio) {
  const actual = await api('GET', `/ia/secciones/${clave}?estado=borrador`).catch(() => null);
  const base = actual?.valor ?? {};
  return intentar(`sección ${clave}`, async () => api('PATCH', `/ia/secciones/${clave}`, { valor: { ...base, ...cambio }, revision: actual?.revision ?? (await revision()) }));
}

console.log('Datos del negocio…');
await seccion('negocio', { nombre: 'Serena Spa', direccion: 'Carrera 11 # 84-42, Chicó, Bogotá', comoLlegar: 'Sobre la Carrera 11, a media cuadra del Parque de la 85. Parqueadero con convenio en el edificio.', telefono: '601 000 0000' });
console.log('Comportamiento…');
await seccion('comportamiento', {
  tono: 'calido',
  nombreAsistente: 'Alma',
  identidad: 'Eres Alma, la asistente de Serena Spa en Bogotá. Hablas con calma y calidez, tuteas, escribes mensajes cortos y amables, sin tecnicismos ni signos de más. Usas como mucho un emoji por mensaje (🌿). Atiendes de día y de noche: das el precio real de la carta apenas te lo piden y ofreces horarios libres reales de la agenda.',
  asesorar: 'Cuando pregunten por un servicio, di el precio y la duración (están en la carta) y, si existe, el precio del paquete. Si no saben qué elegir, pregunta qué buscan (relajarse, aliviar tensión, cuidar la piel, regalar) y recomienda uno o dos servicios. Menciona la promoción vigente solo si encaja.',
  agendar: 'Si muestra interés, ofrece dos o tres horarios libres reales del día que pidió y aparta el que elija. Para apartar se paga una seña de $40.000 que se descuenta del servicio: explícalo con naturalidad y pide el comprobante por este chat. Al confirmar, recuerda los cuidados de antes del servicio.',
  nuncaHacer: 'Nunca das consejo médico ni dices si alguien puede o no recibir un servicio por una condición de salud. Nunca opinas sobre embarazo, lactancia, medicamentos, alergias, várices, lesiones, cirugías recientes, presión arterial, enfermedades de la piel ni reacciones después de un servicio: en esos casos pasas la conversación a una persona sin dar indicaciones. Nunca prometes resultados. Nunca inventas precios ni horarios: solo los de la carta y la agenda.',
  motivosTraspaso: [
    'Embarazo, lactancia o búsqueda de embarazo',
    'Medicamentos, alergias, várices, presión alta o una enfermedad',
    'Lesión, cirugía reciente o dolor fuerte',
    'Reacción, irritación o molestia después de un servicio',
    'Pide cambiar o cancelar una reserva ya pagada',
    'Queja o reclamo',
  ],
  alPasarAPersona: 'Gracias por contarme. Como es un tema de salud, prefiero que lo revise una persona del equipo para darte una respuesta segura: ya le pasé tu mensaje y te escribe por aquí en cuanto pueda.',
  trasTraspaso: 'Ya está con una persona del equipo; te responde por aquí.',
});
console.log('Mensajes fijos…');
await seccion('mensajesFijos', {
  pedirAbono: 'Para apartar tu cita del {cuando} pedimos una seña de {monto}, que se descuenta del valor del servicio. Puedes transferir a la cuenta de ahorros de Serena Spa (cuenta 612-480733-25) y enviarme aquí la foto del comprobante. 🌿',
  graciasComprobante: ['¡Gracias! Recibí tu comprobante. En recepción lo validan y tu cita queda confirmada; te aviso por aquí.'],
});
console.log('Conocimiento…');
const TEMAS = [
  ['horario-atencion', 'datos_negocio', 'Horario del spa', 'Lunes a viernes de 9:00 a 19:00 y sábados de 8:00 a 14:00. Domingos y festivos cerrado. Por WhatsApp e Instagram respondemos las 24 horas.', ['horario', 'abren', 'atienden', 'sábado', 'domingo']],
  ['sena', 'criterio_negocio', 'Seña para apartar', 'Toda cita se aparta con una seña de $40.000 que se descuenta del valor del servicio. Se paga por transferencia y se envía el comprobante por el chat.', ['seña', 'anticipo', 'abono', 'apartar', 'reservar']],
  ['cancelacion', 'criterio_negocio', 'Cambios y cancelaciones', 'Se puede reprogramar sin costo hasta 24 horas antes y la seña queda a favor. Con menos de 24 horas o si no asiste, la seña no se devuelve.', ['cancelar', 'reprogramar', 'cambiar cita']],
  ['medios-pago', 'datos_negocio', 'Medios de pago', 'En el spa aceptamos tarjeta débito y crédito, transferencia y efectivo. La seña se paga por transferencia.', ['tarjeta', 'efectivo', 'transferencia', 'pago']],
  ['cuidados-masajes', 'reglas_servicios', 'Antes y después de un masaje', 'Llegar 10 minutos antes, evitar comidas pesadas 2 horas antes y tomar bastante agua después. Si hay alguna condición de salud, la revisa una persona del equipo antes de agendar.', ['antes del masaje', 'después del masaje', 'cuidados', 'masaje']],
  ['cuidados-faciales', 'reglas_servicios', 'Antes y después de un facial', 'Venir sin maquillaje, evitar exfoliantes y sol directo 3 días antes y después, y usar protector solar.', ['facial', 'maquillaje', 'cuidados', 'sol']],
  ['bonos-regalo', 'reglas_servicios', 'Bonos de regalo', 'Cualquier servicio se puede regalar con un bono a nombre de quien lo recibe, válido por 3 meses.', ['regalo', 'bono', 'regalar', 'tarjeta de regalo']],
  ['salud-derivacion', 'criterio_negocio', 'Preguntas de salud', 'La asistente no responde preguntas médicas: embarazo, lactancia, medicamentos, alergias, várices, lesiones o reacciones se pasan a una persona del equipo sin dar indicaciones.', ['embarazada', 'lactancia', 'medicamento', 'alergia', 'várices', 'lesión', 'reacción']],
];
const existentes = await api('GET', '/ia/conocimiento').catch(() => []);
const ya = new Set((Array.isArray(existentes) ? existentes : existentes?.items ?? []).map((e) => e.clave));
for (const [clave, categoria, tema, valor, palabrasClave] of TEMAS) {
  if (ya.has(clave)) continue;
  await intentar(`conocimiento ${clave}`, () => api('POST', '/ia/conocimiento', { clave, categoria, tema, valor, palabrasClave, visibleAgente: true, estado: 'vigente' }));
}

console.log('Publicar…');
await intentar('publicar', async () => api('POST', '/ia/publicar', { revision: await revision(), nota: 'Configuración de Serena Spa' }));
console.log(fallos ? `Terminó con ${fallos} aviso(s).` : 'Listo.');
