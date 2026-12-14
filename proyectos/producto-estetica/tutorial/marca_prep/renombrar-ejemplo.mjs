#!/usr/bin/env node
// Renombra el lead y la clienta de la semilla base («Carlos (ejemplo)», «Ana Ejemplo (ejemplo)») con nombres ficticios
// creíbles, para que ninguna pantalla muestre «(ejemplo)». Uso (desde la carpeta del .env): node renombrar-ejemplo.mjs
import { readFileSync } from 'node:fs';
const env = {};
for (const l of readFileSync('.env', 'utf8').split(/\r?\n/)) { const m = /^([A-Z0-9_]+)=(.*)$/.exec(l); if (m) env[m[1]] = m[2]; }
const B = `http://localhost:${env.API_PUERTO ?? 4000}/api`; let token = '', cuentaId = '';
const api = async (m, r, c) => { const x = await fetch(B + r, { method: m, headers: { 'content-type': 'application/json', ...(token ? { authorization: `Bearer ${token}` } : {}), ...(cuentaId ? { 'x-cuenta-id': cuentaId } : {}) }, body: c === undefined ? undefined : JSON.stringify(c) }); const t = await x.text(); if (!x.ok) throw new Error(`${m} ${r} -> ${x.status} ${t.slice(0, 300)}`); return t ? JSON.parse(t) : null; };
const s = await api('POST', '/sesion', { email: env.SEED_OWNER_EMAIL, contrasena: env.SEED_OWNER_PASSWORD });
const lista = (d) => (Array.isArray(d) ? d : d?.items ?? d?.datos ?? []);
token = s.accessToken; cuentaId = s.usuario?.cuentaId ?? '';
if (!cuentaId) { const cs = lista(await api('GET', '/cuentas')).filter((c) => c.estado === 'activa'); cuentaId = (cs.find((c) => /aura|serena/i.test(c.nombre ?? '')) ?? cs[0]).id; }
let n = 0;
for (let cursor = null, i = 0; i < 20; i++) {
  const d = await api('GET', `/leads?limite=50${cursor ? `&cursor=${cursor}` : ''}`);
  for (const l of lista(d)) if (/\(ejemplo\)/i.test(l.nombre ?? '')) { await api('PATCH', `/leads/${l.id}`, { nombre: 'Carlos Andrés Medina' }); n++; }
  cursor = d?.siguienteCursor ?? d?.cursor ?? null; if (!cursor) break;
}
const cl = await api('GET', '/clientes?limite=50').catch(() => null);
for (const c of lista(cl)) {
  const txt = JSON.stringify(c);
  if (/\(ejemplo\)/i.test(txt)) { await api('PATCH', `/clientes/${c.id}`, { nombres: 'Ana Lucía', primerApellido: 'Rojas', segundoApellido: 'Peña' }).then(() => n++).catch((e) => console.warn('  ! cliente:', e.message)); }
}
console.log(`Renombrados: ${n}.`);
