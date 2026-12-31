// node pdf.js <uitvoermap>: maakt van carrousel.html de pdf voor LinkedIn, een dia per pagina van 1080x1350
const { chromium } = require('playwright');
(async () => {
  const map = process.argv[2], b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  await p.goto('file://' + map + '/carrousel.html'); await p.evaluate(() => document.fonts.ready);
  await p.addStyleTag({ content: '@page{size:1080px 1350px;margin:0} body{margin:0} section{break-after:page;break-inside:avoid} section:last-child{break-after:auto}' });
  await p.pdf({ path: `${map}/riddersoft-in-de-maak-carrousel.pdf`, width: '1080px', height: '1350px', printBackground: true });
  await b.close();
})();
