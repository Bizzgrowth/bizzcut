// Exporta a MP4 una página que expone window.renderAt(t) y window.DURATION.
// Uso: node tools/export.mjs demos/jarvis.html [salida.mp4] [fps]
// Sin dependencias: maneja Chrome por DevTools Protocol y le pasa los frames a ffmpeg.

import { spawn } from 'node:child_process';
import { existsSync, mkdtempSync, readdirSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

const [input, outArg, fpsArg] = process.argv.slice(2);
if (!input) { console.error('Uso: node tools/export.mjs <pagina.html> [salida.mp4] [fps]'); process.exit(1); }
const output = resolve(outArg ?? input.replace(/\.html$/, '.mp4'));
const fps = Number(fpsArg ?? 30);
const PORT = 9337;

const CHROME = process.env.CHROME ?? 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
// winget agrega ffmpeg al PATH, pero las terminales ya abiertas no lo ven: se busca también en su carpeta.
function wingetFfmpeg() {
  const packages = join(process.env.LOCALAPPDATA ?? '', 'Microsoft', 'WinGet', 'Packages');
  if (!existsSync(packages)) return null;
  for (const pkg of readdirSync(packages).filter(d => d.startsWith('Gyan.FFmpeg')))
    for (const build of readdirSync(join(packages, pkg))) {
      const exe = join(packages, pkg, build, 'bin', 'ffmpeg.exe');
      if (existsSync(exe)) return exe;
    }
  return null;
}
const FFMPEG = process.env.FFMPEG ?? wingetFfmpeg() ?? 'ffmpeg';

const profile = mkdtempSync(join(tmpdir(), 'export-chrome-'));
const chrome = spawn(CHROME, ['--headless=new', `--remote-debugging-port=${PORT}`, `--user-data-dir=${profile}`,
  // sin este permiso, una página file:// que dibuja imágenes locales deja el canvas ilegible para toDataURL
  '--allow-file-access-from-files', '--hide-scrollbars', '--window-size=1920,1080', 'about:blank'], { stdio: 'ignore' });

async function pageSocket() {
  for (let i = 0; i < 50; i++) {
    try {
      const targets = await (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json();
      const page = targets.find(t => t.type === 'page');
      if (page) return page.webSocketDebuggerUrl;
    } catch {}
    await new Promise(r => setTimeout(r, 200));
  }
  throw new Error('Chrome no respondió');
}

let ffmpeg;
try {
  const ws = new WebSocket(await pageSocket());
  await new Promise((ok, fail) => { ws.onopen = ok; ws.onerror = fail; });
  let id = 0;
  const pending = new Map(), events = new Map();
  ws.onmessage = ({ data }) => {
    const msg = JSON.parse(data);
    if (msg.id) { const p = pending.get(msg.id); pending.delete(msg.id); msg.error ? p.fail(new Error(msg.error.message)) : p.ok(msg.result); }
    else events.get(msg.method)?.();
  };
  const send = (method, params = {}) => new Promise((ok, fail) => { pending.set(++id, { ok, fail }); ws.send(JSON.stringify({ id, method, params })); });
  const evaluate = async expression => {
    const r = await send('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true });
    if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description ?? r.exceptionDetails.text);
    return r.result.value;
  };

  await send('Page.enable');
  const loaded = new Promise(ok => events.set('Page.loadEventFired', ok));
  await send('Page.navigate', { url: pathToFileURL(resolve(input)).href + '?t=0' });
  await loaded;
  await evaluate('Promise.resolve(window.READY).then(() => true)');   // p. ej. tipografías aún cargando

  const duration = await evaluate('window.DURATION');
  if (!duration) throw new Error('La página no define window.DURATION / window.renderAt');
  const total = Math.round(duration * fps);

  ffmpeg = spawn(FFMPEG, ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-',
    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '16', '-preset', 'slow', '-movflags', '+faststart', output],
    { stdio: ['pipe', 'inherit', 'inherit'] });
  const done = new Promise((ok, fail) => { ffmpeg.on('error', fail); ffmpeg.on('close', code => code ? fail(new Error(`ffmpeg salió con código ${code}`)) : ok()); });

  // las páginas que no dibujan en un canvas (SVG, HTML) piden captura de pantalla con window.CAPTURE = 'screenshot'
  const screenshot = await evaluate('window.CAPTURE === "screenshot"');
  if (screenshot) await send('Emulation.setDeviceMetricsOverride', { width: 1920, height: 1080, deviceScaleFactor: 1, mobile: false });

  for (let f = 0; f < total; f++) {
    let png;
    if (screenshot) {
      await evaluate(`renderAt(${f / fps}); true`);
      png = (await send('Page.captureScreenshot', { format: 'png' })).data;
    } else {
      const url = await evaluate(`renderAt(${f / fps}); document.querySelector('canvas').toDataURL('image/png')`);
      png = url.slice(url.indexOf(',') + 1);
    }
    if (!ffmpeg.stdin.write(Buffer.from(png, 'base64'))) await new Promise(r => ffmpeg.stdin.once('drain', r));
    if (f % fps === 0) process.stdout.write(`\rframe ${f}/${total}`);
  }
  ffmpeg.stdin.end();
  await done;
  console.log(`\rlisto: ${output} (${total} frames, ${duration}s a ${fps} fps)`);
  ws.close();
} catch (err) {
  console.error('\n' + err.message);
  ffmpeg?.kill();
  process.exitCode = 1;
} finally {
  chrome.kill();
  await new Promise(r => setTimeout(r, 500));
  try { rmSync(profile, { recursive: true, force: true }); } catch {}
}
