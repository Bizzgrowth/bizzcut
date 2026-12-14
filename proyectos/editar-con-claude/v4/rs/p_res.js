const { W, abrir, clic } = require('./comun_cap');
module.exports = async (page, shot, base) => {
  await abrir(page, base);
  const r = await page.evaluate(() => [...document.querySelectorAll('[class*=resiz], [class*=Resiz], [role=separator]')].map(e => { const b = e.getBoundingClientRect(); return [e.className, e.getAttribute('aria-orientation'), Math.round(b.x), Math.round(b.y), Math.round(b.width), Math.round(b.height)]; }));
  console.log(JSON.stringify(r));
  const ls = await page.evaluate(() => Object.keys(localStorage).map(k => [k, localStorage.getItem(k).slice(0, 200)]));
  console.log(JSON.stringify(ls));
};
