// Capturas del simulador de WhatsApp (maqueta con la página real), al 125 % como el resto (3072 x 1575).
// node capturar_sim.js <carpeta> [puerto]
const puppeteer = require('/home/dikay/Documentos/bizzcut/challenge/kit/herramientas/node_modules/puppeteer-core');
const fs = require('fs'), path = require('path');
const [, , DIR, PUERTO = '4391'] = process.argv;
const B = 'http://127.0.0.1:' + PUERTO;
const pausa = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  fs.mkdirSync(DIR, { recursive: true });
  const br = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: true,
    args: ['--no-sandbox', '--hide-scrollbars', '--disable-gpu', '--use-angle=swiftshader', '--force-color-profile=srgb', '--lang=es-CO'] });
  const p = await br.newPage();
  await p.emulateTimezone('America/Bogota');
  await p.setViewport({ width: 1229, height: 630, deviceScaleFactor: 2.5 });
  // la nota de voz con su duración real (el simulador la deja en preload=none: sin esto se ve 0:00 / 0:00)
  const audios = () => p.evaluate(() => Promise.all([...document.querySelectorAll('audio')].map(a => a.readyState >= 1 ? 0 :
    new Promise(r => { a.preload = 'metadata'; a.addEventListener('loadedmetadata', r, { once: true }); a.addEventListener('error', r, { once: true }); a.load(); setTimeout(r, 4000); }))));
  const foto = async (n) => { await pausa(1200); await audios(); await pausa(1000); await p.evaluate(() => document.activeElement && document.activeElement.blur()); await p.screenshot({ path: path.join(DIR, n + '.png') }); console.log('foto', n); };
  const paso = async (n) => { await fetch(B + '/control?paso=' + n); await pausa(1800); };
  await paso(0);
  await p.goto(B + '/', { waitUntil: 'networkidle0' });
  await foto('s0_lista');
  await p.evaluate(() => [...document.querySelectorAll('#clientes button')].find(b => /Wilson/.test(b.textContent)).click());
  await foto('s1_chat');
  console.log('cajas', JSON.stringify(await p.evaluate(() => { const r = s => { const e = document.querySelector(s); if (!e) return null; const b = e.getBoundingClientRect(); return [b.x, b.y, b.width, b.height]; }; return { clip: r('#clip'), texto: r('#texto'), enviar: r('#enviar'), mensajes: r('#mensajes'), lista: r('.lista') }; })));
  await p.click('#clip'); await pausa(500);
  console.log('menu', JSON.stringify(await p.evaluate(() => [...document.querySelectorAll('#menu-adjuntos button')].map(b => { const r = b.getBoundingClientRect(); return [b.textContent, r.x, r.y, r.width, r.height]; }))));
  await foto('s1b_menu');
  await p.evaluate(() => { document.querySelector('#menu-adjuntos').hidden = true; });
  for (const n of [1, 2, 3, 4, 5, 6]) { await paso(n); await p.evaluate(() => { const c = document.querySelector('#mensajes'); c.scrollTop = c.scrollHeight; }); await foto('s' + (n + 1)); }
  // la respuesta del borrador, desde su comienzo (para leerla entera)
  await paso(2); await pausa(500);
  await p.evaluate(() => { const c = document.querySelector('#mensajes'); const u = [...c.children].pop(); c.scrollTop = u.offsetTop - c.offsetTop - 60; });
  await foto('s3_arriba');
  for (const n of [2, 6]) { await paso(n); await pausa(400); await p.evaluate(() => { const c = document.querySelector('#mensajes'); c.scrollTop = c.scrollHeight; });
    await pausa(900); console.log('burbujas paso', n, JSON.stringify(await p.evaluate(() => [...document.querySelectorAll('#mensajes > *')].map(e => { const r = e.getBoundingClientRect(); return [e.className, Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height), e.textContent.trim().slice(0, 40)]; })))); }
  console.log('burbujas', JSON.stringify(await p.evaluate(() => [...document.querySelectorAll('#mensajes > *')].map(e => { const r = e.getBoundingClientRect(); return [e.className, r.y, r.height]; }))));
  await br.close();
})();
