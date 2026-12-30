# Maakt van planning/<week>.json een overzichtsbeeld voor Laurens: per dag DVS en Smederij met beeld en tekst (LinkedIn, anders Instagram of TikTok).
# Gebruik: python3 tools/weekoverzicht.py planning/2026-12-28.json output/weekplanning-2026-12-28.jpg
import json, sys, html, pathlib, subprocess
root = pathlib.Path(__file__).resolve().parent.parent
dagen = json.load(open(sys.argv[1]))
def extra(p):  # eerste reactie en Google-tekst, zodat Laurens alles ziet
    r = f'<p><i>Eerste reactie:</i> {html.escape(p["eerste_reactie"])}</p>' if p.get("eerste_reactie") else ''
    return r + (f'<p><i>Google:</i> {html.escape(p["google"])}</p>' if p.get("google") else '')
rij = ''
for d in dagen:
    rij += f'<h2>{d["dag"]}</h2><div class=r>'
    for p in d['posts']:
        rij += (f'<div class=k><img src="{(root / p["beeld"]).as_uri()}"><div><b>{p["merk"]}</b><h3>{html.escape(p["onderwerp"])}</h3>'
                f'<p>{html.escape(p.get("linkedin") or p.get("instagram") or p.get("tiktok") or p.get("verhaal") or "").replace(chr(10), "<br>")}</p>{extra(p)}<small>{html.escape(p["kanalen"])}</small></div></div>')
    rij += '</div>'
css = '''body{margin:0;padding:36px;width:1008px;background:#f5f4f0;font:21px/1.4 Inter,Arial,sans-serif;color:#1d1d1b}
h2{font:600 32px Georgia,serif;margin:26px 0 12px;border-bottom:2px solid #a8834a;padding-bottom:6px}
.r{display:grid;gap:16px}.k{display:flex;gap:22px;background:#fff;padding:16px}.k img{width:250px;height:312px;object-fit:cover;flex:none}
b{color:#8a6a38;font-size:18px}h3{margin:2px 0 8px;font-size:25px}p{margin:0 0 10px;overflow-wrap:anywhere}i{color:#8a6a38}small{color:#666;font-size:17px}'''
h = pathlib.Path('/tmp/week.html'); h.write_text(f'<meta charset=utf-8><style>{css}</style><body>{rij}')
subprocess.run([sys.executable, '-c', '''
from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={"width":1080,"height":1000}); g.goto("file:///tmp/week.html"); g.screenshot(path=sys.argv[1],full_page=True,type="jpeg",quality=88)
''', sys.argv[2]], check=True)
