// GitHub (repo público, sin sesión) al 125 % (viewport 1229x630 CSS, DPR 2.5 → 3072x1575). Para el tutorial:
// sin la barra superior de GitHub (como si la página ya hubiera bajado un poco) y sin la fila del último commit
// (ni autor, ni marca de CI, ni «hace N minutos»): se ve el repositorio, sus archivos y el README.
// Guarda: gh_larga.png (página completa para el scroll), gh_code.png (menú Code abierto) y gh_posiciones.json.
const puppeteer = require('/home/dikay/Documentos/bizzcut/challenge/kit/herramientas/node_modules/puppeteer-core');
const fs = require('fs'), path = require('path');
const DIR = process.argv[2]; fs.mkdirSync(DIR, { recursive: true });
const URL = 'https://github.com/Bizzgrowth/bizzgrowth-ecommerce';
const UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15';
const pausa = ms => new Promise(r => setTimeout(r, ms));
const LIMPIAR = () => {
  document.querySelectorAll('#ghcc, .cookie-consent-banner, [data-testid=cookie-banner]').forEach(e => e.remove());
  const cab = document.querySelector('header.AppHeader, header.HeaderMktg, header[role=banner], .Header'); if (cab) cab.style.display = 'none';
  const lc = document.querySelector('[data-testid="latest-commit"]');
  let fila = lc && (lc.closest('tr') || lc.closest('[class*="Box-header"]') || lc.parentElement?.parentElement);
  if (fila) fila.style.display = 'none';
  document.querySelectorAll('.flash, .js-notice, [data-testid=banner]').forEach(e => e.remove());
  return { cabecera: !!cab, fila: fila ? fila.tagName + '.' + String(fila.className).slice(0, 60) : null };
};
async function abrir(br) {
  const p = await br.newPage(); await p.setUserAgent(UA);
  await p.emulateMediaFeatures([{ name: 'prefers-color-scheme', value: 'light' }]);
  await p.setViewport({ width: 1229, height: 630, deviceScaleFactor: 2.5 });
  await p.goto(URL, { waitUntil: 'networkidle2', timeout: 90000 }); await pausa(2500);
  console.log('limpieza', JSON.stringify(await p.evaluate(LIMPIAR)));
  return p;
}
(async () => {
  const args = ['--no-sandbox', '--hide-scrollbars', '--disable-gpu', '--use-angle=swiftshader', '--force-color-profile=srgb', '--lang=en-US'];
  const br = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: true, args });
  const p = await abrir(br);
  const alto = await p.evaluate(() => document.documentElement.scrollHeight);
  for (let y = 0; y < alto; y += 500) { await p.evaluate(y => window.scrollTo(0, y), y); await pausa(250); }
  await p.evaluate(() => window.scrollTo(0, 0)); await pausa(1500);
  const info = await p.evaluate(() => {
    const r = e => { if (!e) return null; const b = e.getBoundingClientRect(); return [b.x, b.y + scrollY, b.width, b.height]; };
    const code = [...document.querySelectorAll('button')].find(b => /^\s*Code\s*$/.test(b.textContent));
    const readme = document.querySelector('article.markdown-body');
    const h2 = [...document.querySelectorAll('article.markdown-body h2, article.markdown-body h1')].map(h => [h.textContent.trim(), ...r(h)]);
    const imgs = [...document.querySelectorAll('article.markdown-body img')].map(i => [i.alt, ...r(i)]);
    const tablas = [...document.querySelectorAll('article.markdown-body table')].map(t => r(t));
    const parrafos = [...document.querySelectorAll('article.markdown-body > div > p, article.markdown-body p')].slice(0, 6).map(e => [e.textContent.trim().slice(0, 60), ...r(e)]);
    return { code: r(code), readme: r(readme), h2, imgs, tablas, parrafos };
  });
  await p.evaluate(() => [...document.querySelectorAll('*')].forEach(e => { const ps = getComputedStyle(e).position; if (ps === 'sticky' || ps === 'fixed') e.style.position = 'static'; }));
  await pausa(600);
  const altoReal = await p.evaluate(() => document.documentElement.scrollHeight);
  await p.screenshot({ path: path.join(DIR, 'gh_larga.png'), clip: { x: 0, y: 0, width: 1229, height: Math.min(altoReal, 6400) }, captureBeyondViewport: true });
  await p.close();
  const q = await abrir(br);
  const code = await q.evaluateHandle(() => [...document.querySelectorAll('button')].find(b => /^\s*Code\s*$/.test(b.textContent)));
  await code.click(); await pausa(1800);
  await q.screenshot({ path: path.join(DIR, 'gh_code.png') });
  const info2 = await q.evaluate(() => {
    const r = e => { if (!e) return null; const b = e.getBoundingClientRect(); return [b.x, b.y, b.width, b.height]; };
    const inp = [...document.querySelectorAll('input')].find(i => /\.git$/.test(i.value));
    const copy = inp && [...inp.parentElement.parentElement.querySelectorAll('button, clipboard-copy')].pop();
    return { input: r(inp), valor: inp && inp.value, copiar: r(copy) };
  });
  console.log(JSON.stringify(info2));
  fs.writeFileSync(path.join(DIR, 'gh_posiciones.json'), JSON.stringify({ ...info, altoReal, ...info2 }, null, 1));
  await br.close();
})();
