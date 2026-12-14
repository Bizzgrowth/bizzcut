// La conversación de WhatsApp de la clienta de la prueba (Marcela Rojas) en la bandeja de Chatwoot: es a donde el CRM le
// manda el PDF al aprobar. Lee CHATWOOT_* del .env del clon (los tokens nunca se imprimen).
//   node chatwoot_marcela.mjs [telefono]
import { readFileSync } from 'node:fs';
const R = new URL('..', import.meta.url).pathname;
const env = Object.fromEntries(readFileSync(R + 'marca/.env', 'utf8').split('\n').filter((l) => /^[A-Z0-9_]+=/.test(l)).map((l) => [l.split('=')[0], l.slice(l.indexOf('=') + 1)]));
const tel = process.argv[2] || '+573900002101';
const base = `http://127.0.0.1:${env.CHATWOOT_PUERTO || 3010}/api/v1/accounts/${env.CHATWOOT_CUENTA_ID}`;
const h = { api_access_token: env.CHATWOOT_TOKEN, 'content-type': 'application/json' };
async function cw(metodo, ruta, cuerpo) {
  const r = await fetch(base + ruta, { method: metodo, headers: h, body: cuerpo ? JSON.stringify(cuerpo) : undefined });
  const t = await r.text();
  if (!r.ok) throw new Error(`${metodo} ${ruta.split('?')[0]} → ${r.status} ${t.slice(0, 300)}`);
  return JSON.parse(t);
}
const inbox = +env.CHATWOOT_INBOX_ID;
const digitos = tel.replace(/\D/g, '').slice(-10);
let contacto = ((await cw('GET', `/contacts/search?q=${digitos}`)).payload ?? []).find((c) => (c.phone_number ?? '').endsWith(digitos));
let fuente = contacto?.contact_inboxes?.find((ci) => ci.inbox?.id === inbox)?.source_id;
if (!contacto) {
  const d = await cw('POST', '/contacts', { name: 'Marcela Rojas', phone_number: tel, inbox_id: inbox });
  contacto = d.payload?.contact ?? d.payload;
  fuente = d.payload?.contact_inbox?.source_id;
}
if (!fuente) fuente = (await cw('POST', `/contacts/${contacto.id}/contact_inboxes`, { inbox_id: inbox })).source_id;
const convs = (await cw('GET', `/contacts/${contacto.id}/conversations`)).payload ?? [];
let conv = convs[0];
if (!conv) {
  conv = await cw('POST', '/conversations', { source_id: fuente, inbox_id: inbox, contact_id: contacto.id, status: 'open' });
  await cw('POST', `/conversations/${conv.id}/messages`, { content: 'Hola, ¿me pueden mandar el presupuesto de la sala cuando lo tengan? Gracias.', message_type: 'incoming' });
}
console.log('CHATWOOT contacto', contacto.id, 'conversación', conv.id, 'tel …' + digitos.slice(-4));
