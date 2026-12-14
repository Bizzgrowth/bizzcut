// Captura el carrusel (carrusel.html) lámina por lámina en CPU: salida/carrusel/NN.png + hoja.jpg
const puppeteer = require('/home/dikay/Documentos/bizzcut/kit/herramientas/node_modules/puppeteer-core');
const http = require('http'), fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const root = path.resolve(__dirname, '..'), out = path.join(root, 'salida/carrusel');
const srv = http.createServer((q, r) => { fs.readFile(path.join(root, decodeURIComponent(q.url.split('?')[0])), (e, b) => { if (e) { r.writeHead(404); return r.end(); } r.end(b); }); });
(async () => {
  await new Promise(r => srv.listen(0, '127.0.0.1', r));
  const br = await puppeteer.launch({ executablePath: '/opt/google/chrome/chrome', headless: true, protocolTimeout: 180000, args: ['--no-sandbox', '--disable-gpu', '--hide-scrollbars'] });
  const p = await br.newPage(); await p.setViewport({ width: 1080, height: 1350 });
  p.on('pageerror', e => console.log('PAGEERROR', e.message));
  await p.goto(`http://127.0.0.1:${srv.address().port}/carrusel.html`, { waitUntil: 'networkidle0' });
  await p.waitForFunction(() => window.listo === true, { polling: 200, timeout: 60000 });
  const lams = await p.$$('.lam'); fs.mkdirSync(out, { recursive: true });
  for (const [i, l] of lams.entries()) await l.screenshot({ path: path.join(out, `${String(i + 1).padStart(2, '0')}.png`) });
  await br.close(); srv.close();
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-framerate', '1', '-i', path.join(out, '%02d.png'), '-vf', `scale=360:-1,tile=5x2:padding=6:color=0x333333`, '-frames:v', '1', '-q:v', '3', path.join(out, 'hoja.jpg')]);
  console.log(lams.length, 'láminas →', out);
})();
