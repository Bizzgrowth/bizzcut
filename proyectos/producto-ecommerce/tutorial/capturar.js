// CAP_REPO=<carpeta del repo> node capturar.js <carpeta> paso1 paso2 ...   (lee SEED_OWNER_PASSWORD de ese .env; no la imprime)
// Pasos extra del tutorial: "login" (entra con el propietario) · "llenar" (escribe correo y contraseña sin entrar) ·
//        "esperar:<ms>" · "probar:<json>" responde POST /api/ia/probar con ese archivo (la respuesta armada con datos reales)
// Zoom del navegador al 125 %: viewport 1229x630 CSS con DPR 2.5 → PNG de 3072x1575. UA de Safari en Mac, Bogotá, es-CO.
// Pasos: "/ruta" navegar · "clic:<texto>" clic en el elemento visible con ese texto · "sel:<css>" clic en selector ·
//        "tipo:<css>|<texto>" escribir en un campo · "js:<código>" · "vh:<alto CSS>" cambiar el alto de la ventana ·
//        "foto:<nombre>" foto · "info:<css>" imprime cajas (CSS px) de los elementos que encajan.
const puppeteer = require('/home/dikay/Documentos/bizzcut/challenge/kit/herramientas/node_modules/puppeteer-core');
const fs = require('fs'), path = require('path');
const env = Object.fromEntries(fs.readFileSync(path.join(process.env.CAP_REPO || path.join(__dirname, '../repo'), '.env'), 'utf8').split('\n').filter(l => /^[A-Z0-9_]+=/.test(l)).map(l => [l.split('=')[0], l.slice(l.indexOf('=') + 1)]));
const [, , DIR, ...pasos] = process.argv;
const UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15';
const B = 'http://localhost:' + (env.PANEL_PUERTO || 3000);
const pausa = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  fs.mkdirSync(DIR, { recursive: true });
  const br = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: true,
    args: ['--no-sandbox', '--hide-scrollbars', '--disable-gpu', '--use-angle=swiftshader', '--force-color-profile=srgb', '--lang=es-CO'] });
  const p = await br.newPage();
  await p.setUserAgent(UA);
  await p.emulateTimezone('America/Bogota');
  await p.setExtraHTTPHeaders({ 'Accept-Language': 'es-CO,es;q=0.9' });
  let vh = 630;
  await p.setViewport({ width: 1229, height: vh, deviceScaleFactor: 2.5 });
  await p.emulateMediaFeatures([{ name: 'prefers-reduced-motion', value: 'reduce' }]);
  await p.evaluateOnNewDocument(() => { const st = () => { const e = document.createElement('style'); e.textContent = '*,*::before,*::after{transition:none!important;animation-duration:0s!important;caret-color:transparent!important}'; document.head.appendChild(e); }; if (document.head) st(); else document.addEventListener('DOMContentLoaded', st); });
  const foto = async (n) => {
    await p.evaluate(() => document.fonts.ready); await pausa(1200);
    await p.evaluate(() => document.activeElement && document.activeElement.blur && document.activeElement.blur());
    await p.screenshot({ path: path.join(DIR, n + '.png'), captureBeyondViewport: false }); console.log('foto', n, vh);
  };
  let probar = null;
  await p.setRequestInterception(true);
  p.on('request', (rq) => {
    if (probar && rq.method() === 'POST' && /\/api\/ia\/probar$/.test(rq.url())) {
      setTimeout(() => rq.respond({ status: 200, contentType: 'application/json', body: fs.readFileSync(probar, 'utf8') }), 900);
    } else rq.continue();
  });
  for (const r of pasos) {
    const [acc, ...resto] = r.split(':'); const arg = resto.join(':');
    if (r === 'login' || r === 'llenar') {
      await p.goto(B + '/entrar', { waitUntil: 'networkidle0' }); await pausa(800);
      await p.type('input[formcontrolname=email]', env.SEED_OWNER_EMAIL || 'owner@crm.local', { delay: 10 });
      await p.type('input[formcontrolname=contrasena]', env.SEED_OWNER_PASSWORD, { delay: 5 });
      if (r === 'login') { await Promise.all([p.waitForNavigation({ waitUntil: 'networkidle0' }).catch(() => {}), p.click('button[type=submit]')]); await pausa(1500); console.log('tras login:', p.url()); }
    }
    else if (acc === 'esperar') await pausa(+arg);
    else if (acc === 'probar') probar = arg;
    else if (r.startsWith('/')) { await p.goto(B + r, { waitUntil: 'networkidle0', timeout: 30000 }).catch(() => console.log('timeout', r)); await pausa(1500); }
    else if (acc === 'foto') await foto(arg);
    else if (acc === 'vh') { vh = +arg; await p.setViewport({ width: 1229, height: vh, deviceScaleFactor: 2.5 }); await pausa(800); }
    else if (acc === 'js') { console.log('js →', String(JSON.stringify(await p.evaluate(arg))).slice(0, 2000)); await pausa(900); }
    else if (acc === 'sel') { const ok = await p.evaluate(s => { const el = document.querySelector(s); if (el) { el.click(); return true; } return false; }, arg); if (!ok) console.log('sin selector', arg); await pausa(1500); }
    else if (acc === 'clic') { const ok = await p.evaluate(t => { const el = [...document.querySelectorAll('a,button,[role=tab],.mat-mdc-tab,li,span,mat-chip-option,[role=option]')].filter(e => e.textContent.trim() === t && e.offsetParent).pop(); if (el) { el.click(); return true; } return false; }, arg); if (!ok) console.log('sin texto', arg); await pausa(1500); }
    else if (acc === 'tipo') { const [s, tx] = arg.split('|'); await p.click(s, { clickCount: 3 }).catch(() => console.log('sin campo', s)); await p.keyboard.type(tx, { delay: 15 }); await pausa(1500); }
    else if (acc === 'info') { console.log('info', arg, JSON.stringify(await p.evaluate(s => [...document.querySelectorAll(s)].filter(e => e.offsetParent).slice(0, 40).map(e => { const b = e.getBoundingClientRect(); return [e.textContent.trim().replace(/\s+/g, ' ').slice(0, 50), Math.round(b.x), Math.round(b.y), Math.round(b.width), Math.round(b.height)]; }), arg))); }
    else console.log('paso desconocido', r);
  }
  await br.close();
  require('child_process').execFileSync('python3', ['-c', "import sys,glob\nfrom PIL import Image\nfor f in glob.glob(sys.argv[1]+'/*.png'):\n  im=Image.open(f)\n  if im.width!=3072: im.crop((0,0,3072,im.height)).save(f)", DIR]);
})();
