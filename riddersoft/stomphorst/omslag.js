// Omslag van een reel, tekst binnen het midden (3:4) zoals het raster hem toont: node omslag.js <film.html> <tijd> <kop> <uit.jpg>
const { chromium } = require('playwright');
const [, , html, tijd, kop, uit] = process.argv;
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + require('path').resolve(html)); await p.waitForFunction('window.klaar');
  await p.evaluate(([t, kop]) => {
    render(+t); document.querySelectorAll('.pil,.tik').forEach(e => e.style.opacity = 0);
    document.querySelectorAll('h1').forEach((h, n) => { h.style.opacity = n ? 0 : 1; h.style.transform = 'none'; h.style.top = '360px'; if (!n) h.innerHTML = kop; });
    merk.style.top = '275px'; document.querySelectorAll('.sc').forEach(s => { s.style.transform = 'translateY(110px)'; });
    document.body.style.background = '#dcdee0';
    document.querySelectorAll('.ach').forEach(a => { const m = a.cloneNode(); m.style.cssText = 'top:-1920px;transform:scaleY(-1)'; a.before(m); });
  }, [tijd, kop]);
  await p.screenshot({ path: uit, type: 'jpeg', quality: 94 }); await b.close();
})();
