// Solo «Números oficiales» (la API de Meta), sin pasar por el QR. Copia de capturar_chatwoot.js.
// Chatwoot de Calzado Rivera (base limpia): login con el admin local → bandeja → «Números por QR» → número nuevo → QR real de
// Evolution → (ilustrativo) «¡Conectado!» con número de ejemplo → «Números oficiales» (la API de Meta).  CAP_REPO = carpeta del repo.
const puppeteer = require('/home/dikay/Documentos/bizzcut/challenge/kit/herramientas/node_modules/puppeteer-core');
const fs = require('fs'), path = require('path');
const env = Object.fromEntries(fs.readFileSync(path.join(process.env.CAP_REPO, '.env'), 'utf8').split('\n').filter(l => /^[A-Z0-9_]+=/.test(l)).map(l => [l.split('=')[0], l.slice(l.indexOf('=') + 1)]));
const DIR = process.argv[2]; fs.mkdirSync(DIR, { recursive: true });
const pausa = ms => new Promise(r => setTimeout(r, ms));
const UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15';
(async () => {
  const br = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: true, args: ['--no-sandbox', '--hide-scrollbars', '--disable-gpu', '--force-color-profile=srgb', '--lang=es'] });
  const p = await br.newPage(); await p.setUserAgent(UA);
  // Ilustrativo: tras capturar el QR real, la lista del CRM se simula «conectada» (número de ejemplo) para pintar la vista real de «¡Conectado!».
  let conectar = false, inst = null;
  await p.setRequestInterception(true);
  p.on('request', r => {
    const u = r.url(); const m = u.match(/numeros-qr\/(qr-[a-f0-9]+)\//); if (m) inst = m[1];
    if (conectar && r.method() === 'GET' && /\/api\/chatwoot-botones\/numeros-qr\/?(\?.*)?$/.test(u))
      return r.respond({ status: 200, contentType: 'application/json', headers: { 'access-control-allow-origin': '*' },
        body: JSON.stringify({ activo: true, max: 10, numeros: [{ instancia: inst, nombre: 'WhatsApp · Ventas', bandejaId: 2, estado: 'open', numero: '573000000000', perfil: 'Calzado Rivera' }] }) });
    if (conectar && /numeros-qr\/qr-[a-f0-9]+\/qr/.test(u))
      return r.respond({ status: 200, contentType: 'application/json', headers: { 'access-control-allow-origin': '*' }, body: JSON.stringify({ estado: 'open', qr: null }) });
    r.continue();
  });
  await p.setViewport({ width: 1229, height: 630, deviceScaleFactor: 2.5 }); await p.emulateTimezone('America/Bogota');
  const foto = async n => { await pausa(1200); await p.screenshot({ path: path.join(DIR, n + '.png') }); console.log('foto', n); };
  const textos = async () => p.evaluate(() => [...document.querySelectorAll('button, a, [role=button]')].map(b => b.textContent.trim()).filter(Boolean).slice(0, 80).join(' | '));
  await p.goto(`http://localhost:${env.CHATWOOT_PUERTO || 3010}/app/login`, { waitUntil: 'networkidle2' }); await pausa(3000); console.log(await p.evaluate(() => [...document.querySelectorAll('input')].map(i => i.type + ':' + i.name + ':' + i.id).join(' ')));
  await p.waitForSelector('input'); await pausa(2500); await p.type('input[type=email], input[name=email], input[type=text]', env.CHATWOOT_ADMIN_EMAIL || 'owner@crm.local');
  await p.type('input[type=password]', env.CHATWOOT_ADMIN_PASSWORD);
  await Promise.all([p.waitForNavigation({ waitUntil: 'networkidle2' }).catch(() => {}), p.click('button[type=submit]')]);
  await pausa(5000);
  console.log('url', p.url());
  const cuenta = (p.url().match(/accounts\/(\d+)/) || [])[1]; console.log('cuenta', cuenta);
  await p.goto(`http://localhost:${env.CHATWOOT_PUERTO || 3010}/app/accounts/${cuenta}/dashboard`, { waitUntil: 'networkidle2' }); await pausa(5000);
  await foto('cw_bandeja2');
  const clicTexto = async t => p.evaluate(t => { const el = [...document.querySelectorAll('a, button, [role=button], li, span, div')].reverse().find(e => e.textContent.trim() === t && e.offsetParent); if (el) { el.click(); return true; } return false; }, t);
  console.log('menu', await p.evaluate(() => [...document.querySelectorAll('a,button,li')].map(e=>e.textContent.trim()).filter(t=>/N[úu]meros/.test(t)).join(' | ')));
  const m2 = await clicTexto('Números oficiales (API de Meta)'); console.log('oficiales', m2); await pausa(2500); await foto('cw_oficiales');
  console.log(await p.evaluate(() => document.body.innerText.slice(0, 1500)));
  await br.close();
})();
