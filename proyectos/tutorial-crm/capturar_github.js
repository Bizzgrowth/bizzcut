// Página pública del repo en GitHub, sin sesión (perfil temporal nuevo): vista normal, README y menú «Code».
const puppeteer = require('/home/dikay/Documentos/bizzcut/challenge/kit/herramientas/node_modules/puppeteer-core');
const fs = require('fs'), path = require('path');
const DIR = process.argv[2]; fs.mkdirSync(DIR, { recursive: true });
const UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15';
const pausa = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  const br = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: true,
    args: ['--no-sandbox', '--hide-scrollbars', '--disable-gpu', '--use-angle=swiftshader', '--force-color-profile=srgb', '--lang=es-CO'] });
  const p = await br.newPage();
  await p.setUserAgent(UA);
  await p.emulateMediaFeatures([{ name: 'prefers-color-scheme', value: 'light' }]);
  await p.setViewport({ width: 1536, height: 788, deviceScaleFactor: 2 });
  await p.goto('https://github.com/Bizzgrowth/bizzgrowth-crm', { waitUntil: 'networkidle2', timeout: 60000 });
  await pausa(2000);
  // sin banners de cookies
  await p.evaluate(() => document.querySelectorAll('#ghcc, .cookie-consent-banner, [data-testid=cookie-banner]').forEach(e => e.remove()));
  await p.screenshot({ path: path.join(DIR, 'gh_01_repo.png') });
  // posiciones útiles
  const info = await p.evaluate(() => {
    const r = e => { if (!e) return null; const b = e.getBoundingClientRect(); return [b.x, b.y, b.width, b.height]; };
    const code = [...document.querySelectorAll('button')].find(b => /^\s*Code\s*$/.test(b.textContent));
    const readme = document.querySelector('article.markdown-body');
    const login = [...document.querySelectorAll('a')].filter(a => /Sign in|Sign up/.test(a.textContent)).map(a => a.textContent.trim());
    return { code: r(code), readme: r(readme), login, scroll: document.documentElement.scrollHeight };
  });
  console.log(JSON.stringify(info));
  // README más abajo
  const y = info.readme ? info.readme[1] - 90 : 900;
  await p.evaluate(y => window.scrollTo(0, y), y);
  await pausa(1200);
  await p.screenshot({ path: path.join(DIR, 'gh_02_readme.png') });
  await p.evaluate(y => window.scrollTo(0, y + 700), y);
  await pausa(1200);
  await p.screenshot({ path: path.join(DIR, 'gh_03_readme2.png') });
  await p.evaluate(() => window.scrollTo(0, 0)); await pausa(800);
  const code = await p.evaluateHandle(() => [...document.querySelectorAll('button')].find(b => /^\s*Code\s*$/.test(b.textContent)));
  await code.click(); await pausa(1800);
  await p.screenshot({ path: path.join(DIR, 'gh_04_code.png') });
  const info2 = await p.evaluate(() => {
    const r = e => { if (!e) return null; const b = e.getBoundingClientRect(); return [b.x, b.y, b.width, b.height]; };
    const inp = [...document.querySelectorAll('input')].find(i => /bizzgrowth-crm\.git/.test(i.value));
    const copy = inp && inp.parentElement.parentElement.querySelector('button, clipboard-copy');
    return { input: r(inp), valor: inp && inp.value, copiar: r(copy) };
  });
  console.log(JSON.stringify(info2));
  fs.writeFileSync(path.join(DIR, 'gh_posiciones.json'), JSON.stringify({ ...info, ...info2 }, null, 1));
  await br.close();
})();
