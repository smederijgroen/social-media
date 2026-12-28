// Frames van film.html: node film.js <film.html> <uitmap> <duur> [tijd,tijd,...]  (zonder tijden: de hele film, 30 fps)
const { chromium } = require('playwright');
const [, , html, uit, duur, tijden] = process.argv;
const FPS = 30, DUUR = +duur, PAGINAS = tijden ? 1 : 4;
(async () => {
  require('fs').mkdirSync(uit, { recursive: true });
  const nrs = tijden ? tijden.split(',').map(t => Math.round(t * FPS)) : [...Array(DUUR * FPS).keys()];
  const b = await chromium.launch();
  await Promise.all([...Array(PAGINAS).keys()].map(async n => {
    const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
    await p.goto('file://' + require('path').resolve(html));
    await p.waitForFunction('window.klaar');
    for (let i = n; i < nrs.length; i += PAGINAS) {
      await p.evaluate(t => render(t), nrs[i] / FPS);
      await p.screenshot({ path: `${uit}/${String(nrs[i]).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 95 });
    }
  }));
  await b.close();
})();
