// Lee los eventos de sonido (window.__sonidos) de cada escena ya construida y los pasa a tiempo absoluto (T0 de la escena).
// Uso: node sonido/eventos.js 01_gancho 02_persona ... > sonido/eventos.json   (desde la carpeta del proyecto)
const path = require('path'), http = require('http'), fs = require('fs');
const puppeteer = require(path.resolve(__dirname, '../../../../kit/herramientas/node_modules/puppeteer-core'));
const ROOT = path.resolve(__dirname, '..');
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.png': 'image/png', '.jpg': 'image/jpeg', '.woff2': 'font/woff2', '.ttf': 'font/ttf', '.svg': 'image/svg+xml' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(new URL(q.url, 'http://x').pathname));
  if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); });
(async () => {
  await new Promise((ok) => srv.listen(0, ok));
  const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: 'new', args: ['--no-sandbox', '--disable-gpu', '--use-angle=swiftshader', '--mute-audio'] });
  const out = [];
  for (const n of process.argv.slice(2)) {
    const p = await b.newPage();
    await p.setViewport({ width: 1080, height: 1920 });
    await p.evaluateOnNewDocument(() => { window.__timelines = {}; });
    await p.goto(`http://127.0.0.1:${srv.address().port}/${n}.html`, { waitUntil: 'networkidle0', timeout: 60000 });
    await p.waitForFunction(() => window.__timelines.escena && document.fonts.status === 'loaded', { timeout: 60000 });
    const r = await p.evaluate(() => ({ t0: T0, dur: DUR, ev: window.__sonidos || [] }));
    r.ev.forEach((e) => out.push({ ...e, t: +(e.t + r.t0).toFixed(4), escena: n, fin: r.t0 + r.dur }));
    await p.close();
  }
  await b.close(); srv.close();
  process.stdout.write(JSON.stringify(out, null, 0));
})();
