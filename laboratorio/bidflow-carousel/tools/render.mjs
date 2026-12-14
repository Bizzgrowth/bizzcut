// Renders index.html (window.renderAt(t), window.DURATION, window.READY) to MP4 or to PNG stills.
// Serves the project over http (ES modules + three.js don't load from file://), drives headless
// Chrome through the DevTools Protocol and pipes frames to ffmpeg. Long films are split into
// chunks rendered by parallel Chrome instances, then joined without re-encoding.
//
//   node tools/render.mjs                         full film → out/engine-film.mp4 (60 fps, 6 workers)
//   node tools/render.mjs --from 0 --to 20        a range
//   node tools/render.mjs --fps 30 --workers 4 --out out/draft.mp4
//   node tools/render.mjs --stills 1,4.5,12       PNG stills → frames/t-001.000.png
//   node tools/render.mjs --stills 0:20:2         every 2 s from 0 to 20
//   node tools/render.mjs --sheet 0:20:2          stills + a contact sheet frames/sheet.png

import { spawn, spawnSync } from 'node:child_process';
import { createServer } from 'node:http';
import { existsSync, mkdirSync, mkdtempSync, readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { extname, join, resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const args = Object.fromEntries(process.argv.slice(2).reduce((a, v, i, all) => {
  if (v.startsWith('--')) a.push([v.slice(2), all[i + 1] && !all[i + 1].startsWith('--') ? all[i + 1] : true]);
  return a;
}, []));
const fps = Number(args.fps ?? 60);
const workers = Number(args.workers ?? 6);
const page = args.page ?? 'index.html';
const query = args.query ? '&' + args.query : '';

const CHROME = process.env.CHROME ?? 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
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

// ── static server ─────────────────────────────────────────────────────────
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.json': 'application/json', '.woff2': 'font/woff2', '.png': 'image/png', '.jpg': 'image/jpeg', '.svg': 'image/svg+xml' };
const server = createServer((req, res) => {
  const path = join(ROOT, decodeURIComponent(new URL(req.url, 'http://x').pathname));
  if (!path.startsWith(ROOT) || !existsSync(path)) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'content-type': TYPES[extname(path)] ?? 'application/octet-stream', 'cache-control': 'no-store' });
  res.end(readFileSync(path));
});
await new Promise(ok => server.listen(0, '127.0.0.1', ok));
const BASE = `http://127.0.0.1:${server.address().port}/`;

