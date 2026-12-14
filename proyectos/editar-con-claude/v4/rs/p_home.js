module.exports = async (page, shot, base) => {
  await page.goto(base + '/', { waitUntil: 'domcontentloaded' }); await new Promise(r => setTimeout(r, 2500)); await shot('home');
  await page.goto(base + '/?project=tomas-dayanne-363cf0b1', { waitUntil: 'domcontentloaded' }); await new Promise(r => setTimeout(r, 6000)); await shot('editor0');
  console.log(await page.evaluate(() => location.href));
};
