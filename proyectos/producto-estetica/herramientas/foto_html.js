// node foto_html.js entrada.html salida.png ancho alto escala
const puppeteer = require('/home/dikay/Documentos/bizzcut/challenge/kit/herramientas/node_modules/puppeteer-core');
const [, , ent, sal, an, al, es] = process.argv;
(async () => { const br = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: true, args: ['--no-sandbox', '--allow-file-access-from-files'] });
  const p = await br.newPage(); await p.setViewport({ width: +an, height: +al, deviceScaleFactor: +es });
  await p.goto('file://' + require('path').resolve(ent), { waitUntil: 'networkidle0' }); await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: sal }); await br.close(); })();
