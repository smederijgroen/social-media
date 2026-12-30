// node reel.js <uit.html> <map voor frames> [tijd,tijd,...]
const { chromium } = require('playwright');
const [, , html, uit, tijden] = process.argv, FPS = 30, P = tijden ? 1 : 4;
(async () => {
  require('fs').mkdirSync(uit, { recursive: true });
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  await Promise.all([...Array(P).keys()].map(async n => {
    const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
    await p.goto('file://' + require('path').resolve(html));
    await p.waitForFunction('window.klaar');
    const nrs = tijden ? tijden.split(',').map(t => Math.round(t * FPS)) : [...Array(Math.round(await p.evaluate('DUUR') * FPS)).keys()];
    for (let i = n; i < nrs.length; i += P) {
      await p.evaluate(t => render(t), nrs[i] / FPS);
      await p.screenshot({ path: `${uit}/${String(nrs[i]).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 95 });
    }
  }));
  await b.close();
})();