// ── one Chrome tab ────────────────────────────────────────────────────────
const OPEN = new Set();
// Chrome's GPU and renderer children outlive a plain kill on Windows; take down the whole tree
const killTree = p => { try { spawnSync('taskkill', ['/pid', String(p.pid), '/T', '/F'], { stdio: 'ignore' }); } catch {} };
// each run picks its own port range so several renders can run at once
const PORT0 = 20000 + Math.floor(Math.random() * 80) * 100;   // 20000–27900: above ~49000 Windows often reserves ports (Hyper-V)
let nextPort = PORT0;
const within = (p, ms, what) => Promise.race([p, new Promise((_, fail) => setTimeout(() => fail(new Error(what + ' timed out')), ms))]);
// Chromes are started one at a time: several launching at once sometimes never answer
let launchQ = Promise.resolve();
const serial = fn => { const p = launchQ.then(fn); launchQ = p.catch(() => {}); return p; };
// a Chrome that is relaunched (on a fresh port) when it fails to start or a frame hangs
function resilient() {
  let tab = null;
  const retry = async (what, fn) => {
    for (let k = 0; ; k++) {
      const holder = {};
      try { tab ??= await serial(() => within(openChrome(nextPort++, holder), 60000, 'chrome start')); return await fn(tab); }
      catch (e) {
        if (k >= 3) throw e; console.error(`\n[retry ${what}] ${e.message}`);
        const old = tab; tab = null;
        if (old) old.close().catch(() => {}); else if (holder.proc) { OPEN.delete(holder.proc); killTree(holder.proc); }
      }
    }
  };
  return {
    grab: (t, type) => retry('t=' + t, tab => within(tab.grab(t, type), 90000, 'frame ' + t)),
    evaluate: x => retry('eval', tab => within(tab.evaluate(x), 90000, 'eval')),
    close: async () => { await tab?.close(); tab = null; },
  };
}
async function openChrome(port, holder = {}) {
  const profile = mkdtempSync(join(tmpdir(), 'bf-chrome-'));
  const proc = spawn(CHROME, ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`,
    '--hide-scrollbars', '--window-size=1080,1920', ...(args.gpu ? ['--enable-gpu', '--ignore-gpu-blocklist', '--use-angle=d3d11'] : ['--disable-gpu']),
    '--enable-unsafe-swiftshader', 'about:blank'], { stdio: 'ignore' });
  OPEN.add(proc); holder.proc = proc;
  let wsUrl;
  for (let i = 0; i < 100 && !wsUrl; i++) {
    try { wsUrl = (await (await fetch(`http://127.0.0.1:${port}/json/list`)).json()).find(t => t.type === 'page')?.webSocketDebuggerUrl; } catch {}
    if (!wsUrl) await new Promise(r => setTimeout(r, 150));
  }
  if (!wsUrl) throw new Error('Chrome did not answer on ' + port);
  const ws = new WebSocket(wsUrl);
  await new Promise((ok, fail) => { ws.onopen = ok; ws.onerror = fail; });
  let id = 0;
  const pending = new Map(), events = new Map();
  ws.onmessage = ({ data }) => {
    const msg = JSON.parse(data);
    if (msg.id) { const p = pending.get(msg.id); pending.delete(msg.id); msg.error ? p.fail(new Error(msg.error.message)) : p.ok(msg.result); }
    else if (msg.method === 'Runtime.consoleAPICalled' && args.verbose) console.log('[page]', ...msg.params.args.map(a => a.value));
    else if (msg.method === 'Runtime.exceptionThrown') console.error('[page error]', msg.params.exceptionDetails.exception?.description ?? msg.params.exceptionDetails.text);
    else events.get(msg.method)?.();
  };
  const send = (method, params = {}) => new Promise((ok, fail) => { pending.set(++id, { ok, fail }); ws.send(JSON.stringify({ id, method, params })); });
  const evaluate = async expression => {
    const r = await send('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true });
    if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description ?? r.exceptionDetails.text);
    return r.result.value;
  };
  await send('Page.enable'); await send('Runtime.enable');
  const loaded = new Promise(ok => events.set('Page.loadEventFired', ok));
  await send('Page.navigate', { url: BASE + page + '?capture=1' + query });
  await loaded;
  await evaluate('Promise.resolve(window.READY).then(() => true)');
  const close = async () => { OPEN.delete(proc); try { ws.close(); } catch {} killTree(proc); await new Promise(r => setTimeout(r, 400)); try { rmSync(profile, { recursive: true, force: true }); } catch {} };
  // frame t → image bytes (frameAt may average sub-frames for motion blur). PNG for stills; video frames go as near-lossless JPEG (Chrome's PNG encoder is ~6× slower and x264 re-encodes anyway)
  const grab = async (t, type = 'png') => {
    // big PNGs are pulled in 4 MB slices: one huge CDP message stalls the socket
    const len = await evaluate(`(async () => { await window.frameAt(${t}, ${1 / fps}); const u = document.getElementById('out').toDataURL(${type === 'jpeg' ? "'image/jpeg', .97" : "'image/png'"}); window.__grab = u.slice(u.indexOf(',') + 1); return window.__grab.length; })()`);
    let b64 = '';
    for (let i = 0; i < len; i += 4e6) b64 += await evaluate(`window.__grab.slice(${i}, ${i + 4e6})`);
    return Buffer.from(b64, 'base64');
  };
  return { evaluate, grab, close };
}

function ffmpeg(argv) {
  const p = spawn(FFMPEG, ['-y', '-loglevel', 'error', ...argv], { stdio: ['pipe', 'inherit', 'inherit'] });
  p.done = new Promise((ok, fail) => { p.on('error', fail); p.on('close', c => c ? fail(new Error('ffmpeg exit ' + c)) : ok()); });
  return p;
}

// "1,4.5,12" or "0:20:2"
function timesOf(spec) {
  if (spec.includes(':')) { const [a, b, s] = spec.split(':').map(Number), out = []; for (let t = a; t <= b + 1e-9; t += s) out.push(+t.toFixed(3)); return out; }
  return spec.split(',').map(Number);
}

