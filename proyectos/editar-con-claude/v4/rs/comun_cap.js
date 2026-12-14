const W = ms => new Promise(r => setTimeout(r, ms));
async function clic(page, re, quiet) {
  const ok = await page.evaluate((src, fl) => {
    const re = new RegExp(src, fl);
    for (const e of document.querySelectorAll('button,[role=tab],a')) {
      const ts = [e.getAttribute('aria-label') || '', (e.textContent || '').trim(), e.getAttribute('title') || ''];
      if (ts.some(s => re.test(s))) { e.click(); return true; }
    }
    return false;
  }, re.source, re.flags);
  if (!ok && !quiet) console.log('no encontrado', re); return ok;
}
let prep = false;
async function abrir(page, base) {
  if (!prep) { prep = true; const H = +(process.env.TLH || 300); await page.evaluateOnNewDocument(h => localStorage.setItem('reel.ui.v1', JSON.stringify({ leftW: 320, rightW: 300, timelineH: h, leftTab: 'transcript', inspW: 300 })), H); }
  await page.goto(base + '/?project=tomas-dayanne-363cf0b1', { waitUntil: 'domcontentloaded' });
  for (let i = 0; i < 60; i++) { if (await clic(page, /^Open now$/, true)) break; await W(500); }
  await W(7000);
}
module.exports = { W, abrir, clic };
