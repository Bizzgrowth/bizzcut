// Cajas (px lógicos, coordenadas del documento) de elementos por texto exacto o selector. Uso: node medir.js lista.json salida.json
const puppeteer = require('/home/dikay/Documentos/bizzcut/challenge/kit/herramientas/node_modules/puppeteer-core');
const fs = require('fs');
const [, , LISTA, OUT] = process.argv; const BASE = 'http://localhost:5280';
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
(async () => {
  const br = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: true, userDataDir: process.env.PERFIL,
    args: ['--no-sandbox', '--hide-scrollbars', '--use-angle=vulkan', '--enable-features=Vulkan', '--lang=es-CO'] });
  const p = await br.newPage(); await p.setViewport({ width: 1536, height: 788, deviceScaleFactor: 1 }); await p.emulateTimezone('America/Bogota');
  const res = {};
  for (const it of JSON.parse(fs.readFileSync(LISTA, 'utf8'))) {
    await p.goto(it.ruta.startsWith('http') ? it.ruta : BASE + it.ruta, { waitUntil: 'networkidle2', timeout: 30000 }).catch(() => {});
    await sleep(it.espera || 3000);
    if (it.accion) { await p.evaluate(it.accion); await sleep(2500); }
    res[it.nombre] = await p.evaluate((ts) => {
      const o = {};
      for (const [k, t] of Object.entries(ts)) {
        let el = null;
        if (t.startsWith('css:')) el = document.querySelector(t.slice(4));
        else { const all = [...document.querySelectorAll('body *')].filter((e) => e.textContent.trim() === t && e.offsetParent !== null);
          el = all.sort((a, b) => a.getBoundingClientRect().width * a.getBoundingClientRect().height - b.getBoundingClientRect().width * b.getBoundingClientRect().height)[0]; }
        if (!el) { o[k] = null; continue; }
        const r = el.getBoundingClientRect(); o[k] = { x: Math.round(r.left + scrollX), y: Math.round(r.top + scrollY), w: Math.round(r.width), h: Math.round(r.height) };
      }
      return o;
    }, it.textos);
    console.log(it.nombre, JSON.stringify(res[it.nombre]));
  }
  fs.writeFileSync(OUT, JSON.stringify(res, null, 1)); await br.close();
})();
