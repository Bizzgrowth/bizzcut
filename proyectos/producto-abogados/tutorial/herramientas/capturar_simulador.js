// Prueba real en el simulador de WhatsApp (puerto 4301, contraseña del .env, nunca impresa): Carla Jiménez Duarte
// (número registrado como clienta en el CRM) escribe; la respuesta de Clara se entrega por la API Graph del simulador
// (lo mismo que haría Chatwoot). Fotos al 125 % (3072 px) y medidas en puntos lógicos → <carpeta>/simulador.json.
// node capturar_simulador.js <carpeta>   (cwd: la copia local del repo, para docker compose exec)
const puppeteer = require('/home/dikay/Documentos/bizzcut/challenge/kit/herramientas/node_modules/puppeteer-core');
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const env = Object.fromEntries(fs.readFileSync(process.env.ENV_FILE || path.join(__dirname, '../marca/.env'), 'utf8').split('\n').filter(l => /^[A-Z0-9_]+=/.test(l)).map(l => [l.split('=')[0], l.slice(l.indexOf('=') + 1)]));
const DIR = process.argv[2];
const UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15';
const URL = `http://127.0.0.1:${env.SIMULADOR_PUERTO || 4301}/`;
const TEL = '573909990102';
const PREGUNTA = 'Hola, ¿cómo va mi declaración de renta?';
const RESPUESTA = 'Hola, Carla. Su declaración de renta del año gravable 2025 va en la etapa «En revisión». '
  + 'La próxima fecha es el jueves 17 de diciembre a las 10:00 a. m.: reunión con Natalia Cárdenas para revisar y firmar el borrador.';
const pausa = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  fs.mkdirSync(DIR, { recursive: true });
  const br = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: true,
    args: ['--no-sandbox', '--hide-scrollbars', '--disable-gpu', '--use-angle=swiftshader', '--force-color-profile=srgb', '--lang=es-CO'] });
  const p = await br.newPage();
  await p.setUserAgent(UA);
  await p.emulateTimezone('America/Bogota');
  await p.authenticate({ username: 'simulador', password: env.SIMULADOR_CLAVE });
  await p.setViewport({ width: 1229, height: 630, deviceScaleFactor: 2.5 });
  // las horas de las burbujas, a la mañana del video (lun 14 dic, 9:14): solo la vista
  const objetivo = Date.parse('2026-12-14T09:14:00-05:00');
  await p.evaluateOnNewDocument((obj) => {
    const delta = obj - Date.now(), orig = Date.prototype.toLocaleTimeString;
    Date.prototype.toLocaleTimeString = function (...a) { return orig.apply(new Date(this.getTime() + delta), a); };
  }, objetivo);
  await p.goto(URL, { waitUntil: 'networkidle0' });
  await p.waitForSelector('#clientes li');
  await pausa(600);
  const K = 1536 / 1229;
  const caja = async (sel) => p.evaluate((s) => { const e = typeof s === 'string' ? document.querySelector(s) : null; if (!e) return null; const r = e.getBoundingClientRect(); return [r.x, r.y, r.width, r.height]; }, sel)
    .then((b) => b && b.map((v) => Math.round(v * K)));
  const foto = async (n) => { await pausa(900); await p.screenshot({ path: path.join(DIR, n + '.png') }); console.log('foto', n); };
  const med = {};
  await foto('sim_lista');
  // abrir el chat de Carla
  const hecho = await p.evaluate(() => { const li = [...document.querySelectorAll('#clientes li')].find((x) => /Carla/.test(x.textContent)); if (!li) return false; (li.querySelector('button,a') || li).click(); return true; });
  if (!hecho) throw new Error('no está Carla en la lista');
  med.li_carla = await p.evaluate(() => { const li = [...document.querySelectorAll('#clientes li')].find((x) => /Carla/.test(x.textContent)); const r = li.getBoundingClientRect(); return [r.x, r.y, r.width, r.height]; }).then((b) => b.map((v) => Math.round(v * K)));
  await pausa(700);
  med.texto = await caja('#texto'); med.enviar = await caja('#enviar'); med.cab = await caja('#chat-nombre'); med.tel = await caja('#chat-tel');
  med.mensajes = await caja('#mensajes');
  await foto('sim_chat');
  // la clienta escribe y envía (mensaje entrante real: llega a Chatwoot)
  await p.type('#texto', PREGUNTA, { delay: 15 });
  await foto('sim_escrito');
  await p.click('#enviar');
  await p.waitForFunction((t) => [...document.querySelectorAll('#mensajes *')].some((e) => e.textContent.trim().startsWith(t)), {}, 'Hola, ¿cómo va');
  await p.evaluate(() => { const i = document.querySelector('#texto'); i.blur(); });
  await foto('sim_pregunta');
  const burbujas = async () => p.evaluate(() => [...document.querySelectorAll('#mensajes > *')].map((e) => { const r = e.getBoundingClientRect(); return [e.className, e.textContent.trim().slice(0, 60), r.x, r.y, r.width, r.height]; }));
  med.burbujas_1 = (await burbujas()).map(([c, t, ...b]) => [c, t, ...b.map((v) => Math.round(v * K))]);
  // la respuesta de Clara (envío saliente por la API Graph simulada, dentro de la red de Docker)
  const cuerpo = JSON.stringify({ messaging_product: 'whatsapp', recipient_type: 'individual', to: TEL, type: 'text', text: { body: RESPUESTA } });
  const js = `fetch('http://127.0.0.1:4300/v21.0/'+process.env.META_PHONE_NUMBER_ID+'/messages',{method:'POST',headers:{'Content-Type':'application/json'},body:process.argv[1]}).then(r=>r.text()).then(t=>console.log(t.slice(0,120)))`;
  console.log(execFileSync('docker', ['compose', 'exec', '-T', 'meta-simulador', 'node', '-e', js, cuerpo], { encoding: 'utf8' }).trim());
  await p.waitForFunction(() => [...document.querySelectorAll('#mensajes *')].some((e) => e.textContent.includes('En revisión')), { timeout: 20000 });
  await foto('sim_respuesta');
  med.burbujas_2 = (await burbujas()).map(([c, t, ...b]) => [c, t, ...b.map((v) => Math.round(v * K))]);
  // frases de la respuesta (para resaltar la etapa y la fecha)
  med.frases = await p.evaluate((K) => {
    const out = {};
    const nodo = [...document.querySelectorAll('#mensajes *')].reverse().find((e) => e.childNodes.length && [...e.childNodes].some((n) => n.nodeType === 3 && n.textContent.includes('En revisión')));
    const tn = [...nodo.childNodes].find((n) => n.nodeType === 3 && n.textContent.includes('En revisión'));
    for (const f of ['«En revisión»', 'jueves 17 de diciembre a las 10:00 a. m.']) {
      const i = tn.textContent.indexOf(f); if (i < 0) continue;
      const rg = document.createRange(); rg.setStart(tn, i); rg.setEnd(tn, i + f.length);
      out[f] = [...rg.getClientRects()].map((r) => [r.x, r.y, r.width, r.height].map((v) => Math.round(v * K)));
    }
    return out;
  }, K);
  fs.writeFileSync(path.join(DIR, 'simulador.json'), JSON.stringify(med, null, 1));
  console.log(JSON.stringify(med).slice(0, 400));
  await br.close();
})().catch((e) => { console.error(e); process.exit(1); });
