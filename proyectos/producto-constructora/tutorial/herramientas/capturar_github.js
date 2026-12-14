// GitHub sin sesión, zoom de navegador 125 % (viewport 1229x630 CSS, DPR 2.5 → 3072x1575): página completa para el
// scroll lento, la vista de arriba y el menú «Code» abierto (y con «Copied!» tras copiar). Guarda posiciones en CSS px.
const puppeteer = require('/home/dikay/Documentos/bizzcut/challenge/kit/herramientas/node_modules/puppeteer-core');
const fs = require('fs'), path = require('path');
const DIR = process.argv[2]; fs.mkdirSync(DIR, { recursive: true });
const UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15';
const pausa = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  const br = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: true,
    args: ['--no-sandbox', '--hide-scrollbars', '--disable-gpu', '--use-angle=swiftshader', '--force-color-profile=srgb', '--lang=en-US'] });
  const p = await br.newPage();
  await p.setUserAgent(UA);
  await p.emulateMediaFeatures([{ name: 'prefers-color-scheme', value: 'light' }]);
  await p.setViewport({ width: 1229, height: 630, deviceScaleFactor: 2.5 });
  await p.goto('https://github.com/Bizzgrowth/bizzgrowth-constructora', { waitUntil: 'networkidle2', timeout: 90000 });
  await pausa(2500);
  await p.evaluate(() => document.querySelectorAll('#ghcc, .cookie-consent-banner, [data-testid=cookie-banner]').forEach(e => e.remove()));
  // imágenes del README cargadas (son perezosas): recorrer la página
  const alto = await p.evaluate(() => document.documentElement.scrollHeight);
  for (let y = 0; y < alto; y += 500) { await p.evaluate(y => window.scrollTo(0, y), y); await pausa(250); }
  await p.evaluate(() => window.scrollTo(0, 0)); await pausa(1500);
  await p.screenshot({ path: path.join(DIR, 'gh_top.png') });
  const info = await p.evaluate(() => {
    const r = e => { if (!e) return null; const b = e.getBoundingClientRect(); return [b.x, b.y + scrollY, b.width, b.height]; };
    const code = [...document.querySelectorAll('button')].find(b => /^\s*Code\s*$/.test(b.textContent));
    const readme = document.querySelector('article.markdown-body');
    const h2 = [...document.querySelectorAll('article.markdown-body h2')].map(h => [h.textContent.trim(), ...r(h)]);
    const imgs = [...document.querySelectorAll('article.markdown-body img')].map(i => [i.alt, ...r(i)]);
    const sticky = [...document.querySelectorAll('*')].filter(e => ['sticky', 'fixed'].includes(getComputedStyle(e).position)).map(e => e.tagName + '.' + e.className.toString().slice(0, 40));
    return { code: r(code), readme: r(readme), h2, imgs, sticky, alto: document.documentElement.scrollHeight };
  });
  // página completa sin elementos pegajosos (en una captura larga se repetirían)
  await p.addStyleTag({ content: '[style*="sticky"], .position-sticky, .sticky-file-header, .js-sticky { position: static !important; }' });
  for (const s of info.sticky) {}
  await p.evaluate(() => [...document.querySelectorAll('*')].forEach(e => { const ps = getComputedStyle(e).position; if (ps === 'sticky' || ps === 'fixed') e.style.position = 'static'; }));
  await pausa(600);
  const altoReal = await p.evaluate(() => document.documentElement.scrollHeight);
  await p.screenshot({ path: path.join(DIR, 'gh_larga.png'), clip: { x: 0, y: 0, width: 1229, height: Math.min(altoReal, 6000) }, captureBeyondViewport: true });
  await br.close();
  // menú Code en una página limpia
  const br2 = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: true,
    args: ['--no-sandbox', '--hide-scrollbars', '--disable-gpu', '--use-angle=swiftshader', '--force-color-profile=srgb', '--lang=en-US'] });
  const q = await br2.newPage(); await q.setUserAgent(UA);
  await q.emulateMediaFeatures([{ name: 'prefers-color-scheme', value: 'light' }]);
  await q.setViewport({ width: 1229, height: 630, deviceScaleFactor: 2.5 });
  await q.goto('https://github.com/Bizzgrowth/bizzgrowth-constructora', { waitUntil: 'networkidle2', timeout: 90000 });
  await pausa(2500);
  await q.evaluate(() => document.querySelectorAll('#ghcc, .cookie-consent-banner, [data-testid=cookie-banner]').forEach(e => e.remove()));
  const code = await q.evaluateHandle(() => [...document.querySelectorAll('button')].find(b => /^\s*Code\s*$/.test(b.textContent)));
  await code.click(); await pausa(1800);
  await q.screenshot({ path: path.join(DIR, 'gh_code.png') });
  const info2 = await q.evaluate(() => {
    const r = e => { if (!e) return null; const b = e.getBoundingClientRect(); return [b.x, b.y, b.width, b.height]; };
    const inp = [...document.querySelectorAll('input')].find(i => /bizzgrowth-constructora\.git/.test(i.value));
    const box = inp && inp.closest('div');
    const copy = inp && [...inp.parentElement.parentElement.querySelectorAll('button, clipboard-copy')].pop();
    return { input: r(inp), valor: inp && inp.value, copiar: r(copy) };
  });
  console.log(JSON.stringify(info2));
  fs.writeFileSync(path.join(DIR, 'gh_posiciones.json'), JSON.stringify({ ...info, altoReal, ...info2 }, null, 1));
  await br2.close();
})();
