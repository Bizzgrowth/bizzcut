// Carga una escena y muestra la consola (errores y console.log). Uso: node consola.js escena.html ["expresión JS"]
const puppeteer = require('/home/dikay/Documentos/bizzcut/challenge/kit/herramientas/node_modules/puppeteer-core');
const path = require('path');
(async () => {
  const br = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: true, args: ['--no-sandbox', '--allow-file-access-from-files'] });
  const p = await br.newPage(); await p.setViewport({ width: 1920, height: 1080 });
  await p.evaluateOnNewDocument(() => { window.__timelines = {}; });
  p.on('console', (m) => console.log('[log]', m.text())); p.on('pageerror', (e) => console.log('[err]', e.message));
  await p.goto('file://' + path.resolve(process.argv[2]), { waitUntil: 'load' });
  await p.waitForFunction(() => Object.keys(window.__timelines).length, { timeout: 20000 });
  if (process.argv[3]) console.log(await p.evaluate(process.argv[3]));
  await br.close();
})();
