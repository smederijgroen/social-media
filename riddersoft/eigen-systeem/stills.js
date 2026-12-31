// Omslag van de reel, carrousel (1080x1350) en verhaal (1080x1920) uit dezelfde beelden: node stills.js <film.html> <uitmap>
const { chromium } = require('playwright');
const [, , html, uit] = process.argv;
const VOOR = 'riddersoft-eigen-systeem';
const DIAS = [
  { t: 5.2, kop: 'Eigen CMS<br>of WordPress?', pillen: [0, 1], pilOp: 90 },
  { t: 13.0, kop: 'Eén bericht,<br>drie kanalen.', pillen: [2, 3, 4] },
  { t: 18.6, kop: 'Kenteken invullen,<br>gegevens erin.', pillen: [], hoger: 50 },
  { t: 28.3, kop: 'Uw kapsalon in<br>één systeem.', pillen: [] },
];
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + require('path').resolve(html));
  await p.waitForFunction('window.klaar');
  const beeld = (o) => p.evaluate(({ t, kop, pillen, merkTop, kopTop, pilOp = 0, hoger = 0 }) => {
    render(t);
    document.querySelectorAll('h1').forEach((h, n) => { h.style.opacity = n ? 0 : 1; h.style.transform = 'none'; h.style.top = kopTop + 'px'; if (!n) h.innerHTML = kop; });
    document.querySelectorAll('.pil').forEach((e, n) => { e.style.opacity = pillen.includes(n) ? 1 : 0; e.style.marginTop = -pilOp + 'px'; });
    if (hoger) document.querySelectorAll('.sc').forEach(s => { s.style.transform = `translateY(${-hoger}px) scale(1.03)`; });
    merk.style.top = merkTop + 'px';
  }, o);
  const foto = (naam, clip) => p.screenshot({ path: `${uit}/${VOOR}-${naam}.jpg`, type: 'jpeg', quality: 94, clip });
  // omslag: alles binnen het midden (3:4), want zo toont het raster hem
  await beeld({ t: 5.2, kop: 'Website<br>nodig?', pillen: [0, 1], merkTop: 285, kopTop: 370 });
  await foto('omslag');
  // carrousel: eerste dia is tekst, daarna de vier onderdelen
  let nr = 1;
  await p.evaluate(() => {
    const d = document.createElement('div'); d.id = 'voor';
    d.style.cssText = 'position:absolute;left:0;top:110px;width:1080px;height:1350px;background:#16181C;color:#fff;padding:84px';
    d.innerHTML = `<div style="display:flex;align-items:center;gap:18px;font:400 32px Plex"><span style="width:76px;height:76px;border-radius:18px;background:#fff;display:grid;place-items:center">${merk.querySelector('svg').outerHTML.replace('<svg', '<svg width="54" height="54"')}</span>RidderSoft</div>
      <div style="font:600 118px/1.02 Bricolage;letter-spacing:-.03em;margin-top:150px">Wat kunnen<br>wij voor u<br>regelen?</div>
      <div style="margin-top:110px;font-size:46px;line-height:1.3">${['Een website met eigen CMS of WordPress', 'Uw socials automatisch mee', 'Koppelingen voor autobedrijven', 'Boekingen en kassa voor kappers'].map(x => `<div style="padding:22px 0;border-top:2px solid #343A43">${x}</div>`).join('')}</div>`;
    document.body.append(d);
  });
  const vak = { x: 0, y: 110, width: 1080, height: 1350 };
  await foto('carrousel-01', vak);
  await p.evaluate(() => document.getElementById('voor').remove());
  for (const d of DIAS) { await beeld({ ...d, merkTop: 170, kopTop: 250 }); await foto(`carrousel-0${++nr}`, vak); }
  // verhaal: bovenste en onderste 250 px vrij van tekst
  await beeld({ t: 33.0, kop: 'Kleine aanpassing<br>nodig?', pillen: [], merkTop: 262, kopTop: 335 });
  await p.evaluate(() => {
    const s = document.querySelectorAll('.sc')[5]; s.style.transform = 'translateY(130px)';
    const m = s.querySelector('.ach').cloneNode(); m.style.cssText = 'top:-1920px;transform:scaleY(-1)'; s.prepend(m); // gespiegelde lucht boven het beeld
    const k = document.createElement('div'); k.className = 'pil';
    k.style.cssText = 'opacity:1;left:140px;top:1500px;width:800px;height:auto;padding:32px 40px;line-height:1.3;font-size:44px;display:block';
    k.innerHTML = 'Stuur een berichtje in het portaal. Wij staan voor u klaar.'; document.body.append(k);
  });
  await foto('verhaal');
  await b.close();
})();
