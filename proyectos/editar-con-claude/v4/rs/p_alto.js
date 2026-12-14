const { W, abrir, clic } = require('./comun_cap');
module.exports = async (page, shot, base) => {
  await abrir(page, base);
  await page.keyboard.press('Escape'); await W(300);
  const g = await page.evaluate(() => { const r = document.querySelector('.ruler-canvas').getBoundingClientRect(); const p = document.querySelector('.ruler-pps'); return { x: r.x, y: r.y, h: r.height, pps: parseFloat(p.textContent) }; });
  console.log(JSON.stringify(g));
  for (const t of [1.0, 2.6, 5.5, 8.0, 12.0, 15.5, 19.5, 23.0, 25.5]) {
    await page.mouse.click(g.x + t * g.pps + 1, g.y + g.h / 2); await W(1800);
    await shot('play_' + t.toFixed(1));
  }
};
