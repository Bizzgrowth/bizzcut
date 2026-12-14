// node capturar_cw_url.js <carpeta> ruta=nombre ...  (Chatwoot local, admin de .env)
const puppeteer = require('/home/dikay/Documentos/bizzcut/challenge/kit/herramientas/node_modules/puppeteer-core');
const fs = require('fs'), path = require('path');
const env = Object.fromEntries(fs.readFileSync(path.join(__dirname, 'repo/.env'), 'utf8').split('\n').filter(l => /^[A-Z0-9_]+=/.test(l)).map(l => [l.split('=')[0], l.slice(l.indexOf('=') + 1)]));
const [, , DIR, ...rutas] = process.argv; fs.mkdirSync(DIR, { recursive: true });
const pausa = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  const br = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: true, args: ['--no-sandbox', '--hide-scrollbars', '--disable-gpu', '--force-color-profile=srgb', '--lang=es'] });
  const p = await br.newPage();
  await p.setUserAgent('Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15');
  const Z = +(process.env.ZOOM || 1); await p.setViewport({ width: Math.round(1536 / Z), height: Math.round(788 / Z), deviceScaleFactor: 2 * Z });
  await p.goto('http://localhost:3010/app/login', { waitUntil: 'networkidle2' }); await p.waitForSelector('input'); await pausa(2500);
  await p.type('input[type=text]', env.CHATWOOT_ADMIN_EMAIL); await p.type('input[type=password]', env.CHATWOOT_ADMIN_PASSWORD);
  await Promise.all([p.waitForNavigation({ waitUntil: 'networkidle2' }).catch(() => {}), p.click('button[type=submit]')]);
  await pausa(4000);
  for (const r of rutas) { const k = r.lastIndexOf('='); await p.goto('http://localhost:3010' + r.slice(0, k), { waitUntil: 'networkidle2' }); await pausa(4000);
    await p.screenshot({ path: path.join(DIR, r.slice(k + 1) + '.png') }); console.log(r.slice(k + 1)); }
  await br.close();
})();
