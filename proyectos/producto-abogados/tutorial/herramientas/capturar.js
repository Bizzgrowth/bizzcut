// node capturar.js <carpeta> paso1 paso2 ...   (lee el .env del clon; las contraseñas no se imprimen)
// Zoom del navegador al 125 %: viewport 1229x630 CSS con DPR 2.5 → PNG de 3072x1575 (1536x788 puntos lógicos, el área de
// página de Safari). UA de Safari en Mac, Bogotá, es-CO.
// Pasos: "/ruta=nombre" (navegar y foto) | "/ruta" (solo navegar) | "clic:<texto>[=nombre]" | "sel:<css>[=nombre]"
//        "js:<código>[=nombre]" | "mide:<css>|<clave>" (caja en puntos lógicos → <carpeta>/medidas.json)
//        "mideTxt:<texto>|<clave>" | "alto:<px CSS>=nombre" (foto alta de la página: scroll interno del contenido)
//        "espera:<ms>" | "foto=nombre"
const puppeteer = require('/home/dikay/Documentos/bizzcut/challenge/kit/herramientas/node_modules/puppeteer-core');
const fs = require('fs'), path = require('path');
const env = Object.fromEntries(fs.readFileSync(process.env.ENV_FILE || path.join(__dirname, '../marca/.env'), 'utf8').split('\n').filter(l => /^[A-Z0-9_]+=/.test(l)).map(l => [l.split('=')[0], l.slice(l.indexOf('=') + 1)]));
const [, , DIR, ...pasos] = process.argv;
const UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15';
const B = env.PANEL_URL || 'http://localhost:3000';
// ANCHO=1536 → zoom de navegador al 100 % (DPR 2); por defecto 1229 CSS = 125 % (DPR 2,5). Mismo PNG de 3072 px.
const VW = +(process.env.ANCHO || 1229), DPR = 3072 / VW, VH = VW === 1229 ? 630 : 788;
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
  await p.setViewport({ width: VW, height: VH, deviceScaleFactor: DPR });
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
  const K = 1536 / VW; const caja = (b) => b && [Math.round(b.x * K), Math.round(b.y * K), Math.round(b.w * K), Math.round(b.h * K)];
  await p.goto(B + '/entrar', { waitUntil: 'networkidle0' });
  await pausa(800);
  if (process.env.SIN_LOGIN) {
    // Solo la pantalla de entrada: «entrar» = vacía; «entrar_lleno» = con el correo y la contraseña (puntos) escritos.
    await foto('entrar');
    await p.type('input[formcontrolname=email]', env.SEED_OWNER_EMAIL, { delay: 5 });
    await p.type('input[formcontrolname=contrasena]', env.SEED_OWNER_PASSWORD, { delay: 5 });
    await p.evaluate(() => document.activeElement && document.activeElement.blur());
    await foto('entrar_lleno');
    const m = await p.evaluate(() => { const K = 1536 / innerWidth; const c = (q) => { const e = document.querySelector(q); if (!e) return null; const b = e.getBoundingClientRect(); return [b.x * K, b.y * K, b.width * K, b.height * K].map(Math.round); }; return { email: c('input[formcontrolname=email]'), clave: c('input[formcontrolname=contrasena]'), boton: c('button[type=submit]') }; });
    fs.writeFileSync(path.join(DIR, 'entrar.json'), JSON.stringify(m)); console.log('entrar', JSON.stringify(m));
    await br.close(); return;
  }
  await p.type('input[formcontrolname=email]', env.SEED_OWNER_EMAIL, { delay: 10 });
  await p.type('input[formcontrolname=contrasena]', env.SEED_OWNER_PASSWORD, { delay: 5 });
  await Promise.all([p.waitForNavigation({ waitUntil: 'networkidle0' }).catch(() => {}), p.click('button[type=submit]')]);
  await pausa(1500);
  console.log('tras login:', p.url());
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
    else if (accion.startsWith('clic:')) { const ok = await p.evaluate(t => { const el = [...document.querySelectorAll('a,button,[role=tab],[role=menuitem],[role=option],.mat-mdc-tab,li,span,td,div')].filter(e => e.offsetParent && e.textContent.trim() === t).pop() || [...document.querySelectorAll('button,a,[role=tab],.mat-mdc-chip,mat-chip-option,mat-chip')].filter(e => e.offsetParent && new RegExp('^' + t + '\\s*\\d*$').test(e.textContent.trim().replace(/\s+/g, ' '))).pop(); if (el) { el.click(); return true; } return false; }, accion.slice(5)); if (!ok) console.log('SIN TEXTO', accion); await pausa(1500); }
    else if (accion.startsWith('alto:')) {
      // foto alta: se agranda la ventana hasta mostrar todo el contenido (la barra lateral queda arriba)
      const h = +accion.slice(5);
      await p.setViewport({ width: VW, height: h, deviceScaleFactor: DPR }); await pausa(1500);
      await p.evaluate(() => document.fonts.ready); await pausa(800);
      await p.screenshot({ path: path.join(DIR, nombre + '.png') }); console.log('foto alta', nombre);
      await p.setViewport({ width: VW, height: VH, deviceScaleFactor: DPR }); await pausa(800);
      continue;
    }
    else { await p.goto(B + accion, { waitUntil: 'networkidle0', timeout: 30000 }).catch(() => console.log('timeout', accion)); await pausa(1500); }
    if (nombre) await foto(nombre);
  }
  fs.writeFileSync(MED, JSON.stringify(med, null, 1));
  await br.close();
  // 1229 px x 2,5 = 3072,5: se recorta a 3072 de ancho.
  require('child_process').execFileSync('python3', ['-c', "import sys,glob\nfrom PIL import Image\nfor f in glob.glob(sys.argv[1]+'/*.png'):\n  im=Image.open(f)\n  if im.size[0]!=3072: im.crop((0,0,3072,im.size[1])).save(f)", DIR]);
})();
