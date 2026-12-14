// node svg_png.js <html> <salida.png> <ancho> <alto>
const puppeteer = require('/home/dikay/Documentos/bizzcut/challenge/kit/herramientas/node_modules/puppeteer-core');
(async () => {
  const [, , html, out, w, h] = process.argv;
  const br = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: true, args: ['--no-sandbox', '--disable-gpu'] });
  const p = await br.newPage(); await p.setViewport({ width: +w, height: +h, deviceScaleFactor: 1 });
  await p.goto('file://' + html); await new Promise(r => setTimeout(r, 400));
  await p.screenshot({ path: out }); await br.close();
})();
