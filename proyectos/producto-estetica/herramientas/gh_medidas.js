const puppeteer = require('/home/dikay/Documentos/bizzcut/challenge/kit/herramientas/node_modules/puppeteer-core');
const UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15';
(async () => {
  const br = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: true, args: ['--no-sandbox', '--hide-scrollbars', '--disable-gpu', '--lang=en-US'] });
  const p = await br.newPage(); await p.setUserAgent(UA);
  await p.setViewport({ width: 1229, height: 630, deviceScaleFactor: 1 });
  await p.goto('https://github.com/Bizzgrowth/bizzgrowth-estetica', { waitUntil: 'networkidle2', timeout: 90000 });
  await new Promise(r => setTimeout(r, 2000));
  const alto = await p.evaluate(() => document.documentElement.scrollHeight);
  for (let y = 0; y < alto; y += 500) { await p.evaluate(y => window.scrollTo(0, y), y); await new Promise(r => setTimeout(r, 150)); }
  await p.evaluate(() => [...document.querySelectorAll('*')].forEach(e => { const ps = getComputedStyle(e).position; if (ps === 'sticky' || ps === 'fixed') e.style.position = 'static'; }));
  await new Promise(r => setTimeout(r, 500));
  const r = await p.evaluate(() => {
    const b = e => { const q = e.getBoundingClientRect(); return [Math.round(q.x), Math.round(q.y + scrollY), Math.round(q.width), Math.round(q.height)]; };
    const art = document.querySelector('article.markdown-body');
    return { h1: b(art.querySelector('h1') || art.querySelector('h1,div h1')), ps: [...art.querySelectorAll('div[align=center] p')].slice(0, 3).map(e => [e.textContent.trim().slice(0, 40), ...b(e)]),
      trs: [...art.querySelectorAll('table')[0].querySelectorAll('tr')].map(e => [e.textContent.trim().slice(0, 30), ...b(e)]),
      t2: [...art.querySelectorAll('table')[1].querySelectorAll('tr')].map(e => [e.textContent.trim().slice(0, 30), ...b(e)]) };
  });
  console.log(JSON.stringify(r, null, 0));
  await br.close();
})();
