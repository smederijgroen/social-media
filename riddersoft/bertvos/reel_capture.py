import asyncio, sys
from playwright.async_api import async_playwright
OUT=sys.argv[1]; STILLS=len(sys.argv)>2; FPS=30; DUR=46.0
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        ctx=await b.new_context(viewport={"width":540,"height":960},device_scale_factor=2,reduced_motion="reduce",
            user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1")
        pg=await ctx.new_page()
        await pg.goto("http://127.0.0.1:4180/",wait_until="load"); await pg.wait_for_timeout(1500)
        try: await pg.locator(".cookies [data-cookies]").first.click(timeout=3000)
        except Exception as ex: print("cookie:",str(ex)[:80])
        await pg.goto("http://127.0.0.1:4180/_rs/stage.html",wait_until="load"); await pg.wait_for_timeout(3000)
        # alles één keer laden
        for id_ in ["home","auto","koers","zoek","occ"]:
            for y in range(0,3000,400):
                await pg.evaluate(f"document.getElementById('{id_}').contentWindow.scrollTo(0,{y})"); await pg.wait_for_timeout(120)
        print("posities", await pg.evaluate("window.meet()"))
        frames=range(int(DUR*FPS)) if not STILLS else [int(t*FPS) for t in (1.5,4.5,7.5,10.0,14.5,17.0,21.0,24.5,27.0,29.5,33.0,34.5,37.0,41.0,44.5)]
        for i in frames:
            await pg.evaluate(f"window.render({i/FPS})")
            if STILLS: await pg.wait_for_timeout(400)
            await pg.screenshot(path=f"{OUT}/f{i:04d}.jpg",type="jpeg",quality=92)
        await b.close()
asyncio.run(main())
