import asyncio
from playwright.async_api import async_playwright
FONTS=open("fonts.css").read()
HTML=f"""<html><style>{FONTS}*{{margin:0}}body{{width:1080px;height:160px;background:#F1F4F7;display:flex;align-items:flex-end;justify-content:center;padding-bottom:22px;box-sizing:border-box;border-bottom:2px solid #DDE3EA}}
.p{{width:880px;height:84px;border-radius:26px;background:#fff;display:flex;align-items:center;justify-content:center;gap:14px;font:500 36px 'Schibsted Grotesk';color:#16181C;box-shadow:0 1px 2px rgba(41,48,61,.06)}}</style>
<body><div class="p"><svg width="26" height="30" viewBox="0 0 26 30"><rect x="2" y="13" width="22" height="15" rx="4" fill="#4E5D6E"/><path d="M7 13V9a6 6 0 0 1 12 0v4" fill="none" stroke="#4E5D6E" stroke-width="3"/></svg>riddersoft.nl</div></body></html>"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"]); pg=await b.new_page(viewport={"width":1080,"height":160})
        await pg.set_content(HTML); await pg.wait_for_timeout(400); await pg.screenshot(path="bar.png"); await b.close()
asyncio.run(main())
