// Página real del simulador de WhatsApp (marca/meta-simulador/publico) servida tal cual, con una API de estado que
// reproduce la conversación del maestro con las respuestas REALES que dio el CRM (registro/flujo_*.json).
// No hay Chatwoot ni agente corriendo: el estado avanza por pasos para las capturas.  GET /control?paso=N
// Uso: node simulador_mock.mjs [puerto]
import { createServer } from 'node:http';
import { readFileSync, existsSync } from 'node:fs';
import { join, extname } from 'node:path';
const T = new URL('..', import.meta.url).pathname;
const PUB = join(T, 'marca/meta-simulador/publico');
const PUERTO = +(process.argv[2] || 4301);
let paso = 0, version = 1;
const MAESTRO = '573909990104';
const CLIENTES = [
  ['573909990101', 'Diego Fernández (SIMULADOR)'], ['573909990102', 'Marcela Rojas (SIMULADOR)'],
  ['573909990103', 'Paola Cevallos (SIMULADOR)'], ['573909990104', 'Wilson Rincón, maestro (SIMULADOR)'],
  ['573909990199', 'Verificador (SIMULADOR)'],
].map(([telefono, nombre]) => ({ telefono, nombre, creado: '2026-12-14T13:00:00.000Z', fija: true }));
const MUESTRAS = [
  { id: 'foto-ejemplo', tipo: 'imagen', titulo: 'Foto de prueba (ejemplo)' },
  { id: 'foto-producto', tipo: 'imagen', titulo: 'Foto de prueba (producto)' },
  { id: 'nota-de-voz', tipo: 'audio', titulo: 'Nota de voz de prueba' },
  { id: 'nota-voz-sala', tipo: 'audio', titulo: 'Nota de voz: sala de la Sra. Rojas' },
  { id: 'documento', tipo: 'documento', titulo: 'Documento PDF de prueba' },
];
const leer = (n) => { const p = join(T, 'registro', `flujo_${n}.json`); return existsSync(p) ? JSON.parse(readFileSync(p, 'utf8')) : { respuesta: `(falta ${n})` }; };
const hora = (h, m, s = 0) => new Date(Date.UTC(2026, 11, 14, h + 5, m, s)).toISOString();   // Bogotá UTC-5
function mensajes() {
  const nota = leer('nota'), resp = leer('texto_respuesta'), apr = leer('texto_aprobar');
  const ent = (id, creado, extra) => ({ wamid: 'wamid.ent' + id, telefono: MAESTRO, direccion: 'entrante', creado, entrega: { estado: 'entregado', intentos: 1, codigo: 200 }, ...extra });
  const sal = (id, creado, extra) => ({ wamid: 'wamid.sal' + id, telefono: MAESTRO, direccion: 'saliente', creado, estados: { sent: creado, delivered: creado, read: creado }, ...extra });
  const pdfNombre = apr.pdfNombre || 'P-0001.pdf';
  const lista = [
    [1, ent(1, hora(15, 41, 5), { tipo: 'audio', mediaId: 'nota-voz-sala', voz: true })],
    [2, sal(2, hora(15, 41, 52), { tipo: 'texto', texto: nota.respuesta })],
    [3, ent(3, hora(15, 42, 30), { tipo: 'texto', texto: 'Lavable premium en los muros. La ventana es de 2 por 1,20.' })],
    [4, sal(4, hora(15, 42, 58), { tipo: 'texto', texto: resp.respuesta })],
    [5, ent(5, hora(15, 43, 10), { tipo: 'texto', texto: 'Aprobar' })],
    [6, sal(6, hora(15, 43, 21), { tipo: 'texto', texto: (apr.respuesta || '').replace(/^.*\n/s, (l) => l) })],
    [6, sal(7, hora(15, 43, 22), { tipo: 'documento', mediaId: 'pdf', nombreArchivo: pdfNombre })],
  ];
  return lista.filter(([p]) => p <= paso).map(([, m]) => m);
}
const TIPOS = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.ogg': 'audio/ogg', '.pdf': 'application/pdf' };
createServer((req, res) => {
  const u = new URL(req.url, 'http://x');
  if (u.pathname === '/control') { paso = +u.searchParams.get('paso'); version++; res.end('paso ' + paso); return; }
  if (u.pathname === '/api/estado') {
    if (u.searchParams.has('version') && +u.searchParams.get('version') === version) { res.writeHead(204); return res.end(); }
    res.writeHead(200, { 'content-type': 'application/json; charset=utf-8' });
    return res.end(JSON.stringify({ version, negocio: { nombre: 'Pinturas Medina (SIMULADOR)', numero: '+573909990001' }, ttlHoras: 24, muestras: MUESTRAS, clientes: CLIENTES, mensajes: mensajes() }));
  }
  if (u.pathname.startsWith('/api/media/')) {
    const id = u.pathname.split('/').pop();
    const f = id === 'pdf' ? join(T, 'registro', (leer('texto_aprobar').pdfNombre || 'P-0001.pdf')) : join(T, 'marca/meta-simulador/muestras', id + '.ogg');
    if (existsSync(f)) {
      // con rangos, como un servidor de medios de verdad: el navegador lee la duración de la nota de voz
      const b = readFileSync(f), tipo = TIPOS[extname(f)], m = /bytes=(\d*)-(\d*)/.exec(req.headers.range || '');
      if (!m) { res.writeHead(200, { 'content-type': tipo, 'content-length': b.length, 'accept-ranges': 'bytes' }); return res.end(b); }
      const ini = m[1] ? +m[1] : Math.max(0, b.length - +m[2]), fin = m[1] && m[2] ? Math.min(+m[2], b.length - 1) : b.length - 1;
      res.writeHead(206, { 'content-type': tipo, 'content-length': fin - ini + 1, 'accept-ranges': 'bytes', 'content-range': `bytes ${ini}-${fin}/${b.length}` });
      return res.end(b.subarray(ini, fin + 1));
    }
    res.writeHead(404); return res.end();
  }
  const f = join(PUB, u.pathname === '/' ? 'index.html' : u.pathname.slice(1));
  if (f.startsWith(PUB) && existsSync(f)) { res.writeHead(200, { 'content-type': TIPOS[extname(f)] || 'application/octet-stream' }); return res.end(readFileSync(f)); }
  res.writeHead(404); res.end();
}).listen(PUERTO, '127.0.0.1', () => console.log('simulador (maqueta) en', PUERTO));
