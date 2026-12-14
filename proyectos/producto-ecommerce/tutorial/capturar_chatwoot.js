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
  await foto('cw_bandeja');
  const clicTexto = async t => p.evaluate(t => { const el = [...document.querySelectorAll('a, button, [role=button], li, span, div')].reverse().find(e => e.textContent.trim() === t && e.offsetParent); if (el) { el.click(); return true; } return false; }, t);
  console.log('menu', await clicTexto('Números por QR'));
  await foto('cw_numeros');
  console.log(await textos());
  fs.writeFileSync(path.join(DIR, 'html_02.txt'), await p.evaluate(() => (document.getElementById('negocio-numeros-qr-capa') || document.body).innerText));
  if (process.env.QUITAR) { console.log('quitar', await clicTexto('Quitar número')); await pausa(1500);
    console.log('capa', await p.evaluate(() => document.getElementById('negocio-numeros-qr-capa').innerText));
    const bq = await p.evaluate(() => [...document.querySelectorAll('#negocio-numeros-qr-capa button')].map(b => b.textContent.trim())); console.log('bq', bq);
    await p.type('#negocio-numeros-qr-capa input', 'WhatsApp · Ventas', { delay: 20 }); await pausa(500);
    console.log('conf', await clicTexto('Quitar número'));
    await pausa(3000); console.log('capa2', await p.evaluate(() => document.getElementById('negocio-numeros-qr-capa').innerText)); }
  await clicTexto('Conectar otro número'); await foto('cw_nuevo');
  console.log(await p.evaluate(() => document.getElementById('negocio-numeros-qr-capa').innerText));
  await p.type('#negocio-numeros-qr-nombre', 'Ventas', { delay: 30 }); await foto('cw_nombre');
  const botones = await p.evaluate(() => [...document.querySelectorAll('#negocio-numeros-qr-capa button')].map(b => b.textContent.trim()));
  console.log('botones', botones);
  const crear = botones.find(b => /crear|conectar|generar|seguir|continuar/i.test(b) && !/otro/i.test(b));
  console.log('clic', crear, await clicTexto(crear));
  for (let i = 0; i < 30; i++) { await pausa(2000); const ok = await p.evaluate(() => !!document.querySelector('#negocio-numeros-qr-capa img[src^="data:image"]')); if (ok) break; }
  await pausa(1500); await foto('cw_qr');
  console.log(await p.evaluate(() => document.getElementById('negocio-numeros-qr-capa').innerText));
  const r = await p.evaluate(() => { const i = document.querySelector('#negocio-numeros-qr-capa img'); if (!i) return null; const b = i.getBoundingClientRect(); const c = document.getElementById('negocio-numeros-qr-capa').getBoundingClientRect(); return { img: [b.x, b.y, b.width, b.height], capa: [c.x, c.y, c.width, c.height] }; });
  console.log('pos', JSON.stringify(r)); fs.writeFileSync(path.join(DIR, 'pos_qr.json'), JSON.stringify(r));
  conectar = true; console.log('instancia', inst);
  fs.writeFileSync(path.join(DIR, 'instancia.txt'), String(inst));
  await pausa(8000); await foto('cw_conectado');
  console.log(await p.evaluate(() => document.getElementById('negocio-numeros-qr-capa').innerText));
  const bts = await p.evaluate(() => [...document.querySelectorAll('#negocio-numeros-qr-capa button')].filter(b => !b.hidden).map(b => b.textContent.trim()));
  console.log('botones2', bts);
  // la otra vía: la API oficial de Meta
  const m2 = await clicTexto('Números oficiales'); console.log('oficiales', m2); await pausa(2500); await foto('cw_oficiales');
  console.log(await p.evaluate(() => document.body.innerText.slice(0, 1500)));
  await br.close();
})();
