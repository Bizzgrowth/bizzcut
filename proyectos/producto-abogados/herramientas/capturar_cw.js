// node capturar_cw_v3.js <carpeta> ruta=nombre ...  (CW_JS=<código> se ejecuta en la página antes de cada foto)
//  (Chatwoot local, admin de .env; mismo zoom 125 % que capturar_v3.js)
const puppeteer = require('/home/dikay/Documentos/bizzcut/challenge/kit/herramientas/node_modules/puppeteer-core');
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const env = Object.fromEntries(fs.readFileSync(path.join(__dirname, '../repo/.env'), 'utf8').split('\n').filter(l => /^[A-Z0-9_]+=/.test(l)).map(l => [l.split('=')[0], l.slice(l.indexOf('=') + 1)]));
const [, , DIR, ...rutas] = process.argv; fs.mkdirSync(DIR, { recursive: true });
const pausa = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  const br = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: true, args: ['--no-sandbox', '--hide-scrollbars', '--disable-gpu', '--force-color-profile=srgb', '--lang=es-CO'] });
  const p = await br.newPage();
  await p.setUserAgent('Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15');
  await p.setExtraHTTPHeaders({ 'Accept-Language': 'es-CO,es;q=0.9' });
  await p.emulateTimezone('America/Bogota');
  await p.setViewport({ width: 1229, height: 630, deviceScaleFactor: 2.5 });
  if (process.env.FECHA_FALSA) {
    const objetivo = Date.parse(process.env.FECHA_FALSA);
    await p.evaluateOnNewDocument((obj) => {
      const D = Date, delta = obj - D.now();
      class F extends D { constructor(...a) { if (a.length === 0) super(D.now() + delta); else super(...a); } static now() { return D.now() + delta; } }
      F.parse = D.parse; F.UTC = D.UTC; globalThis.Date = F;
    }, objetivo);
  }
  for (let intento = 1; intento <= 3; intento++) {
    await p.goto('http://localhost:' + env.CHATWOOT_PUERTO + '/app/login', { waitUntil: 'networkidle2' }); await p.waitForSelector('input'); await pausa(2500);
    await p.type('input[type=text], input[type=email]', env.CHATWOOT_ADMIN_EMAIL); await p.type('input[type=password]', env.CHATWOOT_ADMIN_PASSWORD);
    await Promise.all([p.waitForNavigation({ waitUntil: 'networkidle2' }).catch(() => {}), p.click('button[type=submit]')]);
    await pausa(4000);
    if (!p.url().includes('/login')) break;
    console.log('login no entró, intento', intento);
  }
  for (const r of rutas) {
    const k = r.lastIndexOf('='); const f = path.join(DIR, r.slice(k + 1) + '.png');
    await p.goto('http://localhost:' + env.CHATWOOT_PUERTO + '' + r.slice(0, k), { waitUntil: 'networkidle2' }); await pausa(5000);
    if (p.url().includes('/login')) throw new Error('sin sesión en Chatwoot');
    if (process.env.CW_JS) { console.log('js', await p.evaluate(process.env.CW_JS)); await pausa(1500); }
    if (process.env.CW_JS2) { await p.screenshot({ path: f.replace('.png', '_a.png') }); console.log('js2', await p.evaluate(process.env.CW_JS2)); await pausa(1500); }
    await p.screenshot({ path: f, captureBeyondViewport: false }); console.log(r.slice(k + 1));
    execFileSync('python3', ['-c', `from PIL import Image\nim=Image.open(${JSON.stringify(f)})\nif im.size!=(3072,1575): im.crop((0,0,3072,1575)).save(${JSON.stringify(f)})`]);
  }
  await br.close();
})();
