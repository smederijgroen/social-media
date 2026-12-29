"""RidderSoft LinkedIn-beeld, 9 januari 2027: drie vragen om aan ChatGPT te stellen over uw eigen bedrijf. 1 beeld, 1080x1350.
Huisstijl van riddersoft/herroepingsknop/build.py.
Gebruik: python3 build.py <map-met-node_modules> <uit.html>. Daarna met Chrome als jpg opslaan (1080x1350)."""
import sys, os
nm = sys.argv[1]
src = open(os.path.join(os.path.dirname(__file__), "..", "herroepingsknop", "build.py")).read()
exec(src.split("N = 10")[0])  # FACE, LOGO, CHECK, CSS
EXTRA = """
h2{margin-top:44px}
.lead2{font-size:36px;line-height:1.3;color:#4E5D6E;margin-top:26px}
.k{background:#fff;border-radius:24px;padding:34px 40px;margin-top:28px;display:flex;gap:32px;align-items:center;box-shadow:0 1px 2px rgba(41,48,61,.04),0 24px 56px -28px rgba(41,48,61,.28)}
.k .n{flex:none;width:72px;height:72px;border-radius:50%;background:#2F6FE4;color:#fff;font:600 38px 'Bricolage';display:flex;align-items:center;justify-content:center}
.k .q{font-family:'Bricolage';font-weight:600;font-size:43px;line-height:1.16}
"""
vragen = ["Wat doet dit bedrijf precies?", "Wie kan dit bij mij in de buurt voor mij doen?", "Hoe vraag ik daar een offerte aan?"]
html = (f'<section class="staal"><div class="top"><div class="merk">{LOGO}<span class="wm">Ridder<span>soft</span></span></div></div>'
        '<h2>Wat weet ChatGPT over uw bedrijf?<span class="cur"></span></h2>'
        '<p class="lead2">Stel deze drie vragen, met uw eigen bedrijfsnaam, vak en plaats erbij.</p>'
        + "".join(f'<div class="k"><div class="n">{i}</div><div class="q">{v}</div></div>' for i, v in enumerate(vragen, 1)) +
        '<p class="lead2" style="color:#16181C;font-weight:500;margin-top:40px">Klopt elk antwoord?</p>'
        '<div class="voet"><div class="lijn"><i style="width:100%"></i></div><span>riddersoft.nl</span></div></section>')
open(sys.argv[2], "w").write(f'<!doctype html><html lang="nl"><meta charset="utf-8"><style>{FACE}{CSS}{EXTRA}</style><body>{html}</body></html>')
