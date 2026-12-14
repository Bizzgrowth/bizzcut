#!/usr/bin/env node
// Servidor local del Estudio (editor de video con IA). Sin dependencias, solo en 127.0.0.1.
//
//   node servidor.js [--puerto 4800]      → http://127.0.0.1:4800
//
// - Es el ÚNICO que escribe proyectos/<p>/proyecto.json: la interfaz, el CLI (cli.js) y los scripts de motor/ le mandan
//   operaciones (ops.js). Cada cambio guarda versión, deshacer/rehacer y una línea de actividad, y se emite en vivo (SSE).
// - Trabajos pesados (importar, transcribir, analizar, colocar, exportar) = scripts de motor/ por CPU, con su log en vivo.
// - IA: el chat lanza Claude Code en modo headless (`claude -p`) con la sesión de la suscripción, sin API key.
const http = require('http'), fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const ops = require('./ops.js');

const ESTUDIO = __dirname;
const PROY = path.join(ESTUDIO, 'proyectos');
const KIT = path.join(ESTUDIO, '..', 'kit');
const PY = path.join(KIT, 'editor', '.venv', 'bin', 'python');
const BANCO = path.join(KIT, 'sonido', 'banco');
const CASA = require('os').homedir();
const argv = process.argv.slice(2);
const PUERTO = +(argv[argv.indexOf('--puerto') + 1] || 0) || 4800;

const MIME = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8',
  '.json': 'application/json; charset=utf-8', '.png': 'image/png', '.jpg': 'image/jpeg', '.svg': 'image/svg+xml', '.ttf': 'font/ttf',
  '.woff2': 'font/woff2', '.mp4': 'video/mp4', '.mov': 'video/quicktime', '.wav': 'audio/wav', '.mp3': 'audio/mpeg', '.txt': 'text/plain; charset=utf-8' };

// ---------------------------------------------------------------- proyectos en memoria
const estados = {};                         // nombre → { p, historial, futuro, escrito }
const rutaP = n => path.join(PROY, n, 'proyecto.json');
const valido = n => /^[a-z0-9][a-z0-9_-]{0,60}$/i.test(n || '');

function abrir(n) {
  if (!valido(n)) throw new Error('nombre de proyecto no válido');
  if (estados[n]) return estados[n];
  const txt = fs.readFileSync(rutaP(n), 'utf8');
  const e = estados[n] = { p: JSON.parse(txt), historial: [], futuro: [], escrito: txt };
  vigilar(n);
  return e;
}
function escribir(n, e) {
  const txt = JSON.stringify(e.p, null, 1);
  e.escrito = txt;
  const tmp = rutaP(n) + '.tmp';
  fs.writeFileSync(tmp, txt); fs.renameSync(tmp, rutaP(n));
  const dir = path.join(PROY, n, 'historial');
  fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(path.join(dir, `v${String(e.p._version).padStart(5, '0')}.json`), txt);
  const viejos = fs.readdirSync(dir).sort();
  for (const f of viejos.slice(0, Math.max(0, viejos.length - 300))) fs.rmSync(path.join(dir, f));
}
function actividad(n, autor, nota, extra = {}) {
  const a = { t: new Date().toISOString(), autor, nota, ...extra };
  fs.appendFileSync(path.join(PROY, n, 'actividad.jsonl'), JSON.stringify(a) + '\n');
  emitir(n, { tipo: 'actividad', ...a });
}
/** Guarda un estado nuevo del proyecto (con deshacer) y lo emite. */
function guardar(n, nuevo, autor, nota, cambiados, op) {
  const e = abrir(n);
  e.historial.push(e.p); if (e.historial.length > 200) e.historial.shift();
  e.futuro = [];
  nuevo._version = (e.p._version || 0) + 1;
  e.p = nuevo;
  escribir(n, e);
  emitir(n, { tipo: 'proyecto', version: nuevo._version, autor, nota, cambiados, proyecto: nuevo });
  if (nota) actividad(n, autor, nota, { op, cambiados });
}
function vigilar(n) {
  let reloj = null;
  fs.watch(path.join(PROY, n), (ev, f) => {
    if (f !== 'proyecto.json') return;
    clearTimeout(reloj);
    reloj = setTimeout(() => {                  // edición a mano del archivo (fuera del servidor): se adopta como un cambio más
      let txt; try { txt = fs.readFileSync(rutaP(n), 'utf8'); } catch { return; }
      const e = estados[n];
      if (!e || txt === e.escrito) return;
      try { guardar(n, JSON.parse(txt), 'externo', 'proyecto.json editado a mano', ['*'], 'externo'); } catch { /* a medio escribir */ }
    }, 250);
  }).on('error', () => { delete estados[n]; });      // carpeta borrada: se olvida el proyecto
}

