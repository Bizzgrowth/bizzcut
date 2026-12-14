// Calzado Rivera: lleva el stock al catálogo nuevo (catalogo-calzado-rivera.xlsx) con entradas por la diferencia, y deja
// las tareas de hoy de la Dirección. Solo la API del panel. Correr desde la carpeta del repo (lee su .env).
import { readFileSync } from 'node:fs';
const env = Object.fromEntries(readFileSync('.env', 'utf8').split('\n').filter((l) => /^[A-Z0-9_]+=/.test(l)).map((l) => [l.split('=')[0], l.slice(l.indexOf('=') + 1).replace(/^(['"])(.*)\1$/, '$2')]));
const URL_BASE = `http://localhost:${env.API_PUERTO || '4000'}`;
const viejo = JSON.parse(readFileSync(process.argv[2], 'utf8'));
let token = '', cuentaId = '';
async function api(m, ruta, cuerpo) {
  let r;
  for (let i = 0; ; i++) {
    r = await fetch(`${URL_BASE}/api${ruta}`, { method: m, headers: { 'content-type': 'application/json', ...(token ? { authorization: `Bearer ${token}` } : {}), ...(cuentaId ? { 'x-cuenta-id': cuentaId } : {}) }, body: cuerpo === undefined ? undefined : JSON.stringify(cuerpo) });
    if (r.status !== 429 || i >= 8) break;
    await new Promise((ok) => setTimeout(ok, (Number(r.headers.get('retry-after')) || 15) * 1000 + 250));
  }
  const t = await r.text(); let d = null; try { d = t ? JSON.parse(t) : null; } catch { d = t; }
  if (!r.ok) throw new Error(`${m} ${ruta} -> ${r.status} ${JSON.stringify(d)}`.slice(0, 400));
  return d;
}
const lista = (r) => (Array.isArray(r) ? r : (r?.items ?? r?.datos ?? r?.filas ?? r?.resultados ?? []));
const s = await api('POST', '/sesion', { email: env.SEED_OWNER_EMAIL || 'owner@crm.local', contrasena: env.SEED_OWNER_PASSWORD });
token = s.accessToken; cuentaId = s.usuario?.cuentaId ?? '';
if (!cuentaId) { const cs = lista(await api('GET', '/cuentas')).filter((c) => c.estado === 'activa'); cuentaId = (cs.find((c) => c.nombre === 'Calzado Rivera') ?? cs[0]).id; }
// el catálogo nuevo, leído del script (misma fuente que el Excel)
const src = readFileSync('scripts/datos-rivera.mjs', 'utf8');
const nuevo = {};
for (const m of src.matchAll(/\["([A-Z]{3})",[\s\S]*?\{ ([^}]*) \}\]/g)) {
  for (const c of m[2].matchAll(/("?)([^":,]+)\1: (\[[^\]]*\])/g)) nuevo[`${m[1]}|${c[2].trim()}`] = JSON.parse(c[3]);
}
const T = ['35', '36', '37', '38', '39', '40', '41', '42'];
const sinT = (x) => x.normalize('NFD').replace(/[̀-ͯ]/g, '');
const bodegas = lista(await api('GET', '/inventario/bodegas'));
const principal = bodegas.find((b) => b.nombre === 'Bodega Bucaramanga');
const productos = lista(await api('GET', '/inventario/productos?inactivos=si'));
const porSku = new Map(productos.map((p) => [String(p.codigoBarras).toUpperCase(), p]));
let entradas = 0, pares = 0, sinProducto = [];
for (const [k, st] of Object.entries(nuevo)) {
  const [pre, color] = k.split('|');
  const v = viejo[k]; if (!v) { sinProducto.push(k); continue; }
  for (let i = 0; i < 8; i++) {
    const d = st[i] - v[i]; if (d <= 0) continue;
    const w = sinT(color).toUpperCase().split(/\s+/);
    const p = porSku.get(`${pre}-${w.length === 1 ? w[0].slice(0, 3) : w[0].slice(0, 3) + w[1][0]}-${T[i]}`);
    if (!p) { sinProducto.push(`${k} ${T[i]}`); continue; }
    await api('POST', '/inventario/movimientos', { tipo: 'entrada', productoId: p.id, cantidad: d, bodegaDestinoId: principal.id, lote: 'COL-2026', vence: '2030-12-31', proveedor: 'Fábrica Rivera', sinCosto: false, nota: 'Inventario inicial (catalogo-calzado-rivera.xlsx)' });
    entradas++; pares += d;
  }
}
console.log(`entradas ${entradas} · ${pares} pares${sinProducto.length ? ' · sin producto: ' + sinProducto.join(', ') : ''}`);
// tareas de hoy
const hoy = new Date(Date.now() - 5 * 3600_000).toISOString().slice(0, 10);
const clientes = lista(await api('GET', '/clientes?limite=50'));
const nombre = (c) => `${c.nombre ?? c.nombres ?? ''} ${c.apellido ?? c.apellidos ?? ''} ${c.nombreCompleto ?? ''}`;
const TAREAS = [
  ['Valeria', 'Llamar: cambio de talla 37 → 38, pedido N.º 1009', '10:30'],
  ['Mauricio', 'Confirmar contraentrega y dirección, pedido N.º 1008', '11:00'],
];
for (const [quien, titulo, hora] of TAREAS) {
  const c = clientes.find((x) => nombre(x).includes(quien) || JSON.stringify(x).includes(quien));
  if (!c) { console.log('sin cliente', quien); continue; }
  const ya = lista(await api('GET', `/clientes/${c.id}/tareas`).then((r) => r?.tareas ?? r));
  if (ya.some((t) => t.titulo === titulo)) { console.log('ya estaba', titulo); continue; }
  await api('POST', `/clientes/${c.id}/tareas`, { titulo, fecha: hoy, hora, responsableId: undefined });
  console.log('tarea', titulo);
}
const ex = lista(await api('GET', '/inventario/existencias'));
const tb = productos.find((p) => p.codigoBarras === 'TBC-BLA-40');
console.log('TBC-BLA-40 =', ex.filter((e) => e.productoId === tb.id).reduce((a, e) => a + Number(e.cantidad ?? e.unidades ?? 0), 0));
