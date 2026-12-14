const { W, abrir, clic } = require('./comun_cap');
module.exports = async (page, shot, base) => {
  await abrir(page, base);
  await page.keyboard.press('Escape'); await W(300);
  await clic(page, /^Transcript$/); await W(2500); await shot('antes_transcript');
  await clic(page, /^Media$/); await W(2500); await shot('antes_media');
  await clic(page, /^Styles$/); await W(2500); await shot('antes_styles');
  await clic(page, /^Effects$/); await W(2500); await shot('antes_effects');
};
