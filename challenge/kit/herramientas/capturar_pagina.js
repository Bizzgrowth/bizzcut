// Captura una página (URL o archivo local) como la vería Safari en un Mac: 1536 px lógicos de ancho, x1.25.
// Funciona en Linux y en Windows (en Windows, chrome --headless --screenshot se cuelga; esto usa puppeteer como render.js).
// Uso: node capturar_pagina.js <url|archivo.html> <salida.png> [alto_logico=788] [--completa] [--x2]
//   --x2: escala 2 (3072 px de ancho) para que siga nítida con zooms de cámara
const puppeteer = require('puppeteer-core');
const path = require('path'), fs = require('fs');
const [, , SRC, OUT, ALTO = '788'] = process.argv.filter(a => !a.startsWith('--'));
const COMPLETA = process.argv.includes('--completa');
if (!SRC || !OUT) { console.error('Uso: node capturar_pagina.js <url|archivo.html> <salida.png> [alto] [--completa]'); process.exit(1); }
const CHROME = process.platform === 'win32' ? 'C:/Program Files/Google/Chrome/Application/chrome.exe' : '/usr/bin/google-chrome';
const UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15';
const url = /^https?:|^file:/.test(SRC) ? SRC : 'file:///' + path.resolve(SRC).replace(/\\/g, '/');
(async () => {
  // Vulkan: el backend GL-EGL cuelga la RX 560 (ver kit/README.md)
  const br = await puppeteer.launch({ executablePath: CHROME, headless: true,
    args: ['--no-sandbox', '--hide-scrollbars', '--use-angle=vulkan', '--enable-features=Vulkan', '--force-color-profile=srgb'] });
  try {
    const p = await br.newPage();
    await p.setUserAgent(UA);
    await p.setViewport({ width: 1536, height: +ALTO, deviceScaleFactor: process.argv.includes('--x2') ? 2 : 1.25 });
    await p.goto(url, { waitUntil: 'networkidle0', timeout: 60000 });
    await p.evaluate(() => document.fonts.ready);
    fs.mkdirSync(path.dirname(path.resolve(OUT)), { recursive: true });
    await p.screenshot({ path: OUT, fullPage: COMPLETA });
    const h = await p.evaluate(() => document.documentElement.scrollHeight);
    console.log(`${OUT} (alto de la página: ${h} px lógicos)`);
  } finally { await br.close(); }
})();
