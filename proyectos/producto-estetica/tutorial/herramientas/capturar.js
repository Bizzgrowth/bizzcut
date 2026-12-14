// node capturar.js <carpeta> paso1 paso2 ...   (lee tutorial/marca/.env; las contraseñas no se imprimen)
// ENTRAR=1: además fotos de la pantalla de entrada vacía (00_entrar) y llena (01_entrar_lleno) antes de entrar.
// Viewport 1440x900 CSS a 2x (el del rediseño) → reducido y centrado en 3072x1575 (1536x788 puntos lógicos, el área de
// página de Safari). UA de Safari en Mac, Bogotá, es-CO.
// Pasos: "/ruta=nombre" (navegar y foto) | "/ruta" (solo navegar) | "clic:<texto>[=nombre]" | "sel:<css>[=nombre]"
//        "js:<código>[=nombre]" | "mide:<css>|<clave>" (caja en puntos lógicos → <carpeta>/medidas.json)
//        "mideTxt:<texto>|<clave>" | "alto:<px CSS>=nombre" (foto alta de la página: scroll interno del contenido)
//        "espera:<ms>" | "foto=nombre"
const puppeteer = require('/home/dikay/Documentos/bizzcut/challenge/kit/herramientas/node_modules/puppeteer-core');
const fs = require('fs'), path = require('path');
const env = Object.fromEntries(fs.readFileSync(path.join(__dirname, '../marca/.env'), 'utf8').split('\n').filter(l => /^[A-Z0-9_]+=/.test(l)).map(l => [l.split('=')[0], l.slice(l.indexOf('=') + 1)]));
const [, , DIR, ...pasos] = process.argv;
const UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15';
const B = env.PANEL_URL || 'http://localhost:3000';
const pausa = ms => new Promise(r => setTimeout(r, ms));
const MED = path.join(DIR, 'medidas.json');
(async () => {
  fs.mkdirSync(DIR, { recursive: true });
  const med = fs.existsSync(MED) ? JSON.parse(fs.readFileSync(MED, 'utf8')) : {};
  const br = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: true,
    args: ['--no-sandbox', '--hide-scrollbars', '--disable-gpu', '--use-angle=swiftshader', '--force-color-profile=srgb', '--lang=es-CO'] });
  const p = await br.newPage();
  await p.setUserAgent(UA);
  await p.emulateTimezone('America/Bogota');
  await p.setExtraHTTPHeaders({ 'Accept-Language': 'es-CO,es;q=0.9' });
  await p.setViewport({ width: 1440, height: 900, deviceScaleFactor: 2 });
  await p.emulateMediaFeatures([{ name: 'prefers-reduced-motion', value: 'reduce' }]);
  // FECHA_FALSA (ISO con zona): el reloj del NAVEGADOR (solo la interfaz) arranca en esa hora y corre normal.
  if (process.env.FECHA_FALSA) {
    const objetivo = Date.parse(process.env.FECHA_FALSA);
    await p.evaluateOnNewDocument((obj) => {
      const D = Date, delta = obj - D.now();
      class F extends D { constructor(...a) { if (a.length === 0) super(D.now() + delta); else super(...a); } static now() { return D.now() + delta; } }
      F.parse = D.parse; F.UTC = D.UTC; globalThis.Date = F;
    }, objetivo);
  }
  await p.evaluateOnNewDocument(() => { const st = () => { const e = document.createElement('style'); e.textContent = '*,*::before,*::after{transition:none!important}'; document.head.appendChild(e); }; if (document.head) st(); else document.addEventListener('DOMContentLoaded', st); });
  const foto = async (n) => { await p.evaluate(() => document.fonts.ready); await pausa(1200); await p.screenshot({ path: path.join(DIR, n + '.png'), captureBeyondViewport: false }); console.log('foto', n); };
  const caja = (b) => b && [Math.round(b.x * 0.875 + 138), Math.round(b.y * 0.875), Math.round(b.w * 0.875), Math.round(b.h * 0.875)];   // lógicos de la captura final
  await p.goto(B + '/entrar', { waitUntil: 'networkidle0' });
  await pausa(800);
  if (process.env.ENTRAR) await foto('00_entrar');
  await p.type('input[formcontrolname=email]', env.SEED_OWNER_EMAIL, { delay: 10 });
  await p.type('input[formcontrolname=contrasena]', env.SEED_OWNER_PASSWORD, { delay: 5 });
  if (process.env.ENTRAR) { await p.evaluate(() => document.activeElement && document.activeElement.blur()); await foto('01_entrar_lleno'); }
  await Promise.all([p.waitForNavigation({ waitUntil: 'networkidle0' }).catch(() => {}), p.click('button[type=submit]')]);
  await pausa(1500);
  for (let intento = 2; intento <= 4 && p.url().includes('/entrar'); intento++) {
    const aviso = await p.evaluate(() => [...document.querySelectorAll('[role=alert], .error, .mensaje-error, mat-error')].map((e) => e.textContent.trim()).join(' | '));
    console.log('login no entró (aviso: ' + (aviso || '-') + '), intento', intento);
    await pausa(4000);
    await p.goto(B + '/entrar', { waitUntil: 'networkidle0' }); await pausa(1500);
    await p.type('input[formcontrolname=email]', env.SEED_OWNER_EMAIL, { delay: 20 });
    await p.type('input[formcontrolname=contrasena]', env.SEED_OWNER_PASSWORD, { delay: 10 });
    await pausa(500);
    await Promise.all([p.waitForNavigation({ waitUntil: 'networkidle0' }).catch(() => {}), p.click('button[type=submit]')]);
    await pausa(3000);
  }
  console.log('tras login:', p.url());
  if (p.url().includes('/entrar')) throw new Error('sin sesión en el panel');
  for (const r of pasos) {
    if (r.startsWith('mideJs:')) {
      const [q, clave] = r.slice(7).split('|');
      const b = await p.evaluate((q) => { const el = eval(q); if (!el) return null; const k = el.getBoundingClientRect(); return { x: k.x, y: k.y, w: k.width, h: k.height }; }, q);
      med[clave] = caja(b); console.log('mide', clave, JSON.stringify(med[clave]));
      continue;
    }
    if (r.startsWith('mide:') || r.startsWith('mideTxt:')) {
      const [q, clave] = r.slice(r.indexOf(':') + 1).split('|');
      const b = await p.evaluate((q, porTexto) => {
        const el = porTexto ? [...document.querySelectorAll('a,button,span,td,th,div,li,h1,h2,h3,p,label,mat-chip,[role=tab]')].filter(e => e.offsetParent && e.textContent.trim() === q).pop()
                            : document.querySelector(q);
        if (!el) return null; const k = el.getBoundingClientRect(); return { x: k.x, y: k.y, w: k.width, h: k.height };
      }, q, r.startsWith('mideTxt:'));
      med[clave] = caja(b); console.log('mide', clave, JSON.stringify(med[clave]));
      continue;
    }
    if (r.startsWith('espera:')) { await pausa(+r.slice(7)); continue; }
    const k = r.lastIndexOf('=');
    const conNombre = k > 0 && /^[a-z0-9_]+$/.test(r.slice(k + 1));
    const accion = conNombre ? r.slice(0, k) : r, nombre = conNombre ? r.slice(k + 1) : null;
    if (accion === 'foto') { /* solo foto */ }
    else if (accion.startsWith('js:')) { await p.evaluate(accion.slice(3)); await pausa(900); }
    else if (accion.startsWith('sel:')) { const ok = await p.evaluate(s => { const el = document.querySelector(s); if (el) { el.click(); return true; } return false; }, accion.slice(4)); if (!ok) console.log('SIN SELECTOR', accion); await pausa(1500); }
    else if (accion.startsWith('clic:')) { const ok = await p.evaluate(t => { const el = [...document.querySelectorAll('a,button,[role=tab],[role=menuitem],[role=option],.mat-mdc-tab,li,span,td,div')].filter(e => e.offsetParent && e.textContent.trim() === t).pop(); if (el) { el.click(); return true; } return false; }, accion.slice(5)); if (!ok) console.log('SIN TEXTO', accion); await pausa(1500); }
    else if (accion.startsWith('alto:')) {
      // foto alta: se agranda la ventana hasta mostrar todo el contenido (la barra lateral queda arriba)
      const h = +accion.slice(5);
      await p.setViewport({ width: 1440, height: h, deviceScaleFactor: 2 }); await pausa(1500);
      await p.evaluate(() => document.fonts.ready); await pausa(800);
      await p.screenshot({ path: path.join(DIR, nombre + '.png') }); console.log('foto alta', nombre);
      await p.setViewport({ width: 1440, height: 900, deviceScaleFactor: 2 }); await pausa(800);
      continue;
    }
    else { await p.goto(B + accion, { waitUntil: 'networkidle0', timeout: 30000 }).catch(() => console.log('timeout', accion)); await pausa(1500); }
    if (nombre) await foto(nombre);
  }
  fs.writeFileSync(MED, JSON.stringify(med, null, 1));
  await br.close();
  // 1440x900 CSS a 2x (como diseno/capturas) → se reduce a 1575 px de alto (x0,875: el área de página de Safari) y se completa
  // a 3072 de ancho repitiendo el fondo de los bordes (el panel queda centrado, entero, con su barra lateral completa).
  require('child_process').execFileSync('python3', ['-c', `import sys,glob
from PIL import Image
for f in glob.glob(sys.argv[1]+'/*.png'):
  im=Image.open(f).convert('RGB')
  if im.size[0]!=2880: continue
  k=0.875; w=round(im.size[0]*k); h=round(im.size[1]*k)
  im=im.resize((w,h),Image.LANCZOS)
  out=Image.new('RGB',(3072,h)); x0=(3072-w)//2
  out.paste(im.crop((0,0,1,h)).resize((x0,h)),(0,0)); out.paste(im.crop((w-1,0,w,h)).resize((3072-w-x0,h)),(x0+w,0)); out.paste(im,(x0,0))
  out.save(f)`, DIR]);
})();
