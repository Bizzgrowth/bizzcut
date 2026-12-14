// node capturar.js <carpeta> <dpr> ruta1=nombre1 ruta2=nombre2 ...  (lee SEED_OWNER_PASSWORD del .env del clon; no la imprime)
// Viewport 1536x788 lógicos (área de página de Safari en el kit) con UA de Safari en Mac.
const puppeteer = require('/home/dikay/Documentos/bizzcut/challenge/kit/herramientas/node_modules/puppeteer-core');
const fs = require('fs'), path = require('path');
const env = Object.fromEntries(fs.readFileSync(path.join(__dirname, 'repo/.env'), 'utf8').split('\n').filter(l => /^[A-Z0-9_]+=/.test(l)).map(l => [l.split('=')[0], l.slice(l.indexOf('=') + 1)]));
const [, , DIR, DPR, ...rutas] = process.argv;
const UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15';
const B = 'http://localhost:3000';
const pausa = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  fs.mkdirSync(DIR, { recursive: true });
  const br = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: true,
    args: ['--no-sandbox', '--hide-scrollbars', '--disable-gpu', '--use-angle=swiftshader', '--force-color-profile=srgb', '--lang=es-CO'] });
  const p = await br.newPage();
  await p.setUserAgent(UA);
  await p.emulateTimezone('America/Bogota');
  await p.setViewport({ width: 1536, height: +(process.env.ALTO || 788), deviceScaleFactor: +DPR });
  const foto = async (n) => { await p.evaluate(() => document.fonts.ready); await pausa(900); await p.screenshot({ path: path.join(DIR, n + '.png') }); console.log(n); };
  await p.goto(B + '/entrar', { waitUntil: 'networkidle0' });
  await foto('00_entrar');
  await p.type('input[formcontrolname=email]', env.SEED_OWNER_EMAIL || 'owner@crm.local', { delay: 20 });
  await p.type('input[formcontrolname=contrasena]', env.SEED_OWNER_PASSWORD, { delay: 10 });
  await p.evaluate(() => document.activeElement.blur());
  await foto('01_entrar_lleno');
  await Promise.all([p.waitForNavigation({ waitUntil: 'networkidle0' }).catch(() => {}), p.click('button[type=submit]')]);
  await pausa(1500);
  console.log('tras login:', p.url());
  for (const r of rutas) {
    const k = r.lastIndexOf('='); const ruta = r.slice(0, k), nombre = r.slice(k + 1);
    if (ruta.startsWith('js:')) { await p.evaluate(ruta.slice(3)); await pausa(800); await foto(nombre); continue; }
    if (ruta.startsWith('clic:')) { const t = ruta.slice(5); await p.evaluate(t => { const el = [...document.querySelectorAll('a,button,[role=tab],.mat-mdc-tab,li,span')].find(e => e.textContent.trim() === t); if (el) el.click(); else console.log('no'); }, t); await pausa(1500); await foto(nombre); continue; }
    await p.goto(B + ruta, { waitUntil: 'networkidle0' }).catch(e => console.log('timeout', ruta));
    await pausa(1200);
    await foto(nombre);
  }
  await br.close();
})();