// ---------------------------------------------------------------- eventos en vivo (SSE)
const clientes = new Set();
function emitir(n, datos) {
  const s = `data: ${JSON.stringify({ proyecto_nombre: n, ...datos })}\n\n`;
  for (const c of clientes) if (!c.p || c.p === n) c.res.write(s);
}
setInterval(() => { for (const c of clientes) c.res.write(': latido\n\n'); }, 20000);

// ---------------------------------------------------------------- trabajos (motor/*.py)
const trabajos = {};                         // id → { id, p, tipo, estado, log[] }
let nTrab = 0;
const SCRIPTS = { importar: 'importar.py', transcribir: 'transcribir.py', analizar: 'analizar.py', agrupar: 'agrupar.py',
  colocar: 'colocar.py', camara: 'camara.py', exportar: 'exportar.py', musica: 'musica.py', foto: 'foto.py' };
function trabajo(n, tipo, args = {}, autor = 'tú') {
  if (!SCRIPTS[tipo]) throw new Error(`trabajo desconocido: ${tipo}. Disponibles: ${Object.keys(SCRIPTS).join(', ')}`);
  const id = `w${++nTrab}`;
  const w = trabajos[id] = { id, p: n, tipo, estado: 'corriendo', log: [], inicio: Date.now(), autor };
  const hijo = spawn(PY, ['-u', path.join(ESTUDIO, 'motor', SCRIPTS[tipo]), n, JSON.stringify(args)],
    { cwd: ESTUDIO, env: { ...process.env, ESTUDIO_URL: `http://127.0.0.1:${PUERTO}`, ESTUDIO_AUTOR: autor, PYTHONUNBUFFERED: '1' } });
  w.hijo = hijo;
  emitir(n, { tipo: 'trabajo', id, trabajo: tipo, estado: 'corriendo', autor });
  actividad(n, autor, `▶ ${tipo}${Object.keys(args).length ? ' ' + JSON.stringify(args) : ''}`);
  const linea = buf => String(buf).split(/\r?\n|\r/).filter(Boolean).forEach(l => {
    w.log.push(l); if (w.log.length > 400) w.log.shift();
    emitir(n, { tipo: 'trabajo', id, trabajo: tipo, estado: 'corriendo', linea: l });
  });
  hijo.stdout.on('data', linea); hijo.stderr.on('data', linea);
  w.fin = new Promise(ok => hijo.on('close', c => {
    w.estado = c === 0 ? 'ok' : 'error';
    emitir(n, { tipo: 'trabajo', id, trabajo: tipo, estado: w.estado, ultima: w.log.slice(-3) });
    actividad(n, autor, `${c === 0 ? '✓' : '✗'} ${tipo}${c === 0 ? '' : ': ' + w.log.slice(-2).join(' · ')}`);
    ok(w.estado);
  }));
  return w;
}

