"""Reel B: echt door riddersoft.nl bladeren op telefoonformaat. Frames 1080x1760; de adresbalk komt er in ffmpeg boven.
Gebruik: python3 capture.py <frames-map> [stills]"""
import asyncio, sys, math
from playwright.async_api import async_playwright
OUT = sys.argv[1]; STILLS = len(sys.argv) > 2
FPS = 30; DUR = 27.0
FONTS = open("fonts.css").read()
CAPS = [(0.0,"Dit is riddersoft.nl"),(2.4,"Een website is net een huis"),(4.48,"Wij bouwen ook wat onder de grond zit"),
        (6.64,"Ontwerpen, tekenen in 3D en bouwen"),(9.68,"Onder één dak"),(10.8,"Wij maken websites voor elk bedrijf"),
        (13.28,"U ziet vooraf wat het kost"),(15.04,"Een website vanaf € 995"),(18.08,"Met eigen software voor"),
        (19.28,"beveiliging en vindbaarheid"),(21.2,"Begin met de gratis aanvraag-scan"),(23.4,"Binnen 48 uur antwoord"),(26.0,"riddersoft.nl")]
INJ = """
(() => { if (document.getElementById('rs-cap')) return;
 const s=document.createElement('style'); s.textContent=`html{scroll-behavior:auto!important}
 #rs-cap{position:fixed;left:50%;bottom:88px;transform:translateX(-50%);z-index:2147483647;background:#16181C;color:#fff;font:500 17px/1.25 'Schibsted Grotesk',sans-serif;padding:11px 20px;border-radius:999px;white-space:nowrap;box-shadow:0 10px 30px -10px rgba(22,24,28,.5)}
 #rs-tap{position:fixed;z-index:2147483647;width:54px;height:54px;margin:-27px 0 0 -27px;border-radius:50%;background:rgba(47,111,228,.28);border:2px solid #2F6FE4;opacity:0;pointer-events:none}`;
 document.head.appendChild(s);
 const c=document.createElement('div'); c.id='rs-cap'; document.body.appendChild(c);
 const t=document.createElement('div'); t.id='rs-tap'; document.body.appendChild(t); })()"""
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        ctx = await b.new_context(viewport={"width":405,"height":660}, device_scale_factor=1080/405, is_mobile=True, has_touch=True,
            user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1")
        pg = await ctx.new_page()
        await pg.goto("http://127.0.0.1:4173/", wait_until="load"); await pg.add_style_tag(content=FONTS); await pg.wait_for_timeout(3000)
        await pg.get_by_role("button", name="Alleen noodzakelijk").click(); await pg.wait_for_timeout(400)
        await pg.evaluate(INJ)
        H = await pg.evaluate("document.documentElement.scrollHeight")
        for y in range(0, H, 500):
            await pg.evaluate(f"window.scrollTo(0,{y})"); await pg.wait_for_timeout(250)
        await pg.evaluate("window.scrollTo(0,0)"); await pg.wait_for_timeout(1500)
        async def top_of(txt):
            return await pg.evaluate("""(txt)=>{const el=[...document.querySelectorAll('h1,h2,h3')].find(e=>e.textContent.replace(/\\s+/g,' ').includes(txt));
              return el? Math.round(el.getBoundingClientRect().top+window.scrollY-96):-1}""", txt)
        y_dak = await top_of("onder één dak"); y_bed = await top_of("Gebouwd voor"); y_maakt = await top_of("Wat RidderSoft maakt"); y_mod = await top_of("Eigen modules")
        print("posities", y_dak, y_bed, y_maakt, y_mod, "hoogte", H)
        KF = [(0,0),(2.3,0),(6.4,430),(7.3,y_dak),(8.3,y_dak+60),(10.6,y_dak+820),(11.5,y_bed),(13.2,y_bed+70),(14.1,y_maakt),(14.9,y_maakt+40),(17.9,y_maakt+150),
              (18.9,y_mod),(19.5,y_mod+30),(21.1,y_mod+330),(21.85,0),(99,0)]
        def ypos(t):
            for (t0,y0),(t1,y1) in zip(KF,KF[1:]):
                if t0<=t<t1: return y0+(y1-y0)*ease((t-t0)/(t1-t0))
            return 0
        box = await pg.get_by_role("link", name="Gratis aanvraag-scan").first.bounding_box()
        tapx, tapy = box["x"]+box["width"]/2, box["y"]+box["height"]/2
        print("knop", box)
        navigated = False
        frames = range(int(DUR*FPS)) if not STILLS else [int(t*FPS) for t in (1.0,4.0,6.4,8.4,10.6,13.0,14.8,17.5,19.5,21.5,22.7,23.8,25.0,26.5,28.2)]
        for i in frames:
            t = i/FPS
            if t >= 22.3 and not navigated:
                await pg.evaluate("window.scrollTo(0,0)")
                await pg.get_by_role("link", name="Gratis aanvraag-scan").first.click(); await pg.wait_for_timeout(1800)
                await pg.add_style_tag(content=FONTS); await pg.evaluate(INJ); await pg.evaluate("window.scrollTo(0,0)"); await pg.wait_for_timeout(600); navigated = True
            if not navigated:
                await pg.evaluate(f"window.scrollTo(0,{ypos(t):.1f})")
            else:
                await pg.evaluate(f"window.scrollTo(0,{max(0,(t-23.5))*70:.1f})")
            cap = [c for (ct,c) in CAPS if ct<=t][-1]
            tap = 0
            if 21.9 <= t < 22.3: tap = math.sin((t-21.9)/0.4*math.pi)
            await pg.evaluate("""([cap,tap,x,y])=>{const c=document.getElementById('rs-cap'); if(c&&c.textContent!==cap)c.textContent=cap;
               const r=document.getElementById('rs-tap'); if(r){r.style.left=x+'px';r.style.top=y+'px';r.style.opacity=tap;r.style.transform='scale('+(0.7+0.5*tap)+')'}}""", [cap,tap,tapx,tapy])
            if STILLS: await pg.wait_for_timeout(500)
            await pg.screenshot(path=f"{OUT}/f{i:04d}.jpg", type="jpeg", quality=92)
        await b.close()
asyncio.run(main())
