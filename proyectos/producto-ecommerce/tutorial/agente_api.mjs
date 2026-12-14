// Las mismas llamadas que hace el agente de IA con sus herramientas (consultar_stock, crear_pedido, confirmar_contraentrega,
// estado_pedido), contra la API interna real del CRM con el token de servicio del .env (no se imprime).
// node agente_api.mjs stock "<consulta>" [talla] [color] | pedido '<json>' | confirmar <n> | estado <n>
import { readFileSync } from 'node:fs';
const env = Object.fromEntries(readFileSync((process.env.CAP_REPO ? process.env.CAP_REPO + '/.env' : new URL('./repo/.env', import.meta.url)), 'utf8').split('\n').filter(l => /^[A-Z0-9_]+=/.test(l)).map(l => [l.split('=')[0], l.slice(l.indexOf('=') + 1)]));
const B = `http://localhost:${env.API_PUERTO || 4000}/api/interno/agente/tienda`;
const h = { authorization: `Bearer ${env.AGENTE_TOKEN_SERVICIO}`, 'content-type': 'application/json' };
const [, , acc, a1, a2, a3] = process.argv;
let r;
if (acc === 'stock') r = await fetch(`${B}/stock?` + new URLSearchParams({ consulta: a1, ...(a2 ? { talla: a2 } : {}), ...(a3 ? { color: a3 } : {}) }), { headers: h });
else if (acc === 'pedido') r = await fetch(`${B}/pedidos`, { method: 'POST', headers: h, body: a1 });
else if (acc === 'confirmar') r = await fetch(`${B}/pedidos/${a1}/confirmar`, { method: 'POST', headers: h });
else if (acc === 'estado') r = await fetch(`${B}/pedidos/${a1}`, { headers: h });
console.log(r.status, JSON.stringify(await r.json(), null, 1));
