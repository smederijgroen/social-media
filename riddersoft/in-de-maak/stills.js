// node stills.js <uitvoermap>: maakt van carrousel.html losse jpg's van 1080x1350
const { chromium } = require('playwright');
(async () => {
  const map = process.argv[2], b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  await p.goto('file://' + map + '/carrousel.html'); await p.evaluate(() => document.fonts.ready);
  const s = await p.$$('section');
  for (let i = 0; i < s.length; i++) await s[i].screenshot({ path: `${map}/riddersoft-in-de-maak-carrousel-0${i + 1}.jpg`, type: 'jpeg', quality: 92 });
  await b.close();
})();