// ---------------------------------------------------------------- IA: Claude Code headless (suscripción, sin API key)
const ia = {};                               // proyecto → { hijo, sesion }
function iaPreguntar(n, mensaje, ctx = {}) {
  const st = ia[n] = ia[n] || { sesion: leerSesion(n) };
  if (st.hijo) throw new Error('la IA todavía está trabajando en el pedido anterior');
  const sistema = `Estás dentro del Estudio (editor de video web). Proyecto abierto: "${n}". ` +
    `Cabezal en ${(+ctx.t || 0).toFixed(2)} s.` + (ctx.seleccion ? ` Seleccionado: ${ctx.seleccion}.` : '') +
    ` Sigue estudio/CLAUDE.md: todo cambio va por \`node cli.js ${n} ...\` para que se vea en vivo.`;
  const args = ['-p', '--output-format', 'stream-json', '--verbose', '--permission-mode', 'acceptEdits',
    '--allowedTools', `Bash(node cli.js:*),Bash(node ${ESTUDIO}/cli.js:*),Read,Glob,Grep`,
    '--append-system-prompt', sistema];
  if (st.sesion) args.push('--resume', st.sesion);
  const env = { ...process.env }; delete env.ANTHROPIC_API_KEY; delete env.ANTHROPIC_AUTH_TOKEN;   // siempre la suscripción
  const hijo = st.hijo = spawn('claude', args, { cwd: ESTUDIO, env });
  hijo.stdin.end(mensaje);
  actividad(n, 'tú', `💬 ${mensaje}`);
  emitir(n, { tipo: 'ia', clase: 'inicio', texto: mensaje });
  let resto = '';
  hijo.stdout.on('data', b => {
    resto += b; const ls = resto.split('\n'); resto = ls.pop();
    for (const l of ls) { try { iaEvento(n, JSON.parse(l)); } catch { /* línea parcial */ } }
  });
  hijo.stderr.on('data', b => emitir(n, { tipo: 'ia', clase: 'error', texto: String(b).slice(0, 500) }));
  hijo.on('close', c => {
    st.hijo = null;
    emitir(n, { tipo: 'ia', clase: 'fin', codigo: c });
  });
}
function iaEvento(n, e) {
  const st = ia[n];
  if (e.session_id && e.session_id !== st.sesion) { st.sesion = e.session_id; fs.writeFileSync(path.join(PROY, n, '.ia_sesion'), st.sesion); }
  if (e.type === 'assistant') {
    for (const c of e.message.content || []) {
      if (c.type === 'text' && c.text.trim()) { emitir(n, { tipo: 'ia', clase: 'texto', texto: c.text }); actividad(n, 'IA', c.text.slice(0, 300)); }
      if (c.type === 'tool_use') emitir(n, { tipo: 'ia', clase: 'herramienta', texto: c.input.command || c.input.file_path || c.input.pattern || c.name });
    }
  } else if (e.type === 'result') {
    emitir(n, { tipo: 'ia', clase: 'resultado', texto: e.is_error ? (e.result || 'error') : '' });
  }
}
function leerSesion(n) { try { return fs.readFileSync(path.join(PROY, n, '.ia_sesion'), 'utf8').trim() || null; } catch { return null; } }

// ---------------------------------------------------------------- utilidades HTTP
const enviarJSON = (res, obj, cod = 200) => { res.writeHead(cod, { 'Content-Type': MIME['.json'], 'Cache-Control': 'no-store' }); res.end(JSON.stringify(obj)); };
const leerCuerpo = req => new Promise((ok, ko) => { let b = ''; req.on('data', c => { b += c; if (b.length > 50e6) ko(new Error('cuerpo demasiado grande')); }); req.on('end', () => { try { ok(b ? JSON.parse(b) : {}); } catch (e) { ko(e); } }); });
function servirArchivo(req, res, f) {
  let st; try { st = fs.statSync(f); } catch { res.writeHead(404); return res.end(); }
  if (st.isDirectory()) { res.writeHead(404); return res.end(); }
  const tipo = MIME[path.extname(f).toLowerCase()] || 'application/octet-stream';
  const rango = /bytes=(\d*)-(\d*)/.exec(req.headers.range || '');
  const cab = { 'Content-Type': tipo, 'Accept-Ranges': 'bytes', 'Cache-Control': 'no-cache' };
  if (rango) {                               // el <video> necesita rangos para buscar
    const a = rango[1] ? +rango[1] : st.size - +rango[2], b = rango[1] && rango[2] ? +rango[2] : st.size - 1;
    res.writeHead(206, { ...cab, 'Content-Range': `bytes ${a}-${b}/${st.size}`, 'Content-Length': b - a + 1 });
    return fs.createReadStream(f, { start: a, end: b }).pipe(res);
  }
  res.writeHead(200, { ...cab, 'Content-Length': st.size });
  fs.createReadStream(f).pipe(res);
}
const dentro = (base, f) => { const r = path.resolve(f); return r === base || r.startsWith(base + path.sep); };

