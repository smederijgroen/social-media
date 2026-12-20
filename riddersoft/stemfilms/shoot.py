import sys, asyncio
from playwright.async_api import async_playwright
html, out, mode = sys.argv[1], sys.argv[2], sys.argv[3]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox","--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width":1080,"height":1350})
        await pg.goto("file://"+html); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(600)
        if mode == "stills":
            for t in [float(x) for x in sys.argv[4:]]:
                await pg.evaluate(f"window.render({t})"); await pg.screenshot(path=f"{out}/still-{t:05.2f}.jpg", type="jpeg", quality=85)
        else:
            n = int(21.0*30)
            for i in range(n):
                await pg.evaluate(f"window.render({i/30})"); await pg.screenshot(path=f"{out}/f{i:04d}.jpg", type="jpeg", quality=93)
        await b.close()
asyncio.run(main())
