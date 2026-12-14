// GitHub sin sesión, zoom de navegador 125 % (viewport 1229x630 CSS, DPR 2.5 → 3072x1575): la vista de arriba y la página
// larga del README (sin elementos pegajosos) para el scroll lento. Guarda posiciones (CSS px) en gh_posiciones.json.
const puppeteer = require('/home/dikay/Documentos/bizzcut/challenge/kit/herramientas/node_modules/puppeteer-core');
const fs = require('fs'), path = require('path');
const DIR = process.argv[2]; fs.mkdirSync(DIR, { recursive: true });
const URL = 'https://github.com/Bizzgrowth/bizzgrowth-constructora';
const UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15';
const pausa = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  const br = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: true,
    args: ['--no-sandbox', '--hide-scrollbars', '--disable-gpu', '--use-angle=swiftshader', '--force-color-profile=srgb', '--lang=en-US'] });
  const p = await br.newPage();
  await p.setUserAgent(UA);
  await p.emulateMediaFeatures([{ name: 'prefers-color-scheme', value: 'light' }]);
  await p.setViewport({ width: 1229, height: 630, deviceScaleFactor: 2.5 });
  await p.goto(URL, { waitUntil: 'networkidle2', timeout: 90000 });
  await pausa(2500);
  await p.evaluate(() => document.querySelectorAll('#ghcc, .cookie-consent-banner, [data-testid=cookie-banner]').forEach(e => e.remove()));
  const alto = await p.evaluate(() => document.documentElement.scrollHeight);
  for (let y = 0; y < alto; y += 500) { await p.evaluate(y => window.scrollTo(0, y), y); await pausa(250); }
  await p.evaluate(() => window.scrollTo(0, 0)); await pausa(1500);
  await p.screenshot({ path: path.join(DIR, 'gh_top.png') });
  const info = await p.evaluate(() => {
    const r = e => { if (!e) return null; const b = e.getBoundingClientRect(); return [b.x, b.y + scrollY, b.width, b.height]; };
    const readme = document.querySelector('article.markdown-body');
    const h1 = [...document.querySelectorAll('article.markdown-body h1')].map(h => [h.textContent.trim(), ...r(h)]);
    const h2 = [...document.querySelectorAll('article.markdown-body h2')].map(h => [h.textContent.trim(), ...r(h)]);
    const p_ = [...document.querySelectorAll('article.markdown-body p, article.markdown-body table, article.markdown-body li')].slice(0, 40).map(h => [h.tagName, h.textContent.trim().slice(0, 60), ...r(h)]);
    const imgs = [...document.querySelectorAll('article.markdown-body img')].map(i => [i.alt, ...r(i)]);
    return { readme: r(readme), h1, h2, p: p_, imgs, alto: document.documentElement.scrollHeight };
  });
  await p.evaluate(() => [...document.querySelectorAll('*')].forEach(e => { const ps = getComputedStyle(e).position; if (ps === 'sticky' || ps === 'fixed') e.style.position = 'static'; }));
  await pausa(600);
  const altoReal = await p.evaluate(() => document.documentElement.scrollHeight);
  await p.screenshot({ path: path.join(DIR, 'gh_larga.png'), clip: { x: 0, y: 0, width: 1229, height: Math.min(altoReal, 4400) }, captureBeyondViewport: true });
  fs.writeFileSync(path.join(DIR, 'gh_posiciones.json'), JSON.stringify({ ...info, altoReal }, null, 1));
  await br.close();
  console.log('ok', altoReal);
})();
