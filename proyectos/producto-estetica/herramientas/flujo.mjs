#!/usr/bin/env node
// Deja en el CRM y en Chatwoot LOCALES lo que produce la conversación de la demo (datos ficticios), por las mismas APIs
// que usa la asistente: la conversación de Sara en Chatwoot, su ficha, el cupo apartado por la agenda de la IA
// (interno/agente/agenda-ia), la seña ligada a esa reserva con la foto del comprobante; y la conversación de Tatiana
// (pregunta médica) pasada a la profesional. Sin LLM: los textos de la asistente son los fijos de scripts/ia-aura.mjs.
// Uso (desde repo/):  node ../herramientas/flujo.mjs <paso>   pasos: sara | reserva | tatiana | ver
import { readFileSync, writeFileSync, existsSync } from 'node:fs';
const env = {}; for (const l of readFileSync('.env', 'utf8').split(/\r?\n/)) { const m = /^([A-Z0-9_]+)=(.*)$/.exec(l); if (m) env[m[1]] = m[2]; }
const ESTADO = '../herramientas/flujo_estado.json';
const est = existsSync(ESTADO) ? JSON.parse(readFileSync(ESTADO, 'utf8')) : {};
const guardar = () => writeFileSync(ESTADO, JSON.stringify(est, null, 1));
const API = `http://localhost:${env.API_PUERTO}/api`;
const CW = `http://localhost:${env.CHATWOOT_PUERTO}/api/v1/accounts/${env.CHATWOOT_CUENTA_ID}`;
let token = '', cuentaId = '';
async function api(m, ruta, cuerpo, h = {}) {
  const r = await fetch(API + ruta, { method: m, headers: { 'content-type': 'application/json', ...(token ? { authorization: `Bearer ${token}` } : {}), ...(cuentaId ? { 'x-cuenta-id': cuentaId } : {}), ...h }, body: cuerpo === undefined ? undefined : JSON.stringify(cuerpo) });
  const t = await r.text(); let d; try { d = JSON.parse(t); } catch { d = t; }
  if (!r.ok) throw new Error(`${m} ${ruta} -> ${r.status} ${typeof d === 'string' ? d : JSON.stringify(d)}`.slice(0, 900));
  return d;
}
const interno = (m, ruta, cuerpo) => api(m, '/interno/agente' + ruta, cuerpo, { authorization: `Bearer ${env.AGENTE_TOKEN_SERVICIO}` });
async function cw(m, ruta, cuerpo, tok = env.CHATWOOT_TOKEN) {
  const r = await fetch(CW + ruta, { method: m, headers: { api_access_token: tok, 'content-type': 'application/json' }, body: cuerpo ? JSON.stringify(cuerpo) : undefined });
  const t = await r.text(); let d; try { d = JSON.parse(t); } catch { d = t; }
  if (!r.ok) throw new Error(`CW ${m} ${ruta} -> ${r.status} ${t.slice(0, 500)}`);
  return d;
}
const pausa = (ms) => new Promise((r) => setTimeout(r, ms));
async function sesion() {
  const s = await api('POST', '/sesion', { email: env.SEED_OWNER_EMAIL, contrasena: env.SEED_OWNER_PASSWORD });
  token = s.accessToken; cuentaId = s.usuario?.cuentaId ?? '';
  if (!cuentaId) { const cs = await api('GET', '/cuentas'); cuentaId = (Array.isArray(cs) ? cs : cs.items).find((c) => c.estado === 'activa').id; }
}
async function conversacion(nombre, telefono, mensajes) {
  const inbox = Number(env.CHATWOOT_INBOX_ID);
  const ya = (await cw('GET', '/contacts/search?q=' + encodeURIComponent(telefono))).payload;
  let contacto, src;
  if (ya.length) { contacto = ya[0]; src = (await cw('POST', `/contacts/${contacto.id}/contact_inboxes`, { inbox_id: inbox })).source_id; }
  else { const c = await cw('POST', '/contacts', { inbox_id: inbox, name: nombre, phone_number: telefono }); contacto = c.payload.contact; src = c.payload.contact_inbox.source_id; }
  const conv = await cw('POST', '/conversations', { source_id: src, inbox_id: inbox, contact_id: contacto.id });
  for (const [tipo, txt] of mensajes) {
    if (tipo === 'foto') {
      const fd = new FormData(); fd.append('message_type', 'incoming');
      fd.append('attachments[]', new Blob([readFileSync('../video/assets/comprobante.png')], { type: 'image/png' }), 'comprobante.png');
      const r = await fetch(CW + `/conversations/${conv.id}/messages`, { method: 'POST', headers: { api_access_token: env.CHATWOOT_TOKEN }, body: fd });
      if (!r.ok) throw new Error('foto ' + r.status + ' ' + (await r.text()).slice(0, 300));
    } else if (tipo === 'in') await cw('POST', `/conversations/${conv.id}/messages`, { content: txt, message_type: 'incoming' });
    else await cw('POST', `/conversations/${conv.id}/messages`, { content: txt, message_type: 'outgoing' }, env.CHATWOOT_BOT_TOKEN);
    await pausa(1200);
  }
  return { conv: conv.id, contacto: contacto.id };
}

