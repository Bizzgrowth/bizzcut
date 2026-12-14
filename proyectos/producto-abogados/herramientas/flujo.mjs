#!/usr/bin/env node
// Deja en el CRM y en Chatwoot LOCALES lo que produce la conversación de la demo (datos ficticios), por las mismas APIs
// que usa la asistente (interno/agente): franjas libres reales de la consulta laboral, la conversación de Sebastián en
// Chatwoot, su ficha, la consulta apartada por la agenda de la IA y el pago de la consulta con la foto del comprobante
// (queda «por validar»); y la conversación de Marta Lucía (clienta con expediente) que pregunta cómo va su caso y luego
// pide una opinión legal → pasa a su abogado. Sin LLM (no hay clave del modelo en este equipo): los textos de Inés son los
// fijos de scripts/ia-vega.mjs y, el del caso, la etapa y la próxima fecha que el CRM guarda en su ficha.
// Uso (desde repo/):  node ../herramientas/flujo.mjs <paso> [json]   pasos: franjas | ficha | sebastian | marta | ver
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
if (paso === 'franjas') {
  const f = await interno('GET', `/agenda-ia/franjas?servicio=${encodeURIComponent('Consulta inicial laboral')}&dias=7`);
  console.log(JSON.stringify(f).slice(0, 3000));
  est.franjas = f.franjas ?? f; guardar();
}
if (paso === 'ficha') {
  // lo que el CRM tiene de Marta Lucía (la ficha que lee la IA), por su número
  const cs = await api('GET', '/clientes?limite=50&q=Cifuentes');
  const c = (Array.isArray(cs) ? cs : cs.items).find((x) => /Cifuentes/.test(x.primerApellido ?? x.nombreCompleto ?? JSON.stringify(x)));
  est.marta = c?.id; guardar();
  console.log(JSON.stringify(await interno('GET', `/ficha?personaTipo=cliente&personaId=${c.id}`)).slice(0, 2500));
}
if (paso === 'sebastian') {
  const { inicio, textos } = JSON.parse(process.argv[3]);
  const c = await conversacion('Sebastián Torres Muñoz', '+573900002301', textos);
  est.sebConv = c.conv; est.sebContacto = c.contacto;
  const yaC = await api('GET', '/clientes?limite=50&q=1036458217'); const cli = (Array.isArray(yaC) ? yaC : yaC.items).find((x) => JSON.stringify(x).includes('1036458217')) ?? await api('POST', '/clientes', { nombres: 'Sebastián', primerApellido: 'Torres', segundoApellido: 'Muñoz', tipoDocumento: 'CC', documento: '1036458217', telefono: '3900002301', email: 'sebastian.torres@correo.test', canalOrigen: 'whatsapp', notasComerciales: 'Escribió por WhatsApp el domingo en la noche. Lo despidieron sin justa causa el viernes. Consulta laboral virtual.' });
  est.sebCliente = cli.id;
  const a = await interno('POST', '/agenda-ia/apartar', { inicio, conversacionId: String(c.conv), servicio: 'Consulta inicial laboral', idempotencia: `cw-${c.conv}-sebastian-1`, clienteId: cli.id });
  console.log('apartar', JSON.stringify(a)); est.reserva = a.reservaId;
  const pago = await api('POST', '/pagos', { clienteId: cli.id, concepto: 'Consulta inicial laboral', montoCop: 150000, reservaIaId: a.reservaId });
  est.pago = pago.id;
  const png = readFileSync('../video/assets/comprobante.png').toString('base64');
  const comp = await api('POST', `/pagos/${pago.id}/comprobante`, { nombreArchivo: 'comprobante-transferencia.png', tipoMime: 'image/png', contenidoBase64: png });
  console.log('pago', pago.id, 'comprobante', JSON.stringify(comp).slice(0, 200));
  guardar();
}
if (paso === 'marta') {
  const { textos, nota } = JSON.parse(process.argv[3]);
  const c = await conversacion('Marta Lucía Cifuentes Rojas', '+573909990104', textos);
  est.martaConv = c.conv; guardar();
  // el traspaso, como lo hace el agente: nota privada, abrir y equipo de escalado
  await cw('POST', `/conversations/${c.conv}/messages`, { content: nota, message_type: 'outgoing', content_type: 'text', private: true }, env.CHATWOOT_BOT_TOKEN);
  await cw('POST', `/conversations/${c.conv}/toggle_status`, { status: 'open' }, env.CHATWOOT_BOT_TOKEN).catch((e) => console.log('toggle', String(e).slice(0, 200)));
  await cw('POST', `/conversations/${c.conv}/assignments`, { team_id: Number(env.CHATWOOT_EQUIPO_ESCALADO_ID) }).catch((e) => console.log('equipo', String(e).slice(0, 200)));
  console.log('marta', c.conv);
}
if (paso === 'ver') console.log(JSON.stringify(est, null, 1));
