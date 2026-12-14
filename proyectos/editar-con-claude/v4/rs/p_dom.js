const { W, abrir, clic } = require('./comun_cap');
module.exports = async (page, shot, base) => {
  await abrir(page, base);
  const r = await page.evaluate(() => {
    const out = [];
    for (const e of document.querySelectorAll('[class]')) {
      const c = e.className && e.className.baseVal === undefined ? e.className : '';
      if (!c) continue;
      if (/ruler|player|canvas|stage|preview|playhead|timeline|right-panel|rightpanel|chat|track-head|lanes/i.test(c)) {
        const b = e.getBoundingClientRect(); if (b.width > 30) out.push([c.slice(0, 60), e.tagName, Math.round(b.x), Math.round(b.y), Math.round(b.width), Math.round(b.height)]);
      }
    }
    return out.slice(0, 80);
  });
  console.log(r.map(x => x.join(' ')).join('\n'));
};
