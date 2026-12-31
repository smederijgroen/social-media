// node carrousel.js <uitmap>: dia's en post2 als jpg, en de pdf voor LinkedIn
const { chromium } = require('playwright');
(async () => {
  const map = process.argv[2], b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  await p.goto('file://' + map + '/carrousel.html'); await p.evaluate(() => document.fonts.ready);
  const s = await p.$$('section');
  for (let i = 0; i < s.length; i++) await s[i].screenshot({ path: `${map}/riddersoft-stomphorst-${i < 8 ? 'carrousel-0' + (i + 1) : 'laatste-project'}.jpg`, type: 'jpeg', quality: 93 });
  await p.evaluate(() => post2.remove());
  await p.addStyleTag({ content: '@page{size:1080px 1350px;margin:0} body{margin:0} section{break-after:page;break-inside:avoid} section:last-child{break-after:auto}' });
  await p.pdf({ path: `${map}/riddersoft-stomphorst-carrousel.pdf`, width: '1080px', height: '1350px', printBackground: true });
  await b.close();
})();
