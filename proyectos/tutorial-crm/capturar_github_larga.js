const puppeteer = require('/home/dikay/Documentos/bizzcut/challenge/kit/herramientas/node_modules/puppeteer-core');
const UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15';
(async () => {
  const br = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: true, args: ['--no-sandbox', '--hide-scrollbars', '--disable-gpu', '--force-color-profile=srgb', '--lang=es-CO'] });
  const p = await br.newPage(); await p.setUserAgent(UA);
  await p.setViewport({ width: 1536, height: 788, deviceScaleFactor: 2 });
  await p.goto('https://github.com/Bizzgrowth/bizzgrowth-crm', { waitUntil: 'networkidle2', timeout: 60000 });
  await new Promise(r => setTimeout(r, 2000));
  // la barra de pestañas del README es "sticky": en una captura de página completa se repetiría; se deja normal
  await p.addStyleTag({ content: '*{position:static}' }).catch(()=>{});
  await p.screenshot({ path: process.argv[2], clip: { x: 0, y: 0, width: 1536, height: 2400 }, captureBeyondViewport: true });
  const pos = await p.evaluate(() => { const r = e => { const b = e.getBoundingClientRect(); return [b.x, b.y + scrollY, b.width, b.height]; };
    const lis = [...document.querySelectorAll('article.markdown-body li')].slice(0, 3).map(r);
    const h = [...document.querySelectorAll('article.markdown-body h2')].slice(0, 2).map(r);
    return { lis, h }; });
  console.log(JSON.stringify(pos));
  await br.close();
})();