const paso = process.argv[2];
await sesion();
if (paso === 'sara') {
  // las franjas reales del sábado para láser de axilas
  const f = await interno('GET', `/agenda-ia/franjas?servicio=${encodeURIComponent('Depilación láser axilas')}&dias=7`);
  const sab = f.franjas.filter((x) => new Date(x.inicio).getUTCDay() === 6 || /T1[0-9]:/.test(x.inicio));
  console.log('franjas', JSON.stringify(f.franjas.slice(0, 40).map((x) => x.inicio)));
  est.franjas = f.franjas.map((x) => x.inicio); guardar();
}
if (paso === 'reserva') {
  const { inicio, textos } = JSON.parse(process.argv[3]);
  const c = await conversacion('Sara Valencia', '+573900001320', textos);
  est.saraConv = c.conv; est.saraContacto = c.contacto;
  const cli = await api('POST', '/clientes', { nombres: 'Sara', primerApellido: 'Valencia', segundoApellido: 'Ruiz', tipoDocumento: 'CC', documento: '1020456789', telefono: '3900001320', email: 'sara.valencia@ejemplo.test', canalOrigen: 'whatsapp', notasComerciales: 'Escribió por WhatsApp a las 23:10. Láser de axilas, sábado.' });
  est.saraCliente = cli.id;
  const a = await interno('POST', '/agenda-ia/apartar', { inicio, conversacionId: String(c.conv), servicio: 'Depilación láser axilas', idempotencia: `cw-${c.conv}-sara-1`, clienteId: cli.id });
  console.log('apartar', JSON.stringify(a)); est.reserva = a.reservaId;
  const k = await interno('POST', '/agenda-ia/confirmar', { reservaId: a.reservaId, conversacionId: String(c.conv), perfil: ['nombre', 'documento'] });
  console.log('confirmar', JSON.stringify(k));
  const pago = await api('POST', '/pagos', { clienteId: cli.id, concepto: 'Seña · Depilación láser axilas', montoCop: 50000, reservaIaId: a.reservaId });
  est.pago = pago.id;
  const png = readFileSync('../video/assets/comprobante.png').toString('base64');
  const comp = await api('POST', `/pagos/${pago.id}/comprobante`, { nombreArchivo: 'comprobante-transferencia.png', tipoMime: 'image/png', contenidoBase64: png });
  console.log('pago', pago.id, 'comprobante', JSON.stringify(comp).slice(0, 200));
  guardar();
}
if (paso === 'tatiana') {
  const textos = JSON.parse(process.argv[3]);
  const c = await conversacion('Tatiana Rueda', '+573900001321', textos);
  est.tatianaConv = c.conv; guardar();
  // el traspaso, como lo hace el agente (integraciones/chatwoot.ts): nota privada, abrir y equipo de escalado
  await cw('POST', `/conversations/${c.conv}/messages`, { content: 'Agente de IA: paso esta conversación a una persona. Por qué: el cliente habla de síntomas o de su salud (un medicamento, una condición, un síntoma o una complicación); el agente no le da indicaciones profesionales: que la oriente una persona del equipo especializado por este chat.', message_type: 'outgoing', content_type: 'text', private: true }, env.CHATWOOT_BOT_TOKEN);
  await cw('POST', `/conversations/${c.conv}/toggle_status`, { status: 'open' }, env.CHATWOOT_BOT_TOKEN).catch((e) => console.log('toggle', String(e).slice(0, 200)));
  await cw('POST', `/conversations/${c.conv}/assignments`, { team_id: Number(env.CHATWOOT_EQUIPO_ESCALADO_ID) }).catch((e) => console.log('equipo', String(e).slice(0, 200)));
  console.log('tatiana', c.conv);
}
if (paso === 'ver') console.log(JSON.stringify(est, null, 1));
