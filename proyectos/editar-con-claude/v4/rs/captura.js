// Capturas del editor Reel Studio (Chrome headless, sin GPU).  Uso: node captura.js <pasos.js> <carpeta> [ancho alto dpr]
// <pasos.js> exporta async (page, shot, base) => {...};  shot(nombre) guarda <carpeta>/<nombre>.png
const fs = require('fs'), path = require('path');
const puppeteer = require('/home/dikay/Documentos/bizzcut/challenge/kit/herramientas/node_modules/puppeteer-core');
const [PASOS, DIR, W = '1920', H = '1080', DPR = '1'] = process.argv.slice(2);
(async () => {
  fs.mkdirSync(DIR, { recursive: true });
  const br = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: true,
    args: ['--no-sandbox', '--mute-audio', '--hide-scrollbars', '--force-color-profile=srgb', '--use-angle=swiftshader', '--enable-unsafe-swiftshader',
           '--autoplay-policy=no-user-gesture-required', `--user-data-dir=/tmp/bizzcut-tmp/rs_chrome`] });
  try {
    const page = (await br.pages())[0] || await br.newPage();
    await page.setViewport({ width: +W, height: +H, deviceScaleFactor: +DPR });
    page.on('pageerror', e => console.error('pageerror:', e.message));
    const shot = async (n, opts = {}) => { await page.screenshot({ path: path.join(DIR, n + '.png'), ...opts }); console.log('shot', n); };
    await require(path.resolve(PASOS))(page, shot, 'http://127.0.0.1:5190');
  } finally { await br.close(); }
})().catch(e => { console.error(e); process.exit(1); });
