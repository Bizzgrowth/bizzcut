const { W, abrir, clic } = require('./comun_cap');
module.exports = async (page, shot, base) => {
  await abrir(page, base);
  await page.keyboard.press('Escape'); await W(300);
  await clic(page, /^Transcript$/); await W(2000);
  await shot('desp_0');
  const info = await page.evaluate(() => [...document.querySelectorAll('button')].filter(b => b.getBoundingClientRect().top < 50).map(b => [b.getAttribute('aria-label'), b.title, (b.textContent||'').trim(), Math.round(b.getBoundingClientRect().left)]));
  console.log(JSON.stringify(info));
};
