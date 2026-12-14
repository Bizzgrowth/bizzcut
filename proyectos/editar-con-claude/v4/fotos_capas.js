// Fotos (PNG con alfa) de las capas HTML en tiempos dados, sin GPU (SwiftShader): para el storyboard y las revisiones.
// Uso: node fotos_capas.js <capa.html> <carpeta> t1,t2,...   ->  <carpeta>/<capa>_<t>.png
const path = require('path'), fs = require('fs'), http = require('http');
const puppeteer = require('/home/dikay/Documentos/bizzcut/challenge/kit/herramientas/node_modules/puppeteer-core');
const [COMP, DIR, TS] = process.argv.slice(2);
const ROOT = path.join(__dirname, 'capas');
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.png': 'image/png', '.jpg': 'image/jpeg', '.woff2': 'font/woff2', '.ttf': 'font/ttf', '.svg': 'image/svg+xml' };
const server = http.createServer((req, res) => {
  const file = path.join(ROOT, decodeURIComponent(new URL(req.url, 'http://x').pathname));
  if (!file.startsWith(ROOT) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'Content-Type': MIME[path.extname(file)] || 'application/octet-stream' }); fs.createReadStream(file).pipe(res);
});
(async () => {
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  fs.mkdirSync(DIR, { recursive: true });
  const br = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: true,
    args: ['--no-sandbox', '--mute-audio', '--hide-scrollbars', '--force-color-profile=srgb', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  try {
    const p = (await br.pages())[0] || await br.newPage();
    await p.setViewport({ width: 1080, height: 1920, deviceScaleFactor: 1 });
    await p.evaluateOnNewDocument(() => { window.__timelines = {}; });
    p.on('pageerror', e => console.error('error en la página:', e.message));
    await p.goto(`http://127.0.0.1:${server.address().port}/${COMP}`, { waitUntil: 'networkidle0' });
    await p.waitForFunction(() => { const r = document.querySelector('[data-composition-id]'); return r && window.__timelines[r.dataset.compositionId] && document.fonts.status === 'loaded'; }, { timeout: 60000 });
    await p.evaluate(async () => { await Promise.all([...document.images].map(i => i.decode().catch(() => {}))); });
    const cdp = await p.createCDPSession();
    await cdp.send('Emulation.setDefaultBackgroundColorOverride', { color: { r: 0, g: 0, b: 0, a: 0 } });
    const name = path.basename(COMP, '.html');
    for (const t of TS.split(',').map(Number)) {
      await p.evaluate(t => { const r = document.querySelector('[data-composition-id]'); window.__timelines[r.dataset.compositionId].seek(t + 1e-4, true); }, t);
      await p.evaluate(() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))));
      const { data } = await cdp.send('Page.captureScreenshot', { format: 'png' });
      fs.writeFileSync(path.join(DIR, `${name}_${t.toFixed(3)}.png`), Buffer.from(data, 'base64'));
    }
    console.log('ok', name, TS);
  } finally { await br.close(); server.close(); }
})().catch(e => { console.error(e); process.exit(1); });
