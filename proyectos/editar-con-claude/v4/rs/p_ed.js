const W = ms => new Promise(r => setTimeout(r, ms));
module.exports = async (page, shot, base) => {
  await page.goto(base + '/?project=tomas-dayanne-363cf0b1', { waitUntil: 'domcontentloaded' });
  for (let i = 0; i < 40; i++) {
    const b = await page.$$('button'); let hit = false;
    for (const x of b) { const t = await x.evaluate(e => e.textContent); if (/Open now/.test(t)) { await x.click(); hit = true; break; } }
    if (hit) break; await W(500);
  }
  await W(8000); await shot('editor1');
  const txt = await page.evaluate(() => [...document.querySelectorAll('button,[role=tab]')].map(b => (b.getAttribute('aria-label') || b.textContent || '').trim()).filter(Boolean).slice(0, 200));
  console.log(JSON.stringify(txt));
};
