// Lo que hacen el agente de IA y el cotizador por WhatsApp, contra la API real del CRM (sin Chatwoot ni modelo de chat):
//   node flujo.mjs visita                 lead «Gabriela López» (WhatsApp) + la visita apartada el martes 10:00 (agenda de la IA)
//   node flujo.mjs nota                   el maestro manda la nota de voz y 2 fotos → borrador por partidas (respuesta real)
//   node flujo.mjs texto "<mensaje>"      el maestro responde / escribe «Aprobar»
//   node flujo.mjs get <ruta>             GET a la API con la sesión del dueño
// Lee el .env del clon (tokens y contraseñas: nunca se imprimen). Las respuestas van a registro/flujo_<paso>.json.
import { readFileSync, writeFileSync } from 'node:fs';
const R = new URL('..', import.meta.url).pathname;
const env = Object.fromEntries(readFileSync(R + 'repo/.env', 'utf8').split('\n').filter((l) => /^[A-Z0-9_]+=/.test(l)).map((l) => [l.split('=')[0], l.slice(l.indexOf('=') + 1)]));
const API = `http://localhost:${env.API_PUERTO}/api`;
const SRV = { authorization: `Bearer ${env.AGENTE_TOKEN_SERVICIO}`, 'content-type': 'application/json' };
const MAESTRO = '573909990104';
let token = '', cuentaId = '';
async function api(metodo, ruta, cuerpo, h = null) {
  const r = await fetch(API + ruta, {
    method: metodo,
    headers: h ?? { 'content-type': 'application/json', ...(token ? { authorization: `Bearer ${token}` } : {}), ...(cuentaId ? { 'x-cuenta-id': cuentaId } : {}) },
    body: cuerpo ? JSON.stringify(cuerpo) : undefined,
  });
  const t = await r.text();
  let d; try { d = JSON.parse(t); } catch { d = t; }
  if (!r.ok) throw new Error(`${metodo} ${ruta} → ${r.status} ${t.slice(0, 600)}`);
  return d;
}
async function entrar() {
  const s = await api('POST', '/sesion', { email: env.SEED_OWNER_EMAIL, contrasena: env.SEED_OWNER_PASSWORD });
  token = s.token ?? s.accessToken ?? s.tokenAcceso;
  const c = (await api('GET', '/cuentas')).items ?? [];
  cuentaId = (c.find((x) => /horizonte/i.test(x.nombre)) ?? c[0])?.id ?? '';
}
const guardar = (n, d) => { writeFileSync(`${R}registro/flujo_${n}.json`, JSON.stringify(d, null, 1)); console.log(JSON.stringify(d, null, 1).slice(0, 3000)); };
// el martes siguiente a las 10:00 en Quito (UTC-5)
function martes10() {
  const d = new Date(Date.now() - 5 * 3600e3);
  let k = (2 - d.getUTCDay() + 7) % 7 || 7;
  const f = new Date(Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), d.getUTCDate() + k, 15, 0, 0));
  return f.toISOString();
}

const [, , paso, arg] = process.argv;
if (paso === 'visita') {
  await entrar();
  const ya = ((await api('GET', '/leads?limite=50')).items ?? []).find((l) => l.nombre === 'Gabriela López');
  const lead = ya ?? await api('POST', '/leads', { nombre: 'Gabriela López', telefono: '3900000102', canal: 'whatsapp', notas: 'Baño de su departamento en Cumbayá, 2 × 2,5 m. Quiere cambiar piso, azulejos, inodoro y ducha.', utmOrigen: 'organico' });
  const franjas = await api('GET', `/interno/agente/agenda-ia/franjas?dias=7&servicio=${encodeURIComponent('Remodelación de baño')}`, null, SRV);
  const ap = await api('POST', '/interno/agente/agenda-ia/apartar', { inicio: arg || martes10(), conversacionId: '101', idempotencia: 'video-gabriela-lopez-1', servicioInteres: 'Remodelación de baño', leadId: lead.id }, SRV);
  guardar('visita', { lead: { id: lead.id, nombre: lead.nombre }, franjas: (franjas.franjas ?? []).slice(0, 12), apartar: ap });
} else if (paso === 'nota') {
  const audio = readFileSync(R + 'voz/guia/04_seguimiento.mp3').toString('base64'); // el contenido da igual: la transcripción es la del servicio de demo
  const fotos = ['bano_antes_1.jpg', 'bano_antes_2.jpg'].map((f) => ({ base64: readFileSync(R + 'demo/fotos/' + f).toString('base64'), tipo: 'image/jpeg' }));
  const d = await api('POST', '/interno/agente/presupuestos-obra/turno', { telefono: MAESTRO, audioBase64: audio, audioTipo: 'audio/mpeg', fotos }, SRV);
  guardar('nota', d);
} else if (paso === 'texto') {
  const d = await api('POST', '/interno/agente/presupuestos-obra/turno', { telefono: MAESTRO, texto: arg }, SRV);
  if (d.pdfBase64) { writeFileSync(`${R}registro/${d.pdfNombre || 'presupuesto.pdf'}`, Buffer.from(d.pdfBase64, 'base64')); d.pdfBase64 = `(${d.pdfBase64.length} b64)`; }
  guardar('texto_' + (/aprobar/i.test(arg) ? 'aprobar' : 'respuesta'), d);
} else if (paso === 'get') {
  await entrar();
  guardar('get', await api('GET', arg));
} else console.log('paso desconocido');
