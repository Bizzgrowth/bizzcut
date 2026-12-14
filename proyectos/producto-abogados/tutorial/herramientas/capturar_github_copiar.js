// GitHub sin sesión (mismo zoom 125 % que gh_larga): el README a la altura de «Instalación rápida», con el ratón sobre
// el bloque de código (aparece su botón de copiar) y luego con la línea «git clone …» seleccionada para Cmd+C.
// Guarda la posición de scroll y la caja de la selección (CSS px) en gh_copiar.json.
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
  await p.goto('https://github.com/Bizzgrowth/bizzgrowth-abogados', { waitUntil: 'networkidle2', timeout: 90000 });
  await pausa(2500);
  await p.evaluate(() => document.querySelectorAll('#ghcc, .cookie-consent-banner, [data-testid=cookie-banner]').forEach(e => e.remove()));
  const alto = await p.evaluate(() => document.documentElement.scrollHeight);
  for (let y = 0; y < alto; y += 500) { await p.evaluate(y => window.scrollTo(0, y), y); await pausa(250); }
  await p.evaluate(() => document.querySelectorAll('[data-testid="checks-status-badge-icon"], [data-testid="checks-status-badge-button"], [class*="StatusCheck"]').forEach(e => e.remove()));
  await p.addStyleTag({ content: '[style*="sticky"], .position-sticky, .sticky-file-header, .js-sticky { position: static !important; }' });
  await p.evaluate(() => [...document.querySelectorAll('*')].forEach(e => { const ps = getComputedStyle(e).position; if (ps === 'sticky' || ps === 'fixed') e.style.position = 'static'; }));
  await pausa(600);
  // el bloque de código con «git clone …» y su línea
  const info = await p.evaluate(() => {
    const pre = [...document.querySelectorAll('article.markdown-body pre')].find(x => x.textContent.includes('git clone https://github.com/Bizzgrowth/bizzgrowth-abogados'));
    const caja = pre.closest('.snippet-clipboard-content, .highlight, div') || pre;
    const b = caja.getBoundingClientRect();
    return { bloque: [b.x, b.y + scrollY, b.width, b.height], texto: pre.textContent };
  });
  const sy = Math.round(info.bloque[1] - 250);
  await p.evaluate(y => window.scrollTo(0, y), sy); await pausa(800);
  const real = await p.evaluate(() => scrollY);
  // ratón sobre el bloque: GitHub enseña el botón de copiar
  const bl = await p.evaluate(() => { const pre = [...document.querySelectorAll('article.markdown-body pre')].find(x => x.textContent.includes('git clone https://github.com/Bizzgrowth')); const c = pre.closest('.snippet-clipboard-content, .highlight') || pre; const b = c.getBoundingClientRect(); return [b.x, b.y, b.width, b.height]; });
  await p.mouse.move(bl[0] + 40, bl[1] + bl[3] / 2); await pausa(700);
  await p.screenshot({ path: path.join(DIR, 'gh_copiar_hover.png') });
  // selección de la línea «git clone https://….git» (como un arrastre del ratón)
  const sel = await p.evaluate(() => {
    const pre = [...document.querySelectorAll('article.markdown-body pre')].find(x => x.textContent.includes('git clone https://github.com/Bizzgrowth'));
    const full = pre.textContent, i0 = full.indexOf('git clone https://github.com/Bizzgrowth'), i1 = full.indexOf('.git', i0 + 20) + 4;
    const w = document.createTreeWalker(pre, NodeFilter.SHOW_TEXT); let n, k = 0, a = null, b = null;
    while ((n = w.nextNode())) { const L = n.textContent.length; if (!a && i0 < k + L) a = [n, i0 - k]; if (!b && i1 <= k + L) b = [n, i1 - k]; k += L; }
    const r = document.createRange(); r.setStart(...a); r.setEnd(...b);
    const s = getSelection(); s.removeAllRanges(); s.addRange(r);
    const q = r.getBoundingClientRect(); return { caja: [q.x, q.y, q.width, q.height], texto: r.toString() };
  });
  await p.mouse.move(sel.caja[0] + sel.caja[2], sel.caja[1] + sel.caja[3] / 2); await pausa(500);
  await p.screenshot({ path: path.join(DIR, 'gh_copiar_sel.png') });
  const boton = await p.evaluate(() => { const pre = [...document.querySelectorAll('article.markdown-body pre')].find(x => x.textContent.includes('git clone https://github.com/Bizzgrowth')); const c = pre.closest('.snippet-clipboard-content, .highlight') || pre; const bt = c.querySelector('clipboard-copy, button'); if (!bt) return null; const b = bt.getBoundingClientRect(); return [b.x, b.y, b.width, b.height]; });
  await br.close();
  fs.writeFileSync(path.join(DIR, 'gh_copiar.json'), JSON.stringify({ scroll: real, bloque_vp: bl, sel, boton, texto: info.texto }, null, 1));
  console.log('ok', real, JSON.stringify(sel), JSON.stringify(boton));
})();
