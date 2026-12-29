"""RidderSoft-beeld: actie WordPress-site vernieuwen, telling van de plekken. 1 beeld, 1080x1350.
Bij een nieuwe klant alleen GEDAAN aanpassen. Prijs en voorwaarden: riddersoft.nl/wordpress-vernieuwen.
Gebruik: python3 build.py <map-met-node_modules> <uit.html>"""
import sys, os
src = open(os.path.join(os.path.dirname(__file__), "..", "herroepingsknop", "build.py")).read()
exec(src.split("N = 10")[0])  # FACE, LOGO, CHECK, CSS

TOTAAL, GEDAAN = 5, 3
VRIJ = TOTAAL - GEDAAN
EXTRA = """
.kaart{margin-top:44px;background:#fff;border-radius:24px;padding:48px;box-shadow:0 1px 2px rgba(41,48,61,.04),0 24px 56px -28px rgba(41,48,61,.28)}
.wat{font-family:'Bricolage';font-weight:600;font-size:44px;letter-spacing:-.01em;line-height:1.15;color:#16181C}
.vakken{display:flex;gap:20px;list-style:none;margin:40px 0 0;padding:0}
.vakken li{flex:1;text-align:center;font-size:27px;color:#4E5D6E}
.plek{height:147px;border-radius:20px;display:flex;align-items:center;justify-content:center;margin-bottom:16px;box-sizing:border-box}
.vol .plek{background:#2F6FE4}
.vrij .plek{border:4px dashed #2F6FE4;background:#F0F4F8}
.vrij{color:#16181C!important;font-weight:600}
.plek svg{width:84px;height:84px}
.bedrag{display:flex;align-items:baseline;gap:22px;margin-top:44px;padding-top:36px;border-top:2px solid #E3E8EE}
.bedrag b{font-family:'Bricolage';font-weight:600;font-size:104px;letter-spacing:-.02em;line-height:1;color:#16181C}
.bedrag span{font-size:32px;line-height:1.3;color:#4E5D6E}
.ex{font-size:30px;line-height:1.35;color:#4E5D6E;margin-top:40px;max-width:900px}
"""
V = '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M4.5 12.5l5 5 10-11"/></svg>'
vak = "".join(f'<li class="vol"><div class="plek">{V}</div>Vergeven</li>' for _ in range(GEDAAN)) + \
      "".join('<li class="vrij"><div class="plek"></div>Vrij</li>' for _ in range(VRIJ))
html = (f'<section class="staal"><div class="top"><div class="merk">{LOGO}<span class="wm">Ridder<span>soft</span></span></div></div>'
        f'<h2 style="margin-top:56px">Nog {VRIJ} van de<br>{TOTAAL} plekken vrij<span class="cur"></span></h2>'
        f'<div class="kaart"><div class="wat">Uw WordPress-site als nieuw</div><ul class="vakken">{vak}</ul>'
        f'<div class="bedrag"><b>€495</b><span>eenmalig, excl. btw<br>Na de vijfde klant €995</span></div></div>'
        f'<p class="ex">Voor een bestaande WordPress-site tot 10 pagina\'s.</p>'
        f'<div class="voet"><div class="lijn"><i style="width:100%"></i></div><span>riddersoft.nl/wordpress-vernieuwen</span></div></section>')
open(sys.argv[2], "w").write(f'<!doctype html><html lang="nl"><meta charset="utf-8"><style>{FACE}{CSS}{EXTRA}</style><body>{html}</body></html>')
