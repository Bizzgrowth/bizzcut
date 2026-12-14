// Captura las láminas de carrusel.html a salida/carrusel/NN.png (1080x1350) con Chrome sin GPU.
const path = require('path'), fs = require('fs');
const puppeteer = require(path.join(__dirname, '../../kit/herramientas/node_modules/puppeteer-core'));
const CHROME = ['/usr/bin/google-chrome', '/usr/bin/google-chrome-stable', '/usr/bin/chromium'].find(f => fs.existsSync(f));
(async () => {
  const br = await puppeteer.launch({ executablePath: CHROME, headless: true,
    args: ['--no-sandbox', '--disable-gpu', '--allow-file-access-from-files', '--force-color-profile=srgb', '--hide-scrollbars'] });
  const pg = await br.newPage();
  await pg.setViewport({ width: 1080, height: 1350, deviceScaleFactor: 1 });
  await pg.goto('file://' + path.join(__dirname, 'carrusel.html'), { waitUntil: 'networkidle0' });
  await pg.evaluate(() => document.fonts.ready);
  const out = path.join(__dirname, 'salida/carrusel');
  const ids = await pg.$$eval('.lam', l => l.map(e => e.id));
  for (const [i, id] of ids.entries()) {
    const el = await pg.$('#' + id);
    await el.screenshot({ path: path.join(out, String(i + 1).padStart(2, '0') + '.png') });
  }
  console.log(ids.length, 'láminas');
  await br.close();
})();
