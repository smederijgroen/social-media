// node carrousels.js <uit.html> <map output>
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  await p.goto('file://' + require('path').resolve(process.argv[2]), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  for (const s of await p.$$('section')) await s.screenshot({ path: `${process.argv[3]}/${await s.getAttribute('id')}.jpg`, type: 'jpeg', quality: 93 });
  await b.close();
})();
