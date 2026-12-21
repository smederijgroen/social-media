"""RidderSoft LinkedIn-beeld: met kerst bent u dicht, uw website niet. 1 beeld, 1080x1350.
Gebruikt de huisstijl van riddersoft/herroepingsknop/build.py.
Gebruik: python3 build.py <map-met-node_modules> <uit.html>"""
import sys, os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "herroepingsknop", "build.py")).read()
exec(src.split("\nN = 10")[0])  # FACE, LOGO, CHECK, CSS
EXTRA = """
.kaart{padding:48px 52px;margin-top:60px;font-size:38px}
.kop{display:flex;justify-content:space-between;align-items:center;margin-bottom:34px}
.kop b{font-family:'Bricolage';font-weight:600;font-size:50px;letter-spacing:-.01em}
.tijd{font-size:32px;color:#4E5D6E;margin:-18px 0 34px}
.rij{padding:26px 0}
.rij .r{display:flex;align-items:center;gap:20px;color:#4E5D6E}
"""
rijen = [("Model", "gekozen"), ("Maten", "ingevuld"), ("Kleur", "gekozen"), ("Contactgegevens", "ingevuld")]
li = "".join(f'<div class="rij"><span class="mid">{a}</span><span class="r">{b}<span class="vak">{CHECK}</span></span></div>' for a, b in rijen)
html = (f'<section class="staal"><div class="top"><div class="merk">{LOGO}<span class="wm">Ridder<span>soft</span></span></div></div>'
        f'<h1 style="font-size:104px;margin-top:72px">Met kerst bent u dicht. Uw website niet.<span class="cur"></span></h1>'
        f'<div class="kaart"><div class="kop"><b>Nieuwe aanvraag</b><span class="label">Voorbeeld</span></div>'
        f'<div class="tijd">Vrijdag 25 december, 21:14</div>{li}</div>'
        f'<div class="voet"><div class="lijn"><i style="width:100%"></i></div><span>riddersoft.nl</span></div></section>')
open(sys.argv[2], "w").write(f'<!doctype html><html lang="nl"><meta charset="utf-8"><style>{FACE}{CSS}{EXTRA}</style><body>{html}</body></html>')
