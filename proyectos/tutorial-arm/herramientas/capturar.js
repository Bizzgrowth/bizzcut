// Capturas reales de Bizzgrowth ARM corriendo en local (puerto 5280 de este clon).
// Uso: node capturar.js <carpeta_salida> <lista.json>   lista: [{nombre, ruta, login?, completa?, espera?, accion?}]
const puppeteer = require('/home/dikay/Documentos/bizzcut/challenge/kit/herramientas/node_modules/puppeteer-core');
const fs = require('fs'), path = require('path');
const [, , OUT, LISTA] = process.argv;
const BASE = process.env.BASE || 'http://localhost:5280';
const UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15';
const lista = JSON.parse(fs.readFileSync(LISTA, 'utf8'));
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
(async () => {
  const br = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: true,
    userDataDir: process.env.PERFIL || undefined, args: ['--no-sandbox', '--hide-scrollbars', '--use-angle=vulkan', '--enable-features=Vulkan', '--force-color-profile=srgb', '--lang=es-CO'] });
  const p = await br.newPage();
  await p.setUserAgent(UA);
  const Z = +(process.env.ZOOM || 1); // zoom del navegador (1.25 = 125 %): misma salida en píxeles, texto más grande
  await p.setViewport({ width: Math.round(1536 / Z), height: Math.round(+(process.env.ALTO || 788) / Z), deviceScaleFactor: 1.25 * Z });
  await p.emulateTimezone('America/Bogota');
  if (process.env.AHORA) {   // reloj fijo (p. ej. para que la bandeja diga "Hoy" y no "Ayer")
    await p.evaluateOnNewDocument((iso) => {
      const D = Date, off = new D(iso).getTime() - D.now();
      class F extends D { constructor(...a) { if (a.length) super(...a); else super(D.now() + off); } static now() { return D.now() + off; } }
      window.Date = F;
    }, process.env.AHORA);
  }
  let logged = false;
  const login = async (email, pass) => {
    await p.goto(BASE + '/login', { waitUntil: 'networkidle2' });
    await p.waitForSelector('input[type=email]', { timeout: 30000 });
    await p.type('input[type=email]', email);
    await p.type('input[autocomplete=current-password]', pass);
    await Promise.all([p.click('button[type=submit]'), p.waitForNavigation({ waitUntil: 'networkidle2', timeout: 20000 }).catch(() => {})]);
    await sleep(1500);
    logged = true;
  };
  fs.mkdirSync(OUT, { recursive: true });
  for (const it of lista) {
    if (it.login && !logged) await login(it.login[0], it.login[1]);
    await p.goto(it.ruta.startsWith('http') ? it.ruta : BASE + it.ruta, { waitUntil: it.idle ? 'networkidle0' : 'networkidle2', timeout: 30000 }).catch((e) => console.log('goto', it.ruta, e.message));
    await p.evaluate(() => document.fonts.ready);
    await sleep(it.espera || 1500);
    if (it.scroll) { const H = await p.evaluate(() => document.documentElement.scrollHeight);
      for (let y = 0; y < H; y += 500) { await p.evaluate((y) => window.scrollTo(0, y), y); await sleep(250); }
      await p.evaluate(() => window.scrollTo(0, 0)); await sleep(1500); }
    if (it.clic) { await p.click(it.clic).catch((e) => console.log('clic', e.message)); await sleep(it.espera2 || 1500); }
    if (it.accion) { const r = await p.evaluate(it.accion); console.log("accion", JSON.stringify(r)); await sleep(it.espera2 || 1200); }
    const f = path.join(OUT, it.nombre + '.png');
    await p.screenshot({ path: f, fullPage: !!it.completa });
    const h = await p.evaluate(() => document.documentElement.scrollHeight);
    console.log(f, 'url', p.url().replace(BASE, ''), 'alto', h);
  }
  await br.close();
})();