function plantilla(nombre, formato = 'vertical') {
  const [w, h] = formato === 'horizontal' ? [1920, 1080] : [1080, 1920];
  return { nombre, formato, ancho: w, alto: h, fps: 30, medios: {}, tramos: [], descartes: [], subtitulos: { estilo: 'clave', grupos: [] },
    sonidos: [], musica: null, maestro: { lufs: -15, tp: -1.5 }, _version: 0 };
}

// ---------------------------------------------------------------- rutas
const servidor = http.createServer(async (req, res) => {
  const url = new URL(req.url, 'http://x');
  const ruta = decodeURIComponent(url.pathname);
  try {
    if (ruta === '/') return servirArchivo(req, res, path.join(ESTUDIO, 'web', 'index.html'));
    if (ruta.startsWith('/web/')) { const f = path.join(ESTUDIO, ruta); return dentro(path.join(ESTUDIO, 'web'), f) ? servirArchivo(req, res, f) : enviarJSON(res, {}, 403); }
    if (ruta.startsWith('/banco/')) return servirArchivo(req, res, path.join(BANCO, path.basename(ruta)));
    if (ruta === '/archivo') {                 // archivos locales del usuario (música, medios originales) para la vista previa
      const f = path.resolve(url.searchParams.get('ruta') || '');
      return dentro(CASA, f) || f.startsWith('/media/') ? servirArchivo(req, res, f) : enviarJSON(res, { error: 'fuera de la carpeta personal' }, 403);
    }
    let m = /^\/p\/([^/]+)\/(.+)$/.exec(ruta);
    if (m && valido(m[1])) { const base = path.join(PROY, m[1]); const f = path.join(base, m[2]); return dentro(base, f) ? servirArchivo(req, res, f) : enviarJSON(res, {}, 403); }

    if (ruta === '/api/eventos') {
      res.writeHead(200, { 'Content-Type': 'text/event-stream', 'Cache-Control': 'no-store', Connection: 'keep-alive' });
      res.write(': hola\n\n');
      const c = { res, p: url.searchParams.get('p') };
      clientes.add(c); req.on('close', () => clientes.delete(c));
      return;
    }
    if (ruta === '/api/proyectos' && req.method === 'GET') {
      const ls = fs.readdirSync(PROY).filter(d => fs.existsSync(rutaP(d)));
      return enviarJSON(res, ls.map(d => ({ nombre: d, modificado: fs.statSync(rutaP(d)).mtimeMs })).sort((a, b) => b.modificado - a.modificado));
    }
    if (ruta === '/api/proyectos' && req.method === 'POST') {
      const { nombre, formato } = await leerCuerpo(req);
      if (!valido(nombre)) return enviarJSON(res, { error: 'nombre: solo letras, números, - y _' }, 400);
      if (fs.existsSync(rutaP(nombre))) return enviarJSON(res, { error: 'ya existe' }, 409);
      fs.mkdirSync(path.join(PROY, nombre, 'medios'), { recursive: true });
      fs.writeFileSync(rutaP(nombre), JSON.stringify(plantilla(nombre, formato), null, 1));
      return enviarJSON(res, { ok: true, nombre });
    }
    if (ruta === '/api/banco') return enviarJSON(res, fs.readdirSync(BANCO).filter(f => f.endsWith('.wav')).map(f => f.slice(0, -4)).sort());

    m = /^\/api\/p\/([^/]+)(\/[a-z_]+)?(\/[a-z_]+)?$/.exec(ruta);
    if (!m) return enviarJSON(res, { error: 'ruta desconocida' }, 404);
    const [, n, acc = '', sub = ''] = m;
    if (!valido(n) || !fs.existsSync(rutaP(n))) return enviarJSON(res, { error: `no existe el proyecto ${n}` }, 404);
    const e = abrir(n);

    if (acc === '' && req.method === 'GET') return enviarJSON(res, e.p);
    if (acc === '/op' && req.method === 'POST') {
      const { op, args, autor = 'tú', nota } = await leerCuerpo(req);
      if (args && args.version_base != null && args.version_base !== e.p._version) return enviarJSON(res, { error: 'el proyecto cambió mientras tanto', version: e.p._version }, 409);
      const r = ops.aplicar(e.p, op, args);
      guardar(n, r.proyecto, autor, nota || `${op}`, r.cambiados, op);
      return enviarJSON(res, { ok: true, version: r.proyecto._version, cambiados: r.cambiados });
    }
    if (acc === '/deshacer' || acc === '/rehacer') {
      const [de, a] = acc === '/deshacer' ? [e.historial, e.futuro] : [e.futuro, e.historial];
      if (!de.length) return enviarJSON(res, { error: acc === '/deshacer' ? 'nada que deshacer' : 'nada que rehacer' }, 400);
      a.push(e.p);
      const p = de.pop(); p._version = (e.p._version || 0) + 1; e.p = p;
      escribir(n, e);
      emitir(n, { tipo: 'proyecto', version: p._version, autor: 'tú', nota: acc.slice(1), cambiados: ['*'], proyecto: p });
      actividad(n, 'tú', acc === '/deshacer' ? '↶ deshacer' : '↷ rehacer');
      return enviarJSON(res, { ok: true, version: p._version });
    }
    if (acc === '/actividad') {
      const f = path.join(PROY, n, 'actividad.jsonl');
      const ls = fs.existsSync(f) ? fs.readFileSync(f, 'utf8').trim().split('\n').filter(Boolean).slice(-(+url.searchParams.get('n') || 150)) : [];
      return enviarJSON(res, ls.map(l => JSON.parse(l)));
    }
    if (acc === '/nota' && req.method === 'POST') {           // la IA (o el CLI) cuenta lo que está haciendo sin tocar el proyecto
      const { autor = 'IA', nota } = await leerCuerpo(req);
      actividad(n, autor, nota);
      return enviarJSON(res, { ok: true });
    }
    if (acc === '/trabajo' && req.method === 'POST') {
      const { tipo, args, autor, esperar } = await leerCuerpo(req);
      const w = trabajo(n, tipo, args, autor);
      if (esperar) { const est = await w.fin; return enviarJSON(res, { id: w.id, estado: est, log: w.log.slice(-40) }); }
      return enviarJSON(res, { id: w.id });
    }
    if (acc === '/trabajos') return enviarJSON(res, Object.values(trabajos).filter(w => w.p === n).map(({ hijo, fin, ...w }) => ({ ...w, log: w.log.slice(-20) })));
    if (acc === '/parar' && req.method === 'POST') {
      const { id } = await leerCuerpo(req);
      if (trabajos[id] && trabajos[id].hijo) trabajos[id].hijo.kill('SIGTERM');
      return enviarJSON(res, { ok: true });
    }
    if (acc === '/ia' && sub === '' && req.method === 'POST') {
      const { mensaje, t, seleccion } = await leerCuerpo(req);
      iaPreguntar(n, mensaje, { t, seleccion });
      return enviarJSON(res, { ok: true });
    }
    if (acc === '/ia' && sub === '/parar') { if (ia[n] && ia[n].hijo) ia[n].hijo.kill('SIGTERM'); return enviarJSON(res, { ok: true }); }
    if (acc === '/ia' && sub === '/nueva') { if (ia[n]) ia[n].sesion = null; fs.rmSync(path.join(PROY, n, '.ia_sesion'), { force: true }); return enviarJSON(res, { ok: true }); }
    if (acc === '/subir' && req.method === 'POST') {          // video arrastrado al navegador → medios/ y se importa
      const nombre = path.basename(url.searchParams.get('nombre') || 'video.mp4').replace(/[^\w.\- ]/g, '_');
      const dest = path.join(PROY, n, 'medios', nombre);
      await new Promise((ok, ko) => req.pipe(fs.createWriteStream(dest)).on('finish', ok).on('error', ko));
      const w = trabajo(n, 'importar', { archivo: dest });
      return enviarJSON(res, { ok: true, archivo: dest, trabajo: w.id });
    }
    return enviarJSON(res, { error: 'ruta desconocida' }, 404);
  } catch (err) {
    return enviarJSON(res, { error: err.message }, 400);
  }
});

servidor.listen(PUERTO, '127.0.0.1', () => console.log(`Estudio → http://127.0.0.1:${PUERTO}`));
