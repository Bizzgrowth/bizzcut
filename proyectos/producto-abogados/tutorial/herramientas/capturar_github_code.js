// GitHub sin sesión, 125 % (1229x630 CSS, DPR 2.5 → 3072x1575): arriba del repo con el menú «Code» abierto y, tras
// pulsar copiar, con «Copied!». Las marcas de CI del commit se quitan del DOM antes de la foto (no son tema del video).
const puppeteer = require('/home/dikay/Documentos/bizzcut/challenge/kit/herramientas/node_modules/puppeteer-core');
const fs = require('fs'), path = require('path');
const DIR = process.argv[2]; fs.mkdirSync(DIR, { recursive: true });
const UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15';
const pausa = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  const br = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: true,
    args: ['--no-sandbox', '--hide-scrollbars', '--disable-gpu', '--use-angle=swiftshader', '--force-color-profile=srgb', '--lang=en-US'] });
  const q = await br.newPage(); await q.setUserAgent(UA);
  await q.emulateMediaFeatures([{ name: 'prefers-color-scheme', value: 'light' }]);
  await q.setViewport({ width: 1229, height: 630, deviceScaleFactor: 2.5 });
  const ctx = br.defaultBrowserContext(); await ctx.overridePermissions('https://github.com', ['clipboard-read', 'clipboard-write']);
  await q.goto('https://github.com/Bizzgrowth/bizzgrowth-abogados', { waitUntil: 'networkidle2', timeout: 90000 });
  await pausa(2500);
  const limpiar = () => q.evaluate(() => {
    document.querySelectorAll('#ghcc, .cookie-consent-banner, [data-testid=cookie-banner]').forEach(e => e.remove());
    // estado de CI del último commit
    document.querySelectorAll('[data-testid="checks-status-badge-icon"], [data-testid="checks-status-badge-button"], .octicon-x, .octicon-check, .octicon-dot-fill, [aria-label*="check" i][class*="Status"], [class*="StatusCheck"]').forEach(e => { if (!e.closest('[role=dialog], [class*="Overlay"], [class*="overlay"], details-menu, react-partial-anchor')) e.remove(); });
  });
  await limpiar();
  await q.screenshot({ path: path.join(DIR, 'gh_top_limpio.png') });
  const code = await q.evaluateHandle(() => [...document.querySelectorAll('button')].find(b => /^\s*Code\s*$/.test(b.textContent)));
  const codeBox = await q.evaluate(b => { const r = b.getBoundingClientRect(); return [r.x, r.y, r.width, r.height]; }, code);
  await code.click(); await pausa(1800); await limpiar();
  await q.screenshot({ path: path.join(DIR, 'gh_code.png') });
  const info = await q.evaluate(() => {
    const r = e => { if (!e) return null; const b = e.getBoundingClientRect(); return [b.x, b.y, b.width, b.height]; };
    const inp = [...document.querySelectorAll('input')].find(i => /bizzgrowth-abogados\.git/.test(i.value));
    const copy = inp && [...inp.parentElement.parentElement.querySelectorAll('button, clipboard-copy')].pop();
    return { input: r(inp), valor: inp && inp.value, copiar: r(copy) };
  });
  info.code = codeBox;
  if (info.copiar) { await q.mouse.click(info.copiar[0] + info.copiar[2] / 2, info.copiar[1] + info.copiar[3] / 2); await pausa(500); await limpiar(); await q.screenshot({ path: path.join(DIR, 'gh_code_copiado.png') }); }
  fs.writeFileSync(path.join(DIR, 'gh_code.json'), JSON.stringify(info, null, 1));
  console.log(JSON.stringify(info));
  await br.close();
})();