try {
  if (args.profile) {
    // --profile 0:300:20 → ms per frame spent drawing vs encoding the PNG
    const tab = resilient();
    for (const t of timesOf(String(args.profile))) {
      const [draw, png, jpg] = await tab.evaluate(`(async () => { const a = performance.now(); await window.frameAt(${t}, ${1 / fps}); const b = performance.now(); document.getElementById('out').toDataURL('image/png'); const c = performance.now(); document.getElementById('out').toDataURL('image/jpeg', .95); return [b - a, c - b, performance.now() - c]; })()`);
      console.log(`t=${t}\tdraw ${draw.toFixed(0)} ms\tpng ${png.toFixed(0)} ms\tjpeg ${jpg.toFixed(0)} ms`);
    }
    await tab.close();
  } else if (args.stills || args.sheet) {
    const times = timesOf(String(args.stills ?? args.sheet));
    const dir = join(ROOT, args.dir ?? 'frames'); mkdirSync(dir, { recursive: true });
    const n = Math.min(workers, times.length), files = [];
    await Promise.all(Array.from({ length: n }, async (_, w) => {
      const tab = resilient();
      for (let i = w; i < times.length; i += n) {
        const f = join(dir, `t-${times[i].toFixed(3).padStart(7, '0')}.png`);
        writeFileSync(f, await tab.grab(times[i])); files[i] = f;
      }
      await tab.close();
    }));
    console.log(files.map(f => f.slice(ROOT.length + 1)).join('\n'));
    if (args.sheet) {
      const cols = Number(args.cols ?? 4), rows = Math.ceil(files.length / cols), list = join(dir, 'sheet.txt');
      writeFileSync(list, files.map(f => `file '${f.replace(/\\/g, '/')}'`).join('\n'));
      const sheetOut = join(dir, args.name ?? 'sheet.png');
      const p = ffmpeg(['-f', 'concat', '-safe', '0', '-i', list, '-vf', `scale=640:-1,tile=${cols}x${rows}:padding=6:color=white`, '-frames:v', '1', sheetOut]);
      p.stdin.end(); await p.done; console.log(sheetOut.slice(ROOT.length + 1));
    }
  } else {
    const probe = resilient();
    const duration = await probe.evaluate('window.DURATION');
    await probe.close();
    const from = Number(args.from ?? 0), to = Number(args.to ?? duration);
    const first = Math.round(from * fps), last = Math.round(to * fps), total = last - first;
    const out = resolve(ROOT, args.out ?? 'out/engine-film.mp4');
    const parts = join(ROOT, 'out', 'parts'); rmSync(parts, { recursive: true, force: true }); mkdirSync(parts, { recursive: true });
    const n = Math.min(workers, Math.ceil(total / fps)), per = Math.ceil(total / n), done = new Array(n).fill(0), t0 = Date.now();
    const report = () => { const d = done.reduce((a, b) => a + b, 0), s = (Date.now() - t0) / 1000; process.stdout.write(`\r${d}/${total} frames · ${(d / s).toFixed(1)} fps · eta ${Math.round((total - d) / Math.max(d / s, .01))}s   `); };
    await Promise.all(Array.from({ length: n }, async (_, w) => {
      const a = first + w * per, b = Math.min(last, a + per);
      if (a >= b) return;
      const tab = resilient();
      const enc = ffmpeg(['-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', String(fps), '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '14', '-preset', 'slow',
        '-x264-params', 'keyint=' + fps * 2, join(parts, `part-${String(w).padStart(2, '0')}.mp4`)]);
      for (let f = a; f < b; f++) {
        const png = await tab.grab(f / fps, 'jpeg');
        if (!enc.stdin.write(png)) await new Promise(r => enc.stdin.once('drain', r));
        done[w]++; if (done[w] % 10 === 0) report();
      }
      enc.stdin.end(); await enc.done; await tab.close();
    }));
    const list = join(parts, 'list.txt');
    writeFileSync(list, readdirSync(parts).filter(f => f.endsWith('.mp4')).sort().map(f => `file '${join(parts, f).replace(/\\/g, '/')}'`).join('\n'));
    mkdirSync(dirname(out), { recursive: true });
    const cat = ffmpeg(['-f', 'concat', '-safe', '0', '-i', list, '-c', 'copy', '-movflags', '+faststart', out]);
    cat.stdin.end(); await cat.done;
    console.log(`\ndone: ${out} (${total} frames, ${(total / fps).toFixed(2)} s at ${fps} fps, ${Math.round((Date.now() - t0) / 1000)} s)`);
  }
} catch (err) {
  console.error('\n' + (err.stack ?? err.message));
  process.exitCode = 1;
} finally {
  server.close();
  for (const p of OPEN) killTree(p);
  setTimeout(() => process.exit(process.exitCode ?? 0), 800);
}
