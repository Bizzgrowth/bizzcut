// node capturar_v3.js <carpeta> paso1 paso2 ...   (lee SEED_OWNER_PASSWORD del .env del clon; no la imprime)
// Zoom del navegador al 125 %: viewport 1229x630 lógicos con DPR 2.5 → PNG de 3072x1575. UA de Safari en Mac, Bogotá, es-CO.
// Pasos: "/ruta=nombre" | "sel:<css>=nombre" (clic en selector y foto) | "clic:<texto>=nombre" | "js:<código>=nombre"
//        "/ruta" sin nombre = solo navegar; "sel:<css>" / "clic:<texto>" sin nombre = solo clic.
const puppeteer = require('/home/dikay/Documentos/bizzcut/challenge/kit/herramientas/node_modules/puppeteer-core');
const fs = require('fs'), path = require('path');
const env = Object.fromEntries(fs.readFileSync(path.join(__dirname, 'repo/.env'), 'utf8').split('\n').filter(l => /^[A-Z0-9_]+=/.test(l)).map(l => [l.split('=')[0], l.slice(l.indexOf('=') + 1)]));
const [, , DIR, ...pasos] = process.argv;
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
  await p.setExtraHTTPHeaders({ 'Accept-Language': 'es-CO,es;q=0.9' });
  await p.setViewport({ width: 1229, height: 630, deviceScaleFactor: 2.5 });
  // Sin animaciones de entrada: la foto sale con todo visible (el costado del login se quedaba a medio aparecer).
  await p.emulateMediaFeatures([{ name: 'prefers-reduced-motion', value: 'reduce' }]);
  // Sin transiciones: la barra lateral no puede quedar a medio plegar en una foto.
  await p.evaluateOnNewDocument(() => { const st = () => { const e = document.createElement('style'); e.textContent = '*,*::before,*::after{transition:none!important}'; document.head.appendChild(e); }; if (document.head) st(); else document.addEventListener('DOMContentLoaded', st); });
  // Antes de cada foto: barra lateral desplegada y en su sitio (nada desplazado de lado) y sin transiciones a medias.
  const revisarBarra = async (n) => {
    const r = await p.evaluate(() => { document.querySelectorAll('.disposicion, .disposicion *').forEach(e => { if (e.scrollLeft) e.scrollLeft = 0; });
      const b = document.querySelector('.barra'); if (!b) return null; const q = b.getBoundingClientRect(); return { x: q.x, w: q.width }; });
    if (r && (r.x !== 0 || r.w < 290)) console.log('AVISO barra', n, JSON.stringify(r));
  };
  const foto = async (n) => { await p.evaluate(() => document.fonts.ready); await pausa(1200); await revisarBarra(n); await p.screenshot({ path: path.join(DIR, n + '.png'), captureBeyondViewport: false }); console.log('foto', n); };
  await p.goto(B + '/entrar', { waitUntil: 'networkidle0' });
  await pausa(800);
  await foto('00_entrar');
  await p.type('input[formcontrolname=email]', env.SEED_OWNER_EMAIL || 'owner@crm.local', { delay: 20 });
  await p.type('input[formcontrolname=contrasena]', env.SEED_OWNER_PASSWORD, { delay: 10 });
  await p.evaluate(() => document.activeElement.blur());
  await foto('01_entrar_lleno');
  await Promise.all([p.waitForNavigation({ waitUntil: 'networkidle0' }).catch(() => {}), p.click('button[type=submit]')]);
  await pausa(1500);
  console.log('tras login:', p.url());
  for (const r of pasos) {
    const k = r.lastIndexOf('=');
    const conNombre = k > 0 && /^[0-9]{2}_[a-z0-9_]+$/.test(r.slice(k + 1));
    const accion = conNombre ? r.slice(0, k) : r, nombre = conNombre ? r.slice(k + 1) : null;
    if (accion.startsWith('js:')) { await p.evaluate(accion.slice(3)); await pausa(900); }
    else if (accion.startsWith('sel:')) { const ok = await p.evaluate(s => { const el = document.querySelector(s); if (el) { el.click(); return true; } return false; }, accion.slice(4)); if (!ok) console.log('sin selector', accion); await pausa(1500); }
    else if (accion.startsWith('clic:')) { const ok = await p.evaluate(t => { const el = [...document.querySelectorAll('a,button,[role=tab],.mat-mdc-tab,li,span')].find(e => e.textContent.trim() === t && e.offsetParent); if (el) { el.click(); return true; } return false; }, accion.slice(5)); if (!ok) console.log('sin texto', accion); await pausa(1500); }
    else { await p.goto(B + accion, { waitUntil: 'networkidle0', timeout: 30000 }).catch(() => console.log('timeout', accion)); await pausa(1500); }
    if (nombre) await foto(nombre);
  }
  await br.close();
  // 1229 px x 2,5 = 3072,5: se recorta a 3072 x 1575 exactos.
  require('child_process').execFileSync('python3', ['-c', "import sys,glob\nfrom PIL import Image\nfor f in glob.glob(sys.argv[1]+'/*.png'):\n  im=Image.open(f)\n  if im.size!=(3072,1575): im.crop((0,0,3072,1575)).save(f)", DIR]);
})();
