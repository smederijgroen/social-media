"""Omslagen voor de Instagram-hoogtepunten van ridder.soft (1080x1920; Instagram toont het midden als cirkel).
Gebruik: python3 build.py  (schrijft output/riddersoft-hoogtepunt-<naam>.jpg)"""
import os
from playwright.sync_api import sync_playwright
B = "#2F6FE4"
ICON = {  # lijniconen, 24x24
 "websites": '<rect x="3" y="4" width="18" height="16" rx="1.5"/><path d="M3 8.5h18"/><circle cx="6" cy="6.3" r=".6"/><circle cx="8.2" cy="6.3" r=".6"/><path d="M7 13h6M7 16h10"/>',
 "plugins": '<path d="M9 3v5M15 3v5"/><path d="M6 8h12v3a6 6 0 0 1-12 0z"/><path d="M12 17v4"/>',
 "3d": '<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z"/><path d="M12 12l8-4.5M12 12L4 7.5M12 12v9"/>',
 "cases": '<rect x="3" y="7" width="18" height="13" rx="1.5"/><path d="M9 7V5h6v2"/><path d="M3 12.5h18"/>',
 "prijzen": '<path d="M3 12.5l8.5-8.5H20v8.5L11.5 21z"/><circle cx="16" cy="8" r="1.3"/>',
 "contact": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9.5h8M8 12.5h5"/>',
}
os.makedirs("output", exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    for naam, path in ICON.items():
        html = f'''<!doctype html><style>*{{margin:0}}body{{width:1080px;height:1920px;background:#F1F4F7;display:flex;align-items:center;justify-content:center}}
.c{{width:640px;height:640px;border-radius:50%;background:#16181C;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 14px #F1F4F7,0 0 0 20px {B}}}
svg{{width:300px;height:300px}}</style><div class=c><svg viewBox="0 0 24 24" fill="none" stroke="{B}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{path}</svg></div>'''
        pg.set_content(html); pg.screenshot(path=f"output/riddersoft-hoogtepunt-{naam}.jpg", type="jpeg", quality=93)
    b.close()
